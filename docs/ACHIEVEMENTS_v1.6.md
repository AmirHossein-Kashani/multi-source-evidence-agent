# Achievements of the project, version 1.6

| | |
|---|---|
| Version | 1.6 |
| Date | 2026-11-29 |
| Covers | every experiment up to the end-to-end runs with the second reading step (2026-11-22 to 2026-11-24): the development checks, the test questions, the update questions and PaperQA2 on the same publications. Every rule of `docs/HOLDOUT_PLAN.md` 11.4 has a result. New in 1.4: the answer step with a candidate list matched to the question, replayed on the stored runs of both slices (2026-11-26; `docs/HOLDOUT_PLAN.md` section 12). New in 1.5: a search lane for new genes, a judge that sees the abstract, three conditions of the list, development runs on slices 2019 and 2022, and a test on unseen questions (slice 2016) with rules written before the run (2026-11-27 and 2026-11-28; `docs/HOLDOUT_PLAN.md` section 13; step record `docs/EXPERIMENT_LOG.md`) |
| Code state | the commit that adds this file (local, not pushed) holds every change of version 1.6; the exact code of each hold-out job is saved in `results/holdout/<run>/code_state_<job>/`. Runs of version 1.6 started from commit `6ea7143` with uncommitted changes that the code-state folders hold. |
| Model | qwen2.5:14b (Ollama, Q4_K_M) in every system of this file, unless a row names another model |

## How this file is versioned

- A version file is frozen at its date. Only the correction of an error may change it, and the
  history table then records the correction.
- New results go into a new file: copy the newest version to `docs/ACHIEVEMENTS_v<next>.md`,
  change it there, and add one row to the history table.
- The minor number rises (1.1, 1.2) when results are added. The major number rises (2.0) when
  an entry changes its status (for example from "not supported" to "supported") or when the
  design of the system changes.
- Every entry has a fixed ID. B = built, A = supported, L = supported with a stated limit,
  N = not supported, O = open. An ID is never used again for another entry; a later version
  that changes an entry names the ID in the history table.

| Version | Date | Change |
|---|---|---|
| 1.0 | 2026-11-20 | first version |
| 1.1 | 2026-11-21 | Results for four candidates of version 1.0: O4 → L2, O5 → N8, O7 → N9, O8 → N10. New entries B6 and L3. Evidence added to N4 (comparison at equal publications; the prepared PaperQA2 corpus held abstracts only) and to N5 (negative findings). O1 lists the new files; new candidate O10. No A, L or N entry of version 1.0 changed its status and the design of the system did not change, so the minor number rises. |
| 1.1, corrected | 2026-11-21 | Error in N5 corrected: the methotrexate case (PMID 34346513) was described as a loss of the reading call; the publication has no open full text and its abstract names 2 of the 14 genes. No number changed. |
| 1.2 | 2026-11-21 | New entries B7 (reading benchmark, second reading step), L4 (the second reading step records more curated findings; rule T1 supported on the test reading set), N11 (reading the tables of an article: no gain), O11 and O12. Evidence added to N5 (where the findings are lost). O1 lists the new files. Section 7 states the claims after the user's decision of 2026-11-21: the paper no longer claims that iteration improves the answer. The second reading step is an option behind switches and no earlier entry changed its status, so the minor number rises; version 2.0 follows if the end-to-end rules (O11) make it the reading step of the system. |
| 1.3 | 2026-11-24 | Results for candidate O11 (rules E1 to E5): O11 → N12 (the second reading step does not improve the final answer; E1 and E2 not supported) and L5 (its gain reaches the ledger and its direction records are cleaner; descriptive). New entry B8 (the update items with both directions for the gene; scorer columns). Evidence added to A5, A6 and A7 (runs with the second reader), L2 (the ranking holds with the second reader; the limit against PaperQA2 is larger), L3 (direction with the second reader), L4 (limit 3 answered), N1 and N10 (rule E3, both measures), N4 and N9 (rule E5), N5 (update items). O10 and O12 carry new counts; new candidates O13 and O14. O1 lists the new files; section 7 is brought up to date. The end-to-end rules did not make the second reading step the reading step of the system, no A, L or N entry changed its status and the design did not change, so the minor number rises. |
| 1.4 | 2026-11-26 | Result for candidate O10 (rules E6a to E6d of `docs/HOLDOUT_PLAN.md` 12.4): O10 → L6 (a candidate list matched to the question keeps the correct genes with less than half the genes and about twice the confirmed share, and is level with PaperQA2 at equal list length; no advantage over PaperQA2). New entry B9 (the rule, the replay of the answer step on stored runs, the judgement job, scorer measures). Evidence added to L2 (limit 2), N4 and N9. New candidates O15, O16 and O17; O6 and O14 carry a note; O1 lists the new files; section 7 is brought up to date. The rule is an option behind switches and no pipeline run has used it, no A, L or N entry changed its status and the design of the system did not change, so the minor number rises. |
| 1.5 | 2026-11-28 | Results for the candidates O6 (in part), O14, O15, O16 and O17 and for the rules F1 to F4 of `docs/HOLDOUT_PLAN.md` 13.5, on questions that no design step had seen (slice 2016). New entries B10 (search lane, judge with the abstract, list conditions, reading-queue switches, slice 2016, tools), A8 (the relevance order of PubMed is not stable; two runs of one configuration read different publications), L7 (the list conditions raise the confirmed share with no loss of items, also on the unseen questions; the search lane finds more gold publications), N13 (no advantage over the earlier system or over PaperQA2 on the unseen questions; behind PaperQA2 on the confirmed share when PaperQA2 has the date of the tables). Evidence added to N4, N9 and A7. O1 is brought up to date (the work is committed locally); new candidates O18 and O19. No A, L or N entry of version 1.4 changed its status; the refined system is an option behind switches and the default system is unchanged, so the minor number rises. |
| 1.6 | 2026-11-29 | Work after the unseen test, all on seen slices (development data; `docs/EXPERIMENT_LOG.md` steps 11 to 13). New entries B11 (full hit lists with a fixed word score, balanced-budget switches for PaperQA2, one gene space for the scorer, the whole-list evaluation), L8 (the wide lane closes the search loss), L9 (the whole list of the ledger and the value of its order), N14 (levels of agreement of two readers: no advantage), N15 (more gold items than PaperQA2 when PaperQA2 has an equal reading budget and the genes of the old tables: not supported on slice 2016), O20 to O22. **Corrections of earlier entries:** N4, N9, L6, L7 and N13 compared our confirmed share with PaperQA2 in two gene spaces (a defect of the scorer, B11); in one gene space no difference of confirmed share is separated on any slice, so "PaperQA2 is more precise" and "behind PaperQA2 with the date on confirmed share" are withdrawn (N13 holds the note). The same entries compared with PaperQA2 at its default reading budget; this limit is now stated (N15). O18 → B11 and L8. Section 7 is rewritten. |

## 1. What was built

**B1. The system.** ClinPGx tables as a knowledge graph, PubMed and PMC retrieval, a reading
step that digests each publication, a rule-based evidence ledger (one group per gene + drug +
outcome), disagreement cards, and the search loop (edge queue, typed-path proposals, follow-up
queries, search rounds). `docs/ARCHITECTURE.md` describes it in call order.

**B2. Two benchmarks of our own.**
- Masked recovery: 10 curated gene–drug pairs removed from the tables together with their
  class and sibling rows (`make_masked_recovery.py`).
- Temporal hold-out: the tables cut back to a date; the gold items are toxicity associations
  that ClinPGx curated from later papers for a gene the old tables do not hold for the drug
  (`make_temporal_holdout.py`). Test slice: cut-off 2022-12-31, 33 questions, 68 items, 32
  papers. Development slice: cut-off 2019-12-31, papers up to 2022-12-31, 22 questions, 45
  items. The scorer reports recall together with the list side: the genes a system proposes
  beyond the old tables and the share of them that the 2026 tables hold. Two controls read
  nothing: typed paths over the old tables and the PGxMine look-up.

**B3. Published systems on the same model.** MedRAG, i-MedRAG, LightRAG and PaperQA2 (agent,
fixed pipeline, fixed pipeline with the ClinPGx tables as documents, fixed pipeline on the
hold-out) run through their authors' code (`extbase/`, `run_extbase_alliance.bash`).

**B4. A protocol that can be checked.** `docs/HOLDOUT_PLAN.md` fixed the claims, the measures
and the decision rules before the runs. The single-pass control receives, per question, the
number of publications and of distinct queries that the loop used (`make_read_budget.py`).
Differences are paired cluster bootstraps over questions. Each run folder holds the results,
the settings of each setup, the job list and the code state (`results/holdout/README.md`).

**B5. Speed.** Reading calls run in parallel: 2.4 s per call in sequence, 1.0 s with 8 workers
(job 28082524). With 3 shards of 6 workers on one H100, 33 questions in 4 setups finished
within three 3-hour jobs.

**B6. Update questions and the tools of the third set of analyses** (new in 1.1).
- Update questions (`make_update_holdout.py`): a gold item is a gene and a drug with a
  positive, significant ClinPGx annotation up to the cut-off, for which a later publication
  carries a toxicity annotation "Not associated with". Cut-off 2022: 29 questions, 41 items.
  Cut-off 2019, publications up to 2022: 17 questions, 35 items. The later positive
  annotations on known pairs in the same questions are a second gold list (52 items). The
  reconstructed old table keeps the 2026 label "ambiguous" for a pair whose first negative
  evidence is later than the cut-off; a copy of the table sets it back to "associated" (7
  pairs at each cut-off).
- PaperQA2 on the publications of one of our runs: `extbase/build_equal_corpus.py` writes one
  corpus per question, and the stage `EXT_STAGE=paperqa_equal` builds one index per question.
- Scorers: `eval_ledger_ranking.py`, `eval_stance_agreement.py`, `eval_update_holdout.py`.
- From the update runs on, a result line lists every publication handed to the reading step
  (`read_pmids`) and a ledger entry lists all its sources (`supporting_refs`,
  `refuting_refs`). Earlier result files list only the publications in which the reading step
  found relevant text.

**B7. Reading benchmark and a second reading step** (new in 1.2; `docs/HOLDOUT_PLAN.md`
section 11).
- Reading benchmark (`make_reading_bench.py`): a pair is a question and a publication that one
  of our runs retrieved for it; a point is a gene of that publication whose ClinPGx annotations
  with the question's drug all have one direction. Every reader gets the same publications, so
  the benchmark isolates the reading step from the search. Development set: 148 pairs, 130
  publications, 351 points; every publication that a test run retrieved is excluded from it.
  Test set: 403 pairs, 317 publications, 882 points (637 positive, 245 negative).
- Second reading step (switches, default = first reading step): `AMG_DIGEST_PROMPT=v2` asks
  for one finding per gene (gene, variant, "associated" or "not_associated", own result or
  cited result) and a fixed rule makes one direction per gene and publication;
  `AMG_DIGEST_TABLES=1` stores the tables of a PMC article and reads up to six table parts.
  The full-text cache now holds the tables of 1,742 articles (1,406 with at least one table).
- Tools: stage `readbench` of `run_bench_alliance.bash`, `run_reading_bench.py`,
  `eval_reading_bench.py`, `eval_reading_loss.py`, `refresh_fulltext_tables.py`,
  `tests/test_reader_v2.py`; `H2_READER` selects the reader in the hold-out stage.

**B8. What the update questions hold, and a scorer that shows it** (new in 1.3;
`docs/HOLDOUT_PLAN.md` 11.9 and 11.11).
- Count from ClinPGx alone, no system output: for 34 of the 76 update items (15 of 35 at
  cut-off 2019, 19 of 41 at cut-off 2022) the later negative publication also holds a positive
  annotation of the same gene, 30 of them with the drug of the question. The direction changes
  with the outcome, the drug, the allele or the population. Instances: PMID 36186466, ABCG2
  rs2231142 and apixaban, associated with the concentration and not with hemorrhage;
  PMID 34114646, SLCO1B1 rs4149056, associated with myopathy for simvastatin and not for
  atorvastatin; PMID 33910375, carbamazepine, HLA-B\*15:21 associated and HLA-B\*15:02 not.
