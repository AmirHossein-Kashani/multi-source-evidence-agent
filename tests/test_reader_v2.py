"""Offline test of the second version of the reading step (docs/HOLDOUT_PLAN.md section 11):
tables of a PMC article as text parts, one finding per gene, alleles split from the symbol.
No LLM and no network. Run under the cluster modules:  python tests/test_reader_v2.py"""
import os, sys, importlib.util
import xml.etree.ElementTree as ET
os.environ.update({
    "LLM_BASE_URL": "http://127.0.0.1:1/v1", "LLM_MODEL": "fake", "AMG_USE_EXTERNAL": "0",
    "AMG_KB_SOURCE": "pharmgkb+pubmed_combo", "AMG_PAPER_DIGEST": "1", "AMG_EVIDENCE_LEDGER": "1",
    "AMG_CONTRADICTION_LAYER": "1", "AMG_MESH_ONLINE": "0", "HF_HUB_OFFLINE": "1",
    "AMG_ANSWER_STYLE": "adr", "AMG_DIGEST_MAX_BATCHES": "12", "AMG_DIGEST_MAX_GENES": "20",
})
for k in ("AMG_DIGEST_TABLES", "AMG_DIGEST_PROMPT", "AMG_DIGEST_TABLE_PARTS"):
    os.environ.pop(k, None)
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, REPO)
spec = importlib.util.spec_from_file_location("amg", os.path.join(REPO, "AMG-with-KG.py"))
amg = importlib.util.module_from_spec(spec); spec.loader.exec_module(amg)

# ---- 1. tables of a JATS article ------------------------------------------------------
XML = """<article><body><sec><title>Results</title>
<p>%s</p>
<table-wrap id="t1"><label>Table 1</label><caption><p>Association of variants with toxicity</p></caption>
<table><thead><tr><th>Gene</th><th>SNP</th><th>P</th></tr></thead>
<tbody><tr><td>ABCB1</td><td>rs1045642</td><td>0.004<sup>*</sup></td></tr>
<tr><td>GGH</td><td>rs11545078</td><td>0.61</td></tr><tr><td/><td/><td/></tr></tbody></table>
<table-wrap-foot><p>*significant</p></table-wrap-foot></table-wrap></sec></body>
<floats-group><table-wrap><label>Table 2</label><caption><title>Patients</title></caption>
<table><tbody><tr><td>Age</td><td>12</td></tr></tbody></table></table-wrap>
<table-wrap><label>Table 3</label><graphic/></table-wrap></floats-group></article>""" % ("Results text. " * 10)
root = ET.fromstring(XML)
tabs = amg.PubMedSearcher._jats_tables(root)
assert [t["label"] for t in tabs] == ["Table 1", "Table 2"], tabs            # the image table is skipped
assert tabs[0]["header"] == ["Gene | SNP | P"] and tabs[0]["rows"] == ["ABCB1 | rs1045642 | 0.004*", "GGH | rs11545078 | 0.61"]
assert tabs[0]["caption"] == "Association of variants with toxicity" and tabs[0]["foot"] == "*significant"
assert len(amg.PubMedSearcher._jats_paragraphs(root)) == 1                   # paragraphs as before
print("1. tables of a JATS article OK")

# ---- 2. gene symbol and allele ---------------------------------------------------------
sp = amg.AMG_RAG_System._split_gene
for raw, want in [("HLA-B*15:02", ("HLA-B", "*15:02")), ("HLA-B 58:01", ("HLA-B", "*58:01")),
                  ("HLA-DRB1*07:01", ("HLA-DRB1", "*07:01")), ("HLA-A", ("HLA-A", "")),
                  ("CYP2C9*2", ("CYP2C9", "*2")), ("CYP3A5 *3", ("CYP3A5", "*3")),
                  ("UGT1A1 (rs10929302)", ("UGT1A1", "")), ("miR-146a", ("MIR146A", "")),
                  ("hsa-miR-27b-3p", ("MIR27B", "")), ("rs1045642", ("", "")), ("F5", ("F5", "")),
                  ("", ("", "")), ("C5orf22", ("C5ORF22", "")), ("12345", ("", "")),
                  ("DRB1*04:04", ("HLA-DRB1", "*04:04")), ("DQB1", ("HLA-DQB1", "")), ("TNF-\u03b1", ("TNF", ""))]:
    assert sp(raw) == want, (raw, sp(raw), want)
