"""Question-matched candidate rule for the answer step (docs/HOLDOUT_PLAN.md section 12).

The first rule (AMG_LEDGER_CANDIDATES=K alone) lists the K most confident ledger candidates.
Two things were wrong with it on the development runs:

  * a candidate is any gene that a publication supports for the drug, whatever the publication
    studied -- a study of aspirin-intolerant asthma gave candidates for a question about
    peptic ulcer;
  * most candidates rest on one publication and have the same confidence, so the cut at K
    fell in alphabetical order.

This rule keeps a candidate only when a supporting publication studied the outcome of the
question, drops the ones the ledger itself rates very low, and puts the main findings first:

  on the question   the endpoint that the reading step recorded for the publication, or its
                    title, holds an outcome word of the question (AMG_OUTCOME_MATCH=words), or
                    the model judged that the study measured the outcome of the question
                    (AMG_OUTCOME_MATCH=model; section 12.6 -- words fail on plain synonyms:
                    "myelosuppression" against "severe hematology adverse effects")
  main finding      the title or the abstract of such a publication names the gene

    order = main-finding publications (most first), on-question publications, ledger
            confidence, ledger order;  list = the first K

Refinements of 2026-11-27 (docs/HOLDOUT_PLAN.md section 13), all off by default:

  after          keep a gene only when one of its on-question publications became public after
                 a date (the date of the tables: what the literature added since then); the
                 two conditions below are then tested on these later publications only
  require_main   keep a gene only when it is a main finding of an on-question publication
  lead=N         keep a gene only when it is a main finding or one of the first N genes that the
                 reading step recorded for an on-question publication (`genes_supported` is in
                 reading order: abstract first, then the text and the tables, so the first
                 genes are the leading results of the study); ties at the cut then fall in
                 this order and no longer in ledger order (section 13.6)
  judge with abstract (AMG_OUTCOME_MATCH=model2)   the model sees the abstract too and judges
                 five publications per call; the first judge saw the recorded endpoint and the
                 title, and called "hemodynamic instability" another outcome than bradycardia

The module is pure (no model call, no network): the pipeline calls it from
`_ledger_candidate_rule` (AMG_CANDIDATE_RULE=question) and `replay_answer_step.py` applies it
to stored result files, so a replay is what the pipeline would have listed.
"""
import re
from typing import Callable, Dict, Iterable, List, Optional, Set, Tuple

# Words of a question that do not name its outcome: function words, the vocabulary of
# pharmacogenomic questions, and words that qualify an outcome without naming it.
GENERAL_WORDS = set("""
which what how who the and for each any are was were has have had with from that this these those
not but its their than then into about between among strong strength evidence note disagreement
sources source pharmacogenomic pharmacogenomics pharmacogenetic pharmacogenetics biomarker
biomarkers gene genes genetic variant variants predict predicts predictor predictors induced
associated related caused drug drugs patients patient treated treatment therapy risk adverse
reaction reactions event events effect effects toxicity toxicities severe acute chronic disease
diseases disorder disorders syndrome injury increased decreased shortened prolonged abnormality
abnormal""".split())

MIN_CONFIDENCE = 0.25          # evidence_ledger.LABEL_LOW: below it the ledger's label is "very_low"

_WORD = re.compile(r"[a-z0-9]+")


def stem(word: str) -> str:
    """Crude suffix cut, enough to join 'neuropathy' / 'neuropathic' / 'neuropathies'."""
    for suf in ("ies", "es", "s", "ic", "ia", "y"):
        if len(word) > len(suf) + 4 and word.endswith(suf):
            return word[:-len(suf)]
    return word


def stems(text) -> Set[str]:
    """Stems of every word of at least three characters."""
    return {stem(w) for w in _WORD.findall(str(text or "").lower()) if len(w) > 2}


def question_outcome_words(question: str, drug_names: Iterable[str] = (),
                           outcome_synonyms: Iterable[str] = ()) -> Set[str]:
    """Stems of the outcome words of a question.

    The words of the question without the drug names and the general words, plus the words of
    the given synonyms of its outcome (MeSH entry terms of the phenotype that the tables'
    vocabulary finds in the question; none when it finds no phenotype)."""
    drugs = {w for d in drug_names for w in _WORD.findall(str(d).lower())}
    out = {w for w in _WORD.findall(str(question or "").lower())
           if len(w) > 2 and w not in GENERAL_WORDS and w not in drugs}
    for syn in outcome_synonyms:
        out |= {w for w in _WORD.findall(str(syn).lower()) if len(w) > 2 and w not in GENERAL_WORDS}
    return {stem(w) for w in out}


def gene_pattern(gene: str):
    """The symbol as a whole token ('HLA-B' matches 'HLA-B*39:01', not 'HLA-B27X')."""
    return re.compile(r"(?<![A-Za-z0-9])" + re.escape(gene.upper()) + r"(?![A-Za-z0-9])")


def source_pmid(ref: str) -> str:
    """'PMID:123/PMC9#p4' -> '123'; '' for a curated row."""
    ref = str(ref or "")
    if ref.startswith("ClinPGx"):
        return ""
    return ref.split("#")[0].split("/")[0].replace("PMID:", "").strip()


