"""Per-question PaperQA2 corpora that hold exactly the publications one of our runs read
(docs/HOLDOUT_PLAN.md 10.3: reading at equal publications).

    python extbase/build_equal_corpus.py --results results/holdout/v2_test/single.jsonl \
        --out /scratch/kashi77/ext_baselines/holdout_equal/v2_test_single \
        --abstracts /scratch/kashi77/ext_baselines/holdout/corpus_pubmed

For every question of the result file it writes <out>/q<id>/PMID_<pmid>.txt and
<out>/manifest_q<id>.csv. The result file does not list the publications that were read and
gave nothing relevant (`read_counts` only counts them), so the exact set that was read cannot
be rebuilt. Two sets bracket it (--scope):

  digested   the entries of `paper_digests`: publications in which our reading step found
             relevant text. A subset of what was read; it withholds from PaperQA2 whatever our
             reading step discarded.
  retrieved  every PubMed publication of `evidence_log`. A superset of what was read.

A file holds the title, the PMID line and the abstract. The cached PMC full text follows where
our run read the full text (digested: `source` other than "abstract"; retrieved: wherever the
full-text cache of our runs holds it), so PaperQA2 sees at least the text our reading step saw. Abstracts come from --abstracts folders (files of
build_pubmed_corpus.py) or from <out>/../abstract_pool, which this script fills from PubMed
for the publications that are in neither. Run it on the login node (it needs NCBI).
"""
import argparse
import csv
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_pubmed_corpus import HERE, efetch                         # noqa: E402
from build_paperqa_manifest import META                               # noqa: E402


def parse_file(path):
    """(title, journal, year, abstract) of a corpus file written by build_pubmed_corpus.py."""
    parts = open(path, encoding="utf-8").read().split("\n\n", 2)
    title = parts[0].strip()
    m = META.match(parts[1].strip()) if len(parts) > 1 else None
    journal, year = (m.group(2), m.group(3)) if m else ("", "")
    return title, journal, year, (parts[2].strip() if len(parts) > 2 else "")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--results", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--abstracts", nargs="*", default=[])
    ap.add_argument("--scope", choices=["digested", "retrieved"], default="digested")
    ap.add_argument("--fulltext-cache", default=os.path.join(HERE, "dataset", "fulltext_cache"))
    ap.add_argument("--titles", action="store_true",
                    help="a publication without abstract and full text gets a file with its title "
                         "(for runs with AMG_DIGEST_TITLE_ONLY=1)")
    ap.add_argument("--tables", action="store_true",
                    help="add every table of the cached full text (runs with the second reading step, "
                         "docs/HOLDOUT_PLAN.md 11.4 E5: that step reads up to six table parts per publication)")
    args = ap.parse_args()
    out = os.path.abspath(args.out)
    pool = os.path.join(os.path.dirname(out), "abstract_pool")
    os.makedirs(pool, exist_ok=True)
    os.makedirs(out, exist_ok=True)
    recs = [json.loads(l) for l in open(args.results, encoding="utf-8") if l.strip()]
    recs = [r for r in recs if r.get("generated_answer")]

    def find(pmid):
        for d in [pool] + args.abstracts:
            p = os.path.join(d, f"PMID_{pmid}.txt")
            if os.path.exists(p):
                return p
        return None

    def publications(r):
        """[(pmid, title, read as full text or None = take the cache)] in the order of the result file."""
        if args.scope == "digested":
            return [(str(d.get("pmid", "")), d.get("title", ""), d.get("source") != "abstract")
                    for d in r.get("paper_digests", [])]
        return [((e.get("ref") or "").replace("PMID:", "").split("/")[0].strip(), e.get("title", "") or "", None)
                for e in r.get("evidence_log", []) if e.get("source") == "PubMed"]

    need = sorted({p for r in recs for p, _, _ in publications(r) if p.isdigit() and not find(p)})
    if need:
        arts = efetch(need)
        for pmid, a in arts.items():
            with open(os.path.join(pool, f"PMID_{pmid}.txt"), "w", encoding="utf-8") as f:
                f.write(f"{a['title']}\n\nPMID: {pmid}. {a['journal']} ({a['year']}).\n\n{a['abstract']}\n")
        print(f"[equal] fetched {len(arts)} of {len(need)} abstracts that no folder held")

    summary = {}
    for r in recs:
        qdir = os.path.join(out, f"q{r['id']}")
        os.makedirs(qdir, exist_ok=True)
        for old in os.listdir(qdir):
            os.remove(os.path.join(qdir, old))
        rows, n_full, n_tab, n_title, no_text = [], 0, 0, 0, []
        seen = set()
        for pmid, dtitle, as_full in publications(r):
            if not pmid.isdigit() or pmid in seen:
                continue
            seen.add(pmid)
            src = find(pmid)
            title, journal, year, abstract = parse_file(src) if src else (dtitle, "", "", "")
            full = ""
            if as_full is not False:
                cpath = os.path.join(args.fulltext_cache, f"{pmid}.json")
                rec = (json.load(open(cpath)).get("record") if os.path.exists(cpath) else None) or {}
                paras = [p.get("text", "").strip() for p in rec.get("paragraphs", []) if p.get("text", "").strip()]
                if paras:
                    full = f"Full text ({rec.get('pmcid', 'PMC')}).\n\n" + "\n\n".join(paras)
                    n_full += 1
                    for t in (rec.get("tables") or []) if args.tables else []:
                        head = ". ".join(x for x in (t.get("label", ""), t.get("caption", "")) if x)
                        full += "\n\n" + "\n".join([head] + t.get("header", []) + t.get("rows", []) +
                                                    ([t["foot"]] if t.get("foot") else []))
                        n_tab += 1
            if not abstract and not full:
                # --titles: our run reads such a publication from its title
                # (AMG_DIGEST_TITLE_ONLY, plan 13.6), so PaperQA2 gets the title as its text
                if not (args.titles and len(title.split()) >= 4):
                    no_text.append(pmid)
                    continue
                n_title += 1
            path = os.path.join(qdir, f"PMID_{pmid}.txt")
            with open(path, "w", encoding="utf-8") as f:
                f.write(f"{title}\n\nPMID: {pmid}. {journal} ({year}).\n\n{abstract}\n" + (f"\n{full}\n" if full else ""))
            rows.append([path, title, journal, year, ""])
        with open(os.path.join(out, f"manifest_q{r['id']}.csv"), "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["file_location", "title", "journal", "year", "doi"])
            w.writerows(rows)
        summary[str(r["id"])] = {"publications": len(seen), "files": len(rows), "with_full_text": n_full,
                                 "tables": n_tab, "title_only": n_title,
                                 "read_by_our_run": (r.get("read_counts") or {}).get("publications"),
                                 "digested_by_our_run": len(r.get("paper_digests", [])),
                                 "without_text": no_text}
    json.dump({"results": os.path.abspath(args.results), "scope": args.scope, "tables": args.tables,
               "questions": summary},
              open(os.path.join(out, "equal_corpus.json"), "w"), indent=1)
    tot = lambda k: sum(s[k] for s in summary.values())                # noqa: E731
    print(f"[equal] {args.scope}: {len(summary)} questions -> {out}: {tot('files')} files for {tot('publications')} "
          f"publications ({tot('with_full_text')} with full text, {tot('tables')} tables, {tot('title_only')} with the title only; "
          f"{sum(len(s['without_text']) for s in summary.values())} without any text) | our run read {tot('read_by_our_run')}, digested {tot('digested_by_our_run')}")


if __name__ == "__main__":
    main()
