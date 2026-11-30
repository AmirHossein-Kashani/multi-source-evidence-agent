# Temporal hold-out experiments

One folder per run. Each folder holds the answers, the settings of every condition and what
is needed to run it again. The task files are in `dataset/ADR_DataSet_2022/` (test slice) and
`dataset/ADR_DataSet_2019/` (development slice); the plan of the second design is in
`docs/HOLDOUT_PLAN.md`.

| Folder | Date | Slice | What it is |
|---|---|---|---|
| `v1_2026-11-17/` | 2026-11-17 | test (2022) | First design: LLM-only, tables only, plain RAG, no-rounds pipeline, full pipeline. Newest-first search, 6 text parts per publication. |
| `v2_speedtest/` | 2026-11-20 | development, 2 questions | Check of the second design's code and of the speed of parallel reading. Not a result. |
| `v2_dev/` | 2026-11-20 | development (2019) | Second design, tuning run with 3 rounds (jobs 28088782, 28092603). It fixed rounds = 2 and K = 10 (`docs/HOLDOUT_PLAN.md`, section 9). |
| `v2_test/` | 2026-11-20 | test (2022) | Second design, the one test run with the frozen settings (jobs 28109777, 28109778, 28109779). |
| `v3_update_test/` | 2026-11-21 | update questions, cut-off 2022 | Later negative evidence on a known pair: 29 questions, 41 items (`dataset/ADR_DataSet_2022_update/`). Setups `iter`, `single`, `plainrag` with the frozen settings (jobs 28195223, 28195225). |
| `v3_update_dev/` | 2026-11-21 | update questions, cut-off 2019 | The same task at the earlier cut-off: 17 questions, 35 items (`dataset/ADR_DataSet_2019_update/`; job 28195226). |
| `reading_bench/` | 2026-11-21 | publications of the development and of the test runs | Reading step alone: first reading step against the second one (`docs/HOLDOUT_PLAN.md` section 11; section "Reading benchmark" below). |
| `v4_dev/` | 2026-11-22 | development (2019) | End-to-end run with the second reading step (`H2_READER=v2`), `iter` and `single`, 2 rounds, K = 10 (jobs 28335948, 28335949). A check for defects and cost, not a result: the comparison runs `v2_dev` used 3 rounds (plan 11.8). |
| `v4_test/` | 2026-11-23 | test (2022) | End-to-end run with the second reading step, `iter` and `single`, frozen settings (jobs 28365901, 28365902). Second use of the test questions; rules E1, E3, E4 of plan 11.4, results in plan 11.10. Also PaperQA2 on the publications of these runs (`paperqa_{eq,ret}_{single,iter}.jsonl`, job 28667436 on 2026-11-24; rule E5, plan 11.12). |
| `v4_update_dev/` | 2026-11-22 | update questions, cut-off 2019 | The same with the update questions (job 28335961). Equal budget to `v3_update_dev`; `scores_new_vs_old.md` compares the two readers (plan 11.9). |
| `v4_update_test/` | 2026-11-24 | update questions, cut-off 2022 | Update questions of the test cut-off with the second reading step, `iter` and `single`, frozen settings (jobs 28365904, 28365905). `scores.md` and `scores_new_vs_old.md` hold both slices (76 items); rules E2 and E3 of plan 11.4, results in plan 11.11. |
| `v5_answer_dev/`, `v5_answer_test/` | 2026-11-26 | development; test (third use) | Answer step, second candidate rule with the outcome match by words (`AMG_CANDIDATE_RULE=question`; plan section 12). A replay of the stored runs `v4_*` (`iter`, `single`) and `v2_*` (`iter_reader1`, `single_reader1`): no search, no reading, no model call. `scores.md`, `equal_list.md`. Rules E6a to E6d of plan 12.4, result in 12.5. |
| `v5_outcome_match/` | 2026-11-26 | the eight stored runs above | The model's judgements "the study measured the outcome of the question" (`outcome_match.json`; jobs 28771892 and 28777659 gave nothing, 28783593 completed in 4 minutes; plan 12.6). |
| `v5_answer_dev_model/`, `v5_answer_test_model/` | 2026-11-26 | development; test (not a test of this change) | The same replay with the outcome match by the model (`AMG_OUTCOME_MATCH=model`, `--judged`). The change was designed after the test replay of `v5_answer_test/`, so its numbers on the test questions are not a test (plan 12.6). |
| `v6_smoke/` | 2026-11-26 | development (2019), first 3 questions | Smoke test of condition `disc` (discovery lane, judge with the abstract; plan section 13): job 28816966, 17 minutes. A check of code and cost, not a result. |
| `v6_dev/` | 2026-11-27 | development (2019) | Condition `disc` on the 22 questions (job 28818418, 1 h 38): `disc.jsonl`, the replays of the list conditions (`disc_plain`, `disc_after`, `disc_main`, `disc_after_main`, `disc_lead`, `disc_after_lead`), `scores.md`, `funnel.md`, `equal_list.md`; PaperQA2 on the publications of the run (`paperqa_eq_disc`, `paperqa_ret_disc`, job 28841758) and with the date of the tables in its question (`paperqa_eq_disc_date`, job 28843100). Plan 13.6. |
| `v6_test/` | 2026-11-27 | slice 2022, used as development data here | Condition `disc` on the 33 questions (jobs 28818420 and 28818421, 2 h 33 in all), the same files as `v6_dev/` plus `disc_after_lead_k20`; PaperQA2 on the publications of the run with and without the date in its question, read and retrieved (`paperqa_eq_disc`, `paperqa_ret_disc`, `paperqa_eq_disc_date`, `paperqa_ret_disc_date`, job 28850125). Plan 13.6. |
| `v7_2016/` | 2026-11-28 | **unseen test: slice 2016** (19 questions, 56 items) | The frozen configuration of plan 13.7 (`disc`, job 28857759, commit 334b074), the model alone (`llmonly`, same job), the earlier system (`iter`, job 28857760), PaperQA2 on the publications of `disc`, read and retrieved, with and without the date in its question (job 28935008); replays of the other list conditions, `scores.md`, `funnel.md`, `equal_list.md`. Rules written before the run: plan 13.5; result: plan 13.8. |
| `v8_agree_2016/`, `v8_agree_2019/`, `v8_agree_2022/` | 2026-11-29 | all three slices (development data from here on) | Two readers and levels of agreement (`combine_readers.py`, no model call): our frozen list joined with the PaperQA2 answer on the same publications. `tiered.jsonl`, `agree.jsonl`, `scores.md`, `equal_list.md`. Experiment log step 11: no advantage over PaperQA2. |
| `v9_wide_2016/`, `v9_wide_2019/` (`v9_wide_2022/` when jobs 29015118 and 29063220 have run) | 2026-11-29 | slices 2016 and 2019 | The frozen configuration of plan 13.7 plus the wide lane (`H2_LANE_WIDE=2000`: every hit of the lane queries, ordered by `lane_rank.word_score`). PaperQA2 on the publications of the run at its default budget (`paperqa_{eq,ret}_disc[_date].jsonl`), with the genes of the old tables in its question (`_known`) and with a balanced reading budget (`_k110`). `scores.md`, `funnel.md`, `equal_list.md`, `scores_balanced.md`, `equal_list_balanced.md`, `scores_same_space_{tables,open}.md` (both systems in one gene space), `full_list.md` and `full_list.jsonl` (the whole list of new genes by depth). Experiment log steps 11 to 13. |
| `v6b_dev/`, `v6b_test/` | 2026-11-27 | development (2019); slice 2022 as development data | Check runs of the reading switches `H2_LANE_READ=24` and `H2_TITLE_ONLY=1` with the list conditions set in the run: `rerun/` holds the questions whose reading queue changes (9 and 11; jobs 28847477 and 28850135; question files `holdout_questions_lanecap.jsonl` in the slice folders), `disc.jsonl` is `rerun/disc.jsonl` joined with the other questions of `v6_dev/` and `v6_test/` (`merge_rerun.py`; every row holds `merged_from`). Read these folders through the `disc_*` replays; the row `disc` mixes two settings. Plan 13.6. |

