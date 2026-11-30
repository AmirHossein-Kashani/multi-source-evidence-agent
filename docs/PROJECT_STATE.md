# State of the project on 2026-11-29

This file says what was done in this project, what the results are, what is open, and what a
second cluster needs to continue. It is a summary; every number has its source in the files
that a section names. All work up to this day was done on the Nibi cluster (Digital Research
Alliance of Canada) with one model, Qwen2.5-14B on a local Ollama server.

| Where to read more | File |
|---|---|
| Step-by-step record of the hold-out work (13 steps) | `docs/EXPERIMENT_LOG.md` |
| What is supported, what is not, what is open (entry IDs) | `docs/ACHIEVEMENTS_v1.6.md` |
| Plan, rules written before each test, full results | `docs/HOLDOUT_PLAN.md` |
| Run folders and the commands that repeat each run | `results/holdout/README.md` |
| First benchmarks (no time cut) | `results/benchmarks.md` |
| Ideas from the literature search, with references | `docs/IDEAS_FROM_LITERATURE.md` |
| The pipeline in call order | `docs/ARCHITECTURE.md` |
| Switches and commands for an agent or a new person | `CLAUDE.md` |

## 1. What the project is

The start was AMG-RAG (EMNLP 2025 Findings): a system that builds a small medical knowledge
graph for each question with a language model and answers from it. This project extends it to
pharmacogenomics. The system holds the curated ClinPGx tables as a graph, searches PubMed and
PMC, reads the publications into structured records, keeps an evidence ledger per gene, drug
and outcome, and answers with a list of candidate genes that the tables do not hold. The
question of the project became: **can such a system find gene and drug associations in the
literature before the curators put them into the tables, and is it better at this than a
published system (PaperQA2) with the same model?**

## 2. What happened, in order

### 2.1 Before the benchmarks (2026-07 to 2026-10)

- The multiple-choice code was changed to open questions (GenMedGPT-5k), then to the
  PharmGKB / ADR tables with a self-hosted model (no remote model since then).
- The retrieval was built in phases: tables only (phase 3), PubMed check (4), PMC full text
  (5), then reading records, an evidence ledger and contradiction cards (to phase 13), then an
  edge queue, typed two-hop paths and search rounds (phase 15). The phase documents are
  `docs/PHASES_EVOLUTION.md`, `docs/PHASES_COMPARISON.md`, `docs/PLAN.md`.

### 2.2 First setup: benchmarks with today's tables (2026-10; `results/benchmarks.md`)

No time cut: the system has the ClinPGx tables of the download of 2026-07-05.

| Test | Result |
|---|---|
| PGxCorpus (the reading step alone) | +0.33 drug F1 and +0.18 gene F1 over a dictionary |
| Masked recovery (10 gene and drug pairs removed from the tables) | 9 of 10 recovered as ledger candidates; later audit: the comparison was not at equal budget |
| PGxQA, drug → genes F1 (20 items) | ours 0.70; same model alone 0.37; PaperQA2 fixed 0.59; GPT-4o 0.73 |
| PGxQA, gene → drugs F1 (20 items) | ours 0.58; model alone 0.11; PaperQA2 fixed 0.54 |
| PGxQA, false refusal (40 items) | ours 5%; model alone 28%; PaperQA2 fixed 23% |
| Ablation ladder on PGxQA | tables only 0.80 and 0.59; the full system 0.70 and 0.58 |

Reading of the first setup:
- Against PaperQA2's fixed pipeline we were *matched* on the two list tasks (+0.11, p = 0.27;
  +0.04) and *ahead* on false refusals (-0.17, p = 0.02).
- The answers of PGxQA are in the tables that our system holds, and the tables alone score
  higher than the full system. So this setup shows the value of the curated tables. It does
  not show that the literature part works.
- That is why the temporal hold-out was built.

### 2.3 Temporal hold-out (2026-11-17 to 2026-11-29; `docs/EXPERIMENT_LOG.md`)

A *slice* is one version of the test: the tables are cut back to a date, and the gold answers
are the genes that ClinPGx curated for a drug and a reaction after that date. Slice 2022: 33
questions, 68 gold items. Slice 2019: 22 questions, 45 items. Slice 2016: 19 questions, 56
items (kept unseen until step 10).