NO_POSITION = 99      # a gene that the reading record does not hold in `genes_supported`


def _supporting_pmids(entry: dict) -> Set[str]:
    refs = entry.get("supporting_refs")
    if refs is None:                                   # result files written before 2026-11-21
        refs = [s.get("ref") for s in entry.get("supporting", [])]
    return {source_pmid(r) for r in refs} - {""}


def rank_candidates(gene_ledger: List[dict], paper_digests: List[dict], q_words: Set[str],
                    abstract_of: Optional[Callable[[str], str]] = None, k: int = 10,
                    min_confidence: float = MIN_CONFIDENCE,
                    judged: Optional[Dict[str, bool]] = None,
                    after: str = "", date_of: Optional[Callable[[str], str]] = None,
                    require_main: bool = False, lead: int = 0) -> Tuple[List[str], dict]:
    """The candidate list of the answer and a trace of how it was made.

    gene_ledger     the ledger of the question (evidence_ledger.build_ledger), most confident first
    paper_digests   the reading records of the question (`pmid`, `endpoint`, `title`)
    q_words         question_outcome_words(...)
    abstract_of     pmid -> title and abstract as one text ('' when unknown); the digest title
                    is used when it gives nothing
    judged          pmid -> the model's judgement "the study measured the outcome of the
                    question" (judge_prompt / parse_judgement); a publication without a
                    judgement falls back to the outcome words
    after           'YYYY-MM-DD' (or 'YYYY/MM/DD'): a gene stays only when an on-question
                    publication has a first public date later than this day; date_of gives the
                    date of a pmid ('' = unknown, which counts as not later); the digest field
                    `first_date` is used when date_of gives nothing. require_main and lead are
                    then tested on these later publications only (the order of the list still
                    counts every on-question publication)
    require_main    a gene stays only when an on-question publication names it in its title
                    or abstract
    lead            N > 0: a gene stays only when it is a main finding or one of the first N
                    genes in `genes_supported` of an on-question reading record; equal rows are
                    then ordered by this position (0 = the first gene of a record)
    Returns (genes, trace); trace = {"listed": [...], "off_question": n, "very_low": n,
    "not_after": n, "not_main": n, "not_lead": n, "candidates": n, "question_words": [...]}."""
    after = str(after or "").replace("/", "-")
    digest = {str(d.get("pmid", "")): d for d in paper_digests or []}
    groups: Dict[str, List[dict]] = {}
    for e in gene_ledger or []:
        groups.setdefault(str(e.get("gene", "")).upper(), []).append(e)
    cands = [g for g, es in groups.items() if g and any(e.get("candidate") for e in es)]

    def on_question(pmid: str) -> bool:
        if judged is not None and pmid in judged:
            return bool(judged[pmid])
        d = digest.get(pmid) or {}
        return bool(q_words & (stems(d.get("endpoint")) | stems(d.get("title"))))

    def names_gene(pmid: str, pat) -> bool:
        text = (abstract_of(pmid) if abstract_of else "") or (digest.get(pmid) or {}).get("title") or ""
        return bool(pat.search(text.upper()))

    def later(pmid: str) -> bool:
        d = (date_of(pmid) if date_of else "") or (digest.get(pmid) or {}).get("first_date") or ""
        return bool(d) and str(d).replace("/", "-") > after

    def position(pmid: str, gene: str) -> int:
        sup = [str(x).upper() for x in (digest.get(pmid) or {}).get("genes_supported") or []]
        return sup.index(gene) if gene in sup else NO_POSITION

    lead = max(int(lead or 0), 0)
    rows, off, low, old, side, tail = [], 0, 0, 0, 0, 0
    for rank, g in enumerate(cands):
        es = groups[g]
        pmids = set().union(*(_supporting_pmids(e) for e in es))
        conf = max(e.get("confidence", 0.0) for e in es if e.get("candidate"))
        rel = sorted(p for p in pmids if on_question(p))
        if not rel:
            off += 1
            continue
        if conf < min_confidence:
            low += 1
            continue
        # with the date condition, the conditions below are tested on the later publications
        # only: the gene must be a main or leading finding of a publication after the date
        scope = [p for p in rel if later(p)] if after else rel
        if not scope:
            old += 1
            continue
        pat = gene_pattern(g)
        main = [p for p in rel if names_gene(p, pat)]
        main_scope = [p for p in main if p in scope]
        if require_main and not main_scope:
            side += 1
            continue
        pos = min(position(p, g) for p in scope) if lead else 0
        if lead and not main_scope and pos >= lead:
            tail += 1
            continue
        rows.append({"gene": g, "main_finding": len(main), "on_question": len(rel),
                     "confidence": conf, "publications": rel, "rank": rank, "position": pos})
    rows.sort(key=lambda r: (-r["main_finding"], -r["on_question"], -r["confidence"], r["position"], r["rank"]))
    listed = rows[:max(k, 0)]
    trace = {"candidates": len(cands), "off_question": off, "very_low": low,
             "not_after": old, "not_main": side, "not_lead": tail, "after": after,
             "require_main": bool(require_main), "lead": lead,
             "beyond_k": max(len(rows) - len(listed), 0),
             "question_words": sorted(q_words),
             "outcome_match": "model" if judged is not None else "words",
             "listed": [{x: r[x] for x in ("gene", "main_finding", "on_question", "confidence", "publications")
                         + (("position",) if lead else ())} for r in listed]}
    return [r["gene"] for r in listed], trace