## Results in short

Correct genes named in the final answer (the main measure of `docs/HOLDOUT_PLAN.md`); each
`scores.md` holds the full tables, the intervals, the cost and the per-item view.

| Run | Items | LLM-only | Tables only | Plain RAG | Single pass (reading) | Iterative (reading) |
|---|---|---|---|---|---|---|
| `v1_2026-11-17` (test) | 68 | 0 | 0 | 3 | 15 (no-rounds, 24.8 publications per question) | 15 (33.6 publications) |
| `v2_dev` (development, 3 rounds) | 45 | - | - | 1 | 10 (42.3 publications) | 15 (42.3 publications) |
| `v2_test` (test, 2 rounds, K = 10) | 68 | 0 | 0 | 3 | 28 (33.4 publications) | 17 (33.4 publications); without the date lane 18 |
| `v4_test` (test, second reading step, 2 rounds, K = 10) | 68 | - | - | - | 19 (33.9 publications) | 20 (33.9 publications) |

- Claim 1 (search and reading help): supported in every run (reading against plain RAG:
  p < 0.001 on `v2_test` and on `v2_dev`).
- Claim 2 (iteration helps at equal queries and reading): not supported. `v2_test`: `iter`
  minus `single` = -0.16, 95% interval -0.38 to +0.05; `v2_dev`: +0.11, -0.05 to +0.30. On
  `v2_test` the single pass found the correct paper for 16 items through its extra general
  queries (drug + reaction + "polymorphism" / "genetic variant"); 13 of them are the
  vincristine question (one paper).
- The date lane (`iter` against `iter_nodate`): no measurable difference (17 against 18).
- PaperQA2, fixed pipeline, on `v2_test` (job 28146842): 19 of 68 named, in 12 of 33 questions;
  38 genes beyond the old tables, 22 of them (58%) in the 2026 tables (`single`: 142, 29%;
  `iter`: 100, 32%). Against `iter`: +0.03, 95% interval -0.20 to +0.25; against `single`:
  -0.13, -0.39 to +0.20 (`scores_ref_single.md`). Its corpus was prepared with the drug and
  the reaction of every test question and holds the correct paper for 64 of the 68 items
  (28 of 32 papers); `single` retrieved the correct paper for 40 items, `iter` for 24. So the
  comparison is at unequal retrieval, in favour of PaperQA2. Found on 2026-11-21: that corpus
  holds abstracts only, while our runs read the PMC full text where it exists, so in that
  respect the comparison was against PaperQA2 (see "Third set of analyses").
- Reading loss seen through PaperQA2: for irinotecan + neutropenia all three reading setups read
  the correct paper (PMID 38344867, abstract only) and their reading step kept 2 of the 7 genes
  it lists (UGT1A1, DPYD: the two that the old tables hold); PaperQA2 named the 5 new genes from
  the same abstract. Items with the correct paper read and the gene not in the ledger: `iter` 6,
  `single` 7, `iter_nodate` 6.
- Without the vincristine question (not a pre-registered view; 55 items): `iter` 17, `single` 18,
  `iter_nodate` 18, PaperQA2 18.

## Third set of analyses (2026-11-21, `docs/HOLDOUT_PLAN.md` section 10)

Measures and rules were written into the plan before anything was computed on the test slice.
The first three rows use the existing runs; the PaperQA2 rows are new runs on the publications
of our runs (jobs 28193971 for `v2_test`, 28195207 for `v2_dev`).

| Analysis | Output | Result on the test slice | Verdict by the rule of the plan |
|---|---|---|---|
| 10.1 The ledger ranks new genes | `v2_test/ledger_ranking.md`, `v2_dev/ledger_ranking.md` | Confirmed share of ledger candidates against other new ledger genes: `iter` 33/108 (31%) against 10/526 (2%), difference +0.29 [+0.11, +0.50]; `single` 45/151 (30%) against 13/395 (3%), +0.27 [+0.09, +0.46]. AUC of the confidence 0.72 [0.57, 0.81] and 0.71 [0.57, 0.80] | Supported |
| 10.1, R3 and R4 (no rule) | same files | The confidence is not better than the count of supporting publications (AUC difference +0.04 [-0.07, +0.12] and +0.10 [-0.01, +0.16]). At the list length of PaperQA2 (prepared corpus, 38 genes): PaperQA2 22 confirmed and 19 gold items; `iter` 10 and 6; `single` 12 and 8 | - |
| 10.2 Iteration as verification | `v2_test/ledger_ranking.md` (V1) | Three most confident new ledger genes per question: `iter` 18/97 confirmed, `single` 16/97; +0.02 [-0.05, +0.10] | Not supported |
| 10.3 Reading at equal publications | `v2_test/scores_equal_pubs.md`, `v2_dev/scores_equal_pubs.md`, `paperqa_{eq,ret}_{single,iter}.jsonl` in both run folders | Items named: `single` 28, PaperQA2 on the digested publications of `single` 33 (+0.07 [-0.11, +0.24]), on the retrieved ones 37 (+0.13 [-0.03, +0.29]); `iter` 17, PaperQA2 22 and 22 (+0.07 [-0.04, +0.25], +0.07 [-0.05, +0.24]). Development slice: `single` 10 against 6 and 7; `iter` 15 against 11 and 11 | Not separated (both corpora, both setups, both slices) |
| 10.3, list side | same files, and `equal_list_equal_pubs.md` (extra view, added after the scores were seen) | Genes beyond the old tables and the share that the 2026 tables confirm: `single` 142 (29%), PaperQA2 45 (87%) and 56 (73%); `iter` 100 (32%), PaperQA2 51 (53%) and 45 (56%). At equal list length PaperQA2 holds more confirmed genes in all eight comparisons (seven intervals below zero) | - |
| 10.4a Reading direction against the ClinPGx annotation | `stance_agreement_v2.md` (development and test pooled) | Gene extracted for 75% (`iter`) and 70% (`single`) of the annotated gene + publication points; agreement among the extracted 93% and 94% ("always positive": 76% and 84%); negative findings recorded as refuted 55% and 33% | Descriptive |
| 10.4b Update questions | `update_scores.md` (both slices, 76 items), `stance_agreement_v3_update.md` | The later negative publication is on the refuting side of the gene's ledger group (U1): `iter` 13 of 76, `single` 14 of 76; difference -0.01 [-0.10, +0.08]. Test slice 8 against 8 of 41; cut-off 2019 5 against 6 of 35 | Not supported (iteration does not help to find later evidence on known pairs) |

The update questions step by step (76 items; `plainrag` has no ledger):

| Step | `iter` | `single` | `plainrag` |
|---|---|---|---|
| later negative publication retrieved | 38 | 40 | 35 |
| read | 36 | 25 | - |
| reading step lists the gene as refuted | 14 | 15 | - |
| reading step lists the gene as supported | 9 | 10 | - |
| on the refuting side of the ledger (U1) | 13 | 14 | - |
| later positive items (52): on the supporting side / on the refuting side | 16 / 4 | 18 / 6 | - |
| pairs with their first negative evidence after the cut-off (14): U1 / group marked disputed | 3 / 4 | 5 / 8 | - |

- Both setups read the same number of publications (1,002 on the test cut-off, 588 on the
  earlier one) with 764 against 763 and 442 against 441 distinct queries.
