# Experiment log: temporal hold-out work

One entry per step, in the order of the work. Each entry says what was asked, what was
changed, how it was run, what came out and what was decided. Details are in the files that an
entry names:

- `docs/HOLDOUT_PLAN.md`: the plan, the rules written before each test, the full results.
- `results/holdout/README.md`: one row per run folder, with the commands to repeat a run.
- `docs/ACHIEVEMENTS_v<N>.md`: what is supported, what is not, what is open (newest version).
- Every run folder in `results/holdout/` holds `<condition>.settings.env` (all switches),
  `<condition>.jobs` (job, node, commit) and `code_state_<job>/` (the code of the job).

Terms: an *item* is one gold gene of a question. *Confirmed share* is the share of the named
genes beyond the old tables that the 2026 tables hold for the drug (a lower bound on
precision). *Slice 2022* = tables cut back to 2022-12-31 (33 questions, 68 items); *slice
2019* = tables of 2019-12-31 with gold of 2020 to 2022 (22 questions, 45 items); *slice 2016*
= tables of 2016-12-31 with gold of 2017 to 2019 (19 questions, 56 items). The model is
Qwen2.5-14B on a local Ollama server in every step.

Raw result rows (`*.jsonl` in the run folders) are not in git. A copy of all run folders is in
the project space: `~/projects/def-ester/kashi77/AMG-RAG_holdout_results_20261126.tar.gz`
(steps 1 to 7) and `AMG-RAG_holdout_results_section13_20261128.tar.gz` (steps 9 and 10: the
folders `v6_*`, `v6b_*` and `v7_2016`, with the plan, this log and the achievements file).
`AMG-RAG_transfer_20261129.tar.gz` (same place) holds every run folder with its result rows,
the full-text cache, the cut tables of the three slices and the data of the one-off analyses
of step 11: everything that a second cluster needs and git does not hold
(`docs/PROJECT_STATE.md`).

## Overview

| Step | Date | Question of the step | Outcome |
|---|---|---|---|
| 1 | 11-17 | Does reading the literature add genes to an outdated graph? (first design) | Yes: 15 of 68 against 3 (plain RAG) and 0 (tables, model alone). The design had faults. |
| 2 | 11-20 | Second design: does the iterative loop help at equal budget? | Reading helps (28 and 17 of 68). Iteration at equal budget: not supported. |
| 3 | 11-21 | Does the ledger rank new genes? Does iteration verify? PaperQA2 on the same publications? | Ledger ranking supported. Iteration as verification not supported. PaperQA2 not separated on recall and more precise. |
| 4 | 11-21 | Update questions: later negative evidence on a known pair | Not supported as a strength of the system. |
| 5 | 11-21 | Why does the reading step lose genes? A second reading step | It records 67% against 38% of curated findings (reading benchmark, test set). |
| 6 | 11-22 to 11-24 | Does the second reading step improve the final answer? | No (19 and 20 against 28 and 17 of 68). The gain reaches the ledger and not the answer. |
| 7 | 11-26 | Repair of the step from the ledger to the answer: a list matched to the question | Same correct genes with half the genes; confirmed share 43% to 44% against 20% to 26%; level with PaperQA2, not ahead. |
| 8 | 11-27 | Where are the items lost now? | In the search: the gold publication is found for 33% to 47% of the items. |
| 9 | 11-27 | A search lane for new genes, a judge with the abstract, conditions of the list | Development: 19 to 21 of 45 items with 75% to 77% confirmed (slice 2019) and 36 to 39 of 68 with 49% to 50% (slice 2022); earlier system 16 to 22 items with 20% to 44%. PaperQA2 on the same publications: 10 to 12 and 24 to 36 items. Ahead of PaperQA2 on items on slice 2019, not separated on slice 2022. PubMed's relevance order found to be unstable. |
| 10 | 11-27 to 11-28 | Unseen test on slice 2016 with rules written before the run | 10 of 56 items with 39% confirmed; earlier system 9 with 25%; PaperQA2 3 to 6 with 43% to 69%. No advantage over PaperQA2 by the rules; behind on the confirmed share when PaperQA2 has the date. The list conditions hold on unseen questions. |
| 11 | 11-29 | After the negative result: a literature search, candidate ideas, and the two best ones (levels of agreement of two readers; full hit lists with a local order) | Agreement levels: no advantage. Full hit lists with a fixed word score: the gold publication is read for 41 items in place of 16 (slice 2016) and 32 in place of 26 (slice 2019); listed items 14 against 10 of 56 and 24 against 21 of 45, not separated. All three slices are development data now. |
| 12 | 11-29 | Is the access of PaperQA2 the same as ours? | No extra access for PaperQA2. It ran at its default budget (10 chunks, 5 sources) against our 224 reading calls and did not know the old tables. With a balanced budget and the genes of the old tables in its question it names 16 of 56 items on slice 2016, ours 14. |
| 13 | 11-29 | The whole list of new genes of the ledger; one gene space for both systems | The scorer charged our list for symbols outside the ClinPGx vocabulary and PaperQA2 not: in one gene space no confirmed-share difference is separated on any slice (56% against 57% to 58% on slice 2016). The whole ledger holds 25 of 56 and 30 of 45 gold items at about 30% confirmed; its value is the order of the first five genes. |

## Step 1. First design (2026-11-17)

- **Question:** the tables are cut back to 2022-12-31; can the system name the genes that
  ClinPGx curated later for a drug and an adverse reaction?
- **Built:** `make_temporal_holdout.py`, `pmid_dates.py`, `eval_temporal_holdout.py`,
  `BENCH_STAGE=holdout`.
- **Run:** five conditions (model alone, tables only, plain RAG, pipeline without rounds, full
  pipeline) on slice 2022. Folder `results/holdout/v1_2026-11-17/`.
- **Result:** 0, 0, 3, 15 and 15 of 68 items.
- **Faults found:** PubMed's default order is newest first; 6 text parts per publication; the
  two pipeline conditions did not read the same number of publications.
- **Decision:** a second design with a written plan and a development slice.

## Step 2. Second design (2026-11-20)

- **Plan:** `docs/HOLDOUT_PLAN.md` sections 1 to 9, written before the test run.
- **Changed:** relevance order, a second search lane for publications after the date of the
  tables, parallel reading, a fixed candidate rule (the K most confident ledger candidates),
  a single-pass control at the budget of the iterative run, slice 2019 for tuning.
- **Runs:** `v2_speedtest/` (code check), `v2_dev/` (tuning: 2 rounds, K = 10), `v2_test/`
  (one test run with frozen settings; jobs 28109777 to 28109779).
- **Result:** `single` 28 and `iter` 17 of 68; plain RAG 3; tables 0. Iteration at equal
  budget: dev +5, test -11 items, both not separated. The date lane has no effect.
  PaperQA2 (fixed pipeline, own corpus of abstracts): 19 of 68.
- **Decision:** claim 1 (reading helps) stands; claim 2 (iteration helps) does not.

## Step 3. Third set of analyses (2026-11-21)

- **Rules:** plan section 10, written before the computation on the test slice.
- **Asked:** (a) does the ledger rank new genes; (b) does iteration verify; (c) PaperQA2 on
  exactly the publications that our run read (`extbase/build_equal_corpus.py`,
  `EXT_STAGE=paperqa_equal`).