- The main measure of B6 counts a publication on the refuting side of the gene's ledger group
  also when the ledger holds it on the supporting side. `eval_update_holdout.py` now reports
  the three cases apart (refuting side only, both sides, supporting side only), with paired
  differences, and with `--by-source` the read items by the text that was read (full text or
  abstract only).
- PaperQA2 corpora with the table text of each publication (`build_equal_corpus.py --tables`),
  so that the comparison at equal publications gives PaperQA2 what the second reading step
  sees.

**B9. A second candidate rule for the answer step, and a replay of the answer step on stored
runs** (new in 1.4; `docs/HOLDOUT_PLAN.md` section 12).
- `candidate_rule.py`, switch `AMG_CANDIDATE_RULE=question` (default: the first rule, the K
  most confident ledger candidates). A candidate is kept when a supporting publication
  studied the outcome of the question, dropped when the ledger rates it very low (confidence
  below 0.25), and the list puts main findings first (gene named in title or abstract); K
  stays 10. The outcome match is by shared outcome words of the question, the recorded
  endpoint and the title (`AMG_OUTCOME_MATCH=words`, no model call) or by a judgement of the
  model, one call per ten publications (`AMG_OUTCOME_MATCH=model`). The result row gains
  `candidate_trace`.
- `replay_answer_step.py` applies the rule to a stored result file: same search, same
  reading, same ledger, only the list changes. So two answer rules can be compared without
  the run-to-run variation of the search (O14). `judge_outcome_match.py` (job stage
  `outcomematch`, one GPU slice, about 4 minutes for eight run files) makes the model's
  judgements for stored runs; `score_answer_step.bash dev|test <folder> [judgements]` replays
  and scores a slice.
- Scorers: `eval_temporal_holdout.py` gives paired intervals for the confirmed share of the
  genes beyond the old tables and for their number per question; `eval_ledger_ranking.py
  --answer-order` takes the first m genes of the answer's list for the equal-length view.
- Offline test `tests/test_candidate_rule.py`. The default answer step is unchanged.

**B10. A search lane for new genes, a judge that sees the abstract, conditions of the list,
and a third hold-out slice** (new in 1.5; `docs/HOLDOUT_PLAN.md` section 13; every switch is
off by default).
- Diagnosis without a GPU (plan 13.1, 13.2): the queries of the earlier system pair the drug
  with genes of the tables, and the gold publication was retrieved for 33% to 47% of the
  items. One query without a gene finds as many gold publications in 10 hits as the whole
  earlier search.
- Search lane `AMG_DISCOVERY_LANE=A|AB` (30 hits per query, publications after the date of the
  tables, read first): A = drug + outcome + genetics words; B = drug + genetics words + safety
  words, kept when the judge accepts title and abstract. `AMG_DISCOVERY_READ_MAX=N` limits the
  lane's part of the reading queue.
- Judge `AMG_OUTCOME_MATCH=model2`: title, recorded endpoint and abstract, five publications
  per call; the judgements are stored, so a replay needs no model.
- Conditions of the list: `AMG_CANDIDATE_AFTER` (an on-question publication after the date of
  the tables), `AMG_CANDIDATE_MAIN` (gene named in title or abstract), `AMG_CANDIDATE_LEAD=N`
  (main finding or one of the first N genes of an on-question reading record). With the date
  condition the other two are tested on the later publications only.
- Reading: `AMG_DIGEST_TITLE_ONLY=1` (a publication without abstract and full text is read from
  its title; a gene stays only when the title names it), `AMG_FINDING_KIND=1` (a gene result
  with a variant is germline evidence), and the record field `findings_no_direction`.
- Run condition `disc` and `llmonly` of `BENCH_STAGE=holdout2`, `H2_SET=custom` for any slice.
- Slice 2016 (`dataset/ADR_DataSet_2016/`): tables cut back to 2016-12-31, gold of 2017 to
  2019, 19 questions, 56 items; not used in any run or analysis before the test of N13.
- Tools: `eval_discovery.py` (where the items are found and lost), `score_disc.bash` (replays
  of the list conditions, scores, equal list length), `merge_rerun.py`,
  `extbase/make_date_questions.py` (PaperQA2 with the date of the tables in its question),
  `extbase/build_equal_corpus.py --titles`, a fourth field `date` in `EQ_RUNS`.
- Offline test `tests/test_candidate_rule.py` (parts 2 to 5). The default system is unchanged.

**B11. Full hit lists with a local order, an equal-conditions PaperQA2, one gene space for the
scorer, the whole-list evaluation** (new in 1.6; `docs/EXPERIMENT_LOG.md` steps 11 to 13;
every switch is off by default).
- Literature search of 2026-11-29 with nine candidate ideas and five measurements on our data
  (`docs/IDEAS_FROM_LITERATURE.md`).
- Wide lane `AMG_DISCOVERY_WIDE=N` (`H2_LANE_WIDE`): the lane takes every hit of its two
  queries (stable sort by date, up to N each) and orders them with `lane_rank.word_score`, six
  yes/no features of title and abstract that were fixed before the first count; no model call
  and no judge call for lane B. The order is the same in every run (answer to O18).
- `combine_readers.py`: the list in two levels of agreement with a second reader (no model
  call).
- PaperQA2 under equal conditions: `extbase/run_paperqa_baseline.py` takes the number of text
  chunks, of sources for the answer, of publications per local search, the answer length, the
  time limit (defaults = all earlier runs); an `EQ_RUNS` entry takes `known` (the date sentence
  and the genes that the old tables hold for the drug) and a budget `<K>x<S>`.
- Scorer: `--same-space` and `--symbols` in `eval_temporal_holdout.py`,
  `eval_ledger_ranking.py`, `eval_full_list.py`. Before, a symbol of `candidate_genes` counted
  always and a symbol of the answer text only when the ClinPGx vocabulary (2,504 symbols)
  holds it, so a system with a list was charged for symbols that no table names and a system
  that answers in text was not. `dataset/hgnc_symbols_scan.txt` = approved HGNC symbols for an
  open gene space.
- `eval_full_list.py`: every new gene of the ledger in one fixed order, scored by tier and by
  depth, with a control without reading (gene names counted in the same publications).
- `tools/`: the one-off scripts of the measurements and of the access audit.

## 2. Results that hold

**A1. The reading step extracts the drug and the genes of a sentence.**
Evidence: PGxCorpus, 874 usable sentences with manual annotation. Drug F1 0.82 against 0.49
for a dictionary matcher; gene F1 0.69 against 0.51 (symbol mentions, macro).
Files: `results/benchmarks.md` section 1.

**A2. The curated tables, read through the graph, lift the same model on PGxQA.**
Evidence: PGxQA subset, 20 items per list task. Drug→genes F1: 0.37 for the model alone, 0.80
with the tables only, 0.70 with the full system. Gene→drugs F1: 0.11, 0.59, 0.58. The gaps
over the model alone have p ≤ 0.01. GPT-4o on the same items: 0.73 and 0.57 (differences to
the full system within ±0.04, p ≥ 0.65).
Limit: 20 items per task; the gold is the CPIC-actionable set, narrower than ClinPGx.
Files: `results/benchmarks.md` sections 3 and 5.

**A3. The system refuses legitimate questions less often than every compared system.**
Evidence: 40 well-specified PGxQA items, PGxQA's own refusal rule. Full system 5%; model
alone 28%; original AMG-RAG retrieval 38%; MedRAG 85%; i-MedRAG 50%; LightRAG 58%; PaperQA2
agent 30%; PaperQA2 fixed 23% (p ≤ 0.02 against each).
Limit: under the extended refusal rule the gaps over PaperQA2 fixed (−0.12, p = 0.20) and
GPT-4o (−0.07, p = 0.24) are not significant.
Files: `results/benchmarks.md` sections 4 and 5.

**A4. The advantage of the tables is in how the system uses them, not in having them.**
Evidence: PaperQA2 fixed with the tables as 5,452 documents in its corpus. Drug→genes stays
at 0.60; gene→drugs falls from 0.54 to 0.26; false refusal rises from 23% to 35%; masked genes
named fall from 5 of 10 to 1 of 10. Full system against it: gene→drugs +0.32, false refusal
−0.30, both p < 0.01.
Files: `results/benchmarks.md` section 4.

**A5. Search with structured reading finds genes that the old graph does not hold; the tables
alone and the model alone find none.**
Evidence: temporal hold-out, correct genes named in the final answer.

| Run | Items | Model alone | Tables only | Plain RAG | Reading, single pass | Reading, loop |
|---|---|---|---|---|---|---|
| First design, test (`v1_2026-11-17`) | 68 | 0 | 0 | 3 | 15 (24.8 publications per question) | 15 (33.6) |
| Second design, development (`v2_dev`) | 45 | – | – | 1 | 10 (42.3) | 15 (42.3) |
| Second design, test (`v2_test`) | 68 | 0 | 0 | 3 | 28 (33.4) | 17 (33.4) |
| Second design, test, second reading step (`v4_test`; new in 1.3) | 68 | – | – | – | 19 (33.9) | 20 (33.9) |

The last row repeats the search and changes the reader (N12); the three no-reading setups were
not run again. Against the plain RAG run of `v2_test` the loop of the last row has +0.25
(0.10 to 0.44), p < 0.001.
Paired difference in item recall to plain RAG, with 95% interval: first design, loop +0.18
(0.06 to 0.34); development, loop +0.31 (0.12 to 0.57); test, loop +0.21 (0.08 to 0.38); test,
single pass +0.37 (0.16 to 0.54); p < 0.001 in each. Plain RAG retrieved the correct paper
about as often as the loop (test: 21 against 24 items, p = 0.71), so the gain comes from the
reading step and the ledger, not from retrieval alone.
Files: `results/holdout/<run>/scores.md`, `results/holdout/v2_test/scores_ref_single.md`.

**A6. The gain from reading is not the effect of a long list.**
Evidence: test slice, genes proposed beyond the old tables and the share that the 2026 tables
hold. PGxMine look-up: 13 of 68 correct with 1,444 proposed genes, 2% confirmed. Typed paths,
top 50: 10 of 68 with 914 genes, 3%. Reading setups: 17 to 28 of 68 with 100 to 142 genes,
29% to 32% confirmed.
Added in 1.3: with the second reading step the answers name 164 (loop) and 169 (single pass)
genes beyond the old tables and 26% and 20% are confirmed, with 20 and 19 of 68 correct. The
lists are longer and less precise than before, and still far from the two controls.
Files: `results/holdout/v2_test/scores.md`, `results/holdout/v4_test/scores.md`.

**A7. The temporal hold-out separates systems and is not answered from model memory.**
Evidence: test slice. The model alone names 0 of 68, and none of the 29 genes it proposes
beyond the old tables is in the 2026 tables. The systems spread from 0 (tables, model) over 3
(plain RAG) to 17–28 (reading).
Limit: 33 questions; one question (vincristine, one paper) holds 13 of the 68 items.
Added in 1.3: this limit decided a comparison. Between two single-pass runs with the same
settings except the reader, the one publication of that question was retrieved once and not
retrieved once, which moved the main measure by 10 items (N12, O14).
Added in 1.5: on the unseen slice 2016 the model alone names 1 of 56 items (2 of its 13 genes
beyond the old tables are confirmed); the systems that read name 9 and 10, PaperQA2 on the
same publications 3 to 6 (N13). One question of that slice holds 19 of the 56 items.