| Step | Question | Outcome |
|---|---|---|
| 1 | Does reading add genes to an outdated graph? | Yes: 15 of 68 against 0 to 3 for tables, model alone and plain RAG. |
| 2 | Does the iterative loop help at equal budget? | Reading helps; iteration: not supported. |
| 3 | Does the ledger rank new genes? PaperQA2 on the same publications? | Ledger ranking supported. PaperQA2 not separated on recall. |
| 4 | Update questions (later negative evidence) | Not a strength of the system. |
| 5 | Why does the reading step lose genes? | A second reading step records 67% against 38% of curated findings. |
| 6 | Does the second reading step improve the answer? | No; the gain reaches the ledger, not the answer. |
| 7 | A candidate list matched to the question | Same correct genes with half the genes; level with PaperQA2. |
| 8 | Where are the items lost? | In the search: the gold publication was found for 33% to 47% of the items. |
| 9 | A search lane without known genes, conditions of the list | Development: 19 to 21 of 45 and 36 to 39 of 68 items. PubMed's relevance order found unstable. |
| 10 | Unseen test on slice 2016, rules written before the run | 10 of 56 items; earlier system 9; PaperQA2 3 to 6. No advantage over PaperQA2 by the rules. |
| 11 | Literature search; two candidates built and run | Agreement of two readers: no advantage. Full hit lists with a fixed word score: gold publication read for 41 items in place of 16 (slice 2016); listed items 14 against 10, not separated. |
| 12 | Is the access of PaperQA2 the same as ours? | PaperQA2 had no extra access, and a tenth of our reading budget. With an equal budget and the genes of the old tables it names 16 of 56 items, ours 14. |
| 13 | The whole list of the ledger; one gene space | A scorer defect worked against us; in one gene space the confirmed shares are level. The whole ledger holds 25 of 56 gold items at about 30% confirmed; the value is its first five genes. |

After step 10 the user said that the method "is not working" and asked for ideas, a literature
search and runs of the two best ideas (step 11), then for a second check of the PaperQA2
comparison (step 12) and for an evaluation of the larger number of genes (step 13).

## 3. The state of the main question

All three slices have been seen, so every number of steps 11 to 13 is a development result.

**Slice 2016, publications of our run with the new search, both systems in one gene space
(only genes that the ClinPGx tables name at all):**

| System | Gold items of 56 | New genes | Confirmed by today's tables |
|---|---|---|---|
| Ours (36 publications, 224 reading calls, about 16 minutes per question) | 14 | 84 | 56% |
| PaperQA2, default budget (10 chunks, 5 sources), date of the tables in the question | 9 | 60 | 67% |
| PaperQA2, balanced budget (110 chunks, 36 sources), date in the question | 11 | 45 | 76% |
| PaperQA2, balanced budget, genes of the old tables in the question, publications retrieved | 16 | 77 | 58% |
| PaperQA2, balanced budget, genes of the old tables, publications read | 9 | 56 | 57% |

- Under equal conditions the two systems are level on gold items and on confirmed share (no
  interval is separated from zero). PaperQA2 needs about 100 seconds per question.
- Slice 2019 with the new search: ours 24 of 45 items at 82% confirmed, PaperQA2 at its
  *default* budget 11 to 14 items at 62% to 79%. The balanced run on slice 2019 is job
  29062625 and has not started. Until it has run, this lead is not confirmed.
- Slice 2022 with the new search has not run (jobs 29015118 and 29063220).

**What holds (details and IDs in `docs/ACHIEVEMENTS_v1.6.md`):**
1. The benchmark itself: a temporal hold-out in three slices with rules written before the
   runs.
2. Search with structured reading finds later-curated genes that the old tables, the model
   alone and plain RAG do not find, on every slice.
3. The ledger ranks the genes that curators confirm later, and the list conditions raise the
   confirmed share with no loss of correct genes, also on the unseen slice.
4. The search was the first loss, and a fix without a model closes it: take the full hit list
   of a query (it is stable) and order it with six fixed features. A trained ranking model
   (MedCPT) is not better.
5. Three method facts, each found as a defect in our own record: PubMed's relevance order
   changes from call to call; a baseline at its default budget is not an equal comparison; a
   scorer must count both systems in one gene space.

**What does not hold:**
- An advantage over PaperQA2's fixed pipeline (not on recall, not on confirmed share, not at
  equal list length, not with two readers).
- Iteration (search rounds) at equal budget, in any of five tests.
- A better final answer from the second reading step.
- More items on unseen questions than the earlier system (10 against 9).

**Two corrections of earlier records, made on 2026-11-29:**
- "PaperQA2 is more precise" and "behind PaperQA2 with the date on confirmed share (39%
  against 64% to 69%)" came from a scorer that charged our list for every symbol and a text
  answer only for genes of the ClinPGx vocabulary. Use `--same-space` for every comparison
  with a system that answers in text.
