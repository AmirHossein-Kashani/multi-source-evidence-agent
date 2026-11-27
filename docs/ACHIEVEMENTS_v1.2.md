# Achievements of the project, version 1.2

| | |
|---|---|
| Version | 1.2 |
| Date | 2026-11-21 |
| Covers | every experiment up to the reading benchmark of 2026-11-21: where the reading step loses curated findings, and a second reading step tested on it. The end-to-end runs with the second reading step are in the queue and are not in this version |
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
| 1.1 | 2026-11-21 | Results for four candidates of version 1.0: O4 → L2, O5 → N8, O7 → N9, O8 → N10. New entries B6 and L3. Evidence added to N4 (comparison at equal publications; the prepared PaperQA2 corpus held abstracts only) and to N5 (negative findings). O1 lists the new files; new candidate O10. No A, L or N entry of version 1.0 changed its status and the design of the system did not change, so the minor number rises. |
| 1.1, corrected | 2026-11-21 | Error in N5 corrected: the methotrexate case (PMID 34346513) was described as a loss of the reading call; the publication has no open full text and its abstract names 2 of the 14 genes. No number changed. |
| 1.2 | 2026-11-21 | New entries B7 (reading benchmark, second reading step), L4 (the second reading step records more curated findings; rule T1 supported on the test reading set), N11 (reading the tables of an article: no gain), O11 and O12. Evidence added to N5 (where the findings are lost). O1 lists the new files. Section 7 states the claims after the user's decision of 2026-11-21: the paper no longer claims that iteration improves the answer. The second reading step is an option behind switches and no earlier entry changed its status, so the minor number rises; version 2.0 follows if the end-to-end rules (O11) make it the reading step of the system. |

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
Files: `results/holdout/v2_test/ledger_ranking.md`, `results/holdout/v2_dev/ledger_ranking.md`.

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

Limits: no rule was written for this analysis, and the comparison with the "always
associated" reader is not a paired test. The agreement covers only what the reading step
extracts: it lists the gene for 62% to 75% of the data points, and it records as refuted only
25% to 55% of the negative findings that ClinPGx curated (N5).
Files: `results/holdout/stance_agreement_v2.md`, `results/holdout/stance_agreement_v3_update.md`.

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
Files: `results/holdout/reading_bench/test/scores.md`, `loss.md`, `scores_not_inspected.md`;
`results/holdout/reading_bench/dev/`, `dev_r2/`.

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
Added in 1.1: that corpus holds abstracts only, while our runs read the PMC full text where it
exists, so in this respect the comparison was against PaperQA2. On per-question indexes of
our publications, which hold those full texts, PaperQA2 names 33 to 37 of 68 (N9). Of the 20
items it gains over its prepared-corpus run, 19 have their correct paper as full text
(vincristine 12, dexmedetomidine 5). At equal publications the count of correct genes is not
separated and PaperQA2's list is more precise (N9).
What does hold against PaperQA2 fixed: fewer false refusals under PGxQA's rule (A3) and the
table comparison (A4).
Files: `results/benchmarks.md` sections 4 and 5, `results/holdout/v2_test/scores.md`.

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
Files: `results/holdout/v2_test/ledger_ranking.md`.

**N9. Our reading step finds more correct genes than PaperQA2's from the same publications:
not shown; PaperQA2's answers are more precise** (new in 1.1; candidate O7 of version 1.0).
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
Files: `results/holdout/v2_test/scores_equal_pubs.md`, `results/holdout/v2_dev/scores_equal_pubs.md`,
`results/holdout/equal_list_equal_pubs.md`.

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
Files: `results/holdout/update_scores.md`, `results/holdout/v3_update_test/`,
`results/holdout/v3_update_dev/`.

## 5. Open points and candidates for the next version

**O1. Nothing of the hold-out work is committed.** Scratch has no backup. Uncommitted on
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

