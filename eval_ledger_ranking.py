"""Does the evidence ledger rank the genes that curators accepted later? (docs/HOLDOUT_PLAN.md 10.1, 10.2)

    python eval_ledger_ranking.py iter=<run>/iter.jsonl single=<run>/single.jsonl \
        [--paperqa <run>/paperqa_fixed.jsonl] [--pair iter single] [--ci 5000] \
        [--questions Q --old-clinvar C --old-rel R]          # development slice

Population: per question, the genes of `gene_ledger` that the OLD tables do not hold for the
drug (exact or class). One entry per gene: confidence of its most confident group; candidate
when any group is one; supporting publications counted over all its groups. A gene is
*confirmed* when today's tables hold a row for it and the drug that is not "not associated".

  R1  confirmed share of the candidates minus that of the other new ledger genes
  R2  area under the ROC curve of the confidence (confirmed against unconfirmed, pooled)
  R3  the same area for the number of supporting publications, and R2 - R3
  R4  equal list length against PaperQA2: the m(q) most confident new ledger genes, where m(q)
      is the number of genes beyond the old tables in the PaperQA2 answer to question q
  V1  confirmed share among the k most confident new ledger genes per question, first system
      of --pair minus the second (k = 3; 1 and 5 beside it)

Intervals: 95% percentile, cluster bootstrap over questions; differences paired on questions.
"""
import argparse
import csv
import os
import random
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import eval_temporal_holdout as E                      # noqa: E402
from pgx_kb import DEFAULT_REL, PharmGKBSearcher       # noqa: E402


def auc(scores, labels):
    """Mann-Whitney area (ties count one half); None when one class is empty."""
    s, y = np.asarray(scores, float), np.asarray(labels, bool)
    n_pos, n_neg = int(y.sum()), int((~y).sum())
    if not n_pos or not n_neg:
        return None
    _, inv, cnt = np.unique(s, return_inverse=True, return_counts=True)
    rank = (np.cumsum(cnt) - (cnt - 1) / 2.0)[inv]
    return float((rank[y].sum() - n_pos * (n_pos + 1) / 2.0) / (n_pos * n_neg))


def new_genes(rec, drug, old_kb, new_kb, gold):
    """New ledger genes of one result, most confident first (ties in ledger order)."""
    best, cand, sup = {}, set(), {}
    for e in rec.get("gene_ledger", []):
        g = e["gene"].upper()
        if g not in best or e["confidence"] > best[g]:
            best[g] = e["confidence"]
        if e.get("candidate"):
            cand.add(g)
        sup.setdefault(g, set()).update(
            (s.get("ref") or "").split("#")[0].split("/")[0] for s in e.get("supporting", [])
            if not (s.get("ref") or "").startswith("ClinPGx"))
    out = []
    for g, c in best.items():                           # dict order = first appearance in the ledger
        if old_kb.association_detailed(g, drug) is not None:
            continue
        ok = (new_kb.association_detailed(g, drug) or {}).get("assoc", "not associated") != "not associated"
        out.append({"gene": g, "conf": c, "cand": g in cand, "n_sup": len(sup[g] - {""}),
                    "confirmed": ok, "gold": g in gold})
    out.sort(key=lambda x: -x["conf"])                  # stable: ties keep the ledger order
    return out


def share(rows, key=None):
    rows = [r for r in rows if key is None or key(r)]
    return (sum(r["confirmed"] for r in rows), len(rows))


def frac(pair):
    return pair[0] / pair[1] if pair[1] else float("nan")


def boot(qids, stat, B, seed):
    """Percentile interval of stat(list of question ids); resamples with an undefined value are dropped."""
    rng = random.Random(seed)
    vals = []
    for _ in range(B):
        v = stat([rng.choice(qids) for _ in qids])
        if v is not None and v == v:
            vals.append(v)
    if not vals:
        return float("nan"), float("nan"), float("nan")
    vals.sort()
    lo, hi = vals[int(0.025 * len(vals))], vals[min(len(vals) - 1, int(0.975 * len(vals)))]
    p = 2 * min(sum(v <= 0 for v in vals), sum(v >= 0 for v in vals)) / len(vals)
    return lo, hi, min(1.0, p)