- "More gold items than PaperQA2" was measured against PaperQA2 at 10 text chunks and 5
  sources per question. Use the budget field of `EQ_RUNS` (`110x36`) and the `known` questions.

## 4. Open work

| What | Why | Needs |
|---|---|---|
| Score the three jobs that are in the queue on Nibi (section 5) | completes steps 11 and 12 on slices 2019 and 2022 | their result files; commands in `results/holdout/README.md` |
| Balanced PaperQA2 on slice 2022 | equal conditions on every slice | one GPU job of about 1.5 hours after our slice 2022 run |
| A judge for the genes that the tables do not confirm (O20) | "confirmed" is a lower limit; the true share of both systems is not known | a model other than the reader, or a manual sample |
| Re-score the first setup (PGxQA) and the earlier hold-out runs in one gene space (O21) | `eval_pgxqa.gene_set` has the same form of defect | no GPU |
| New gold (O19, O22) | no unseen data is left; a claim needs it | a new download of the ClinPGx tables; the user's decision |
| Other ideas of the literature search (C3 to C9 in `docs/IDEAS_FROM_LITERATURE.md`) | not built | – |
| The paper (Overleaf clone at `/scratch/kashi77/paper-overleaf`) | its text is of 2026-11-16 and holds none of the hold-out results | the user's decision on the claim |

## 5. Jobs that are still in the queue on Nibi (2026-11-29 20:00)

| Job | What | Writes |
|---|---|---|
| 29015118 (limit 1:45), then 29063220 (limit 2:00, starts after it) | our run on slice 2022 with the wide lane | `results/holdout/v9_wide_2022/` |
| 29062625 (limit 1:45) | PaperQA2 on slice 2019, balanced budget, genes of the old tables (`ret` and `eq`) | `results/holdout/v9_wide_2019/paperqa_{ret,eq}_disc_known_k110.jsonl` |

Their results are not in the commit of this file and not in the transfer archive. When they
have run: score them (README, section "After the unseen test"), add the numbers to step 11
and step 12 of the log, and copy the folders. If they are not wanted, cancel them with
`scancel 29015118 29063220 29062625`.

## 6. Git

- Branch `main` of `/scratch/kashi77/AMG-RAG-copy2`. Remote `origin` is the GitHub repository
  of the project; `upstream` is the original AMG-RAG repository.
- The hold-out work is committed and pushed: `main` was pushed to `origin` on 2026-11-29
  (commits `d929505` to `5e749e6`, then this note). A clone of `origin` holds the whole record.
- Not in git by design (`.gitignore`): result rows `results/holdout/**/*.jsonl`, the cut tables
  of the slices, the full-text cache, job logs, the virtual environment, the model store,
  `.env`.

## 7. What a second cluster needs

### 7.1 Data that git does not hold

`~/projects/def-ester/kashi77/AMG-RAG_transfer_20261129.tar.gz` (project space of Nibi, backed
up). Unpack it in the root of the working copy; the paths inside are relative to it.