- One question holds 15 of the 35 items of the earlier cut-off (methotrexate + mucositis; 14 of
  them from PMID 34346513, for which ClinPGx holds "Not associated with" annotations of 14
  genes). `iter` read that
  publication and its reading step listed none of the 14 genes as refuted; `single` retrieved
  it and did not read it. Without these 14 items the reading step refutes the gene for 14 of 22
  items read (`iter`) and 15 of 25 (`single`).
- Reading direction on the update runs (`stance_agreement_v3_update.md`): agreement with the
  ClinPGx annotation among genes extracted with one direction 95% (`iter`) and 94% (`single`),
  against 71% and 76% for "always positive"; negative findings recorded as refuted 30% (47 of
  157) and 25% (29 of 117); refuted records that ClinPGx calls negative 92% and 91%.
- NCBI answered "too many requests" 269 times in the three jobs. One search was lost after
  four tries (`single`, test cut-off, ticagrelor + hemorrhage, an extra query of the first
  pass); seven MeSH look-ups and two full-text link look-ups failed.

Three points beside the rules:

- PaperQA2 on per-question indexes of the publications that our search found names 33 to 37 of
  the 68 test items; on its own prepared corpus (one index of 6,295 files that holds the correct
  paper for 64 items) it named 19. This comparison was not planned. The prepared corpus holds
  abstracts only; the per-question corpora also hold the PMC full text that our runs
  downloaded (303 of the 505 files of `v2_test_single_eq`). Of the 20 items that
  `paperqa_eq_single` names and `paperqa_fixed` does not, 19 have their correct paper as full
  text in the per-question corpus (vincristine 12, dexmedetomidine 5, bevacizumab 1,
  irinotecan + thrombocytopenia 1). So the gain is the full text. It does not show that a
  question-specific search is better than the shared corpus, and the earlier PaperQA2 run was
  at a disadvantage in this one respect (abstracts) while it had the advantage in the number
  of correct papers.
- Where PaperQA2 gains on the digested publications of `single` (28 - 4 + 9 = 33): irinotecan
  + neutropenia (5 items, the reading loss above), vincristine METTL8 (read, not in our
  ledger), and three genes that our ledger holds and our answer does not name (vincristine
  VTI1A and ZFAND3, dexmedetomidine UGT2B10). On the retrieved publications it adds two
  imatinib items whose paper `single` retrieved and did not read, and bortezomib CBS. Where it
  loses: allopurinol CCHCR1, cisplatin TLR4, lenalidomide NCF4 and GSTP1.
- The eight PaperQA2 runs: 33 and 22 answers each, no empty index, 2 of 5,640 files not indexed.

Commands of the third set:

```bash
D=results/holdout/v2_test
python eval_ledger_ranking.py iter=$D/iter.jsonl single=$D/single.jsonl iter_nodate=$D/iter_nodate.jsonl \
    --paperqa $D/paperqa_fixed.jsonl --ci 5000 > $D/ledger_ranking.md
python eval_stance_agreement.py iter=results/holdout/v2_dev/iter.jsonl,$D/iter.jsonl \
    single=results/holdout/v2_dev/single.jsonl,$D/single.jsonl > results/holdout/stance_agreement_v2.md
# corpora of the publications of one run (scope digested = eq, retrieved = ret), then the PaperQA2 job
python extbase/build_equal_corpus.py --results $D/single.jsonl --scope digested \
    --out /scratch/kashi77/ext_baselines/holdout_equal/v2_test_single_eq --fulltext-cache dataset/fulltext_cache \
    --abstracts /scratch/kashi77/ext_baselines/holdout/corpus_pubmed
sbatch --export=ALL,EXT_STAGE=paperqa_equal,OLLAMA_NUM_PARALLEL=4,EQ_RUNS="v2_test:single:eq v2_test:single:ret v2_test:iter:eq v2_test:iter:ret" \
    --gres=gpu:h100:1 --mem=64G --time=03:00:00 run_extbase_alliance.bash
python eval_temporal_holdout.py single=$D/single.jsonl paperqa_eq_single=$D/paperqa_eq_single.jsonl \
    paperqa_ret_single=$D/paperqa_ret_single.jsonl --ci 5000 --ci-ref single      # and the same for iter
```

For the development slice add `--questions/--old-clinvar/--old-rel` as in "Score" below.

Update questions (the tables of `make_temporal_holdout.py` must exist first):

```bash
python make_update_holdout.py --cutoff 2022-12-31
python make_update_holdout.py --cutoff 2019-12-31 --gold-until 2022-12-31
sbatch --export=ALL,BENCH_STAGE=holdout2,H2_SET=update_test,H2_OUT=results/holdout/v3_update_test,H2_CONDS=iter+single+plainrag,H2_SHARDS=3,H2_WORKERS=6,H2_ROUNDS=2,H2_K=10,OLLAMA_NUM_PARALLEL=8,OLLAMA_CONTEXT_LENGTH=32768 \
    --gres=gpu:h100:1 --time=03:00:00 run_bench_alliance.bash      # H2_SET=update_dev for the earlier cut-off; one slice at a time (NCBI limit)
T=results/holdout/v3_update_test; D=results/holdout/v3_update_dev
python eval_update_holdout.py iter=$T/iter.jsonl,$D/iter.jsonl single=$T/single.jsonl,$D/single.jsonl \
    plainrag=$T/plainrag.jsonl,$D/plainrag.jsonl --slices test,dev --ci 5000 --items \
    --questions dataset/ADR_DataSet_2022_update/holdout_questions.jsonl,dataset/ADR_DataSet_2019_update/holdout_questions.jsonl \
    > results/holdout/update_scores.md
python eval_stance_agreement.py iter=$D/iter.jsonl,$T/iter.jsonl single=$D/single.jsonl,$T/single.jsonl \
    > results/holdout/stance_agreement_v3_update.md
```

From these runs on, a result line also holds `read_pmids` (every publication handed to the
reading step) and each ledger entry holds `supporting_refs` and `refuting_refs` (all sources;
`supporting` and `refuting` keep the first five).

## Reading benchmark and second reading step (2026-11-21, `docs/HOLDOUT_PLAN.md` section 11)

The reading step alone, on the same publications for every reader: no search, no ledger, no
answer. A pair is a question and a publication that one of our runs retrieved for it; a point
is a gene of the publication whose ClinPGx annotations with the question's drug all have one
direction.

| Folder | Content | Jobs |
|---|---|---|
| `reading_bench/reading_loss_dev_runs.md` | Where the first reading step lost a gene in the four development runs (648 points, no model call) | - |
| `reading_bench/dev/` | Development set (148 pairs, 351 points), readers `v1`, `tables`, `prompt`, `v2`; `scores.md`, `loss.md` | 28327075 |
| `reading_bench/dev_r2/` | Development set again with the corrected `v2` (two spelling rules); `scores.md` compares it with `v1` and the first `v2` | 28334684 |
| `reading_bench/test/` | Test set (403 pairs, 882 points), readers `v1` and corrected `v2`, read once; `scores.md` (rule T1), `loss.md`, `scores_not_inspected.md` (without the three publications inspected by hand before the reader was written) | 28334685 |

Each folder holds `<reader>.jsonl` (one line per pair: the digest record or null),
`<reader>.settings.env`, `<reader>.jobs`, `pairs.jsonl` (copy of the pairs the job read) and
`code_state_<job>/`. The pairs and their statistics are in `dataset/reading_bench/`.

Findings listed with the curators' direction:

| Set | `v1` | `tables` | `prompt` | `v2` | `v2` - `v1` (95% interval) |
|---|---|---|---|---|---|
| Development, 351 points | 125 (36%) | 132 (38%) | 209 (60%) | 215 (61%); corrected 221 (63%) | +0.256 (+0.179 to +0.349); corrected +0.274 (+0.193 to +0.369) |
| Test, 882 points | 339 (38%) | - | - | 593 (67%) | +0.288 (+0.231 to +0.347) |