**A8. The relevance order of PubMed is not stable, and two runs of one configuration read
different publications** (new in 1.5; candidate O14 of version 1.3; `docs/HOLDOUT_PLAN.md`
13.6).
Evidence: four identical `esearch` calls with `sort=relevance`, seconds apart, returned three
different lists of 30 (21 and 22 of 30 in common; the query has 70 hits); `sort=pub_date`
returned the same list twice. Between a first run and a second run of the same questions a
few hours later (9 questions of slice 2019, 11 of slice 2022): 81% and 84% of the lane hits
in common, 80% of all retrieved publications, 66% and 67% of the publications read. One gold
publication was sixth in the lane in one run and not found in the next; another was absent
from the lane and then second. On slice 2022 the second run names 41 items against 36 (paired
difference +0.07, interval -0.06 to +0.25). The judge also changes with its batch, and one
publication got a different reading record.
Consequence: a difference of a few items between two runs is not evidence for a setting.
Settings are compared inside one run (replay of the answer step, simulation of the reading
queue). PaperQA2 on the publications of a run is not touched by this, because it reads the
stored publications of that run.
Limit: measured on 20 questions and one query type in detail; the share of the variation that
comes from the search, the judge and the reading is not separated.
Files: `results/holdout/v6b_dev/`, `results/holdout/v6b_test/`.

## 3. Results that hold with a stated limit

**L1. The loop recovers masked associations.**
Evidence: masked recovery, 10 pairs. Full system: 9 of 10 back as ledger candidates and 4 of
10 named in the answer. Pipeline without the loop: 3 of 10 and 0. Model alone: 0. PaperQA2
fixed names 5 of 10 in prose and has no graded candidates.
Limit: the two pipelines did not read the same amount (12.7 against 4.6 digested publications
per question), so the result mixes targeted search with more search. The control at equal
reading was not run (entry O3). At equal reading on the temporal hold-out the loop shows no
gain (entry N1).
Files: `results/benchmarks.md` section 2.

**L2. The ledger separates the new genes that ClinPGx confirms later from the other genes it
read about** (new in 1.1; candidate O4 of version 1.0).
Evidence: test slice, every gene of the ledger for which the old tables hold no row for the
drug of the question. The rule was written before any ledger-level number of the test slice
was computed: in both setups the interval of the first difference must be above zero and the
interval of the area under the ROC curve above 0.5.

| Setup | New genes in the ledger | Ledger candidates confirmed | Other new ledger genes confirmed | Difference (95% interval) | Area under the ROC curve of the confidence |
|---|---|---|---|---|---|
| Loop | 634 | 33 of 108 (31%) | 10 of 526 (2%) | +0.29 (0.11 to 0.50) | 0.72 (0.57 to 0.81) |
| Single pass | 546 | 45 of 151 (30%) | 13 of 395 (3%) | +0.27 (0.09 to 0.46) | 0.71 (0.57 to 0.80) |

The development slice gave 37% against 4% and 40% against 5%; these numbers were seen before
the rule was written and are not a test.
Limit 1: the confidence is not shown to rank better than the number of supporting
publications. Area for that count: 0.67 and 0.61; differences +0.04 (−0.07 to +0.12) and +0.10
(−0.01 to +0.16).
Limit 2: PaperQA2's answer list is more precise at equal length. With as many of our most
confident new genes as PaperQA2 names (38, prepared corpus): PaperQA2 22 confirmed, loop 10,
single pass 12. On our own publications the result is the same in all eight comparisons (N9).
Added in 1.3, the runs with the second reading step (rule E4, descriptive): the separation
holds. Loop: 51 of 194 candidates confirmed (26%) against 9 of 431 other new ledger genes
(2%), +0.24 (0.12 to 0.37); single pass: 46 of 206 (22%) against 5 of 393 (1%), +0.21 (0.10
to 0.34). Area under the curve 0.73 (0.66 to 0.78) and 0.72 (0.64 to 0.79); the difference to
the count of supporting publications stays inside the noise (+0.03 and +0.05). Limit 2 is
larger with the second reader: the ledgers hold more candidates (194 and 206 against 108 and
151), and at the list length of PaperQA2 on the same publications our most confident new
genes hold 8 of 33 confirmed against 23 of 33 (single pass, digested publications); all eight
intervals of that view are below zero (N9). The ledger separates candidates from the rest; it
does not order the candidates well.
Files: `results/holdout/v2_test/ledger_ranking.md`, `results/holdout/v2_dev/ledger_ranking.md`,
`results/holdout/v4_test/ledger_ranking.md`, `results/holdout/v4_test/equal_list_equal_pubs.md`.

Added in 1.4, to limit 2: with the candidate list matched to the question (L6) the first m
genes of the answer are level with PaperQA2 in confirmed share in all four comparisons of the
test slice (14 of 28 against 18 of 30, 21 of 38 against 26 of 46, 19 of 28 against 23 of 33,
16 of 33 against 21 of 43); PaperQA2 still holds more gold items among its genes in the loop
runs (14 and 21 against 9 and 15).

**L3. When the reading step records one direction for a gene, that direction agrees with the
ClinPGx curators** (new in 1.1).
Evidence: publications that a run digested and for which ClinPGx holds annotations of one
direction ("Associated with" and significant, or "Not associated with") for a gene and the
drug of the question.

| Runs | Setup | Agreement among genes extracted with one direction | A reader that calls every gene "associated" | "Refuted" records that ClinPGx calls negative |
|---|---|---|---|---|
| Second design, development and test | Loop | 193 of 208 (93%; 0.87 to 0.97) | 76% | 47 of 59 (80%) |
| Second design, development and test | Single pass | 186 of 198 (94%; 0.88 to 0.98) | 84% | 28 of 36 (78%) |
| Update questions, both cut-offs | Loop | 175 of 185 (95%; 0.91 to 0.97) | 71% | 47 of 51 (92%) |
| Update questions, both cut-offs | Single pass | 136 of 145 (94%; 0.89 to 0.97) | 76% | 29 of 32 (91%) |
| Second reading step, development and test (new in 1.3) | Loop | 312 of 342 (91%; 0.87 to 0.94) | 77% | 58 of 68 (85%) |
| Second reading step, development and test (new in 1.3) | Single pass | 273 of 306 (89%; 0.83 to 0.94) | 79% | 44 of 57 (77%) |
| Second reading step, update questions (new in 1.3) | Loop | 283 of 308 (92%; 0.88 to 0.95) | 77% | 54 of 63 (86%) |
| Second reading step, update questions (new in 1.3) | Single pass | 249 of 270 (92%; 0.88 to 0.96) | 75% | 50 of 54 (93%) |

Limits: no rule was written for this analysis, and the comparison with the "always
associated" reader is not a paired test. The agreement covers only what the reading step
extracts: it lists the gene for 62% to 75% of the data points, and it records as refuted only
25% to 55% of the negative findings that ClinPGx curated (N5).
Added in 1.3: the second reading step gives every extracted gene one direction, so its rows
cover all the genes it extracts (74% to 82% of the data points), while the rows of the first
reader leave out the genes that it lists on both sides (59 of 244 and 46 of 191 extracted
points in the update runs). It records 38% to 52% of the negative findings as refuted, and
12% to 20% of them as supported (4% to 5% for the first reader).
Files: `results/holdout/stance_agreement_v2.md`, `results/holdout/stance_agreement_v3_update.md`,
`results/holdout/stance_agreement_v4.md`, `results/holdout/stance_agreement_v4_update.md`.

**L4. The second reading step records more of the findings that ClinPGx curated from the
same publications** (new in 1.2; rule T1 of `docs/HOLDOUT_PLAN.md` 11.3, written before the
first model call; reader chosen on the development set; the test set read once).
Measure: share of the points that the reader lists with the curators' direction (positive as
supported, negative as refuted). Differences: paired cluster bootstrap over publications.

| Set | First reading step | Second reading step | Difference (95% interval) |
|---|---|---|---|
| Development, 351 points (job 28327075) | 125 (36%) | 215 (61%) | +0.256 (+0.179 to +0.349) |
| Development, corrected spelling rules (job 28334684) | 125 (36%) | 221 (63%) | +0.274 (+0.193 to +0.369) |
| **Test, 882 points (job 28334685)** | **339 (38%)** | **593 (67%)** | **+0.288 (+0.231 to +0.347)** |
| Test without the three publications inspected by hand, 845 points | 331 (39%) | 560 (66%) | +0.271 (+0.219 to +0.325) |

On the test set the positive findings rise from 45% to 80% and the negative findings from 22%
to 35%. The second reader lists 3.3 genes per pair (2.9 before), and 53% of its listed genes
are annotated by ClinPGx for the publication (44% before), so the gain is not a longer list.
Development ablation: the prompt alone gives 209 (60%), the tables alone 132 (38%).
Instances from the test set. Valproic acid, PMID 39115847 (full text): ClinPGx holds positive
annotations for CYP2C9, CYP2C19 and UGT1A6; the first reader lists the three genes on both
sides, the second lists them (and UGT2B7) as supported and seven other tested genes as
refuted. Allopurinol,
PMID 35187976 (abstract): the first reader writes "HLA-B5801" and "HLA-C0302", the second
HLA-B and HLA-C. A failure: carbamazepine, PMID 24399721, where ClinPGx holds positive
annotations for HLA-A, HLA-B, HLA-C, HLA-DQB1 and HLA-DRB1 (different alleles); the second
reader lists HLA-B as supported and the four other genes as refuted.
Limits: (1) findings with the other direction rise from 28 to 73; agreement among listed
genes is 89% against 92% (difference -0.033, -0.074 to +0.009). 48 of the 73 are negative
findings listed as supported, mostly long articles in which text parts disagree. The first
reader put 115 points on both sides, which count as neither right nor wrong. (2) The
publications are the ones our runs retrieved for the test questions, whose results were known
when the reader was written; the reader was tuned on development publications only. (3) The
benchmark does not say whether the gain reaches the answer (O11). (4) One model, one domain.
Added in 1.3, to limit 3: the end-to-end runs are done. The gain reaches the ledger (L5) and
is not shown in the final answer (N12).
Files: `results/holdout/reading_bench/test/scores.md`, `loss.md`, `scores_not_inspected.md`;
`results/holdout/reading_bench/dev/`, `dev_r2/`.

**L5. In the pipeline, the second reading step puts more of the gold genes into the ledger,
and it records one direction per gene and publication** (new in 1.3; rule E4 of
`docs/HOLDOUT_PLAN.md` 11.4 and the three cases of 11.9; descriptive, no decision rule).
Evidence, test questions (68 items; same settings and equal reading, the search repeated):

| Run | Gold publication read | Gene in the ledger when it was read | Gold genes in the ledger | In the ledger, not named |
|---|---|---|---|---|
| Loop, second reader | 24 | 23 of 24 | 28 | 8 |
| Single pass, second reader | 27 | 25 of 27 | 28 | 9 |
| Loop, first reader | 22 | 16 of 22 | 21 | 4 |
| Single pass, first reader | 37 | 30 of 37 | 33 | 5 |

