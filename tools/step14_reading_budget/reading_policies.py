"""Which text parts of a publication must be read? (docs/EXPERIMENT_LOG.md step 14; no model call)

    python tools/step14_reading_budget/reading_policies.py results/holdout/v9_wide_2016/disc.jsonl

For every publication that a stored run read, the text parts are formed again as the reading
step forms them (paragraphs of the cached PMC body in parts of 2,400 characters, ranked by the
finding score of `_digest_prepare`; tables as further parts). Reading policies are compared on
two numbers: the reading calls they need, and for how many gold items the text they keep holds
the gold gene symbol (an upper limit for any reader, not what a model finds).
"""
import glob, json, os, re, sys
from collections import Counter

HERE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CACHE = os.path.join(HERE, "dataset", "fulltext_cache")
ABS = ["/scratch/kashi77/ext_baselines/holdout/corpus_pubmed", "/scratch/kashi77/ext_baselines/holdout_equal/abstract_pool"]
BATCH, MAX_BATCHES, TABLE_PARTS = 2400, 12, 6


def abstract_of(pmid):
    for d in ABS:
        p = os.path.join(d, f"PMID_{pmid}.txt")
        if os.path.exists(p):
            parts = open(p, encoding="utf-8").read().split("\n\n", 2)
            return (parts[0].strip(), parts[2].strip() if len(parts) > 2 else "")
    return ("", "")


def fulltext(pmid):
    p = os.path.join(CACHE, f"{pmid}.json")
    if not os.path.exists(p):
        return None
    r = (json.load(open(p, encoding="utf-8")) or {}).get("record") or {}
    return r if r.get("paragraphs") else None


def sec_class(section):
    s = (section or "").lower()
    if any(k in s for k in ("result", "finding")): return "results"
    if any(k in s for k in ("discussion", "conclusion", "summary")): return "conclusion"
    if any(k in s for k in ("introduction", "background")): return "introduction"
    if any(k in s for k in ("method", "material", "statistical analysis", "study design", "patients and")): return "methods"
    return "other"


def para_score(text, section, q_terms):
    low, s = text.lower(), 0.0
    s += 3.0 * len(re.findall(r"\brs\d{3,}", low))
    s += 2.0 * len(re.findall(r"\b[A-Z][A-Z0-9]{2,}\*?\d*\b", text))
    s += 3.0 * len(re.findall(r"\b(?:95%\s*ci|odds ratio|\bor\s*=|hazard ratio|\bhr\s*=|p\s*[<=]\s*0?\.\d+|p-value)", low))
    s += 1.5 * sum(low.count(w) for w in ("associated", "association", "genotype", "carriers", "allele", "polymorphism", "significant", "risk of", "susceptibility"))
    s += 1.0 * sum(low.count(t) for t in q_terms)
    c = sec_class(section)
    if c in ("results", "conclusion") or (section or "").lower() == "table": s += 8.0
    elif "abstract" in (section or "").lower(): s += 4.0
    elif c == "introduction": s -= 6.0
    elif c == "methods": s -= 4.0
    if any(p in low for p in ("is a widely used", "is a highly effective", "remains incompletely understood", "remains unclear", "has been widely", "is commonly used")): s -= 5.0
    return s


def table_parts(tables):
    parts = []
    for t in tables or []:
        head = " ".join(str(x) for x in (t.get("label", ""), t.get("caption", ""))) + "\n" + "\n".join(t.get("header") or [])
        cur, n = [], 0
        for row in t.get("rows") or []:
            if cur and n + len(row) > BATCH - len(head):
                parts.append({"text": head + "\n" + "\n".join(cur), "section": "Table"}); cur, n = [], 0
            cur.append(row); n += len(row)
        if cur or not t.get("rows"):
            parts.append({"text": head + "\n" + "\n".join(cur), "section": "Table"})
    return parts


def batches_of(paras):
    out, cur, n = [], [], 0
    for p in paras:
        if cur and n + len(p["text"]) > BATCH:
            out.append(cur); cur, n = [], 0
        cur.append(p); n += len(p["text"])
    if cur: out.append(cur)
    return out


def holds(text, genes):
    up = text.upper()
    return any(re.search(r"(?<![A-Z0-9])" + re.escape(g) + r"(?![A-Z0-9])", up) for g in genes)