def fmt(v, lo, hi, p=None, sign=False):
    s = f"{v:+.2f}" if sign else f"{v:.2f}"
    s += f" | [{lo:+.2f}, {hi:+.2f}]" if sign else f" | [{lo:.2f}, {hi:.2f}]"
    return s + (f" | {p:.3f}" if p is not None else "")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("systems", nargs="+", help="name=results.jsonl")
    ap.add_argument("--questions", default=os.path.join(E.HOLD, "holdout_questions.jsonl"))
    ap.add_argument("--old-clinvar", default=os.path.join(E.HOLD, "clinicalVariants.tsv"))
    ap.add_argument("--old-rel", default=os.path.join(E.HOLD, "relationships.tsv"))
    ap.add_argument("--paperqa", default="", help="PaperQA2 result file for R4")
    ap.add_argument("--pair", nargs=2, default=["iter", "single"], metavar=("A", "B"))
    ap.add_argument("--answer-order", action="store_true",
                    help="R4 takes the first m genes of the answer's candidate list (`candidate_genes`, in its "
                         "order) instead of the m most confident new ledger genes (docs/HOLDOUT_PLAN.md 12)")
    ap.add_argument("--ci", type=int, default=5000, metavar="B")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--same-space", action="store_true",
                    help="our lists hold only genes of the vocabulary, as the scan of the PaperQA2 text does "
                         "(eval_temporal_holdout.py --same-space)")
    ap.add_argument("--symbols", default="", metavar="FILE", help="more symbols for the vocabulary (open gene space)")
    args = ap.parse_args()

    items = {it["id"]: it for it in E.load(args.questions)}
    try:
        from mesh_terms import MeshVocab
        mesh = MeshVocab(online=False)
    except Exception:
        mesh = None
    old_kb = PharmGKBSearcher(args.old_clinvar, args.old_rel, vocab=mesh)
    new_kb = PharmGKBSearcher(vocab=mesh)
    vocab = {g.upper() for g in new_kb.gene_vocab if "," not in g}        # as in eval_temporal_holdout
    with open(DEFAULT_REL, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            for n, t in ((r["Entity1_name"], r["Entity1_type"]), (r["Entity2_name"], r["Entity2_type"])):
                if t == "Gene":
                    vocab.add(n.strip().upper())
    vocab |= {g.upper() for it in items.values() for x in it["bench_gold"] for g in x["genes"]}
    if args.symbols:
        vocab |= E.more_symbols(args.symbols)
    E.SAME_SPACE = args.same_space
    gold_of = {q: {g.upper() for x in it["bench_gold"] for g in x["genes"]} for q, it in items.items()}

    data = {}                                           # system -> qid -> [new genes]
    answer = {}                                         # system -> qid -> the answer's candidates, in its order
    for spec in args.systems:
        name, path = spec.split("=", 1)
        recs = {r["id"]: r for r in E.load(path) if r.get("generated_answer")}
        data[name] = {q: [r for r in new_genes(recs[q], items[q]["bench_drug"], old_kb, new_kb, gold_of[q])
                          if not args.same_space or r["gene"] in vocab]
                      for q in items if q in recs}
        answer[name] = {}
        for q, rows in data[name].items():
            by = {r["gene"]: r for r in rows}
            order = list(dict.fromkeys(str(g).upper() for g in recs[q].get("candidate_genes") or []))
            answer[name][q] = [by[g] for g in order if g in by]
    n_items = sum(len(it["bench_gold"]) for it in items.values())
    print(f"## Ledger ranking of new genes: {len(items)} questions, {n_items} gold items "
          f"(cluster bootstrap over questions, B={args.ci})\n")

    # ---- R1 -------------------------------------------------------------------------------
    print("### R1. Confirmed share: ledger candidates against the other new ledger genes\n")
    print("| system | new genes in the ledger | confirmed | candidates confirmed | others confirmed | "
          "difference | 95% interval | p |\n|---|---|---|---|---|---|---|---|")
    for name, d in data.items():
        qids = sorted(d)
        allr = [r for q in qids for r in d[q]]
        c, o = share(allr, lambda r: r["cand"]), share(allr, lambda r: not r["cand"])

        def stat(qs, d=d):
            rows = [r for q in qs for r in d[q]]
            a, b = share(rows, lambda r: r["cand"]), share(rows, lambda r: not r["cand"])
            return frac(a) - frac(b) if a[1] and b[1] else None
        lo, hi, p = boot(qids, stat, args.ci, args.seed)
        t = share(allr)
        print(f"| {name} | {t[1]} | {t[0]} ({frac(t):.0%}) | {c[0]}/{c[1]} ({frac(c):.0%}) | "
              f"{o[0]}/{o[1]} ({frac(o):.0%}) | {fmt(frac(c) - frac(o), lo, hi, p, sign=True)} |")

    # ---- R2, R3 ---------------------------------------------------------------------------
    print("\n### R2, R3. Area under the ROC curve (confirmed against unconfirmed new ledger genes)\n")
    print("| system | confidence (R2) | 95% interval | supporting publications (R3) | 95% interval | "
          "R2 - R3 | 95% interval | p |\n|---|---|---|---|---|---|---|---|")
    for name, d in data.items():
        qids = sorted(d)

        def a_of(qs, key, d=d):
            rows = [r for q in qs for r in d[q]]
            return auc([r[key] for r in rows], [r["confirmed"] for r in rows])

        def diff(qs):
            a, b = a_of(qs, "conf"), a_of(qs, "n_sup")
            return None if a is None or b is None else a - b
        a2, a3 = a_of(qids, "conf"), a_of(qids, "n_sup")
        l2, h2, _ = boot(qids, lambda qs: a_of(qs, "conf"), args.ci, args.seed)
        l3, h3, _ = boot(qids, lambda qs: a_of(qs, "n_sup"), args.ci, args.seed)
        ld, hd, pd = boot(qids, diff, args.ci, args.seed)
        print(f"| {name} | {fmt(a2, l2, h2)} | {fmt(a3, l3, h3)} | {fmt(a2 - a3, ld, hd, pd, sign=True)} |")

    # ---- V1 -------------------------------------------------------------------------------
    A, B_ = args.pair
    if A in data and B_ in data:
        print(f"\n### V1. Confirmed share among the k most confident new ledger genes per question: "
              f"`{A}` minus `{B_}`\n")
        print(f"| k | {A} | {B_} | difference | 95% interval | p |\n|---|---|---|---|---|---|")
        qids = sorted(set(data[A]) & set(data[B_]))
        for k in (3, 1, 5):
            def top(name, qs, k=k):
                return share([r for q in qs for r in data[name][q][:k]])
            a, b = top(A, qids), top(B_, qids)

            def stat(qs, k=k):
                x, y = top(A, qs), top(B_, qs)
                return frac(x) - frac(y) if x[1] and y[1] else None
            lo, hi, p = boot(qids, stat, args.ci, args.seed)
            print(f"| {k} | {a[0]}/{a[1]} ({frac(a):.0%}) | {b[0]}/{b[1]} ({frac(b):.0%}) | "
                  f"{fmt(frac(a) - frac(b), lo, hi, p, sign=True)} |")

    # ---- R4 -------------------------------------------------------------------------------
    if args.paperqa:
        pq = {r["id"]: r for r in E.load(args.paperqa) if r.get("generated_answer")}
        pq_new = {}
        for q, it in items.items():
            if q not in pq:
                continue
            _, named = E.named_genes(pq[q], vocab)
            drug = it["bench_drug"]
            beyond = sorted(g for g in named if old_kb.association_detailed(g, drug) is None)
            pq_new[q] = [{"gene": g, "gold": g in gold_of[q],
                          "confirmed": (new_kb.association_detailed(g, drug) or {}).get("assoc", "not associated")
                          != "not associated"} for g in beyond]

        def gold_hits(q, genes):
            gs = {r["gene"] for r in genes}
            return sum(1 for x in items[q]["bench_gold"] if any(g.upper() in gs for g in x["genes"]))
        print("\n### R4. Equal list length against PaperQA2 (per question the "
              + ("first m genes of the answer's candidate list" if args.answer_order
                 else "m most confident new ledger genes") + ", m = new genes in the PaperQA2 answer)\n")
        print("| system | genes in the lists | confirmed | gold items among them | confirmed share minus "
              "PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |")
        print("|---|---|---|---|---|---|---|---|---|---|")
        qall = sorted(pq_new)
        pc = share([r for q in qall for r in pq_new[q]])
        ph = sum(gold_hits(q, pq_new[q]) for q in qall)
        print(f"| paperqa | {pc[1]} | {pc[0]} ({frac(pc):.0%}) | {ph}/{n_items} | (reference) | | | | | |")
        for name, d in (answer if args.answer_order else data).items():
            qids = sorted(set(d) & set(pq_new))
            ours = {q: d[q][:len(pq_new[q])] for q in qids}
            oc = share([r for q in qids for r in ours[q]])
            oh = sum(gold_hits(q, ours[q]) for q in qids)

            def s_conf(qs, ours=ours):
                a, b = share([r for q in qs for r in ours[q]]), share([r for q in qs for r in pq_new[q]])
                return frac(a) - frac(b) if a[1] and b[1] else None

            def s_gold(qs, ours=ours):
                n = sum(len(items[q]["bench_gold"]) for q in qs)
                return (sum(gold_hits(q, ours[q]) for q in qs) - sum(gold_hits(q, pq_new[q]) for q in qs)) / n
            l1, h1, p1 = boot(qids, s_conf, args.ci, args.seed)
            l2, h2, p2 = boot(qids, s_gold, args.ci, args.seed)
            print(f"| {name} | {oc[1]} | {oc[0]} ({frac(oc):.0%}) | {oh}/{n_items} | "
                  f"{fmt(frac(oc) - frac(pc), l1, h1, p1, sign=True)} | "
                  f"{fmt((oh - ph) / n_items, l2, h2, p2, sign=True)} |")
        print("\nA setup whose ledger holds fewer than m new genes for a question gives a shorter list there.")


if __name__ == "__main__":
    main()
