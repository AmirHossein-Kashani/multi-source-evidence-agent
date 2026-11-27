"""Where does the reading step lose a gene? (docs/HOLDOUT_PLAN.md section 11.1; no model call)

    python eval_reading_loss.py [name=<result file> ...] > results/holdout/reading_bench/reading_loss_dev_runs.md
    python eval_reading_loss.py --bench dataset/reading_bench/dev.jsonl v2=<folder>/v2.jsonl > <folder>/loss.md

A data point = a publication that a run digested (or read, when the result holds `read_pmids`)
and a gene for which ClinPGx holds one-direction annotations of that publication with the
question's drug. For a point whose gene the digest does not list, the script rebuilds the text
parts that the first reading step saw (the system's own _digest_prepare, tables off, full texts
from the disk cache only) and says where the symbol is. Default: the four development runs.
Abstracts come from the corpus folders of the PaperQA2 runs and, for the rest, from PubMed
(kept in dataset/reading_bench/abstract_cache.json), so run it on the login node under the
cluster modules.
"""
import collections, glob, importlib.util, json, os, re, sys
REPO = os.path.dirname(os.path.abspath(__file__))
os.environ.update({
    "LLM_BASE_URL": "http://127.0.0.1:1/v1", "LLM_MODEL": "fake", "AMG_USE_EXTERNAL": "0",
    "AMG_KB_SOURCE": "pharmgkb+pubmed_combo", "AMG_PAPER_DIGEST": "1", "AMG_EVIDENCE_LEDGER": "1",
    "AMG_CONTRADICTION_LAYER": "1", "AMG_MESH_ONLINE": "0", "HF_HUB_OFFLINE": "1",
    "AMG_ANSWER_STYLE": "adr", "AMG_DIGEST_MAX_BATCHES": "12", "AMG_DIGEST_MAX_GENES": "20",
    "AMG_KB_CLINVAR": f"{REPO}/dataset/ADR_DataSet_2019/clinicalVariants.tsv",
    "AMG_KB_REL": f"{REPO}/dataset/ADR_DataSet_2019/relationships.tsv",
})
for _k in ("AMG_DIGEST_TABLES", "AMG_DIGEST_PROMPT"):
    os.environ.pop(_k, None)
sys.path.insert(0, REPO)
os.chdir(REPO)
spec = importlib.util.spec_from_file_location("amg", os.path.join(REPO, "AMG-with-KG.py"))
amg = importlib.util.module_from_spec(spec); spec.loader.exec_module(amg)
import eval_stance_agreement as E
from pgx_kb import _norm
sys.path.insert(0, os.path.join(REPO, "extbase"))
from build_pubmed_corpus import efetch

FT = f"{REPO}/dataset/fulltext_cache"
POOLS = ["/scratch/kashi77/ext_baselines/holdout_equal/abstract_pool",
         "/scratch/kashi77/ext_baselines/holdout/corpus_pubmed"]
ABS_CACHE = os.path.join(REPO, "dataset", "reading_bench", "abstract_cache.json")
abstracts = json.load(open(ABS_CACHE)) if os.path.exists(ABS_CACHE) else {}


def abstract_of(pmid):
    if pmid in abstracts:
        return abstracts[pmid]
    for d in POOLS:
        p = os.path.join(d, f"PMID_{pmid}.txt")
        if os.path.exists(p):
            parts = open(p, encoding="utf-8").read().split("\n\n", 2)
            # pool files hold title, meta line, abstract (+ full text after a marker in corpora)
            abstracts[pmid] = {"title": parts[0].strip(), "abstract": parts[2].strip() if len(parts) > 2 else ""}
            return abstracts[pmid]
    return None


def fulltext_cached(pmid, max_chars=0):
    p = os.path.join(FT, f"{pmid}.json")
    if not os.path.exists(p):
        return None
    return json.load(open(p, encoding="utf-8")).get("record")


S = amg.AMG_RAG_System(use_openai=True, openai_key="ollama")
S.pubmed.fetch_fulltext = fulltext_cached
S.pubmed.fetch_by_pmids = lambda pmids: [{"pmid": p, "abstract": (abstract_of(p) or {}).get("abstract", ""),
                                          "pub_types": []} for p in pmids]


def has(sym, text):
    return re.search(r"(?<![A-Za-z0-9])" + re.escape(sym) + r"(?![A-Za-z0-9])", text, re.I) is not None


