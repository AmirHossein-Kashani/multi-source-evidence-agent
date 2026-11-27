"""Offline test of the switches of the second hold-out design (docs/HOLDOUT_PLAN.md):
two-lane search, parallel reading, block-wise ledger trace, the matched single-pass budget and
the fixed candidate rule. PubMed and the model chains are deterministic fakes (no LLM, no
network). Run under the cluster modules:  python tests/test_holdout_v2.py"""
import os, sys, importlib.util, hashlib, time, copy
os.environ.update({
    "LLM_BASE_URL": "http://127.0.0.1:1/v1", "LLM_MODEL": "fake", "AMG_USE_EXTERNAL": "0",
    "AMG_KB_SOURCE": "pharmgkb+pubmed_combo", "AMG_PAPER_DIGEST": "1", "AMG_EVIDENCE_LEDGER": "1",
    "AMG_CONTRADICTION_LAYER": "1", "AMG_PATH_DISCOVERY": "0", "AMG_SEARCH_ROUNDS": "0",
    "AMG_FOLLOWUP_SEARCH": "0", "AMG_MESH_ONLINE": "0", "HF_HUB_OFFLINE": "1",
    "AMG_ANSWER_STYLE": "adr", "AMG_OPEN_PER_PHRASE": "4", "AMG_COMBO_MAX_QUERIES": "6",
})
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, REPO)
spec = importlib.util.spec_from_file_location("amg", os.path.join(REPO, "AMG-with-KG.py"))
amg = importlib.util.module_from_spec(spec); spec.loader.exec_module(amg)

# ---- 1. two-lane search --------------------------------------------------------------
P = amg.PubMedSearcher()
P.after, P.sort, calls = "2023/01/01", "relevance", []
class R:                                             # minimal stand-in for a requests response
    def __init__(self, ids): self.text = "<r>" + "".join(f"<Id>{i}</Id>" for i in ids) + "</r>"
def fake_get(url, params):
    calls.append(params)
    return R(["9", "8", "7", "6"] if "[dp]" in params["term"] else ["1", "8", "2", "3"])
P._get = fake_get
got = P.search_pmids("drug AND gene", 4)
assert got == ["9", "1", "8", "7"], got              # new lane first, alternate, no repeat, cut
assert all(c.get("sort") == "relevance" for c in calls) and len(calls) == 2
assert '("2023/01/01"[dp] : "3000"[dp])' in calls[0]["term"] and calls[1]["term"] == "drug AND gene"
assert P.new_lane == {"9", "8", "7", "6"}
P.after = ""; calls.clear(); P._search_cache.clear()
assert P.search_pmids("drug AND gene", 4) == ["1", "8", "2", "3"] and len(calls) == 1
print("1. two-lane search OK")

# ---- system with fakes ----------------------------------------------------------------
S = amg.AMG_RAG_System(use_openai=True, openai_key="ollama")
q = "Which pharmacogenomic biomarkers predict cisplatin-induced hearing loss, and how strong is the evidence for each?"
GENES = ["ACYP2", "TPMT", "COMT", "SLC22A2", "GSTP1", "XPC", "LRP2", "ABCC3", "SOD2", "WFS1"]
def h(x): return int(hashlib.md5(x.encode()).hexdigest(), 16)
def fake_search(term, max_results=2):                # max_results distinct papers per query
    out = []
    for k in range(max_results):
        p = str(300000 + h(f"{term}#{k}") % 600000)
        out.append({"source": "PubMed", "ref": f"PMID:{p}", "pmid": p, "title": f"Study {k}: {term[:40]}",
                    "abstract": "fake", "text": f"[PMID {p}] fake", "pub_types": ["Journal Article"]})
    return out
def fake_fetch(pmids):
    return [{"pmid": p, "abstract": f"Abstract of {p}.", "pub_types": ["Observational Study"]} for p in pmids]
def fake_fulltext(pmid, max_chars=0):                # every third paper has a long full text
    if int(pmid) % 3:
        return None
    return {"pmcid": f"PMC{pmid}", "via": "pmc_xml", "text": "x",
            "paragraphs": [{"text": f"Paragraph {i} of {pmid}. " + "result " * 150, "section": "Results"}
                           for i in range(12)]}
