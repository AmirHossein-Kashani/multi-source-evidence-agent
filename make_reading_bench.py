"""Reading benchmark: publications that our runs retrieved, with the findings that the ClinPGx
curators annotated in them (docs/HOLDOUT_PLAN.md section 11).

    python make_reading_bench.py dev=<run>/iter.jsonl,<run>/single.jsonl update_dev=... \
        [--exclude <result file> ...] --out dataset/reading_bench/dev.jsonl

A row is one (question, publication) pair: a publication that at least one of the given result
files retrieved for the question (a PubMed entry of `evidence_log`), and for which ClinPGx holds
variant annotations with the drug of the question. `points` are the genes of the publication
whose annotations all have one direction: "pos" ("Associated with", significant) or "neg"
("Not associated with"). Genes with annotations of both directions are listed in `mixed` and
are not scored. The name before "=" is the question set (question ids start at 0 in every set).

--exclude: every publication that these result files retrieved is left out. It keeps the
publications of the test questions out of the set that the reading step is tuned on.

Nothing here reads a system's answer, so the file is the same for every reading step.
"""
import argparse
import collections
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import eval_stance_agreement as E                    # noqa: E402
from pgx_kb import _norm                             # noqa: E402


def retrieved(rec):
    out = []
    for e in rec.get("evidence_log", []):
        if e.get("source") == "PubMed":
            p = (e.get("ref") or "").replace("PMID:", "").split("/")[0]
            if p and p not in out:
                out.append(p)
    for p in [str(x) for x in rec.get("read_pmids", [])] + [str(d.get("pmid", "")) for d in rec.get("paper_digests", [])]:
        if p and p not in out:
            out.append(p)
    return out


def rows_of(path):
    with open(path, encoding="utf-8") as f:
        return [json.loads(l) for l in f if l.strip()]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("sets", nargs="+", help="set=file[,file ...]")
    ap.add_argument("--exclude", nargs="*", default=[])
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    ann = E.annotations()
    by_paper = collections.defaultdict(set)
    for (p, g, d) in ann:
        by_paper[(p, d)].add(g)
    banned = set()
    for path in args.exclude:
        for rec in rows_of(path):
            banned.update(retrieved(rec))
    pairs, dropped = {}, 0
    for spec in args.sets:
        name, paths = spec.split("=", 1)
        for path in paths.split(","):
            for rec in rows_of(path):
                if not rec.get("generated_answer"):
                    continue
                drug = _norm(rec.get("bench_drug", ""))
                digested = {str(d.get("pmid", "")) for d in rec.get("paper_digests", [])}
                for pmid in retrieved(rec):
                    genes = by_paper.get((pmid, drug))
                    if not genes:
                        continue
                    if pmid in banned:
                        dropped += 1
                        continue
                    points, mixed = [], []
                    for g in sorted(genes):
                        st = {x[0] for x in ann[(pmid, g, drug)]}
                        if st in ({"pos"}, {"neg"}):
                            points.append({"gene": g, "gold": st.pop()})
                        elif "pos" in st and "neg" in st:
                            mixed.append(g)
                    if not points:
                        continue
                    row = pairs.setdefault((name, rec["id"], pmid), {
                        "set": name, "qid": rec["id"], "question": rec["question"],
                        "bench_drug": rec.get("bench_drug", ""), "bench_outcome": rec.get("bench_outcome", ""),
                        "pmid": pmid, "points": points, "mixed": mixed, "digested_by": []})
                    if pmid in digested:
                        row["digested_by"].append(os.path.relpath(path, HERE))
    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    out = [pairs[k] for k in sorted(pairs, key=lambda k: (k[0], k[1], k[2]))]
    with open(args.out, "w", encoding="utf-8") as f:
        for r in out:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    n_pos = sum(1 for r in out for p in r["points"] if p["gold"] == "pos")
    n_neg = sum(1 for r in out for p in r["points"] if p["gold"] == "neg")
    stats = {"pairs": len(out), "publications": len({r["pmid"] for r in out}),
             "questions": len({(r["set"], r["qid"]) for r in out}),
             "points": n_pos + n_neg, "positive": n_pos, "negative": n_neg,
             "pairs_left_out_by_exclude": dropped, "sets": args.sets, "exclude": args.exclude}
    with open(os.path.splitext(args.out)[0] + "_stats.json", "w", encoding="utf-8") as f:
        json.dump(stats, f, indent=1)
    print(json.dumps(stats, indent=1))


if __name__ == "__main__":
    main()