**O2. `results/benchmarks.md` and the paper do not yet carry the hold-out results.** The
benchmark file also keeps readings that the audit of 2026-11-16 corrected (L1 limit, A3 limit,
N6); its numbers are right.

**O3. Masked recovery at equal reading** (control for L1): one small GPU job, not run.

Candidates of version 1.0 that now have a result: O4 → L2, O5 → N8, O7 → N9, O8 → N10.

Candidates that stay open. The numbers are exploratory counts; no rule is written for them
yet, and none is a result.

| ID | Candidate | Test | Exploratory count |
|---|---|---|---|
| O6 | Enlarged benchmark (set aside by the user on 2026-11-20) | Add efficacy and metabolism questions; the new questions are an unseen test set for any design change | Cut-off 2022, estimate with the builder's main filters: toxicity 68 + efficacy about 49 + metabolism about 56 + dosage about 9 items |
| O9 | Precision beyond ClinPGx | Manual check of about 50 unconfirmed genes against their cited papers ("unconfirmed" is not "wrong") | not measured |
| O10 | A shorter and more precise answer list (new in 1.1) | Can a ranking rule tuned on the development slice bring the confirmed share of the named genes near that of PaperQA2 without a loss of correct genes? | Test slice, same publications: our answers name 6.4 to 7.9 genes per question with 29% to 32% of the new ones confirmed; PaperQA2 names 3.4 to 3.9 with 53% to 87%. Our list cut by confidence to PaperQA2's length holds 24 confirmed of 45 against 39 of 45, so a cut by the present confidence is not enough |
| O11 | End-to-end runs with the second reading step (new in 1.2; rules E1 to E5 of `docs/HOLDOUT_PLAN.md` 11.4, written before the runs) | Loop and single pass again on the four question sets with `H2_READER=v2` and the frozen settings. E1: correct genes named of 68 against the first runs (single pass 28, loop 17). E2: later negative publication on the refuting side, of 76 (14 and 13). E3: iteration at equal reading, fifth test. E5: PaperQA2 on the same publications with the table text. A second use of the test questions, declared | Jobs 28335948, 28335949 (development), 28335961, 28335962 (development update), 28365901 to 28365903 (test), 28365904, 28365905 (test update) are in the queue; folders `results/holdout/v4_<set>/` |
| O12 | The losses that stay in the second reading step (new in 1.2) | (a) one direction for a gene whose text parts disagree, or whose alleles differ (HLA); (b) negative findings, 35% recorded; (c) gene aliases and variants named without the gene | Test reading set: other direction 73 of 882; negative as refuted 85 of 245; majority rules over text parts were tried on the development set and gave no gain |

Design changes that the results suggest: general queries in every round of the loop (N1), not
made. The reading prompt that lists every gene with its direction (N5, N10) is made and tested
on the reading step alone (B7, L4); its effect on the answers is O11.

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

`results/holdout/README.md` is the index of the hold-out run folders and gives the commands
that repeat and score each run.

## 7. Claims for the paper after 2026-11-21

The user decided on 2026-11-21 that the paper does not have to stand on the first claim
(search and iteration improve the answer). The record supports these statements:

1. A temporal hold-out and an update benchmark with rules written before the runs (B2, B4,
   B6, A7).
2. Search with structured reading finds later-curated genes that the old graph, the model
   alone and plain RAG do not find (A5, A6).
3. The evidence ledger separates the new genes that ClinPGx confirms later (L2).
4. A measured account of where a reading system loses curated findings, and a reading step
   that records 67% of them instead of 38% (N5, L4), with its price in wrong directions.

Reported as tested ideas without support: iteration at equal reading (N1), iteration as
verification (N8), iteration for later contradicting evidence (N10), the date lane (N2),
table reading (N11). Not shown: an advantage over PaperQA2's fixed pipeline on the same
publications (N4, N9). Whether statement 4 reaches the answers is open (O11).
