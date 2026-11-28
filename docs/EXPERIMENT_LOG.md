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
