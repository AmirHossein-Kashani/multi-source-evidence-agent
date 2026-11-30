"""Offline test of the second candidate rule of the answer step (docs/HOLDOUT_PLAN.md section 12):
candidate_rule.py alone (stdlib), then the switch AMG_CANDIDATE_RULE=question in the pipeline.
Also the refinements of section 13: date and main-finding conditions, the judge with the abstract,
the discovery lane. No LLM and no network. Run under the cluster modules:  python tests/test_candidate_rule.py"""
import os, sys, importlib.util
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, REPO)
import candidate_rule as cr

# ---- 1. outcome words of a question ------------------------------------------------------
Q = ("Which pharmacogenomic biomarkers predict aspirin-induced peptic ulcer disease, and how strong "
     "is the evidence for each? Note any disagreement between sources.")
w = cr.question_outcome_words(Q, ["aspirin"])
assert w == {"peptic", "ulcer"}, w                                # the drug and the general words are out
w2 = cr.question_outcome_words("Which biomarkers predict vincristine-induced peripheral neuropathy?",
                               ["vincristine"], ["Neuropathies, Peripheral", "polyneuropathy"])
assert {"peripheral", "neuropath", "polyneuropath"} <= w2, w2
assert cr.stems("Neuropathic pain; neuropathies") >= {"neuropath"}  # one stem for the word family
assert cr.source_pmid("PMID:123/PMC9#p4") == "123" and cr.source_pmid("ClinPGx:CYP2D6/x:L1A") == ""
print("1. outcome words OK")


# ---- 2. the rule ---------------------------------------------------------------------------
def E(gene, refs, conf=0.278, cand=True, outcome="", refuting=()):
    return {"gene": gene, "confidence": conf, "candidate": cand, "outcome": outcome,
            "supporting_refs": list(refs), "refuting_refs": list(refuting)}


digests = [
    {"pmid": "1", "endpoint": "aspirin-intolerant asthma", "title": "CEP68 variants and aspirin-intolerant asthma"},
    {"pmid": "2", "endpoint": "peptic ulcer bleeding", "title": "A genome-wide study of ulcer in aspirin users"},
    {"pmid": "3", "endpoint": "gastrointestinal bleeding", "title": "EYA1 and peptic ulcers under low-dose aspirin"},
    {"pmid": "4", "endpoint": "clopidogrel resistance", "title": "Insulin pathway genes and clopidogrel"},
]
abstracts = {"1": "CEP68 variants ... ALOX5 was reported before.", "2": "We found EYA1 (rs1) and CYP4F11.",
             "3": "EYA1 and peptic ulcers. EYA1 rs10505168 was associated."}
ledger = [
    E("CYP2C9", ["ClinPGx:CYP2C9/x:L3"], conf=0.6, cand=False),           # curated: never a candidate
    E("ALOX5", ["PMID:1/PMC5#p26"], conf=0.279),                          # another outcome
    E("CCKAR", ["PMID:4"], conf=0.278),                                   # another outcome
    E("ZNF1", ["PMID:2#p9"], conf=0.278),                                 # on the question, not in the abstract
    E("CYP4F11", ["PMID:2#p0"], conf=0.278),                              # on the question, main finding
    E("EYA1", ["PMID:2#p0", "PMID:3"], conf=0.278),                       # two publications, main finding in both
    E("ABCB1", ["PMID:3"], conf=0.09, refuting=["PMID:2"]),               # refuted: very low
]
top, trace = cr.rank_candidates(ledger, digests, w, lambda p: abstracts.get(p, ""), k=10)
assert top == ["EYA1", "CYP4F11", "ZNF1"], top
assert trace["candidates"] == 6 and trace["off_question"] == 2 and trace["very_low"] == 1, trace
assert trace["listed"][0] == {"gene": "EYA1", "main_finding": 2, "on_question": 2, "confidence": 0.278,
                              "publications": ["2", "3"]}, trace["listed"][0]
