# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repo is

AMG-RAG (EMNLP 2025 Findings paper, arXiv:2502.13010) builds a per-question medical knowledge graph with an LLM and reasons over it to answer medical QA. The original code targets multiple-choice benchmarks (MedQA/MedMCQA). The current work adapts it to the **open-ended GenMedGPT-5k dataset** (patient question → free-text doctor reply) and runs experiments on the Nibi cluster (Digital Research Alliance of Canada) with a remote Ollama LLM.

## Commands

```bash
source .venv/bin/activate                      # local venv (on cluster: module load StdEnv/2023 python/3.11.5 arrow/17.0.0 first)

python convert_genmedgpt.py                    # raw HF json -> dataset/GenMedGPT-5k/genmedgpt5k.jsonl (5452 items)
python convert_genmedgpt.py --limit 5          # small *_debug.jsonl for smoke tests

python test_llm.py                             # quick connectivity check against the LLM endpoint

python run_genmedgpt.py --n 50 --offset 0      # batch inference -> results/genmedgpt5k_results.jsonl
sbatch run_genmedgpt_alliance.bash             # same thing as a SLURM job (CPU-only)
sbatch --export=ALL,GENMED_N=500,GENMED_OFFSET=50 run_genmedgpt_alliance.bash   # override slice

python eval_genmedgpt.py                       # BERTScore (roberta-large, rescaled) -> results/genmedgpt5k_scores.csv
python eval_genmedgpt.py --judge               # + LLM-as-judge (weak llama3.1:8b approximation of the paper's GPT-4 ranking)
```

No linters. Offline tests for the phase-15 modules live in `tests/` (see the Phase 15 section).

## LLM routing (env vars, read in `AMG_RAG_System.__init__`)

- `LLM_BASE_URL` — if set, ALL LLM calls go through `ChatOpenAI` to this OpenAI-compatible endpoint. In practice this is the user's own Ollama server exposed through an **ngrok free tunnel** (URL hardcoded in `run_genmedgpt_alliance.bash` and as the default in `eval_genmedgpt.py` — update both if the tunnel URL changes).
- `LLM_MODEL` (llama3.1:8b), `LLM_EXTRA_HEADERS` (ngrok needs `{"ngrok-skip-browser-warning": "true"}`).
- `AMG_USE_EXTERNAL=0` — offline mode: no PubMed, no Wikipedia, no Chroma/embeddings; the KG is built from the question text alone. The GenMedGPT experiments run this way, so results are a system-level ablation of the paper, not a reproduction.
- `.env` holds `OPENAI_API_KEY=ollama` (any non-empty string satisfies the client) and optional `pubmed_api`.

The ngrok tunnel dies when the host machine sleeps (`ERR_NGROK_3200`). The runner aborts after 3 consecutive failures for this reason — don't remove that guard.

## Architecture

`AMG-with-KG.py` is the whole system. The filename contains hyphens, so it **cannot be imported normally** — load it via `importlib.util.spec_from_file_location` (see `load_amg_module()` in `run_genmedgpt.py`).

Pipeline per question: entity extraction (LLM, relevance-scored) → bidirectional relation extraction between entity pairs (LLM) → optional external evidence (PubMed/Wikipedia) → entity summarization → chain-of-thought over graph paths → answer. All stages are LangChain `PromptTemplate | llm | StructuredOutputParser` chains built in `_setup_chains()`. The graph lives in `MedicalKnowledgeGraph` (networkx DiGraph + confidence-scored entities/relations).

Two entry points on `AMG_RAG_System`:
- `answer_question(question_data)` — original MCQ path (question + options → letter answer).
- `answer_open_question(question_data)` — open-ended path added for GenMedGPT-5k (question → free-text reply via `reason_open_with_graph`). The batch runner resets `system.kg` to a fresh graph before each question so entities don't bleed across items.

`Simple_AMG_RAG.py` and `create_VDB.py` are from the original paper repo and are not part of the GenMedGPT flow.

## GenMedGPT result-file contract