Test set, other measures: positive as supported 45% to 80%; negative as refuted 22% to 35%;
other direction 28 to 73; agreement among listed genes 92% to 89% (-0.033, -0.074 to +0.009);
listed genes that ClinPGx annotates for the publication 44% to 53%.

```bash
D=results/holdout/v2_dev; T=results/holdout/v2_test; UD=results/holdout/v3_update_dev; UT=results/holdout/v3_update_test
python make_reading_bench.py dev=$D/iter.jsonl,$D/single.jsonl,$D/plainrag.jsonl update_dev=$UD/iter.jsonl,$UD/single.jsonl,$UD/plainrag.jsonl \
    --exclude $T/iter.jsonl $T/single.jsonl $T/iter_nodate.jsonl $T/plainrag.jsonl $UT/iter.jsonl $UT/single.jsonl $UT/plainrag.jsonl \
    --out dataset/reading_bench/dev.jsonl
python make_reading_bench.py test=$T/iter.jsonl,$T/single.jsonl,$T/iter_nodate.jsonl,$T/plainrag.jsonl \
    update_test=$UT/iter.jsonl,$UT/single.jsonl,$UT/plainrag.jsonl --out dataset/reading_bench/test.jsonl
python refresh_fulltext_tables.py            # login node: adds the tables to the cached PMC texts
sbatch --export=ALL,BENCH_STAGE=readbench,RB_SET=dev,RB_OUT=results/holdout/reading_bench/dev,OLLAMA_NUM_PARALLEL=8,OLLAMA_CONTEXT_LENGTH=32768 \
    --gres=gpu:h100:1 --time=01:30:00 run_bench_alliance.bash           # RB_READERS default v1+tables+prompt+v2
sbatch --export=ALL,BENCH_STAGE=readbench,RB_SET=test,RB_OUT=results/holdout/reading_bench/test,RB_READERS=v1+v2,OLLAMA_NUM_PARALLEL=8,OLLAMA_CONTEXT_LENGTH=32768 \
    --gres=gpu:h100:1 --time=02:30:00 run_bench_alliance.bash
R=results/holdout/reading_bench/test
python eval_reading_bench.py v1=$R/v1.jsonl v2=$R/v2.jsonl --pairs dataset/reading_bench/test.jsonl --ci 5000 --ref v1 --items > $R/scores.md
python eval_reading_loss.py --bench dataset/reading_bench/test.jsonl v1=$R/v1.jsonl v2=$R/v2.jsonl > $R/loss.md
python eval_reading_loss.py > results/holdout/reading_bench/reading_loss_dev_runs.md     # the four development runs
```

`dataset/reading_bench/test_not_inspected.jsonl` is `test.jsonl` without PMIDs 34871222,
38654296 and 38344867. The model does not give the same output twice: two reads of the
development set with `v2` differ by 6 points, of which the spelling rules explain 3 at most.

End-to-end runs with the second reading step (`H2_READER=v2`, conditions `iter` and `single`,
frozen settings; rules E1 to E5 of plan section 11.4) go to `v4_dev/`, `v4_update_dev/`,
`v4_test/` and `v4_update_test/`:

```bash
sbatch --export=ALL,BENCH_STAGE=holdout2,H2_CONDS=iter+single,H2_READER=v2,H2_SHARDS=3,H2_WORKERS=6,H2_ROUNDS=2,H2_K=10,OLLAMA_NUM_PARALLEL=8,OLLAMA_CONTEXT_LENGTH=32768,H2_SET=dev,H2_OUT=results/holdout/v4_dev \
    --gres=gpu:h100:1 --time=03:00:00 run_bench_alliance.bash     # submit again (or chain with --dependency=afterany) until both conditions are joined
```

Submitted on 2026-11-21 as one chain: 28335948, 28335949 (`v4_dev`), 28335961, 28335962
(`v4_update_dev`), 28365901 to 28365903 (`v4_test`), 28365904, 28365905 (`v4_update_test`).
State on 2026-11-24: all four sets are complete (spare jobs 28335962 and 28365903 cancelled),
and so is job 28667436 (PaperQA2 on the publications of `v4_test`, rule E5; 04:12 to 05:07).
No job of this work is in the queue.

Test questions with the second reading step (plan 11.10; second use of the test questions):

| Rule | Comparison | Result | Verdict |
|---|---|---|---|
| E1 | correct genes named, new against old `single` | 19 against 28 of 68; -0.13 [-0.37, +0.14] | not supported |
| E1 | correct genes named, new against old `iter` | 20 against 17 of 68; +0.04 [-0.10, +0.23] | not supported |
| E3 | new `iter` against new `single` | 20 against 19; +0.01 [-0.10, +0.13] | not supported (fifth test of iteration) |
| E4 | gene in the ledger when the gold publication was read | `iter` 23 of 24 (before 16 of 22), `single` 25 of 27 (before 30 of 37) | descriptive |
| E4 | gold genes in the ledger | `iter` 28 (before 21), `single` 28 (before 33; 21 without the vincristine question) | descriptive |
| E4 | ledger candidates confirmed against other new ledger genes | `iter` 26% against 2%, `single` 22% against 1% (intervals above zero) | the ranking of 10.1 holds |
| E4 | genes beyond the old tables in the answers (confirmed share) | `iter` 164 (26%; before 100, 32%), `single` 169 (20%; before 142, 29%) | descriptive |

The loss of `single` is the vincristine question (13 items, one publication): the old run
retrieved the publication through a model-written first-pass query, the new run did not.
Without it `single` names 19 against 18. The ledger holds 8 and 9 gold genes that the answer
does not name (4 and 5 before).

Update questions with the second reading step (plan 11.11; 76 negative items and 52 later
positive items of both slices; second reader against first reader at equal settings):

| Rule | Comparison | Result | Verdict |
|---|---|---|---|
| E2 | U1 (later negative publication on the refuting side), new against old `iter` | 11 against 13 of 76; -0.03 [-0.13, +0.06] | not supported |
| E2 | U1, new against old `single` | 10 against 14 of 76; -0.05 [-0.16, +0.05] | not supported |
| E3 | U1, new `iter` against new `single` | 11 against 10; +0.01 [-0.03, +0.07] | not supported |
| - | refuting side only | `iter` 11 against 8 (+0.04 [-0.02, +0.11]), `single` 10 against 8 (+0.03 [-0.05, +0.11]) | descriptive |
| - | both sides | `iter` 0 against 5 (-0.07 [-0.15, -0.01]), `single` 0 against 6 (-0.08 [-0.17, -0.02]) | descriptive |
| - | supporting side only | `iter` 6 against 4, `single` 9 against 4 | descriptive |
| - | later positive items on the refuting side (false refutation) | `iter` 1 against 4, `single` 1 against 6 (of 52) | descriptive |
| - | later positive items on the supporting side | `iter` 14 against 16, `single` 16 against 18 (of 52) | descriptive |

Open full text was read for 4 to 8 of the 76 items. Six of these items are on both sides
with the first reader (U1 counts that) and on the supporting side with the second reader.
For four of the six ClinPGx holds both directions for the gene in that publication (tamoxifen
CYP2D6, mercaptopurine NUDT15, apixaban ABCG2, atorvastatin SLCO1B1); for two (azathioprine
NUDT15 and TPMT, PMID 39078179) ClinPGx holds the negative finding only, and the second
reader is wrong (an introduction paragraph and two method paragraphs recorded as the study's
own positive result). About half of the read
items leave the gene on neither side for both readers (abstract only). Reading direction on
the update runs:
`stance_agreement_v4_update.md` (negative finding recorded as refuted 39% and 52%, against 30%
and 25% in `stance_agreement_v3_update.md`; recorded as supported 12% and 18% against 4% and
5%).

