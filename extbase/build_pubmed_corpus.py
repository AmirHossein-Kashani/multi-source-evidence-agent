"""Build a local PubMed abstract corpus for the external baselines (PaperQA2, LightRAG).

The open-source PaperQA2 agent and LightRAG answer over a LOCAL document set, so each gets
the same corpus: for every drug / gene named in the benchmark questions, the top PubMed
abstracts for "<term> AND (pharmacogenomic OR pharmacogenetic OR polymorphism OR genotype
OR variant)" plus, for the masked-recovery drugs, "<drug> AND <outcome>". PubMed's own search
is used, as in our pipeline; no ClinPGx information enters the corpus.

    python extbase/build_pubmed_corpus.py --out /scratch/kashi77/ext_baselines/corpus_pubmed \
        --per-term 80

Writes one UTF-8 text file per article (PMID_<id>.txt: title, journal/year, abstract) and
corpus_manifest.json (term -> PMIDs), written next to the corpus directory. Resume-safe.

Temporal hold-out (its own corpus; give it its own parent folder, because the manifest and the
PaperQA2 index are written next to the corpus):

    python extbase/build_pubmed_corpus.py --out /scratch/kashi77/ext_baselines/holdout/corpus_pubmed \
        --holdout-questions dataset/ADR_DataSet_2022/holdout_questions.jsonl \
        --pmids-from results/holdout/v2_test/iter.jsonl results/holdout/v2_test/single.jsonl ...

The terms then come from the hold-out questions only (drug, drug + outcome), and every
publication that the given result files retrieved (PubMed entries of their `evidence_log`)
is added as an abstract: the baseline can then read everything our pipelines were able to read.
"""
import argparse
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request
from xml.etree import ElementTree as ET

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EUTILS = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"
PGX = "(pharmacogenomic OR pharmacogenetic OR polymorphism OR genotype OR variant OR allele)"
_last = 0.0


def _get(endpoint, params):
    global _last
    wait = 0.4 - (time.monotonic() - _last)
    if wait > 0:
        time.sleep(wait)
    key = os.environ.get("pubmed_api") or os.environ.get("PUBMED_API_KEY")
    if key:
        params = {**params, "api_key": key}
    url = f"{EUTILS}/{endpoint}.fcgi?" + urllib.parse.urlencode(params)
    for attempt in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "amg-extbase/1.0"}), timeout=60) as r:
                data = r.read().decode("utf-8", "replace")
            _last = time.monotonic()
            return data
        except Exception as e:
            time.sleep(2 + 2 * attempt)
            err = e
    raise err


def esearch(term, retmax):
    root = ET.fromstring(_get("esearch", {"db": "pubmed", "term": term, "retmax": retmax, "sort": "relevance"}))
    return [e.text for e in root.findall(".//Id") if e.text]


def efetch(pmids):
    out = {}
    for i in range(0, len(pmids), 100):
        root = ET.fromstring(_get("efetch", {"db": "pubmed", "id": ",".join(pmids[i:i + 100]), "retmode": "xml"}))
        for art in root.findall(".//PubmedArticle"):
            pmid = (art.findtext(".//MedlineCitation/PMID") or "").strip()
            title = " ".join("".join(art.find(".//ArticleTitle").itertext()).split()) if art.find(".//ArticleTitle") is not None else ""
            abstract = " ".join(" ".join(a.itertext()) for a in art.findall(".//Abstract/AbstractText")).strip()
            journal = art.findtext(".//Journal/Title") or ""
            year = art.findtext(".//JournalIssue/PubDate/Year") or ""
            if pmid and abstract:
                out[pmid] = {"title": title, "abstract": " ".join(abstract.split()), "journal": journal, "year": year}
    return out


def terms_from_benchmarks():
    terms = []
    p = os.path.join(HERE, "dataset", "PGxQA", "pgxqa_eval.jsonl")
    for it in map(json.loads, open(p, encoding="utf-8")):
        q = it["question"]
        if it.get("bench_drug"):
            terms.append((it["bench_drug"], f"{it['bench_drug']} AND {PGX}"))
        elif it.get("bench_key"):
            terms.append((it["bench_key"], f"{it['bench_key']} AND {PGX}"))
        else:
            m = re.search(r"patient ([A-Za-z0-9\-]+)\.|guidelines for ([A-Za-z0-9\-\*]+)\?", q)
            name = next((x for x in (m.groups() if m else ()) if x), "")
            if name:
                terms.append((name, f"{name} AND {PGX}"))
            else:                                    # consult questions: use the question itself
                words = [w for w in re.findall(r"[A-Za-z][A-Za-z0-9\*\-]{3,}", q) if w.lower() not in
                         {"patient", "patients", "which", "there", "should", "would", "about", "testing", "their", "they", "what", "this", "that", "with", "from", "have", "been", "dosing", "guide"}]
                terms.append((q[:40], " AND ".join(words[:4]) + f" AND {PGX}"))
    m = os.path.join(HERE, "dataset", "ADR_DataSet_masked", "masked_pairs.json")
    if os.path.exists(m):
        for pr in json.load(open(m)):
            terms.append((f"{pr['drug']}-{pr['outcome']}", f"{pr['drug']} AND {pr['outcome']} AND {PGX}"))
            terms.append((f"{pr['drug']}-{pr['outcome']}-broad", f"{pr['drug']} AND ({pr['outcome']} OR toxicity)"))
    seen, out = set(), []
    for k, t in terms:
        if t not in seen:
            seen.add(t); out.append((k, t))
    return out