assert cr.rank_candidates(ledger, digests, w, lambda p: abstracts.get(p, ""), k=2)[0] == ["EYA1", "CYP4F11"]
# a gene with several ledger groups: its publications are joined, one candidate group is enough
led2 = [E("EYA1", ["PMID:1"], outcome="asthma"), E("EYA1", ["PMID:3"], outcome="peptic ulcer", cand=False)]
assert cr.rank_candidates(led2, digests, w, lambda p: abstracts.get(p, ""))[0] == ["EYA1"]
# result files written before `supporting_refs` existed: the `supporting` list is used
old = [{"gene": "EYA1", "confidence": 0.3, "candidate": True, "supporting": [{"ref": "PMID:3"}]}]
assert cr.rank_candidates(old, digests, w)[0] == ["EYA1"]             # no abstract: the digest title names it
# an allele in the text counts for the gene; a longer symbol does not
assert cr.gene_pattern("HLA-B").search("HLA-B*39:01 WAS ASSOCIATED") and not cr.gene_pattern("HLA-B").search("HLA-B27X")
# no outcome word of the question in any publication: nothing is listed
assert cr.rank_candidates(ledger, digests, {"cough"}, lambda p: abstracts.get(p, ""))[0] == []
# the outcome match of the model replaces the words for the publications it judged
pubs = cr.candidate_publications(ledger, digests)
assert [p["pmid"] for p in pubs] == ["1", "2", "3", "4"] and pubs[1]["endpoint"] == "peptic ulcer bleeding"
judged = {"1": False, "2": True, "4": True}                          # 3 not judged: the words decide
top_m, trace_m = cr.rank_candidates(ledger, digests, w, lambda p: abstracts.get(p, ""), judged=judged)
assert top_m == ["EYA1", "CYP4F11", "CCKAR", "ZNF1"], top_m
assert trace_m["outcome_match"] == "model" and trace["outcome_match"] == "words"
assert cr.rank_candidates(ledger, digests, w, judged={p: False for p in "1234"})[0] == []
prompt = cr.judge_prompt(Q, pubs)
assert "1. outcome measured: aspirin-intolerant asthma | title: CEP68" in prompt and Q in prompt
assert cr.parse_judgement('Sure: {"1": "no", "2": "yes", "3": "Yes", "9": "yes"}', pubs) == {"1": False, "2": True, "3": True}
assert cr.parse_judgement("1: yes\n2 : No", pubs) == {"1": True, "2": False} and cr.parse_judgement("?", pubs) == {}
# refinements of plan section 13: date condition, main-finding condition, judge with abstract
dates = {"1": "2021-03-01", "2": "2019-05-01", "3": "2020-01-02", "4": "2022-01-01"}
top_a, trace_a = cr.rank_candidates(ledger, digests, w, lambda p: abstracts.get(p, ""), after="2019/12/31",
                                    date_of=lambda p: dates.get(p, ""))