PaperQA2 on the publications of `v4_test`, with the table text in its corpora (plan 11.12;
job 28667436; `v4_test/scores_equal_pubs.md`, `v4_test/equal_list_equal_pubs.md`):

| Rule | Comparison | Result (PaperQA2 minus ours) | Verdict |
|---|---|---|---|
| E5 | `single` 19 named against PaperQA2 on its digested / retrieved publications | 19, +0.00 [-0.14, +0.15] / 14, -0.07 [-0.20, +0.04] | not separated |
| E5 | `iter` 20 named against PaperQA2 on its digested / retrieved publications | 14, -0.09 [-0.26, +0.06] / 21, +0.01 [-0.06, +0.10] | not separated |
| - | genes beyond the old tables (confirmed share) | `single` 169 (20%) against 33 (70%) / 43 (49%); `iter` 164 (26%) against 30 (60%) / 46 (57%) | PaperQA2 more precise |
| - | our most confident new ledger genes at the list length of PaperQA2: confirmed, gold items | `single` 8 of 33, 5 against 23, 19 / 6 of 43, 3 against 21, 14; `iter` 8 of 30, 3 against 18, 14 / 13 of 46, 7 against 26, 21 | all eight intervals below zero |

One publication of one question could not be indexed by PaperQA2 (PMID 39319462, not a gold
publication). The six items that PaperQA2 names and `single` does not (digested corpus) are
all in our ledger. With this, every rule of plan 11.4 has a result: T1 supported; E1, E2, E3
not supported; E4 descriptive; E5 not separated.

```bash
N=results/holdout/v4_test
python eval_temporal_holdout.py single=$N/single.jsonl paperqa_eq_single=$N/paperqa_eq_single.jsonl paperqa_ret_single=$N/paperqa_ret_single.jsonl \
    --ci 5000 --ci-ref single --items      # and the same for iter: scores_equal_pubs.md
python eval_ledger_ranking.py single=$N/single.jsonl --paperqa $N/paperqa_eq_single.jsonl --ci 5000   # section R4, for the four pairs: equal_list_equal_pubs.md
```

```bash
T=results/holdout/v4_update_test; D=results/holdout/v4_update_dev; O=results/holdout/v3_update_test; OD=results/holdout/v3_update_dev
Q=dataset/ADR_DataSet_2022_update/holdout_questions.jsonl,dataset/ADR_DataSet_2019_update/holdout_questions.jsonl
python eval_update_holdout.py iter=$T/iter.jsonl,$D/iter.jsonl single=$T/single.jsonl,$D/single.jsonl \
    iter_old=$O/iter.jsonl,$OD/iter.jsonl single_old=$O/single.jsonl,$OD/single.jsonl \
    --slices test,dev --ci 5000 --items --by-source --questions $Q > $T/scores.md            # E3 on U1: the default pair iter, single
python eval_update_holdout.py iter=$T/iter.jsonl,$D/iter.jsonl iter_old=$O/iter.jsonl,$OD/iter.jsonl \
    --slices test,dev --ci 5000 --pair iter iter_old --questions $Q                           # E2; and the same for single: scores_new_vs_old.md
python eval_stance_agreement.py iter=$D/iter.jsonl,$T/iter.jsonl single=$D/single.jsonl,$T/single.jsonl \
    > results/holdout/stance_agreement_v4_update.md
```

```bash
N=results/holdout/v4_test; O=results/holdout/v2_test
python eval_temporal_holdout.py iter=$N/iter.jsonl single=$N/single.jsonl iter_old=$O/iter.jsonl single_old=$O/single.jsonl plainrag=$O/plainrag.jsonl \
    --graph-only 10 50 --pgxmine /scratch/kashi77/ext_baselines/pgxmine/pgxmine_collated.tsv \
    --ci 5000 --ci-ref iter --cost --trace --k-sweep 5 10 15 20 --items > $N/scores.md
python eval_temporal_holdout.py single=$N/single.jsonl single_old=$O/single.jsonl --ci 5000 --ci-ref single_old   # and iter: scores_new_vs_old.md
python eval_ledger_ranking.py iter=$N/iter.jsonl single=$N/single.jsonl iter_old=$O/iter.jsonl single_old=$O/single.jsonl \
    --paperqa $O/paperqa_fixed.jsonl --ci 5000 > $N/ledger_ranking.md
python eval_stance_agreement.py iter=results/holdout/v4_dev/iter.jsonl,$N/iter.jsonl \
    single=results/holdout/v4_dev/single.jsonl,$N/single.jsonl > results/holdout/stance_agreement_v4.md
# E5: corpora with the table text, then the PaperQA2 job
python extbase/build_equal_corpus.py --results $N/single.jsonl --scope digested --tables \
    --out /scratch/kashi77/ext_baselines/holdout_equal/v4_test_single_eq --fulltext-cache dataset/fulltext_cache \
    --abstracts /scratch/kashi77/ext_baselines/holdout/corpus_pubmed      # and --scope retrieved (_ret), and iter
sbatch --export=ALL,EXT_STAGE=paperqa_equal,OLLAMA_NUM_PARALLEL=4,EQ_RUNS="v4_test:single:eq v4_test:single:ret v4_test:iter:eq v4_test:iter:ret" \
    --gres=gpu:h100:1 --mem=64G --time=03:00:00 run_extbase_alliance.bash
```

Development sets (checks before the test jobs, plan 11.8 and 11.9; no rule decides on them):

| Run | Items | `iter` | `single` | Comparison run (first reading step) |
|---|---|---|---|---|
| `v4_dev`, correct genes named | 45 | 16 | 9 | `v2_dev` 15 and 10, but with 3 rounds (42.3 against 32.8 publications per question): no comparison |
| `v4_update_dev`, U1 (later negative publication on the refuting side) | 35 | 3 | 4 | `v3_update_dev` 5 and 6 at equal budget; differences -0.06 [-0.21, +0.00] and -0.06 [-0.24, +0.06] |
| `v4_update_dev`, refuting side only / both sides / supporting side only | 35 | 3 / 0 / 3 | 4 / 0 / 4 | `v3_update_dev` `iter` 3 / 2 / 3, `single` 3 / 3 / 3 |

U1 also counts a publication that the ledger holds on both sides of the gene. The first reading
step lists a gene on both sides; the second one gives one direction per gene and publication.
For 15 of the 35 development items and 19 of the 41 test items the later negative publication
also holds a positive ClinPGx annotation of the same gene (another outcome, drug, allele or
population), so E2 is not expected to show a gain (plan 11.9).

```bash
UD4=results/holdout/v4_update_dev; UD3=results/holdout/v3_update_dev; Q=dataset/ADR_DataSet_2019_update/holdout_questions.jsonl
python eval_update_holdout.py iter=$UD4/iter.jsonl single=$UD4/single.jsonl iter_old=$UD3/iter.jsonl single_old=$UD3/single.jsonl \
    --slices dev --questions $Q --ci 5000 --items > $UD4/scores.md
python eval_update_holdout.py iter=$UD4/iter.jsonl iter_old=$UD3/iter.jsonl --slices dev --questions $Q --ci 5000 --pair iter iter_old   # and the same for single: scores_new_vs_old.md
```

## Answer step: a candidate list matched to the question (2026-11-26, `docs/HOLDOUT_PLAN.md` section 12)

The first rule lists the 10 most confident ledger candidates. The second rule
(`candidate_rule.py`) keeps a candidate only when a supporting publication studied the outcome
of the question, drops the ones the ledger rates very low, and lists main findings first. The
outcome match is by words (`v5_answer_*`) or by the model (`v5_answer_*_model`). All numbers
come from replays of stored runs, so the search of a run cannot move them.

Test questions, runs with the second reading step (68 items; PaperQA2 on the digested and on
the retrieved publications of the run):