- `run_genmedgpt.py` appends JSONL and is resume-safe: on start it collects ids with a real answer and skips them; **failed items are never written**, so a re-run retries them.
- `"Unable to generate a reliable answer for this question."` is the salvage-fallback sentinel from `AMG_RAG_System._salvage_open_answer` meaning every LLM call failed. It is duplicated as `FALLBACK_ANSWER` in `run_genmedgpt.py` and `eval_genmedgpt.py` — keep all three in sync.
- `eval_genmedgpt.py` drops empty/fallback rows and dedups by id (last row wins) before scoring.
- `results/genmedgpt5k_results.bad.jsonl` is quarantined junk from a run where the tunnel died mid-batch; ignore it.

## PharmGKB / ADR experiment (second dataset, self-hosted Qwen)

A second open-ended experiment reuses the GenMedGPT pipeline on the **PharmGKB / ADR** pharmacogenomics dataset (Google-Drive `ADR_DataSet.zip`, unzipped to `dataset/ADR_DataSet/`). These tables are a knowledge base, not a Q&A set, so we synthesize QA pairs (**Framing 1 / text dataset**).

```bash
python convert_pharmgkb.py                 # var_drug_ann.tsv -> dataset/PharmGKB/pharmgkb.jsonl (12,173 items)
python convert_pharmgkb.py --source both   # + var_pheno_ann.tsv
python convert_pharmgkb.py --limit 5       # pharmgkb_debug.jsonl smoke test

bash  setup_ollama.bash                     # LOGIN node: install rootless Ollama + pull qwen2.5:14b into ../AMG-RAG-models/ollama
sbatch run_pharmgkb_alliance.bash           # GPU job: serve Qwen locally + run batch -> results/pharmgkb_results.jsonl
```

- Converter templates a question from gene/variant/drug and uses the curated `Sentence` column as the gold reference (no answer leakage — the effect/direction lives only in the reference). Output schema matches `run_genmedgpt.py` (`{id, question, reference, ...}`), so the same runner and `eval_genmedgpt.py` (BERTScore) are reused.
- `AMG_ANSWER_STYLE=pgx` (env, read in `__init__`) switches `reason_open_with_graph` to `open_pgx_answer_chain` — a terse factual pharmacogenomics reply instead of the empathetic GenMedGPT doctor reply. Default `doctor` preserves the GenMedGPT behaviour.

### Retrieval phases, provenance, and full text (phases 3-5)

The ADR/ClinPGx experiment is organized as retrieval "phases", selected via env vars read in `AMG_RAG_System.__init__` and routed through `_evidence_search_detailed` (the single retrieval seam):

