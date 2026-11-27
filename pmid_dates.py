"""PMID -> first public date, through NCBI E-utilities (esummary), cached on disk.

The temporal hold-out (make_temporal_holdout.py) needs to know when the paper behind a
curated row became public. ClinPGx's relationships.tsv and the variant-annotation tables
carry PMIDs but no dates, so the date comes from PubMed:

    first public date = the earliest of
        - the date the record entered PubMed (history: "entrez", else "pubmed"),
        - the electronic publication date,
        - the sort publication date.

The earliest one is used on purpose: a paper counts as "after the cut-off" only if every
one of its dates is after it.

Cache: dataset/pmid_dates.json  {pmid: {"first": "YYYY-MM-DD", "pub": ..., "entrez": ...}}
Network use: one POST per 200 PMIDs, at most 3 requests per second (login node is fine).

    python pmid_dates.py 12345 67890          # print the dates, fetching what is missing
"""
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, "dataset", "pmid_dates.json")
ESUMMARY = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi"
_MONTHS = {m: i + 1 for i, m in enumerate(
    ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"])}


def _api_key() -> str:
    key = os.environ.get("pubmed_api", "") or os.environ.get("NCBI_API_KEY", "")
    env = os.path.join(HERE, ".env")
    if not key and os.path.exists(env):
        for line in open(env, encoding="utf-8"):
            m = re.match(r"\s*pubmed_api\s*=\s*['\"]?([^'\"\s]+)", line)
            if m:
                key = m.group(1)
    return key


def _iso(s: str) -> str:
    """'2023/01/06 06:00' | '2023 Jan 5' | '2023 Mar' | '2023' -> 'YYYY-MM-DD' ('' if unknown).
    A missing month or day becomes 01: the earliest reading, which keeps the slice conservative."""
    s = (s or "").strip()
    m = re.match(r"(\d{4})/(\d{1,2})/(\d{1,2})", s)
    if m:
        return f"{int(m.group(1)):04d}-{int(m.group(2)):02d}-{int(m.group(3)):02d}"
    m = re.match(r"(\d{4})(?:\s+([A-Za-z]{3})[a-z]*)?(?:\s+(\d{1,2}))?", s)
    if not m:
        return ""
    month = _MONTHS.get((m.group(2) or "jan").lower(), 1)
    return f"{int(m.group(1)):04d}-{month:02d}-{int(m.group(3) or 1):02d}"


def load_cache() -> dict:
    if os.path.exists(CACHE):
        with open(CACHE, encoding="utf-8") as f:
            return json.load(f)
    return {}


def fetch_dates(pmids, cache=None, batch=200, verbose=True) -> dict:
    """Return {pmid: record}; fetch the PMIDs the cache lacks and write the cache back."""
    cache = load_cache() if cache is None else cache
    todo = sorted({str(p).strip() for p in pmids if str(p).strip().isdigit()} - set(cache))
    if not todo:
        return cache
    key = _api_key()
    pause = 0.12 if key else 0.4
    for i in range(0, len(todo), batch):
        chunk = todo[i:i + batch]
        params = {"db": "pubmed", "retmode": "json", "id": ",".join(chunk)}
        if key:
            params["api_key"] = key
        data = urllib.parse.urlencode(params).encode()
        for attempt in range(4):
            try:
                with urllib.request.urlopen(urllib.request.Request(ESUMMARY, data=data), timeout=60) as r:
                    res = json.load(r).get("result", {})
                break
            except Exception as e:                      # transient NCBI errors: back off, retry
                if attempt == 3:
                    raise
                time.sleep(2 * (attempt + 1))
        for pmid in chunk:
            rec = res.get(pmid) or {}
            if not rec or rec.get("error"):
                cache[pmid] = {"first": "", "pub": "", "entrez": "", "note": "not found"}
                continue
            hist = {h.get("pubstatus"): h.get("date", "") for h in rec.get("history", [])}
            entrez = _iso(hist.get("entrez") or hist.get("pubmed") or "")
            pub = _iso(rec.get("sortpubdate") or rec.get("pubdate") or "")
            epub = _iso(rec.get("epubdate") or "")
            dates = [d for d in (entrez, pub, epub) if d]
            cache[pmid] = {"first": min(dates) if dates else "", "pub": pub, "entrez": entrez}
        if verbose:
            print(f"[pmid_dates] {min(i + batch, len(todo))}/{len(todo)} fetched", flush=True)
        time.sleep(pause)
    os.makedirs(os.path.dirname(CACHE), exist_ok=True)
    with open(CACHE, "w", encoding="utf-8") as f:
        json.dump(cache, f, sort_keys=True)
    return cache


if __name__ == "__main__":
    out = fetch_dates(sys.argv[1:])
    for p in sys.argv[1:]:
        print(p, out.get(p))