| | `iter` | `single` |
|---|---|---|
| Items named: first rule; words; model | 20; 15; 18 | 19; 19; 22 |
| Genes beyond the old tables: first rule; words; model | 164; 67; 75 | 169; 76; 80 |
| Confirmed share of them: first rule; words; model | 26%; 34%; 43% | 20%; 32%; 44% |
| Model against first rule, confirmed share | +0.17 (+0.01 to +0.38) | +0.24 (+0.09 to +0.40) |
| PaperQA2: items named; confirmed share | 14 and 21; 60% and 57% | 19 and 14; 70% and 49% |
| Model rule against PaperQA2, items named | +0.06 (-0.08 to +0.23); -0.04 (-0.11 to -0.00) | +0.04 (-0.16 to +0.25); +0.12 (-0.00 to +0.29) |
| Equal list length, confirmed: ours against PaperQA2 (model rule) | 14 of 28 against 18 of 30; 21 of 38 against 26 of 46 | 19 of 28 against 23 of 33; 16 of 33 against 21 of 43 |
| Equal list length, gold items | 9 against 14; 15 against 21 | 10 against 19; 12 against 14 |

Verdicts by the rules of plan 12.4 (written before the first test replay): the rule keeps the
gold items (E6a); the confirmed share is higher than with the first rule in both runs with the
model match (E6b; with the word match the `iter` interval includes zero); at equal list length the confirmed share is
level with PaperQA2 where the first rule was behind in all four comparisons, and PaperQA2 holds
more gold items in `iter` (E6c); the full answers are not separated from PaperQA2 (E6d). **No
advantage over PaperQA2 is claimed.** The model match was designed after the test replay with
the word match, so the test questions are development data for it.

Development questions (45 items): items named 17, 9, 15, 10 with both matches (first rule 16,
9, 15, 10); confirmed share 46%, 28%, 45%, 40% (words) and 43%, 25%, 46%, 42% (model) against
26%, 17%, 33%, 32%.

Repeat (login node, minutes; the judgements of the model come from the stored file):

```bash
module load StdEnv/2023 python/3.11.5 arrow/17.0.0 && source .venv/bin/activate
bash score_answer_step.bash dev  results/holdout/v5_answer_dev                 # outcome match by words
bash score_answer_step.bash test results/holdout/v5_answer_test
J=results/holdout/v5_outcome_match/outcome_match.json
bash score_answer_step.bash dev  results/holdout/v5_answer_dev_model  $J      # outcome match by the model
bash score_answer_step.bash test results/holdout/v5_answer_test_model $J
# the judgements again (GPU slice, about 4 minutes):
H=results/holdout
sbatch --export=ALL,BENCH_STAGE=outcomematch,OM_OUT=$H/v5_outcome_match/outcome_match.json,OM_FILES=$H/v4_dev/iter.jsonl+$H/v4_dev/single.jsonl+$H/v2_dev/iter.jsonl+$H/v2_dev/single.jsonl+$H/v4_test/iter.jsonl+$H/v4_test/single.jsonl+$H/v2_test/iter.jsonl+$H/v2_test/single.jsonl,OLLAMA_NUM_PARALLEL=4 \
       --time=00:20:00 --cpus-per-task=4 --mem=16G run_bench_alliance.bash
```

`v5_answer_dev/scores.md` and `v5_answer_test/scores.md` were written by the first form of
these commands; `score_answer_step.bash` gives the same tables. In a pipeline run the rule is
`AMG_CANDIDATE_RULE=question` with `AMG_OUTCOME_MATCH=words|model`; no pipeline run has used
it yet. State on 2026-11-26: no job of this work is in the queue.

## Search for new genes and refined list (2026-11-27, `docs/HOLDOUT_PLAN.md` section 13)

Condition `disc` of `BENCH_STAGE=holdout2`: a single pass with a search lane that holds no gene
of the tables (query A = drug + outcome + genetics words; query B = drug + genetics words +
safety words, kept when the judge accepts title and abstract), publications after the date of
the tables, read first; 36 publications per question; list rule of section 12 with the judge
that sees the abstract. List conditions (all by replay on the stored run, no model call): date,
main finding, leading finding (main finding or one of the first 3 genes of a reading record).

Development slice 2019 (`v6_dev/`, 45 items):

| | items named | genes beyond the old tables | confirmed |
|---|---|---|---|
| `disc` | 19 | 98 | 58% |
| `disc` + leading-finding condition (`disc_lead`) | 19 | 77 | 71% |
| `disc` + main-finding condition | 14 | 67 | 70% |
| stored `iter`: first rule; rule of section 12 | 16; 17 | 127; 81 | 26%; 43% |
| PaperQA2 on the publications of `disc`: read; retrieved | 10; 10 | 40; 29 | 75%; 62% |

`disc_lead` minus PaperQA2: items +0.20 (+0.05 to +0.40) and +0.20 (+0.06 to +0.39); confirmed
share -0.04 (-0.24 to +0.20) and +0.09 (-0.20 to +0.28); level at equal list length
(`equal_list.md`). A development result: lane, judge and condition were made with these
questions in view. The test is slice 2016 (plan 13.5).

Slice 2022 as development data (`v6_test/`, 68 items):

| | items named | genes beyond the old tables | confirmed |
|---|---|---|---|
| `disc` | 35 | 127 | 37% |
| `disc` + date + leading-finding, K = 10 (`disc_after_lead`) | 36 | 94 | 50% |
| `disc` + date + leading-finding, K = 20 (`disc_after_lead_k20`) | 39 | 102 | 49% |
| stored `iter`: first rule; rule of section 12 | 20; 18 | 164; 75 | 26%; 43% |
| stored `single`: first rule; rule of section 12 | 19; 22 | 169; 80 | 20%; 44% |
| PaperQA2 on the publications of `disc`: read; retrieved | 25; 26 | 56; 63 | 54%; 52% |
| PaperQA2 with the date in its question: read; retrieved | 24; 36 | 56; 67 | 55%; 61% |

`disc_after_lead_k20` minus the four PaperQA2 runs: items +0.21, +0.19, +0.22, +0.04 (every
interval holds zero); confirmed share -0.05, -0.03, -0.06, -0.12 (zero inside); at equal list
length 21 against 25 correct genes on the publications read (-0.12 to -0.01). The same list on
slice 2019: 21 items, 84 genes, 77%; items +0.24, +0.24, +0.20 against PaperQA2 (every interval
above zero).

**Unseen test, slice 2016 (`v7_2016/`, 56 items; rules of plan 13.5, result in plan 13.8):**

| | items named | genes beyond the old tables | confirmed |
|---|---|---|---|
| `disc`, frozen configuration | 10 | 79 | 39% |
| `iter`, the system before sections 12 and 13 | 9 | 87 | 25% |
| model alone | 1 | 13 | 15% |
| PaperQA2 on the publications of `disc`: read; retrieved | 3; 6 | 37; 23 | 43%; 43% |
| PaperQA2 with the date in its question: read; retrieved | 6; 5 | 29; 33 | 69%; 64% |

`disc` minus PaperQA2: items +0.12 (+0.05 to +0.29) and +0.07 (-0.02 to +0.20); with the date
+0.07 and +0.09 (both intervals touch zero); confirmed share -0.04 and -0.04 (zero inside),
with the date -0.30 (-0.44 to -0.04) and -0.24 (-0.45 to +0.03); level at equal list length.
By the rules: no advantage over PaperQA2, and behind on the confirmed share when PaperQA2 has
the date. Against `iter`: items +0.02 (-0.20 to +0.26), confirmed share +0.14 (-0.07 to +0.28).

