"""PaperQA2 (FutureHouse; github.com/Future-House/paper-qa) as a literature-agent baseline.

The open-source PaperQA2 agent searches a LOCAL index of papers (web discovery exists only
in the hosted product), so it is given the shared PubMed abstract corpus built by
extbase/build_pubmed_corpus.py: one text file per article with title, PMID, journal, year
and abstract. PaperQA2 indexes it once (embeddings through Ollama's nomic-embed-text), then
runs its agent (paper_search -> gather_evidence -> gen_answer) per question with the same
local qwen2.5:14b. Settings otherwise at PaperQA2 defaults except the model names,
temperature 0, and the evidence/answer-source counts, which are stated in the output.

    python extbase/run_paperqa_baseline.py --corpus <dir> --input q.jsonl --out r.jsonl

--per-question-root <root> replaces --corpus: question <id> is answered from its own index over
<root>/q<id>/ (manifest <root>/manifest_q<id>.csv; extbase/build_equal_corpus.py writes both).
That is the "reading at equal publications" comparison of docs/HOLDOUT_PLAN.md 10.3.

Reading budget (docs/EXPERIMENT_LOG.md step 12; every default is the value of all earlier runs):
  PAPERQA_EVIDENCE_K     text chunks that get a summary call (10; one chunk = 5,000 characters)
  PAPERQA_MAX_SOURCES    summaries that the answer may use (5)
  PAPERQA_SEARCH_COUNT   publications that one local search may add (12; three searches a question)
  PAPERQA_ANSWER_LENGTH  length sentence of the answer prompt (PaperQA2's own: about 200 words)
  PAPERQA_CONCURRENCY    parallel model calls (PaperQA2's own: 4)
  PAPERQA_TIMEOUT        seconds for one question (PaperQA2's own: 500; after it the answer is
                         made from what is there and the row says agent_status=truncated)
  PAPERQA_NUM_CTX        context length of a model call (16384)
"""
import argparse
import json
import os
import re
import time


def patch_get_router():
    """paper-qa 2026.8 builds its tool-selecting agent from `LLMModel.get_router()`, which the
    installed lmi (fhlmi 1.0.7) no longer has. Rebuild the litellm Router from the model's own
    config (the same `model_list` the removed method wrapped)."""
    from lmi.llms import LiteLLMModel
    if hasattr(LiteLLMModel, "get_router"):
        return
    import litellm
    cache = {}

    def get_router(self):
        key = id(self)
        if key not in cache:
            cache[key] = litellm.Router(model_list=self.config["model_list"])
        return cache[key]
    LiteLLMModel.get_router = get_router


def make_settings(corpus: str, index_name: str, manifest: str | None = None):
    from paperqa import Settings
    from paperqa.settings import AgentSettings, AnswerSettings, IndexSettings, ParsingSettings
    host = os.environ.get("OLLAMA_API_BASE", "http://127.0.0.1:11434")
    # ollama_chat/ = Ollama's chat endpoint, which carries the model's native tool calling
    # (needed by the agent); ollama/ would emulate tools through prompting.
    model = "ollama_chat/" + os.environ.get("LLM_MODEL", "qwen2.5:14b")
    llm_cfg = {"model_list": [{"model_name": model,
                               "litellm_params": {"model": model, "api_base": host,
                                                  "temperature": 0,
                                                  "num_ctx": int(os.environ.get("PAPERQA_NUM_CTX", "16384"))}}]}
    emb_cfg = {"model_list": [{"model_name": "ollama/nomic-embed-text",
                               "litellm_params": {"model": "ollama/nomic-embed-text", "api_base": host}}]}
    answer_kw = {"evidence_k": int(os.environ.get("PAPERQA_EVIDENCE_K", "10")),
                 "answer_max_sources": int(os.environ.get("PAPERQA_MAX_SOURCES", "5")),
                 "evidence_summary_length": "about 150 words"}
    if os.environ.get("PAPERQA_ANSWER_LENGTH"):
        answer_kw["answer_length"] = os.environ["PAPERQA_ANSWER_LENGTH"]
    if os.environ.get("PAPERQA_CONCURRENCY"):
        answer_kw["max_concurrent_requests"] = int(os.environ["PAPERQA_CONCURRENCY"])
    agent_kw = {"timeout": float(os.environ["PAPERQA_TIMEOUT"])} if os.environ.get("PAPERQA_TIMEOUT") else {}
    return Settings(
        llm=model, llm_config=llm_cfg,
        summary_llm=model, summary_llm_config=llm_cfg,
        embedding="ollama/nomic-embed-text", embedding_config=emb_cfg,
        temperature=0,
        paper_directory=corpus,
        index_directory=os.path.join(os.path.dirname(corpus.rstrip("/")), "paperqa_index"),
        parsing=ParsingSettings(use_doc_details=False),      # no Crossref/S2 calls per file
        answer=AnswerSettings(**answer_kw),
        agent=AgentSettings(agent_llm=model, agent_llm_config=llm_cfg,
                            index=IndexSettings(name=index_name, paper_directory=corpus,
                                                index_directory=os.path.join(os.path.dirname(corpus.rstrip("/")), "paperqa_index"),
                                                # Keys must stay RELATIVE: paper-qa 2026.8's directory sync compares the
                                                # index keys with relative paths, so absolute keys look like files that
                                                # vanished and every build wipes and re-indexes the whole corpus (33 min
                                                # on a full H100; one job lost its hour to that). The manifest's absolute
                                                # file_location column is still found through the fallback lookup.
                                                use_absolute_paper_directory=False,
                                                manifest_file=manifest,      # title/journal/year per file: no LLM call at index time
                                                # defaults (5 readers, commit after every file) index ~36 files/min
                                                # on this filesystem; the commit is the cost, not the embedding
                                                concurrency=10, batch_size=50),
                            # The index is built once per job by build_index(); ask() must not re-sync it
                            # for every question (rebuild_index defaults to True).
                            rebuild_index=False,
                            search_count=int(os.environ.get("PAPERQA_SEARCH_COUNT", "12")),
                            **agent_kw),
    )