assert top_a == ["EYA1"] and trace_a["not_after"] == 2 and trace_a["after"] == "2019-12-31", (top_a, trace_a)
dig_d = [dict(d, first_date=dates[d["pmid"]]) for d in digests]          # the date in the reading record
assert cr.rank_candidates(ledger, dig_d, w, lambda p: abstracts.get(p, ""), after="2019-12-31")[0] == ["EYA1"]
assert cr.rank_candidates(ledger, digests, w, lambda p: abstracts.get(p, ""), after="2019-12-31")[0] == []   # no date = not later
top_n, trace_n = cr.rank_candidates(ledger, digests, w, lambda p: abstracts.get(p, ""), require_main=True)
assert top_n == ["EYA1", "CYP4F11"] and trace_n["not_main"] == 1 and trace["not_main"] == 0, (top_n, trace_n)
# leading-finding condition: a main finding, or one of the first N genes of an on-question reading record
dig_l = [dict(d, genes_supported=["EYA1", "KLF9", "ZNF1", "TTC7"]) if d["pmid"] == "2" else d for d in digests]
led_l = ledger + [E("TTC7", ["PMID:2#p9"], conf=0.278), E("KLF9", ["PMID:2#p9"], conf=0.278)]   # ledger order: TTC7 first
ab = lambda p: abstracts.get(p, "")
assert cr.rank_candidates(led_l, dig_l, w, ab)[0] == ["EYA1", "CYP4F11", "ZNF1", "TTC7", "KLF9"]     # off: ledger order
top_l, trace_l = cr.rank_candidates(led_l, dig_l, w, ab, lead=3)
assert top_l == ["EYA1", "CYP4F11", "KLF9", "ZNF1"] and trace_l["not_lead"] == 1 and trace_l["lead"] == 3, (top_l, trace_l)
assert [r["position"] for r in trace_l["listed"]] == [0, cr.NO_POSITION, 1, 2]      # CYP4F11: main finding, not in the record's list
assert cr.rank_candidates(led_l, dig_l, w, ab, lead=1)[0] == ["EYA1", "CYP4F11"]
assert cr.rank_candidates(led_l, dig_l, w, ab, lead=9)[0] == ["EYA1", "CYP4F11", "KLF9", "ZNF1", "TTC7"]   # ties in reading order
assert "position" not in trace["listed"][0] and trace["not_lead"] == 0 and trace["lead"] == 0
# with the date condition the main and leading findings must come from a later publication:
# EYA1 is a main finding of 2 (2019, not later) and of 3 (2020, later); CYP4F11 only of 2
d_l = lambda p: dates.get(p, "")
assert cr.rank_candidates(led_l, dig_l, w, ab, after="2019-12-31", date_of=d_l, lead=3)[0] == ["EYA1"]
late2 = lambda p: {"2": "2021-01-01", "3": "2018-01-01"}.get(p, "")           # now 2 is the later one
top_d, trace_d = cr.rank_candidates(led_l, dig_l, w, ab, after="2019-12-31", date_of=late2, lead=2)
assert top_d == ["EYA1", "CYP4F11", "KLF9"] and trace_d["not_lead"] == 2 and trace_d["not_after"] == 0, (top_d, trace_d)
dig_3 = [dict(d, genes_supported=["ZNF1"]) if d["pmid"] == "3" else d for d in dig_l]
led_3 = led_l + [E("ZNF1", ["PMID:3"], conf=0.278)]                           # ZNF1 leads record 3, which is not later
assert "ZNF1" not in cr.rank_candidates(led_3, dig_3, w, ab, after="2019-12-31", date_of=late2, lead=2)[0]
assert "ZNF1" in cr.rank_candidates(led_3, dig_3, w, ab, lead=2)[0]
assert cr.rank_candidates(led_l, dig_l, w, ab, after="2019-12-31", date_of=d_l, require_main=True)[0] == ["EYA1"]
pubs_a = cr.candidate_publications(ledger, digests, lambda p: abstracts.get(p, ""))
assert pubs_a[1]["abstract"] == "We found EYA1 (rs1) and CYP4F11." and "abstract" not in pubs[0]
prompt_a = cr.judge_prompt(Q, pubs_a[:2])
assert "Study 2\ntitle: A genome-wide study of ulcer in aspirin users" in prompt_a and "abstract: We found EYA1" in prompt_a
assert "several outcomes" in prompt_a and "several outcomes" not in prompt
print("2. rule OK")