sg = amg.AMG_RAG_System._split_genes
for raw, want in [("PON1/CYP2C19", [("PON1", ""), ("CYP2C19", "")]), ("DRD2 and ANKK1", [("DRD2", ""), ("ANKK1", "")]),
                  ("CYP2C19*2/*3", [("CYP2C19", "*2")]), ("ABCB1 C3435T/G2677T", [("ABCB1", "")]),
                  ("HTR3B Tyr129Ser/Ser129", [("HTR3B", "")]), ("HLA-B*15:02, HLA-A*31:01", [("HLA-B", "*15:02"), ("HLA-A", "*31:01")]),
                  ("rs1045642 (ABCB1)", [("ABCB1", "")]), ("rs1045642", []), ("GSTM1 null / GSTT1 null", [("GSTM1", ""), ("GSTT1", "")]),
                  ("UGT1A1 (rs10929302)", [("UGT1A1", "")]), ("miR-146a; miR-300", [("MIR146A", ""), ("MIR300", "")]),
                  ("TPMT", [("TPMT", "")]), (None, [])]:
    assert sg(raw) == want, (raw, sg(raw), want)
print("2. gene symbol and allele OK")

# ---- systems: first version, tables only, second version ---------------------------------
def system(**env):
    for k in ("AMG_DIGEST_TABLES", "AMG_DIGEST_PROMPT", "AMG_DIGEST_TABLE_PARTS"):
        os.environ.pop(k, None)
    os.environ.update(env)
    return amg.AMG_RAG_System(use_openai=True, openai_key="ollama")

q = "Which pharmacogenomic biomarkers predict methotrexate-induced mucositis, and how strong is the evidence for each?"
PARAS = [{"text": f"Paragraph {i}. " + "The association was significant. " * 20, "section": "Results"} for i in range(6)]
TABLES = [{"label": "Table 2", "caption": "SNPs and mucositis", "header": ["Gene | SNP | OR | P"],
           "rows": [f"GENE{i} | rs{1000 + i} | 1.{i} | 0.{i:02d}" for i in range(300)], "foot": "OR, odds ratio"},
          {"label": "Table 1", "caption": "Patients", "header": [], "rows": ["Age | 12", "Sex | F"], "foot": ""}]
def fake_fetch(pmids):
    return [{"pmid": p, "abstract": f"Abstract of {p}.", "pub_types": ["Journal Article"]} for p in pmids]
def fake_fulltext(pmid, max_chars=0):
    if pmid == "2":
        return None
    return {"pmcid": "PMC1", "via": "pmc_xml", "paragraphs": PARAS, "tables": TABLES if pmid == "1" else []}

S1, ST, S2 = system(), system(AMG_DIGEST_TABLES="1", AMG_DIGEST_TABLE_PARTS="4"), system(AMG_DIGEST_TABLES="1", AMG_DIGEST_PROMPT="v2")
for S in (S1, ST, S2):
    S.pubmed.fetch_by_pmids, S.pubmed.fetch_fulltext = fake_fetch, fake_fulltext
assert S1.digest_prompt == "v1" and not S1.digest_tables and S2.digest_prompt == "v2" and S2.digest_table_parts == 6