- **Result:** (a) supported: candidates 31% confirmed against 2% for the rest; (b) not
  supported; (c) PaperQA2 names 33 to 37 of 68 with our full texts in the `single` setup, is
  not separated on recall and is more precise.
- **Decision (user, 11-21 evening):** the paper does not claim a gain from iteration; the
  reading step is to be repaired.

## Step 4. Update questions (2026-11-21, 2026-11-24)

- **Question:** a known gene and drug pair gets later negative evidence; does the system
  report it? (`make_update_holdout.py`, `eval_update_holdout.py`, plan 10.4.)
- **Runs:** `v3_update_dev/`, `v3_update_test/` (first reader); `v4_update_dev/`,
  `v4_update_test/` (second reader).
- **Result:** not supported (U1 11 against 13 and 10 against 14 of 76). About 45% of the
  update items are publications with both directions for the gene. With the second reader the
  listings on both sides are gone and false refutations fall from 4 to 6 down to 1.

## Step 5. Second reading step and reading benchmark (2026-11-21)

- **Diagnosis:** the first reading step loses genes of lists and tables (plan 11.1).
- **Changed:** `AMG_DIGEST_PROMPT=v2` (one finding per gene) and `AMG_DIGEST_TABLES=1`
  (tables of a PMC article as text parts); `H2_READER=v1|tables|prompt|v2`.
- **Benchmark:** the reading step alone on the same publications for every reader
  (`make_reading_bench.py`, `BENCH_STAGE=readbench`, `eval_reading_bench.py`). Folder
  `results/holdout/reading_bench/`.
- **Result:** 67% against 38% of the curated findings on the test reading set (rule T1
  supported). The gain comes from the prompt; the tables give none.

## Step 6. End-to-end runs with the second reading step (2026-11-22 to 2026-11-24)

- **Rules:** E1 to E5 of plan 11.4, written before the test jobs.
- **Runs:** `v4_dev/` (check for defects), `v4_test/` (jobs 28365901, 28365902), PaperQA2 on
  the publications of `v4_test` (job 28667436).
- **Result:** E1 not supported (`single` 19 against 28, `iter` 20 against 17 of 68; the search
  differs from run to run). The gain reaches the ledger (23 of 24 and 25 of 27 genes when the
  gold publication was read) and not the answer. E5: not separated from PaperQA2 (19 against
  19 and 14; 20 against 14 and 21), and PaperQA2 is more precise.
- **Decision:** the step from the ledger to the answer is the next repair (candidate O10).

## Step 7. Answer step: a candidate list matched to the question (2026-11-26)

- **User's rule for the work (2026-11-26):** refine with short experiments; long runs only
  when the state of the system is sure.
- **Diagnosis (plan 12.1):** the first rule lists candidates from studies of another outcome,
  and ties in confidence make the cut at K alphabetical.
- **Built:** `candidate_rule.py` (`AMG_CANDIDATE_RULE=question`): keep a candidate only when a
  supporting publication is on the outcome of the question, drop the ones rated very low,
  main findings first. `replay_answer_step.py` applies it to stored runs (no search, no
  reading). `judge_outcome_match.py` and `BENCH_STAGE=outcomematch` for the model's judgement
  of the outcome match (`AMG_OUTCOME_MATCH=model`).
- **Runs:** replays `v5_answer_dev/`, `v5_answer_test/` (match by words); judgement jobs
  28771892 (node fault), 28777659 (wrong context setting, corrected), 28783593 (4 minutes);
  replays `v5_answer_dev_model/`, `v5_answer_test_model/`.
- **Result (test questions, second reader):** items 18 and 22 (first rule 20 and 19); genes
  beyond the old tables 75 and 80 (164 and 169); confirmed share 43% and 44% (26% and 20%).
  Level with PaperQA2 at equal list length; not ahead on any rule of plan 12.4.
- **Limit:** the match by the model was designed after the first test replay, so slice 2022
  is development data from this step on.
- **Records:** plan section 12, `docs/ACHIEVEMENTS_v1.4.md` (B9, L6, O15 to O17).

## Step 8. Where the items are lost (2026-11-27, no GPU)

- **User (2026-11-26, late):** agreed with the open points; a larger GPU may be used; every
  step is to be documented.
- **Saved first:** commit `d929505` (code, plans, scores, settings of all runs) and the tar
  copy of the run folders in the project space.
- **Analysis 1, source of the named genes:** the text of the answer adds 1 to 9 genes per run
  beyond the list and almost no gold item. The planned new answer text (O15) was dropped.
- **Analysis 2, funnel:** the gold publication is retrieved for 15 to 21 of 45 items (slice
  2019) and 27 of 68 (slice 2022). Nearly all that is read reaches the ledger. Of about 32
  queries per question, 60% to 74% hold a gene or a variant that the tables already hold, and
  every query hands on 4 results.
- **Analysis 3, listed genes:** a main finding of an on-question publication is confirmed in
  56% of cases, another listed gene in 16%; with a publication after the date of the tables
  57%, without one 6%.
- **Probe on PubMed (search calls only):** one query "drug + outcome + genetics words", after
  the date of the tables, finds in its first 10 hits the gold publication for 23 of 45 and 25
  of 68 items; with the stored reading and 30 hits: 28 to 30 of 45 and 40 of 68.
- **Records:** plan 13.1 and 13.2. The scripts of these analyses are in the session's scratch
  folder and are not part of the repository; the plan holds their numbers and definitions.

## Step 9. Discovery lane and refined answer rule (2026-11-27)

- **Built (all switches off by default; plan 13.3):**
  - `AMG_DISCOVERY_LANE=A|AB`, `AMG_DISCOVERY_N`: query A (drug + outcome + genetics words)
    and query B (drug + genetics words + safety words; its hits pass the outcome judge on
    title and abstract before they are read); after the date of the tables; read first.
  - `AMG_OUTCOME_MATCH=model2`: the judge sees the abstract, five publications per call; the
    judgements are stored in the result.
  - `AMG_CANDIDATE_AFTER=<date>`, `AMG_CANDIDATE_MAIN=1`: date and main-finding conditions of
    the list.
  - `first_date` in every article and reading record.
  - Run condition `disc` (single pass, lane first, 36 publications per question),
    `llmonly`, `H2_SET=custom`; `replay_answer_step.py --judged trace --after --main`;
    `EQ_QUESTIONS` and `EQ_SUFFIX` for a second wording of the PaperQA2 questions.
- **Checks without a GPU:** `tests/test_candidate_rule.py` (parts 2 to 4) and the three other
  offline tests pass. The lane's search, run live on the 33 questions of slice 2022: the gold
  publication is among the lane's hits for 31 of 68 items, 14.5 publications per question.
- **Jobs (full H100 each):** 28816966 smoke test, 3 questions of slice 2019
  (`results/holdout/v6_smoke/`); 28818418 and its follow-up 28818419 slice 2019 (`v6_dev/`);
  28818420 and its follow-up 28818421 slice 2022 (`v6_test/`). Both slices are development
  data here. A first pair of jobs with limits of 3.5 and 5 hours (28818205, 28818206) was
  cancelled before it started: a job over 3 hours goes to a partition with an estimated wait
  of three days, a job of up to 3 hours was estimated to start within two hours. Runs resume,
  so each run is one 3-hour job and a shorter follow-up job (`--dependency=afterany`).