def bench(pairs_path, readers):
    """Second mode: the points of a reading benchmark that a reader did not get right.
    The text parts are rebuilt with the reader's table switch (from <reader>.settings.env)."""
    pairs = [json.loads(l) for l in open(pairs_path, encoding="utf-8") if l.strip()]
    need = sorted({p["pmid"] for p in pairs if abstract_of(p["pmid"]) is None})
    if need:
        got = efetch(need)
        for p in need:
            abstracts[p] = got.get(p, {"title": "", "abstract": ""})
        json.dump(abstracts, open(ABS_CACHE, "w"))
        print(f"[abstracts] fetched {len(got)} of {len(need)}", file=sys.stderr)
    for name, path in readers.items():
        env = os.path.splitext(path)[0] + ".settings.env"
        S.digest_tables = os.path.exists(env) and "AMG_DIGEST_TABLES=1" in open(env).read()
        rows = {(r["set"], r["qid"], r["pmid"]): r for r in map(json.loads, filter(str.strip, open(path, encoding="utf-8")))}
        tot, items = collections.Counter(), []
        for p in pairs:
            r = rows.get((p["set"], p["qid"], p["pmid"]))
            if r is None:
                continue
            d = r.get("digest") or {}
            sup = {E.sym(x) for x in d.get("genes_supported", [])}
            ref = {E.sym(x) for x in d.get("genes_refuted", [])}
            job = None
            for x in p["points"]:
                g, gold = x["gene"], x["gold"]
                mine = "both" if g in sup and g in ref else "sup" if g in sup else "ref" if g in ref else "none"
                if mine == ("sup" if gold == "pos" else "ref"):
                    tot[(gold, "right")] += 1
                    continue
                where = {"both": "listed on both sides", "none": ""}.get(mine, "listed with the other direction")
                if mine == "none":
                    if job is None:
                        job = S._digest_prepare(p["question"], {"pmid": p["pmid"], "title": (abstract_of(p["pmid"]) or {}).get("title", "")}) or {}
                        rec = fulltext_cached(p["pmid"]) or {}
                        tab_text = "\n".join(" ".join([t.get("label", ""), t.get("caption", "")] + t.get("header", []) + t.get("rows", []) + [t.get("foot", "")])
                                             for t in rec.get("tables") or [])
                    read = [q for b in job.get("batches", []) for _, q in b]
                    ab = (abstract_of(p["pmid"]) or {}).get("abstract", "")
                    near = [y for y in sup | ref if y.startswith(g) or g.startswith(y)]
                    where = ("listed under another spelling: " + ",".join(near) if near else
                             "no text (no abstract and no open full text)" if not job else
                             "symbol in a text part that was read" if any(has(g, q["text"]) for q in read if q["section"] != "Table") else
                             "symbol in a table part that was read" if any(has(g, q["text"]) for q in read) else
                             "symbol in a part that was not read" if any(has(g, q["text"]) for q in job.get("paras", [])) else
                             "symbol in a table that the reader did not get" if has(g, tab_text) else
                             "symbol only in the abstract (full text was read instead)" if has(g, ab) and job.get("source") != "abstract" else
                             "symbol not in the text we hold (abstract only)" if job.get("source") == "abstract" else
                             "symbol not in the text we hold (full text)")
                tot[(gold, where)] += 1
                items.append((p["set"], p["qid"], p["pmid"], d.get("source", "-"), g, gold, mine, where))
        n = sum(tot.values())
        print(f"\n### Reader `{name}` on `{pairs_path}` ({n} points; tables {'on' if S.digest_tables else 'off'})\n")
        print("| result | positive | negative | all | share |\n|---|---|---|---|---|")
        for what in sorted({k[1] for k in tot}, key=lambda w: -(tot[("pos", w)] + tot[("neg", w)])):
            a, b = tot[("pos", what)], tot[("neg", what)]
            print(f"| {what} | {a} | {b} | {a + b} | {(a + b) / n:.0%} |")
        print("\n| set | q | PMID | source | gene | ClinPGx | reading | where |\n|---|---|---|---|---|---|---|---|")
        for it in items:
            print("| " + " | ".join(str(v) for v in it) + " |")


if len(sys.argv) > 2 and sys.argv[1] == "--bench":
    bench(sys.argv[2], dict(a.split("=", 1) for a in sys.argv[3:]))
    sys.exit(0)

runs = {"v2_dev iter": "results/holdout/v2_dev/iter.jsonl", "v2_dev single": "results/holdout/v2_dev/single.jsonl",
        "v3_update_dev iter": "results/holdout/v3_update_dev/iter.jsonl",
        "v3_update_dev single": "results/holdout/v3_update_dev/single.jsonl"}
if len(sys.argv) > 1:
    runs = dict(a.split("=", 1) for a in sys.argv[1:])
ann = E.annotations()
by_paper = collections.defaultdict(set)
for (p, g, d) in ann:
    by_paper[(p, d)].add(g)

