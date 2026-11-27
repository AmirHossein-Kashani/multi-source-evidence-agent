"""Offline test of the second candidate rule of the answer step (docs/HOLDOUT_PLAN.md section 12):
candidate_rule.py alone (stdlib), then the switch AMG_CANDIDATE_RULE=question in the pipeline.
No LLM and no network. Run under the cluster modules:  python tests/test_candidate_rule.py"""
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
os.environ.pop("AMG_OUTCOME_MATCH")
print("3. switch in the pipeline OK")
print("CANDIDATE RULE TEST OK")