- **Smoke test (job 28816966, 17 minutes):** no failed call; 36 publications and about 210
  reading calls per question, about 16 minutes per question with three in parallel. The three
  gold items of the three questions were found by lane A only and are in the list (stored
  runs: 0 and 1 of the three). Three questions prove nothing; the job checked code and cost.
- **Run on slice 2019 (job 28818418, 1 h 38, 22 questions, no failed call; `v6_dev/`):**
  - The gold publication is retrieved for 27 of 45 items (stored runs: 15 and 21), 26 of them
    by lane A and 15 by the lane only. Lane B gave none on this slice.
  - `disc` names 19 of 45 items with 98 genes beyond the old tables, 58% confirmed. Stored
    runs on the same questions: `iter` 16 (first rule; 127 genes, 26%) and 17 (rule of step 7;
    81 genes, 43%); `single` 9.
  - Losses that remain: 17 items in the search (11 are one publication), 3 in the reading
    step, 3 that the reading step recorded as "not associated", 3 at the cut to K = 10.
- **Leading-finding condition (new, after this run; `AMG_CANDIDATE_LEAD=N`, `--lead N`):** the
  main-finding condition removed five correct genes (14 of 45). The reading record holds the
  genes in reading order, so the list now keeps a gene when it is a main finding or one of
  the first N genes of an on-question record. Over five development runs, listed genes that
  are neither have a confirmed share of 3% to 14% and hold 1 correct gene of 89. N = 3 keeps
  the 19 items and gives 77 genes with 71% confirmed (replay, no model call).
- **PaperQA2 on the publications of this run (job 28841758, 23 minutes):** 10 of 45 items on
  both corpora, 40 genes with 75% confirmed (`eq`) and 29 genes with 62% (`ret`). `disc` with
  the leading-finding condition minus PaperQA2: items +0.20 [+0.05, +0.40] and +0.20 [+0.06,
  +0.39]; confirmed share -0.04 [-0.24, +0.20] and +0.09 [-0.20, +0.28]; level at equal list
  length. This is a development result: the lane, the judge and the condition were made with
  these questions in view.
- **PaperQA2 with the date of the tables in its question (job 28843100, 6 minutes, `eq`):**
  our system has the date in its search, PaperQA2 did not know it. With one sentence after the
  question (`extbase/make_date_questions.py`) PaperQA2 names 12 of 45 items with 35 genes and
  86% confirmed (without the date: 10, 40 genes, 75%). This is the stricter comparison and is
  run on slice 2016 whatever the list uses.
- **Date condition per publication (changed after that result, by replay):** in its first form
  a gene of an older study passed when a later study only cited it (clozapine: four genes of a
  2016 study). Now the main-finding and leading-finding conditions are tested on the
  publications after the date of the tables only. `disc` with date + leading-finding: 19
  items, 73 genes, 75% confirmed. Minus PaperQA2 with the date: items +0.16 [-0.00, +0.36],
  confirmed share -0.10 [-0.26, +0.16]; at equal list length 86% against 86% and 8 against 12
  correct genes (-0.09 [-0.23, +0.00]).
- **Where the named genes of an answer come from (slice 2019, date + leading-finding):** list
  60 genes (48 confirmed, 19 correct); `risk_genes` field 2 (0 confirmed); answer text only 11
  (7 confirmed, 0 correct), of which 9 are rs numbers that the scorer's vocabulary counts as
  names. The scorer is the same for every system and was left as it is.
- **Tools added:** `score_disc.bash` (replays of the list conditions, scores, funnel, equal
  list length against PaperQA2), `eval_discovery.py`, `extbase/make_date_questions.py`.
- **Run on slice 2022 (jobs 28818420 and 28818421, 33 questions; `v6_test/`):** job 28818420
  started 05:46 after its limit was lowered to 1 h 45 and reached the limit with 25 questions
  done; 28818421 did the other 8 (07:32 to 08:20). 6 of 6,386 reading calls gave no record.
  - The gold publication is retrieved for 57 of 68 items (stored runs: 27), 33 by the lane
    only. Lane B matters here: 13 of the 36 listed items come from a publication that only
    lane B found.
  - `disc` names 35 of 68 items with 127 genes, 37% confirmed. With date + leading-finding:
    36 items, 94 genes, 50%. Stored runs: 18 to 22 items, 20% to 44%.
  - Losses: 11 search, 6 found and not read, 8 reading, 2 not a candidate, 2 judge, 4 at K.
- **PaperQA2 on the publications of the slice-2022 run (job 28850125, 47 minutes):** 25
  (`eq`), 26 (`ret`), 24 (`eq` with the date) and 36 (`ret` with the date) of 68 items, 52% to
  61% confirmed. Our list (K = 20: 39 items, 102 genes, 49%) minus PaperQA2: items +0.21,
  +0.19, +0.22, +0.04, every interval with zero inside; confirmed share -0.03 to -0.12, zero
  inside; at equal list length 21 against 25 correct genes on `eq` (-0.06 [-0.12, -0.01]).
  On slice 2019 with K = 20: items +0.24, +0.24, +0.20, every interval above zero.