Evidence, update questions (76 negative items and 52 later positive items, second reader
against first reader): publications held on both sides of a gene 0 against 5 (loop; −0.07,
−0.15 to −0.01) and 0 against 6 (single pass; −0.08, −0.17 to −0.02); later positive findings
on the refuting side (false refutations) 1 against 4 and 1 against 6; later negative
publications on the refuting side alone 11 against 8 (+0.04, −0.02 to +0.11) and 10 against 8
(+0.03, −0.05 to +0.11).
Instance: irinotecan and neutropenia (PMID 38344867, 5 items). Both runs with the first
reader read the publication and held none of the 5 genes; both runs with the second reader
hold all 5 in the ledger and name 5 (loop) and 3 (single pass).
Limits: (1) no rule was written for these measures. (2) The irinotecan publication was
inspected by hand before the reader was written; without its 5 items the ledger gain of the
loop is 23 against 21. (3) The single pass holds fewer gold genes in the ledger than before
(28 against 33), because it did not retrieve the vincristine publication (N12); without that
question it holds 28 against 21. (4) The price of one direction, seen on the six update
items that were read as full text and that the first reader lists on both sides: the second
reader puts all six on the supporting side. For four of them ClinPGx holds both directions
for the gene in that publication (B8: tamoxifen CYP2D6, mercaptopurine NUDT15, apixaban
ABCG2, atorvastatin SLCO1B1). For two (azathioprine and leukopenia, NUDT15 and TPMT,
PMID 39078179) ClinPGx holds the negative finding only: the record of the second reader holds
"not associated" from five text parts and "associated" from parts that hold no result of the
study (two method paragraphs and, for NUDT15, an introduction paragraph), each marked as the
study's own result, and the rule "associated when any own result is" decides wrongly.
(5) The count of refuting-side-only items is not separated.
Files: `results/holdout/v4_test/scores.md`, `results/holdout/v4_update_test/scores.md`,
`scores_new_vs_old.md` in both folders.

**L6. A candidate list matched to the question keeps the correct genes with less than half
the genes and about twice the confirmed share, and at equal list length it is level with
PaperQA2** (new in 1.4; candidate O10 of version 1.1; `docs/HOLDOUT_PLAN.md` section 12; the
rules E6a to E6d were written before the first replay on the test questions).
Diagnosis on the stored development runs: the first rule lists candidates from studies of
another outcome, and most candidates share one confidence value, so its cut at K falls in
alphabetical order. The rule of B9 answers both. Every number is a replay of a stored run
(same search, reading and ledger).

| Slice and run (second reader) | Items named: first rule; word match; model match | Genes beyond the old tables | Confirmed share of them | Model match against first rule (95% interval) |
|---|---|---|---|---|
| Development, loop (45 items) | 16; 17; 17 | 127; 72; 81 | 26%; 46%; 43% | +0.17 (+0.05 to +0.37) |
| Development, single pass | 9; 9; 9 | 124; 57; 76 | 17%; 28%; 25% | +0.08 (+0.02 to +0.22) |
| Test, loop (68 items) | 20; 15; 18 | 164; 67; 75 | 26%; 34%; 43% | +0.17 (+0.01 to +0.38) |
| Test, single pass | 19; 19; 22 | 169; 76; 80 | 20%; 32%; 44% | +0.24 (+0.09 to +0.40) |

Rules on the test slice. Word match (the form that was fixed before the replay): the gold
items are kept by the wording of E6a, with five items fewer in the loop (−0.07, −0.18 to
+0.00); E6b not supported (+0.09, −0.05 to +0.29, and +0.11, +0.00 to +0.26); E6c level in
confirmed share in all four comparisons, where the first rule was behind in all four (8 of 30,
13 of 46, 8 of 33, 6 of 43 against 18, 26, 23 and 21); E6d not separated. Model match: items
kept (−0.03, −0.11 to +0.03, and +0.04, −0.02 to +0.13), the confirmed share above the first
rule in both runs, E6c and E6d as before (numbers in L2 and N9).
Instances (test slice). Irinotecan and neutropenia, loop: the first rule lists ten genes, the
five gold genes among them; the new list is the five gold genes (ALOX5, HLA-B, HLA-DQB3,
NR3C1, VKORC1). Imatinib and myelosuppression, single pass: the first rule lists ABAT, AK5,
BPGM, CBX1, DDX55, DIRC3, EIF2B1, ESPNP, GTF2H3 and IGSF10, the alphabetical start of one
long gene list; the new list is MAPK1 and SHC1, two of the three gold genes. A failure:
dexmedetomidine and bradycardia, where the gold publication measured "hemodynamic instability";
neither match takes it as the outcome of the question, and five gold items are dropped.
Limits: (1) the model match was designed after the replay with the word match had shown which
test items the words lose ("myelosuppression" against "severe hematology adverse effects",
"long QT syndrome" against "QTc prolongation"), so the test questions are development data
for it and its test numbers are not a test; on the development questions the two matches give
the same items. (2) Third use of the 33 test questions; the rule was designed on 22
development questions. (3) Not a pipeline run: the text of the model is the stored one,
written from the unfiltered ledger, and it still names 17 to 25 genes beyond the old tables
per development run (O15). (4) "Confirmed" counts a gene that is confirmed for the drug with
another outcome, which the rule removes on purpose. (5) No advantage over PaperQA2 (N4, N9).
(6) One model, one domain.
Files: `results/holdout/v5_answer_dev/`, `v5_answer_test/` (word match), `v5_answer_dev_model/`,
`v5_answer_test_model/` (model match), `v5_outcome_match/` (the judgements, jobs 28771892,
28777659, 28783593).

**L7. Two conditions of the list raise its confirmed share with no loss of correct genes, on
development and on unseen questions; a search lane without a known gene finds more gold
publications** (new in 1.5; candidates O16 and O6 of version 1.4; `docs/HOLDOUT_PLAN.md`
13.6 and 13.8).
The list: the rule of L6 with the judge that sees the abstract, the date condition and the
leading-finding condition with N = 3 (B10). Every row compares lists on one run by replay, so
the variation of A8 cannot enter.

| Slice | No condition: items, genes beyond the old tables, confirmed | Date + leading-finding | Difference in the confirmed share (95% interval) |
|---|---|---|---|
| 2019, development (45 items, K = 10) | 19, 98, 58% | 19, 73, 75% | +0.17 (+0.02 to +0.32) |
| 2022, development (68 items, K = 10) | 35, 127, 37% | 36, 94, 50% | +0.13 (+0.05 to +0.23) |
| 2016, unseen (56 items, K = 20) | 10, 128, 24% | 10, 79, 39% | +0.15 (+0.04 to +0.25) |

Listed genes beyond the old tables by class, the two development runs together: main finding
131 genes, 63% confirmed, 49 correct; not a main finding and one of the first three genes of
a reading record 26, 42%, 5; later in a record 46, 9%, 1.
The search lane: the gold publication is retrieved for 27 of 45 items on slice 2019 (earlier
system 15 to 21), 57 of 68 on slice 2022 (27) and 18 of 56 on slice 2016 (6). On the two
development slices the system with the lane names 19 and 35 items against 16 to 17 and 18 to
22; on the unseen slice 10 against 9 (N13).
Limits: (1) On slice 2016 the row is one of the rows that the plan named as "decide nothing"
before the run (13.7); it is a replay on the run of the test, not a rule. (2) The lane, the
judge, N = 3 and the list length were chosen on slices 2019 and 2022. (3) The gain in items
from the lane is a development result; on the unseen slice it is not shown, and the lane's
second query type gave 13 listed items on slice 2022 and none on the two other slices.
(4) The date condition uses the date of the tables; PaperQA2 with the same date in its
question has the higher confirmed share (N13). (5) "Confirmed" is a lower bound (O9). (6) One
model, one domain.
Files: `results/holdout/v6_dev/`, `v6_test/`, `v7_2016/` (`scores.md`, `funnel.md`).

**L8. Full hit lists with a fixed word score close the search loss** (new in 1.6; development
data: all three slices had been seen).
The hit set of a PubMed query is stable; only its relevance order changes from call to call.
The full hit sets of the two lane queries hold the gold publication for 147 of 170 items; the
earlier runs read it for 94. Among the first 24 of the full list: 58 items by date, 123 with
BM25, 139 with the six fixed features, 137 with the MedCPT cross-encoder.

| Slice | Gold publication read, first run → wide lane | Items listed, first run → wide lane | Paired difference of item recall |
|---|---|---|---|
| 2016 | 16 → 41 of 56 | 10 → 14 | -0.07 (-0.25 to +0.02) for the first run |
| 2019 | 26 → 32 of 45 | 21 → 24 | -0.07 (-0.17 to +0.00) for the first run |

Limits: (1) the gain in listed items is not separated from zero. (2) On slice 2016 no text
holds the gene for 28 of the 56 items (18 are one publication without open full text); for the
14 items whose text holds the gene and whose publication was read, the gene is in the ledger
every time. (3) Slice 2022 with the wide lane has not run (jobs 29015118, 29063220).
(4) PaperQA2 on the same publications gains too (3 to 6 → 5 to 9 items at its default budget).
Files: `results/holdout/v9_wide_2016/`, `v9_wide_2019/` (`scores.md`, `funnel.md`);
`tools/step11_offline/`; jobs 29015116, 29015117, 29015127.

**L9. The ledger holds more correct genes than the answer lists, and the value is in its
order** (new in 1.6; development data; tables gene space).

| Slice | The answer's list: genes, confirmed, gold items | The whole ledger | First 5 per question | Control without reading, first 5; first 30 |
|---|---|---|---|---|
| 2016 | 82, 57%, 14 of 56 | 359, 31%, 25 | 92, 42%, 14 | 28%, 9; 21%, 23 |
| 2019 | 76, 82%, 24 of 45 | 363, 29%, 30 | 108, 51%, 25 | 30%, 9; 17%, 29 |

The control counts gene names in the same publications (most publications first). It reaches
the same gold items at 30 genes per question and more on slice 2019 at full length (35 of 45),
so the length of a list is no result; the first five genes of our order are. 99% to 100% of
the listed genes are approved gene symbols, and the symbol stands in the text of a cited
publication for 96% to 100%.
Limits: "confirmed" is a lower bound (O9, O20); the paired difference to the control was not
computed, and on slice 2016 the intervals of the two shares of the first five overlap (42%
[28%, 57%] against 28% [19%, 39%]; slice 2019: 51% [41%, 62%] against 30% [21%, 40%]).
Files: `results/holdout/v9_wide_2016/full_list.md`, `v9_wide_2019/full_list.md`.

## 4. Results that do not hold

**N1. Iteration helps at equal queries and equal reading: not supported.**
Evidence: the rule written before the runs asks for a 95% interval of loop minus single pass
above zero. Development slice: +0.11 (−0.05 to +0.30; 15 against 10 items). Test slice: −0.16
(−0.38 to +0.05; 17 against 28 items). The cost was equal on the test slice: 33.4 publications
per question in both, 25.6 against 25.2 distinct queries.
Mechanism seen: the single pass spends its extra queries on general queries (drug + reaction +
"polymorphism" or "genetic variant"). These retrieved the correct paper for 16 items, 13 of
them the vincristine question. The rounds of the loop send gene-targeted queries, which
retrieved the correct paper for 8 items. Correct paper retrieved: 40 against 24 items.
Added in 1.3, rule E3 with the second reading step (test slice, equal reading in 33 of 33
questions, 33.9 publications per question): loop 20 against single pass 19 of 68, +0.01 (−0.10
to +0.13); gold genes in the ledger 28 against 28. The plan counts it as the fifth test of
iteration without support (development and test slice above; iteration as verification, N8;
later contradicting evidence, N10; this one). The development check with the second reader
gave 16 against 9 of 45; no rule was set on it.
Files: `docs/HOLDOUT_PLAN.md` sections 9 and 11.10, `results/holdout/v2_dev/`,
`results/holdout/v2_test/`, `results/holdout/v4_test/scores.md`.

**N2. A search lane for publications after the date of the tables helps: not supported.**
Evidence: test slice, loop with the lane 17, without it 18; difference +0.01 (−0.08 to +0.11).

**N3. The literature layers improve answers to questions the tables already cover: not
supported.**
Evidence: PGxQA ablation ladder. Tables only 0.80 / 0.59 (drug→genes / gene→drugs F1), plain
RAG 0.79 / 0.60, pipeline without the loop 0.75 / 0.54, full system 0.70 / 0.58. Every paired
difference is within noise (p ≥ 0.13) and the direction is down.
Files: `results/benchmarks.md` section 3.