# ---- 3. the switch in the pipeline ---------------------------------------------------------
os.environ.update({
    "LLM_BASE_URL": "http://127.0.0.1:1/v1", "LLM_MODEL": "fake", "AMG_USE_EXTERNAL": "0",
    "AMG_KB_SOURCE": "pharmgkb+pubmed_combo", "AMG_PAPER_DIGEST": "1", "AMG_EVIDENCE_LEDGER": "1",
    "AMG_CONTRADICTION_LAYER": "1", "AMG_MESH_ONLINE": "0", "HF_HUB_OFFLINE": "1",
    "AMG_ANSWER_STYLE": "adr", "AMG_LEDGER_CANDIDATES": "10",
})
os.environ.pop("AMG_CANDIDATE_RULE", None)
spec = importlib.util.spec_from_file_location("amg", os.path.join(REPO, "AMG-with-KG.py"))
amg = importlib.util.module_from_spec(spec); spec.loader.exec_module(amg)


def system(rule):
    if rule:
        os.environ["AMG_CANDIDATE_RULE"] = rule
    else:
        os.environ.pop("AMG_CANDIDATE_RULE", None)
    s = amg.AMG_RAG_System()
    s.gene_ledger, s.paper_digests, s._current_question = ledger, digests, Q
    for p, a in abstracts.items():
        s.pubmed._article_cache[p] = {"title": digests[int(p) - 1]["title"], "abstract": a}
    return s


out1 = system("")._ledger_candidate_rule({"answer": "Text.", "candidate_genes": ["X"]})
assert out1["candidate_genes"] == ["ALOX5", "CCKAR", "ZNF1", "CYP4F11", "EYA1", "ABCB1"], out1["candidate_genes"]
assert "most confident first" in out1["answer"] and "candidate_trace" not in out1       # the first rule is unchanged
out2 = system("question")._ledger_candidate_rule({"answer": "Text.", "candidate_genes": ["X"]})
assert out2["candidate_genes"] == ["EYA1", "CYP4F11", "ZNF1"], out2["candidate_genes"]
assert out2["answer"].endswith("EYA1, CYP4F11, ZNF1.") and "main findings first" in out2["answer"]
assert out2["candidate_genes_model"] == ["X"] and out2["answer_model"] == "Text."
assert out2["candidate_trace"]["off_question"] == 2 and out2["candidate_trace"]["question_words"] == ["peptic", "ulcer"]
# AMG_OUTCOME_MATCH=model: one call per batch of publications, a failed call falls back to the words
class FakeLLM:
    def __init__(self, reply): self.reply, self.prompts = reply, []
    def invoke(self, prompt):
        self.prompts.append(prompt)
        if self.reply is None:
            raise RuntimeError("no server")
        return type("R", (), {"content": self.reply})()


os.environ["AMG_OUTCOME_MATCH"] = "model"
s3 = system("question"); s3.llm = FakeLLM('{"1": "no", "2": "yes", "3": "yes", "4": "yes"}')
out3 = s3._ledger_candidate_rule({"answer": "Text.", "candidate_genes": []})
assert out3["candidate_genes"] == ["EYA1", "CYP4F11", "CCKAR", "ZNF1"], out3["candidate_genes"]
assert len(s3.llm.prompts) == 1 and out3["candidate_trace"]["outcome_match"] == "model"
s4 = system("question"); s4.llm = FakeLLM(None)
assert s4._ledger_candidate_rule({"answer": "Text.", "candidate_genes": []})["candidate_genes"] == ["EYA1", "CYP4F11", "ZNF1"]
# AMG_OUTCOME_MATCH=model2: five publications per call with the abstract; the judgements are stored
os.environ["AMG_OUTCOME_MATCH"] = "model2"
s5 = system("question"); s5.llm = FakeLLM('{"1": "no", "2": "yes", "3": "yes", "4": "no"}')
out5 = s5._ledger_candidate_rule({"answer": "Text.", "candidate_genes": []})
assert out5["candidate_genes"] == ["EYA1", "CYP4F11", "ZNF1"] and "We found EYA1 (rs1)" in s5.llm.prompts[0]
assert out5["candidate_trace"]["judged"] == {"1": False, "2": True, "3": True, "4": False}
# AMG_CANDIDATE_AFTER / AMG_CANDIDATE_MAIN: the date comes from the article record
os.environ.update({"AMG_CANDIDATE_AFTER": "2019-12-31", "AMG_CANDIDATE_MAIN": "1"})
s6 = system("question"); s6.llm = FakeLLM('{"1": "no", "2": "yes", "3": "yes", "4": "no"}')
for p_, d_ in dates.items():
    s6.pubmed._article_cache.setdefault(p_, {})["first_date"] = d_