def terms_from_holdout(path):
    terms, seen = [], set()
    for it in map(json.loads, (l for l in open(path, encoding="utf-8") if l.strip())):
        drug, outcome = it["bench_drug"], it["bench_outcome"]
        for k, t in ((drug, f"{drug} AND {PGX}"),
                     (f"{drug}-{outcome}", f"{drug} AND {outcome} AND {PGX}"),
                     (f"{drug}-{outcome}-broad", f"{drug} AND ({outcome} OR toxicity)")):
            if t not in seen:
                seen.add(t); terms.append((k, t))
    return terms


def pmids_from_results(paths):
    """PMIDs of every PubMed entry in the evidence logs of result files (order of first use)."""
    out = {}
    for p in paths:
        for line in open(p, encoding="utf-8"):
            if not line.strip():
                continue
            for e in json.loads(line).get("evidence_log", []):
                if e.get("source") == "PubMed":
                    pm = (e.get("ref") or "").replace("PMID:", "").split("/")[0].strip()
                    if pm.isdigit():
                        out.setdefault(pm, None)
    return list(out)


def write_articles(out_dir, arts, have):
    for pmid, a in arts.items():
        with open(os.path.join(out_dir, f"PMID_{pmid}.txt"), "w", encoding="utf-8") as f:
            f.write(f"{a['title']}\n\nPMID: {pmid}. {a['journal']} ({a['year']}).\n\n{a['abstract']}\n")
        have.add(pmid)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--per-term", type=int, default=80)
    ap.add_argument("--holdout-questions", help="hold-out questions: terms from these, not from PGxQA / masked recovery")
    ap.add_argument("--pmids-from", nargs="*", default=[],
                    help="result files: every PubMed publication in their evidence logs is added")
    args = ap.parse_args()
    os.makedirs(args.out, exist_ok=True)
    mpath = os.path.join(os.path.dirname(os.path.abspath(args.out.rstrip("/"))), "corpus_manifest.json")   # next to, not inside, the corpus: the indexers take every file in the directory
    manifest = json.load(open(mpath)) if os.path.exists(mpath) else {}
    terms = terms_from_holdout(args.holdout_questions) if args.holdout_questions else terms_from_benchmarks()
    print(f"[corpus] {len(terms)} search terms")
    have = {f[5:-4] for f in os.listdir(args.out) if f.startswith("PMID_") and f.endswith(".txt")}
    if args.pmids_from:
        used = pmids_from_results(args.pmids_from)
        new = [p for p in used if p not in have]
        arts = efetch(new) if new else {}
        write_articles(args.out, arts, have)
        manifest["retrieved by our runs"] = {"key": "evidence logs", "files": list(args.pmids_from), "pmids": used}
        json.dump(manifest, open(mpath, "w"), indent=0)
        print(f"[corpus] evidence logs: {len(used)} publications, {len(arts)} new abstracts, "
              f"{len(new) - len(arts)} without an abstract (total {len(have)})")
    for i, (key, term) in enumerate(terms, 1):
        if term in manifest:
            continue
        try:
            pmids = esearch(term, args.per_term)
        except Exception as e:
            print(f"[corpus] esearch failed for {term!r}: {e}"); continue
        new = [p for p in pmids if p not in have]
        arts = efetch(new) if new else {}
        write_articles(args.out, arts, have)
        manifest[term] = {"key": key, "pmids": pmids}
        json.dump(manifest, open(mpath, "w"), indent=0)
        print(f"[corpus] {i}/{len(terms)} {key[:30]:30s} {len(pmids):3d} pmids, {len(arts):3d} new abstracts (total {len(have)})")
    print(f"[corpus] done: {len(have)} articles in {args.out}")


if __name__ == "__main__":
    main()