def patch_manifest_empties():
    """On Python < 3.12 paper-qa reads the manifest CSV with empty cells as '' and feeds them to
    DocDetails, whose `year` is an int: one file without a journal/year line aborted the whole
    build. Drop empty cells from a manifest entry before it is validated."""
    import paperqa.agents.search as pqs
    orig = pqs.fetch_kwargs_from_manifest

    def fetch(file_location, manifest, manifest_fallback_location):
        for key in (file_location, manifest_fallback_location):
            entry = manifest.get(key)
            if entry:
                manifest[key] = {k: v for k, v in entry.items() if v not in ("", None)}
        return orig(file_location, manifest, manifest_fallback_location)
    pqs.fetch_kwargs_from_manifest = fetch


async def build_index(settings):
    """Build / sync the index explicitly (ask() would do it implicitly on the first question)
    and report how many files it holds."""
    from paperqa.agents.search import get_directory_index
    patch_manifest_empties()
    idx = await get_directory_index(settings=settings)
    files = await idx.index_files
    failed = sum(1 for v in files.values() if v == "ERROR")
    return len(files), failed


# a parenthesised group, allowing one level of nested parentheses (citation keys are built
# from titles and can contain "(baf312)" and the like)
PAREN = re.compile(r"\s*\((?:[^()]|\([^()]*\))*\)")
CITE_KEY = re.compile(r"\b(?:chunk|pages) [\w\-]+\s*$|unknownauthors|\bpqac-")


def strip_citations(text: str) -> str:
    """Remove PaperQA2's inline citation groups, e.g. "(unknownauthors2016clinicalpharmacogenetics
    chunk 1, ...)": the sources are kept in `references`, and the keys (built from the
    manifest, which has no authors) contain the word "unknown", which the PGxQA refusal rule
    would count as a refusal."""
    def drop(m):
        return "" if CITE_KEY.search(m.group(0)) else m.group(0)
    return PAREN.sub(drop, text or "").strip()