- **Three defects found on the slice-2022 run and corrected behind switches (no model call
  for the analysis):**
  - The lane filled the 36 reading places of a drug with much literature, and a gold
    publication of the gene-anchored search (5 items) was not read. `AMG_DISCOVERY_READ_MAX=24`
    (queue simulation on the stored evidence logs: 57 against 52 item publications read on
    slice 2022, 26 against 26 on slice 2019).
  - 29 of 1,531 read publications have no abstract and no full text; one is a gold
    publication. `AMG_DIGEST_TITLE_ONLY=1` reads the title; a gene stays only when the title
    names it (the first form gave genes from the model's memory).
  - A variant result in a study rated as a protein-marker study made no candidate.
    `AMG_FINDING_KIND=1`: a result with a variant is germline evidence (simulation: one more
    correct gene on slice 2022, no other new gene in the lists).
- **List length:** with the two list conditions K = 10 cuts 4 of 55 lists, and the cut genes
  are confirmed like the kept ones. K = 20: 21 and 39 items in place of 19 and 36 (replay).
- **Check runs of the reading switches (jobs 28847477 and 28850135, 47 and 57 minutes):** the
  questions whose reading queue changes, 9 of slice 2019 and 11 of slice 2022, run again
  (`v6b_dev/`, `v6b_test/`; `merge_rerun.py`). The in-run list equals the replay for 20 of 20
  questions; the reading order equals the simulated queue for 20 of 20.
- **Finding: the relevance order of PubMed is not stable.** Four identical search calls,
  seconds apart, gave three different lists of 30 (21 to 22 in common). Between the first runs
  and the check runs 81% to 84% of the lane hits and 66% to 67% of the read publications are
  the same. A gold publication was place 6 of the lane in one run and not found in the next.
  Slice 2022, merged check run against first run: 41 against 36 items (+0.07 [-0.06, +0.25]).
  Consequence: comparisons of settings are made inside one run (replay, simulation); PaperQA2
  on the publications of a run is not affected; one run counts on slice 2016.
- **Decision:** configuration frozen in plan 13.7 (lane `AB`, 36 publications with at most 24
  for the lane, title-only reading, evidence kind of the finding, list = rule of step 7 + date
  + leading-finding with N = 3, K = 20). A stable search is the next change that the system
  needs; it is left for after the test.

## Step 10. Unseen test on slice 2016 (2026-11-27)

- **Questions:** `dataset/ADR_DataSet_2016/` (19 questions, 56 items; built 2026-11-27, not
  used in any run or analysis). Limits known before the run: plan 13.4.
- **Rules F1 to F4:** plan 13.5, written before any run on the slice.
- **Runs:** `disc` (frozen in plan 13.7), `iter` as the earlier system, model alone, PaperQA2
  on the publications of `disc`, PaperQA2 with the date of the tables in its question.
- **Frozen configuration (plan 13.7, commit 334b074, before the first job):** lane `AB`, 36
  publications with at most 24 for the lane, title-only reading, evidence kind of the finding,
  second reader, list = rule of step 7 + date + leading-finding (N = 3), K = 20. One run
  counts; no run is repeated to get another result.
- **Jobs:** 28857759 (`disc`, then the model alone; submitted 10:14, limit 2 h 15) and
  28857760 (`iter` with the settings of `v4_test`; starts when the first job ends, because
  two searching runs must not share the NCBI request limit); folder `results/holdout/v7_2016/`.
- **Job 28857759 (waited 14 h 43 in the queue, ran 2026-11-28 00:57 to 02:26; commit
  334b074):** `disc` and the model alone, 19 questions each, no failed call. Checks of plan
  13.7: the list of the run equals the replay of the same conditions for 19 of 19 questions;
  the reading order equals the simulated queue for 19 of 19 (13 questions had more than 24
  lane publications).
- **PaperQA2 input:** corpora `v7_2016_disc_eq` (415 publications) and `v7_2016_disc_ret`
  (913), built with the new option `--titles` of `extbase/build_equal_corpus.py`: a
  publication without abstract and full text gets a file with its title, because our run
  reads such a title (4 in `eq`, 11 in `ret`). Changed before any PaperQA2 run on the slice;
  it gives PaperQA2 more, not less. Job 28935008 (four question sets).
- **First numbers (`disc` and the model alone; the comparisons wait for the other runs):**
  `disc` names 10 of 56 items with 79 genes beyond the old tables, 31 confirmed (39%); the
  model alone names 1 item (13 genes, 2 confirmed). The gold publication is retrieved for 18
  of 56 items (lane A 17, lane B 0); 36 of the 46 lost items are lost in the search.
- **Jobs 28857760 (`iter`, 05:27 to 06:45) and 28935008 (PaperQA2, four question sets, 05:15
  to 05:47):** complete, 19 questions each.
- **Result (plan 13.8; `v7_2016/scores.md`, `funnel.md`, `equal_list.md`):**

  | system | items of 56 | genes beyond the old tables | confirmed |
  |---|---|---|---|
  | `disc` (frozen) | 10 | 79 | 39% |
  | `iter` (earlier system) | 9 | 87 | 25% |
  | model alone | 1 | 13 | 15% |
  | PaperQA2: read; retrieved | 3; 6 | 37; 23 | 43%; 43% |
  | PaperQA2 with the date in its question: read; retrieved | 6; 5 | 29; 33 | 69%; 64% |

  - F1 (against `iter`): not supported. Items +0.02 [-0.20, +0.26], confirmed share +0.14
    [-0.07, +0.28]. `disc` finds the gold publication for 18 items against 6 and names an item
    in 9 questions against 4.
  - F2 (against PaperQA2): items +0.12 [+0.05, +0.29] on the publications read and +0.07
    [-0.02, +0.20] on the ones retrieved, so by the rule not separated; confirmed share not
    separated. Against PaperQA2 with the date: items +0.07 and +0.09 with intervals that touch
    zero; confirmed share behind (-0.30 [-0.44, -0.04] and -0.24 [-0.45, +0.03]).
  - F3 (equal list length): level.
  - F4: the model alone names 1 item.
  - **Claim of an advantage over PaperQA2: not supported.** Our list names more correct genes
    because it names more genes; per listed gene it is level, and behind when PaperQA2 knows
    the date of the tables.
  - Secondary, as stated before the run: the two list conditions give the same 10 items with
    79 genes in place of 128 and 39% confirmed in place of 24% (difference 0.15 [0.04, 0.25]).
  - Losses: 36 of the 46 other items in the search (18 are one study of capecitabine).
- **A wrong count found:** plan 13.4 and 13.7 said that the largest question holds 13 items;
  the question file holds 19 (it was never changed). Marked in the plan.
- **Decision:** no further change on these questions; the three gold windows of the ClinPGx
  download are used. What stands: the hold-out task and its controls, the reading benchmark,
  the list conditions (confirmed share, three slices), the search lane on development data,
  the unstable relevance order of PubMed. What does not stand: an advantage over PaperQA2.
- **Records:** plan 13.8, `results/holdout/README.md`, `docs/ACHIEVEMENTS_v1.5.md` (B10, A8,
  L7, N13; open O18 a stable search, O19 new gold for a further test).

## Step 11. Literature search, candidates, and the two best candidates (2026-11-29)

- **Why:** the unseen test showed no advantage over PaperQA2 (step 10). The user asked for a
  complete literature search and ideas, then for the candidates to be saved and the two best
  ones to be built and run.
- **Status of every number in this step:** all three slices have been seen, so these are
  development results. A claim needs new gold (`docs/IDEAS_FROM_LITERATURE.md`, E3).
- **Literature search:** five searches in parallel (curation and pharmacogenomic text mining;
  retrieval for scientific question answering; reliable extraction; knowledge graphs for
  discovery; learning from curation history and evaluation). Candidates, references and the
  status of the references: `docs/IDEAS_FROM_LITERATURE.md`.
- **Measurements on our data, no model call (same file, M1 to M5):**
  - 49 of 170 gold items cannot be read from abstract or PMC text (slice 2016: 28 of 56).
  - The GWAS Catalog holds the gold gene for 2 of these 49: dropped as a source.
  - The hit set of a PubMed query is stable; only the relevance order moves.
  - Genes that both our list and PaperQA2 name are confirmed in 76% of cases, genes of our
    list alone in 43%, genes of PaperQA2 alone in 18%.
  - The curated graph does not rank new genes (56% against 58%).
- **Candidate C2, two readers and levels of agreement** (`combine_readers.py`, no model call;
  folders `results/holdout/v8_agree_2016/`, `v8_agree_2019/`, `v8_agree_2022/` with
  `tiered.jsonl`, `agree.jsonl`, `scores.md`, `equal_list.md`). First reader: our frozen list.
  Second reader: the answer of PaperQA2 on the publications read, date in the question. A gene
  of our list is level 1 when the answer of the second reader names it.

  | slice | level-1 list: items, genes, confirmed | PaperQA2 (the second reader) | our list |
  |---|---|---|---|
  | 2019 | 14, 48, 81% | 12, 35, 86% | 21, 84, 77% |
  | 2022 | 23, 63, 48% | 24, 56, 55% | 39, 102, 49% |
  | 2016 | 8, 39, 64% | 6, 29, 69% | 10, 79, 39% |

  The level-1 list is not separated from PaperQA2 on any slice (every interval holds zero);
  the scorer also counts the genes in the text of our model, which is why its share is below
  the 76% of the count on list genes. The list in two levels has the same genes as our list;
  at equal list length it gains two to three correct genes on slice 2019 and nothing on the two
  other slices (slice 2022 stays behind PaperQA2 on the publications read: -0.07 [-0.15,
  -0.02]). **Reading:** agreement is a true signal, and its use here is a label of confidence
  for our list. It gives no advantage over PaperQA2, because level 1 is nearly the answer of
  PaperQA2 itself (PaperQA2 names only 17 genes that our list does not hold).
- **Candidate C1, the full hit list of each lane query with a local order** (no model call for
  the test; new module `lane_rank.py`, switch `AMG_DISCOVERY_WIDE=N`, job switch
  `H2_LANE_WIDE=N`; offline test `tests/test_candidate_rule.py` part 4).
  - Premise checked: three lane queries, three calls each with `sort=relevance` and 500
    results: the same set of IDs every time, another order every time; `sort=pub_date` gave the
    same order twice. The sets are small (49, 63 and 70 hits).
  - Ceiling: the full hit sets of the two lane queries, as the stored runs formed them, were
    fetched for all 74 questions (13,634 distinct publications; median 222 per question,
    maximum 2,708). They hold the gold publication for 147 of 170 items (slice 2016: 47 of 56;
    2019: 33 of 46; 2022: 67 of 68). The runs retrieved it for 95 items through the lane and
    read it for 94 (16, 26, 52).
  - Local order: six yes/no features of title and abstract, one point each (drug in the title,
    an outcome word in the title, a genetics word in the title, a named variant, an association
    statistic, drug and outcome word in the abstract). The rule was written before the first
    count and was not changed after it.

    | order of the full list | gold items with their publication among the first 12 | first 24 | first 36 |
    |---|---|---|---|
    | as in the runs (first 30 by PubMed relevance, lane B judged; publications read) | | 94 | |
    | by date, no ranking | 48 | 58 | 67 |
    | BM25 with a fixed query | 72 | 123 | 129 |
    | word score, ties by date | 116 | 139 | 144 |
    | ceiling (anywhere in the full list) | 147 | 147 | 147 |

    By slice, word score, first 24: 42 of 56 (2016), 32 of 46 (2019), 65 of 68 (2022).
  - **Reading:** the gold publications were in the hit lists of our own queries; "the first 30
    in PubMed's order" lost them. A fixed word score on the whole list puts the gold
    publication among the first 24 for 139 items in place of 94, with no model call and the
    same result in every run.
  - In the system the lane now takes every hit (up to `AMG_DISCOVERY_WIDE` per query, sort by
    date), orders them with the word score and keeps the best `AMG_DISCOVERY_N`; lane B needs
    no judge call. The system's score equals the score of the offline test on 3,523 compared
    publications.
  - **Jobs submitted 2026-11-29 05:20:** the frozen configuration of plan 13.7 plus
    `H2_LANE_WIDE=2000` on slice 2016 (29015116, `results/holdout/v9_wide_2016/`), then slice
    2019 (29015117, `v9_wide_2019/`), then slice 2022 (29015118, `v9_wide_2022/`), one after
    the other because of the NCBI limit. A short CPU job scores the MedCPT cross-encoder as a
    second order for the same test (29015119 failed in 2 s: its script was in the `/tmp` of the
    login node, which a compute node cannot see; the files went to
    `/scratch/kashi77/ext_baselines/lane_rank/` and the job ran again as 29015127, 22 minutes).
  - **MedCPT against the word score** (`rank_eval.py` in that folder; 24,489 pairs scored;
    gold items with their publication among the first N of the full list):

    | order of the full list | first 12 | first 24 | first 36 | first 60 |
    |---|---|---|---|---|
    | word score, ties by date (the rule in the system) | 116 | 139 | 144 | 146 |
    | MedCPT cross-encoder | 120 | 137 | 139 | 145 |
    | BM25 with a fixed query | 72 | 123 | 129 | 141 |
    | word score, ties by MedCPT | 136 | 142 | 146 | 146 |

    The six fixed features are level with a trained biomedical cross-encoder at the 24 reading
    places of the lane. The cross-encoder as the tie-break adds at 12 places (136 against 116).
    It is not in the system: it would be a choice made on the three slices.
  - **Slice 2016 with the wide lane (job 29015116, 1 h 41 min, no failed question, 9 HTTP 429
    answers of NCBI, all passed at the next try; `results/holdout/v9_wide_2016/`):**

    | run | gold publication retrieved | read | gene in ledger | candidate | on question | items listed | genes beyond the old tables | confirmed |
    |---|---|---|---|---|---|---|---|---|
    | first run (`v7_2016/disc.jsonl`) | 18 | 16 | 18 | 15 | 13 | 10 of 56 | 79 | 39% |
    | wide lane (`v9_wide_2016/disc.jsonl`) | 46 | 41 | 25 | 21 | 19 | 14 of 56 | 122 | 39% |

    Paired difference of item recall, first run against the wide lane: -0.07 [-0.25, +0.02],
    not separated. The lane formed 108 hits per question with query A and 398 new ones with
    query B (first run: 23 and 24 through the first 30 of each).
  - **Reading of the slice 2016 run:** the search loss is closed (gold publication read for 41
    items in place of 16; the offline count gave 42). The next limit is the text: for 28 of the
    56 items the gene is neither in the abstract nor in an open full text (M1), and 18 of them
    are one publication (PMID 28715540, capecitabine and hand-foot syndrome, no PMC text; the
    run read it and its ledger holds one of the 19 genes). The funnel crossed with M1:

    | gold items of slice 2016 | all | publication not retrieved | retrieved, not read | read, gene not in ledger | in ledger, not listed | listed |
    |---|---|---|---|---|---|---|
    | a text holds the gene (abstract or PMC) | 28 | 9 | 5 | 0 | 3 | 11 |
    | no text holds the gene | 28 | 0 | 0 | 21 | 4 | 3 |

    For the 14 items whose text holds the gene and whose publication was read, the gene is in
    the ledger every time: the reading step loses nothing here. The losses that stay for the
    28 items in reach are search (9; 6 of them one publication, PMID 28750087, that the lane
    queries do not hit), the 24 reading places of the lane (5) and the list (3). The 7 items in
    the ledger without a text of the gold publication come from other publications.
  - **PaperQA2 on the publications of the slice 2016 run with the wide lane (job 29019172,
    corpora built with `--tables --titles`: 544 publications read, 1,009 retrieved):**

    | system | items of 56 | genes beyond the old tables | confirmed | item recall minus ours | confirmed share minus ours |
    |---|---|---|---|---|---|
    | ours (`disc`) | 14 | 122 | 39% | | |
    | PaperQA2, publications read | 5 | 37 | 51% | -0.16 [-0.36, -0.07] | +0.12 [-0.12, +0.28] |
    | PaperQA2, publications retrieved | 8 | 44 | 57% | -0.11 [-0.27, -0.01] | +0.17 [-0.02, +0.30] |
    | PaperQA2, read, date in the question | 8 | 39 | 64% | -0.11 [-0.27, -0.01] | +0.25 [+0.02, +0.43] |
    | PaperQA2, retrieved, date in the question | 9 | 60 | 67% | -0.09 [-0.24, +0.02] | +0.27 [+0.03, +0.43] |

    Equal list length (`equal_list.md`): our first m genes against the m genes of PaperQA2 give
    51% against 51% (7 against 5 gold), 57% against 57% (9, 8), 65% against 64% (8, 8) and 52%
    against 67% (9, 9); no interval is separated from zero. **Reading:** the better search
    lifts both systems (PaperQA2 was at 3 to 6 items on the first run). The picture of plan
    13.8 stays: our list is longer, holds more gold items and has a lower confirmed share; at
    equal list length the two are level.
  - **Slice 2019 with the wide lane (job 29015117, 1 h 52 min, no failed question, one HTTP 429;
    `results/holdout/v9_wide_2019/`):**

    | run | gold publication retrieved | read | gene in ledger | candidate | on question | items listed | genes beyond the old tables | confirmed |
    |---|---|---|---|---|---|---|---|---|
    | first run, frozen list (`v6_dev/disc_after_lead_k20.jsonl`) | 27 | 26 | 27 | 22 | 22 | 21 of 45 | 84 | 77% |
    | wide lane (`v9_wide_2019/disc.jsonl`) | 32 | 32 | 30 | 26 | 26 | 24 of 45 | 93 | 69% |

    Paired differences, first run against the wide lane: item recall -0.07 [-0.17, +0.00],
    confirmed share +0.09 [-0.02, +0.20]; not separated. PaperQA2 on these publications: job
    29027210.
  - **Queue, 2026-11-29 19:00:** the slice 2022 job (29015118, limit 3:00) had waited since
    10:38 with an estimated start on 2026-11-30 23:57; 1,932 jobs of 221 users waited for a
    full H100 (100 ran), and our share of the group's recent GPU use was near 100% (level
    fair-share of the user 0.14). Its limit was lowered to 1:45 (the place in the queue stays)
    and job 29063220 (`--dependency=afterany:29015118`, 2:00, same settings) continues the run.