class FakeDigest:                                    # output depends on the input only
    def invoke(self, d):
        time.sleep(0.01)
        k = h(d["paragraphs"])
        first = int(d["paragraphs"].split("]")[0].strip("["))
        return {"relevant_paragraphs": [first], "summary": f"finding {k % 97}",
                "study_type": "human_cohort", "genes_supported": [GENES[k % 10], GENES[(k // 10) % 10]],
                "genes_refuted": [], "drugs_studied": ["cisplatin"], "evidence_kind": "germline_variant",
                "population": "children", "endpoint": "hearing loss", "direction": "increases"}
class FakeCombo:                                     # writes groups it was not told to avoid
    def __init__(self): self.n = 0
    def invoke(self, d):
        self.n += 1
        return {"combined_queries": [f"cisplatin + gene{self.n}_{i}" for i in range(int(d["max_queries"]))]}
S.pubmed.search_detailed, S.pubmed.fetch_by_pmids, S.pubmed.fetch_fulltext = fake_search, fake_fetch, fake_fulltext
S.paper_digest_chain, S.combo_query_chain = FakeDigest(), FakeCombo()

def reset(base_queries=8):
    """Per-question state as answer_open_question sets it, plus a base retrieval of 8 queries."""
    S.kg = amg.MedicalKnowledgeGraph()
    S.evidence_log, S._phrase_cache, S.combo_stats, S.paper_digests = [], {}, [], []
    S.gene_ledger, S.contradiction_cards, S._current_question = [], [], q
    S.path_candidates, S.rounds, S.off_drug_claims, S._digest_cache = [], [], [], {}
    S.edge_queue, S.ledger_trace, S._n_text_parts, S._budget = amg.EdgeQueue(), [], 0, None
    for i in range(base_queries):
        hits = S._search_term_group(["cisplatin", f"base{i}"], "question_context")
        S._log_evidence("question_context", "base", hits[:2])      # the stage keeps 2 of 4 hits

# ---- 2. parallel reading gives the sequential result ------------------------------------
reset(); S.digest_max_papers, S.trace_block, S.llm_workers = 16, 0, 1
S._assess_base(q); seq = copy.deepcopy(S.paper_digests); seq_parts = S._n_text_parts
seq_ledger = copy.deepcopy(S.gene_ledger)
reset(); S.llm_workers = 5
S._assess_base(q)
assert S.paper_digests == seq and S._n_text_parts == seq_parts and S.gene_ledger == seq_ledger
assert len(S._digest_cache) == 16 and seq_parts > 16          # some papers had several text parts
print(f"2. parallel reading OK ({len(seq)} digests, {seq_parts} reading calls, same result with 1 and 5 workers)")

# ---- 3. block-wise trace: same final state, cumulative counts ---------------------------
reset(); S.trace_block = 6
S._assess_base(q)
assert S.paper_digests == seq and S.gene_ledger == seq_ledger
assert [t["publications"] for t in S.ledger_trace] == [6, 12, 16], [t["publications"] for t in S.ledger_trace]
assert S.ledger_trace[-1]["text_parts"] == seq_parts and S.digest_max_papers == 16
n = [len(t["genes"]) for t in S.ledger_trace]; assert n == sorted(n)
print("3. ledger trace OK", [(t["step"], t["publications"], len(t["genes"])) for t in S.ledger_trace])

# ---- 4. matched single-pass budget -------------------------------------------------------
reset(); S._budget = {"queries": 20, "publications": 40}        # base: 8 queries, 16 publications
S._spend_first_pass_budget(q)
assert len(S.combo_stats) == 20 and S._distinct_queries() == 20  # 12 extra queries, written up front
assert S.digest_max_papers == 40
S._assess_base(q)
assert len(S._digest_cache) == 40, len(S._digest_cache)         # exactly the budget
stages = [e["stage"] for e in S.evidence_log]
assert "first_pass_extra" in stages
# reading order: question-stage hits first, then rank 0 of every other query before any rank 1
stage_of = {e["ref"].replace("PMID:", ""): (e["stage"], e.get("qrank", 0)) for e in S.evidence_log if e["source"] == "PubMed"}
order = [stage_of[p] for p in S._digest_cache]
assert all(st == "question_context" for st, _ in order[:16]), order[:17]
assert [r for _, r in order[16:]] == sorted(r for _, r in order[16:]), order[16:]
assert sum(1 for st, _ in order if st == "first_pass_extra") == 24
print("4a. budget with extra queries OK:", {s: stages.count(s) for s in dict.fromkeys(stages)})
reset(); S._budget = {"queries": 8, "publications": 30}         # no extra query: deeper lists only
S._spend_first_pass_budget(q); S._assess_base(q)
stages = [e["stage"] for e in S.evidence_log]
assert len(S.combo_stats) == 8 and len(S._digest_cache) == 30 and "first_pass_deep" in stages
# a query that repeats an issued one is not counted, and the budget asks for a replacement
reset(); S.combo_stats.append(dict(S.combo_stats[0])); S._budget = {"queries": 10, "publications": 20}
assert len(S.combo_stats) == 9 and S._distinct_queries() == 8
S._spend_first_pass_budget(q)
assert S._distinct_queries() == 10 and len(S.combo_stats) == 11
print("4b. budget with deeper result lists OK:", {s: stages.count(s) for s in dict.fromkeys(stages)})
reset(); S._budget = {"queries": 8, "publications": 10}         # budget below the pool: a cut
S._spend_first_pass_budget(q); S._assess_base(q)
assert len(S._digest_cache) == 10 and "first_pass_deep" not in [e["stage"] for e in S.evidence_log]
print("4c. budget below the pool OK")

# ---- 5. fixed candidate rule ----------------------------------------------------------------
S.digest_max_papers = 16
S.gene_ledger = [{"gene": "AAA", "confidence": 0.6, "candidate": True}, {"gene": "BBB", "confidence": 0.5},
                 {"gene": "CCC", "confidence": 0.4, "candidate": True}, {"gene": "AAA", "confidence": 0.3, "candidate": True},
                 {"gene": "DDD", "confidence": 0.2, "candidate": True}]
S.ledger_candidates = 0
out = S._ledger_candidate_rule({"answer": "Text.", "candidate_genes": ["ZZZ"]})
assert out == {"answer": "Text.", "candidate_genes": ["ZZZ"]}                    # off: untouched
S.ledger_candidates = 2
out = S._ledger_candidate_rule({"answer": "Text.", "candidate_genes": ["ZZZ"]})
assert out["candidate_genes"] == ["AAA", "CCC"] and out["candidate_genes_model"] == ["ZZZ"]
assert out["answer_model"] == "Text." and out["answer"].endswith("AAA, CCC.")
print("5. candidate rule OK")

# ---- 6. full-text cache on disk ----------------------------------------------------------------
import tempfile, json as _json
with tempfile.TemporaryDirectory() as td:
    def searcher():
        X = amg.PubMedSearcher(); X.ft_dir = td; X.n = 0
        X.pmcid_for_pmid = lambda pmid: "PMC1" if pmid == "11" else ""
        def pmc(pmcid): X.n += 1; return [{"text": "Full text paragraph.", "section": "Results"}]
        def epmc(pmid):
            X.n += 1
            if pmid == "33": X._ft_error = True          # a time-out, as the real routine marks it
            return [], ""
        X._pmc_xml_paragraphs, X._europepmc_paragraphs = pmc, epmc
        X._unpaywall_pdf = lambda doi, m: ""; X._pmc_pdf_text = lambda pmcid, m: ""
        return X
    A = searcher()
    assert A.fetch_fulltext("11", 5)["text"] == "Full " and A.fetch_fulltext("22") is None and A.fetch_fulltext("33") is None
    assert sorted(os.listdir(td)) == ["11.json", "22.json"], os.listdir(td)      # the failed one is not stored
    B = searcher()                                        # a second process: served from disk
    r = B.fetch_fulltext("11", 10 ** 7)
    assert r["via"] == "pmc_xml" and r["text"] == "Full text paragraph." and B.fetch_fulltext("22") is None and B.n == 0
    assert B.fetch_fulltext("33") is None and B.n == 1    # the failed one is tried again
print("6. full-text disk cache OK")
print("HOLDOUT V2 TEST OK")