# abstracts that are in no pool: one efetch for all of them
need = set()
for path in runs.values():
    for line in open(path, encoding="utf-8"):
        r = json.loads(line)
        drug = _norm(r.get("bench_drug", ""))
        pm = {str(d["pmid"]) for d in r.get("paper_digests", [])} | {str(p) for p in r.get("read_pmids", [])}
        need |= {p for p in pm if by_paper.get((p, drug)) and abstract_of(p) is None}
if need:
    got = efetch(sorted(need))
    for p in need:
        abstracts[p] = got.get(p, {"title": "", "abstract": ""})
    json.dump(abstracts, open(ABS_CACHE, "w"))
    print(f"[abstracts] fetched {len(got)} of {len(need)}", file=sys.stderr)

tot = collections.defaultdict(collections.Counter)
rows = []
for name, path in runs.items():
    for line in open(path, encoding="utf-8"):
        r = json.loads(line)
        if not r.get("generated_answer"):
            continue
        drug = _norm(r.get("bench_drug", ""))
        dig = {str(d["pmid"]): d for d in r.get("paper_digests", [])}
        read = [str(p) for p in r.get("read_pmids", [])] or list(dig)
        ledger = collections.defaultdict(lambda: [set(), set()])
        for e in r.get("gene_ledger", []):
            g = E.sym(e["gene"])
            ledger[g][0] |= {str(x).split("#")[0].split("/")[0].replace("PMID:", "") for x in (e.get("supporting_refs") or [s.get("ref", "") for s in e.get("supporting", [])])}
            ledger[g][1] |= {str(x).split("#")[0].split("/")[0].replace("PMID:", "") for x in (e.get("refuting_refs") or [s.get("ref", "") for s in e.get("refuting", [])])}
        for pmid in read:
            genes = by_paper.get((pmid, drug), ())
            if not genes:
                continue
            d = dig.get(pmid)
            job = None
            for g in sorted(genes):
                st = {x[0] for x in ann[(pmid, g, drug)]}
                if st not in ({"pos"}, {"neg"}):
                    continue
                gold = st.pop()
                sup = {E.sym(x) for x in (d or {}).get("genes_supported", [])}
                ref = {E.sym(x) for x in (d or {}).get("genes_refuted", [])}
                mine = "both" if g in sup and g in ref else "sup" if g in sup else "ref" if g in ref else "none"
                where = ""
                if mine == "none":
                    if job is None:
                        job = S._digest_prepare(r["question"], {"pmid": pmid, "title": (abstract_of(pmid) or {}).get("title", "")}) or {}
                    paras = job.get("paras", [])
                    read_text = "\n".join(p["text"] for b in job.get("batches", []) for _, p in b)
                    all_text = "\n".join(p["text"] for p in paras)
                    ab = (abstract_of(pmid) or {}).get("abstract", "")
                    near = [x for x in sup | ref if x.startswith(g) or g.startswith(x)]
                    where = ("listed under another spelling: " + ",".join(near) if near else
                             "symbol in a part that was read" if has(g, read_text) else
                             "symbol in the full text, in a part that was not read" if has(g, all_text) else
                             "symbol only in the abstract (full text was read instead)" if has(g, ab) and job.get("source") != "abstract" else
                             "symbol not in the text we hold")
                    if not d:
                        where = "no digest (nothing marked relevant); " + where
                    if d and job and d.get("batches_total") != job.get("batches_total"):
                        where += f" [parts {d.get('batches_total')} in the run, {job.get('batches_total')} now]"
                led = ("sup" if pmid in ledger[g][0] else "") + ("ref" if pmid in ledger[g][1] else "")
                key = (gold, mine if mine != "none" else where.split(" [")[0])
                tot[name][key] += 1
                rows.append((name, r["id"], r.get("bench_drug"), pmid, (d or {}).get("source", "-"),
                             f"{(d or {}).get('batches_read', '-')}/{(d or {}).get('batches_total', '-')}", g, gold, mine, where, led or "-",
                             len(sup), len(ref)))

for name in runs:
    print(f"\n### {name}\n")
    print("| ClinPGx | reading step | n |\n|---|---|---|")
    for (gold, what), n in sorted(tot[name].items(), key=lambda kv: (kv[0][0], -kv[1])):
        print(f"| {gold} | {what} | {n} |")
print("\n### points\n")
print("| run | q | drug | PMID | source | parts read | gene | ClinPGx | reading | where | ledger side (this paper) | n sup | n ref |")
print("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
for row in rows:
    if row[8] != ("sup" if row[7] == "pos" else "ref"):
        print("| " + " | ".join(str(x) for x in row) + " |")