# ---- 3. table parts ----------------------------------------------------------------------
parts = ST._table_parts(TABLES)
assert all(p["section"] == "Table" and len(p["text"]) <= ST.digest_batch_chars for p in parts)
assert parts[0]["text"].startswith("Table 2. SNPs and mucositis\nGene | SNP | OR | P\nGENE0 | rs1000")
assert parts[0]["text"].endswith("OR, odds ratio") and parts[-1]["text"] == "Table 1. Patients\nAge | 12\nSex | F"
rows = [l for p in parts for l in p["text"].split("\n") if l.startswith("GENE")]
assert rows == TABLES[0]["rows"]                                    # every row once, in order
j1, jt = S1._digest_prepare(q, {"pmid": "1", "title": "t"}), ST._digest_prepare(q, {"pmid": "1", "title": "t"})
assert len(j1["paras"]) == 6 and j1["n_tables"] == 0                # switch off: the text of before
assert jt["n_tables"] == 2 and jt["n_table_parts"] == 4 and len(jt["paras"]) == 10
assert [p["text"] for p in jt["paras"][:6]] == [p["text"] for p in PARAS]
assert sum(1 for b in jt["batches"] for _, p in b if p["section"] == "Table") == 4
assert ST._digest_prepare(q, {"pmid": "2", "title": "t"})["source"] == "abstract"   # no full text: abstract only
assert ST._digest_prepare(q, {"pmid": "3", "title": "t"})["n_table_parts"] == 0
print("3. table parts OK")

# ---- 4. findings -> one direction per gene ------------------------------------------------
def res(findings=None, **kw):
    base = {"relevant_paragraphs": [0], "summary": "s", "study_type": "human_cohort", "drugs_studied": ["methotrexate"],
            "evidence_kind": "germline_variant", "population": "children", "endpoint": "mucositis", "direction": "increases"}
    if findings is not None:
        base["gene_findings"] = findings
    base.update(kw)
    return base
F = lambda g, f, b="this_study", v="": {"gene": g, "variant": v, "finding": f, "basis": b}
job = S2._digest_prepare(q, {"pmid": "3", "title": "t"})
n = len(job["batches"])
outs = [res([F("TPMT", "associated", "earlier_work"), F("MTHFR", "associated", "earlier_work"), F("rs1801133", "associated")]),
        res([F("TPMT", "not_associated"), F("ABCB1", "associated", v="rs1045642"), F("ABCB1", "not_associated", v="rs2032582"),
             F("HLA-B*15:02", "Not associated"), F("GGH", "no association"), F("SLCO1B1", "unclear"), "junk"])] + [None] * (n - 2)
d = S2._digest_finish(job, outs)
assert d["genes_supported"] == ["ABCB1", "MTHFR"], d["genes_supported"]       # own result first, cited gene after it
assert d["genes_refuted"] == ["TPMT", "HLA-B", "GGH"], d["genes_refuted"]      # own null result beats the cited association
assert not set(d["genes_supported"]) & set(d["genes_refuted"])
hb = [f for f in d["gene_findings"] if f["gene"] == "HLA-B"][0]
assert hb["variant"] == "*15:02" and hb["finding"] == "not_associated" and hb["basis"] == "this_study"
assert len(d["gene_findings"]) == 7 and d["n_tables"] == 0
# the first version of the reading call is read as before
d1 = S1._digest_finish(S1._digest_prepare(q, {"pmid": "3", "title": "t"}),
                       [res(genes_supported=["HLA-B*15:02", "TPMT"], genes_refuted=["TPMT"])] + [None] * (n - 1))
assert d1["genes_supported"] == ["HLA-B1502", "TPMT"] and d1["genes_refuted"] == ["TPMT"]
assert "gene_findings" not in d1 and "n_tables" not in d1
# a part that marks no paragraph but reports findings still gives a record
d2 = S2._digest_finish(job, [res([F("GGH", "not_associated")], relevant_paragraphs=[], summary="")] + [None] * (n - 1))
assert d2 and d2["genes_refuted"] == ["GGH"]
print("4. findings -> one direction per gene OK")

# ---- 5. the prompt of the second version ----------------------------------------------------
t1 = S1.paper_digest_chain.first.format(question="q", title="t", paragraphs="p")
t2 = S2.paper_digest_chain.first.format(question="q", title="t", paragraphs="p")
assert "genes_supported" in t1 and "gene_findings" not in t1
assert "gene_findings" in t2 and "genes_supported" not in t2 and "not_associated" in t2
print("5. prompts OK")
print("READER V2 TEST OK")