def main():
    rows = [json.loads(l) for l in open(sys.argv[1], encoding="utf-8") if l.strip()]
    names = ["now: best 12 body parts + 6 table parts, no abstract", "abstract only", "abstract + tables",
             "abstract + best 1 body part + tables", "abstract + best 2 body parts + tables",
             "abstract + best 3 body parts + tables", "abstract + best 6 body parts + tables",
             "abstract + results and conclusion sections + tables",
             "abstract + best 12 body parts + tables"]
    calls, cover = Counter(), Counter()
    items = read_items = 0
    secs_all, secs_gold, n_ft, n_pub = Counter(), Counter(), 0, 0
    for r in rows:
        q = r["question"]; q_terms = set(re.findall(r"[a-z0-9\-]{4,}", q.lower())) | {r.get("bench_drug", "").lower(), r.get("bench_outcome", "").lower()} - {""}
        read = [str(p) for p in (r.get("read_pmids") or [d.get("pmid") for d in r.get("paper_digests", [])])]
        texts = {}
        for pm in dict.fromkeys(read):
            n_pub += 1
            title, ab = abstract_of(pm)
            ft = fulltext(pm)
            abs_part = [(title + "\n" + ab).strip()] if (title or ab) else []
            if not ft:                                   # abstract (or title) is all there is: one call in every policy
                for n in names: calls[n] += 1
                texts[pm] = {n: abs_part for n in names}
                continue
            n_ft += 1
            bat = batches_of(ft["paragraphs"])
            ranked = sorted(bat, key=lambda b: sum(para_score(p["text"], p.get("section", ""), q_terms) for p in b), reverse=True)
            tp = table_parts(ft.get("tables"))
            if len(tp) > TABLE_PARTS:
                tp = sorted(tp, key=lambda p: para_score(p["text"], "Table", q_terms), reverse=True)[:TABLE_PARTS]
            tt = [p["text"] for p in tp]
            body = lambda k: ["\n".join(p["text"] for p in b) for b in ranked[:k]]
            rc = batches_of([p for p in ft["paragraphs"] if sec_class(p.get("section")) in ("results", "conclusion")])
            for p in ft["paragraphs"]: secs_all[sec_class(p.get("section"))] += len(p["text"])
            pol = {names[0]: body(MAX_BATCHES) + tt, names[1]: abs_part, names[2]: abs_part + tt,
                   names[3]: abs_part + body(1) + tt, names[4]: abs_part + body(2) + tt, names[5]: abs_part + body(3) + tt,
                   names[6]: abs_part + body(6) + tt,
                   names[7]: abs_part + ["\n".join(p["text"] for p in b) for b in rc] + tt,
                   names[8]: abs_part + body(MAX_BATCHES) + tt}
            for n in names: calls[n] += len(pol[n])
            texts[pm] = dict(pol, _paras=ft["paragraphs"], _tables=tt)
        for g in r.get("bench_gold", []):
            items += 1
            genes = [x.upper() for x in g["genes"]]
            pms = [str(p) for p in g.get("pmids") or [] if str(p) in texts]
            if not pms: continue
            read_items += 1
            for n in names:
                cover[n] += any(holds("\n".join(texts[p][n]), genes) for p in pms)
            for p in pms:
                for para in texts[p].get("_paras", []):
                    if holds(para["text"], genes): secs_gold[sec_class(para.get("section"))] += 1
                if any(holds(t, genes) for t in texts[p].get("_tables", [])): secs_gold["table"] += 1
    nq = len(rows)
    print(f"{sys.argv[1]}: {nq} questions, {n_pub} publications read ({n_ft} with a cached full text), {items} gold items, "
          f"gold publication read for {read_items}\n")
    print("| reading policy | reading calls | per question | gold items whose kept text holds the gene |\n|---|---|---|---|")
    for n in names:
        print(f"| {n} | {calls[n]} | {calls[n] / nq:.0f} | {cover[n]} of {read_items} |")
    tot = sum(secs_all.values()) or 1
    print("\nBody text of the full texts by section heading (share of characters): "
          + ", ".join(f"{k} {v / tot:.0%}" for k, v in secs_all.most_common()))
    print("Paragraphs (or tables) that hold a gold gene, by section heading: " + ", ".join(f"{k} {v}" for k, v in secs_gold.most_common()))


if __name__ == "__main__":
    main()