**N4. The system is better than PaperQA2's fixed pipeline: not shown.**
Added in 1.5: also not shown for the refined system on unseen questions (N13). On the two
development slices the refined list names more items than PaperQA2 on the same publications
(slice 2019: 21 against 10 to 12, every interval above zero; slice 2022: 39 against 24 to 36,
every interval with zero inside), with a confirmed share that is not separated.
Evidence, PGxQA lists: drug→genes +0.11 (p = 0.27), gene→drugs +0.04 (p = 0.70); on the
refusal-set drugs PaperQA2 is ahead (0.68 against 0.59, within noise).
Evidence, hold-out test slice: PaperQA2 names 19 of 68; difference to the loop +0.03 (−0.20 to
+0.25), to the single pass −0.13 (−0.39 to +0.20). It proposes 38 genes beyond the old tables
and 58% are confirmed; our lists hold 100 to 142 genes with 29% to 32% confirmed.
Limit of that comparison: retrieval was unequal in favour of PaperQA2. Its corpus was prepared
from the drug and the reaction of every test question and holds the correct paper for 64 of
the 68 items; our single pass retrieved it for 40 and our loop for 24.
Added in 1.1: that corpus holds abstracts only, while our runs read the PMC full text where it
exists, so in this respect the comparison was against PaperQA2. On per-question indexes of
our publications, which hold those full texts, PaperQA2 names 33 to 37 of 68 (N9). Of the 20
items it gains over its prepared-corpus run, 19 have their correct paper as full text
(vincristine 12, dexmedetomidine 5). At equal publications the count of correct genes is not
separated and PaperQA2's list is more precise (N9).
What does hold against PaperQA2 fixed: fewer false refusals under PGxQA's rule (A3) and the
table comparison (A4).
Added in 1.3: with the second reading step the comparison at equal publications is again not
separated, and PaperQA2's answers are again the more precise ones (N9, rule E5).
Files: `results/benchmarks.md` sections 4 and 5, `results/holdout/v2_test/scores.md`.

Added in 1.4: with the candidate list matched to the question (L6; replay of the runs with the
second reading step) the result is the same: 18 against 14 and 21, and 22 against 19 and 14,
not separated in any of the four comparisons (rule E6d).

**N5. The reading step keeps every gene of a publication it reads: not true.**
Evidence: irinotecan and neutropenia (5 items). All three reading setups read the correct
abstract (PMID 38344867), which lists seven genes. The reading step kept UGT1A1 and DPYD, the
two that the old tables hold; PaperQA2 named the five new ones from the same abstract. Items
with the correct paper read and the gene absent from the ledger: 6 (loop), 7 (single pass).
Added in 1.1, negative findings: the reading step records as refuted 25% to 55% of the
negative findings that ClinPGx curated from the publications it digested (47 of 85 and 28 of
86 in the second-design runs; 47 of 157 and 29 of 117 in the update runs). One case: for
methotrexate and mucositis ClinPGx holds "Not associated with" annotations of 14 genes from
PMID 34346513, and the reading step listed none of the 14 as refuted. (Corrected on
2026-11-21: the publication has no open full text and its abstract names only ABCB1 and
MTHFR, so 12 of the 14 genes were not in the text that the reading step received. The case
shows a limit of the text we hold, not of the reading call.)
Added in 1.2, where the findings are lost (first reading step, test reading set, 882 points,
no model call needed for the classification): right direction 38%; gene in a text part that
was read but not listed 22%; abstract only and the gene is not in the abstract 13%; gene
listed on both sides 13%; other direction 3%; allele written into the symbol ("HLA-B1502")
5%; gene in no part of the full text 2%; no text 1%. The second reading step (L4) removes the
"both sides" and spelling losses and cuts the "read but not listed" loss from 22% to 9%; it
still loses 33% of the points: abstract only 12%, read but not listed 9%, other direction 8%, gene in no
part of the full text 2%, other 2% (`results/holdout/reading_bench/test/loss.md`). The
statement of this entry stays true with the second reading step.
Added in 1.3, the update runs with the second reading step: about half of the later negative
items whose publication was read leave the gene on neither side of the ledger (20 of 37 for
the loop, 21 of 40 for the single pass), and all of these publications were read as abstract
only. Open full text was read for 4 to 8 of the 76 items. A loss of the second reader on an
abstract: PMID 36708065 (methotrexate and liver injury, a genome-wide study without a
significant variant, 4 gold genes). It records the six genes of the study's suggestive
variants as not associated and none of the 4 gold genes; the first reader's record of the
same abstract in the single pass holds two of them (SPATA9, RAVER2).
(`results/holdout/v4_update_test/scores.md`, table by the text that was read.)

**N11. Reading the tables of an article adds curated findings: not supported** (new in 1.2).
Evidence: development reading set. The first reading step with table parts lists 132 of 351
points with the curators' direction against 125 without (+0.020, -0.014 to +0.058); the second
prompt with tables 215 against 209 without. Only 16 development points and 3 test points had
the gene in a table and in no paragraph. The count of 2026-11-21 that suggested tables (23% of
the points "not in the text we hold") was mostly abstract-only publications and full texts
that name the variant without the gene. The tables stay in the second reading step because
the development rule chose that reader; no gain is credited to them.

**N6. The system rejects invented premises: not supported.**
Evidence: PGxQA, three invented names. Two are refused, the same as the model alone; the
invented drug "vitanolix" in the panel question is answered by every system.

**N7. The disagreement cards reduce "insufficient evidence" verdicts: not supported.**
Evidence: development run of the loop, rate 83% → 86% (`results/phase15_vs_phase13.md`).

**N8. The loop puts confirmed genes higher in the ledger than the single pass: not
supported** (new in 1.1; candidate O5 of version 1.0).
Evidence: test slice, the three most confident new ledger genes of each question. Loop 18 of
97 confirmed, single pass 16 of 97; difference +0.02 (−0.05 to +0.10). The rule asked for an
interval above zero. The one most confident gene: 6 against 5 of 33; the five most confident:
22 of 159 against 24 of 156. The development slice had given +0.09 (0.02 to 0.16) before the
rule was written; the test slice does not repeat it.
Added in 1.3, the runs with the second reading step (descriptive): three most confident new
ledger genes, loop 17 of 95 confirmed, single pass 17 of 99; +0.01 (−0.07 to +0.09).
Files: `results/holdout/v2_test/ledger_ranking.md`, `results/holdout/v4_test/ledger_ranking.md`.

**N9. Our reading step finds more correct genes than PaperQA2's from the same publications:
not shown; PaperQA2's answers are more precise** (new in 1.1; candidate O7 of version 1.0).
Added in 1.5: a new comparator, PaperQA2 with the date of the tables in its question
(`extbase/make_date_questions.py`). The date helps PaperQA2: slice 2019, 12 items and 86%
confirmed against 10 and 75%; slice 2022 on the retrieved publications, 36 items and 61%
against 26 and 52%; slice 2016, 64% to 69% confirmed against 43%. Result on unseen questions:
N13.
Evidence: PaperQA2's fixed pipeline answered each question from an index that holds only the
publications of one of our runs for that question. Our earlier result files do not list every
publication that was read, so two corpora bracket that set: the publications in which our
reading step found relevant text (digested), and all publications the run retrieved. The
verdict needs both. Correct genes named in the final answer, with the paired difference
PaperQA2 minus ours:

| Slice | Our setup | Ours | PaperQA2, digested publications | PaperQA2, retrieved publications |
|---|---|---|---|---|
| Test (68 items) | Single pass | 28 | 33; +0.07 (−0.11 to +0.24) | 37; +0.13 (−0.03 to +0.29) |
| Test (68 items) | Loop | 17 | 22; +0.07 (−0.04 to +0.25) | 22; +0.07 (−0.05 to +0.24) |
| Development (45 items) | Single pass | 10 | 6; −0.09 (−0.22 to 0.00) | 7; −0.07 (−0.23 to +0.06) |
| Development (45 items) | Loop | 15 | 11; −0.09 (−0.23 to 0.00) | 11; −0.09 (−0.26 to +0.03) |

Every interval includes zero and the sign changes between the slices, so the two reading
steps are not separated on the number of correct genes.
List side: genes proposed beyond the old tables and the share that the 2026 tables hold. Test
slice: single pass 142 (29%) against PaperQA2 45 (87%) and 56 (73%); loop 100 (32%) against 51
(53%) and 45 (56%). Development slice: single pass 111 (32%) against 36 (64%) and 40 (60%);
loop 110 (33%) against 27 (89%) and 26 (62%). With our list cut to the length of PaperQA2's
(our most confident new ledger genes), PaperQA2 holds more confirmed genes in all eight
comparisons, and seven of the eight intervals are below zero; this last view was added after
the scores were seen.
Where the test-slice difference sits (single pass, digested publications, 28 − 4 + 9 = 33):
PaperQA2 adds the five irinotecan genes of N5, one vincristine gene that our reading step
lost, and three genes that our ledger holds and our answer does not name; it loses four genes
that our answer names.
Added in 1.3, rule E5: the same comparison for the runs with the second reading step (test
slice; the PaperQA2 corpora now also hold the table text of each publication, B8). The rule of
the first comparison applies: a verdict needs both corpora.

| Our setup, second reader | Ours | PaperQA2, digested publications | PaperQA2, retrieved publications |
|---|---|---|---|
| Single pass | 19 | 19; +0.00 (−0.14 to +0.15) | 14; −0.07 (−0.20 to +0.04) |
| Loop | 20 | 14; −0.09 (−0.26 to +0.06) | 21; +0.01 (−0.06 to +0.10) |

Every interval includes zero: not separated. The sign is no longer on PaperQA2's side in
every test comparison, but the publications are other ones than in the first comparison (the
search was repeated; the vincristine publication, 12 of PaperQA2's items on the corpora of the
single pass, is in none of the new corpora), so the two tables do not test the reader.
List side: our answers name 8.2 and 8.3 genes, PaperQA2's 3.2 to 3.9. Genes beyond the old
tables and the confirmed share: single pass 169 (20%) against 33 (70%) and 43 (49%); loop 164
(26%) against 30 (60%) and 46 (57%). With our list cut to the length of PaperQA2's: 8 of 33
confirmed against 23, 6 of 43 against 21, 8 of 30 against 18, 13 of 46 against 26; all eight
intervals (confirmed share and gold items) are below zero, and the differences in the
confirmed share (−0.28 to −0.45) are larger than with the first reader (−0.18 to −0.33).
Where the difference sits (single pass, digested publications, 19 − 6 + 6 = 19): PaperQA2
adds six genes that our ledger holds and our answer does not name (bevacizumab KCNAB1,
bortezomib CBS, three dexmedetomidine genes, regorafenib RORC); it loses six that our answer
names (allopurinol CCHCR1, three irinotecan genes, lenalidomide GSTP1, rivaroxaban SUSD3).
One publication of one question could not be indexed by PaperQA2 (PMID 39319462, not a gold
publication).
Files: `results/holdout/v2_test/scores_equal_pubs.md`, `results/holdout/v2_dev/scores_equal_pubs.md`,
`results/holdout/equal_list_equal_pubs.md`, `results/holdout/v4_test/scores_equal_pubs.md`,
`results/holdout/v4_test/equal_list_equal_pubs.md`.

