"""Run the reading step alone on the pairs of a reading benchmark (docs/HOLDOUT_PLAN.md
section 11): no search, no ledger, no answer.

    python run_reading_bench.py --pairs dataset/reading_bench/dev.jsonl --out <folder>/<reader>.jsonl

The reading step is the one of the pipeline (`_digest_papers`: download or cache, text parts,
one model call per part through the worker pool, merge), with the switches of the environment
(AMG_DIGEST_TABLES, AMG_DIGEST_PROMPT, AMG_DIGEST_MAX_BATCHES, ...). One output row per pair:
the digest record of the publication for that question, or null when the reading step kept
nothing. Rows that are already in the output file are skipped, so a job can be run again.
"""
import argparse
import collections
import importlib.util
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pairs", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--limit", type=int, default=0, help="first N questions only (test)")
    args = ap.parse_args()
    spec = importlib.util.spec_from_file_location("amg_kg", os.path.join(HERE, "AMG-with-KG.py"))
    amg = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(amg)
    S = amg.AMG_RAG_System(use_openai=True, openai_key=os.environ.get("OPENAI_API_KEY", "ollama"))
    with open(args.pairs, encoding="utf-8") as f:
        pairs = [json.loads(l) for l in f if l.strip()]
    done = set()
    if os.path.exists(args.out):
        with open(args.out, encoding="utf-8") as f:
            done = {(r["set"], r["qid"], r["pmid"]) for r in map(json.loads, filter(str.strip, f))}
    groups = collections.OrderedDict()
    for p in pairs:
        if (p["set"], p["qid"], p["pmid"]) not in done:
            groups.setdefault((p["set"], p["qid"]), []).append(p)
    if args.limit:
        groups = collections.OrderedDict(list(groups.items())[:args.limit])
    todo = sorted({p["pmid"] for g in groups.values() for p in g})
    print(f"[readbench] {len(pairs)} pairs, {len(done)} done, {sum(map(len, groups.values()))} to read "
          f"in {len(groups)} questions; reader: tables={int(S.digest_tables)} prompt={S.digest_prompt} "
          f"parts<={S.digest_max_batches} genes<={S.digest_max_genes} workers={S.llm_workers}", flush=True)
    for i in range(0, len(todo), 100):                     # titles and abstracts, 100 per request
        S.pubmed.fetch_by_pmids(todo[i:i + 100])
    S.digest_max_papers = 10 ** 6
    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    t_all, calls = time.monotonic(), 0
    with open(args.out, "a", encoding="utf-8") as out:
        for (name, qid), group in groups.items():
            papers = [{"pmid": p["pmid"],
                       "title": (S.pubmed._article_cache.get(p["pmid"]) or {}).get("title", "")}
                      for p in group]
            S._digest_cache, S.paper_digests, S._n_text_parts = {}, [], 0
            S._papers_for_digest = lambda papers=papers: papers
            t0 = time.monotonic()
            S._digest_papers(group[0]["question"])
            calls += S._n_text_parts
            for p in group:
                out.write(json.dumps({"set": name, "qid": qid, "pmid": p["pmid"],
                                      "read": p["pmid"] in S._digest_cache,
                                      "digest": S._digest_cache.get(p["pmid"])}, ensure_ascii=False) + "\n")
            out.flush()
            print(f"[readbench] {name} q{qid}: {len(group)} publications, {S._n_text_parts} reading calls, "
                  f"{time.monotonic() - t0:.0f} s", flush=True)
    print(f"[readbench] end: {calls} reading calls in {time.monotonic() - t_all:.0f} s -> {args.out}")


if __name__ == "__main__":
    main()