def load_done(out_path: str):
    """Ids already answered. Rows without an answer (errors) are dropped from the file so a
    re-run retries them, matching run_genmedgpt.py's 'failed items are never kept' contract."""
    if not os.path.exists(out_path):
        return set()
    rows = [json.loads(l) for l in open(out_path, encoding="utf-8") if l.strip()]
    good = [r for r in rows if r.get("generated_answer")]
    if len(good) != len(rows):
        with open(out_path, "w", encoding="utf-8") as f:
            for r in good:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
    return {r["id"] for r in good}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--corpus")
    ap.add_argument("--per-question-root", help="one corpus and one index per question: <root>/q<id>/")
    ap.add_argument("--input", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--manifest", help="default: <corpus parent>/paperqa_manifest.csv (extbase/build_paperqa_manifest.py)")
    args = ap.parse_args()
    import asyncio
    from paperqa import ask
    patch_get_router()
    per_q = os.path.abspath(args.per_question_root) if args.per_question_root else None
    if not per_q and not args.corpus:
        ap.error("give --corpus or --per-question-root")
    shared = None
    if not per_q:
        corpus = os.path.abspath(args.corpus)
        manifest = args.manifest or os.path.join(os.path.dirname(corpus), "paperqa_manifest.csv")
        if not os.path.exists(manifest):
            print(f"[paperqa] no manifest at {manifest}; indexing will call the LLM once per file")
            manifest = None
        shared = make_settings(corpus, "pubmed_pgx", manifest)
        t0 = time.time()
        n_files, n_failed = asyncio.run(build_index(shared))
        print(f"[paperqa] index ready: {n_files} files ({n_failed} failed) in {time.time() - t0:.0f}s")

    def settings_for(it):
        """The shared settings, or (per-question mode) settings with the question's own index."""
        if not per_q:
            return shared, None
        corpus_q = os.path.join(per_q, f"q{it['id']}")
        if not os.path.isdir(corpus_q) or not os.listdir(corpus_q):
            raise FileNotFoundError(f"no publications in {corpus_q}")
        man = os.path.join(per_q, f"manifest_q{it['id']}.csv")
        s = make_settings(corpus_q, f"q{it['id']}", man if os.path.exists(man) else None)
        n, failed = asyncio.run(build_index(s))
        return s, {"files": n, "failed": failed}

    items = [json.loads(l) for l in open(args.input, encoding="utf-8")]
    done = load_done(args.out)
    todo = [it for it in items if it["id"] not in done][: (args.limit or None)]
    print(f"[paperqa] {len(done)} answered, {len(todo)} to answer")
    # PAPERQA_AGENT=fake runs PaperQA2's fixed pipeline (paper_search -> gather_evidence ->
    # gen_answer, the same tools in their canonical order) as a second configuration: with a
    # 14B model the tool-selecting agent sometimes answers before it has searched.
    forced = os.environ.get("PAPERQA_AGENT")
    agent_order = (forced,) if forced else ("ToolSelector", "fake")
    system = f"paperqa2:{forced}" if forced else "paperqa2"
    if os.environ.get("PAPERQA_TAG"):          # e.g. clinpgx: the corpus also holds the ClinPGx documents
        system += "+" + os.environ["PAPERQA_TAG"]

    def run(question, agent_type, settings):
        settings.agent.agent_type = agent_type
        resp = ask(question, settings=settings)
        sess = getattr(resp, "session", resp)
        answer = getattr(sess, "answer", "") or getattr(sess, "formatted_answer", "") or str(sess)
        ctxs = getattr(sess, "contexts", []) or []
        keep = max(10, int(os.environ.get("PAPERQA_EVIDENCE_K", "10")))
        refs = [{"ref": getattr(getattr(c, "text", None), "name", ""), "score": getattr(c, "score", None)}
                for c in ctxs[:keep]]
        return answer, refs, {"contexts": len(ctxs), "agent_status": str(getattr(resp, "status", "") or "")}

    with open(args.out, "a", encoding="utf-8") as f:
        for n, it in enumerate(todo, 1):
            t0 = time.time()
            rec = {"id": it["id"], "question": it["question"], "reference": it.get("reference", ""),
                   "system": system, **{k: v for k, v in it.items() if k.startswith("bench_")}}
            # Default agent (LLM tool selection); if that path errors with this model, fall back to
            # the fixed "fake" agent. The agent used is recorded per row.
            for agent_type in agent_order:
                try:
                    st, idx = settings_for(it)
                    if idx:
                        rec["index"] = idx
                    cited, rec["references"], info = run(it["question"], agent_type, st)
                    rec.update(info)
                    rec["generated_answer"], rec["generated_answer_cited"] = strip_citations(cited), cited
                    rec["agent_type"] = agent_type
                    rec.pop("error", None)
                    break
                except Exception as e:
                    rec.update({"generated_answer": "", "error": f"{agent_type}: {type(e).__name__}: {e}"})
                    print(f"[paperqa] id={it['id']} {agent_type} failed: {e}")
            rec.update({"risk_genes": [], "drugs": [], "seconds": round(time.time() - t0, 1)})
            f.write(json.dumps(rec, ensure_ascii=False) + "\n"); f.flush()
            print(f"[paperqa] {n}/{len(todo)} id={it['id']} {rec['seconds']}s len={len(rec['generated_answer'])}")


if __name__ == "__main__":
    main()