Added in 1.4, rules E6c and E6d (the answer list matched to the question, L6; replay of the
same stored runs, PaperQA2 answers unchanged): gold items 18 against 14 (+0.06, −0.08 to
+0.23) and 21 (−0.04, −0.11 to −0.00) for the loop, 22 against 19 (+0.04, −0.16 to +0.25) and
14 (+0.12, −0.00 to +0.29) for the single pass: not separated. The gap in the confirmed share
of the genes beyond the old tables, PaperQA2 minus ours, falls from +0.34, +0.31, +0.50 and
+0.29 (all four intervals above zero) to +0.17 (−0.05 to +0.44), +0.14 (−0.08 to +0.37), +0.26
(+0.08 to +0.45) and +0.05 (−0.17 to +0.25). PaperQA2 names 30 to 46 such genes, we name 75
and 80. The entry keeps its status: no more correct genes than PaperQA2, and PaperQA2's short
answer is still the more precise one in one of the four comparisons.

**N10. Iteration helps to find later contradicting evidence on known pairs: not supported**
(new in 1.1; candidate O8 of version 1.0).
Evidence: update questions (B6), 46 questions and 76 items over the two cut-offs. Main
measure: the later negative publication is on the refuting side of a ledger group of the
gene. The rule asked for an interval of loop minus single pass above zero. Loop 13 of 76,
single pass 14 of 76; difference −0.01 (−0.10 to +0.08). Cut-off 2022: 8 against 8 of 41;
cut-off 2019: 5 against 6 of 35. Both setups read the same number of publications (1,002 and
588).

| Step, of 76 items | Loop | Single pass | Plain RAG |
|---|---|---|---|
| Later negative publication retrieved | 38 | 40 | 35 |
| Read | 36 | 25 | – |
| Reading step lists the gene as refuted | 14 | 15 | – |
| On the refuting side of the ledger (main measure) | 13 | 14 | – |
| Later positive items (52): on the supporting side / on the refuting side | 16 / 4 | 18 / 6 | – |

Neither setup records more than 14 of the 76 later negative findings. About half of the
publications are not retrieved, and the single pass does not read 15 of the 40 it retrieves.
Of the items whose publication was read, the reading step lists the gene as refuted for 14 of
36 (loop) and 15 of 25 (single pass); 14 of the loop's 22 misses are the methotrexate case of
N5. What the reading step lists as refuted reaches the ledger (14 → 13 and 15 → 14).
Limit: 76 items; one question (methotrexate and mucositis) holds 15 of them; the gold holds
only what ClinPGx curated; one search of the single pass was lost to the NCBI request limit.
Added in 1.3, rule E3 on this measure with the second reading step: loop 11 of 76, single
pass 10 of 76; +0.01 (−0.03 to +0.07). Not supported. Also added: 5 of the loop's 13 items and
6 of the single pass's 14 items above are publications that the ledger holds on both sides of
the gene (B8); on the refuting side alone both setups have 8.
Files: `results/holdout/update_scores.md`, `results/holdout/v3_update_test/`,
`results/holdout/v3_update_dev/`, `results/holdout/v4_update_test/scores.md`.

**N12. The second reading step improves the final answer: not supported** (new in 1.3;
candidate O11 of version 1.2; rules E1 and E2 of `docs/HOLDOUT_PLAN.md` 11.4, written before
the runs; second use of the test questions, declared).
Design: loop and single pass again with the frozen settings (2 rounds, K = 10, equal
reading), only the reader changed. The search runs again, so the publications differ in part.
Each rule asks for a 95% interval of new minus old above zero (paired cluster bootstrap over
questions).

| Rule | Measure | Setup | Second reader | First reader | Difference (95% interval) |
|---|---|---|---|---|---|
| E1 | Correct genes named, of 68 | Single pass | 19 | 28 | −0.13 (−0.37 to +0.14) |
| E1 | Correct genes named, of 68 | Loop | 20 | 17 | +0.04 (−0.10 to +0.23) |
| E2 | Later negative publication on the refuting side, of 76 | Single pass | 10 | 14 | −0.05 (−0.16 to +0.05) |
| E2 | Later negative publication on the refuting side, of 76 | Loop | 11 | 13 | −0.03 (−0.13 to +0.06) |

What explains the numbers.
- E1, single pass: the 9 items are one search hit. The vincristine question holds 13 items
  from one publication (PMID 39500896). The first run retrieved it through a general query
  that the model writes before anything is read, and named 10 of the items; the second run's
  queries did not retrieve it. Without that question (55 items, not a view fixed in advance)
  the single pass names 19 against 18 and the loop 20 against 17.
- E1, loop: 5 of the 20 items are the irinotecan publication, which was inspected by hand
  before the reader was written. Without them the loop names 15 against 17.
- The reading step itself does what the reading benchmark measured (L5): the gene is in the
  ledger for 23 of 24 and 25 of 27 items whose gold publication was read.
- The answer step loses more than before. The ledger holds 8 (loop) and 9 (single pass) gold
  genes that the answer does not name, against 4 and 5; the answer takes the 10 most
  confident candidates and the ledgers now hold more candidates. With 15 candidates the answers
  would name 23 and 24 (descriptive; the first-reader runs would name 18 and 31).
- E2: the first reader's count includes 5 and 6 publications held on both sides of the gene;
  the second reader has none, and puts the publications with both directions on the
  supporting side (B8, L5). On the refuting side alone it has 11 and 10 against 8 and 8.
  This sign was expected and written into the plan before the test jobs started (11.9).
No defects in the runs: every answer is valid, equal reading holds in every question, and
every request of the search path passed on a retry (one gene-name look-up and one MeSH
look-up failed, no gold gene).
Limit: 68 and 76 items; the search was not held fixed, so the comparison mixes the reader with
the run-to-run variation of the search (O14).
Files: `docs/HOLDOUT_PLAN.md` 11.8 to 11.11; `results/holdout/v4_test/scores.md`,
`scores_new_vs_old.md`; `results/holdout/v4_update_test/scores.md`, `scores_new_vs_old.md`;
development checks in `results/holdout/v4_dev/` and `results/holdout/v4_update_dev/`.

**N13. The refined system is ahead of the earlier system and of PaperQA2 on unseen questions:
not supported; PaperQA2 with the date of the tables has the higher confirmed share** (new in
1.5; `docs/HOLDOUT_PLAN.md` 13.5, 13.7 and 13.8).
Design: the configuration was chosen on slices 2019 and 2022 and written down with its
commands before the first job on slice 2016 (plan 13.7, commit 334b074). The rules F1 to F4
were written before any run on the slice. One run counts. PaperQA2's fixed pipeline answered
from the publications that our run read (`eq`) and retrieved (`ret`), each with the plain
question and with the date of the tables in the question.

| System (slice 2016, 56 items) | Items named | Questions with an item | Genes beyond the old tables | Confirmed |
|---|---|---|---|---|
| Refined system (`disc`, frozen) | 10 | 9 of 19 | 79 | 39% |
| Earlier system (`iter`) | 9 | 4 of 19 | 87 | 25% |
| Model alone | 1 | 1 of 19 | 13 | 15% |
| PaperQA2 `eq`; `ret` | 3; 6 | 3; 6 | 37; 23 | 43%; 43% |
| PaperQA2 with the date, `eq`; `ret` | 6; 5 | 6; 5 | 29; 33 | 69%; 64% |

| Rule | Result | Reading |
|---|---|---|
| F1, against the earlier system | items +0.02 (-0.20 to +0.26); confirmed share +0.14 (-0.07 to +0.28) | not supported |
| F2, against PaperQA2 | items +0.12 (+0.05 to +0.29) on `eq` and +0.07 (-0.02 to +0.20) on `ret`; confirmed share -0.04 and -0.04, zero inside | not separated (the rule asks for both corpora) |
| F2, against PaperQA2 with the date | items +0.07 (-0.00 to +0.22) and +0.09 (-0.00 to +0.22); confirmed share -0.30 (-0.44 to -0.04) and -0.24 (-0.45 to +0.03) | items not separated; confirmed share behind |
| F3, equal list length | correct genes 6 against 3, 5 against 6, 6 against 6, 6 against 5; confirmed share +0.07, -0.07, -0.07, -0.07; every interval holds zero | level |
| F4, the model alone | 1 of 56 items | the items are not in the model's memory |

Reading: our list names more correct genes than PaperQA2 in every comparison and it names two
to three times as many genes; per listed gene the two are level. With the date of the tables
in its question, which our system has in its search and in its list, PaperQA2's list has the
higher confirmed share. So the record holds no advantage over PaperQA2 on unseen questions.
Against the earlier system the refined one finds the gold publication for 18 items against 6
and names an item in 9 questions against 4, and the item count is 10 against 9.
Where the items are lost: 36 of the 46 other items in the search (18 are one study), 2 found
and not read, 5 in the reading step, 3 not a candidate.
Limits: 19 questions; one question holds 19 of the 56 items (the plan said 13 before the run;
the count in the text was wrong and is marked there); the search of a run is a partly random
choice (A8); the 2016 copy of the clinical table is thinner than the real table of 2016 was
(plan 13.4); one model.
Files: `results/holdout/v7_2016/` (`scores.md`, `funnel.md`, `equal_list.md`); jobs 28857759,
28857760, 28935008.

*Correction in 1.6 to N13 (and to the confirmed shares of N4, N9, L6 and L7 against PaperQA2):*
the scorer counted our list and the PaperQA2 text in two gene spaces (B11). In one gene space
the unseen test gives 55% against 69% and 64% (tables space; differences +0.14 (-0.09 to
+0.26) and +0.09 (-0.12 to +0.27)) and 38% against 53% and 50% (open space; +0.14 (-0.12 to
+0.35), +0.12 (-0.13 to +0.41)). "Behind PaperQA2 with the date on confirmed share" is
withdrawn: no difference is separated. The item counts and rules F1, F3 and F4 are not
touched. This is an analysis after the test; the rules of plan 13.5 were written with the old
scorer. Files: `results/holdout/v7_2016/scores_same_space_tables.md`, `scores_same_space_open.md`.

**N14. A list of the genes that two independent readers both name is better than PaperQA2:
not supported** (new in 1.6; development data).
Genes that both our list and the PaperQA2 answer name are confirmed in 76% of cases (ours
alone 43%, PaperQA2 alone 18%). The list of these genes is not separated from PaperQA2 on any
slice (items 14, 23, 8 against 12, 24, 6), because it is nearly the answer of PaperQA2. The use
that stays is a label of confidence inside our list.
Files: `results/holdout/v8_agree_2016/`, `v8_agree_2019/`, `v8_agree_2022/`.

**N15. Our system names more gold items than PaperQA2 when both have equal conditions: not
supported on slice 2016** (new in 1.6; development data; `docs/EXPERIMENT_LOG.md` step 12).
Audit: PaperQA2 has no access that we do not have. Until this version it ran at its default
budget: 10 text chunks of 5,000 characters and 5 sources per question (17 to 35 seconds),
against our 36 publications, 224 reading calls and about 16 minutes; and it did not know the
old tables. Its corpus held the gold publication for 41 to 46 of the 56 items and its ten
chunks for 6 to 8.

| System (slice 2016, publications of the run with the wide lane) | Items of 56 | Genes, tables space | Confirmed |
|---|---|---|---|
| Ours | 14 | 84 | 56% |
| PaperQA2 `ret`, date, default budget | 9 | 60 | 67% |
| PaperQA2 `ret`, genes of the old tables in the question, default budget | 7 | 50 | 70% |
| PaperQA2 `ret`, date, balanced budget (110 chunks, 36 sources) | 11 | 45 | 76% |
| PaperQA2 `ret`, genes of the old tables, balanced budget | 16 | 77 | 58% |
| PaperQA2 `eq`, genes of the old tables, balanced budget | 9 | 56 | 57% |

Item recall, PaperQA2 `ret` with both changes minus ours: +0.04 (-0.17 to +0.27); confirmed
share +0.02 (-0.14 to +0.20). Under equal conditions the two systems are level on both
measures. Every earlier "more gold items than PaperQA2" (N9, L6, L7, N13, and slice 2019 in
this version: 24 against 11 to 14) was measured against the default budget.
Limits: one slice; the balanced run on slice 2019 (job 29062625) and any run on slice 2022 are
not done; `eq` holds only the publications that our reader kept.
Files: `results/holdout/v9_wide_2016/scores_balanced.md`, `equal_list_balanced.md`,
`scores_same_space_*.md`; jobs 29019172, 29031394, 29031395.