```bash
C=BENCH_STAGE=holdout2,H2_SET=custom,H2_DIR=dataset/ADR_DataSet_2016,H2_CUT=2016-12-31,H2_OUT=results/holdout/v7_2016,H2_READER=v2,H2_SHARDS=3,H2_WORKERS=6,OLLAMA_NUM_PARALLEL=8,OLLAMA_CONTEXT_LENGTH=32768
sbatch --export=ALL,$C,H2_CONDS=disc+llmonly,H2_K=20,H2_LANE_READ=24,H2_TITLE_ONLY=1,H2_FINDING_KIND=1,H2_RULE_AFTER=1,H2_RULE_LEAD=3 --gres=gpu:h100:1 --time=02:15:00 run_bench_alliance.bash
sbatch --dependency=afterany:<job above> --export=ALL,$C,H2_CONDS=iter,H2_ROUNDS=2,H2_K=10 --gres=gpu:h100:1 --time=02:00:00 run_bench_alliance.bash
N=results/holdout/v7_2016; E=/scratch/kashi77/ext_baselines/holdout_equal
for sc in digested:eq retrieved:ret; do python extbase/build_equal_corpus.py --results $N/disc.jsonl --scope ${sc%%:*} --tables --titles \
    --out $E/v7_2016_disc_${sc##*:} --fulltext-cache dataset/fulltext_cache --abstracts /scratch/kashi77/ext_baselines/holdout/corpus_pubmed; done
python extbase/make_date_questions.py $N 2016-12-31
sbatch --export=ALL,EXT_STAGE=paperqa_equal,OLLAMA_NUM_PARALLEL=4,EQ_RUNS="v7_2016:disc:eq v7_2016:disc:ret v7_2016:disc:eq:date v7_2016:disc:ret:date" \
    --gres=gpu:h100:1 --mem=64G --time=01:15:00 run_extbase_alliance.bash
K=20 K2=10 bash score_disc.bash dataset/ADR_DataSet_2016 2016-12-31 $N iter=$N/iter.jsonl llmonly=$N/llmonly.jsonl
```

A repeat of these commands reads other publications (next paragraph), so it gives other
numbers; the stored rows are the result.

Two facts for anyone who repeats a run (plan 13.6):

- **The relevance order of PubMed is not stable.** The same `esearch` call gives different
  lists of 30 from call to call; two runs of one configuration share about 82% of the lane hits
  and 66% of the publications read, and differ by several items. Compare settings inside one
  run (`replay_answer_step.py`, `score_disc.bash`), not between runs.
- **Two searching runs must not run at the same time.** There is no NCBI key; one run with
  three runner processes is at the request limit. Chain the jobs with `--dependency=afterany`.

```bash
C=BENCH_STAGE=holdout2,H2_CONDS=disc,H2_READER=v2,H2_SHARDS=3,H2_WORKERS=6,H2_K=10,OLLAMA_NUM_PARALLEL=8,OLLAMA_CONTEXT_LENGTH=32768
sbatch --export=ALL,$C,H2_SET=dev,H2_OUT=results/holdout/v6_dev --gres=gpu:h100:1 --time=02:30:00 run_bench_alliance.bash
# a job over 3 hours waits days; the run resumes, so a second job continues it:
#   sbatch --dependency=afterany:<job> ... (the same line)
module load StdEnv/2023 python/3.11.5 arrow/17.0.0 && source .venv/bin/activate
N=results/holdout/v6_dev; E=/scratch/kashi77/ext_baselines/holdout_equal
python extbase/build_equal_corpus.py --results $N/disc.jsonl --scope digested --tables --out $E/v6_dev_disc_eq \
    --fulltext-cache dataset/fulltext_cache --abstracts /scratch/kashi77/ext_baselines/holdout/corpus_pubmed   # and --scope retrieved (_ret)
sbatch --export=ALL,EXT_STAGE=paperqa_equal,OLLAMA_NUM_PARALLEL=4,EQ_RUNS="v6_dev:disc:eq v6_dev:disc:ret" \
    --gres=gpu:h100:1 --mem=64G --time=01:00:00 run_extbase_alliance.bash
python extbase/make_date_questions.py $N 2019-12-31          # PaperQA2 with the date of the tables in its question
sbatch --export=ALL,EXT_STAGE=paperqa_equal,OLLAMA_NUM_PARALLEL=4,EQ_RUNS="v6_dev:disc:eq",EQ_QUESTIONS=questions_date.jsonl,EQ_SUFFIX=_date \
    --gres=gpu:h100:1 --mem=64G --time=00:40:00 run_extbase_alliance.bash
bash score_disc.bash dataset/ADR_DataSet_2019 2019-12-31 $N iter_v4=results/holdout/v4_dev/iter.jsonl \
    iter_rule12=results/holdout/v5_answer_dev_model/iter.jsonl single_v4=results/holdout/v4_dev/single.jsonl \
    single_rule12=results/holdout/v5_answer_dev_model/single.jsonl
```

## After the unseen test: wide lane, balanced PaperQA2, one gene space (2026-11-29)

All three slices have been seen, so these are development results (`docs/EXPERIMENT_LOG.md`,
steps 11 to 13; `docs/PROJECT_STATE.md` gives the whole state of the project).

| run | system | items named | genes (tables space) | confirmed (tables space) |
|---|---|---|---|---|
| slice 2016, `v9_wide_2016/` | ours, wide lane | 14 of 56 | 84 | 56% |
| | PaperQA2 `ret`, date, default budget | 9 | 60 | 67% |
| | PaperQA2 `ret`, date, balanced budget | 11 | 45 | 76% |
| | PaperQA2 `ret`, known genes, balanced budget | 16 | 77 | 58% |
| | PaperQA2 `eq`, known genes, balanced budget | 9 | 56 | 57% |
| slice 2019, `v9_wide_2019/` | ours, wide lane | 24 of 45 | 76 | 82% |
| | PaperQA2 `eq`; `ret`, date (default budget) | 14; 13 | 43; 50 | 79%; 68% |

"Tables space" = only genes of the ClinPGx vocabulary count, for both systems
(`--same-space`). The numbers of the sections above were made with the earlier scoring, which
charged our list for every symbol and a text answer for vocabulary genes only; their confirmed
shares of ours against PaperQA2 are biased against us (experiment log, step 13).