- **Phase 3** (`AMG_KB_SOURCE=pharmgkb`, aka setup3): offline ClinPGx tables only (`pgx_kb.py`). Runs as condition C of `run_adr_alliance.bash`.
- **Phase 4** (`AMG_KB_SOURCE=pharmgkb+pubmed`): ClinPGx first, then a **PubMed check** — the exact PMIDs `relationships.tsv` cites for the retrieved gene-drug pairs are fetched from PubMed (`via: clinpgx_citation`), topped up with a live esearch on the query. Forces PubMed on regardless of `AMG_USE_EXTERNAL`; needs internet (NCBI E-utilities).
- **Phase 5** (add `AMG_PUBMED_FULLTEXT=1`): PubMed abstracts used at the *reasoning* stage are upgraded to **PMC full text** (elink PMID→PMCID → JATS XML `<body>`; open-access PDF via `pypdf` as fallback — pypdf is optional, the PDF path silently skips if it's missing). `AMG_FULLTEXT_MAX_CHARS` (default 3000) caps how much of each article enters the prompt — mind the serving model's context window (Ollama default num_ctx is small).
- `sbatch run_adr_phase45_alliance.bash` runs phases 4 then 5 on the ADR discovery set (aborts cleanly if NCBI is unreachable from the compute node).

**Provenance**: every retrieval (ClinPGx row, PubMed abstract, PMC full text, Wikipedia summary) is logged to `AMG_RAG_System.evidence_log` with a stage tag (`question_context`, `entity:<name>`, `reasoning`) and a stable ref (`PMID:xxx`, `PMID:xxx/PMCxxx`, `ClinPGx:GENE/variant:Llevel`, `Wikipedia:title`). Both entry points attach `references` (deduped citations via `collect_references()`) and `evidence_log` to the result, and `run_genmedgpt.py` persists both fields in the results JSONL. The log resets per question in `answer_question`/`answer_open_question`. `PubMedSearcher` caches per-PMID (abstract + full text) and rate-limits NCBI calls to ~3/s.

### Phase 15: edge queue, typed-path discovery, search rounds (`docs/PLAN.md`)

Everything is behind env vars read in `__init__`; with none set, phase 13 reproduces unchanged. `sbatch run_adr_phase15_alliance.bash` turns them all on.

- `AMG_PATH_DISCOVERY=1` — `graph_paths.py` proposes gene–drug edges absent from ClinPGx via typed 2-hop paths over the *global* tables (A: gene–outcome, B: gene–gene with Adamic–Adar hub penalty, C: gene–drug class). Curated rows only; LLM-hypothesised edges never compose into paths.
- `AMG_SEARCH_ROUNDS=N`, `AMG_QUERY_BUDGET=k` — `edge_queue.py` holds every candidate (gene, drug, outcome) as an `Edge` with status/provenance/prior; each round `select()` spends `k` queries by uncertainty × prior (a third reserved for untested edges), `_run_search_rounds` digests new papers, rebuilds ledger + cards, writes literature edges back into `kg`, and stops early when no cohort-or-better paper was read.
- `AMG_FOLLOWUP_SEARCH=1` — `contradiction_layer.followup_queries` turns unresolved cards into the next queries (INSUFFICIENT → `[pt]` design filter, CONTEXT-DEPENDENT → the separating axis value).
- `mesh_terms.py` — MeSH synonyms and tree parents through E-utilities, cached in `dataset/mesh_cache.json` (`AMG_MESH_ONLINE=0` = cache only). Used for outcome grouping (`outcome_family`) and drug-class matching in `pgx_kb` (`expand_drug_detailed`, `association_detailed` with `match=exact|class`).
- Ledger changes (`evidence_ledger.py`): groups are gene + drug + **outcome**; `Claim` carries `outcome`, `evidence_kind`, `drug_match`, `proposed_via`; `drug_match=mismatch` claims (paper studied another drug) are excluded and logged in `result["off_drug_claims"]`; literature-only pairs with ≥2 independent cohort-or-better sources start from base 0.45 (max ≈0.64, never "high"); `uncurated_literature_claim` no longer sets `disputed`; `ledger_to_prompt` adds a candidates block outside the 12-entry cut. `claims_by_pair` and `build_cards` are keyed by the 3-tuple.
- Digest (`_digest_one_paper`): new fields `drugs_studied`, `evidence_kind`; study type = majority over chunks, overridden by PubMed `PublicationType` when it names a design; retracted papers skipped; digests cached per question in `_digest_cache` so later rounds only read new papers.
- Result JSONL gains `path_candidates`, `edge_queue`, `search_rounds`, `off_drug_claims`.
- Tests: `tests/` — `test_phase15_modules.py`, `test_phase15_ledger.py` (stdlib + tables; MeSH test needs network or the cache) and `test_phase15_system.py` (full loop with fake PubMed/digest; run under `module load StdEnv/2023 python/3.11.5 arrow/17.0.0` + `.venv`).

### Benchmarks (`run_bench_alliance.bash`, results in `results/benchmarks.md`)

- `dataset/PGxCorpus/` and `dataset/PGxQA/` are shallow clones (git-ignored; they carry their own `.git`, so nothing inside them can be tracked); fetch commands are in `.gitignore`. `convert_pgxqa.py` builds the 76-item subset as `dataset/pgxqa_eval.jsonl`, which is tracked; `make_masked_recovery.py` writes class-aware masked ClinPGx tables + questions to `dataset/ADR_DataSet_masked/` (TSVs ignored, task files tracked).
- One GPU job per stage: `sbatch --export=ALL,BENCH_STAGE=pgxcorpus|masked|pgxqa15|pgxqa_base|pgxqa_ablate run_bench_alliance.bash`; the `masked` stage runs LLM-only, phase 13 and phase 15 on the masked tables. The `pgxqa_ablate` stage runs the ablation ladder (tables only, phase 13 at equal budget, plain RAG) as chained 1-h full-H100 jobs; every condition resumes. Scoring: `eval_pgxcorpus.py --score`, `eval_masked_recovery.py`, `eval_pgxqa.py` (takes `name=results/<file>.jsonl`; `--ci 2000 --ci-ref phase15` adds bootstrap intervals and paired tests; BERTScore needs the CPU job `run_bench_score_alliance.bash`), `eval_pgxqa_extra_genes.py` (where the extra drug→genes answers come from). External published systems run from `run_extbase_alliance.bash` (`EXT_STAGE=medrag|imedrag|lightrag|paperqa|paperqa_clinpgx`), code under `extbase/`, environments under `/scratch/kashi77/ext_baselines/`. `docs/ARCHITECTURE.md` describes the current pipeline in call order.
- **Temporal hold-out** (`results/holdout/README.md` lists the run folders; every folder holds the results, the settings of each condition and the code state). `make_temporal_holdout.py` cuts the two KB tables back to a date (default 2022-12-31; rows whose PMIDs are all later are dropped, dates from `pmid_dates.py` → `dataset/pmid_dates.json`; summary annotations by their first history entry) and writes `dataset/ADR_DataSet_<year>/` (TSVs ignored, `holdout_questions.jsonl` / `holdout_pairs.json` / `holdout_stats.json` are the task). Gold = toxicity associations ClinPGx curated from later papers for a gene the old tables do not hold for the drug. Test slice: 2022 (33 questions, 68 items); development slice: `--cutoff 2019-12-31 --gold-until 2022-12-31` (22 questions, 45 items).
  - First design (`BENCH_STAGE=holdout`, results in `results/holdout/v1_2026-11-17/`): LLM-only, tables only, plain RAG, the no-rounds pipeline and the full pipeline as three parallel runner processes on one full H100. Switches added for it, all defaulting to the old behaviour: `AMG_PUBMED_PER_STAGE`, `AMG_PUBMED_PROMPT_ITEMS`, `AMG_ROUND_INTERLEAVE`, `AMG_DIGEST_CONTEXT_CHARS`, `AMG_NCBI_MIN_INTERVAL`.
  - Second design (`BENCH_STAGE=holdout2`, plan and frozen settings in `docs/HOLDOUT_PLAN.md`): `AMG_PUBMED_SORT=relevance` (the built-in esearch has no sort key = newest first, also in the original AMG-RAG code), `AMG_PUBMED_AFTER` (second search lane: publications after the date of the tables), `AMG_LLM_WORKERS` (parallel reading and relation calls), `AMG_DIGEST_MAX_GENES`, `AMG_LEDGER_CANDIDATES` (answer's candidate list = top-K ledger candidates), `AMG_TRACE_BLOCK` (`ledger_trace` in the results), `AMG_READ_BUDGET_FILE` (single pass at the per-question budget of the iterative run; `make_read_budget.py` writes the file from `read_counts`). Conditions `iter`, `single`, `plainrag`, `iter_nodate`; `H2_SET=dev|test`, `H2_OUT=<run folder>`. Offline test: `tests/test_holdout_v2.py`.
  - Scoring: `eval_temporal_holdout.py name=<run folder>/<cond>.jsonl ... --graph-only 10 50 --pgxmine <pgxmine_collated.tsv> --ci 5000 --ci-ref iter --cost --trace --k-sweep 5 10 15 20 --items` (`--graph-only` and `--pgxmine` add no-reading controls: typed paths over the old tables, and the PGxMine look-up stored under `/scratch/kashi77/ext_baselines/pgxmine/`; `--questions/--old-clinvar/--old-rel` select the development slice).
  - Second reading step (`docs/HOLDOUT_PLAN.md` section 11; defaults = the first reading step): `AMG_DIGEST_TABLES=1` stores the tables of a PMC article in the full-text cache (`tables` key) and reads them as text parts (at most `AMG_DIGEST_TABLE_PARTS`=6 per publication); `AMG_DIGEST_PROMPT=v2` asks for one finding per gene (`gene`, `variant`, `finding`, `basis`), and `_digest_finish` makes the two gene lists from the findings (own results decide; `_split_genes` separates alleles and joined names). `H2_READER=v1|tables|prompt|v2` selects the reader in `holdout2`. `refresh_fulltext_tables.py` adds tables to texts that are already cached (login node).
  - Reading benchmark (reading step alone, same publications for every reader): `make_reading_bench.py` builds the pairs from run files (`dataset/reading_bench/dev.jsonl` excludes every publication that a test run retrieved; `test.jsonl`), `BENCH_STAGE=readbench` (`RB_SET=dev|test`, `RB_OUT`, `RB_READERS=v1+tables+prompt+v2`) runs `run_reading_bench.py`, `eval_reading_bench.py v1=<f> v2=<f> --pairs <pairs> --ci 5000 --ref v1 --items` scores, `eval_reading_loss.py --bench <pairs> v2=<f>` says where the missed points are. Results in `results/holdout/reading_bench/`. Offline test: `tests/test_reader_v2.py`.
  - Answer step, second candidate rule (`docs/HOLDOUT_PLAN.md` section 12; default = the first rule, the K most confident candidates): `AMG_CANDIDATE_RULE=question` (`candidate_rule.py`, no model call) keeps the ledger candidates that have a supporting publication on the outcome of the question, drops the ones the ledger rates very low, and lists main findings (gene in title or abstract) first; `AMG_OUTCOME_MATCH=model` lets the model judge the outcome match (one call per ten publications; default `words` = shared outcome words, which fails on synonyms). The result gains `candidate_trace`. `replay_answer_step.py` applies the rule to a stored run file (no search, no reading, so the run-to-run variation of the search cannot enter); `BENCH_STAGE=outcomematch` (`judge_outcome_match.py`, a MIG slice, minutes) writes the model's judgements for stored runs; `bash score_answer_step.bash dev|test <folder> [judgements.json]` replays the four stored runs of a slice and scores them (`eval_temporal_holdout.py` now also gives intervals for the confirmed share; `eval_ledger_ranking.py --answer-order` takes the answer's list for the equal-length view). Offline test: `tests/test_candidate_rule.py`.
  - Search for new genes and refined answer rule (`docs/HOLDOUT_PLAN.md` section 13; all off by default): `AMG_DISCOVERY_LANE=A|AB` with `AMG_DISCOVERY_N` (30) adds queries without a known gene, after `AMG_PUBMED_AFTER` (A = drug + outcome + genetics words; B = drug + genetics words + safety words, kept only when the outcome judge accepts title and abstract); their publications are logged at stage `discovery` and read first. `AMG_OUTCOME_MATCH=model2` gives the judge the abstract (five publications per call) and stores the judgements in `candidate_trace.judged`; `AMG_CANDIDATE_AFTER=<last day of the tables>`, `AMG_CANDIDATE_MAIN=1` and `AMG_CANDIDATE_LEAD=N` are the date, main-finding and leading-finding conditions of the list (leading = main finding or one of the first N genes of an on-question reading record). `AMG_DISCOVERY_READ_MAX=N` reads at most N of the lane's publications before the ones of the other stages (without it the lane fills the reading queue of a drug with much literature), and `AMG_DIGEST_TITLE_ONLY=1` reads a publication without abstract and full text from its title. Article and reading records hold `first_date`; a reading record of the second reader holds `findings_no_direction` (gene results that the filter of `_digest_finish` drops). `holdout2` conditions `disc` (single pass with the lane, `H2_READ`=36, `H2_LANE`, `H2_LANE_READ`, `H2_TITLE_ONLY`, `H2_RULE_AFTER`, `H2_RULE_MAIN`, `H2_RULE_LEAD`) and `llmonly`; `H2_SET=custom` with `H2_DIR` and `H2_CUT` runs any slice (slice 2016 = `dataset/ADR_DataSet_2016/`, the unseen test). `replay_answer_step.py --judged trace --after <date> --main --lead N` compares the list conditions on one run without a model; `bash score_disc.bash <slice folder> <last day of the tables> <run folder> [name=<file> ...]` does the replays and writes `scores.md`, `funnel.md` (`eval_discovery.py`) and, when the folder holds `paperqa_eq_disc.jsonl` / `paperqa_ret_disc.jsonl`, `equal_list.md`; `extbase/make_date_questions.py <run folder> <date>` writes `questions_date.jsonl` for PaperQA2 with the date in its question (`EQ_QUESTIONS`, `EQ_SUFFIX=_date`, or a fourth field `date` in an `EQ_RUNS` entry: `v6_test:disc:eq:date`). `score_disc.bash` takes `REF=<row>` (reference of the paired differences), `K=<n>` (list length of the replays) and `K2=<n>` (a second list length); `merge_rerun.py <first> <second> <out>` replaces the rows of a run by the rows of a re-run of some questions. For a run with `AMG_DIGEST_TITLE_ONLY=1`, build the PaperQA2 corpora with `extbase/build_equal_corpus.py --titles` (a publication without abstract and full text gets a file with its title). The unseen test (slice 2016, frozen configuration of plan 13.7) is in `results/holdout/v7_2016/`, its result in plan 13.8; PubMed's relevance order is not stable from call to call, so compare settings inside one run (replays), not between runs. Two runs that search PubMed must not run at the same time: there is no NCBI key, and one run with three shards is at the request limit. A job over 3 hours waits days on Nibi; submit 3-hour jobs with `--dependency=afterany` follow-ups (runs resume).
  - After the unseen test (`docs/IDEAS_FROM_LITERATURE.md`: literature search of 2026-11-29, measurements M1 to M5, candidates C1 to C9; `docs/EXPERIMENT_LOG.md` step 11; all three slices are development data from here on): `AMG_DISCOVERY_WIDE=N` (`H2_LANE_WIDE=N`) makes the lane take every hit of its queries (stable sort by date, up to N each) and order them with `lane_rank.word_score` (six yes/no features of title and abstract, fixed before the first count; do not tune them on the slices), the best `AMG_DISCOVERY_N` are the lane's publications and lane B needs no judge call. `combine_readers.py --ours <run> --second <PaperQA2 file> --out <file> [--mode tiered|agree]` makes the list in two levels of agreement with a second reader (no model call; folders `results/holdout/v8_agree_<slice>/`). Runs with the wide lane: `results/holdout/v9_wide_<slice>/`.
  - Comparison with PaperQA2 under equal conditions (`docs/EXPERIMENT_LOG.md` steps 12 and 13; read these before any claim against a baseline): PaperQA2's fixed pipeline ran at its default budget (10 text chunks, 5 sources) against our 36 publications and about 220 reading calls, and did not know the old tables. `extbase/run_paperqa_baseline.py` takes `PAPERQA_EVIDENCE_K`, `PAPERQA_MAX_SOURCES`, `PAPERQA_SEARCH_COUNT`, `PAPERQA_ANSWER_LENGTH`, `PAPERQA_CONCURRENCY`, `PAPERQA_TIMEOUT`, `PAPERQA_NUM_CTX` (defaults = the earlier runs); an `EQ_RUNS` entry takes a fourth field `known` (date sentence plus the genes of the old tables for the drug: `extbase/make_date_questions.py <run folder> <date> --known <slice folder>`) and a fifth field `<K>x<S>` (`v9_wide_2016:disc:ret:known:110x36` = balanced reading budget, result `paperqa_ret_disc_known_k110.jsonl`). Every row of a PaperQA2 run says `agent_status=fail`: the last "complete" call of its fixed pipeline raises with this model after the answer is made; the answers are whole.
  - One gene space for both systems: `eval_temporal_holdout.py`, `eval_ledger_ranking.py` and `eval_full_list.py` take `--same-space` (a symbol of `risk_genes` / `candidate_genes` counts only when the vocabulary holds it, as a symbol of the answer text does) and `--symbols dataset/hgnc_symbols_scan.txt` (approved HGNC symbols = open gene space). Without `--same-space` the scorer charges a system with a candidate list for symbols that no table names and a text-answer system only for vocabulary genes, so every confirmed share of ours against PaperQA2 made before 2026-11-29 is biased against us. `eval_full_list.py` scores the whole list of new genes of a run by tier and depth (tier 2 needs the replay `--judged trace --k 1000` -> `disc_plain_all.jsonl`), with a control without reading (`--mention <corpus root>`: gene names counted in the publications). `tools/` holds the one-off analysis scripts of steps 11 and 12.
  - `docs/PROJECT_STATE.md` is the summary of the whole project and its state on 2026-11-29 (what holds, what does not, what is not in git, how to set the project up on another cluster).
  - `docs/EXPERIMENT_LOG.md` is the step-by-step record of the hold-out work (one entry per step: question, change, jobs, folders, result, decision); add an entry for every new step.
- The PGxQA refusal metric has two rules: PGxQA's own ("unknown"/"unable") and an extended one; "insufficient" was deliberately excluded from the extended rule because phase-15 answers use it about other genes. PGxQA's drug→genes gold is CPIC-actionable, narrower than ClinPGx associations.

### Self-hosted LLM (replaces the ngrok tunnel)

The PharmGKB job runs its own **Ollama server locally on the allocated GPU** — no ngrok, no remote host. `LLM_BASE_URL=http://127.0.0.1:11434/v1` points the existing `ChatOpenAI` path at it, so no change to `AMG-with-KG.py`'s routing.

- **Selected model: `qwen2.5:14b`** (Qwen2.5-14B-Instruct, Ollama Q4_K_M ≈ 9 GB). Override `LLM_MODEL=qwen2.5:14b-instruct-q8_0` (≈16 GB) to use more of the slice, or `qwen2.5:32b` on a bigger GPU.
- **GPU: one H100 MIG `2g.20gb` slice (~20 GB VRAM)** — Nibi's closest option to the 22 GB target. `--gres=gpu:nvidia_h100_80gb_hbm3_2g.20gb:1`, account `def-ester_gpu`. For 32B use the `3g.40gb` (40 GB) slice.
- Compute nodes have **no internet**, so `setup_ollama.bash` must run on a login node first to install `./bin/ollama` (+ `./lib/ollama`) and pre-pull the model into `$AMG_MODELS_DIR/ollama/models`. The GPU job then serves it fully offline.
- vLLM was rejected: the Alliance wheel is cp38-tagged and its install pulls modules (opencv) that fail to build in the py3.11 venv.

## Cluster notes

- SLURM account `def-ester_cpu` for CPU-only GenMedGPT jobs (LLM remote); `def-ester_gpu` for the PharmGKB GPU job (LLM local). Job logs land in `amg_genmed_<jobid>.out` / `amg_pgx_<jobid>.out`.
- **Model caches live outside the repo** in `$AMG_MODELS_DIR` (default: sibling dir `../AMG-RAG-models`, i.e. `/scratch/kashi77/AMG-RAG-models`): `ollama/` (Ollama store) and `hf_cache/` (`HF_HOME`). They were moved out so VS Code / git never walk multi-GB model blobs. Every job script and `setup_ollama.bash` derive both paths from `AMG_MODELS_DIR`.
- `HF_HOME` points at `$AMG_MODELS_DIR/hf_cache/` — BERTScore's roberta-large and any embedding models cache there.
- Do all downloads (`convert_genmedgpt.py`, `setup_ollama.bash`) from the login node.