## Step 12. Is the access of PaperQA2 the same as ours? (2026-11-29)

- **Why:** the user asked for a second check of the comparison with PaperQA2: does one of the
  two systems get something that the other does not get (another knowledge base, another
  amount of search)?
- **How:** the code and the stored settings of both runs were read
  (`extbase/run_paperqa_baseline.py`, `extbase/build_equal_corpus.py`, `run_extbase_alliance.bash`,
  `<run folder>/*.settings.env`, the installed PaperQA2 2026.8.12), and the stored rows were
  counted per question (no model call). Numbers below: slice 2016 with the wide lane
  (`v9_wide_2016/`); the first run (`v7_2016/`) and slice 2022 (`v6_test/`) give the same picture.
- **The same for both:**
  - The model (qwen2.5:14b on the local Ollama server, temperature 0) and the question text.
    The gold fields of a question file do not reach either system (`reference` is empty).
  - The publications: PaperQA2 has one index per question. Scope `eq` holds the publications
    in which our reading step found text (29 per question, a part of the 36 we read); scope
    `ret` holds every publication our run retrieved (54 per question). The two bracket what we
    read.
  - The text of a publication: title, abstract, the cached PMC full text and its tables (and
    the title alone where our run read the title alone). PaperQA2 has the whole full text; our
    reader takes at most 12 parts of 2,400 characters and 6 table parts per publication.
  - No search outside: PaperQA2 searches its own local index only (`use_doc_details=False`, a
    manifest per question; the job log holds no call to another server).
  - The scorer: the same scan of the answer text for gene symbols for both systems.
