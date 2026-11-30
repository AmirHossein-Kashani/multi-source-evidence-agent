"""The whole list of new genes that a run can give, scored by depth (docs/EXPERIMENT_LOG.md step 13).

    python eval_full_list.py --run results/holdout/v9_wide_2016/disc.jsonl \
        --all results/holdout/v9_wide_2016/disc_plain_all.jsonl \
        --questions dataset/ADR_DataSet_2016/holdout_questions.jsonl \
        --old-clinvar dataset/ADR_DataSet_2016/clinicalVariants.tsv \
        --old-rel dataset/ADR_DataSet_2016/relationships.tsv \
        [--paperqa name=<file> ...] [--depths 5 10 20 30 50 100] [--ci 5000] [--dump <file.jsonl>]

The answer of a run lists at most K genes (K = 20 in the frozen configuration), but its evidence
ledger holds many more genes that the old tables do not hold for the drug. This script scores
all of them, in one fixed order per question:

  tier 1  the list of the answer (`candidate_genes` of --run), in its order
  tier 2  the other candidates that have a supporting publication on the outcome of the
          question: the list of --all without the genes of tier 1, in its order (--all = the
          same run replayed with no list condition and no cut:
          replay_answer_step.py --judged trace --k 1000)
  tier 3  every other new gene of the ledger, most confident first

Per depth k (the first k genes of this order for every question): the number of genes, how many
of them today's tables confirm for the drug (a row that is not "not associated"), and how many
gold items they hold. The same three numbers per tier. A PaperQA2 answer is one point: the genes
beyond the old tables that its text names. No model call.

--mention <corpus root> adds a control without reading: every new gene whose symbol stands in
the text of a publication of the question (<root>/q<id>/*.txt, the files that
extbase/build_equal_corpus.py writes for PaperQA2: title, abstract, full text, tables), ordered
by the number of publications that name it (then by the number of mentions). It says what a
list of this length gives when no model reads the publications.
"""
import argparse
import json
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import eval_temporal_holdout as E                      # noqa: E402
import eval_ledger_ranking as R                        # noqa: E402
from pgx_kb import DEFAULT_REL, PharmGKBSearcher       # noqa: E402


def load(p):
    return {r["id"]: r for r in (json.loads(l) for l in open(p, encoding="utf-8") if l.strip())}


def full_list(rec, rec_all, drug, old_kb, new_kb):
    """[(gene, tier, confirmed, confidence, supporting publications)] of one question."""
    led = {x["gene"]: x for x in R.new_genes(rec, drug, old_kb, new_kb, set())}
    order, seen = [], set()

    def add(genes, tier):
        for g in genes:
            g = str(g).upper()
            if g in led and g not in seen:
                seen.add(g)
                order.append((g, tier))
    add(rec.get("candidate_genes") or [], 1)
    add((rec_all or {}).get("candidate_genes") or [], 2)
    add([g for g in led], 3)                             # new_genes: most confident first
    return [(g, t, led[g]["confirmed"], led[g]["conf"], led[g]["n_sup"]) for g, t in order]