```bash
# our run with the wide lane (one searching job at a time; a run resumes)
C=BENCH_STAGE=holdout2,H2_SET=custom,H2_READER=v2,H2_SHARDS=3,H2_WORKERS=6,OLLAMA_NUM_PARALLEL=8,OLLAMA_CONTEXT_LENGTH=32768,H2_CONDS=disc,H2_K=20,H2_LANE_READ=24,H2_TITLE_ONLY=1,H2_FINDING_KIND=1,H2_RULE_AFTER=1,H2_RULE_LEAD=3,H2_LANE_WIDE=2000
sbatch --export=ALL,$C,H2_DIR=dataset/ADR_DataSet_2016,H2_CUT=2016-12-31,H2_OUT=results/holdout/v9_wide_2016 --gres=gpu:h100:1 --time=02:15:00 run_bench_alliance.bash
module load StdEnv/2023 python/3.11.5 arrow/17.0.0 && source .venv/bin/activate
N=results/holdout/v9_wide_2016; D=dataset/ADR_DataSet_2016; E=/scratch/kashi77/ext_baselines/holdout_equal
K=20 K2=10 bash score_disc.bash $D 2016-12-31 $N first_run=results/holdout/v7_2016/disc.jsonl
# PaperQA2 on the publications of the run: default budget, then known genes and balanced budget
for sc in digested:eq retrieved:ret; do python extbase/build_equal_corpus.py --results $N/disc.jsonl --scope ${sc%%:*} --tables --titles \
    --out $E/v9_wide_2016_disc_${sc##*:} --fulltext-cache dataset/fulltext_cache --abstracts /scratch/kashi77/ext_baselines/holdout/corpus_pubmed; done
python extbase/make_date_questions.py $N 2016-12-31 --known $D          # questions_date.jsonl and questions_known.jsonl
sbatch --export=ALL,EXT_STAGE=paperqa_equal,OLLAMA_NUM_PARALLEL=4,EQ_RUNS="v9_wide_2016:disc:eq v9_wide_2016:disc:ret v9_wide_2016:disc:eq:date v9_wide_2016:disc:ret:date" \
    --gres=gpu:h100:1 --mem=64G --time=01:15:00 run_extbase_alliance.bash
sbatch --export=ALL,EXT_STAGE=paperqa_equal,OLLAMA_NUM_PARALLEL=8,EQ_RUNS="v9_wide_2016:disc:ret:known:110x36 v9_wide_2016:disc:eq:known:110x36" \
    --gres=gpu:h100:1 --mem=64G --time=02:15:00 run_extbase_alliance.bash
# both systems in one gene space (tables, then open = approved HGNC symbols)
KB="--questions $D/holdout_questions.jsonl --old-clinvar $D/clinicalVariants.tsv --old-rel $D/relationships.tsv"
python eval_temporal_holdout.py ours=$N/disc.jsonl ret_known_k110=$N/paperqa_ret_disc_known_k110.jsonl $KB --ci 5000 --ci-ref ours --same-space
python eval_temporal_holdout.py ours=$N/disc.jsonl ret_known_k110=$N/paperqa_ret_disc_known_k110.jsonl $KB --ci 5000 --ci-ref ours --same-space --symbols dataset/hgnc_symbols_scan.txt
# the whole list of new genes by depth, with the control without reading
python replay_answer_step.py --results $N/disc.jsonl --kb-clinvar $D/clinicalVariants.tsv --kb-rel $D/relationships.tsv --fetch --judged trace --k 1000 --out $N/disc_plain_all.jsonl
python eval_full_list.py --run $N/disc.jsonl --all $N/disc_plain_all.jsonl $KB --same-space --paperqa ret_known_k110=$N/paperqa_ret_disc_known_k110.jsonl \
    --mention read=$E/v9_wide_2016_disc_eq retrieved=$E/v9_wide_2016_disc_ret --dump $N/full_list.jsonl > $N/full_list.md
# two readers and levels of agreement
python combine_readers.py --ours results/holdout/v7_2016/disc.jsonl --second results/holdout/v7_2016/paperqa_eq_disc_date.jsonl --out results/holdout/v8_agree_2016/tiered.jsonl
```

## Files in a run folder

| File | Content |
|---|---|
| `<condition>.jsonl` | one line per question: answer, gene lists, evidence log, publication digests, ledger, cards, search rounds; from the second design also `read_counts` and `ledger_trace` |
| `<condition>.settings.env` | every switch of that condition (`AMG_*`, model, context size, parallel slots), written by the job when the condition starts |
| `<condition>.jobs` | one line per job that worked on the condition: time, job id, node, commit, Ollama version |
| `read_budget.json` | per-question budget that `single` received from `iter` |
| `questions.jsonl`, `questions_stats.json` | copy of the questions and of the slice statistics the job used |
| `code_state_<job>/` | `commit.txt`, `status.txt`, `tracked_changes.patch` (uncommitted changes to tracked files) and `untracked_code.tgz` (code files git did not track) at the start of that job |
| `scores.md` | scorer output (paired differences to `iter`) |
| `scores_ref_single.md` | `v2_test` only: the paired differences with `single` as the reference |
| `paperqa_fixed.jsonl`, `.settings.env`, `.jobs` | PaperQA2 fixed pipeline on the same questions (`EXT_STAGE=paperqa_holdout` of `run_extbase_alliance.bash`); corpus and index under `/scratch/kashi77/ext_baselines/holdout/` |

`v1_2026-11-17/` was filled after the run: its `*.settings.env` files are reconstructed from
the `holdout` stage of `run_bench_alliance.bash`, and it has no code-state folder. The second
design's switches all default to the first design's behaviour, so the current code with those
settings repeats the first design.

## Run a folder again

1. Code: `git checkout $(cat code_state_<job>/commit.txt)`, then
   `git apply code_state_<job>/tracked_changes.patch` and
   `tar xzf code_state_<job>/untracked_code.tgz`.
2. Tables: `python make_temporal_holdout.py` (test slice) or
   `python make_temporal_holdout.py --cutoff 2019-12-31 --gold-until 2022-12-31` (development
   slice). The TSV files are not in git; the questions are.
3. Job: the command is in the header of `run_bench_alliance.bash` (`BENCH_STAGE=holdout` for
   the first design, `BENCH_STAGE=holdout2` with `H2_SET` and `H2_OUT` for the second). To run
   one condition by hand, export the lines of its `.settings.env` and start
   `python run_genmedgpt.py` with `GENMED_INPUT` and `GENMED_OUTPUT`.
4. PubMed changes every day. A repeat retrieves a slightly different set of publications; the
   publications each run used are in its `evidence_log` fields.

## Score

```bash
module load StdEnv/2023 python/3.11.5
D=results/holdout/v1_2026-11-17
python eval_temporal_holdout.py full=$D/full.jsonl norounds=$D/norounds.jsonl plainrag=$D/plainrag.jsonl \
    tables2022=$D/tables2022.jsonl llm=$D/llmonly.jsonl \
    --graph-only 10 50 --pgxmine /scratch/kashi77/ext_baselines/pgxmine/pgxmine_collated.tsv \
    --ci 2000 --ci-ref full --items
```

Second design, development slice (the `--questions/--old-*` options select the slice):

```bash
D=results/holdout/v2_dev; S=dataset/ADR_DataSet_2019
python eval_temporal_holdout.py iter=$D/iter.jsonl single=$D/single.jsonl plainrag=$D/plainrag.jsonl \
    --questions $S/holdout_questions.jsonl --old-clinvar $S/clinicalVariants.tsv --old-rel $S/relationships.tsv \
    --ci 5000 --ci-ref iter --cost --trace --k-sweep 5 10 15 20 --items > $D/scores.md
```

Second design, test slice (LLM-only and tables-only come from the first run: no search setting
touches them):

```bash
D=results/holdout/v2_test; V1=results/holdout/v1_2026-11-17
python eval_temporal_holdout.py iter=$D/iter.jsonl single=$D/single.jsonl plainrag=$D/plainrag.jsonl \
    iter_nodate=$D/iter_nodate.jsonl paperqa=$D/paperqa_fixed.jsonl \
    tables2022=$V1/tables2022.jsonl llm=$V1/llmonly.jsonl \
    --graph-only 10 50 --pgxmine /scratch/kashi77/ext_baselines/pgxmine/pgxmine_collated.tsv \
    --ci 5000 --ci-ref iter --cost --trace --k-sweep 5 10 15 20 --items > $D/scores.md
python eval_temporal_holdout.py single=$D/single.jsonl paperqa=$D/paperqa_fixed.jsonl iter=$D/iter.jsonl \
    iter_nodate=$D/iter_nodate.jsonl plainrag=$D/plainrag.jsonl --ci 5000 --ci-ref single > $D/scores_ref_single.md
```

The PaperQA2 file has no evidence log, so its "gold paper retrieved / read" and ledger columns
are 0 by construction; the count of correct papers in its corpus is in "Results in short".

The scorer changed on 2026-11-20 (a gene with several ledger groups is a candidate when any
group is one; the cost table reports distinct queries). `v1_2026-11-17/scores.md` was written
by the earlier scorer; its "ledger candidate" column can be one or two items lower than a new
scoring of the same files.

## Storage

This folder is on scratch, which is not backed up and is purged after a time. Commit the
folder or copy it to the project space to keep it.