out6 = s6._ledger_candidate_rule({"answer": "Text.", "candidate_genes": []})
assert out6["candidate_genes"] == ["EYA1"] and "after the date of the curated tables" in out6["answer"], out6["candidate_genes"]
for k_ in ("AMG_CANDIDATE_AFTER", "AMG_CANDIDATE_MAIN"):
    os.environ.pop(k_)
# AMG_CANDIDATE_LEAD: ZNF1 is not a main finding and the reading record does not list it first
os.environ["AMG_CANDIDATE_LEAD"] = "2"
s6b = system("question"); s6b.llm = FakeLLM('{"1": "no", "2": "yes", "3": "yes", "4": "no"}')
s6b.paper_digests = [dict(d_, genes_supported=["EYA1", "CYP4F11", "ZNF1"]) if d_["pmid"] == "2" else d_ for d_ in digests]
out6b = s6b._ledger_candidate_rule({"answer": "Text.", "candidate_genes": []})
assert s6b.candidate_lead == 2 and out6b["candidate_genes"] == ["EYA1", "CYP4F11"], out6b["candidate_genes"]
assert out6b["candidate_trace"]["not_lead"] == 1
for k_ in ("AMG_OUTCOME_MATCH", "AMG_CANDIDATE_LEAD"):
    os.environ.pop(k_)
print("3. switch in the pipeline OK")

# ---- 4. discovery lane (AMG_DISCOVERY_LANE) -------------------------------------------------
os.environ.update({"AMG_DISCOVERY_LANE": "AB", "AMG_DISCOVERY_N": "3", "AMG_PUBMED_AFTER": "2020/01/01"})
s7 = system(""); calls = []
def fake_after(term, n):
    calls.append(term)
    ids = ["11", "12"] if "peptic ulcer disease" in term else ["12", "13", "14"]
    return [{"source": "PubMed", "ref": f"PMID:{i}", "pmid": i, "title": f"T{i}", "abstract": f"A{i}", "text": f"T{i}"} for i in ids]
s7.pubmed.search_after_detailed = fake_after
s7.llm = FakeLLM('{"1": "yes", "2": "no"}')                  # lane B: 13 kept, 14 dropped
s7.evidence_log, s7.combo_stats = [], []
s7._discovery_search(Q)
assert len(calls) == 2 and calls[0].startswith("aspirin peptic ulcer disease (polymorphism") and "safety" in calls[1], calls
log = [(e["ref"], e["via"], e["qrank"]) for e in s7.evidence_log]
assert log == [("PMID:11", "discovery:A", 0), ("PMID:12", "discovery:A", 1), ("PMID:13", "discovery:B", 2)], log
assert s7.discovery_stats == {"drug": "aspirin", "outcome": "peptic ulcer disease", "A": 2, "B": 2, "B_kept": 1}
s7._log_evidence("reasoning", "q", [{"source": "PubMed", "ref": "PMID:99", "pmid": "99", "title": "T", "text": "T"}])
assert [d["pmid"] for d in s7._papers_for_digest()] == ["11", "12", "13", "99"]       # the lane is read first
s7.discovery_read_max = 2                                    # AMG_DISCOVERY_READ_MAX: the lane's third hit goes behind
assert [d["pmid"] for d in s7._papers_for_digest()] == ["11", "12", "99", "13"]
s7.discovery_read_max = 5                                    # fewer lane hits than the limit: no change
assert [d["pmid"] for d in s7._papers_for_digest()] == ["11", "12", "13", "99"]
s7.discovery_read_max = 0
# AMG_DIGEST_TITLE_ONLY: a publication without abstract and full text is read from its title
s7.pubmed._article_cache["77"] = {"pmid": "77", "title": "Association of HLA-A*11:01 with drug-induced skin reactions", "abstract": "", "pub_types": ["Letter"]}
s7.pubmed.fetch_fulltext = lambda pmid, max_chars=0: None
paper77 = {"pmid": "77", "title": "Association of HLA-A*11:01 with drug-induced skin reactions", "ref": "PMID:77"}
assert s7._digest_prepare(Q, paper77) is None                # default: no text, no reading record
s7.digest_title_only = True
job77 = s7._digest_prepare(Q, paper77)
assert job77["source"] == "title" and job77["ref"] == "PMID:77" and len(job77["batches"]) == 1
assert job77["batches"][0][0][1] == {"text": "Association of HLA-A*11:01 with drug-induced skin reactions", "section": "Title"}
# a title-only record keeps a gene only when the title names it (the model also answers from memory)
res77 = {"gene_findings": [{"gene": "HLA-A", "variant": "*11:01", "finding": "associated", "basis": "this_study"},
                           {"gene": "HLA-B", "variant": "*58:01", "finding": "associated", "basis": "this_study"}],
         "relevant_paragraphs": [0], "summary": "HLA-A*11:01 and skin reactions", "study_type": "human_cohort"}
