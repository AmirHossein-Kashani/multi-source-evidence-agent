# Achievements of the project, version 1.0

| | |
|---|---|
| Version | 1.0 |
| Date | 2026-11-20 |
| Covers | every experiment up to the second temporal hold-out design and its PaperQA2 comparison |
| Code state | commit `2909dfe` plus uncommitted changes (entry O1); the exact code of each hold-out job is saved in `results/holdout/<run>/code_state_<job>/` |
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
Files: `results/holdout/v2_test/scores.md`.

**A7. The temporal hold-out separates systems and is not answered from model memory.**
Evidence: test slice. The model alone names 0 of 68, and none of the 29 genes it proposes
beyond the old tables is in the 2026 tables. The systems spread from 0 (tables, model) over 3
(plain RAG) to 17–28 (reading).
Limit: 33 questions; one question (vincristine, one paper) holds 13 of the 68 items.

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
Files: `docs/HOLDOUT_PLAN.md` section 9, `results/holdout/v2_dev/`, `results/holdout/v2_test/`.

**N2. A search lane for publications after the date of the tables helps: not supported.**
Evidence: test slice, loop with the lane 17, without it 18; difference +0.01 (−0.08 to +0.11).

**N3. The literature layers improve answers to questions the tables already cover: not
supported.**
Evidence: PGxQA ablation ladder. Tables only 0.80 / 0.59 (drug→genes / gene→drugs F1), plain
RAG 0.79 / 0.60, pipeline without the loop 0.75 / 0.54, full system 0.70 / 0.58. Every paired
difference is within noise (p ≥ 0.13) and the direction is down.
Files: `results/benchmarks.md` section 3.

**N4. The system is better than PaperQA2's fixed pipeline: not shown.**
Evidence, PGxQA lists: drug→genes +0.11 (p = 0.27), gene→drugs +0.04 (p = 0.70); on the
refusal-set drugs PaperQA2 is ahead (0.68 against 0.59, within noise).
Evidence, hold-out test slice: PaperQA2 names 19 of 68; difference to the loop +0.03 (−0.20 to
+0.25), to the single pass −0.13 (−0.39 to +0.20). It proposes 38 genes beyond the old tables
and 58% are confirmed; our lists hold 100 to 142 genes with 29% to 32% confirmed.
Limit of that comparison: retrieval was unequal in favour of PaperQA2. Its corpus was prepared
from the drug and the reaction of every test question and holds the correct paper for 64 of
the 68 items; our single pass retrieved it for 40 and our loop for 24.
What does hold against PaperQA2 fixed: fewer false refusals under PGxQA's rule (A3) and the
table comparison (A4).
Files: `results/benchmarks.md` sections 4 and 5, `results/holdout/v2_test/scores.md`.

**N5. The reading step keeps every gene of a publication it reads: not true.**
Evidence: irinotecan and neutropenia (5 items). All three reading setups read the correct
abstract (PMID 38344867), which lists seven genes. The reading step kept UGT1A1 and DPYD, the
two that the old tables hold; PaperQA2 named the five new ones from the same abstract. Items
with the correct paper read and the gene absent from the ledger: 6 (loop), 7 (single pass).

**N6. The system rejects invented premises: not supported.**
Evidence: PGxQA, three invented names. Two are refused, the same as the model alone; the
invented drug "vitanolix" in the panel question is answered by every system.

**N7. The disagreement cards reduce "insufficient evidence" verdicts: not supported.**
Evidence: development run of the loop, rate 83% → 86% (`results/phase15_vs_phase13.md`).

## 5. Open points and candidates for the next version

**O1. Nothing of the hold-out work is committed.** Scratch has no backup. Uncommitted on
2026-11-20: changes to `AMG-with-KG.py`, `run_bench_alliance.bash`, `run_extbase_alliance.bash`,
`extbase/build_pubmed_corpus.py`, `run_genmedgpt.py`, `mesh_terms.py`, `gene_symbols.py`,
`CLAUDE.md`, `.gitignore`, the two caches; new files `make_temporal_holdout.py`,
`pmid_dates.py`, `make_read_budget.py`, `eval_temporal_holdout.py`, `eval_budget_use.py`,
`tests/test_holdout_v2.py`, `docs/HOLDOUT_PLAN.md`, this file, `dataset/ADR_DataSet_2019/`,
`dataset/ADR_DataSet_2022/`, `dataset/pmid_dates.json`, `results/holdout/`.

**O2. `results/benchmarks.md` and the paper do not yet carry the hold-out results.** The
benchmark file also keeps readings that the audit of 2026-11-16 corrected (L1 limit, A3 limit,
N6); its numbers are right.

**O3. Masked recovery at equal reading** (control for L1): one small GPU job, not run.

Candidates for a new contribution. The numbers below are exploratory counts on the development
slice and on the ClinPGx tables; no rule is written for them yet, and none is a result.

| ID | Candidate | Test | Exploratory count |
|---|---|---|---|
| O4 | The ledger ranks new genes | Are ledger candidates confirmed later more often than the other genes the ledger read about? Compare with PaperQA2 at equal list length. | Development slice, loop: candidates 41 of 112 confirmed (37%), other ledger genes 13 of 370 (4%); single pass 50 of 126 (40%) against 19 of 390 (5%); genes with one supporting paper 16% and 21% |
| O5 | Iteration as verification | Does the loop put confirmed genes higher in the list than the single pass? | Development slice, three most confident new genes per question: loop 17 of 66 confirmed, single pass 11 of 65 |
| O6 | Enlarged benchmark | Add efficacy and metabolism questions; the new questions are an unseen test set for any design change | Cut-off 2022, new gene–drug pairs before the filters: toxicity 351 (68 items today), efficacy about 290, metabolism about 240 |
| O7 | Reading at equal papers | PaperQA2 on only the publications our run read for each question | not measured |
| O8 | New contradicting evidence | Does the system find later papers that report no association for a pair the old tables call associated? Tests the disagreement cards. | About 50 such pairs after 2022 (26 toxicity, about 23 efficacy) |
| O9 | Precision beyond ClinPGx | Manual check of about 50 unconfirmed genes against their cited papers ("unconfirmed" is not "wrong") | not measured |

Design changes that N1 and N5 suggest, not made: general queries in every round of the loop;
a reading prompt that must list every gene of a publication. Both need tuning on the
development slice, and a further run on the same test questions must be declared as a second
use of the test slice.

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

`results/holdout/README.md` is the index of the hold-out run folders and gives the commands
that repeat and score each run.
