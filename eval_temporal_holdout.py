"""Score the temporal hold-out task (make_temporal_holdout.py).

    D=results/holdout/v1_2026-11-17
    python eval_temporal_holdout.py full=$D/full.jsonl norounds=$D/norounds.jsonl \
        plainrag=$D/plainrag.jsonl tables2022=$D/tables2022.jsonl llm=$D/llmonly.jsonl \
        --graph-only 10 50 --ci 2000 --ci-ref full --items

Second design (docs/HOLDOUT_PLAN.md), e.g. on the development slice:

    D=results/holdout/v2_dev; S=dataset/ADR_DataSet_2019
    python eval_temporal_holdout.py iter=$D/iter.jsonl single=$D/single.jsonl plainrag=$D/plainrag.jsonl \
        --questions $S/holdout_questions.jsonl --old-clinvar $S/clinicalVariants.tsv \
        --old-rel $S/relationships.tsv --ci 5000 --ci-ref iter --cost --trace --k-sweep 5 10 15 20

A gold item is one gene (or the genes of one variant annotation, which count as
alternatives) that ClinPGx curated for the question's drug and adverse reaction from a paper
published after the cut-off. For every system and item:

  named      a gold symbol is in the answer text or in risk_genes / candidate_genes
  in fields  ... in risk_genes / candidate_genes only
  in ledger  the gene has a ledger group; candidate = the ledger marks it as a candidate
  retrieved  a gold paper is in the evidence log; read = it was digested

Recall alone rewards long gene lists, so the table also gives the list side:

  genes/answer   distinct gene symbols named per answer (ClinPGx vocabulary or gold)
  beyond         named genes that the OLD tables do not hold for the drug (exact or class)
  confirmed      ... of which today's tables hold a row for the drug (not "not associated").
                 A lower bound on precision: ClinPGx has not curated every true association.

--graph-only K   adds a no-reading control: the typed-path proposals (graph_paths.py) over
                 the old tables, top K per question, scored on the same gold.
--pgxmine FILE   adds a published text-mining resource as a look-up: PGxMine (Lever et al.,
                 2020), the associations ClinPGx's own curators are given. FILE is
                 pgxmine_collated.tsv of the newest release (Zenodo record 6617348, 2022-06-06,
                 before the cut-off). An item counts as named when PGxMine holds any variant of
                 the gene with the drug.
--ci B           cluster bootstrap over questions (95% interval) and, with --ci-ref, the paired
                 difference of every system to the reference: the main measure (named), then the
                 ledger measures and per-question recall.
--cost           what each system spent per question (publications read, reading calls, search
                 queries; `read_counts`) and, for a system that ran on another's budget, how far
                 the two are apart.
--trace          correct genes in the ledger against publications read (`ledger_trace`), and by
                 step (first pass, round 1, 2, ...); where the found genes' papers came from.
--k-sweep K ...  the fixed candidate rule recomputed offline for other K: answer text of the
                 model + risk_genes + the K most confident ledger candidates.
"""
import argparse
import csv
import json
import os
import random
import re
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from pgx_kb import DEFAULT_REL, PharmGKBSearcher

HOLD = os.path.join(HERE, "dataset", "ADR_DataSet_2022")
_SYM = re.compile(r"\b[A-Z][A-Z0-9]{1,9}(?:-[A-Z0-9]+)?\b")


def load(p):
    return [json.loads(l) for l in open(p, encoding="utf-8") if l.strip()]


def gene_pattern(g):
    return re.compile(r"(?<![A-Za-z0-9])" + re.escape(g) + r"(?![A-Za-z0-9])")


# --same-space (docs/EXPERIMENT_LOG.md step 13): a symbol of the structured fields counts only when
# the vocabulary holds it, as a symbol of the text does. Without it a system with a candidate list
# is charged for every symbol of the list, also for one that no table names and that can thus never
# be confirmed, while a system that answers in text (PaperQA2) is charged for vocabulary genes only.
SAME_SPACE = False


def more_symbols(path):
    """Symbols of a file, one per line (e.g. the approved HGNC symbols): an open gene space."""
    return {l.strip().upper() for l in open(path, encoding="utf-8") if l.strip() and not l.startswith("#")}