rec77 = s7._digest_finish(job77, [res77])
assert rec77["source"] == "title" and rec77["genes_supported"] == ["HLA-A"], rec77["genes_supported"]
job79 = dict(job77, paras=[{"text": "Human leukocyte antigen DRB1\u221704:05 and drug-induced agranulocytosis", "section": "Title"}])
rec79 = s7._digest_finish(job79, [{"gene_findings": [{"gene": "HLA-DRB1", "variant": "*04:05", "finding": "associated", "basis": "this_study"},
                                                      {"gene": "HLA-A", "variant": "", "finding": "associated", "basis": "this_study"}],
                                   "relevant_paragraphs": [0], "summary": "x", "study_type": "human_cohort"}])
assert rec79["genes_supported"] == ["HLA-DRB1"], rec79["genes_supported"]
s7.pubmed._article_cache["78"] = {"pmid": "78", "title": "[Digoxin].", "abstract": "", "pub_types": ["Review"]}
assert s7._digest_prepare(Q, {"pmid": "78", "title": "[Digoxin].", "ref": "PMID:78"}) is None      # a title of fewer than four words says nothing
s7.digest_title_only = False
# AMG_DISCOVERY_WIDE: every hit of the lane queries, a local order by word score, no judge call
import lane_rank
assert lane_rank.word_score("aspirin", "peptic ulcer disease", "EYA1 polymorphism rs123 and peptic ulcer in aspirin users",
                            "Odds ratio 2.1 (95% CI 1.2-3.5) for aspirin ulcer.") == 6
assert lane_rank.word_score("aspirin", "peptic ulcer disease", "EYA1 rs123 and peptic ulcer in aspirin users",
                            "Odds ratio 2.1 (95% CI 1.2-3.5) for aspirin ulcer.") == 5     # no genetics word in the title
assert lane_rank.word_score("aspirin", "peptic ulcer disease", "A review of statins", "No drug here.") == 0
s7.discovery_wide, s7.evidence_log, s7.combo_stats = 100, [], []
wide = {"21": ("A review of analgesics", "Nothing specific."),
        "22": ("CYP2C9 genotype and peptic ulcer bleeding in aspirin users", "Aspirin users with CYP2C9*3 had more ulcer bleeding (odds ratio 2.0, p < 0.01)."),
        "23": ("Aspirin pharmacogenetics", "Genetic variants and aspirin safety; peptic ulcer was not studied in detail."),
        "24": ("Aspirin toxicity and polymorphisms of UGT1A6", "Ulcer disease was more frequent in carriers of rs2070959 (p = 0.03).")}
