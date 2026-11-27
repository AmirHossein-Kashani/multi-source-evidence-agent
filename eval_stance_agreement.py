"""Does the reading step record the direction of a publication's finding as the ClinPGx curators
did? (docs/HOLDOUT_PLAN.md 10.4a)

    python eval_stance_agreement.py iter=<run>/iter.jsonl[,<other run>/iter.jsonl] single=... [--ci 5000]

A data point is a digested publication of a result and a gene for which ClinPGx holds variant
annotations of that publication with the drug of the question, all of one stance:
positive ("Associated with", significant) or negative ("Not associated with"). The result
files before 2026-11-21 list only the publications in which the reading step found relevant
text (`paper_digests`), so "read" means "digested" here.

Stance of the reading step for the gene: supported (in `genes_supported`), refuted (in
`genes_refuted`), both, or not extracted. Three views of the ClinPGx side:

  all            every annotation of the publication for the gene and the drug  (the plan's view)
  toxicity       Toxicity annotations only (every question asks about an adverse reaction)
  same reaction  Toxicity annotations whose adverse reaction is that of the question

Intervals: 95% percentile, cluster bootstrap over questions.
"""
import argparse
import collections
import csv
import json
import os
import random
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import make_temporal_holdout as M                    # noqa: E402
from pgx_kb import _norm                             # noqa: E402

VAR_DRUG = os.path.join(M.TABLES, "variantAnnotations", "var_drug_ann.tsv")


def sym(g):
    return re.sub(r"\*.*$", "", str(g).strip().upper())


def stance(r):
    a, s = r["Is/Is Not associated"].strip(), r["Significance"].strip()
    if a == "Not associated with":
        return "neg"
    return "pos" if a == "Associated with" and s == "yes" else "other"


def annotations():
    """(pmid, GENE, drug) -> [(stance, is toxicity, adverse reaction or '')]"""
    csv.field_size_limit(10 ** 9)
    ann = collections.defaultdict(list)
    for path in (M.VAR_PHENO, VAR_DRUG):
        with open(path, newline="", encoding="utf-8") as f:
            for r in csv.DictReader(f, delimiter="\t"):
                tox = "Toxicity" in r["Phenotype Category"]
                eff = [m.group(2).strip() for m in M._PHENO.finditer(r.get("Phenotype") or "") if m.group(1) == "Side Effect"]
                out = M.OUTCOME_NAMES.get(_norm(eff[0]), _norm(eff[0])) if eff else ""
                for d in [_norm(x) for x in r["Drug(s)"].split(",") if x.strip()]:
                    for g in [x.strip().upper() for x in r["Gene"].split(",") if x.strip()]:
                        ann[(r["PMID"].strip(), g, d)].append((stance(r), tox, out))
    return ann


def points(files, ann, by_paper):
    """[(cluster key, view, ClinPGx stance, system stance)]; by_paper: (pmid, drug) -> genes with an annotation"""
    out = []
    for fi, path in enumerate(files):
        for line in open(path, encoding="utf-8"):
            if not line.strip():
                continue
            rec = json.loads(line)
            if not rec.get("generated_answer"):
                continue
            drug, outcome = _norm(rec.get("bench_drug", "")), _norm(rec.get("bench_outcome", ""))
            for d in rec.get("paper_digests", []):
                pmid = str(d.get("pmid", ""))
                sup = {sym(g) for g in d.get("genes_supported", [])}
                ref = {sym(g) for g in d.get("genes_refuted", [])}
                for g in by_paper.get((pmid, drug), ()):
                    lst = ann[(pmid, g, drug)]
                    mine = "both" if g in sup and g in ref else "sup" if g in sup else "ref" if g in ref else "none"
                    for view, sel in (("all", lst), ("toxicity", [x for x in lst if x[1]]),
                                      ("same reaction", [x for x in lst if x[1] and x[2] == outcome])):
                        st = {x[0] for x in sel}
                        if st in ({"pos"}, {"neg"}):
                            out.append(((fi, rec["id"]), view, st.pop(), mine))
    return out


