"""Search and reading budget each saved run actually used (paper: budget table in Setup).

Per question: targeted queries issued in the search rounds, distinct PubMed records in the
retrieval log (retrieved publications), and papers read by the digest step (digested
publications). Configured limits live in run_bench_alliance.bash; this reports consumption.

    python eval_budget_use.py name=results/<file>.jsonl [...]
"""
import json
import statistics as st
import sys


def pmids(rec):
    out = set()
    for e in rec.get("evidence_log") or []:
        ref = str(e.get("ref", ""))
        if ref.startswith("PMID:"):
            out.add(ref.split("/")[0].split("#")[0])
    return out


def main():
    print("| run | items | questions with a targeted round | targeted queries (mean, max) | "
          "retrieved publications (mean) | digested publications (mean, max) |")
    print("|---|---|---|---|---|---|")
    for arg in sys.argv[1:]:
        name, path = arg.split("=", 1)
        recs = [json.loads(l) for l in open(path, encoding="utf-8") if l.strip()]
        rounds = [len(r.get("search_rounds") or []) for r in recs]
        queries = [sum(len(rd.get("queries") or []) for rd in (r.get("search_rounds") or [])) for r in recs]
        retrieved = [len(pmids(r)) for r in recs]
        digested = [len(r.get("paper_digests") or []) for r in recs]
        print(f"| {name} | {len(recs)} | {sum(1 for x in rounds if x)} | "
              f"{st.mean(queries):.1f}, {max(queries)} | {st.mean(retrieved):.1f} | "
              f"{st.mean(digested):.1f}, {max(digested)} |")


if __name__ == "__main__":
    main()
