"""Add the tables to the PMC full texts of the disk cache (docs/HOLDOUT_PLAN.md section 11).

    python refresh_fulltext_tables.py [--cache dataset/fulltext_cache] [--limit N]

The cache files written before 2026-11-21 hold the paragraphs of an article and not its tables.
For every such file this script downloads the article again and stores the tables beside the
paragraphs; the paragraphs are not touched, so a run with the old reading step still reads the
text it read before. A file that already holds tables, and a "no open full text" file, are
skipped, so the script can be stopped and started again. Run it on the login node (it needs
NCBI); one request per article, at most two per second.
"""
import argparse
import glob
import importlib.util
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
os.environ.setdefault("AMG_NCBI_MIN_INTERVAL", "0.5")
os.environ.setdefault("LLM_BASE_URL", "http://127.0.0.1:1/v1")
sys.path.insert(0, HERE)
spec = importlib.util.spec_from_file_location("amg", os.path.join(HERE, "AMG-with-KG.py"))
amg = importlib.util.module_from_spec(spec)
spec.loader.exec_module(amg)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cache", default=os.path.join(HERE, "dataset", "fulltext_cache"))
    ap.add_argument("--limit", type=int, default=0)
    args = ap.parse_args()
    P = amg.PubMedSearcher(api_key=amg.PUBMED_API_KEY)
    files = sorted(glob.glob(os.path.join(args.cache, "*.json")))
    done = added = failed = with_rows = 0
    for path in files:
        try:
            with open(path, encoding="utf-8") as f:
                rec = json.load(f).get("record")
        except (OSError, ValueError):
            continue
        if not rec or rec.get("via") != "pmc_xml" or not rec.get("pmcid") or "tables" in rec:
            continue
        tables = P._pmc_tables(rec["pmcid"])
        done += 1
        if tables is None:
            failed += 1
        else:
            rec["tables"] = tables
            P._write_ft(path, os.path.basename(path)[:-5], rec)
            added += 1
            with_rows += bool(tables)
        if done % 100 == 0:
            print(f"[tables] {done} articles: {added} stored ({with_rows} with a table), {failed} failed", flush=True)
        if args.limit and done >= args.limit:
            break
    print(f"[tables] end: {done} articles, {added} stored ({with_rows} with a table), {failed} failed")


if __name__ == "__main__":
    main()