## 5. Open points and candidates for the next version

**O1. The hold-out work is committed locally and not pushed** (status changed in 1.5; the
list below is the record of what was uncommitted up to version 1.4). Commits of 2026-11-27
and 2026-11-28 on the branch `main` of the working copy: `d929505` (everything up to version
1.4), `6cde2e6`, `9615248`, `14bf5a3`, `e51f2ab`, `334b074` (section 13 up to the frozen
configuration), and the commit that holds this file. Nothing is pushed to the remote; a push
needs the user's word. A copy of the run folders is in the project space
(`~/projects/def-ester/kashi77/AMG-RAG_holdout_results_<date>.tar.gz`, made before the runs of
section 13). Scratch has no backup. Uncommitted on
2026-11-21: changes to `AMG-with-KG.py`, `evidence_ledger.py`, `run_bench_alliance.bash`,
`run_extbase_alliance.bash`, `extbase/build_pubmed_corpus.py`,
`extbase/run_paperqa_baseline.py`, `run_genmedgpt.py`, `mesh_terms.py`, `gene_symbols.py`,
`CLAUDE.md`, `.gitignore`, the two caches; new files `make_temporal_holdout.py`,
`make_update_holdout.py`, `pmid_dates.py`, `make_read_budget.py`, `eval_temporal_holdout.py`,
`eval_budget_use.py`, `eval_ledger_ranking.py`, `eval_stance_agreement.py`,
`eval_update_holdout.py`, `extbase/build_equal_corpus.py`, `tests/test_holdout_v2.py`,
`docs/HOLDOUT_PLAN.md`, `docs/ACHIEVEMENTS_v1.0.md`, this file, `dataset/ADR_DataSet_2019/`,
`dataset/ADR_DataSet_2022/`, `dataset/ADR_DataSet_2019_update/`,
`dataset/ADR_DataSet_2022_update/`, `dataset/pmid_dates.json`, `results/holdout/`.
Added on 2026-11-21 (version 1.2): `make_reading_bench.py`, `run_reading_bench.py`,
`eval_reading_bench.py`, `eval_reading_loss.py`, `refresh_fulltext_tables.py`,
`tests/test_reader_v2.py`, `dataset/reading_bench/`, `docs/ACHIEVEMENTS_v1.1.md`, this file;
further changes to `AMG-with-KG.py`, `run_bench_alliance.bash`,
`extbase/build_equal_corpus.py`, `CLAUDE.md`, `docs/HOLDOUT_PLAN.md` (section 11).
Added from 2026-11-22 to 2026-11-24 (version 1.3): `eval_update_holdout.py` (three cases,
`--by-source`), `docs/HOLDOUT_PLAN.md` (11.8 to 11.12), `results/holdout/README.md`, the run
folders `results/holdout/v4_dev/`, `v4_update_dev/`, `v4_test/`, `v4_update_test/`,
`results/holdout/stance_agreement_v4.md`, `stance_agreement_v4_update.md`,
`docs/ACHIEVEMENTS_v1.2.md`, this file. The PaperQA2 corpora of rule E5 are outside the
repository (`/scratch/kashi77/ext_baselines/holdout_equal/v4_test_{single,iter}_{eq,ret}`).
Added on 2026-11-26 (version 1.4): `candidate_rule.py`, `replay_answer_step.py`,
`judge_outcome_match.py`, `score_answer_step.bash`, `tests/test_candidate_rule.py`; changes to
`AMG-with-KG.py`, `run_genmedgpt.py`, `run_bench_alliance.bash`, `eval_temporal_holdout.py`,
`eval_ledger_ranking.py`, `CLAUDE.md`, `docs/HOLDOUT_PLAN.md` (section 12),
`results/holdout/README.md`; the folders `results/holdout/v5_answer_dev/`, `v5_answer_test/`,
`v5_answer_dev_model/`, `v5_answer_test_model/`, `v5_outcome_match/`;
`docs/ACHIEVEMENTS_v1.3.md`, this file.

**O2. `results/benchmarks.md` and the paper do not yet carry the hold-out results.** The
benchmark file also keeps readings that the audit of 2026-11-16 corrected (L1 limit, A3 limit,
N6); its numbers are right.

**O3. Masked recovery at equal reading** (control for L1): one small GPU job, not run.

Candidates of version 1.0 that now have a result: O4 → L2, O5 → N8, O7 → N9, O8 → N10.
Candidate of version 1.2 that now has a result: O11 → N12 and L5 (rules E1, E2, E4), with
rule E3 in N1 and N10 and rule E5 in N9.
Candidate of version 1.1 that now has a result: O10 → L6 (rules E6a to E6d), with evidence in
L2, N4 and N9.
Candidates of versions 1.3 and 1.4 that now have a result (version 1.5): O14 → A8 (the
variation between runs is measured, and its first source is the search); O16 → L7 (the date
condition, with the leading-finding condition); O6 in part → N13 and L7 (unseen questions of
the same type, slice 2016; the enlarged benchmark with efficacy and metabolism questions is
not built); O15 is closed without a run (the answer text adds 13 of 73 named genes on the
development slice and no correct one; the loss was in the search); O17 → B10 in part (the
judge sees the abstract; a variant result is germline evidence).

Candidates that stay open. The numbers are exploratory counts; no rule is written for them
yet, and none is a result.