def candidate_publications(gene_ledger: List[dict], paper_digests: List[dict],
                           abstract_of: Optional[Callable[[str], str]] = None) -> List[dict]:
    """The supporting publications of the ledger candidates: [{pmid, endpoint, title}], sorted
    by pmid -- what the model is asked to judge. With abstract_of (pmid -> text) every record
    also holds `abstract` (the judge of AMG_OUTCOME_MATCH=model2)."""
    digest = {str(d.get("pmid", "")): d for d in paper_digests or []}
    cand = {str(e.get("gene", "")).upper() for e in gene_ledger or [] if e.get("candidate")}
    pmids = set()
    for e in gene_ledger or []:
        if str(e.get("gene", "")).upper() in cand:
            pmids |= _supporting_pmids(e)
    out = [{"pmid": p, "endpoint": str((digest.get(p) or {}).get("endpoint") or ""),
            "title": str((digest.get(p) or {}).get("title") or "")} for p in sorted(pmids)]
    if abstract_of is not None:
        for r in out:
            r["abstract"] = " ".join(str(abstract_of(r["pmid"]) or "").split())[:ABSTRACT_CHARS]
    return out


JUDGE_BATCH = 10
JUDGE_BATCH_ABSTRACT = 5       # with abstracts: five studies per call
ABSTRACT_CHARS = 1500

# Second judge (AMG_OUTCOME_MATCH=model2): the model sees the abstract, and the wording does
# not assume that the question asks about an adverse reaction.
JUDGE_PROMPT_ABSTRACT = """You compare the outcome of a question with the outcomes that studies measured.

Question: {question}

For each study below, decide whether the study measured the outcome of the question.
Answer "yes" when the study measured the same outcome, a form, a grade or a sign of it, a measurement of it, or a wider group of outcomes that includes it. A study with several outcomes counts when one of them is the outcome of the question.
Answer "no" when the study measured only other outcomes, for example another adverse reaction, or the efficacy of the drug when the question asks about an adverse reaction.

Studies:
{studies}

Return only a JSON object that maps each study number to "yes" or "no", for example {{"1": "yes", "2": "no"}}."""

JUDGE_PROMPT = """You compare the outcome of a question with the outcomes that studies measured.

Question: {question}

For each study below, decide whether the outcome that the study measured is the outcome of the question.
Answer "yes" when it is the same condition, a form, a grade or a sign of it, a measurement of it, or a wider group of adverse reactions that includes it.
Answer "no" when it is a different adverse reaction, the response to the drug or its efficacy, drug concentrations or pharmacokinetics, a dose, or another disease.

Studies:
{studies}

Return only a JSON object that maps each study number to "yes" or "no", for example {{"1": "yes", "2": "no"}}."""


def judge_prompt(question: str, pubs: List[dict]) -> str:
    """The prompt for one batch of publications ([{pmid, endpoint, title}]; with `abstract`
    in the records the second judge prompt is used)."""
    if any("abstract" in p for p in pubs):
        blocks = [f"Study {i}\ntitle: {p.get('title') or 'not stated'}\n"
                  f"outcome recorded by the reader: {p.get('endpoint') or 'not stated'}\n"
                  f"abstract: {p.get('abstract') or 'not available'}" for i, p in enumerate(pubs, 1)]
        return JUDGE_PROMPT_ABSTRACT.format(question=str(question).strip(), studies="\n\n".join(blocks))
    lines = [f"{i}. outcome measured: {p.get('endpoint') or 'not stated'} | title: {p.get('title') or 'not stated'}"
             for i, p in enumerate(pubs, 1)]
    return JUDGE_PROMPT.format(question=str(question).strip(), studies="\n".join(lines))


def parse_judgement(text: str, pubs: List[dict]) -> Dict[str, bool]:
    """pmid -> True / False from the model's reply; a study without a readable answer is left out."""
    out: Dict[str, bool] = {}
    for num, ans in re.findall(r'"?(\d+)"?\s*:\s*"?\s*(yes|no|true|false)\b', str(text or ""), flags=re.I):
        i = int(num) - 1
        if 0 <= i < len(pubs) and pubs[i]["pmid"] not in out:
            out[pubs[i]["pmid"]] = ans.lower() in ("yes", "true")
    return out


RULE_SENTENCE_AFTER = (" Candidate genes from publications after the date of the curated tables "
                       "(evidence ledger; studies of this outcome only, main findings first; the "
                       "tables do not hold them for this drug and they need verification): ")
RULE_SENTENCE = (" Candidate genes from the literature that the curated tables do not hold for this "
                 "drug (evidence ledger; studies of this outcome only, main findings first; they "
                 "need verification): ")