- **Not the same:**

  | | ours | PaperQA2 (as run until now) | who has more |
  |---|---|---|---|
  | search in PubMed | 21 queries per question and the full hit lists of the lane | none; it gets the publications that our search found | ours does the search, PaperQA2 gets its result |
  | text that the model reads per question | 36 publications, 224 reading calls (up to 538,000 characters) | 10 chunks of 5,000 characters, from 6 publications (about 8% of its corpus of 599,000 characters) | ours, about 10 times |
  | what the answer is made from | the ledger of all reading records, a list of up to 20 genes | at most 5 summaries, about 200 words (3 publications cited) | ours |
  | model time per question | about 16 minutes on a third of an H100 | 17 to 35 seconds | ours |
  | the old tables (the knowledge base) | yes: queries with known genes, the list leaves out the genes of the tables | no; with `_date` one sentence with the date | ours |
  | outcome judge | one call per five publications | none | ours |
  | publications in reach | 36 read | 54 with scope `ret` | PaperQA2 (scope `ret` only) |
  | text of one publication | at most 12 parts and 6 table parts | all of it | PaperQA2 |

  `evidence_k=10` and `answer_max_sources=5` are the defaults of PaperQA2, so until now the
  comparison was "PaperQA2 at its default budget on our publications", not "equal reading".
  No record said so before this step.
- **What the limit does to PaperQA2 (slice 2016, wide lane):** its corpus holds the gold
  publication for 41 (`eq`) and 46 (`ret`) of the 56 items; its ten chunks hold it for 6 to 8
  items. On slice 2022 the ten chunks hold it for 45 of 68 items (few publications carry many
  items there). 33% to 49% of the genes that PaperQA2 names are genes that the old tables
  already hold for the drug (ours: 30%).
- **Reading:** PaperQA2 has no access that we do not have. The imbalance goes the other way:
  our system reads about ten times more text, answers from all of it and knows the old tables.
  The earlier results "ahead on items, behind on confirmed share, level at equal list length"
  were measured against a baseline with a tenth of the reading budget.
- **Change (all defaults = the earlier runs):** `extbase/run_paperqa_baseline.py` takes
  `PAPERQA_EVIDENCE_K`, `PAPERQA_MAX_SOURCES`, `PAPERQA_SEARCH_COUNT`, `PAPERQA_ANSWER_LENGTH`,
  `PAPERQA_CONCURRENCY`, `PAPERQA_TIMEOUT`, `PAPERQA_NUM_CTX` and stores `contexts` and
  `agent_status` per row. An `EQ_RUNS` entry takes a fourth field `known` (questions with the
  date sentence and the genes that the old tables hold for the drug:
  `extbase/make_date_questions.py <run folder> <date> --known <slice folder>`, file
  `questions_known.jsonl`, tag `_known`) and a fifth field `<K>x<S>` (K chunks get a summary
  call, the answer may use S of them, tag `_k<K>`; every publication of the index can enter,
  answer length "about 400 words", one hour per question).
- **Balanced budget:** 110 chunks of 5,000 characters are the 538,000 characters that our
  reader gets per question; 36 summaries for the answer are our 36 publications.
- **Jobs submitted 2026-11-29 (slice 2016, publications of `v9_wide_2016`):**
  - 29031394: `ret:known` (the genes of the old tables, default budget) and `ret:date:110x36`
    (balanced budget).
  - 29031395: `ret:known:110x36` and `eq:known:110x36` (both changes).
  - Files: `results/holdout/v9_wide_2016/paperqa_ret_disc_known.jsonl`,
    `paperqa_ret_disc_date_k110.jsonl`, `paperqa_ret_disc_known_k110.jsonl`,
    `paperqa_eq_disc_known_k110.jsonl`.