def named_genes(rec, vocab):
    """(symbols in the structured fields, symbols in fields or text) -- eval_pgxqa.gene_set."""
    fields = {re.sub(r"\*.*$", "", g.strip().upper())
              for g in (rec.get("risk_genes") or []) + (rec.get("candidate_genes") or [])
              if isinstance(g, str) and g.strip()}
    fields = {t for f in fields for t in _SYM.findall(f)} | {f for f in fields if f in vocab}
    if SAME_SPACE:
        fields = {f for f in fields if f in vocab}
    text = {t for t in _SYM.findall(rec.get("generated_answer") or "") if t in vocab}
    return fields, fields | text


def score_record(rec, item, vocab):
    fields, named = named_genes(rec, vocab)
    # The ledger holds one group per gene + drug + outcome, so a gene can have several groups.
    # It is a candidate when any of its groups is one (the rule of the pipeline's candidate
    # list and of `ledger_trace`); its confidence is that of its most confident group.
    ledger = {}
    for e in rec.get("gene_ledger", []):
        g = e["gene"].upper()
        if g not in ledger or e["confidence"] > ledger[g]["confidence"]:
            ledger[g] = e
    cands = {e["gene"].upper() for e in rec.get("gene_ledger", []) if e.get("candidate")}
    retrieved = {(e.get("ref") or "").replace("PMID:", "").split("/")[0]
                 for e in rec.get("evidence_log", []) if e.get("source") == "PubMed"}
    read = {str(d.get("pmid", "")) for d in rec.get("paper_digests", [])}
    rows = []
    for it in item["bench_gold"]:
        gs = [g.upper() for g in it["genes"]]
        rows.append({
            "genes": "/".join(gs),
            "named": any(g in named for g in gs),
            "in_fields": any(g in fields for g in gs),
            "in_ledger": any(g in ledger for g in gs),
            "candidate": any(g in cands for g in gs),
            "confidence": max((ledger[g]["confidence"] for g in gs if g in ledger), default=None),
            "retrieved": any(p in retrieved for p in it["pmids"]),
            "read": any(p in read for p in it["pmids"]),
        })
    return rows, named


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("systems", nargs="*", help="name=results.jsonl")
    ap.add_argument("--questions", default=os.path.join(HOLD, "holdout_questions.jsonl"))
    ap.add_argument("--old-clinvar", default=os.path.join(HOLD, "clinicalVariants.tsv"))
    ap.add_argument("--old-rel", default=os.path.join(HOLD, "relationships.tsv"))
    ap.add_argument("--graph-only", type=int, nargs="*", default=[], metavar="K")
    ap.add_argument("--pgxmine", default="", metavar="FILE")
    ap.add_argument("--ci", type=int, default=0, metavar="B")
    ap.add_argument("--ci-ref", default="")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--items", action="store_true", help="print the per-item table")
    ap.add_argument("--cost", action="store_true")
    ap.add_argument("--trace", action="store_true")
    ap.add_argument("--k-sweep", type=int, nargs="*", default=[], metavar="K")
    ap.add_argument("--same-space", action="store_true",
                    help="count a symbol of risk_genes / candidate_genes only when the vocabulary holds it "
                         "(the rule for the symbols of the text)")
    ap.add_argument("--symbols", default="", metavar="FILE",
                    help="more symbols for the vocabulary, one per line (approved HGNC symbols = open gene space)")
    args = ap.parse_args()
    global SAME_SPACE
    SAME_SPACE = args.same_space

    items = {it["id"]: it for it in load(args.questions)}
    try:
        from mesh_terms import MeshVocab
        mesh = MeshVocab(online=False)
    except Exception:
        mesh = None
    old_kb = PharmGKBSearcher(args.old_clinvar, args.old_rel, vocab=mesh)
    new_kb = PharmGKBSearcher(vocab=mesh)
    vocab = {g.upper() for g in new_kb.gene_vocab if "," not in g}
    with open(DEFAULT_REL, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            for n, t in ((r["Entity1_name"], r["Entity1_type"]), (r["Entity2_name"], r["Entity2_type"])):
                if t == "Gene":
                    vocab.add(n.strip().upper())
    vocab |= {g.upper() for it in items.values() for x in it["bench_gold"] for g in x["genes"]}
    if args.symbols:
        vocab |= more_symbols(args.symbols)

    systems = {}
    for spec in args.systems:
        name, path = spec.split("=", 1)
        if not os.path.exists(path):
            print(f"(no file yet for {name}: {path})")
            continue
        systems[name] = {r["id"]: r for r in load(path) if r.get("generated_answer")}

    per_q = defaultdict(dict)        # system -> qid -> {"rows": [...], counts}
    for name, recs in systems.items():
        for qid, it in items.items():
            rec = recs.get(qid)
            if rec is None:
                continue
            rows, named = score_record(rec, it, vocab)
            drug = it["bench_drug"]
            beyond = {g for g in named if old_kb.association_detailed(g, drug) is None}
            confirmed = {g for g in beyond
                         if (new_kb.association_detailed(g, drug) or {}).get("assoc", "not associated")
                         != "not associated"}
            per_q[name][qid] = {"rows": rows, "n_named": len(named), "beyond": len(beyond),
                                "confirmed": len(confirmed)}

    # no-reading control: typed-path proposals over the old tables
    if args.graph_only:
        from graph_paths import ClinPGxGraph, propose_for_question
        graph = ClinPGxGraph(args.old_rel, args.old_clinvar)
        for k in args.graph_only:
            name = f"paths@{k}"
            for qid, it in items.items():
                cand = [c["gene"].upper() for c in
                        propose_for_question(graph, old_kb, it["question"], vocab=mesh, k=k)]
                rows = [{"genes": "/".join(x["genes"]), "named": any(g.upper() in cand for g in x["genes"]),
                         "in_fields": False, "in_ledger": False, "candidate": False, "confidence": None,
                         "retrieved": False, "read": False} for x in it["bench_gold"]]
                drug = it["bench_drug"]
                confirmed = {g for g in cand
                             if (new_kb.association_detailed(g, drug) or {}).get("assoc", "not associated")
                             != "not associated"}
                beyond = [g for g in cand if old_kb.association_detailed(g, drug) is None]
                per_q[name][qid] = {"rows": rows, "n_named": len(cand), "beyond": len(beyond),
                                    "confirmed": len([g for g in beyond if g in confirmed])}

    # published text-mining look-up: PGxMine's collated variant-chemical associations
    if args.pgxmine:
        name2id = {}
        with open(DEFAULT_REL, newline="", encoding="utf-8") as f:
            for r in csv.DictReader(f, delimiter="\t"):
                for i in ("1", "2"):
                    if r[f"Entity{i}_type"] == "Chemical":
                        name2id[r[f"Entity{i}_name"].strip().lower()] = r[f"Entity{i}_id"].strip()
        by_drug = defaultdict(set)
        with open(args.pgxmine, newline="", encoding="utf-8", errors="replace") as f:
            for r in csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE):
                genes = {g.strip().upper() for g in (r.get("gene_names") or "").split(",") if g.strip()}
                by_drug[(r.get("chemical_pharmgkb_id") or "").strip()] |= genes
                by_drug[(r.get("chemical_normalized") or "").strip().lower()] |= genes
        for qid, it in items.items():
            drug = it["bench_drug"]
            cand = by_drug.get(name2id.get(drug, "?"), set()) | by_drug.get(drug, set())
            rows = [{"genes": "/".join(x["genes"]), "named": any(g.upper() in cand for g in x["genes"]),
                     "in_fields": False, "in_ledger": False, "candidate": False, "confidence": None,
                     "retrieved": False, "read": False} for x in it["bench_gold"]]
            beyond = {g for g in cand if old_kb.association_detailed(g, drug) is None}
            confirmed = {g for g in beyond
                         if (new_kb.association_detailed(g, drug) or {}).get("assoc", "not associated")
                         != "not associated"}
            per_q["pgxmine"][qid] = {"rows": rows, "n_named": len(cand), "beyond": len(beyond),
                                     "confirmed": len(confirmed)}

    def rate(qs, key):
        hit = sum(1 for q in qs for r in q["rows"] if r[key])
        n = sum(len(q["rows"]) for q in qs)
        return hit, n

    n_items = sum(len(it["bench_gold"]) for it in items.values())
    print(f"## Temporal hold-out: {len(items)} questions, {n_items} gold items "
          f"(cut-off {next(iter(items.values())).get('bench_cutoff', '?')})\n")
    print("| system | questions | items named | in fields | in ledger | ledger candidate | "
          "questions with a named item | gold paper retrieved | gold paper read | genes/answer | "
          "beyond old tables | confirmed by 2026 tables |")
    print("|" + "---|" * 12)
    for name, qd in per_q.items():
        qs = list(qd.values())
        if not qs:
            continue
        cell = lambda key: "{}/{} ({:.0%})".format(*rate(qs, key), rate(qs, key)[0] / max(rate(qs, key)[1], 1))
        any_named = sum(1 for q in qs if any(r["named"] for r in q["rows"]))
        beyond, conf = sum(q["beyond"] for q in qs), sum(q["confirmed"] for q in qs)
        print(f"| {name} | {len(qs)} | {cell('named')} | {cell('in_fields')} | {cell('in_ledger')} | "
              f"{cell('candidate')} | {any_named}/{len(qs)} | {cell('retrieved')} | {cell('read')} | "
              f"{sum(q['n_named'] for q in qs) / len(qs):.1f} | {beyond} | "
              f"{conf} ({conf / beyond:.0%}) |" if beyond else
              f"| {name} | {len(qs)} | {cell('named')} | {cell('in_fields')} | {cell('in_ledger')} | "
              f"{cell('candidate')} | {any_named}/{len(qs)} | {cell('retrieved')} | {cell('read')} | "
              f"{sum(q['n_named'] for q in qs) / len(qs):.1f} | 0 | - |")

    if args.ci:
        rng = random.Random(args.seed)
        ref = args.ci_ref if args.ci_ref in per_q else next(iter(per_q), "")
        print(f"\n## Item recall (named), cluster bootstrap over questions, B={args.ci}; "
              f"paired difference to `{ref}`\n")
        print("| system | recall | 95% interval | difference to reference | 95% interval | p (two-sided) |")
        print("|---|---|---|---|---|---|")
        for name, qd in per_q.items():
            common = sorted(set(qd) & set(per_q[ref]))
            if not common:
                continue

            def rec_of(sysname, ids, key="named"):
                h = sum(1 for i in ids for r in per_q[sysname][i]["rows"] if r[key])
                n = sum(len(per_q[sysname][i]["rows"]) for i in ids)
                return h / n if n else 0.0
            vals, diffs = [], []
            for _ in range(args.ci):
                ids = [rng.choice(common) for _ in common]
                vals.append(rec_of(name, ids))
                diffs.append(rec_of(name, ids) - rec_of(ref, ids))
            vals.sort(); diffs.sort()
            lo, hi = vals[int(0.025 * args.ci)], vals[int(0.975 * args.ci) - 1]
            point, d = rec_of(name, common), rec_of(name, common) - rec_of(ref, common)
            if name == ref:
                print(f"| {name} | {point:.2f} | [{lo:.2f}, {hi:.2f}] | (reference) | | |")
                continue
            dlo, dhi = diffs[int(0.025 * args.ci)], diffs[int(0.975 * args.ci) - 1]
            p = 2 * min(sum(1 for x in diffs if x <= 0), sum(1 for x in diffs if x >= 0)) / args.ci
            print(f"| {name} | {point:.2f} | [{lo:.2f}, {hi:.2f}] | {d:+.2f} | [{dlo:+.2f}, {dhi:+.2f}] | {min(p, 1.0):.3f} |")

    if args.ci and args.ci_ref in per_q:
        ref, rng = args.ci_ref, random.Random(args.seed + 1)

        def item_rate(sysname, ids, key):
            h = sum(1 for i in ids for r in per_q[sysname][i]["rows"] if r[key])
            n = sum(len(per_q[sysname][i]["rows"]) for i in ids)
            return h / n if n else 0.0

        def macro(sysname, ids, key):
            return sum(sum(1 for r in per_q[sysname][i]["rows"] if r[key]) / len(per_q[sysname][i]["rows"])
                       for i in ids) / len(ids)
        def conf_share(sysname, ids, key=None):
            b = sum(per_q[sysname][i]["beyond"] for i in ids)
            return sum(per_q[sysname][i]["confirmed"] for i in ids) / b if b else float("nan")

        def beyond_mean(sysname, ids, key=None):
            return sum(per_q[sysname][i]["beyond"] for i in ids) / len(ids)
        views = [("named, item recall (main measure)", item_rate, "named"),
                 ("named, per-question recall", macro, "named"),
                 ("in ledger, item recall", item_rate, "in_ledger"),
                 ("ledger candidate, item recall", item_rate, "candidate"),
                 ("gold paper retrieved", item_rate, "retrieved"),
                 # the two list measures (section 12): a resample without a gene beyond the old
                 # tables in one of the two systems has no share and is left out
                 ("genes beyond the old tables, confirmed share", conf_share, None),
                 ("genes beyond the old tables, per question", beyond_mean, None)]
        print(f"\n## Paired differences to `{ref}` (cluster bootstrap over questions, B={args.ci})\n")
        print("| system | measure | system | reference | difference | 95% interval | p (two-sided) |")
        print("|---|---|---|---|---|---|---|")
        for name, qd in per_q.items():
            common = sorted(set(qd) & set(per_q[ref]))
            if name == ref or not common or not any("in_ledger" in r for q in qd.values() for r in q["rows"]):
                continue
            samples = [[rng.choice(common) for _ in common] for _ in range(args.ci)]
            for label, fn, key in views:
                d = sorted(x for x in (fn(name, ids, key) - fn(ref, ids, key) for ids in samples) if x == x)
                if not d or fn(name, common, key) != fn(name, common, key) or fn(ref, common, key) != fn(ref, common, key):
                    continue
                nb = len(d)
                p = 2 * min(sum(1 for x in d if x <= 0), sum(1 for x in d if x >= 0)) / nb
                print(f"| {name} | {label} | {fn(name, common, key):.2f} | {fn(ref, common, key):.2f} | "
                      f"{fn(name, common, key) - fn(ref, common, key):+.2f} | "
                      f"[{d[int(0.025 * nb)]:+.2f}, {d[max(int(0.975 * nb) - 1, 0)]:+.2f}] | {min(p, 1.0):.3f} |")

    gold_of = {qid: [{g.upper() for g in x["genes"]} for x in it["bench_gold"]] for qid, it in items.items()}

    if args.cost:
        print("\n## Cost per question (mean; min-max)\n")
        print("| system | questions | publications read | reading calls | search queries issued | "
              "distinct search queries | read publications from the new lane |")
        print("|---|---|---|---|---|---|---|")
        costs = {}
        for name, recs in systems.items():
            rc = {qid: r["read_counts"] for qid, r in recs.items() if r.get("read_counts") and qid in items}
            if not rc:
                continue
            costs[name] = rc
            col = lambda k: (f"{sum(v.get(k, 0) for v in rc.values()) / len(rc):.1f} "
                             f"({min(v.get(k, 0) for v in rc.values())}-{max(v.get(k, 0) for v in rc.values())})")
            pubs = sum(v["publications"] for v in rc.values())
            # a query without hits is relaxed and can then repeat an issued one: the budget of
            # the single pass counts the distinct queries
            for v in rc.values():
                v.setdefault("queries_distinct", v.get("queries", 0))
            print(f"| {name} | {len(rc)} | {col('publications')} | {col('text_parts')} | {col('queries')} | "
                  f"{col('queries_distinct')} | "
                  f"{sum(v.get('new_lane', 0) for v in rc.values()) / max(pubs, 1):.0%} |")
        if "iter" in costs and "single" in costs:
            common = sorted(set(costs["iter"]) & set(costs["single"]))
            dp = [costs["single"][i]["publications"] - costs["iter"][i]["publications"] for i in common]
            dq = [costs["single"][i]["queries_distinct"] - costs["iter"][i]["queries_distinct"] for i in common]
            dt = [costs["single"][i].get("text_parts", 0) - costs["iter"][i].get("text_parts", 0) for i in common]
            print(f"\n`single` minus `iter`, per question ({len(common)} questions): publications "
                  f"{sum(dp) / len(dp):+.1f} (equal in {sum(1 for x in dp if x == 0)}), distinct queries "
                  f"{sum(dq) / len(dq):+.1f} (equal in {sum(1 for x in dq if x == 0)}), reading calls "
                  f"{sum(dt) / len(dt):+.1f} (total {sum(costs['single'][i].get('text_parts', 0) for i in common)} "
                  f"against {sum(costs['iter'][i].get('text_parts', 0) for i in common)})")

    if args.trace:
        traced = {n: {qid: r["ledger_trace"] for qid, r in recs.items() if r.get("ledger_trace") and qid in items}
                  for n, recs in systems.items()}
        traced = {n: t for n, t in traced.items() if t}

        def found(snapshot, qid, cand_only=False):
            genes = {g.upper() for g, _, c in snapshot["genes"] if c or not cand_only}
            return sum(1 for alt in gold_of[qid] if alt & genes)

        if traced:
            top = max(s["publications"] for t in traced.values() for tr in t.values() for s in tr)
            bins = list(range(12, top + 12, 12))
            print("\n## Correct genes in the ledger against publications read "
                  "(ledger; ledger candidates in brackets)\n")
            print("| publications read (up to) | " + " | ".join(traced) + " |")
            print("|---|" + "---|" * len(traced))
            for b in bins:
                cells = []
                for n, t in traced.items():
                    tot = cand = 0
                    for qid, tr in t.items():
                        snaps = [s for s in tr if s["publications"] <= b]
                        if snaps:                       # a question that stopped earlier keeps its last state
                            tot += found(snaps[-1], qid); cand += found(snaps[-1], qid, True)
                    cells.append(f"{tot} ({cand})")
                print(f"| {b} | " + " | ".join(cells) + " |")
            print(f"\nGold items: {sum(len(gold_of[q]) for q in items)}. A question that read fewer "
                  "publications keeps its last state in the later rows.")
            for n, t in traced.items():
                steps = []
                for tr in t.values():
                    for s in tr:
                        if s["step"] not in steps:
                            steps.append(s["step"])
                if not any(st.startswith("round") for st in steps):
                    continue
                print(f"\n## `{n}` by step (state after the step; a stopped question keeps its last state)\n")
                print("| step | questions that reached it | publications read (mean) | queries (mean) | "
                      "correct genes in ledger | as ledger candidates |")
                print("|---|---|---|---|---|---|")
                order = ["base"] + sorted((st for st in steps if st.startswith("round")),
                                          key=lambda x: int(x[5:]))
                for k, st in enumerate(order):
                    reached = tot = cand = pubs = qs = 0
                    for qid, tr in t.items():
                        upto = [s for s in tr if s["step"] in order[:k + 1]]
                        if not upto:
                            continue
                        reached += any(s["step"] == st for s in tr)
                        tot += found(upto[-1], qid); cand += found(upto[-1], qid, True)
                        pubs += upto[-1]["publications"]; qs += upto[-1]["queries"]
                    print(f"| {st} | {reached} | {pubs / len(t):.1f} | {qs / len(t):.1f} | {tot} | {cand} |")
        # where the papers behind the found gold genes came from
        print("\n## Source of the publications that support a found gold gene (ledger)\n")
        print("| system | gold genes in ledger | first pass only | targeted rounds only | both | "
              "round provenance of the supporting papers |")
        print("|---|---|---|---|---|---|")
        for n, recs in systems.items():
            tally, prov, total = defaultdict(int), defaultdict(int), 0
            for qid, rec in recs.items():
                if qid not in items or not rec.get("gene_ledger"):
                    continue
                stage_of = {}
                for e in rec.get("evidence_log", []):
                    if e.get("source") == "PubMed":
                        pm = (e.get("ref") or "").replace("PMID:", "").split("/")[0]
                        stage_of.setdefault(pm, set()).add(
                            "round" if str(e.get("stage", "")).startswith("reasoning_r") else "first")
                via = {str(d.get("pmid")): d.get("proposed_via", "") for d in rec.get("paper_digests", [])}
                for alt in gold_of[qid]:
                    srcs, pv = set(), set()
                    for e in rec["gene_ledger"]:
                        if e["gene"].upper() not in alt:
                            continue
                        for sref in e.get("supporting", []):
                            pm = str(sref.get("ref", "")).replace("PMID:", "").split("/")[0].split("#")[0]
                            if pm in stage_of:
                                srcs |= stage_of[pm]
                                if "round" in stage_of[pm] and via.get(pm):
                                    pv.add(via[pm].split(":")[0] + (":" + via[pm].split(":")[1] if via[pm].startswith("path") else ""))
                    if not srcs:
                        continue
                    total += 1
                    tally["both" if len(srcs) == 2 else next(iter(srcs))] += 1
                    for x in pv:
                        prov[x] += 1
            if total:
                print(f"| {n} | {total} | {tally['first']} | {tally['round']} | {tally['both']} | "
                      + (", ".join(f"{k} {v}" for k, v in sorted(prov.items())) or "-") + " |")

    if args.k_sweep:
        print("\n## Fixed candidate rule for other K (model text + risk_genes + K most confident "
              "ledger candidates)\n")
        print("| system | K | items named | questions with a named item | genes beyond old tables | "
              "confirmed by 2026 tables |")
        print("|---|---|---|---|---|---|")
        for n, recs in systems.items():
            if not any(r.get("gene_ledger") for r in recs.values()):
                continue
            for k in args.k_sweep:
                hit = tot = anyq = beyond_n = conf_n = 0
                for qid, rec in recs.items():
                    if qid not in items:
                        continue
                    cands = list(dict.fromkeys(e["gene"] for e in rec.get("gene_ledger", [])
                                               if e.get("candidate")))[:k]
                    view = dict(rec, generated_answer=rec.get("answer_model", rec.get("generated_answer", "")),
                                candidate_genes=cands)
                    rows, named = score_record(view, items[qid], vocab)
                    hit += sum(r["named"] for r in rows); tot += len(rows)
                    anyq += any(r["named"] for r in rows)
                    drug = items[qid]["bench_drug"]
                    beyond = {g for g in named if old_kb.association_detailed(g, drug) is None}
                    beyond_n += len(beyond)
                    conf_n += sum(1 for g in beyond
                                  if (new_kb.association_detailed(g, drug) or {}).get("assoc", "not associated")
                                  != "not associated")
                print(f"| {n} | {k} | {hit}/{tot} ({hit / max(tot, 1):.0%}) | {anyq} | {beyond_n} | "
                      f"{conf_n} ({conf_n / max(beyond_n, 1):.0%}) |")

    if args.items:
        names = list(per_q)
        print("\n## Per item (N = named, F = in fields, L = in ledger, C = ledger candidate, "
              "r = gold paper retrieved, R = gold paper read)\n")
        print("| drug | adverse reaction | gold | " + " | ".join(names) + " |")
        print("|---|---|---|" + "---|" * len(names))
        for qid, it in items.items():
            for j, x in enumerate(it["bench_gold"]):
                cells = []
                for n in names:
                    q = per_q[n].get(qid)
                    if q is None:
                        cells.append("(not run)")
                        continue
                    r = q["rows"][j]
                    cells.append("".join(c for c, k in (("N", "named"), ("F", "in_fields"), ("L", "in_ledger"),
                                                        ("C", "candidate"), ("r", "retrieved"), ("R", "read"))
                                         if r[k]) or "-")
                print(f"| {it['bench_drug']} | {it['bench_outcome']} | {'/'.join(x['genes'])} | "
                      + " | ".join(cells) + " |")


if __name__ == "__main__":
    main()