| ID | Candidate | Test | Exploratory count |
|---|---|---|---|
| O6 | Enlarged benchmark (set aside by the user on 2026-11-20) | Add efficacy and metabolism questions; the new questions are an unseen test set for any design change | Cut-off 2022, estimate with the builder's main filters: toxicity 68 + efficacy about 49 + metabolism about 56 + dosage about 9 items. Added in 1.4: these questions are also the clean test that L6 needs, because the test questions were used in its design Added in 1.5: unseen questions of the toxicity type were made from a third slice (2016, gold of 2017 to 2019) and used for N13. The three gold windows of the ClinPGx download are now used; see O19 |
| O9 | Precision beyond ClinPGx | Manual check of about 50 unconfirmed genes against their cited papers ("unconfirmed" is not "wrong") | not measured |
| O12 | The losses that stay in the second reading step (new in 1.2) | (a) one direction for a gene whose text parts disagree, or whose alleles differ (HLA); (b) negative findings, 35% recorded; (c) gene aliases and variants named without the gene | Test reading set: other direction 73 of 882; negative as refuted 85 of 245; majority rules over text parts were tried on the development set and gave no gain. Added in 1.3: a rule "own results in both directions = listed on both sides" was computed on the development data and not adopted (reading measure 63% → 49%; it gives back the hedge of the first reader). In the update runs the second reader records 12% to 18% of the negative findings as supported |
| O13 | A reading step that records the direction per drug and outcome (new in 1.3; named in `docs/HOLDOUT_PLAN.md` 11.9; not started, needs the user's decision) | A finding keyed by gene, variant, drug and outcome, and a ledger that uses the drug and the outcome of the question. It needs its own development cycle and would be a third use of the test questions, or new questions (O6) | 34 of the 76 update items are publications with both directions for the gene (B8); the ones that were read as full text (four items in the first-reader runs, a fifth in the new single pass) are all on the supporting side with the second reader. A second, smaller need: background and method text marked as an own result (the azathioprine case of L5) |
| O14 | The run-to-run variation of the search is not measured (new in 1.3) | (a) Repeat a setup with the same settings and report the spread of the main measure; (b) compare readers on a frozen retrieval: hand the publications that an earlier run read to the other reader and rebuild ledger and answer, so that the search cannot differ | One publication retrieved or not moves the single pass by 10 of 68 items (N12); two reads of the development reading set with the same reader differ by 6 of 351 points. Added in 1.4: for the answer step the comparison on a frozen retrieval exists (`replay_answer_step.py`, B9); for the reader it is still open Added in 1.5: measured (A8). Part (b) for the reader stays open |
| O15 | The text of the answer from the question-matched ledger (new in 1.4) | The rule of L6 changes the list and not the text of the model. A pipeline run with the rule on, in which the answer prompt gets the filtered ledger; or a run mode that loads the stored reading records of a run, which would also give the reader comparison of O14 | Development replays: the stored text names 17 to 25 genes beyond the old tables per run, 24% to 56% of them confirmed; an exploration that left the text out (word match, before the very-low filter) gave confirmed shares of 48%, 34%, 48% and 46% Added in 1.5: closed. Sources of the named genes beyond the old tables on slice 2019 with the refined list: list 60 (48 confirmed, 19 correct), `risk_genes` field 2 (0 confirmed), text only 11 (7 confirmed, 0 correct; 9 of them are rs numbers that the scorer counts as names) |
| O16 | A filter on publications after the date of the tables (new in 1.4; needs the user's decision) | Keep a listed gene only when an on-question publication is later than the tables. It uses the date of the tables, which PaperQA2 does not get, so it changes what the comparison means | Development replays with the model match: the listed genes without such a publication hold 0 gold items of 10, 22, 6 and 5 and 2 confirmed genes in total; the filter would raise the confirmed share by 3 to 8 points without a loss Added in 1.5: made and tested (L7, N13). With the date in its question PaperQA2 gains more from the date than our list does |
| O17 | What the answer still loses from the ledger (new in 1.4) | (a) the outcome judgement sees the endpoint (cut at 60 characters) and the title only; (b) a gene with one review or one protein-marker study is not a candidate of the ledger. Both need unseen questions (O6) | Test replays with the model match, loop and single pass: of 28 gold items in the ledger 18 and 22 are named; dropped candidates 7 and 4 (dexmedetomidine 5 and 4, one judgement error, one intended drop); not candidates 4 and 2 Added in 1.5: (a) the judge `model2` sees the abstract (B10); (b) a variant result is germline evidence (`AMG_FINDING_KIND`, B10; one correct gene more on slice 2022 in a simulation). Losses that stay on slice 2022: 8 in the reading step, 2 at the judge |
| O18 | A search that is stable from call to call (new in 1.5; **done in 1.6: B11, L8**) | Take every hit of a lane query (up to about 100) and order the hits locally (for instance by a judgement on title and abstract), so that the same question reads the same publications in every run; then a development run and new gold (O19) | A8: two runs share 66% of the publications read. A deeper lane query holds more gold publications (a probe of the first 100 hits against the first 30: 8 more items on slice 2019 and on 25 questions of slice 2022), and on slice 2016 the search loses 36 of 56 items. It changes what both our system and PaperQA2 get, so it does not answer N13 by itself |
| O19 | New gold for a further test (new in 1.5; needs the user's decision) | The three gold windows of the download of 2026-07-05 are used (2017 to 2019, 2020 to 2022, 2023 on). A new download of the ClinPGx tables gives the associations that were curated after that day: a prospective test of a frozen system. The enlarged benchmark of O6 (efficacy, metabolism) is the second source | not measured: the number of new toxicity associations since 2026-07-05 is not known |
| O20 | A judge for the genes that the tables do not confirm (new in 1.6) | For every listed gene without a row in today's tables: does the cited publication report an association of this gene with this drug and this outcome? Gives the true share for both systems; a model other than the reader, or a manual sample | L9, N15: "confirmed" is a lower bound for both systems |
| O21 | Equal conditions on the other slices and the first setup (new in 1.6) | The balanced PaperQA2 run on slice 2019 (job 29062625, in the queue) and on slice 2022; the wide lane on slice 2022 (jobs 29015118, 29063220); a re-score of the earlier hold-out runs and of PGxQA with `--same-space` (`eval_pgxqa.gene_set` has the same form of defect) | N15 rests on one slice |
| O22 | A claim needs new gold (new in 1.6; with O19; the user's decision) | All three slices are development data. A new download of the ClinPGx tables gives associations curated after 2026-07-05: freeze the system and the PaperQA2 settings (budget, known genes, gene space) before the run | N13, N15 |

Design changes that the results suggest: general queries in every round of the loop (N1), not
made. The reading prompt that lists every gene with its direction (N5, N10) is made and tested
on the reading step alone (B7, L4) and in the pipeline (N12, L5). It stays an option behind
switches (`H2_READER=v2`); the default reading step of the system is unchanged. Made in
version 1.4, also as an option behind switches: the candidate list matched to the question
(L6; `AMG_CANDIDATE_RULE=question`, `AMG_OUTCOME_MATCH=model`); the default answer step is
unchanged and no pipeline run has used the rule. Suggested and not made: the direction per
drug and outcome (O13), the answer text from the filtered ledger (O15), a comparison of
readers on a frozen retrieval (O14).
Made in version 1.5, as options behind switches (B10): the search lane, the judge with the
abstract, the three list conditions, the limit on the lane's reading places, title-only
reading, the evidence kind of a finding. Pipeline runs have used them (run condition `disc`);
the default system is unchanged. Suggested and not made: a search that is stable from call to
call (O18).

## 6. Where things are

| Experiment | Write-up | Result files | Jobs |
|---|---|---|---|
| PGxCorpus, masked recovery, PGxQA, ablation ladder, published systems | `results/benchmarks.md`, tables in `results/benchmarks_tables.md` | `results/*.jsonl` | 24877700–24877704, 25095263–25095266, 25117310, 24996039, 24996040, 25025246, 25056033, 25056034, 25074448, 25095259–25095262 |
| Temporal hold-out, first design | `results/holdout/v1_2026-11-17/scores.md` | `results/holdout/v1_2026-11-17/` | 27685738, 27685739 |
| Temporal hold-out, second design, plan and frozen settings | `docs/HOLDOUT_PLAN.md` | – | – |
| Second design, speed test (not a result) | – | `results/holdout/v2_speedtest/` | 28082524 |
| Second design, development slice | `results/holdout/v2_dev/scores.md` | `results/holdout/v2_dev/` | 28088782, 28092603 |
| Second design, test slice | `results/holdout/v2_test/scores.md`, `scores_ref_single.md` | `results/holdout/v2_test/` | 28109777, 28109778, 28109779 |
| PaperQA2 fixed on the test slice | same `scores.md` | `results/holdout/v2_test/paperqa_fixed.jsonl`; corpus under `/scratch/kashi77/ext_baselines/holdout/` | 28146842 |
| Third set of analyses: rules and results | `docs/HOLDOUT_PLAN.md` section 10; `results/holdout/README.md`, section "Third set of analyses" | – | – |
| Ledger ranking, iteration as verification (L2, N8) | `results/holdout/v2_test/ledger_ranking.md`, `results/holdout/v2_dev/ledger_ranking.md` | the second-design run folders | – |
| Reading direction against ClinPGx (L3, N5) | `results/holdout/stance_agreement_v2.md`, `results/holdout/stance_agreement_v3_update.md` | the second-design and the update run folders | – |
| PaperQA2 at equal publications (N9) | `results/holdout/v2_test/scores_equal_pubs.md`, `results/holdout/v2_dev/scores_equal_pubs.md`, `results/holdout/equal_list_equal_pubs.md` | `paperqa_{eq,ret}_{single,iter}.jsonl` in `results/holdout/v2_test/` and `v2_dev/`; corpora under `/scratch/kashi77/ext_baselines/holdout_equal/` | 28193971, 28195207 |
| Update questions (N10) | `results/holdout/update_scores.md` | `results/holdout/v3_update_test/`, `results/holdout/v3_update_dev/`; task files in `dataset/ADR_DataSet_2022_update/` and `dataset/ADR_DataSet_2019_update/` | 28195223, 28195225, 28195226 |

| Reading benchmark: rules, development result, test result (B7, L4, N5, N11) | `docs/HOLDOUT_PLAN.md` section 11; `results/holdout/reading_bench/{dev,dev_r2,test}/scores.md`, `loss.md`; `results/holdout/reading_bench/reading_loss_dev_runs.md` | `results/holdout/reading_bench/`; pairs in `dataset/reading_bench/` | 28327075, 28334684, 28334685 |
| End-to-end runs with the second reading step, development checks (no rule) | `docs/HOLDOUT_PLAN.md` 11.8 and 11.9; `scores.md`, `scores_new_vs_old.md` in the folders | `results/holdout/v4_dev/`, `results/holdout/v4_update_dev/` | 28335948, 28335949, 28335961 |
| Test questions with the second reading step: rules E1, E3, E4 (N12, L5, N1, L2) | `docs/HOLDOUT_PLAN.md` 11.10; `results/holdout/v4_test/scores.md`, `scores_new_vs_old.md`, `ledger_ranking.md`; `results/holdout/stance_agreement_v4.md` | `results/holdout/v4_test/` | 28365901, 28365902 |
| Update questions with the second reading step: rules E2, E3 (N12, L5, N10, B8) | `docs/HOLDOUT_PLAN.md` 11.11; `results/holdout/v4_update_test/scores.md`, `scores_new_vs_old.md`; `results/holdout/stance_agreement_v4_update.md` | `results/holdout/v4_update_test/` (the scores hold both cut-offs) | 28365904, 28365905 |
| PaperQA2 on the publications of the runs with the second reading step: rule E5 (N9) | `docs/HOLDOUT_PLAN.md` 11.12; `results/holdout/v4_test/scores_equal_pubs.md`, `equal_list_equal_pubs.md` | `paperqa_{eq,ret}_{single,iter}.jsonl` in `results/holdout/v4_test/`; corpora under `/scratch/kashi77/ext_baselines/holdout_equal/v4_test_*` | 28667436 |
| Answer step, candidate list matched to the question: rules E6a to E6d (L6, B9, N9) | `docs/HOLDOUT_PLAN.md` section 12; `scores.md` and `equal_list.md` in the folders | `results/holdout/v5_answer_dev/`, `v5_answer_test/`, `v5_answer_dev_model/`, `v5_answer_test_model/`, `v5_outcome_match/` | 28771892 and 28777659 (no result), 28783593 |
| Where the items are lost, search probe (no GPU) | `docs/HOLDOUT_PLAN.md` 13.1 and 13.2; `docs/EXPERIMENT_LOG.md` step 8 | – | – |
| Search lane and refined list, development runs (B10, L7, A8) | `docs/HOLDOUT_PLAN.md` 13.3 and 13.6; `docs/EXPERIMENT_LOG.md` step 9; `scores.md`, `funnel.md`, `equal_list.md` in the folders | `results/holdout/v6_smoke/`, `v6_dev/`, `v6_test/`, `v6b_dev/`, `v6b_test/`; PaperQA2 corpora `/scratch/kashi77/ext_baselines/holdout_equal/v6_{dev,test}_disc_{eq,ret}` | 28816966, 28818418, 28818420, 28818421, 28841758, 28843100, 28850125, 28847477, 28850135 |
| Unseen test on slice 2016: rules F1 to F4 (N13, L7, A7) | `docs/HOLDOUT_PLAN.md` 13.4, 13.5, 13.7 and 13.8; `docs/EXPERIMENT_LOG.md` step 10; `results/holdout/v7_2016/scores.md`, `funnel.md`, `equal_list.md` | `results/holdout/v7_2016/`; task files in `dataset/ADR_DataSet_2016/`; PaperQA2 corpora `v7_2016_disc_{eq,ret}` | 28857759, 28857760, 28935008 |
| After the unseen test: literature search, levels of agreement, wide lane (B11, L8, N14) | `docs/IDEAS_FROM_LITERATURE.md`; `docs/EXPERIMENT_LOG.md` step 11; `scores.md`, `funnel.md`, `equal_list.md` in the folders | `results/holdout/v8_agree_{2016,2019,2022}/`, `v9_wide_2016/`, `v9_wide_2019/`; `tools/step11_offline/` | 29015116, 29015117, 29015127, 29019172, 29027210; in the queue: 29015118, 29063220 |
| Access audit of the PaperQA2 comparison, balanced budget (N15) | `docs/EXPERIMENT_LOG.md` step 12; `results/holdout/v9_wide_2016/scores_balanced.md`, `equal_list_balanced.md` | `paperqa_*_known*.jsonl`, `paperqa_*_k110.jsonl` in `v9_wide_2016/`; `tools/step12_audit/` | 29031394, 29031395; in the queue: 29062625 |
| One gene space, the whole list of the ledger (B11, L9, correction of N13) | `docs/EXPERIMENT_LOG.md` step 13; `scores_same_space_tables.md`, `scores_same_space_open.md`, `full_list.md` in `v9_wide_2016/`, `v9_wide_2019/`, `v7_2016/` | `full_list.jsonl`, `disc_plain_all.jsonl` in the folders | – (no GPU) |
| State of the whole project and move to another cluster | `docs/PROJECT_STATE.md` | transfer archive `~/projects/def-ester/kashi77/AMG-RAG_transfer_20261129.tar.gz` | – |

`results/holdout/README.md` is the index of the hold-out run folders and gives the commands
that repeat and score each run.

## 7. Claims for the paper after 2026-11-29

The user decided on 2026-11-21 that the paper does not have to stand on the first claim
(search and iteration improve the answer), on 2026-11-26 that the step from the ledger to the
answer is repaired first, and on 2026-11-27 that the refinement goes on to a test on unseen
questions. After that test the user said "it is not working" and that what had been named
was "not worth" (read here as: not worth a paper as it stood), asked for new ideas and a
literature search, and on 2026-11-29 asked for a second check of the comparison with PaperQA2
and for an evaluation of the whole list. The record now supports these statements:

1. A temporal hold-out in three slices and an update benchmark, with rules written before the
   runs and one slice kept unseen until the configuration was frozen (B2, B4, B6, B10, A7).
   No unseen gold is left (O22).
2. Search with structured reading finds later-curated genes that the old graph, the model
   alone and plain RAG do not find (A5, A6, A7), on every slice.
3. The evidence ledger separates the new genes that ClinPGx confirms later (L2), and the
   conditions of the list raise the confirmed share with no loss of correct genes, also on
   unseen questions (L6, L7). The first five genes of our order hold most of the gold items
   that the whole ledger holds (L9).
4. A measured account of where a reading system loses curated findings (N5, L4, L5), and of
   the search as the first loss, with a fix that needs no model: the full hit list of a query
   in a fixed local order (A8, L8).
5. Method facts for such comparisons, each found by a defect in our own record: the relevance
   order of PubMed is not stable (A8); a baseline at its default budget is not an equal
   comparison (N15); a scorer must count both systems in one gene space (B11).

What the paper cannot claim: an advantage over PaperQA2's fixed pipeline (N4, N9, N13, N14,
N15). Under equal conditions (reading budget, genes of the old tables, gene space) the two
systems are level on slice 2016 on gold items (14 against 16) and on confirmed share (56%
against 58%), and PaperQA2 needs about 100 seconds per question where ours needs 16 minutes.
Withdrawn in this version: "PaperQA2 is the more exact system" (it came from the two gene
spaces). Also not: that the refined system names more items than the earlier one on unseen
questions (N13); that the second reading step improves the final answer (N12); that iteration
helps, in any of five tests (N1, N8, N10); that levels of agreement beat PaperQA2 (N14).

What limits every comparison in this record: 45 to 76 items per test, with one question that
holds 11 to 19 of them; all three slices seen; one model; "confirmed" as a lower bound (O9,
O20). Open: the judge for unconfirmed genes (O20), equal conditions on the other slices and
the first setup (O21), new gold (O19, O22), the direction per drug and outcome (O13).