- **Health of these runs:** 19 answers per file, none empty; 92 to 108 seconds per question at
  the balanced budget (limit 3,600); 61 to 64 summaries kept per question (median). Every row
  says `agent_status=fail`: the last call of the fixed pipeline (the model selects the
  "complete" tool, `paperqa/agents/main.py` line 246) raises with this model, after the
  evidence step and the answer step have run. The earlier jobs show the same traceback once
  per question, so it is not new and the answers are whole.
- **Result, slice 2016, publications of the run with the wide lane**
  (`v9_wide_2016/scores_balanced.md`, `equal_list_balanced.md`; differences to our run):

  | system | items of 56 | genes beyond the old tables | confirmed | item recall minus ours | confirmed share minus ours |
  |---|---|---|---|---|---|
  | ours (`disc`) | 14 | 122 | 39% | | |
  | PaperQA2 `ret`, date, default budget | 9 | 60 | 67% | -0.09 [-0.26, +0.02] | +0.27 [+0.03, +0.43] |
  | PaperQA2 `ret`, known genes, default budget | 7 | 50 | 70% | -0.12 [-0.31, -0.02] | +0.31 [+0.01, +0.48] |
  | PaperQA2 `ret`, date, balanced budget | 11 | 45 | 76% | -0.05 [-0.22, +0.07] | +0.36 [+0.12, +0.58] |
  | PaperQA2 `ret`, known genes, balanced budget | 16 | 77 | 58% | +0.04 [-0.17, +0.27] | +0.19 [-0.04, +0.43] |
  | PaperQA2 `eq`, known genes, balanced budget | 9 | 56 | 57% | -0.09 [-0.25, +0.00] | +0.18 [+0.06, +0.29] |

  Equal list length (our first m genes against the m genes of PaperQA2): 55% against 70%,
  58% against 76%, 48% against 58% (13 against 16 gold), 53% against 57%; no interval is
  separated from zero.
- **Reading:** each change alone does little (the known genes at the default budget: 7 items;
  the balanced budget with the date sentence: 11). The two together bring PaperQA2 on the
  retrieved publications to 16 items with 77 genes at 58%, against our 14 items with 122
  genes at 39%. With equal access our lead on gold items on slice 2016 is gone and PaperQA2
  stays the more exact system. On the publications of scope `eq` (a part of what we read,
  chosen by our reader) it has 9 items at 57%.
- **Slice 2019 with the wide lane, PaperQA2 at its default budget (job 29027210):**

  | system | items of 45 | genes beyond the old tables | confirmed | item recall minus ours | confirmed share minus ours |
  |---|---|---|---|---|---|
  | ours (`v9_wide_2019/disc.jsonl`) | 24 | 93 | 69% | | |
  | PaperQA2 `eq` | 14 | 43 | 79% | -0.22 [-0.41, -0.08] | +0.10 [-0.08, +0.25] |
  | PaperQA2 `ret` | 11 | 40 | 72% | -0.29 [-0.50, -0.12] | +0.04 [-0.23, +0.30] |
  | PaperQA2 `eq`, date | 12 | 48 | 62% | -0.27 [-0.47, -0.12] | -0.06 [-0.27, +0.14] |
  | PaperQA2 `ret`, date | 13 | 50 | 68% | -0.24 [-0.44, -0.10] | -0.01 [-0.25, +0.23] |

  Equal list length with the date: 77% against 62% (15 against 12 gold) and 87% against 68%
  (18 against 13); not separated. This is the default budget; the balanced run on slice 2019
  is job 29062625 (`ret:known:110x36`, `eq:known:110x36`). (Result to be filled.)

## Step 13. The whole list of new genes, and one gene space for both systems (2026-11-29)

- **Why:** the user saw that our system can give many more genes per question than its answer
  lists, and asked for an evaluation of them.
- **What the ledger holds (runs with the wide lane):** the answer lists at most 20 genes, and
  the list conditions keep 4 to 6 per question. The evidence ledger of the same run holds 37
  genes per question that the old tables do not hold for the drug (slice 2016: 706, slice
  2019: 702), 19 per question when only genes of the ClinPGx vocabulary count.
- **New script `eval_full_list.py` (no model call):** one fixed order of all new genes of a
  question (tier 1 = the list of the answer; tier 2 = the other candidates with a supporting
  publication on the outcome, from the replay with no condition and no cut,
  `replay_answer_step.py --judged trace --k 1000` -> `disc_plain_all.jsonl`; tier 3 = every
  other new gene of the ledger, most confident first), scored per tier and per depth; a
  control without reading (`--mention`: every new gene whose symbol stands in the text of a
  publication of the question, most publications first); PaperQA2 answers as points.
  Output: `<run folder>/full_list.md`, `full_list.jsonl` (one line per gene).
- **A defect of the scorer, found in this step:** `eval_temporal_holdout.named_genes` counts a
  symbol of the answer text only when the ClinPGx vocabulary holds it (2,504 symbols), but it
  counts every symbol of `candidate_genes`. A symbol outside the vocabulary can never be
  "confirmed by today's tables". PaperQA2 answers in text, so the scorer did not see the
  genes outside the vocabulary that it names (TTPA in 22 answers, STARD9, UBAP2, FGF21,
  TNFSF4, ...), while it charged our list for each one (31 of the 113 listed genes on slice
  2016). Every earlier "confirmed share" of ours against PaperQA2 has this bias against us;
  the gold items are not touched (every gold gene is in the vocabulary).
- **Change (default = the earlier scoring):** `--same-space` in `eval_temporal_holdout.py`,
  `eval_ledger_ranking.py` and `eval_full_list.py` counts a symbol of the structured fields
  only when the vocabulary holds it; `--symbols <file>` adds symbols to the vocabulary. Two
  gene spaces, the same for both systems:
  - *tables*: the ClinPGx vocabulary (a gene that a table of today names at all);
  - *open*: every approved HGNC symbol (`/scratch/kashi77/ext_baselines/hgnc/`, downloaded
    2026-11-29, 44,655 symbols in the token form of the scan; HR, TG, SCD, PNP and NRM taken
    out after a look at their sentences: hazard ratio, DNA-TG, sudden cardiac death,
    peripheral neuropathy, non-relapse mortality).
  Files: `<run folder>/scores_same_space_tables.md`, `scores_same_space_open.md`.