| In the archive | Size on disk | Can it be made again? |
|---|---|---|
| `results/holdout/` with every `*.jsonl` (all run folders, v1 to v9) | 950 MB | no: the search of a run cannot be repeated (PubMed's order changes) |
| `dataset/fulltext_cache/` (PMC full texts and tables, 6,934 files) | 118 MB | yes, from NCBI, slowly |
| `dataset/ADR_DataSet_2016/`, `_2019/`, `_2022/`, the two `_update` folders and `_masked/` (cut tables, `*.tsv`) | 60 MB | yes: `make_temporal_holdout.py`, `make_update_holdout.py`, `make_masked_recovery.py` with `dataset/pmid_dates.json` |
| `ext/lane_rank/` (hit sets and 13,571 abstracts of step 11, MedCPT scores) | 28 MB | yes, from NCBI |
| `ext/hgnc/` (HGNC table of 2026-11-29) | 17 MB | yes; the symbol list that the scorer uses is in git (`dataset/hgnc_symbols_scan.txt`) |
| `ext/pgxmine/` (PGxMine look-up for the scorer control) | 2 MB | yes |

Not in the archive, to be made again on the new cluster:

| What | How |
|---|---|
| Python environment `.venv` | `module load` a Python 3.11, `virtualenv --no-download .venv`, `pip install --no-index -r requirements-nibi.txt` (the pinned list of the Nibi environment; wheelhouse first) |
| Ollama and the model (9 GB) | `bash setup_ollama.bash` on a login node; the store is `../AMG-RAG-models` (`AMG_MODELS_DIR`) |
| `nomic-embed-text` (embeddings of PaperQA2) | `ollama pull nomic-embed-text` into the same store |
| PaperQA2 environment | `extbase/build_paperqa_env_alliance.bash` (paper-qa 2026.8.12, fhlmi 1.0.7) into `<EXT>/venv-paperqa` |
| PaperQA2 corpora per run (1.3 GB) | `extbase/build_equal_corpus.py` from the run files (README) |
| Abstract folder `<EXT>/holdout/corpus_pubmed` | `extbase/build_pubmed_corpus.py`; `build_equal_corpus.py` also fetches what is missing |
| `.env` | one line: `OPENAI_API_KEY=ollama` (any text; the client asks for a value) |
| MedRAG, LightRAG environments and indexes | only for a repeat of the first setup; `run_extbase_alliance.bash` |

### 7.2 What to change in the scripts

- `#SBATCH --account=def-ester_gpu` and the GPU name (`--gres=gpu:h100:1`, the MIG slice name)
  in every `run_*_alliance.bash`.
- `module load StdEnv/2023 python/3.11.5 arrow/17.0.0`.
- `EXT=/scratch/kashi77/ext_baselines` in `run_extbase_alliance.bash`, and the same path in
  `extbase/build_paperqa_env_alliance.bash`, `extbase/build_equal_corpus.py`,
  `extbase/build_pubmed_corpus.py`, `extbase/build_paperqa_manifest.py`,
  `extbase/run_medrag_baseline.py`, `eval_reading_loss.py`, `replay_answer_step.py` (default
  abstract folders) and in the commands of the README.
- `tools/` scripts hold fixed paths (see `tools/README.md`).

### 7.3 Facts of the runs that a new cluster must respect

- **A searching run needs the internet on the compute node** (NCBI E-utilities and PMC). On
  Nibi the GPU nodes have it; the job script stops when NCBI is not reachable. On a cluster
  without it, only replays, scoring and PaperQA2 on stored publications can run.
- **There is no NCBI key.** One run with three runner processes is at the request limit; two
  searching jobs at the same time fail. With a key in `.env` (`pubmed_api`) the limit is higher.
- **Compare settings inside one run** (replays), not between two runs, when the lane uses
  PubMed's relevance order. The wide lane (`H2_LANE_WIDE`) has a stable order.
- A full run of one slice needs one full H100 (or 40 GB of GPU memory at context 32,768 with
  eight parallel calls) for 1.7 to 3 hours; a PaperQA2 run at its default budget 15 minutes,
  at the balanced budget 30 to 40 minutes per variant.
- Every run resumes: a second job with the same settings continues a run that was cut.
- The four offline tests pass on this commit: `tests/test_candidate_rule.py`,
  `test_holdout_v2.py`, `test_reader_v2.py`, `test_phase15_system.py`.

## 8. Rules that the record taught (for the next experiments)

1. Write the rules of a test before the run, and keep a part of the data unseen. No unseen
   gold is left now.
2. Before a claim against a baseline, check three things and write them down: the reading
   budget of both systems, the information each one gets (tables, dates), and the gene space
   of the scorer.
3. Add a control without a model to every new measure (here: gene names counted in the same
   publications).
4. A difference counts only when its interval is clear of zero; the tests hold 45 to 76 items
   and one question holds 11 to 19 of them.
5. Short checks first (offline replays, counts on stored runs); a long run only when the
   state of the system is sure.

## 9. Next experiments (for the next computation environment)

In this order. Each one names its question, what to run, and what result decides the next
step. Write the rule of a test before its run (section 8), and score every comparison with a
text-answer system with `--same-space`.

### 9.0 Set-up check (first day)

- **Question:** does the pipeline run on the new cluster as it ran on Nibi?
- **Run:** unpack the transfer archive (section 7.1); build the environment and the model
  store; run the four offline tests; run one question of slice 2019 end to end
  (`H2_SET=custom`, `first_n=1` in the stage, or a copy of the question file with one line).
- **Check:** NCBI is reachable from the compute node (the job script says so in its first
  lines); the answer row has `read_counts`, `gene_ledger` and `candidate_trace`.
- **If the compute nodes have no internet:** only replays, scoring and PaperQA2 on stored
  publications can run there. Decide then between a hosted model called from a node with
  internet and a pre-fetched search.

### 9.1 Finish the open comparisons (completes steps 11 and 12)

- **Question:** does "level under equal conditions" hold on slices 2019 and 2022 too?
- **Run:** our system with the wide lane on slice 2022 (if jobs 29015118 and 29063220 on Nibi
  did not finish, run it again; it is a new search either way); PaperQA2 on the publications
  of each run with `ret:known:110x36` and `eq:known:110x36`; scores with `--same-space`
  (commands: `results/holdout/README.md`, section "After the unseen test").
- **Decides:** the slice 2019 lead (24 against 11 to 14 items at the default budget) is real
  or an effect of the budget.

### 9.2 Choice of the model (before any redesign)

- **Question:** which model reads best for its cost, and does it already know the gold?
- **Candidates:** the local Qwen2.5-14B as the reference; a hosted Claude Haiku 5.5; DeepSeek
  flash; Qwen3.8-flash (prices and sources: chat record of 2026-11-29; one complete
  experiment costs about 73 million input and 8 million output tokens, under about 16 dollars
  on any of the three).
- **Run:** (a) the reading benchmark for each (`BENCH_STAGE=readbench`,
  `dataset/reading_bench/`, a few hundred calls); (b) the model alone on the three slices
  (`H2_CONDS=llmonly`) as the leak check: Qwen2.5-14B names 1 of 56 gold items of slice 2016.
- **Decides:** one model with a fixed version name, thinking switched off, for everything
  after this point. A model that names many gold items alone cannot be used for the hold-out.
- **Code:** DeepSeek and Qwen take the present client with a new address, key and model name;
  Claude needs the Anthropic client in `AMG_RAG_System.__init__`. PaperQA2 goes through
  LiteLLM and still needs a local embedding model.

### 9.3 Reading in two stages (the proposal of step 14)

- **Question:** can the reading calls go from about 230 to 280 per question to under 100
  with the same gold items and less noise?
- **Change (behind switches, default = now):**
  1. the abstract of every publication is read, also when a full text exists;
  2. the same call says if the publication is on the drug and the outcome of the question
     (it replaces the separate judge), and the reader records genes for that drug and outcome
     only;
  3. only a publication that passes gets a second stage: its ranked table parts and at most
     one or two body parts;
  4. all reading places go to the ranked lane (no model-chosen queries in a discovery run).
- **Run, short first:** `tools/step14_reading_budget/reading_policies.py` for the text-level
  limit (done: abstract + tables keeps 12, 27, 46 gold items against 13, 27, 46 now);
  then the reading benchmark; then the three slices end to end.
- **Measures:** reading calls per question; gold items; confirmed share in one gene space;
  share of candidates off the question (49% and 42% now); PaperQA2 at the balanced budget
  with the same model beside it.

### 9.4 A judge for the genes that the tables do not confirm (O20)

- **Question:** what is the true share of correct genes in each list? "Confirmed by today's
  tables" is a lower limit for both systems.
- **Run:** for every listed gene without a row in today's tables, a judge reads the cited
  publication and says: association of this gene with this drug and this outcome reported /
  other outcome or other drug / no association / gene not in the text. The judge is a model
  other than the reader, plus a manual sample to check the judge.
- **Decides:** if our longer list is worse per gene or only less curated.

### 9.5 Re-score the earlier records in one gene space (O21, no GPU)

- `eval_temporal_holdout.py ... --same-space` on `v2_*`, `v4_*`, `v5_*`, `v6_*`; the same
  correction in `eval_pgxqa.gene_set` for the first setup. Then mark the changed numbers in
  `results/benchmarks.md` and `docs/HOLDOUT_PLAN.md`.

### 9.6 The ceiling: text that no reader gets

- **Fact:** for 49 of the 170 gold items no abstract and no open full text holds the gene (28
  of 56 on slice 2016; 18 of them are one publication).
- **Options to test by a count first (no model):** supplement tables of PMC articles; other
  full-text sources (Europe PMC, open copies found by DOI); gene annotations of PubTator 3 for
  the same publications. Count how many of the 49 items each source reaches before any build.

### 9.7 New gold and the claim (O19, O22; the user's decision)

- All three slices are development data. A claim needs associations that ClinPGx curated
  after the download of 2026-07-05.
- **Before the run, freeze and write down:** the system (model, reading policy, list rule), the
  PaperQA2 settings (budget, known genes), the scorer (`--same-space`), the rules of the test.
- **Then decide the claim of the paper.** With the record of today it can be: the temporal
  hold-out benchmark, the measured losses of a reading system, the search fix, and the method
  facts of section 8. It cannot be an advantage over PaperQA2.