def summarise(pts):
    n = len(pts)
    ext = [p for p in pts if p[3] in ("sup", "ref")]
    agree = sum(1 for p in ext if (p[2], p[3]) in (("pos", "sup"), ("neg", "ref")))
    neg = [p for p in pts if p[2] == "neg"]
    said_ref = [p for p in pts if p[3] == "ref"]
    return {"n": n, "pos": sum(1 for p in pts if p[2] == "pos"), "neg": len(neg),
            "extracted": len(ext) + sum(1 for p in pts if p[3] == "both"), "both": sum(1 for p in pts if p[3] == "both"),
            "clear": len(ext), "agree": agree,
            "always_pos": sum(1 for p in ext if p[2] == "pos"),
            "neg_ref": sum(1 for p in neg if p[3] == "ref"), "neg_sup": sum(1 for p in neg if p[3] == "sup"),
            "pos_ref": sum(1 for p in pts if p[2] == "pos" and p[3] == "ref"),
            "said_ref": len(said_ref), "said_ref_right": sum(1 for p in said_ref if p[2] == "neg")}


def ratio(a, b):
    return a / b if b else float("nan")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("systems", nargs="+", help="name=file[,file ...]")
    ap.add_argument("--ci", type=int, default=5000, metavar="B")
    ap.add_argument("--seed", type=int, default=0)
    args = ap.parse_args()
    ann = annotations()
    by_paper = collections.defaultdict(set)
    for (p, g, d) in ann:
        by_paper[(p, d)].add(g)
    print("## Stance of the reading step against the ClinPGx annotation of the same publication\n")
    print("| system | view | data points (positive / negative) | gene extracted | agreement among extracted | 95% interval | "
          "\"always positive\" | negative recorded as refuted (recall) | 95% interval | negative recorded as supported | "
          "refuted records that ClinPGx calls negative (precision) | 95% interval | positive recorded as refuted |")
    print("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for spec in args.systems:
        name, paths = spec.split("=", 1)
        pts = points(paths.split(","), ann, by_paper)
        for view in ("all", "toxicity", "same reaction"):
            vp = [p for p in pts if p[1] == view]
            if not vp:
                continue
            s = summarise(vp)
            by = collections.defaultdict(list)
            for p in vp:
                by[p[0]].append(p)
            keys = sorted(by)

            def ci(f):
                rng = random.Random(args.seed)
                vals = []
                for _ in range(args.ci):
                    t = summarise([p for k in (rng.choice(keys) for _ in keys) for p in by[k]])
                    x = f(t)
                    if x == x:
                        vals.append(x)
                vals.sort()
                return f"[{vals[int(0.025 * len(vals))]:.2f}, {vals[min(len(vals) - 1, int(0.975 * len(vals)))]:.2f}]" if vals else "-"
            print(f"| {name} | {view} | {s['n']} ({s['pos']} / {s['neg']}) | {s['extracted']}/{s['n']} ({ratio(s['extracted'], s['n']):.0%}) | "
                  f"{s['agree']}/{s['clear']} ({ratio(s['agree'], s['clear']):.0%}) | {ci(lambda t: ratio(t['agree'], t['clear']))} | "
                  f"{ratio(s['always_pos'], s['clear']):.0%} | "
                  f"{s['neg_ref']}/{s['neg']} ({ratio(s['neg_ref'], s['neg']):.0%}) | {ci(lambda t: ratio(t['neg_ref'], t['neg']))} | "
                  f"{s['neg_sup']}/{s['neg']} ({ratio(s['neg_sup'], s['neg']):.0%}) | "
                  f"{s['said_ref_right']}/{s['said_ref']} ({ratio(s['said_ref_right'], s['said_ref']):.0%}) | "
                  f"{ci(lambda t: ratio(t['said_ref_right'], t['said_ref']))} | "
                  f"{s['pos_ref']}/{s['pos']} ({ratio(s['pos_ref'], s['pos']):.0%}) |")
    print("\n\"Extracted\" counts a gene that the digest lists on either side; a gene listed on both sides is left out of "
          "the agreement. \"Always positive\" is the agreement of a reader that calls every extracted gene supported.")


if __name__ == "__main__":
    main()