- **Result 1, confirmed share in one gene space (differences: PaperQA2 minus ours):**

  | run | system | items | tables space: genes, confirmed | difference | open space: genes, confirmed | difference |
  |---|---|---|---|---|---|---|
  | slice 2016, wide lane | ours | 14/56 | 84, 56% | | 114, 41% | |
  | | PaperQA2 `ret`, date | 9 | 60, 67% | +0.11 [-0.09, +0.23] | 64, 62% | +0.21 [-0.00, +0.37] |
  | | PaperQA2 `ret`, date, balanced budget | 11 | 45, 76% | +0.20 [-0.01, +0.40] | 52, 65% | +0.24 [-0.00, +0.47] |
  | | PaperQA2 `ret`, known genes, balanced budget | 16 | 77, 58% | +0.02 [-0.14, +0.20] | 93, 48% | +0.07 [-0.14, +0.32] |
  | | PaperQA2 `eq`, known genes, balanced budget | 9 | 56, 57% | +0.01 [-0.12, +0.14] | 72, 44% | +0.03 [-0.09, +0.16] |
  | slice 2019, wide lane | ours | 24/45 | 76, 82% | | 88, 70% | |
  | | PaperQA2 `eq` | 14 | 43, 79% | -0.03 [-0.19, +0.11] | 46, 74% | +0.03 [-0.11, +0.15] |
  | | PaperQA2 `ret`, date | 13 | 50, 68% | -0.14 [-0.36, +0.09] | 59, 58% | -0.13 [-0.33, +0.06] |
  | slice 2016, first run (the unseen test, plan 13.8) | ours | 10/56 | 51, 55% | | 73, 38% | |
  | | PaperQA2 `eq`, date | 6 | 29, 69% | +0.14 [-0.09, +0.26] | 38, 53% | +0.14 [-0.12, +0.35] |
  | | PaperQA2 `ret`, date | 5 | 33, 64% | +0.09 [-0.12, +0.27] | 42, 50% | +0.12 [-0.13, +0.41] |

  **Correction of plan 13.8 and of step 10:** "behind PaperQA2 with the date on confirmed
  share (39% against 64% to 69%, -0.30 [-0.44, -0.04])" came from the two gene spaces. In one
  gene space no difference of confirmed share is separated from zero on any slice. This is an
  analysis after the test; the frozen rules of plan 13.5 were written with the old scorer.
- **Result 2, the whole list by depth (tables space; `full_list.md`):**

  | slice | part of the list | new genes | confirmed | gold items |
  |---|---|---|---|---|
  | 2016 | tier 1, the list of the answer | 82 | 57% [35%, 76%] | 14/56 |
  | | tier 2, other candidates on the outcome | 25 | 32% | 3 |
  | | tier 3, every other new gene | 252 | 22% [15%, 30%] | 8 |
  | | all | 359 | 31% [21%, 42%] (111 genes) | 25/56 |
  | 2019 | tier 1 | 76 | 82% [68%, 92%] | 24/45 |
  | | tier 2 | 32 | 19% | 2 |
  | | tier 3 | 255 | 15% [10%, 20%] | 4 |
  | | all | 363 | 29% [21%, 37%] (106 genes) | 30/45 |

  | depth (first k per question) | slice 2016: genes, confirmed, gold | control without reading, publications read | slice 2019: genes, confirmed, gold | control |
  |---|---|---|---|---|
  | 5 | 92, 42%, 14 | 95, 28%, 9 | 108, 51%, 25 | 110, 30%, 9 |
  | 10 | 178, 35%, 17 | 190, 24%, 14 | 204, 39%, 26 | 220, 27%, 16 |
  | 20 | 288, 35%, 20 | 378, 24%, 19 | 301, 33%, 26 | 436, 21%, 26 |
  | 30 | 338, 32%, 23 | 539, 21%, 23 | 344, 30%, 29 | 632, 17%, 29 |
  | all | 359, 31%, 25 | 1,082, 13%, 24 | 363, 29%, 30 | 1,191, 12%, 35 |

- **Result 3, are the genes real and in their source (all symbols, no model):** 99% to 100% of
  the genes of the answer's list are approved HGNC symbols, and the symbol stands in the text
  of a publication that the ledger cites for it for 96% (slice 2016) and 100% (slice 2019).
  Tier 3 holds 21% to 27% names that are not approved symbols (HLA, CYP1A, COX-2, TNFA, MDR1).
- **Reading:**
  - The whole ledger holds more correct genes than the answer: 25 against 14 gold items on
    slice 2016, 30 against 24 on slice 2019, and 111 and 106 genes that today's tables confirm
    against 47 and 62. The price is the share: from 57% and 82% in the answer's list to 31% and
    29% over the whole list.
  - The order is the value. The first five genes hold 14 of the 25 gold items that the whole
    list holds on slice 2016 and 25 of 30 on slice 2019. A control that only counts gene names
    in the same publications needs 10 to 20 genes per question for the same gold items, and
    its confirmed share is 24% to 30% where ours is 35% to 51%.
  - Length alone has no value: the control reaches the same number of gold items at depth 30,
    and more on slice 2019 (35 against 30), with three times the genes.
  - "Confirmed by today's tables" is a lower limit of the true share: a gene that ClinPGx has
    not curated is not wrong by that fact. A check of each listed gene against its cited
    publication by a judge would give the true share; it is not done.

## Step 14. Which text parts of a publication must be read? (2026-11-29, no model call, not committed with step 13)

- **Why:** the user asked how the number of reading calls can go down, and proposed to split a
  paper and always keep the abstract, the results and the conclusion.
- **Two facts of the code that this step found:**
  - The reading prompt holds the question ("question-blind" in an earlier chat answer was the
    wrong word). The reading is not selective (every part is read) and not strict (49% and 42%
    of the candidate genes of slices 2016 and 2019 come from publications that the judge puts
    off the outcome of the question; 30 and 91 claims come from a publication on another drug).
  - When a PMC full text exists, the reader reads its body (the 12 best parts by the finding
    score of `_digest_prepare`) and its tables, and **not the abstract**.
- **Where the queries come from:** question and reasoning stages: the model chooses groups of 2
  to 3 terms from the question and the table rows (`combo_query_chain`); entity stages: the
  model names the entities, a rule pairs each with drug and outcome; discovery lane: a fixed
  template and the fixed word score, no model. On slice 2016 the gold publication was retrieved
  for 46 items, for 43 of them by the lane only; the other stages take 12 of the 36 reading
  places.
- **Measurement (`tools/step14_reading_budget/reading_policies.py <run file>`):** the text
  parts of every publication that a stored run read are formed again as the reading step forms
  them. Per policy: the reading calls, and for how many gold items (gold publication read) the
  kept text holds the gene symbol. This is an upper limit for a reader, not what a model finds.
  The call counts of this offline count are higher than those of the runs (281 against 224 per
  question on slice 2016), so compare the policies with each other.

  | reading policy | calls per question: slice 2016, 2019, 2022 | gold items whose kept text holds the gene (of 41, 32, 52) |
  |---|---|---|
  | now: best 12 body parts + 6 table parts, no abstract | 281, 281, 230 | 13, 27, 46 |
  | abstract only | 36, 36, 32 | 12, 19, 45 |
  | abstract + tables | 93, 96, 72 | 12, 27, 46 |
  | abstract + best 3 body parts + tables | 147, 150, 119 | 12, 27, 46 |
  | abstract + best 6 body parts + tables | 202, 204, 166 | 13, 27, 46 |
  | abstract + results and conclusion sections + tables (the user's idea) | 183, 184, 142 | 13, 27, 46 |

  Section headings: 54% to 60% of the body text stands under headings that are none of the
  standard names (sub-headings of the results), 4% to 7% under a heading with "result".
- **Reading:** the abstract and the tables hold the gold gene for every item for which the
  present policy holds it, less one item on slice 2016, at about a third of the calls. The
  body parts between them add one item at six parts. The user's rule keeps everything and
  saves about 35% of the calls; a rule by section name is weak because most results text has
  no standard heading. Not measured: what a model extracts under each policy, and the effect
  on the genes that are not gold.
- **Proposal (not built):** read in two stages. Stage 1: the abstract of every publication,
  with the question, and the same call says if the publication is on the drug and the outcome
  (it replaces the separate judge). Stage 2: only for publications that pass, the ranked table
  parts and at most one or two body parts. Give all reading places to the ranked lane.