def interval(qids, stat, B, seed=0):
    rng = random.Random(seed)
    vals = sorted(v for v in (stat([rng.choice(qids) for _ in qids]) for _ in range(B)) if v == v)
    if not vals:
        return float("nan"), float("nan")
    return vals[int(0.025 * len(vals))], vals[min(len(vals) - 1, int(0.975 * len(vals)))]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True)
    ap.add_argument("--all", default="", help="the run replayed with no condition and no cut (tier 2)")
    ap.add_argument("--questions", required=True)
    ap.add_argument("--old-clinvar", required=True)
    ap.add_argument("--old-rel", required=True)
    ap.add_argument("--paperqa", nargs="*", default=[], metavar="name=file")
    ap.add_argument("--depths", type=int, nargs="*", default=[5, 10, 20, 30, 50, 100])
    ap.add_argument("--ci", type=int, default=5000)
    ap.add_argument("--dump", default="", help="write every gene of the full list (one JSON line each)")
    ap.add_argument("--same-space", action="store_true",
                    help="our list holds only genes of the vocabulary (the genes that the scan of a text can see)")
    ap.add_argument("--symbols", default="", metavar="FILE", help="more symbols for the vocabulary (open gene space)")
    ap.add_argument("--mention", nargs="*", default=[], metavar="name=root",
                    help="control: new genes named in the publications of the question, no reading")
    args = ap.parse_args()

    items = {it["id"]: it for it in E.load(args.questions)}
    try:
        from mesh_terms import MeshVocab
        mesh = MeshVocab(online=False)
    except Exception:
        mesh = None
    old_kb = PharmGKBSearcher(args.old_clinvar, args.old_rel, vocab=mesh)
    new_kb = PharmGKBSearcher(vocab=mesh)
    vocab = {g.upper() for g in new_kb.gene_vocab if "," not in g}
    import csv
    with open(DEFAULT_REL, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            for n, t in ((r["Entity1_name"], r["Entity1_type"]), (r["Entity2_name"], r["Entity2_type"])):
                if t == "Gene":
                    vocab.add(n.strip().upper())
    vocab |= {g.upper() for it in items.values() for x in it["bench_gold"] for g in x["genes"]}
    if args.symbols:
        vocab |= E.more_symbols(args.symbols)
    E.SAME_SPACE = args.same_space

    run, run_all = load(args.run), (load(args.all) if args.all else {})
    qids = [q for q in items if q in run]
    n_items = sum(len(items[q]["bench_gold"]) for q in qids)
    lists = {q: [r for r in full_list(run[q], run_all.get(q), items[q]["bench_drug"], old_kb, new_kb)
                 if not args.same_space or r[0] in vocab] for q in qids}
    gold = {q: [[g.upper() for g in x["genes"]] for x in items[q]["bench_gold"]] for q in qids}

    def hits(q, genes):
        s = set(genes)
        return sum(1 for gs in gold[q] if any(g in s for g in gs))

    def cut(q, k=None, tier=None):
        rows = lists[q] if k is None else lists[q][:k]
        return [r for r in rows if tier is None or r[1] == tier]

    def mention_list(root, q):
        """New genes named in the files of the question, most publications first."""
        import glob
        from collections import Counter
        docs, total = Counter(), Counter()
        for path in glob.glob(os.path.join(root, f"q{q}", "*.txt")):
            found = Counter(t for t in E._SYM.findall(open(path, encoding="utf-8", errors="ignore").read()) if t in vocab)
            docs.update(found.keys())
            total.update(found)
        drug = items[q]["bench_drug"]
        out = []
        for g in sorted(docs, key=lambda g: (-docs[g], -total[g], g)):
            if old_kb.association_detailed(g, drug) is not None:
                continue
            ok = (new_kb.association_detailed(g, drug) or {}).get("assoc", "not associated") != "not associated"
            out.append((g, 0, ok, docs[g], total[g]))
        return out

    def line(name, sel):
        genes = sum(len(sel(q)) for q in qids)
        conf = sum(sum(r[2] for r in sel(q)) for q in qids)
        it = sum(hits(q, [r[0] for r in sel(q)]) for q in qids)

        def share(qs):
            n = sum(len(sel(q)) for q in qs)
            return sum(sum(r[2] for r in sel(q)) for q in qs) / n if n else float("nan")
        lo, hi = interval(qids, share, args.ci) if args.ci and genes else (float("nan"), float("nan"))
        s = f"{conf / genes:.0%} [{lo:.0%}, {hi:.0%}]" if genes else "-"
        print(f"| {name} | {genes} | {genes / len(qids):.1f} | {conf} | {s} | {it}/{n_items} ({it / n_items:.0%}) |")

    head = ("| {} | new genes | per question | confirmed by today's tables | confirmed share (95% interval) "
            "| gold items among them |\n|---|---|---|---|---|---|")
    print(f"# The whole list of new genes: {args.run}\n")
    print(f"{len(qids)} questions, {n_items} gold items. New gene = a gene of the ledger that the old tables do "
          f"not hold for the drug." + (" Gene space: the vocabulary of the scorer"
                                       + (" with the symbols of " + os.path.basename(args.symbols) if args.symbols else "")
                                       + " (--same-space)." if args.same_space else "") + "\n\n## By tier\n")
    print(head.format("part of the list"))
    line("tier 1: the list of the answer", lambda q: cut(q, tier=1))
    line("tier 2: other candidates on the outcome of the question", lambda q: cut(q, tier=2))
    line("tier 3: every other new gene of the ledger", lambda q: cut(q, tier=3))
    line("all", lambda q: cut(q))
    print("\n## By depth (the first k genes of the full order per question)\n")
    print(head.format("depth k"))
    for k in args.depths:
        line(f"first {k}", lambda q, k=k: cut(q, k))
    line("all", lambda q: cut(q))
    print("\n## Ranks in bands (does the order carry the correct genes to the front?)\n")
    print(head.format("ranks"))
    edges = [0] + args.depths
    for a, b in zip(edges, edges[1:]):
        line(f"{a + 1} to {b}", lambda q, a=a, b=b: lists[q][a:b])
    line(f"after {edges[-1]}", lambda q: lists[q][edges[-1]:])

    for spec in args.mention:
        name, root = spec.split("=", 1)
        ml = {q: mention_list(root, q) for q in qids}
        print(f"\n## Control without reading, `{name}`: new genes named in the publications of the question, "
              f"most publications first\n")
        print(head.format("depth k"))
        for k in args.depths:
            line(f"first {k}", lambda q, k=k: ml[q][:k])
        line("all", lambda q: ml[q])
        both = sum(len({r[0] for r in ml[q]} & {r[0] for r in lists[q]}) for q in qids)
        print(f"\nGenes of our full list that this control holds too: {both} of {sum(len(lists[q]) for q in qids)}.")

    if args.paperqa:
        print("\n## PaperQA2 answers, and our list at the same length per question\n")
        print("| system | new genes | confirmed | confirmed share | gold items | our first m genes: confirmed share "
              "| gold items | our list at the depth that gives PaperQA2's gold items |\n|---|---|---|---|---|---|---|---|")
        for spec in args.paperqa:
            name, path = spec.split("=", 1)
            pq = load(path)
            g_tot = c_tot = i_tot = og = oc = oi = 0
            for q in qids:
                if q not in pq:
                    continue
                drug = items[q]["bench_drug"]
                _, named = E.named_genes(pq[q], vocab)
                new = [g for g in named if old_kb.association_detailed(g, drug) is None]
                ok = [g for g in new
                      if (new_kb.association_detailed(g, drug) or {}).get("assoc", "not associated") != "not associated"]
                g_tot += len(new); c_tot += len(ok); i_tot += hits(q, new)
                mine = lists[q][:len(new)]
                og += len(mine); oc += sum(r[2] for r in mine); oi += hits(q, [r[0] for r in mine])
            # the smallest common depth at which our list holds as many gold items as PaperQA2
            need = next((k for k in range(1, 400)
                         if sum(hits(q, [r[0] for r in lists[q][:k]]) for q in qids) >= i_tot), None)
            at = ""
            if need:
                n = sum(len(lists[q][:need]) for q in qids)
                c = sum(sum(r[2] for r in lists[q][:need]) for q in qids)
                at = f"depth {need}: {n} genes, {c / n:.0%} confirmed"
            print(f"| {name} | {g_tot} | {c_tot} | {c_tot / g_tot:.0%} | {i_tot}/{n_items} | "
                  f"{oc / og:.0%} ({og} genes) | {oi}/{n_items} | {at or 'not reached'} |")

    if args.dump:
        with open(args.dump, "w", encoding="utf-8") as f:
            for q in qids:
                sup = {}
                for e in run[q].get("gene_ledger", []):
                    sup.setdefault(e["gene"].upper(), []).extend(
                        (s.get("ref") or "") for s in e.get("supporting", []) if not (s.get("ref") or "").startswith("ClinPGx"))
                for rank, (g, tier, ok, conf, n_sup) in enumerate(lists[q], 1):
                    f.write(json.dumps({"id": q, "drug": items[q]["bench_drug"], "outcome": items[q].get("bench_outcome", ""),
                                        "gene": g, "rank": rank, "tier": tier, "confirmed": bool(ok),
                                        "gold": any(g in gs for gs in gold[q]), "confidence": conf,
                                        "publications": sorted(set(sup.get(g, [])))}, ensure_ascii=False) + "\n")
        print(f"\n(full list written to {args.dump})")


if __name__ == "__main__":
    main()