s7.pubmed.search_after_ids = lambda term, n, sort="pub_date": (["21", "22"] if "peptic ulcer disease" in term else ["22", "23", "24"])
s7.pubmed.fetch_many = lambda ids, chunk=150: [{"source": "PubMed", "ref": f"PMID:{i}", "pmid": i, "title": wide[i][0], "abstract": wide[i][1], "text": wide[i][0]} for i in ids]
s7.llm = FakeLLM("should not be called")
s7._discovery_search(Q)
log_w = [(e["ref"], e["via"], e["qrank"]) for e in s7.evidence_log]
assert log_w == [("PMID:22", "discovery:A", 0), ("PMID:24", "discovery:B", 1), ("PMID:23", "discovery:B", 2)], log_w   # N = 3: the review of lane A is out
assert s7.llm.prompts == [] and s7.discovery_stats["A"] == 2 and s7.discovery_stats["B"] == 2 and s7.discovery_stats["B_kept"] == 2
assert s7.discovery_stats["scores"] == [6, 5, 3], s7.discovery_stats["scores"]
s7.discovery_wide = 0
for k_ in ("AMG_DISCOVERY_LANE", "AMG_DISCOVERY_N", "AMG_PUBMED_AFTER"):
    os.environ.pop(k_)
s8 = system("")
assert s8.discovery_lane == "" and s8.candidate_after == "" and not s8.candidate_main        # defaults: off
assert s8.candidate_lead == 0 and s8.discovery_read_max == 0 and not s8.digest_title_only and s8.discovery_wide == 0
import xml.etree.ElementTree as ET
art = ET.fromstring("<PubmedArticle><MedlineCitation><Article><Journal><JournalIssue><PubDate><Year>2023</Year><Month>Feb</Month></PubDate></JournalIssue></Journal><ArticleDate><Year>2022</Year><Month>11</Month><Day>30</Day></ArticleDate></Article></MedlineCitation><PubmedData><History><PubMedPubDate PubStatus='entrez'><Year>2022</Year><Month>12</Month><Day>2</Day></PubMedPubDate></History></PubmedData></PubmedArticle>")
assert amg.PubMedSearcher._first_public_date(art) == "2022-11-30"
print("4. discovery lane OK")

# ---- 5. evidence kind of a finding (AMG_FINDING_KIND) ---------------------------------------
s9 = system("")
s9.genes = None                                              # no symbol look-up in this test
s9.paper_digests = [{
    "pmid": "55", "ref": "PMID:55", "title": "Plasma VEGF-A and a variant in KCNAB1", "paragraphs": [],
    "study_type": "clinical_trial", "evidence_kind": "protein_biomarker", "drugs_studied": ["aspirin"],
    "endpoint": "peptic ulcer disease", "summary": "x", "genes_supported": ["KCNAB1", "VEGFA"], "genes_refuted": [],
    "gene_findings": [{"gene": "KCNAB1", "variant": "rs6770663", "finding": "associated", "basis": "this_study"},
                      {"gene": "VEGFA", "variant": "", "finding": "associated", "basis": "this_study"}]}]
def cand9():
    s9._build_gene_ledger(Q)
    return {e["gene"]: (e["candidate"], e["evidence_kinds"]) for e in s9.gene_ledger if e["gene"] in ("KCNAB1", "VEGFA")}
assert not s9.finding_kind                                   # default: the kind of the publication for every gene
assert cand9() == {"KCNAB1": (False, ["protein_biomarker"]), "VEGFA": (False, ["protein_biomarker"])}, cand9()
s9.finding_kind = True                                       # the gene with a variant is germline evidence
assert cand9() == {"KCNAB1": (True, ["germline_variant"]), "VEGFA": (False, ["protein_biomarker"])}, cand9()
print("5. evidence kind of a finding OK")
print("CANDIDATE RULE TEST OK")
