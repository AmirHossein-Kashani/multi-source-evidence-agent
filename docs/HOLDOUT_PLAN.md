# Temporal hold-out, second design: plan fixed before the runs

Written on 2026-11-20, before the development run and the test run of this design.
The first design and its results are in `results/holdout/v1_2026-11-17/`.

## 1. Why a second design

The first run (2026-11-17) answered one question and left one open.

- Reading helps. On 68 genes that ClinPGx added after 2022, the pipelines that read named
  15, plain RAG named 3, the 2022 tables and the model alone named 0.
- Iteration: not shown. The full pipeline and the no-rounds pipeline named the same number
  (15 and 15); the rounds put more correct genes into the ledger (25 against 18, p = 0.02).

Four faults of that run can hide or imitate an effect of iteration. Each one was measured.

| Fault | Measurement in the first run | Change |
|---|---|---|
| Search order | esearch had no sort key, so PubMed returned the newest papers first; the correct paper was retrieved for 20 of 68 genes | relevance order, two lanes |
| Partial reading | 290 of 526 publications were read in part (6 text parts); 17 reached the limit of 8 genes | 12 text parts, 20 genes |
| Answer step | the ledger held 118 candidate genes, the answers named 56 | fixed candidate rule |
| Unequal reading | 33.6 publications per question against 24.8 | per-question budget |

The original AMG-RAG code (commit 9a701a5) has the same search call: a result limit of
3 / 2 / 2 and no sort key.

## 2. Claims

1. Search and reading help: the system finds genes that the old tables and the model alone
   do not hold.
2. Iteration helps: at an equal number of search queries and of publications read, the loop
   finds more correct genes than one search pass.

## 3. Setups

All setups use the tables of the slice (old tables) and Qwen2.5-14B.

| Name | Search | Reading | Rounds |
|---|---|---|---|
| `llmonly`, `tables` | none | none | none (first-run results are reused: no search setting touches them) |
| `plainrag` | new settings | none: 8 abstracts per stage in the prompt | none |
| `single` | new settings | per-question budget of `iter` | none |
| `iter` | new settings | 12 publications after the first pass, 12 per round | fixed on the development slice (at most 3) |
| `iter_nodate` | relevance order, one lane | as `iter` | as `iter` |
| PaperQA2 (fixed pipeline) | its own | abstracts | none |

Controls without reading, already scored: typed paths over the old tables (top 10, top 50)
and the PGxMine look-up.

### Equal reading (`single` against `iter`)

The iterative setup stops a round when it read no cohort-or-better paper, so its reading
count differs from question to question. The rule is therefore per question.

1. `iter` runs first. `read_counts` of each result records the publications handed to the
   reading stage, the search queries issued and the reading calls made.
2. `make_read_budget.py` writes these numbers to `read_budget.json`.
3. `single` gets, for the same question, the same number of search queries and exactly the
   same number of publications to read (`AMG_READ_BUDGET_FILE`).
4. `single` writes all its queries before it reads anything: its first-pass queries, then
   extra queries that the model writes from the question, the graph relations and the curated
   rows. If its hits are fewer than the budget, it takes lower-ranked results of the same
   queries.
5. Search order, lanes, reading limits per publication, ledger rules and the answer rule are
   identical.

The difference that remains is when the extra queries are written: before reading (no
feedback) or after reading (from the edge queue: untested ledger groups, follow-ups of
unresolved disagreement cards, typed-path proposals). Typed-path proposals are part of the
loop in this comparison; the provenance tag of each read publication (`proposed_via`) shows
which share of the found genes came through them.

The results table reports publications, reading calls and queries for both setups.

## 4. Switches (all default to the earlier behaviour)

| Switch | Value in this design | Meaning |
|---|---|---|
| `AMG_PUBMED_SORT` | `relevance` | PubMed Best Match instead of newest first |
| `AMG_PUBMED_AFTER` | first day after the cut-off | second search lane: publications after the date of the tables; the two lanes alternate, new lane first |
| `AMG_LLM_WORKERS` | 6 (two runner processes) | parallel reading calls and relation calls; same inputs and order as the sequential run |
| `AMG_DIGEST_MAX_BATCHES` | 12 | text parts read per publication (was 6) |
| `AMG_DIGEST_MAX_GENES` | 20 | genes one publication may report (was 8) |
| `AMG_LEDGER_CANDIDATES` | K, fixed on the development slice | the answer's candidate list is the K most confident ledger candidates |
| `AMG_TRACE_BLOCK` | 12 | the ledger is recorded after every 12 publications and after each round |
| `AMG_READ_BUDGET_FILE` | `read_budget.json` | per-question budget for `single` |

Unchanged from the first design: 6 model-written queries per stage, 4 results per query,
8 publications per stage handed to the reading stage, 6 queries per round, context 32,768.

## 5. Measures, fixed now

- **Main measure:** correct genes in the final answer (text and the two gene lists).
- **Second measure:** correct genes in the evidence ledger; correct genes that are ledger
  candidates.
- **Always with them:** genes proposed beyond the old tables, per question and in total, and
  the share that the 2026 tables confirm (a lower limit of precision).
- **Test:** paired cluster bootstrap over questions (B = 5,000), `iter` minus `single`.
  Iteration helps if the 95% interval of the difference in the main measure is above zero.
  The same test is reported for the second measure.
- **Figure:** correct genes in the ledger against publications read, one line per setup,
  from `ledger_trace`.
- Per-question recall (mean over questions) is reported beside item recall, because one
  question can hold many items.

Not a measure: any view that removes single questions.

## 6. Data

- **Development slice:** `dataset/ADR_DataSet_2019/`: tables cut at 2019-12-31, correct genes
  from papers of 2020-2022 (`make_temporal_holdout.py --cutoff 2019-12-31 --gold-until
  2022-12-31`): 22 questions, 45 items, 19 papers. Tuning uses this slice only.
- **Test slice:** `dataset/ADR_DataSet_2022/`: 33 questions, 68 items (unchanged).
- **No enlargement.** Efficacy, dosage and metabolism annotations from later papers would add
  about 70, 10 and 50 annotations. They need another question form (response, dose, drug
  level), and the pipeline's outcome handling is built for adverse reactions. The test stays
  with the 33 toxicity questions.

## 7. What the development run decides

Only these three settings, from one development run (`iter` with 3 rounds, then `single`,
`plainrag`):

1. the number of rounds (1, 2 or 3), from the ledger trace;
2. K of the candidate rule, computed offline from the saved ledgers;
3. the worker count, from the speed test.

The rules for 1 and 2 were written before the development results existed:

- **Rounds:** the smallest R such that round R + 1 adds no correct gene to the ledger
  candidates of `iter` on the development slice (3 if every round adds one).
- **K:** from the sweep 5, 10, 15, 20 on `iter`, the smallest K whose count of named items is
  within one item of the largest count.

After that the settings are frozen (section 9) and the test slice runs one time.

Note on what was seen: while the scorer's `--k-sweep` report was tested (2026-11-20), it
printed the rule applied to the first test run for K = 5, 10, 20. K is still set by the rule
above on the development slice.

### Changes after the speed test, before the development run (2026-11-20)

The speed test (job 28082524, `results/holdout/v2_speedtest/`) ran 2 development questions
to check the code and the timing. It is not a result. It led to these changes.

| Observation | Change |
|---|---|
| A reading call took 2.4 s in sequence and 1.0 s with 8 workers. Downloads then took as long as reading: 43 Europe PMC time-outs of 20-30 s in a 63-minute job. Europe PMC gave none of the 614 full texts of all hold-out runs so far (all came from PMC). | `AMG_EUROPEPMC=0`: the Europe PMC route is skipped. |
| A publication can be downloaded in one condition and fail in another. | `AMG_FULLTEXT_CACHE_DIR`: full texts on disk, shared by all conditions; a failed download is not stored. |
| A query without hits is relaxed by one term and can then repeat an issued query. | The budget counts distinct queries; `single` replaces a repeat. |
| `single` read the question, reasoning and entity hits first; the budget ended there, so its extra queries were almost never read (0 to 4 of about 32 hits). | Reading order of `single`: the question and reasoning hits first (the same publications `iter` reads before its rounds), then the best-ranked result of every other query, then the second-ranked, and so on. |
| One runner process leaves the GPU idle during downloads. | 3 runner processes, each on its own part of the questions (`H2_SHARDS`), 6 workers each. |

What was seen: on these 2 questions `single` had one correct gene as a ledger candidate and
`iter` had none. The change of the reading order gives the control's extra queries their
share of the budget, so it makes the control stronger, not weaker.

Reading calls are not equal by construction: on the 2 questions `single` made 245 and 245
calls and `iter` 146 and 225, because more of the control's publications had a full text.
The results table reports this number.

## 8. Limits known in advance

- 33 questions give wide intervals.
- The date of the tables equals the test cut-off, so the new lane helps the test by design.
  It is applied to every retrieval setup, and `iter_nodate` shows its contribution.
- The reading stage sees PMC full text; plain RAG and PaperQA2 see abstracts.
- The 33 test questions were examined after the first run. The four changes of section 1
  are general; no setting is tuned on the test slice.

## 9. Frozen settings

Written on 2026-11-20 after the development run (jobs 28088782 and 28092603,
`results/holdout/v2_dev/`, scorer output in `scores.md` there) and before the test run.

### Development run: what the two rules saw

Ledger of `iter` on the 45 development items, by step (22 questions; 2 stopped after round 2):

| Step | Publications read (mean) | Correct genes in ledger | As ledger candidates | Added to the candidates |
|---|---|---|---|---|
| base | 12.0 | 5 | 5 | |
| round 1 | 23.6 | 13 | 13 | 8 |
| round 2 | 34.1 | 15 | 15 | 2 |
| round 3 | 42.3 | 16 | 15 | 0 (none added, none lost) |

Candidate rule on `iter`: K = 5 named 13 items, K = 10, 15 and 20 named 15 items each.

- **Rounds = 2.** Round 3 added no correct gene to the ledger candidates, and round 2 added
  two, so 2 is the smallest R of the rule.
- **K = 10.** The largest count is 15; K = 5 is two items below it, K = 10 reaches it.

### Settings of the test run

| Setting | Value |
|---|---|
| Slice | `dataset/ADR_DataSet_2022/` (33 questions, 68 items), `H2_SET=test` |
| Conditions, in run order | `iter`, `single`, `plainrag`, `iter_nodate` |
| Rounds (`H2_ROUNDS`) | 2: 12 publications after the first pass and 12 per round, at most 36 |
| K (`H2_K`) | 10 |
| Search | relevance order; lanes "after 2023/01/01" and "all", alternating; 6 queries per stage, 4 results per query, 8 publications per stage, 6 queries per round |
| Reading | 12 text parts and 20 genes per publication; PMC full text, no Europe PMC route; full texts from `dataset/fulltext_cache/` |
| Parallel work | 3 runner processes (`H2_SHARDS=3`), 6 workers each (`H2_WORKERS=6`), 8 Ollama slots, context 32,768 |
| NCBI interval | 1.20 s per process (0.40 s times 3 processes) |
| Model | `qwen2.5:14b` through Ollama 0.32.3 |
| Output | `results/holdout/v2_test/` |

Command (chained 3-hour jobs on one full H100; each job continues where the last one stopped):

```bash
sbatch --export=ALL,BENCH_STAGE=holdout2,H2_SET=test,H2_OUT=results/holdout/v2_test,H2_CONDS=iter+single+plainrag+iter_nodate,H2_SHARDS=3,H2_WORKERS=6,H2_ROUNDS=2,H2_K=10,OLLAMA_NUM_PARALLEL=8,OLLAMA_CONTEXT_LENGTH=32768 \
    --gres=gpu:h100:1 --time=03:00:00 --job-name=amg-h2-test run_bench_alliance.bash
```

### Changes after the development run, before the test run

| Observation on the development run | Change |
|---|---|
| `single` read exactly the publications of its budget (930 against 930) but stayed below the query budget in 7 of 22 questions (666 distinct queries against 677): three tries did not always replace every repeated query. | Six tries (`_spend_first_pass_budget`). The control gets closer to its budget. |
| The scorer took the candidate flag of a gene from the last of its ledger groups. A gene with several groups (one per outcome) could lose the flag: `iter` 14 instead of 15, `single` 11 instead of 12. The pipeline's candidate list and the ledger trace already used "any group". | The scorer uses "any group" too. The main measure does not use this flag and did not change. |
| The cost table counted issued queries, not distinct ones. | It reports both. |
| NCBI answered "too many requests" 126 times in the first job (3 hours, 1.02 s per process) and 12 times in the second (77 minutes, 1.20 s). Every search passed within three retries. Six gene-symbol checks and four MeSH look-ups failed in the first job; such a gene stays in the ledger with the status "unknown". | 1.20 s per process, already in the second job. |

### What was seen on the development slice (not a test result)

- Correct genes in the final answer: `iter` 15 of 45, `single` 10, `plainrag` 1. Difference
  `iter` minus `single`: +0.11, 95% interval -0.05 to +0.30 (p = 0.25). Per-question recall
  0.38 against 0.33.
- Correct genes in the ledger: 16 against 13; as ledger candidates: 15 against 12.
- Genes proposed beyond the old tables: 110 (`iter`) and 111 (`single`); 33% and 32% of them
  are in the 2026 tables.
- Reading: 42.3 publications per question in both; reading calls 4,781 against 4,992.
- K sweep on `single`: 6, 10, 12, 12 items for K = 5, 10, 15, 20. The rule uses `iter` only;
  K = 15 would have given `single` two items more and `iter` none. The test scoring prints the
  sweep for both setups, so this is visible there too.
- The development run used 3 rounds. The test run uses 2, so both setups read less
  (at most 36 publications per question).

## 10. Third set of analyses (written 2026-11-21, before any of them was computed on the test slice)

The user chose four of the candidates listed in `docs/ACHIEVEMENTS_v1.0.md` (O4, O5, O7, O8); the
enlarged benchmark (O6) is set aside. Each analysis has its measure and its rule here first.
Settings of every new run: the frozen settings of section 9 (2 rounds, K = 10, 3 shards of 6
workers, context 32,768). All intervals are 95% percentile intervals of a cluster bootstrap over
questions (B = 5,000); differences are paired on the questions.

### What was already seen when these rules were written

- 10.1 and 10.2 were explored on the development slice (22 questions): new genes in the ledger
  of `iter` 482, 11% confirmed; candidates 41 of 112 confirmed, other ledger genes 13 of 370;
  `single` 50 of 126 and 19 of 390; pooled AUC of the confidence 0.76 and 0.80; three most
  confident new genes per question: `iter` 17 of 66 confirmed, `single` 11 of 65. So the
  development numbers are not a test of 10.1 and 10.2. On the test slice only the list side of
  the *named* genes was seen (confirmed share 32% for `iter`, 29% for `single`, 58% for
  PaperQA2) and the K sweep; nothing at the level of the ledger.
- 10.3: PaperQA2 on its prepared corpus named 19 of 68, and for irinotecan + neutropenia it
  named five genes that our reading step lost.
- 10.4: only the gold side was counted (ClinPGx annotations). Of the system output, one test
  record was opened to read the field names (it held 22 ledger groups with a refuting entry and
  8 digests with a refuted gene); no agreement with ClinPGx was computed.

### 10.1 The ledger ranks new genes (O4)

Population: per question and setup, every gene of `gene_ledger` for which the old tables hold
no row for the drug of the question (exact or class match), one entry per gene; its confidence
is that of its most confident group, and it is a candidate when any of its groups is one (the
rule of the scorer). Outcome: *confirmed* = the 2026 tables hold a row for the gene and the
drug that is not "not associated".

- R1: confirmed share of the candidates minus confirmed share of the other new ledger genes.
- R2: area under the ROC curve of the confidence for confirmed against unconfirmed (pooled).
- R3: the same area for a simple ranking, the number of distinct supporting publications, and
  the difference R2 minus R3.
- R4, equal list length against PaperQA2: for question q let m(q) be the number of genes beyond
  the old tables in the PaperQA2 answer (prepared-corpus run). Our list is the m(q) most
  confident new ledger genes (ties in ledger order). Reported for both: confirmed share and
  correct gold items among these genes, and the paired difference.

Rule: "the ledger ranks new genes" is supported if, on the test slice and for both `iter` and
`single`, the interval of R1 is above zero and the interval of R2 is above 0.5. R3 and R4 are
reported without a rule.

### 10.2 Iteration as verification (O5)

- V1: confirmed share among the three most confident new ledger genes of each question,
  `iter` minus `single`. Sensitivity: the one and the five most confident.

Rule: "iteration improves the ranking" is supported if the interval of V1 is above zero on the
test slice.

### 10.3 Reading at equal publications (O7)

PaperQA2's fixed pipeline (settings of the `paperqa_holdout` stage) answers each question from
an index that holds only the publications that one of our runs read for that question: the
abstract, and the PMC full text as well where our run read the full text. Two runs per slice:
the publications of `single` (`paperqa_eq_single`) and of `iter` (`paperqa_eq_iter`). Test
slice first; the development slice as a second sample.

Measure: correct genes named in the final answer (the main measure of section 5), our setup
minus PaperQA2 on the same publications, and the list side beside it.

Rule, test slice, `single` against `paperqa_eq_single`: our reading step is better if the
interval is above zero; PaperQA2's is better if it is below zero; otherwise the two are not
separated at this sample size. `iter` against `paperqa_eq_iter` is reported the same way.

Change on 2026-11-21, before the PaperQA2 jobs were submitted. The result files do not list
the publications that were read and gave nothing relevant (`read_counts` only counts them), so
the exact set that a run read cannot be rebuilt. Two sets bracket it, and PaperQA2 runs on both
(`extbase/build_equal_corpus.py --scope digested|retrieved`):

| Name | Publications per question | Test slice, `single` | Bias |
|---|---|---|---|
| `paperqa_eq_<setup>` | those in which our reading step found relevant text (`paper_digests`) | 505 | for us: PaperQA2 does not see what our reading step discarded |
| (what our run read) | | 1,101 | |
| `paperqa_ret_<setup>` | every publication our run retrieved (`evidence_log`), with the cached full text where our runs downloaded it | 1,448 (1,409 with text) | for PaperQA2: it also sees publications our run did not read |

The rule above is applied to both. The verdict is "our reading step is better" or "PaperQA2's is
better" only if both sets give it; otherwise "not separated". From the update runs (10.4) on,
the result files carry the list of the publications that were read (`read_pmids`).

### 10.4 Evidence update: later evidence on a known pair (O8)

(a) Stance agreement in the existing runs (no new run). A data point is a publication that a
run read and a gene for which ClinPGx holds variant annotations of that publication with the
drug of the question, all of one stance: *positive* ("Associated with", significant) or
*negative* ("Not associated with"). The stance of our reading step is positive when the gene is
in `genes_supported` of the digest, negative when it is in `genes_refuted`, "both" when in
both, and "not extracted" otherwise. Reported: share extracted; among the extracted, agreement
with ClinPGx, recall of the negative stance and precision of the negative stance; the
"always positive" baseline beside it. No rule; this describes the reading step.

(b) Update questions (`make_update_holdout.py`, stage `holdout2` with `H2_SET=update_test` and
`update_dev`). A gold item is a gene and a drug with a positive, significant ClinPGx variant
annotation from a publication up to the cut-off (a known pair), for which a publication after
the cut-off carries a toxicity annotation "Not associated with" for a specific adverse reaction;
single drug that the old tables hold, as in section 6. The question has the usual wording for
that drug and reaction. Counted before any run: 41 items in 29 questions (cut-off 2022) and 35
items in 17 questions (cut-off 2019, publications up to 2022; one question, methotrexate +
mucositis, holds 15). Later *positive* toxicity annotations on known pairs in the same
questions are kept as a second gold list.

The reconstructed old relationships table keeps the 2026 association label of a row. For a
pair whose first negative evidence is later than the cut-off that label is "ambiguous", which
the cut-off state did not hold. The update folders therefore carry a copy of the old tables in
which the label of exactly these pairs is set back to "associated" (7 pairs at each
cut-off; `holdout_stats.json` of the update folders names them).

Setups: `iter`, `single` at the budget of `iter`, `plainrag`.

- U1 (main): the later negative publication is in the `refuting` list of a ledger group of the
  gene and the drug.
- U0: that publication was retrieved; read; the gene is in its `genes_refuted`.
- U2: for the later positive items, the publication is in the `supporting` list (correct) or in
  the `refuting` list (false refutation).
- Item recall and per-question recall, both slices pooled and per slice.

Rule: "iteration helps to find later evidence on known pairs" is supported if the interval of
U1, `iter` minus `single`, pooled over the two slices, is above zero. `plainrag` has no ledger:
it is reported on "retrieved" only.

Limits known in advance: 76 items; the methotrexate + mucositis question; the gold lists only
what ClinPGx curated, so a refuting record for another publication is neither counted nor
penalised; the label reset is our reconstruction of the cut-off state, not a ClinPGx snapshot.

### 10.5 Results (2026-11-21)

Full tables: `results/holdout/README.md`, section "Third set of analyses", names the files.

| Analysis | Test slice | Verdict by the rule |
|---|---|---|
| 10.1 R1 | `iter`: candidates 33 of 108 confirmed, other new ledger genes 10 of 526, difference +0.29 [+0.11, +0.50]. `single`: 45 of 151 against 13 of 395, +0.27 [+0.09, +0.46] | Supported (together with R2) |
| 10.1 R2 | AUC of the confidence: `iter` 0.72 [0.57, 0.81], `single` 0.71 [0.57, 0.80] | |
| 10.1 R3 | AUC of the count of supporting publications 0.67 and 0.61; R2 minus R3 +0.04 [-0.07, +0.12] and +0.10 [-0.01, +0.16] | no rule: the confidence is not shown to be better than the count |
| 10.1 R4 | 38 genes each: PaperQA2 22 confirmed, 19 gold items; `iter` 10 and 6 (confirmed share -0.32 [-0.62, -0.09]); `single` 12 and 8 (-0.26 [-0.56, -0.03]) | no rule: PaperQA2 is better at equal list length |
| 10.2 V1 | 18 of 97 (`iter`) against 16 of 97 (`single`), +0.02 [-0.05, +0.10]; the one most confident 6 against 5 of 33; the five most confident 22 of 159 against 24 of 156 | Not supported |
| 10.3 `single` | 28 named; PaperQA2 on the digested publications 33, +0.07 [-0.11, +0.24]; on the retrieved publications 37, +0.13 [-0.03, +0.29] | Not separated |
| 10.3 `iter` | 17 named; PaperQA2 22 and 22, +0.07 [-0.04, +0.25] and +0.07 [-0.05, +0.24] | Not separated |
| 10.4a | development and test pooled, see the README | no rule |
| 10.4b U1 | both slices pooled (76 items): `iter` 13, `single` 14; difference -0.01 [-0.10, +0.08]. Cut-off 2022: 8 against 8 of 41; cut-off 2019: 5 against 6 of 35 | Not supported |
| 10.4b U0 | later negative publication retrieved 38 / 40 / 35 (`iter` / `single` / `plainrag`); read 36 / 25; gene listed as refuted by the reading step 14 / 15 | no rule |
| 10.4b U2 | later positive items (52): on the supporting side 16 (`iter`) and 18 (`single`); on the refuting side 4 and 6 | no rule |

Development slice, 10.3 (second sample): `single` 10 named against 6 and 7 for PaperQA2
(-0.09 [-0.22, +0.00], -0.07 [-0.23, +0.06]); `iter` 15 against 11 and 11. The sign is the
opposite of the test slice; the verdict "not separated" holds on both.

List side of 10.3 (reported beside the measure, as planned): PaperQA2 names fewer than half as
many genes beyond the old tables as our setups and a greater share of them is confirmed (test:
45 genes, 87% and 56 genes, 73% against 142 genes, 29% for `single`).

Deviations and additions:

- 10.3 used two corpora per setup in place of one (change recorded in 10.3 before the jobs).
- Added after R4 and the 10.3 scores were seen, without a rule: R4 computed against the
  PaperQA2 runs on our own publications (`results/holdout/equal_list_equal_pubs.md`). PaperQA2
  holds more confirmed genes at equal list length in all eight comparisons of the two slices.
- Not planned: the comparison of PaperQA2 on per-question indexes of our publications (33 to 37
  items on the test slice) with PaperQA2 on its prepared corpus (19 items). The prepared corpus
  holds abstracts only and the per-question corpora hold the full texts our runs downloaded; 19
  of the 20 items gained have their correct paper as full text. The gain is the full text, not
  the form of the search.
- 10.4b: the update runs carry `read_pmids` and the full lists `supporting_refs` /
  `refuting_refs`; the code change adds these fields only.
- 10.4b ran as planned (jobs 28195223, 28195225, 28195226; equal reading: 1,002 and 588
  publications in both setups). One search of `single` was lost to the NCBI limit after four
  tries (ticagrelor + hemorrhage). The limit named in advance showed: the methotrexate +
  mucositis question holds 14 items of one publication, which `iter` read without one gene
  listed as refuted and which `single` did not read.
- The stance agreement of 10.4a was also computed on the update runs
  (`results/holdout/stance_agreement_v3_update.md`); 10.4a named the existing runs only.

## 11. Second version of the reading step (written 2026-11-21, before any model call with it)

The third set of analyses left the reading step as the place where the system loses most: of the
ClinPGx findings in publications that our runs read, the digest listed 70-75% of the genes of
the hold-out runs and 62-63% of the update runs, and 25-55% of the negative findings as refuted
(10.4a). PaperQA2 named as many or more correct genes from the same publications (10.3). On
2026-11-21 the user decided to repair the reading step and to change the claim of the paper
("we do not want to stand only for our claim, we look for something worth publishing").
This section fixes the diagnosis, the change, the tests and their rules before the new reading
step makes its first model call.

### What was already seen when this was written

- All results of sections 9 and 10, among them test items: the irinotecan + neutropenia
  publication (PMID 38344867; abstract with eight genes in an enumeration, digest kept two),
  vincristine METTL8 (read, not in the ledger), and the pooled dev + test numbers of 10.4a.
- The diagnosis of 11.1. It used the digests of the four development runs over all their
  publications, before the reading sets of 11.3 were split. Eight publications were opened by
  hand (abstract or table check): 24614921, 34346513, 17600820, 35484400, 34871222, 25127363,
  38654296 and 38344867. Three of them are in the test reading set of 11.3 (34871222,
  38654296, 38344867), three in the development set, two in neither. They informed the kind
  of change (tables, null results), not the wording of the prompt.
- No model call with the new reading step on any publication.

### 11.1 Diagnosis: where the first reading step loses a finding (development runs, no model call)

`eval_reading_loss.py`, output `results/holdout/reading_bench/reading_loss_dev_runs.md`. A
point is a publication that a development run read (`v2_dev` and `v3_update_dev`, `iter` and
`single`) and a gene whose ClinPGx annotations of that publication with the question's drug all
have one direction. For a gene that the digest does not list, the script rebuilds the text parts
that the reading step saw and looks for the symbol.

| the digest ... | points | share |
|---|---|---|
| lists the gene with the curators' direction | 297 | 46% |
| does not list it, and the symbol is not in the text we hold | 150 | 23% |
| lists it on both sides (supported and refuted) | 82 | 13% |
| does not list it, although the symbol is in a part that was read | 52 | 8% |
| lists it under another spelling (allele glued to the symbol: `HLA-B1502`, `CYP2C92`; alias) | 51 | 8% |
| lists it with the other direction | 13 | 2% |
| other (symbol only in the abstract while the full text was read; part not read) | 3 | 0% |
| all | 648 | |

- "Not in the text we hold" is the largest loss, and it has two parts. In 61 points the
  publication was read as an abstract (PMC holds no open full text) and the abstract does not
  name the gene. In the rest the full text was read, but `_jats_paragraphs` keeps `<p>` elements
  only, so **the tables of an article never reached the reading step**. Five such articles were
  opened: in four the missing symbols are in table rows (PMIDs 24614921, 35484400, 34871222,
  25127363), in one they are nowhere in the article (variant numbers only).
- Correction of 10.5 and of the report to the user: the methotrexate + mucositis publication
  (PMID 34346513, 14 negative items) has no open full text, and its abstract names only the
  two associated genes. That loss is access to the text, not the reading prompt.
- "Both sides" comes from the two-list form: one part of an article (often the introduction,
  citing earlier work) supports a gene and another part (the article's own result) refutes it,
  or the reverse, and the merge keeps both.
- The prompt loss in the narrow sense (symbol in a read part, not listed) is 8%.

### 11.2 The change (switches, all default to the first reading step)

| part | switch | what it does |
|---|---|---|
| tables | `AMG_DIGEST_TABLES=1`, `AMG_DIGEST_TABLE_PARTS` (6) | the tables of a PMC article are stored with the full text (`_jats_tables`; `refresh_fulltext_tables.py` adds them to the 1,743 cached texts) and read as further text parts: rows in chunks under label, caption and header; at most 6 table parts per publication, the most finding-dense ones |
| prompt | `AMG_DIGEST_PROMPT=v2` | the reading call returns one finding per gene (`gene`, `variant`, `finding` = associated / not_associated, `basis` = this_study / earlier_work) instead of two lists; it asks for every gene of an enumeration or a table and for null results. `_digest_finish` makes the two lists by rule: a publication's own results decide (associated when any of its variants is), a cited result counts only for a gene without an own result. So a gene has one direction per publication. Star and HLA alleles are split from the symbol (`_split_gene`) |

Not changed: part size (2,400 characters), parts per publication (12), genes per publication
(20), study type, context fields, ledger, cards, answer, search. A publication therefore costs
at most the same number of reading calls as before. Not addressed, and known: publications
without open full text, genes that a text names only by variant number or by an alias. The
examples in the new prompt use genes that are gold in no slice (ACYP2, GSTM1, LRP2, XPC).
Offline test: `tests/test_reader_v2.py`.

### 11.3 Reading benchmark (reading step alone)

The end-to-end runs mix the reading step with the search, which changes from day to day. So the
reading step is tested alone first: the same publications, the same questions, two readers.

- **Pairs** (`make_reading_bench.py`): a (question, publication) pair is in a set when at least
  one run retrieved the publication for the question and ClinPGx holds one-direction
  annotations of it with the question's drug. Test set (`dataset/reading_bench/test.jsonl`):
  the publications of the test runs (`v2_test`, `v3_update_test`): 403 pairs, 317 publications,
  882 points (637 positive, 245 negative). Development set (`dev.jsonl`): the publications of
  the development runs **minus every publication that a test run retrieved**: 148 pairs, 130
  publications, 351 points (190 positive, 161 negative). The files are made from ClinPGx and
  the retrieval logs; no answer of a system enters them.
- **Run** (`run_reading_bench.py`, stage `BENCH_STAGE=readbench`): the pipeline's own reading
  step (`_digest_papers`) on the pairs, with the frozen settings of the hold-out runs (12 parts,
  20 genes, part size 2,400, 8 slots, context 32,768, qwen2.5:14b).
- **Measures** (`eval_reading_bench.py`). R1, the main one: share of points whose gene the
  digest lists with the curators' direction (positive as supported, negative as refuted). Beside
  it: positive as supported, negative as refuted, agreement among listed genes, genes listed
  per pair and the share of them that ClinPGx annotates in the publication (ClinPGx does not
  annotate every gene of a publication, so this share is a description, not a precision).
- **Readers**: `v1` (first reading step), `tables`, `prompt`, `v2` (both).
- **Development use.** The development set chooses the reader for the test: the reader with the
  highest R1, unless its agreement among listed genes is more than 0.05 below `v1`; then the
  next one. The wording of the new prompt and the table-part limit may be changed on the
  development set; every development job stays in `results/holdout/reading_bench/` with its
  settings.
- **Rule T1 (test set, confirmatory).** The chosen reader and `v1` read the test pairs in one
  job. The fix is **supported** when the 95% interval of the R1 difference (paired cluster
  bootstrap over publications, B = 5,000) lies above zero. Reported with it, without a rule of
  their own: the differences in positive as supported, negative as refuted and agreement among
  listed genes, and the volume columns. The test set is read once with the chosen reader.

### 11.4 End-to-end runs with the chosen reader (second use of the test questions)

`iter` and `single` are run again with `H2_READER=<chosen reader>` and otherwise the frozen
settings of section 9 (2 rounds, K = 10, equal reading through the budget file), on the four
question sets (`H2_SET` = dev, update_dev, test, update_test; folders
`results/holdout/v4_<set>/`). `plainrag` has no reading step and is not run again. The
development sets run first; they are a check for defects and cost, and no rule on them decides
whether the test sets run.

The test questions were used for sections 9 and 10 and their results are known. The new reader
is tuned on development publications only, but the decision to repair the reading step came
from those results. Every number below is therefore a second use of the test questions and is
reported with this history. The search is repeated, so the publications differ from the first
runs; T1 isolates the reading step, the end-to-end runs show whether the gain reaches the
answer.

| rule | measure | comparison | "improved" / "supported" when |
|---|---|---|---|
| E1 | correct genes named in the answer (68 items) | new `single` against old `single` (28); new `iter` against old `iter` (17) | the 95% interval of the difference lies above zero (paired cluster bootstrap over questions, B = 5,000) |
| E2 | later negative publication on the refuting side of the gene's ledger group (U1 of 10.4, 76 items) | new against old, per setup (old: `iter` 13, `single` 14) | as E1 |
| E3 | iteration at equal reading, fifth test | new `iter` against new `single`, on the measures of E1 and E2 | as section 9 and 10.4: interval above zero in favour of `iter`; reported whatever the sign |
| E4 | list side: genes beyond the old tables and their confirmed share; ledger ranking R1 of 10.1 | new runs | descriptive |
| E5 | reading at equal publications against PaperQA2 (10.3), corpora rebuilt from the new runs with the table text | new `single` and new `iter` against PaperQA2 on their publications | the rule of 10.3; run after E1-E3, and stated plainly if it is not run |

### 11.5 Claims after 2026-11-21

The paper no longer claims that iteration improves the answer. What the record supports, and
what the paper can stand on, is listed in `docs/ACHIEVEMENTS_v<N>.md`; in short: (1) a temporal
hold-out and update benchmark with rules written in advance, (2) search with reading finds
later-curated genes that the old graph, the model and plain RAG do not, (3) the ledger separates
new genes that are confirmed later, (4) where a literature-reading system loses curated
findings (11.1), and, if T1 holds, a reading step that recovers part of them. Iteration at
equal reading, iteration as verification, iteration for contradicting evidence and the date
lane are reported as tested ideas without support.

### 11.6 Development result and the reader for the test set (written 2026-11-21 evening, before any job read the test reading set)

Job 28327075 read the development set (148 pairs, 130 publications, 351 points) with the four
readers on one H100; results, settings and code state are in
`results/holdout/reading_bench/dev/` (`scores.md` = the table below with the points,
`loss.md` = where the missed points are). Three reading calls of about 3,000 did not parse.

| reader | right (R1) | positive as supported | negative as refuted | wrong direction | both sides | not listed | agreement among listed | genes listed per pair | listed genes that ClinPGx annotates |
|---|---|---|---|---|---|---|---|---|---|
| `v1` | 125 (36%) | 90/190 (47%) | 35/161 (22%) | 8 | 44 | 174 | 94% | 3.1 | 41% |
| `tables` | 132 (38%) | 89/190 (47%) | 43/161 (27%) | 10 | 41 | 168 | 93% | 3.9 | 34% |
| `prompt` | 209 (60%) | 144/190 (76%) | 65/161 (40%) | 17 | 0 | 125 | 92% | 2.9 | 56% |
| `v2` | 215 (61%) | 145/190 (76%) | 70/161 (43%) | 18 | 0 | 118 | 92% | 3.3 | 51% |

Difference to `v1` in R1 (paired cluster bootstrap over publications, B = 5,000): `tables`
+0.020 [-0.014, +0.058]; `prompt` +0.239 [+0.156, +0.341]; `v2` +0.256 [+0.179, +0.349].

- **The reader for the test set is `v2`** by the rule of 11.3: highest R1, and its agreement
  among listed genes (0.923) is 0.017 below `v1` (0.940), inside the allowed 0.05.
- **The prompt gives the gain; the tables give little on this set.** `tables` alone is not
  separated from `v1`, and `v2` is 6 points above `prompt`. The diagnosis of 11.1 counted, as
  "symbol not in the text we hold", full texts in which neither the paragraphs nor the tables
  hold the symbol; on this set that is 31 points for `v1` and 26 for `v2`, and only 16 points
  had the symbol in a table that `v1` did not get. The tables stay in the reader because the
  rule chose `v2`; the report must not credit them with the gain.
- **What `v2` still loses** (`loss.md`, 136 points): abstract only and the symbol is not in
  the abstract 35 (10%); symbol in a part that was read but not listed 47 (13%; mostly genes
  that a study tested and that the text names without a result, where ClinPGx records "not
  associated"); symbol in no part of the full text 26 (7%; the publication gives variants
  without the gene name, or the result is in supplementary files); other direction 18 (5%);
  another spelling 6 (2%); publication without abstract and without open full text 3 (1%);
  symbol in a part that was not read 1.
- **Merge rule checked, not changed.** 15 of the 18 points with the other direction are
  negative points that `v2` lists as supported: in a long article some parts report the variant
  as associated and other parts as not associated, and the rule "associated when any own
  result is" then decides for supported. Majority rules over parts (per gene, per variant;
  ties to either side) were computed from the stored findings without a model call
  (`gene_findings` of `dev/v2.jsonl`): R1 59.3% to 60.7%, none above the 61.3% of the rule in
  use. The rule stays.
- **Two spelling defects corrected after this job** (no prompt change, no model call):
  (a) a class II HLA gene written without its prefix ("DRB1*04:04") is now HLA-DRB1;
  (b) two genes in one name ("PON1/CYP2C19", which became the name "PON1CYP2C19") are now two
  findings, where the second name must have the shape of a symbol (`_split_genes`,
  `tests/test_reader_v2.py`). They concern 3 of the 351 development points. The development
  set is read once more with the corrected `v2` (`results/holdout/reading_bench/dev_r2/`) so
  that the development number of the final reader is on record; the test set is read with the
  corrected code only.
- Not corrected: gene aliases ("VEGF" for VEGFA, "NOS2A" for NOS2, "GARS" for GARS1; 5
  points) and a misprint of the publication ("FCERIA").

Development set read again with the corrected `v2` (job 28334684, 18:11 to 18:32, before the
test job reached its `v2` reader; `results/holdout/reading_bench/dev_r2/`): R1 221 of 351
(63%), positive 149/190, negative 72/161, other direction 17, agreement among listed 93%;
difference to `v1` +0.274 [+0.193, +0.369]. The 6 points above the first `v2` read are the
spelling corrections (3 points at most) and the variation between two reads of the same
texts by the model; no reading call failed to parse.

One publication of the development set (PMID 24614921) is among the eight that were inspected
by hand before the reader was written (11, "What was already seen"); the three inspected
publications of the test reading set stay in the test set as declared there.

### 11.7 Result of the reading benchmark on the test set (rule T1; 2026-11-21, job 28334685, the one read)

Readers `v1` and corrected `v2` on the 403 pairs (317 publications, 62 questions, 882 points)
in one job; results, settings and code state in `results/holdout/reading_bench/test/`
(`scores.md`, `loss.md`). Seven reading calls of about 4,100 did not parse.

| reader | right (R1) | positive as supported | negative as refuted | wrong direction | both sides | not listed | agreement among listed | genes listed per pair | listed genes that ClinPGx annotates |
|---|---|---|---|---|---|---|---|---|---|
| `v1` | 339 (38%) | 285/637 (45%) | 54/245 (22%) | 28 | 115 | 400 | 339/367 (92%) | 2.9 | 516/1,166 (44%) |
| `v2` | 593 (67%) | 508/637 (80%) | 85/245 (35%) | 73 | 0 | 216 | 593/666 (89%) | 3.3 | 704/1,326 (53%) |

| measure | `v2` - `v1` | 95% interval | p |
|---|---|---|---|
| right (R1) | +0.288 | [+0.231, +0.347] | < 0.001 |
| positive as supported | +0.350 | [+0.288, +0.415] | < 0.001 |
| negative as refuted | +0.127 | [+0.031, +0.232] | 0.009 |
| agreement among listed | -0.033 | [-0.074, +0.009] | 0.136 |

- **T1 is supported.** The interval of the R1 difference lies above zero: the second reading
  step records 67% of the curated findings with the curators' direction, the first 38%.
- **The price is more findings with the other direction** (73 against 28). Agreement among
  listed genes is 89% against 92%; the difference is not separated from zero, but its sign is
  the same as on the development set. 48 of the 73 are negative points listed as supported
  (the conflict between text parts of 11.6). The first reader had 115 points on both sides,
  which the measure counts as neither right nor wrong; the second reader has to decide.
- **Negative findings stay the weak side:** 35% recorded as refuted (22% before).
- **Where `v2` still loses** (`loss.md`, 289 points): abstract only and the symbol is not in
  the abstract 108 (12%); other direction 73 (8%); symbol in a part that was read but not
  listed 75 (9%); symbol in no part of the full text 17 (2%); another spelling 8 (1%);
  no abstract and no open full text 7 (1%); part not read 1.
- **Tables:** `v1` missed 3 points whose symbol stood only in a table. The development
  ablation (11.6) and this count agree: the prompt carries the gain, the tables do not.
- **Without the three test publications that were inspected by hand** before the reader was
  written (PMIDs 34871222, 38654296, 38344867; 845 points left): 331 (39%) against 560 (66%),
  difference +0.271 [+0.219, +0.325] (`scores_not_inspected.md`). The result does not rest on
  them.
- **Instances.** Valproic acid, PMID 39115847 (full text): ClinPGx holds positive annotations
  for CYP2C9, CYP2C19 and UGT1A6; `v1` lists the three on both sides, `v2` lists them as
  supported and seven other tested genes as refuted. Allopurinol, PMID 35187976 (abstract):
  `v1` writes "HLA-B5801" and "HLA-C0302", `v2` HLA-B and HLA-C. A failure of `v2`:
  carbamazepine, PMID 24399721, with positive annotations for five HLA genes (different
  alleles); `v2` lists HLA-B as supported and the four others as refuted.
- The benchmark measures the reading step on publications that our own runs retrieved; it does
  not say how much of the gain reaches the answer. That is what E1 to E4 test.

End-to-end jobs, submitted 2026-11-21 as one chain (each job starts when the one before it
ends, because the jobs share one NCBI request limit): 28335948, 28335949 (`v4_dev`), 28335961,
28335962 (`v4_update_dev`), 28365901 to 28365903 (`v4_test`), 28365904, 28365905
(`v4_update_test`). The test jobs were put behind the development jobs before the development
runs ended: the queue estimate for the first job was 2026-11-23, the cluster stops on
2026-11-24 for maintenance, and by 11.4 no rule on the development runs decides whether the
test sets run. The development runs are checked for defects when they end; a defect cancels
the test jobs that have not finished, and their output is then not scored.

### 11.8 Development check of the end-to-end runs (2026-11-22, written before any end-to-end test job started)

`v4_dev` (jobs 28335948 and 28335949; 22 questions, 45 items; `H2_READER=v2`, 2 rounds,
K = 10) is complete; `results/holdout/v4_dev/scores.md` puts it beside the development runs of
section 9 (first reading step, 3 rounds, so 42.3 publications per question against 32.8 here:
the two pairs of runs differ in the reader and in the budget, and no difference between them
is a result).

| run | items named | in ledger | gold paper read | genes beyond the old tables (confirmed) | publications read per question | reading calls per question |
|---|---|---|---|---|---|---|
| `v4_dev` `iter` | 16/45 | 19 | 21 | 127 (33, 26%) | 32.8 | 181 |
| `v4_dev` `single` | 9/45 | 9 | 10 | 124 (21, 17%) | 32.8 | 185 |
| `v2_dev` `iter` (first reader, 3 rounds) | 15/45 | 16 | 20 | 110 (36, 33%) | 42.3 | 217 |
| `v2_dev` `single` (first reader, 3 rounds) | 10/45 | 13 | 16 | 111 (36, 32%) | 42.3 | 227 |

- **Defects: none found.** No answer is the fallback text. NCBI answered HTTP 429 to 58
  requests, and all of them passed on the first or second retry; two full-text look-ups and
  one abstract request (three PMIDs) failed for other reasons; 3 reading calls did not parse. 85% of the digests hold findings; no gene is on both sides of a digest (189
  before); the ledgers hold 91 names that NCBI Gene does not know (273 before); the reading
  step keeps a record for 61% of the publications it reads (45% before).
- **Cost:** 22 questions with both setups took 3 h 12 min of one H100; equal reading holds
  (publications equal in 22 of 22 questions).
- **What to expect from E1.** In the test runs of section 9 the reading step was not the main
  loss on the hold-out items: `single` retrieved the gold paper for 40 of 68 items, read it for
  37, had the gene in the ledger for 33 and named 28; `iter` 24, 22, 21 and 17. A reading step
  that lost nothing on the gold papers would add 4 items to `single` and 1 to `iter`. The gain
  of T1 lies mostly elsewhere (genes on both sides, spelling, negative findings), which the
  hold-out items do not count and the update items (E2) do. A clear E1 result is therefore
  not expected; it is run and reported as written. My statement to the user on 2026-11-21 that
  the reading step was "the largest loss" was about the comparison with PaperQA2 on the same
  publications (5 to 9 items for `single`), of which the reading step proper explains 4.
- **Order of the queued jobs changed** (2026-11-22 17:10, `scontrol update ... Dependency`):
  28335961 (`v4_update_dev`, running) → 28365901, 28365902 (`v4_test`) → 28365904, 28365905
  (`v4_update_test`) → 28335962, 28365903 (spare jobs for `v4_update_dev` and `v4_test`, which
  end at once when nothing is left). The spare jobs stood before the test jobs and each
  waited some hours in the queue.

### 11.9 Development update questions with the second reading step (2026-11-22 evening, written before any end-to-end test job started)

`v4_update_dev` (job 28335961, 16:44 to 19:20; 17 questions, 35 negative items, 15 later
positive items) is complete: `results/holdout/v4_update_dev/` (`scores.md`,
`scores_new_vs_old.md`). The comparison runs `v3_update_dev` have the same settings except the
reader (2 rounds, K = 10; 34.6 publications per question against 34.1 here), so, unlike 11.8,
this is a comparison at equal budget. The search was repeated, so the publications differ in
part.

| run | retrieved | read | U1: on the refuting side | refuting side only | both sides | supporting side only | later positive items on the supporting side (of 15) |
|---|---|---|---|---|---|---|---|
| `v4_update_dev` `iter` (second reader) | 22/35 | 21 | 3 | 3 | 0 | 3 | 4 |
| `v4_update_dev` `single` (second reader) | 24/35 | 23 | 4 | 4 | 0 | 4 | 5 |
| `v3_update_dev` `iter` (first reader) | 21/35 | 21 | 5 | 3 | 2 | 3 | 4 |
| `v3_update_dev` `single` (first reader) | 23/35 | 9 | 6 | 3 | 3 | 3 | 4 (and 1 on the refuting side) |

Second reader minus first reader (paired cluster bootstrap over questions, B = 5,000): U1
`iter` -0.06 [-0.21, +0.00], `single` -0.06 [-0.24, +0.06]; refuting side only `iter` +0.00,
`single` +0.03 [+0.00, +0.14]. Nothing is separated; 14 of the 35 items are one publication
without open full text (PMID 34346513).

- **Defects: none found.** No answer is the fallback text. NCBI answered HTTP 429 to 47
  requests and all passed on a retry (one on the third); 4 MeSH look-ups and 3 gene-name
  look-ups (KLB, F7, ARHGEF3; no gold gene) failed with HTTP 429; one reading call did not
  parse. No gene is on both sides of a digest (152 and 179 in the old runs). Equal reading
  holds in 17 of 17 questions. Cost: 2 h 36 min of one H100.
- **U1 is not higher with the second reader, and the cause is the measure together with the
  merge rule.** U1 counts a publication on the refuting side of the gene's ledger group also
  when the same publication is on the supporting side. The first reader lists a gene on both
  sides of a digest; all of its U1 items above the second reader's are of that kind (2 for
  `iter`, 3 for `single`). On the items with one direction the two readers are level (3 and 3,
  4 and 3). The same holds for the known results of 10.5 on all 76 items: `iter` 13 = 8
  refuting side only + 5 both sides, `single` 14 = 8 + 6.
- **Nearly half of the update items are publications with both directions for the gene**
  (count from ClinPGx alone, no system output): for 15 of the 35 development items and 19 of
  the 41 test items the later negative publication also holds a positive ClinPGx annotation of
  the same gene (13 and 17 with the question's drug, 2 and 2 with another drug only). The
  direction changes with the outcome, the drug, the allele or the population:
  PMID 36186466, ABCG2 rs2231142 and apixaban: associated with the concentration, not
  associated with hemorrhage; PMID 34114646, SLCO1B1 rs4149056: associated with myopathy for
  simvastatin, lovastatin and the class, not for atorvastatin; PMID 33910375, carbamazepine:
  HLA-B\*15:21 associated, HLA-B\*15:02 not associated; PMID 35150001, vincristine, CEP72
  rs924607: not associated in patients with brain tumours, associated in the larger group.
  The second reader gives one direction per gene and publication and decides "associated when
  any own result is" (11.2), so it puts these publications on the supporting side by design.
  The first reader put some of them on both sides, which U1 counts.
- **A both-sides rule was computed on the development data and is not adopted** (stored
  `gene_findings`, no model call): "a gene with own results in both directions is listed on
  both sides" moves R1 on the development reading set from 221 to 172 of 351 (63% to 49%; 49
  positive points and 8 negative points go to both sides, other direction 17 to 9) and adds 1
  (`iter`) and 2 (`single`) update items as both-sides items. It gives back the hedge of the
  first reader, not a decision.
- **What this means for E2.** E2 (U1, new against old) is run and reported as written. The
  expectation is now "not supported", and the difference may be below zero, because the old
  runs get U1 credit for both-sides listings and the new runs cannot. The sentence of 11.8
  that the update items count the gain of T1 was wrong for that reason, and so was my
  statement to the user on 2026-11-22 that the update questions are the better test of the
  new reader. Reported beside E2 for the new and the old runs, without a rule (columns added
  to `eval_update_holdout.py` on this date, before any end-to-end test job): refuting side
  only, both sides, supporting side only, with the paired differences.
- **Reader and rules stay as frozen** (11.4: no rule on the development sets decides whether
  the test sets run). A reader that records the direction per outcome and drug (a finding
  keyed by gene, variant, drug and outcome, and a ledger that uses the question's drug and
  outcome) is the change that these items ask for. It is a new design step with its own
  development cycle and a further use of the test sets; it is not made here and needs the
  user's decision.
- **Queue** (2026-11-22 19:40): the spare job for `v4_update_dev` (28335962) is cancelled,
  because the set is complete. Order now: 28365901, 28365902 (`v4_test`) → 28365904, 28365905
  (`v4_update_test`) → 28365903 (spare for `v4_test`).

### 11.10 End-to-end test runs with the second reading step: rules E1, E3 and E4 (2026-11-23)

`results/holdout/v4_test/` (`scores.md`, `scores_new_vs_old.md`, `ledger_ranking.md`;
`results/holdout/stance_agreement_v4.md`). Jobs 28365901 (02:27 to 05:27, ended by the time
limit: `iter` complete, `single` 9 of 33 questions) and 28365902 (05:42 to 07:33, the other 24
questions). The jobs started a day before the scheduler's estimate; the user had not answered
the report of 2026-11-22 (11.9), so the runs went as planned. 33 valid answers per setup, no
fallback text. NCBI answered HTTP 429 to 93 requests and all passed on the first or second
retry; one gene-name look-up failed (TACC3, no gold gene); 8 of about 12,100 reading calls did
not parse. Equal reading holds: 33.9 publications per question in both setups (equal in 33 of
33 questions), 25.8 and 25.6 distinct queries.

| run | named (of 68) | in ledger | ledger candidate | gold paper retrieved | gold paper read | gene in ledger when the gold paper was read | in ledger, not named | genes beyond the old tables (confirmed) |
|---|---|---|---|---|---|---|---|---|
| `v4_test` `iter` (second reader) | 20 | 28 | 24 | 27 | 24 | 23 of 24 | 8 | 164 (42, 26%) |
| `v4_test` `single` (second reader) | 19 | 28 | 26 | 27 | 27 | 25 of 27 | 9 | 169 (34, 20%) |
| `v2_test` `iter` (first reader) | 17 | 21 | 18 | 24 | 22 | 16 of 22 | 4 | 100 (32, 32%) |
| `v2_test` `single` (first reader) | 28 | 33 | 31 | 40 | 37 | 30 of 37 | 5 | 142 (41, 29%) |

- **E1: not supported in either setup.** New against old, correct genes named (paired cluster
  bootstrap over questions, B = 5,000): `single` 19 against 28, -0.13 [-0.37, +0.14];
  `iter` 20 against 17, +0.04 [-0.10, +0.23]. This is the expectation of 11.8.
- **E3 (measure of E1): not supported.** `iter` 20 against `single` 19, +0.01 [-0.10, +0.13];
  ledger 28 against 28. It is the fifth test of iteration at equal reading without support.
  The update measure of E3 follows with E2.
- **E4 (descriptive).** The answers name more genes beyond the old tables, and the confirmed
  share is lower for `single` (20% against 29%). The ledger ranking of 10.1 holds with the
  second reader: candidates confirmed 51 of 194 (26%) against 9 of 431 other new ledger genes
  (2%), +0.24 [+0.12, +0.37] (`iter`); 46 of 206 (22%) against 5 of 393 (1%), +0.21
  [+0.10, +0.34] (`single`); area under the curve 0.73 and 0.72. The ledgers hold more
  candidates than before (108 and 151).

What the item view shows (`scores.md`, "Per item"):

- **The loss of `single` is one search hit.** The vincristine question holds 13 items from
  one publication (PMID 39500896). The old `single` run retrieved it through one of its 11
  extra first-pass queries and named 10 items. These queries are written by the model before
  anything is read (`_extra_groups`), so they do not depend on the reader; the 12 queries of
  the new run did not retrieve the publication, and neither loop run did. Without this
  question (55 items; not a view fixed in advance, the same view as in section 9): `single`
  19 against 18, `iter` 20 against 17. One search hit moves the main measure by 10 items,
  which is more than any difference that these 68 items can test.
- **The reading step does in the pipeline what T1 measured.** When the gold publication was
  read, the gene is now in the ledger for 23 of 24 and 25 of 27 items (before: 16 of 22 and
  30 of 37). Instance: irinotecan and neutropenia (PMID 38344867, 5 items). Both old runs read
  the publication and held none of the 5 genes; both new runs hold all 5 in the ledger and name
  5 (`iter`) and 3 (`single`). This publication is one of the three test publications that
  were inspected by hand before the reader was written (11, "What was already seen"), so the
  5 items are not an independent confirmation. Without them: `iter` 15 against 17, `single`
  16 against 28 (and 16 against 18 without the vincristine question too).
- **The answer now loses more than before.** The ledger holds 8 and 9 gold genes that the
  answer does not name (4 and 5 before): bevacizumab KCNAB1, three of the five
  dexmedetomidine genes (all five are ledger candidates; four were named before), paclitaxel
  CYP2D6, regorafenib RORC (`single`). The answer takes the K = 10 most confident candidates
  and the ledgers hold more candidates. For other K (descriptive; K = 10 was frozen with the
  first reader, and the development run with the second reader is flat over K: 16, 17, 17
  for `iter`, 9 for `single`): K = 15 gives 23 (`iter`) and 24 (`single`), against 18 and 31
  for the old runs.
- **Direction** (`stance_agreement_v4.md`, development and test runs together): agreement
  with ClinPGx among the extracted genes 91% (`iter`) and 89% (`single`); a negative finding
  is recorded as refuted in 38% and 44% and as supported in 13% and 20% (4% and 5% with the
  first reader, which listed many of these genes on both sides; 11.9).

**Verdict by the rules written in 11.4:** E1 not supported, E3 not supported on the measure of
E1, E4 as described. T1 stands: the second reading step reproduces more of the curated
findings, and the gain reaches the ledger (28 against 21 gold genes for `iter`; 28 against 21
for `single` without the vincristine question). It does not reach the answer in a way that
68 items can show.

Open on this date: E2 (`v4_update_test`, jobs 28365904 and 28365905) and E5 (PaperQA2 at equal
publications, job 28667436 after them; corpora built on 2026-11-23 with
`extbase/build_equal_corpus.py --tables`: `single` 678 digested publications, 378 with full
text and 1,023 tables, 1,485 retrieved; `iter` 702, 343 and 966, 1,276 retrieved). The spare
job 28365903 is cancelled.

### 11.11 Update test questions with the second reading step: rule E2, and rule E3 on U1 (2026-11-24)

`results/holdout/v4_update_test/` (`scores.md`, `scores_new_vs_old.md`;
`results/holdout/stance_agreement_v4_update.md`). Jobs 28365904 (2026-11-23, 09:06 to 12:06,
ended by the time limit: `iter` complete, `single` 13 of 29 questions) and 28365905
(2026-11-24, 02:41 to 04:11, the other 16 questions). 29 valid answers per setup, no fallback
text. NCBI answered HTTP 429 to 65 requests and all passed on the first or second retry; one
MeSH look-up failed; 3 model calls did not parse (2 that write combined queries, 1 relation
call; no reading call). Equal reading holds: 34.6 publications per question in both setups
(equal in 29 of 29 questions), 26.7 and 26.6 distinct queries. The comparison runs
`v3_update_test` and `v3_update_dev` have the same settings except the reader. The numbers
below are the 76 negative items and the 52 later positive items of both slices (test 41 and
37, development 35 and 15), as the rule says; the development part is the run of 11.9.

| run | retrieved | read | U1: on the refuting side | refuting side only | both sides | supporting side only | later positive items: supporting side (of 52) | later positive items: refuting side (false refutation) |
|---|---|---|---|---|---|---|---|---|
| `iter`, second reader | 39 | 37 | 11 | 11 | 0 | 6 | 14 | 1 |
| `single`, second reader | 42 | 40 | 10 | 10 | 0 | 9 | 16 | 1 |
| `iter`, first reader | 38 | 36 | 13 | 8 | 5 | 4 | 16 | 4 |
| `single`, first reader | 40 | 25 | 14 | 8 | 6 | 4 | 18 | 6 |

Test slice alone (41 items), U1 and the three cases: `iter` 8 (8 / 0 / 3) against 8
(5 / 3 / 1); `single` 6 (6 / 0 / 5) against 8 (5 / 3 / 1).

- **E2: not supported in either setup.** U1, second reader minus first reader (paired cluster
  bootstrap over questions, B = 5,000): `iter` 11 against 13, -0.03 [-0.13, +0.06]; `single`
  10 against 14, -0.05 [-0.16, +0.05]. Sign and cause are the expectation written in 11.9
  before the test jobs started.
- **E3 on U1: not supported.** `iter` 11 against `single` 10, +0.01 [-0.03, +0.07]. Both
  measures of E3 now give no support to iteration at equal reading (11.10 for the first one).
- **The three cases (descriptive, no rule).** Refuting side only: 11 against 8 (`iter`,
  +0.04 [-0.02, +0.11]) and 10 against 8 (`single`, +0.03 [-0.05, +0.11]). Both sides: 0
  against 5 (-0.07 [-0.15, -0.01]) and 0 against 6 (-0.08 [-0.17, -0.02]). Supporting side
  only: 6 against 4 and 9 against 4 (+0.03 [-0.05, +0.11], +0.07 [-0.03, +0.17]). False
  refutations of later positive items: 1 against 4 and 1 against 6; later positive items on
  the supporting side: 14 against 16 and 16 against 18 (the first reader retrieved 4 more of
  these publications in both setups).
- **Where the two readers differ is the text that was read** (`scores.md`, table "Read
  negative items by the text that the reading stage had", option `--by-source` added to
  `eval_update_holdout.py` on this date; descriptive). Open full text was read for 4 to 8 of
  the 76 items only. On these items every listing of the first reader is U1 (7 of 7 and 8 of
  8), and 5 and 6 of them are both-sides listings; the second reader has 2 on the refuting
  side and the others on the supporting side (2 of 4 for `iter`, 6 of 8 for `single`). Checked
  against the ClinPGx annotations of each publication, these supporting-side items are of two
  kinds. Five are publications of the kind of 11.9, with both directions for the gene:
  tamoxifen CYP2D6 (PMID 40214721: associated with uterine disorders, not with asthenia),
  mercaptopurine NUDT15 (PMID 37794799: associated with leukopenia and neutropenia, not with
  liver toxicity), efavirenz CYP2B6 (PMID 42110547: associated with metabolite
  concentrations, not with headache), apixaban ABCG2 and atorvastatin SLCO1B1 (development
  slice, 11.9). Two are an error of the second reader: azathioprine and leukopenia, NUDT15
  and TPMT (PMID 39078179), for which ClinPGx holds negative annotations only. Its record
  holds "not associated" for both genes from five text parts (among them the discussion and
  a table part) and "associated" from parts that hold no result of the study (two method
  paragraphs for both genes and, for NUDT15, an introduction paragraph with the background),
  each marked as the study's own result; the rule "associated when any own result is" then decides. On the items
  read as abstract only the second reader has 9 of 33
  (`iter`) and 8 of 31 (`single`) on the refuting side against 6 of 28 and 6 of 17, and no
  both-sides listing occurs for either reader.
- **About half of the read items leave the gene on neither side, for both readers** (20 of
  37 and 21 of 40 with the second reader; 19 of 36 with the first one for `iter`, and 7 of 25
  for `single`, which did not read the publication of the first instance). Two instances.
  PMID 34346513 (methotrexate and mucositis, 14 development items, no open full text): every
  run records ABCB1 and MTHFR as associated from the abstract, and the 13 genes that the
  publication reports as not associated are in no record. PMID 36708065 (methotrexate and
  liver injury, 4 test items, abstract only, a genome-wide study without a significant
  variant): the second reader records the six genes of the study's suggestive variants as not
  associated in both runs and none of the 4 gold genes; the first reader's `single` record of
  the same abstract also holds SPATA9, PLCG2, RAVER2, JAK1, PTPN2 and "MTHFRC677T", which
  gives it 2 of the 4 items (the first `iter` run did not retrieve the publication). So the
  second reader loses 2 items here on an abstract, and for the 13 items of the first instance
  no run finds the negative result in the text that it can read.
- **The full-text items are the same publications for both readers** (list from the scorer):
  oseltamivir CES1 and vincristine CYP3A5 are on the refuting side alone in all four runs;
  azathioprine NUDT15 and TPMT, tamoxifen CYP2D6, mercaptopurine NUDT15, apixaban ABCG2 and
  atorvastatin SLCO1B1 are on both sides in every first-reader run that read them and on the
  supporting side in every second-reader run that read them. For the two azathioprine items
  the both-sides listing of the first reader was a hedge on a publication that ClinPGx reads
  as negative, and the one direction of the second reader is the wrong one.
- **Direction on the update runs** (`stance_agreement_v4_update.md`, development and test
  runs together, against `stance_agreement_v3_update.md`): the gene is extracted for 75%
  (`iter`) and 82% (`single`) of the annotated points against 63% and 62%; a negative finding
  is recorded as refuted in 39% and 52% against 30% and 25%, and as supported in 12% and 18%
  against 4% and 5%; agreement among the extracted genes 92% and 92% against 95% and 94%,
  where the first reader's figure leaves out the genes that it lists on both sides (59 of 244
  and 46 of 191 extracted points).

**Verdict by the rules written in 11.4:** E2 not supported, E3 not supported on either
measure. What the update items show beside the rules: the second reader gives one direction
per gene and publication, so the both-sides listings are gone (0 against 5 and 6), fewer later
positive findings are refuted falsely (1 against 4 and 6), and more negative publications are
on the refuting side alone (11 and 10 against 8 and 8, not separated). The price is the
publication with both directions for the gene, which now goes to the supporting side, and
the publication whose text parts disagree (the azathioprine case: background and method
paragraphs recorded as the study's own result). The design step named in 11.9 (a finding keyed by gene, variant,
drug and outcome) is the change that the first kind asks for; the second kind asks for a
better mark of own against cited results. Neither is made here.

Open on this date: E5 (PaperQA2 at equal publications, job 28667436, started 2026-11-24
04:12 after 28365905).

### 11.12 PaperQA2 on the publications of the runs with the second reading step: rule E5 (2026-11-24)

`results/holdout/v4_test/` (`scores_equal_pubs.md`, `equal_list_equal_pubs.md`,
`paperqa_{eq,ret}_{single,iter}.jsonl` with their settings and job files). Job 28667436
(04:12 to 05:07, one H100): PaperQA2's fixed pipeline with the settings of 10.3, one index per
question, on the four corpora of 11.10. The corpora hold the abstract, the cached full text
and, new against 10.3, the table text of each publication (`build_equal_corpus.py --tables`),
so PaperQA2 sees what our second reading step can see. 33 answers per run, none empty; 2, 2,
4 and 4 answers say that the question cannot be answered. One publication could not be
indexed in any of the four runs (PMID 39319462, a full text in Chinese, question valproic acid
and hepatotoxicity; not a gold publication). The traceback lines of the log are the ones of
the jobs of 10.3 (one tool-selection message per question, session-close messages).

| our setup | ours, named of 68 | PaperQA2, digested publications | PaperQA2, retrieved publications | genes beyond the old tables: ours | PaperQA2, digested | PaperQA2, retrieved |
|---|---|---|---|---|---|---|
| `single` (second reader) | 19 | 19; +0.00 [-0.14, +0.15] | 14; -0.07 [-0.20, +0.04] | 169 (34 confirmed, 20%) | 33 (23, 70%) | 43 (21, 49%) |
| `iter` (second reader) | 20 | 14; -0.09 [-0.26, +0.06] | 21; +0.01 [-0.06, +0.10] | 164 (42, 26%) | 30 (18, 60%) | 46 (26, 57%) |

Differences are PaperQA2 minus ours (paired cluster bootstrap over questions, B = 5,000).

- **E5 by the rule of 10.3: not separated**, in both setups and on both corpora (all four
  intervals include zero). With the first reader the four test comparisons were +0.07, +0.13,
  +0.07 and +0.07 for PaperQA2 (10.5); now they are +0.00, -0.07, -0.09 and +0.01. The
  corpora are not the same as in 10.3 (the search was repeated, and the vincristine
  publication that gave PaperQA2 12 items on the corpora of `single` there is in none of
  them), so the two sets of numbers are not a test of the reader.
- **List side: PaperQA2 stays the more precise system.** It names 3.2 to 3.9 genes per answer
  against our 8.2 and 8.3, and 49% to 70% of its genes beyond the old tables are in the 2026
  tables against 20% and 26% of ours.
- **At equal list length PaperQA2 is ahead, by more than with the first reader**
  (`equal_list_equal_pubs.md`, the extra view of 10.5, no rule): our most confident new
  ledger genes, as many per question as PaperQA2 names. `single`: 8 of 33 confirmed and 5
  gold items against 23 and 19 (digested), 6 of 43 and 3 against 21 and 14 (retrieved);
  `iter`: 8 of 30 and 3 against 18 and 14, 13 of 46 and 7 against 26 and 21. All eight
  intervals are below zero (confirmed share -0.28 to -0.45, gold item recall -0.16 to -0.21).
  With the first reader the four differences in the confirmed share were -0.18 to -0.33, and
  our cut lists held 35% to 53% confirmed genes against 14% to 28% now (other corpora, no
  test). The ledger separates candidates from the other genes it read about (11.10: 26%
  against 2%), but its three or four most confident new genes per question are mostly not the
  gold genes; the second reader fills the ledger with more candidates (194 and 206 against
  108 and 151) and the confidence does not order them well.
- **Item view** (`scores_equal_pubs.md`, "Per item"). `single` against the digested corpus:
  13 items named by both, 6 by us only (allopurinol CCHCR1; irinotecan HLA-DQB3, HLA-B, ALOX5;
  lenalidomide GSTP1; rivaroxaban SUSD3), 6 by PaperQA2 only (bevacizumab KCNAB1; bortezomib
  CBS; dexmedetomidine CACNA2D2, UGT2B10, NR1I2; regorafenib RORC). All 6 are in our ledger
  and 4 are ledger candidates: they are the genes that our answer step drops (11.10). `iter`
  against the digested corpus: 10 by both, 10 by us only, 4 by PaperQA2 only (3 of them in
  our ledger); against the retrieved corpus: 17 by both, 3 by us only, 4 by PaperQA2 only.

**Verdict:** E5 not separated. An advantage of our system over PaperQA2 on the number of
correct genes is not shown, as before; PaperQA2's answer is shorter and more precise. What our
system holds that PaperQA2 does not is the ledger with graded candidates (28 gold genes in the
ledger for both setups); the answer step and the top of the ranking do not yet turn it into a
better answer.

With this section every rule of 11.4 has a result: T1 supported (11.6); E1, E2, E3 not
supported; E4 descriptive; E5 not separated.

## 12. Answer step: a candidate list matched to the question (written 2026-11-26, before any replay on the test questions)

Decision of the user on 2026-11-26: repair the step from the ledger to the answer (O10 of
`docs/ACHIEVEMENTS_v1.3.md`) first, with short experiments; long runs only when the state of
the system is sure.

### What was already seen when this was written

Everything of sections 9 to 11 on the test slice, in particular: the ledgers of `v4_test` hold
28 gold genes and the answers name 19 and 20; 15 candidates in place of 10 would name 23 and
24; at the list length of PaperQA2 our most confident new ledger genes hold 8 of 33 confirmed
against 23 of 33; the six items that only PaperQA2 names are in our ledger (11.12). No number
of the test slice under the rule of this section was computed before the rules of 12.4 were
written. The rule was designed on the four development runs alone (`v4_dev` and `v2_dev`,
`iter` and `single`); the test files were not opened during the design, except to count for
how many source publications an abstract file exists (0 or 1 missing per run).

### 12.1 Diagnosis on the development runs (no model call)

The first rule (9, `AMG_LEDGER_CANDIDATES=10`) lists the ten most confident ledger candidates.
Two defects, both visible in the stored ledgers:

1. **A candidate does not have to concern the outcome of the question.** A candidate is a gene
   that a publication supports for the drug. The ledger groups by gene, drug and outcome, but
   the list takes every group. Example (`v4_dev`, `iter`, aspirin and peptic ulcer disease): the
   list is ALOX5, TNF (a study of aspirin-intolerant asthma), CCKAR, CREB3, GNAS, RAPGEF4 (a
   study of clopidogrel resistance); the gold gene EYA1 is absent.
2. **The cut at K falls in alphabetical order.** Most candidates rest on one publication and
   have the same confidence (0.278 to 0.281); the ledger sorts ties by gene name. Example
   (clozapine and neutropenia): ACAN, ADGRL2, AQP8, C1ORF87 from the list of suggestive loci of
   one genome-wide study stand before the gold genes ELAVL2 and TRAT1.

Share of the ledger candidates that are gold, by two signals that the stored records hold
(candidates of the four development runs; "on the question" = the endpoint recorded for a
supporting publication shares a content word or a sub-phrase with the outcome label of the
benchmark; "main finding" = the gene is named in the title or in the reader's summary of a
supporting publication):

| run | candidates | gold | on the question and main finding | on the question only | main finding only | neither |
|---|---|---|---|---|---|---|
| `v4_dev` `iter` | 153 | 18 | 14 of 41 (34%) | 3 of 36 | 1 of 29 | 0 of 47 |
| `v4_dev` `single` | 140 | 9 | 9 of 27 (33%) | 0 of 17 | 0 of 27 | 0 of 69 |
| `v2_dev` `iter` | 112 | 15 | 14 of 33 (42%) | 0 of 12 | 1 of 37 | 0 of 30 |
| `v2_dev` `single` | 126 | 12 | 10 of 44 (23%) | 0 of 15 | 2 of 46 | 0 of 21 |

(This first view used the outcome label of the benchmark and the reader's summary; the rule
below uses the words of the question, which the pipeline has, the title beside the endpoint,
and the abstract.) The outcome key of the ledger itself is not enough for the
filter: the tables' vocabulary finds no outcome in 5 of the 22 development questions, and
plain synonyms are separate keys ("hepatotoxicity" against "liver injury").

### 12.2 The rule (`candidate_rule.py`, `AMG_CANDIDATE_RULE=question`; default = the first rule)

- **Outcome words of the question:** its words without the drug names (tables' vocabulary) and
  without a fixed list of general words (`GENERAL_WORDS`), plus the words of the MeSH entry
  terms of the phenotype that the tables' vocabulary finds in the question; crude stems.
- **On the question:** a supporting publication whose recorded endpoint or title holds one of
  these words.
- **Kept:** ledger candidates with at least one supporting publication on the question and a
  confidence of at least 0.25 (below it the ledger's own label is "very low": refuting
  publications outweigh the support).
- **Order:** number of on-question publications that name the gene in title or abstract (main
  finding), number of on-question publications, ledger confidence, ledger order.
- **List:** the first K = 10 (K unchanged). The text of the model is not changed; the sentence
  with the list is written again. `candidate_trace` in the result holds the counts and the
  listed genes with their publications.

No model call and no network: the rule reads the ledger, the reading records and the stored
title and abstract. `replay_answer_step.py` applies it to a stored result file, so a replay is
what the pipeline would list for the same search and reading, and the variation of the search
between two runs (O14) cannot enter the comparison. Offline test: `tests/test_candidate_rule.py`.

### 12.3 Development result (`results/holdout/v5_answer_dev/`, replay of the four stored runs)

| run | items named of 45: first rule, new rule | genes beyond the old tables per question | confirmed share of them | difference of the share (95% interval) |
|---|---|---|---|---|
| `iter`, second reader | 16, 17 (+0.02, +0.00 to +0.08) | 5.8, 3.3 | 26%, 46% | +0.20 (+0.07 to +0.42) |
| `single`, second reader | 9, 9 | 5.6, 2.6 | 17%, 28% | +0.11 (+0.03 to +0.30) |
| `iter`, first reader | 15, 15 | 5.0, 2.4 | 33%, 45% | +0.13 (+0.00 to +0.28) |
| `single`, first reader | 10, 10 | 5.0, 3.2 | 32%, 40% | +0.08 (-0.10 to +0.26) |

Against PaperQA2 on the publications of the two first-reader runs (the development slice has
no PaperQA2 run on the publications of `v4_dev`): items named 15 against 11 and 11 (PaperQA2
minus ours -0.09, -0.23 to +0.00, and -0.09, -0.26 to +0.03) and 10 against 6 and 7 (-0.09,
-0.26 to +0.00, and -0.07, -0.24 to +0.07); confirmed share of the genes beyond the old
tables 45% against 89% and 62%, and 40% against 64% and 60%, with 2.4 and 3.2 such genes per
question against 1.2 to 1.8. At the list length of PaperQA2 (`equal_list.md`): gold items 11
against 11 and 11, 6 against 6 and 7; confirmed 16 of 20 against 24 of 27 (-0.09, -0.23 to
+0.00), 14 of 22 against 16 of 26 (+0.02, -0.08 to +0.18), 17 of 24 against 23 of 36 (+0.07,
-0.10 to +0.35), 17 of 26 against 24 of 40 (+0.05, -0.12 to +0.40). The m most confident new
ledger genes of the same runs (the view of 10.1) hold 13 of 27, 8 of 26, 13 of 36 and 12 of 40
confirmed and 5, 4, 5 and 4 gold items.

Reading of the development result, not a test: the new list keeps the correct genes, is about
half as long and has a higher confirmed share; at equal length it is level with PaperQA2; in
the full answer it names more gold items with a longer and less precise list. Two limits seen
here: (1) the measure "confirmed by the 2026 tables" counts a gene that is confirmed for the
drug with another outcome, which the new rule removes on purpose (dexmedetomidine and heart
rate: five such genes in the PaperQA2 answer); (2) the text of the model still names genes
beyond the old tables (17 to 25 per run, 24% to 56% confirmed) that the rule does not touch.

Choices made on the development slice: keep "on the question" as the filter and use "main
finding" for the order only (a filter on both loses 1 to 4 gold items per run); abstract in
place of the reader's summary (the summary is empty for 20% of the records and repeats words
of the question); K stays 10 (K = 5 loses 1 to 3 gold items in three of the four runs).

### 12.4 Rules for the test questions (third use; a replay of stored runs, no new search or reading)

Runs: `v4_test` `iter` and `single` (second reader; primary) and `v2_test` `iter` and `single`
(first reader; secondary), replayed into `results/holdout/v5_answer_test/`. PaperQA2 answers:
the stored ones on the publications of each run (digested and retrieved corpus). Intervals:
paired cluster bootstrap over questions, B = 5,000.

- **E6a (the rule keeps the correct genes).** Items named, new rule minus first rule on the
  same stored run. *Kept* when the interval includes zero or lies above it in both primary
  runs; *better* when it lies above zero.
- **E6b (the list is more precise).** Confirmed share of the genes beyond the old tables, new
  rule minus first rule. *Supported* when the interval lies above zero in both primary runs.
- **E6c (equal list length against PaperQA2).** The first m genes of our list against the
  PaperQA2 answer, m = its genes beyond the old tables (`eval_ledger_ranking.py
  --answer-order`): confirmed share and gold items. Per setup: *behind* when the interval of a
  measure lies below zero on both corpora, *ahead* when above zero on both, else *level*.
  With the first rule all eight intervals were below zero (11.12).
- **E6d (full answers against PaperQA2, main measure).** Items named, ours minus PaperQA2. Per
  setup: *ahead* when the interval lies above zero on both corpora (the rule of 10.3), *behind*
  when below on both, else *not separated*.
- **Claim of an advantage over PaperQA2 on the same publications:** only when E6d is *ahead* in
  at least one primary setup and E6c is not *behind* in that setup. In every other case the
  statement is the one the rules give, and no advantage is claimed.

Limits fixed in advance: third use of the 33 test questions, by an author who knew the item
view of 11.12; the rule was tuned on 22 development questions; one model and one domain; the
text of the model is not regenerated, so the replay shows the list rule and not a new answer
prompt. A clean confirmation needs questions that no design step has seen (O6).

### 12.5 Result of the replay on the test questions, outcome match by words (2026-11-26)

`results/holdout/v5_answer_test/` (`scores.md`, `equal_list.md`; `iter.jsonl` and `single.jsonl`
from `v4_test`, `iter_reader1.jsonl` and `single_reader1.jsonl` from `v2_test`). 33 answers per
file; 24, 24, 24 and 23 lists changed; one publication without an abstract file (PMID 35075802,
the digest title was used).

| rule | `iter` (second reader) | `single` (second reader) | verdict |
|---|---|---|---|
| E6a items named of 68, first rule, new rule | 20, 15; -0.07 (-0.18 to +0.00) | 19, 19; +0.00 (-0.12 to +0.11) | kept by the wording of the rule; five items fewer in `iter` |
| E6b confirmed share of the genes beyond the old tables | 26% of 164, 34% of 67; +0.09 (-0.05 to +0.29) | 20% of 169, 32% of 76; +0.11 (+0.00 to +0.26) | not supported (the `iter` interval includes zero) |
| E6c equal length, confirmed share (digested; retrieved corpus) | 13 of 26 against 18 of 30, -0.10 (-0.25 to +0.04); 19 of 36 against 26 of 46, -0.04 (-0.18 to +0.09) | 12 of 21 against 23 of 33, -0.13 (-0.42 to +0.14); 14 of 31 against 21 of 43, -0.04 (-0.23 to +0.19) | level (first rule: 8 of 30, 13 of 46, 8 of 33, 6 of 43, all four behind) |
| E6c equal length, gold items | 8 against 14, -0.09 (-0.18 to -0.03); 13 against 21, -0.12 (-0.24 to -0.04) | 9 against 19, -0.15 (-0.32 to -0.03); 11 against 14, -0.04 (-0.11 to +0.00) | `iter` behind, `single` level (first rule: 3, 7, 5, 3, all four behind) |
| E6d items named, ours against PaperQA2 (digested; retrieved) | 15 against 14, +0.01 (-0.12 to +0.19); 15 against 21, -0.09 (-0.20 to -0.01) | 19 against 19, +0.00 (-0.23 to +0.22); 19 against 14, +0.07 (-0.05 to +0.24) | not separated |

**No advantage over PaperQA2 is claimed.** What the replay shows: the list is less than half
as long and at equal length its confirmed share is level with PaperQA2 where the first rule was
behind; the rule loses gold items on the test questions, which it did not on the development
questions. First-reader runs (secondary): items named 17 to 8 (-0.13, -0.29 to -0.03) and 28 to
23 (-0.07, -0.23 to +0.03); PaperQA2 names 22 and 22 against 8, and 33 and 37 against 23.

**Where the gold items go** (`iter` and `single` of `v4_test`; 24 and 26 gold items are ledger
candidates): listed by both rules 14 and 12; listed by the first rule and dropped by the new
one 6 and 5; beyond K before and dropped now 3 and 3; beyond K before and listed now 1 and 6
(imatinib MAPK1 and SHC1, irinotecan NR3C1 and VKORC1, paclitaxel CYP2D6, regorafenib RORC).
Every drop but one is a failure of the word match, not of the idea of the filter:

| question | endpoint recorded for the gold publication | why the words do not match | gold items |
|---|---|---|---|
| dexmedetomidine, bradycardia | "hemodynamic instability" | a wider group of reactions | 5 (CACNB2, CACNA2D2, UGT2B10, ADRA2B, NR1I2) |
| imatinib, myelosuppression | "severe hematology adverse effects" | another name | 1 (NR1I2) |
| lenalidomide, myelosuppression | "lenalidomide dose reduction or discontinuation due to myelos" | the reading step cuts the endpoint at 60 characters | 2 (NCF4, GSTP1) |
| escitalopram, long QT syndrome | "qtc prolongation" | "QT" is shorter than the three characters a word needs; "qtc" is another token | 1 (KCNH2; both `single` runs) |
| sulfasalazine, severe cutaneous adverse reactions | "agranulocytosis", "dili" (the supporting publications; the gold publication is not among them) | the support is for another outcome: a drop that the rule intends | 1 (HLA-A) |

With these word-match failures repaired the answers would name about 23 (`iter`) and 27
(`single`) gold items, against 20 and 19 with the first rule. That number is a diagnosis made
on the test questions and is not a result.

### 12.6 Outcome match by the model (2026-11-26; designed after the replay of 12.5, so the test questions are development data for it)

The word match of 12.2 fails on other names for the outcome (12.5). The change
(`AMG_OUTCOME_MATCH=model`, default `words`): the model judges for each supporting publication
of a ledger candidate whether the study measured the outcome of the question. Input: the
question, and per publication the recorded endpoint and the title; ten publications per call;
answer "yes" for the same condition, a form, grade or sign of it, a measurement of it, or a
wider group of adverse reactions that includes it (`candidate_rule.JUDGE_PROMPT`). A publication
without a readable judgement falls back to the words. Everything else of 12.2 is unchanged.
`judge_outcome_match.py` (job stage `outcomematch`) makes the judgements for stored runs and
`replay_answer_step.py --judged` uses them; `score_answer_step.bash` replays and scores a slice.

**What this result is and is not.** The prompt was written after 12.5, by an author who knew
which test items the word match lost. The numbers on the test questions below are therefore
not a test of this change. The rules of 12.4 are applied to show where the system stands; a
confirmation needs questions that no design step has seen (O6).

Jobs (`results/holdout/v5_outcome_match/`): 28771892 ended at its 30-minute limit on node g36
without any file, not even its log (the log is made before the script starts; a node fault is
assumed, the status page showed none). 28777659 ended at its 20-minute limit after two calls:
the submit line asked for four parallel slots at the default context of 16,384 tokens, which
does not fit on the 20 GB slice (44 of 49 layers on the GPU, 4 to 5 minutes per call); the
stage now sets 4,096 tokens per slot. 28783593 completed in 4 minutes on g34: 361 publication
records of the eight stored runs in 151 calls and 143 s, 360 judgements, 163 of them "on the
question"; one publication (`v4_test`, `single`) got no readable judgement, so the outcome
words decide for it.

Development slice (`results/holdout/v5_answer_dev_model/`): the items named are the ones of
12.3 (17, 9, 15, 10 of 45; first rule 16, 9, 15, 10). Confirmed share of the genes beyond the
old tables against the first rule: 43% against 26% (+0.17, +0.05 to +0.37), 25% against 17%
(+0.08, +0.02 to +0.22), 46% against 33% (+0.14, +0.01 to +0.30), 42% against 32% (+0.09,
-0.08 to +0.28); the word match gave 46%, 28%, 45% and 40%. At the list length of PaperQA2
(first-reader runs): confirmed 17 of 21 against 24 of 27, 15 of 23 against 16 of 26, 18 of 25
against 23 of 36, 18 of 26 against 24 of 40 (all four intervals include zero); gold items 11
against 11 and 11, 6 against 6 and 7. So on the development questions the two outcome matches
are equal: these questions do not hold the synonym cases.

Test slice (`results/holdout/v5_answer_test_model/`, `scores.md`, `equal_list.md`):

| rule of 12.4 | `iter` (second reader) | `single` (second reader) | reading |
|---|---|---|---|
| E6a items named of 68, first rule, new rule | 20, 18; -0.03 (-0.11 to +0.03) | 19, 22; +0.04 (-0.02 to +0.13) | kept |
| E6b confirmed share of the genes beyond the old tables | 26% of 164, 43% of 75; +0.17 (+0.01 to +0.38) | 20% of 169, 44% of 80; +0.24 (+0.09 to +0.40) | above zero in both runs |
| E6c equal length, confirmed share (digested; retrieved corpus) | 14 of 28 against 18 of 30, -0.10 (-0.25 to +0.03); 21 of 38 against 26 of 46, -0.01 (-0.16 to +0.12) | 19 of 28 against 23 of 33, -0.02 (-0.24 to +0.20); 16 of 33 against 21 of 43, -0.00 (-0.19 to +0.21) | level |
| E6c equal length, gold items | 9 against 14, -0.07 (-0.15 to -0.02); 15 against 21, -0.09 (-0.18 to -0.03) | 10 against 19, -0.13 (-0.30 to -0.02); 12 against 14, -0.03 (-0.08 to +0.00) | `iter` behind, `single` level |
| E6d items named, ours against PaperQA2 (digested; retrieved) | 18 against 14, +0.06 (-0.08 to +0.23); 18 against 21, -0.04 (-0.11 to -0.00) | 22 against 19, +0.04 (-0.16 to +0.25); 22 against 14, +0.12 (-0.00 to +0.29) | not separated |

**No advantage over PaperQA2 is claimed.** Where the system stands on these questions:

- Against the first rule: the same number of gold items (20 and 19 before, 18 and 22 now, not
  separated) with less than half the genes beyond the old tables and about twice the confirmed
  share.
- Against PaperQA2 on the same publications, full answers: gold items not separated; confirmed
  share 43% against 60% and 57% (PaperQA2 minus ours +0.17, -0.05 to +0.44, and +0.14, -0.08
  to +0.37) and 44% against 70% and 49% (+0.26, +0.08 to +0.45, and +0.05, -0.17 to +0.25).
  With the first rule the four gaps were +0.34 (+0.14 to +0.63), +0.31 (+0.11 to +0.57), +0.50
  (+0.30 to +0.69) and +0.29 (+0.12 to +0.47). PaperQA2 names 30 to 46 such genes, we name 75
  and 80.
- At the list length of PaperQA2: the confirmed share is level in all four comparisons (first
  rule: behind in all four); PaperQA2 holds more gold items among its genes in `iter`.
- First-reader runs (secondary): items named 17 to 12 (-0.07, -0.18 to +0.00) and 28 to 25
  (-0.04, -0.19 to +0.03); confirmed share 32% to 41% (+0.09, -0.01 to +0.23) and 29% to 41%
  (+0.13, +0.03 to +0.26); PaperQA2 names 22 and 22 against 12, and 33 and 37 against 25 (the
  runs in which the vincristine publication gives PaperQA2 12 items, 10.5).

**Gold items that the ledger holds and the answer does not name** (`iter`; `single`; the ledger
holds 28 in each): candidates that the rule drops 7; 4. Five and four of them are the
dexmedetomidine items: the model judged "hemodynamic instability" not to be the outcome
"bradycardia". One is an error of the judgement (paclitaxel and anemia, CYP2E1: endpoint
"anemia", judged "no"). One is intended (sulfasalazine, HLA-A: support from studies of
agranulocytosis and liver injury). Not candidates 4; 2: IL16, SUSD3 and CBS rest on one
review, KCNAB1 on one trial of a protein marker (weights 0.4 and 0.425; the ledger makes a
candidate from 0.8), and CYP17A1 has a refuting publication only.

**Seen and not applied** (development slice, no model call): of the listed genes, those whose
on-question publications are all older than the date of the tables hold no gold item (0 of 10,
0 of 22, 0 of 6, 0 of 5) and 2 confirmed genes in total; a filter on "a publication after the
date of the tables" would raise the confirmed share by 3 to 8 points without a loss. It was
not applied: it uses the date of the tables, which PaperQA2 does not get, so it changes what
the comparison means and needs the user's decision.

**Open after this section:** (1) the text of the model still comes from the unfiltered ledger
(17 to 25 genes beyond the old tables per development run that the rule does not touch); a
new answer from the filtered ledger needs a pipeline run, or a run mode that loads stored
reading records; (2) candidates with one low-weight source; (3) the judgement sees endpoint
and title only; (4) the confirmation on unseen questions (O6).

## 13. Search for new genes, a refined answer rule, and an unseen test slice (written 2026-11-27, before any run on the questions of slice 2016)

On 2026-11-26 the user agreed with the open points of section 12 and asked for further
refinement with short experiments, with long runs only when the state of the system is sure.
This section records what was found, what was changed, and the rules for the test on unseen
questions. Sections 13.1 to 13.5 were written before any model call with the new code and
before any run on the questions of slice 2016 (13.4).

### What was already seen when this was written

Everything of sections 9 to 12. The questions of the development slice (2019) and of the test
slice (2022) are both development data from here on: the model-judged outcome match of 12.6
was designed after the test replay of 12.5, and every analysis of 13.1 and 13.2 used both
slices. Nothing of slice 2016 was seen except the list of its questions and gold genes that
the builder prints.

### 13.1 Where the items are lost (stored runs with the second reader, no model call)

**The text of the answer is not the loss.** Section 12.6 named the unfiltered text as the first
open point. A count by source corrects this: of the genes beyond the old tables that an answer
names, the ones that only the text or only `risk_genes` names are 1, 8, 2, 9 (development:
`iter`, `single`, first-reader `iter`, `single`) and 1, 1, 1, 7 (test); they hold 1 gold item
in two runs and none in the others. The 17 to 25 genes of 12.6 are genes that the text names,
and nearly all of them are in the list too. A new answer text (O15) would change little, so it
was not built.

**The search is the loss.** Per item, in the runs with the second reader:

| run | items | gold publication retrieved | read | gene in ledger | candidate |
|---|---|---|---|---|---|
| `v4_dev/iter` | 45 | 21 | 21 | 19 | 18 |
| `v4_dev/single` | 45 | 15 | 10 | 9 | 9 |
| `v4_test/iter` | 68 | 27 | 24 | 28 | 24 |
| `v4_test/single` | 68 | 27 | 27 | 28 | 26 |

The search finds the gold publication for 33% to 47% of the items, and nearly every gold
publication that is read reaches the ledger. The queries explain a part of it
(`search_shape` of the four runs): a question gets about 32 queries, each query hands on 4
results, and 60% to 74% of the queries hold a gene or a variant of the tables' vocabulary.
Such a query finds work on known genes. The other 9 to 13 queries per question combine the
drug, the outcome and entity names, without a word for genetics. A gene that the tables do not
hold needs a query without a known gene in it, on the drug and the outcome, limited to
genetic studies, and with more than 4 results.

**Which listed genes are confirmed** (list of 12.6, runs with the second reader, both slices,
277 listed genes beyond the old tables):

| property of the listed gene | genes | confirmed | gold |
|---|---|---|---|
| main finding of an on-question publication (gene in title or abstract) | 174 | 56% | 33% |
| not a main finding | 103 | 16% | 7% |
| an on-question publication after the date of the tables | 190 | 57% | 33% |
| none after the date of the tables | 87 | 6% | 3% |
| supporting publication is a review or a systematic review | 17 | 12% | 0% |
| on-question publication supports 1 to 3 genes | 66 | 74% | 56% |
| on-question publication supports 9 genes or more | 108 | 26% | 4% |

Two conditions follow from the first four rows (lists made again with each condition, K = 10,
sums over the four runs; the rule of 12.6 gives 277 genes, 41% confirmed, 65 gold listings).
"Main finding" was the first sort key of the rule of 12.2; as a condition it gives 174 genes,
56% confirmed, 58 gold listings. "A publication after the date of the tables" gives 201 genes
(a dropped gene makes room for the next one), 54% confirmed, 63 gold listings. Both together:
140 genes, 67% confirmed, 56 gold listings. Publication dates for this table:
`pmid_dates.py` for all 561 publications behind a candidate.

**The outcome judge of 12.6 errs on short input.** It saw the endpoint that the reader
recorded (cut at 60 characters) and the title. Of the 11 gold candidates that it dropped on the
test runs, 9 are the dexmedetomidine items ("hemodynamic instability" against bradycardia; the
abstract names bradycardia) and one is an error on an endpoint that is the outcome word itself
(paclitaxel and anemia).

### 13.2 A query without a known gene: probe on PubMed (search calls only, login node, no model)

One query per question, publications after the date of the tables, PubMed's relevance order.
"Genetics words" = `(polymorphism OR polymorphisms OR genotype OR pharmacogenetic OR
pharmacogenetics OR pharmacogenomic OR pharmacogenomics OR variant OR variants OR allele OR
SNP OR genetic)`. Count = items whose gold publication is among the first N hits.

| query | slice | N=10 | 20 | 30 | 50 | 100 | hits per question |
|---|---|---|---|---|---|---|---|
| drug + outcome | dev (45) | 4 | 11 | 12 | 19 | 30 | 71 |
| A: drug + outcome + genetics words | dev | 23 | 26 | 28 | 30 | 32 | 31 |
| B: drug + genetics words + (toxicity OR adverse OR safety) | dev | 1 | 4 | 7 | 18 | 20 | 88 |
| drug + outcome | test (68) | 10 | 11 | 16 | 21 | 22 | 65 |
| A | test | 25 | 27 | 30 | 37 | 42 | 27 |
| B | test | 3 | 9 | 26 | 28 | 45 | 88 |

Query A alone, with its first 10 hits, finds as many gold publications as the whole search of
the stored runs (23 against 15 to 21 on dev; 25 against 27 on test). Together with the
publications that the stored runs read: 30 and 28 of 45 on dev and 40 and 40 of 68 on test at
N = 30 (stored runs alone: 21, 10, 24, 27). Query B adds nothing on dev and 19 to 21 items on
test, 13 of them from one publication (vincristine; the publication speaks of neuropathy, the
question of neurotoxicity). Query B returns many publications on other outcomes, so its hits
need a filter before they are read.

### 13.3 The changes (all switches default to the behaviour of section 12)

| switch | what it does |
|---|---|
| `AMG_DISCOVERY_LANE=A` or `AB`, `AMG_DISCOVERY_N` (30) | Discovery lane (`_discovery_search`): query A, and with `AB` also query B; publications after `AMG_PUBMED_AFTER` only. Every hit of A is kept. A hit of B is kept when the outcome judge, on title and abstract, says that the study measured the outcome of the question. The kept publications enter the evidence log at stage `discovery` and are read before all others. The result gains `discovery` (counts) and the queries are in `search_shape`. |
| `AMG_OUTCOME_MATCH=model2` | The outcome judge sees title, recorded endpoint and abstract (1,500 characters), five publications per call, with a wording that does not assume an adverse reaction. The judgements are stored in `candidate_trace.judged`, so a replay needs no model. |
| `AMG_CANDIDATE_AFTER=<last day of the tables>` | Date condition of the candidate list: a gene stays only when one of its on-question publications became public after that day. |
| `AMG_CANDIDATE_MAIN=1` | Main-finding condition: a gene stays only when the title or the abstract of an on-question publication names it. |
| `AMG_CANDIDATE_LEAD=N` | Leading-finding condition, added after the run on slice 2019 (13.6): a gene stays only when it is a main finding or one of the first N genes of an on-question reading record; equal candidates are ordered by that position. |
| `AMG_DISCOVERY_READ_MAX=N` | Added after the run on slice 2022 (13.6): at most N of the lane's publications are read before the publications of the other stages; the lane's further hits follow them and are read when places are left. |
| `AMG_DIGEST_TITLE_ONLY=1` | Added after the run on slice 2022 (13.6): a publication without an abstract and without a full text is read from its title (at least four words); by default it takes a reading place and gives no record. A gene of such a record stays only when the title names it. |
| `AMG_FINDING_KIND=1` | Added after the run on slice 2022 (13.6): the evidence kind of a claim follows the finding; a gene result with a variant is germline evidence, whatever kind the publication as a whole was given. |
| (no switch) | Every article record and every reading record holds `first_date`, the earliest of the PubMed entry date, the electronic publication date and the issue date (the rule of `pmid_dates.py`). |

Run condition `disc` of `BENCH_STAGE=holdout2`: a single pass (no rounds, no path proposals,
no budget file), reading limit `H2_READ` = 36 publications per question (lane first, then the
gene-anchored search of the earlier runs), second reader, list rule of 12.2 with `model2`,
K = 10; `H2_RULE_AFTER=1`, `H2_RULE_MAIN=1` and `H2_RULE_LEAD=N` add the conditions;
`H2_LANE_READ=N`, `H2_TITLE_ONLY=1` and `H2_FINDING_KIND=1` set the three later switches.
`replay_answer_step.py` has `--judged trace`, `--after`, `--main` and `--lead`, so the
conditions are compared on one run by replay (`score_disc.bash` does this and scores).
`H2_SET=custom` with `H2_DIR` and `H2_CUT` runs any slice. `extbase/make_date_questions.py`
writes the questions with the date of the tables for PaperQA2 (13.5).

The date condition uses the date of the tables. The system has this date (it is the setting
`AMG_PUBMED_AFTER` of every run since section 9), and the task is what the literature added
since that date. PaperQA2 does not get the date in the runs of sections 10 to 12, so a
comparison with the date condition also runs PaperQA2 with the date in its question (13.5).

Offline test: `tests/test_candidate_rule.py` (parts 2 to 5).

### 13.4 Questions

- **Development**: slices 2019 (22 questions, 45 items) and 2022 (33 questions, 68 items).
  Runs of `disc` on them choose the lane (`A` or `AB`), the conditions of the list and the
  reading limit. Their numbers are development numbers and prove nothing.
- **Unseen test: slice 2016** (`dataset/ADR_DataSet_2016/`, `make_temporal_holdout.py --cutoff
  2016-12-31 --gold-until 2019-12-31`): tables cut back to 2016-12-31, gold = toxicity
  associations that ClinPGx curated from publications of 2017 to 2019 for a gene that the old
  tables do not hold for the drug. 19 questions, 56 items, 14 drugs, 22 gold publications.
  The same question type, the same builder and the same filters as the two earlier slices; no
  gold publication is shared with them (their gold is from 2020 on).
  Limits, known before the run: (a) 19 questions give wide intervals, and three questions hold
  25 of the 56 items (capecitabine and hand-foot syndrome 13, contraceptives and venous
  thrombosis 6, vincristine and peripheral neuropathy 6) [count corrected on 2026-11-28: the
  capecitabine question holds 19 items and the three questions 31; see 13.8]; (b) four drug and outcome topics
  also occur in an earlier slice with other gold genes (clozapine and neutropenia, ethanol and
  alcohol abuse, vincristine and peripheral neuropathy, vincristine and neurotoxicity);
  (c) the history file of the summary annotations starts in 2014, so the 2016 copy of
  `clinicalVariants.tsv` holds 1,610 of 5,190 rows and is thinner than the real table of 2016
  was (`relationships.tsv` is cut by publication date and is not affected); (d) the model may
  know associations of 2017 to 2019 from its training data, so an LLM-only run is part of the
  test; (e) publications after 2019 are searched and read too, as on slice 2019.
  A slice 2014 (gold 2015 to 2016) was built and dropped: 8 questions, 11 items, and a table
  of 114 clinical rows.

### 13.5 Rules for the unseen test (slice 2016)

The configuration of `disc` (lane, reading limit, conditions of the list, K) is frozen in 13.7
before the first job on slice 2016 starts. Nothing is changed after a result on slice 2016 is
seen; a further change would need new questions.

Runs on slice 2016: `disc` (frozen); `iter` with the settings of `v4_test` and the first
candidate rule (the system before sections 12 and 13); LLM-only; PaperQA2 (fixed pipeline,
settings of 10.3) on the publications that `disc` read (`eq`) and retrieved (`ret`); PaperQA2
with the date of the tables in its question, on `eq`.

Measures as in sections 9 to 12 (items named of 56; genes beyond the old tables and their
confirmed share; paired cluster bootstrap over questions, B = 5,000; equal list length with
`eval_ledger_ranking.py --answer-order`).

- **F1, against the earlier system.** `disc` against `iter`: items named, and confirmed share.
  Supported for a measure when the interval of the difference is above zero.
- **F2, against PaperQA2 on the same publications.** For each of `eq` and `ret`: difference in
  items named and difference in confirmed share (`disc` minus PaperQA2). "Ahead" on a measure
  = the interval is above zero for both corpora; "behind" = below zero for at least one;
  otherwise "not separated".
- **F3, equal list length** (confirmed share and gold items among the first m genes, m = the
  number of genes of PaperQA2 per question): behind, level or ahead as in E6c.
- **Claim of an advantage over PaperQA2** only when `disc` is ahead on one measure of F2, not
  behind on the other, and not behind in F3. If the list uses the date condition, the same must
  hold against PaperQA2 with the date in its question; if it holds only against PaperQA2
  without the date, the statement is "ahead of PaperQA2 in its standard form, with the help of
  the date of the tables".
- **F4, the model alone.** The LLM-only run names how many of the 56 items; this number is
  reported beside every other one.
- With 19 questions a result "not separated" is the likely outcome for a small true
  difference; it is reported as that and not as a tie.

### 13.6 Development runs of `disc`

**Smoke test** (job 28816966, 2026-11-26 23:35 to 23:53, one full H100, three runner processes,
the first three questions of slice 2019; `results/holdout/v6_smoke/`; a check of the code and
of the cost, not a result). No failed call. Per question: lane A 29, 11 and 27 hits; lane B
24, 29 and 28 further hits, of which the judge kept 4, 0 and 2; 36 publications read (the
limit), 203 to 218 reading calls, about 16 minutes with three questions in parallel. The three
gold items of the three questions were found by lane A only, read, and listed (positions 7,
1 and 1 of lists of 8, 2 and 10 genes). The stored runs of section 11 list 1 (`single`) and 0 (`iter`) of
these three items with the first rule, and 1 and 1 with the rule of 12.6.

**Run on slice 2019** (job 28818418, 2026-11-27 03:49 to 05:28, one full H100, three runner
processes, 22 questions, no failed call; `results/holdout/v6_dev/`, `scores.md`, `funnel.md`,
`equal_list.md`; lane `AB`, 36 publications, no list condition in the run itself). Per
question: 39.1 publications retrieved, 31.5 read, lane A 15.8 hits, lane B 27.5 further hits
of which the judge kept 1.6.

Where the 45 items go (`eval_discovery.py`):

| step | items |
|---|---|
| gold publication retrieved | 27 (lane A 26, lane B 0; 15 by the lane only) |
| gold publication read | 26 |
| gene in the ledger | 27 |
| gene a candidate | 22 |
| a supporting publication judged on the outcome | 22 |
| gene in the list | 19 |

The 26 items that the list does not hold: 17 are lost in the search (11 of them are the one
publication of ethanol and alcohol abuse), 3 in the reading step, 3 because the reading step
recorded "not associated" for them (sorafenib and diarrhea), and 3 at the cut to K = 10 (two
questions with more than 20 candidates of equal confidence, cut in ledger order). Lane B gave
no gold publication on this slice, and no gene of the list with the leading-finding condition
(below) rests on a lane-B publication alone.

Scores (45 items; "genes" = named genes beyond the old tables; `iter` and `single` are the
stored runs of section 11 on the same questions):

| system | items named | genes | confirmed |
|---|---|---|---|
| `disc`, list of 12.6 with the new judge | 19 | 98 | 57 (58%) |
| `disc` + date condition (replay) | 20 | 98 | 58 (59%) |
| `disc` + main-finding condition (replay) | 14 | 67 | 47 (70%) |
| `disc` + leading-finding condition, N = 3 (replay; below) | 19 | 77 | 55 (71%) |
| `disc` + date + leading-finding (replay; date condition per publication, below) | 19 | 73 | 55 (75%) |
| `iter`, first rule (section 11) | 16 | 127 | 33 (26%) |
| `iter`, rule of 12.6 | 17 | 81 | 35 (43%) |
| `single`, first rule | 9 | 124 | 21 (17%) |
| `single`, rule of 12.6 | 9 | 76 | 19 (25%) |
| PaperQA2 on the publications that `disc` read (`eq`) | 10 | 40 | 30 (75%) |
| PaperQA2 on the publications that `disc` retrieved (`ret`) | 10 | 29 | 18 (62%) |
| PaperQA2 on `eq` with the date of the tables in its question (below) | 12 | 35 | 30 (86%) |

**Leading-finding condition (added 2026-11-27 after the run on slice 2019; `AMG_CANDIDATE_LEAD`,
`replay_answer_step.py --lead`, `H2_RULE_LEAD`).** The main-finding condition removes five
correct genes on this run: genes that a study reports in its results and not in its abstract. The reading record holds the supported genes in reading order (abstract, then
the text and the tables), so the first genes of a record are the leading results of a study.
The condition keeps a candidate when it is a main finding or one of the first N genes of an
on-question reading record, and it orders equal candidates by that position, no longer by
ledger order. Listed genes beyond the old tables by class (K = 10, no model call; `disc` =
this run, the other two = the four stored runs of section 11 on slices 2019 and 2022):

| class of a listed gene | `disc`: genes, confirmed, gold | stored `iter` runs | stored `single` runs |
|---|---|---|---|
| main finding (title or abstract) | 52, 73%, 14 | 90, 58%, 30 | 84, 54%, 28 |
| not main, one of the first 3 genes of a record | 12, 83%, 5 | 18, 56%, 5 | 17, 29%, 3 |
| not main, later in the record | 21, 14%, 1 | 36, 3%, 0 | 32, 3%, 0 |

N was chosen on these runs (gold items in the list / listed genes beyond the old tables /
confirmed share; slice 2019 `disc`, then the stored `iter` and `single` runs of slice 2019,
then those of slice 2022):

| list | 2019 `disc` | 2019 `iter` | 2019 `single` | 2022 `iter` | 2022 `single` |
|---|---|---|---|---|---|
| list of 12.6 (ties in ledger order) | 19 / 85 / 59% | 17 / 72 / 44% | 9 / 59 / 27% | 17 / 72 / 42% | 22 / 74 / 47% |
| no condition, ties in reading order | 20 / 85 / 60% | 18 / 72 / 46% | 9 / 59 / 27% | 17 / 72 / 42% | 22 / 74 / 47% |
| N = 1 | 14 / 53 / 74% | 13 / 40 / 60% | 7 / 34 / 32% | 17 / 54 / 56% | 22 / 53 / 66% |
| N = 2 | 16 / 57 / 74% | 15 / 43 / 63% | 8 / 36 / 36% | 17 / 56 / 54% | 22 / 57 / 61% |
| N = 3 | 19 / 64 / 75% | 18 / 50 / 64% | 9 / 40 / 38% | 17 / 58 / 52% | 22 / 63 / 56% |
| N = 5 | 19 / 70 / 71% | 18 / 57 / 58% | 9 / 48 / 33% | 17 / 62 / 48% | 22 / 67 / 52% |
| N = 8 | 19 / 77 / 65% | 18 / 65 / 51% | 9 / 56 / 29% | 17 / 68 / 44% | 22 / 71 / 49% |
| main finding only | 14 / 52 / 73% | 13 / 39 / 59% | 7 / 34 / 32% | 17 / 51 / 57% | 21 / 50 / 68% |

N = 3 is the smallest N at which no run lists fewer correct genes than the list of 12.6 does;
against the same list with ties in reading order it loses one item on the `disc` run. (These
counts are of the list alone; the score table above counts every gene of the answer.)

Paired differences on slice 2019, `disc` with the leading-finding condition minus the other
system (cluster bootstrap over the 22 questions, B = 5,000):

| against | items named | confirmed share |
|---|---|---|
| `iter`, first rule | +0.07 [-0.03, +0.21] | +0.45 [+0.31, +0.61] |
| `iter`, rule of 12.6 | +0.04 [-0.04, +0.16] | +0.28 [-0.00, +0.50] |
| PaperQA2 `eq` | +0.20 [+0.05, +0.40] | -0.04 [-0.24, +0.20] |
| PaperQA2 `ret` | +0.20 [+0.06, +0.39] | +0.09 [-0.20, +0.28] |

Equal list length against PaperQA2 (the first m genes of our list, m = the number of new genes
of PaperQA2 for the question): 31 genes with 87% confirmed and 9 gold items against 40 genes
with 75% and 10 gold items (`eq`; differences +0.12 [-0.10, +0.41] and -0.02 [-0.12, +0.05]);
22 genes with 86% and 10 gold items against 29 genes with 62% and 10 (`ret`; +0.24 [-0.07,
+0.47] and +0.00 [-0.07, +0.06]).

**PaperQA2 with the date of the tables in its question** (job 28843100, 6 minutes, `eq`
corpus). `extbase/make_date_questions.py` adds to each question: "The curated pharmacogenomic
tables hold the associations that were published up to <date>. Give particular attention to
genes that studies published after <date> report for this drug and this outcome." The date
helps PaperQA2: 12 items and 86% confirmed, against 10 items and 75% without it. Our system
has the date in its search in every run, so this is the stricter comparison, and it is run on
slice 2016 whatever the list uses.

**Date condition per publication (changed 2026-11-27 after this result, by replay).** The
first form asked for any later on-question publication and tested the main and leading
findings on all on-question publications; a gene of an older study that a later study only
cites passed. Now, with the date condition, the main-finding and leading-finding conditions
are tested on the later publications only: a gene is listed when a publication after the date
of the tables, on the outcome of the question, reports it as a main or leading finding.
`disc` with both conditions: 19 items, 73 genes, 75% confirmed (first form: 76 genes, 72%).
Minus PaperQA2 with the date: items +0.16 [-0.00, +0.36]; confirmed share -0.10 [-0.26,
+0.16]; equal list length 86% against 86% (+0.00 [-0.11, +0.20]) and 8 against 12 gold items
(-0.09 [-0.23, +0.00]). Minus PaperQA2 without the date: items +0.20 [+0.05, +0.40] and +0.20
[+0.06, +0.39]; confirmed share +0.00 [-0.23, +0.25] and +0.13 [-0.19, +0.33].

Several orders of the list were compared on the five development runs (correct genes among the
first one to three entries); none was better on all runs, and the differences were one or two
items. The order stays as it is.

On slice 2019 the rules of 13.5 would read: ahead of PaperQA2 on items named, not separated on
the confirmed share, level at equal list length; against PaperQA2 with the date, not separated
on any measure (the interval of the items difference touches zero). This is a development result. The lane's
query, the judge and the leading-finding condition were all made with these questions in view,
so it says that the parts work together and nothing about new questions.

**Run on slice 2022** (jobs 28818420, 05:46 to 07:31, stopped at its limit with 25 questions
done, and 28818421, 07:32 to 08:20, the other 8; the same settings as the run on slice 2019;
33 questions; 6 of 6,386 reading calls gave no valid record; `results/holdout/v6_test/`). Per
question: 38.6 publications retrieved, 31.8 read, lane A 14.5 hits, lane B 26.8 further hits of
which the judge kept 2.1.

Where the 68 items go:

| step | items |
|---|---|
| gold publication retrieved | 57 (lane A 30, lane B 22; 33 by the lane only) |
| gold publication read | 51 |
| gene in the ledger | 45 |
| gene a candidate | 41 |
| a supporting publication judged on the outcome | 39 |
| gene in the list | 35 |

The 33 items that the list does not hold, by the first step that lost them: 11 in the search,
6 found and not read, 8 in the reading step, 2 not a candidate, 2 at the judge, 4 at the cut to
K = 10. On this slice lane B matters: of the 36 items in the list with the two conditions, 13
come from a publication that only lane B found (10 of them are one study of vincristine), 7
from one that only lane A found, 16 from one that the gene-anchored search found too.

Scores (68 items; `iter` and `single` are the stored runs of section 11 on the same questions):

| system | items named | genes | confirmed |
|---|---|---|---|
| `disc`, list of 12.6 with the new judge | 35 | 127 | 47 (37%) |
| `disc` + date condition (replay) | 36 | 112 | 48 (43%) |
| `disc` + main-finding condition (replay) | 35 | 88 | 45 (51%) |
| `disc` + leading-finding condition, N = 3 (replay) | 35 | 102 | 46 (45%) |
| `disc` + date + leading-finding (replay) | 36 | 94 | 47 (50%) |
| `disc` + date + main-finding (replay) | 36 | 83 | 46 (55%) |
| `iter`, first rule (section 11) | 20 | 164 | 42 (26%) |
| `iter`, rule of 12.6 | 18 | 75 | 32 (43%) |
| `single`, first rule | 19 | 169 | 34 (20%) |
| `single`, rule of 12.6 | 22 | 80 | 35 (44%) |

`disc` with date + leading-finding minus the stored runs (paired, 33 questions, B = 5,000):
items +0.24 [-0.07, +0.47] (`iter`, first rule) and +0.21 [-0.12, +0.46] (`single`, rule of
12.6); confirmed share +0.24 [+0.06, +0.44] and +0.06 [-0.12, +0.27]. The item intervals are
wide because one question holds 10 of the 36 items.

The conditions on the two slices together: date + leading-finding loses no item on either
slice (19 and 36 against 19 and 35 without a condition) and raises the confirmed share from
58% to 75% and from 37% to 50%. The main-finding condition gives a higher share on slice 2022
and loses 5 of 19 items on slice 2019. N of the leading-finding condition: on slice 2022 every
N keeps the 35 items (list alone: N = 1 82 genes with 54% confirmed, N = 3 93 genes with 48%);
N = 3 stays, because slice 2019 needs it. Listed genes beyond the old tables by class on the
two `disc` runs together: main finding 131 genes, 63% confirmed, 49 correct; not main and one of
the first 3 of a record 26, 42%, 5; later in a record 46, 9%, 1.

**Two defects of the reading queue, found on this run (no model call).**

1. *The lane takes the reading places.* The queue was: the lane's publications, then the ones
   of the gene-anchored search, 36 in all. With 30 results per lane query the lane fills the
   queue for a drug with much literature (9 of 33 questions with 30 or more lane publications).
   For irinotecan and neutropenia the gold publication (5 items) was the second hit of the
   gene-anchored search and was not read. The queue of every question was built again from the
   stored evidence log (it equals the stored reading order for all 55 questions of the two
   runs), and other queue rules were applied to it; counted: items whose gold publication is
   among the 36 read.

   | queue rule | slice 2019 (46 gene-publication pairs) | slice 2022 (68) |
   |---|---|---|
   | as run (lane first) | 26 | 52 |
   | lane at most 27 | 26 | 57 |
   | lane at most 24 | 26 | 57 |
   | lane at most 21 | 27 | 56 |
   | lane at most 18 | 24 | 43 |
   | lane and other publications in turn, 2 to 1 | 26 | 57 |
   | lane and other publications in turn, 1 to 1 | 24 | 43 |
   | lane first, limit 48 | 27 | 57 |
   | every retrieved publication | 27 | 57 |

   A limit of 24 for the lane (`AMG_DISCOVERY_READ_MAX=24`, `H2_LANE_READ=24`) reads every
   retrieved gold publication of slice 2022 at no added cost and leaves the gene-anchored search
   the 12 places that it had as its whole reading limit in the earlier system. Below 21 the
   lane loses its own gold publications.
2. *A publication without an abstract.* 29 of the 1,531 publications that the two runs read
   have no abstract in PubMed and no full text in PMC (letters, editorials). They took 36
   reading places and gave no record. One is a gold publication (sulfasalazine, "Association of
   HLA-A*11:01, HLA-B*39:01, and HLA-B*56:03 with salazosulfapyridine-induced cutaneous adverse
   drug reactions"). With `AMG_DIGEST_TITLE_ONLY=1` (`H2_TITLE_ONLY=1`) the title of such a
   publication is read as its text.

Left as they are: the reading losses on abstracts (valproic acid: the abstract names four
genes, the record holds one; four items of publications of which only the abstract was read,
and for three of them the abstract does not name the gene) and symbols that are aliases
(`GARS` for `GARS1`, `NRF2`). A third defect, the evidence kind of a finding, is below. The reading record now
holds `findings_no_direction` (gene results whose word is neither "associated" nor a negation;
they were dropped without a trace before), a record only.

**List length K, checked by replay on the two runs with date + leading-finding.** With the two
conditions an answer names 6 genes on average and K = 10 cuts the list of four of the 55
questions.

| K | slice 2019: items, genes, confirmed | slice 2022 |
|---|---|---|
| 10 | 19, 73, 75% | 36, 94, 50% |
| 15 | 19, 79, 77% | 39, 102, 49% |
| 20 | 21, 84, 77% | 39, 102, 49% |

The genes that K = 10 cuts are confirmed at the rate of the ones it keeps (13 of 19), because
the conditions and no longer the confidence order decide what is listed. Both gains come from
questions on vincristine (one many-gene study each). Stated plainly: when this was looked at,
limit (a) of 13.4 was known, that one question of slice 2016 has 13 items.

**PaperQA2 on the publications of the slice-2022 run** (job 28850125, 47 minutes, one full
H100; corpora `v6_test_disc_eq` with 697 publications, 431 with full text, and
`v6_test_disc_ret` with 1,252; all four question sets in one job, `EQ_RUNS` entries with a
fourth field `date`). 68 items:

| system | items named | genes | confirmed |
|---|---|---|---|
| `disc` + date + leading-finding, K = 10 | 36 | 94 | 47 (50%) |
| `disc` + date + leading-finding, K = 20 | 39 | 102 | 50 (49%) |
| PaperQA2, publications read (`eq`) | 25 | 56 | 30 (54%) |
| PaperQA2, publications retrieved (`ret`) | 26 | 63 | 33 (52%) |
| PaperQA2 `eq`, date in the question | 24 | 56 | 31 (55%) |
| PaperQA2 `ret`, date in the question | 36 | 67 | 41 (61%) |

`disc` with K = 20 minus PaperQA2 (paired, 33 questions, B = 5,000; the same four orders):
items +0.21 [-0.06, +0.46], +0.19 [-0.06, +0.44], +0.22 [-0.02, +0.47], +0.04 [-0.08, +0.18];
confirmed share -0.05 [-0.18, +0.11], -0.03 [-0.19, +0.14], -0.06 [-0.21, +0.09], -0.12 [-0.25,
+0.01]. Equal list length (first m genes of our list): correct genes 21 against 25 (-0.06
[-0.12, -0.01]), 23 against 26, 21 against 24, 32 against 36 (-0.06 [-0.16, +0.02]); confirmed
share +0.04, +0.07, +0.03, +0.02, every interval with zero inside.

With the date in its question and every retrieved publication, PaperQA2 names all 13 genes of
the one vincristine study and reaches 36 items; on the other 32 questions it names 23 and our
list 26. The four correct genes that PaperQA2 `eq` has more at equal list length are: one that
our ledger did not make a candidate (`KCNAB1`, the evidence-kind defect below), one that the
reading step recorded as not associated, one reading loss on an abstract, and one that our
list holds in third place behind a confirmed gene.

The same comparison on slice 2019 with K = 20 (21 items, 84 genes, 77% confirmed): items +0.24
[+0.08, +0.45] (`eq`), +0.24 [+0.09, +0.44] (`ret`), +0.20 [+0.07, +0.40] (`eq` with the date);
confirmed share +0.02, +0.15, -0.08, every interval with zero inside; equal list length level.

On the two development slices the rules of 13.5 would read: slice 2019 ahead of PaperQA2 on
items named, also with the date in its question, not separated on the confirmed share, level at
equal list length; slice 2022 not separated on both measures (the item difference has the same
sign) and behind in correct genes at equal list length against `eq`. Both are development
results.

**Third defect: the evidence kind of a finding.** The ledger halves the weight of a claim when
the publication is rated as an expression or protein-marker study, and the rating is one vote
over the text parts of the publication. A study of plasma proteins and of one variant
(bevacizumab and hypertension, `KCNAB1` rs6770663, named in the title) was rated a
protein-marker study, so its variant result made no candidate. With `AMG_FINDING_KIND=1`
(`H2_FINDING_KIND=1`) a gene result with a variant is germline evidence. Simulated on the
stored ledgers of the two runs (the candidate flag set for a gene with such a result and a
study weight of 0.8 or more, then the replay): 3 further candidates on each slice; in the
list with the two conditions one more gene on slice 2022, the correct one (40 of 68 items at
K = 20), and no change on slice 2019.

**Check run of the two reading switches on slice 2019** (job 28847477, 47 minutes; the 9
questions whose queue changes with a lane limit of 24, run again with `H2_LANE_READ=24`,
`H2_TITLE_ONLY=1` and the two list conditions set in the run; `results/holdout/v6b_dev/rerun/`;
`merge_rerun.py` joins them with the 13 other questions of the first run into
`results/holdout/v6b_dev/disc.jsonl`).

- The list that the run made with the conditions equals the replay of the same conditions on
  its rows for 9 of 9 questions, and the reading order equals the simulated queue for 9 of 9.
- **The search of PubMed is not stable.** The first run and this run got different lane
  results for the same query a few hours apart: 81% of the lane-A hits in common, 80% of all
  retrieved publications, 66% of the publications read. Four identical `esearch` calls with
  `sort=relevance`, seconds apart, gave three different lists of 30 (21 and 22 of 30 in
  common; the query has 70 hits); `sort=pub_date` gave the same list twice. So a run reads a
  partly random choice of the hits whenever a query has more hits than are taken, and two runs
  of one configuration differ. On these 9 questions: the same 4 correct genes in both runs;
  21 list genes in common of 26 and 29. Also the judge changes with its batch (one
  publication judged on the question in one run and not in the other), and one publication
  got a different reading record.
- Consequences. (1) A difference of a few items between two runs is not evidence for a
  setting; the settings of 13.7 rest on comparisons inside one run (replays, the queue
  simulation). (2) PaperQA2 on the publications of a run is not affected: it reads the stored
  publications of that run. (3) The comparison of `disc` with `iter` on slice 2016 holds this
  variation on both sides.
- The merged file against the first run (date + leading-finding, K = 10): 19 items in both, 75
  genes with 69% confirmed against 73 with 75%. The publications that were read only because
  of the limit gave 5 listed genes, none confirmed (clozapine `SLCO1B7` and
  `SLCO1B3-SLCO1B7`; mercaptopurine `HLA-A`, `HLA-B`, `HLA-DPB1`) and no gold publication; the
  other changes come from the different search results and judgements. So on slice 2019 the limit costs
  some confirmed share and gains nothing; its reason is slice 2022 (table above).
- Title-only reading gave 3 records in the 9 questions. One has two genes that the title does
  not name (a title on allele testing for allopurinol gave `HLA-B` and `HLA-A`): with one line
  of text the model answers from what it knows. Added after this run: a title-only record
  keeps a gene only when the title names it ("DRB1" counts for `HLA-DRB1`).
- `findings_no_direction`: 11 dropped results against 2,251 kept (4 "possible_association", 3
  "earlier_work", 1 "protective", others once). The filter is not a relevant loss.

**Check run on slice 2022** (job 28850135, 57 minutes; the 11 questions whose queue changes,
the same switches as the check run on slice 2019; `results/holdout/v6b_test/rerun/`, merged
with the 22 other questions into `results/holdout/v6b_test/disc.jsonl`).

- The list of the run equals the replay for 11 of 11 questions; the reading order equals the
  simulated queue for 11 of 11. Three title-only records, each with genes that the title names.
- Search results against the first run: 84% of the lane-A hits in common, 80% of the retrieved
  publications, 67% of the publications read. Four gold publications show the size of this
  variation: irinotecan and neutropenia, not in the lane in the first run and second in the
  lane in this run; rivaroxaban and hemorrhage, sixth in the lane and then not found at all;
  azathioprine and leukopenia, place 22 and then place 26 of the lane; bevacizumab and
  hypertension, fifth in the lane and then found by the gene-anchored search only.
- Merged file against the first run (date + leading-finding): 41 items, 91 genes, 54%
  confirmed against 36, 94, 50% at K = 10; 44, 99, 53% against 39, 102, 49% at K = 20. By
  question: irinotecan +5 and cisplatin +2 (search and reading of this run), azathioprine -1
  (place 26 of the lane, behind the limit of 24), rivaroxaban -1 (not found). The paired
  difference of the two runs is +0.07 [-0.06, +0.25] in items: two runs of the system differ
  by as much as some of the settings compared above.
- What the limit of 24 did in the two draws of the search on slice 2022: first run (simulated)
  five items more; this run one gold publication read because of it and one lost to it.
  The limit stays: it keeps 12 places for the gene-anchored search, which holds gold
  publications that the lane does not (33 of the 57 retrieved items of the first run came from
  the lane only, 24 from the gene-anchored search or from both).
- `findings_no_direction`: 30 dropped results against 2,137 kept (18 "earlier_work", 11
  "unknown").

A search that is stable from call to call (every hit of a query, an order made locally) is
the next change that this system needs. It is not made before the test: it changes which
publications both our system and PaperQA2 get, not how our system turns them into a list, and
it would need full development runs.

### 13.7 Frozen configuration for slice 2016 (written 2026-11-27, before the first job on it)

Chosen on slices 2019 and 2022 only (13.6). No question, gold item or publication of slice 2016
was run or looked at; known of it were the counts of 13.4, among them that one question holds
13 of the 56 items [19; the count of 13.4 was wrong, see 13.8].

**`disc` (the system under test).**

| setting | value | chosen because (13.6) |
|---|---|---|
| search lane | `AB`, 30 results per query | lane B gave 13 of the 36 listed items of slice 2022 and none on slice 2019 |
| reading limit | 36 publications per question | unchanged since the smoke test |
| lane's part of the reading queue | at most 24, then the gene-anchored search, then the lane's other hits (`H2_LANE_READ=24`) | queue simulation: every retrieved gold publication of slice 2022 is read (57 against 52), no loss on slice 2019 |
| publication without an abstract | read from its title; a gene stays only when the title names it (`H2_TITLE_ONLY=1`) | 36 reading places of the two runs gave no record; one gold publication among them |
| evidence kind | of the finding (`H2_FINDING_KIND=1`) | one correct gene more and no other new gene in the lists of the two runs (simulation) |
| reading step | second reader (`H2_READER=v2`) | section 11 |
| judge | `model2` (title, endpoint, abstract) | 13.3 |
| list | rule of 12.2 + date condition (2016-12-31) + leading-finding condition with N = 3, set in the run (`H2_RULE_AFTER=1`, `H2_RULE_LEAD=3`) | no item lost on either slice; confirmed share 58% to 75% and 37% to 50% |
| list length | K = 20 (`H2_K=20`) | with the two conditions K = 10 cuts 4 of 55 lists; the genes it cuts are confirmed at the rate of the kept ones (5 more correct genes) |
| model, parallel work | Qwen2.5-14B, context 32,768, 8 slots, 3 runner processes with 6 workers each | as in every run of section 13 |

```bash
C=BENCH_STAGE=holdout2,H2_SET=custom,H2_DIR=dataset/ADR_DataSet_2016,H2_CUT=2016-12-31,H2_OUT=results/holdout/v7_2016,H2_READER=v2,H2_SHARDS=3,H2_WORKERS=6,OLLAMA_NUM_PARALLEL=8,OLLAMA_CONTEXT_LENGTH=32768
sbatch --export=ALL,$C,H2_CONDS=disc+llmonly,H2_K=20,H2_LANE_READ=24,H2_TITLE_ONLY=1,H2_FINDING_KIND=1,H2_RULE_AFTER=1,H2_RULE_LEAD=3 --gres=gpu:h100:1 --time=02:15:00 run_bench_alliance.bash
sbatch --dependency=afterany:<job above> --export=ALL,$C,H2_CONDS=iter,H2_ROUNDS=2,H2_K=10 --gres=gpu:h100:1 --time=02:00:00 run_bench_alliance.bash
```

(Limits of 2 h 15 and 2 h: a shorter job starts sooner. 19 questions need about 1 h 30 for
`disc` and 1 h 25 for `iter`; a job that reaches its limit is continued by a second one.)

**The other runs.** `llmonly`: the model alone (rule F4). `iter`: the settings of `v4_test`
(two rounds, first candidate rule, K = 10, second reader), the system before sections 12 and
13; it runs after `disc`, because two searching runs at one time pass the request limit of
NCBI. PaperQA2: fixed pipeline with the settings of 10.3 on the publications that `disc` read
(`eq`) and retrieved (`ret`), each with the plain question and with the date sentence of
`extbase/make_date_questions.py` (2016-12-31). The dated run on `ret` is added to the plan of
13.5: on slice 2022 it was the strongest form of PaperQA2.

**Scoring.** `K=20 K2=10 bash score_disc.bash dataset/ADR_DataSet_2016 2016-12-31
results/holdout/v7_2016 iter=results/holdout/v7_2016/iter.jsonl
llmonly=results/holdout/v7_2016/llmonly.jsonl`. The rules of 13.5 are read on the row `disc`,
the answer as the run made it. The list uses the date condition, so a claim of an advantage
over PaperQA2 needs F2 and F3 against the two runs with the date in the question; if it holds
only against the two runs without the date, the statement is the weaker one of 13.5.

**Stated before the run.**

- One run counts: the first complete run of each condition. PubMed's relevance order is not
  stable (13.6), so a second run would differ; no run is repeated to get another result. A job
  that stops is continued with the same settings (the runs resume).
- Checks without consequence for the rules: the list of the run against the replay of the same
  conditions on its rows (they must be equal); the reading order against the simulated queue.
- Rows that are reported beside the main one and decide nothing: the same list at K = 10; the
  list with no condition, with the leading-finding condition alone, and with date +
  main-finding (replays).
- Expected, from the two development slices: more items than PaperQA2 without the date; the
  confirmed share not separated; PaperQA2 with the date and all retrieved publications close
  to our list; equal list length level or slightly behind. With 19 questions and three
  questions that hold 25 of the 56 items, "not separated" is the likely reading of most rules.

### 13.8 Result on slice 2016 (2026-11-28)

**Runs** (`results/holdout/v7_2016/`; code at commit 334b074 for the two runs of our system).

| run | job | time | note |
|---|---|---|---|
| `disc`, then the model alone | 28857759 | 2026-11-28 00:57 to 02:26 (14 h 43 in the queue) | 19 questions each, no failed call; 666 publications read, 3,866 reading calls |
| `iter` (earlier system) | 28857760 | 05:27 to 06:45 | 19 questions, 1 reading call without a record |
| PaperQA2, four question sets | 28935008 | 05:15 to 05:47 | corpora `v7_2016_disc_eq` (415 publications) and `v7_2016_disc_ret` (913) |

One change after 13.7 and before any PaperQA2 run on the slice: `extbase/build_equal_corpus.py
--titles` writes a file with the title for a publication that has no abstract and no full text
(4 in `eq`, 11 in `ret`), because our run reads such a title. PaperQA2 gets more with it.

The checks of 13.7: the list that the run made equals the replay of the same conditions for
19 of 19 questions; the reading order equals the simulated queue for 19 of 19 (13 questions
had more than 24 lane publications).

**Scores** (56 items; "genes" = named genes beyond the old tables; `scores.md`).

| system | items named | questions with an item | genes | confirmed |
|---|---|---|---|---|
| `disc` (frozen configuration) | 10 | 9 of 19 | 79 | 31 (39%) |
| `iter` (the system before sections 12 and 13) | 9 | 4 of 19 | 87 | 22 (25%) |
| model alone | 1 | 1 of 19 | 13 | 2 (15%) |
| PaperQA2, publications read (`eq`) | 3 | 3 of 19 | 37 | 16 (43%) |
| PaperQA2, publications retrieved (`ret`) | 6 | 6 of 19 | 23 | 10 (43%) |
| PaperQA2 `eq`, date in the question | 6 | 6 of 19 | 29 | 20 (69%) |
| PaperQA2 `ret`, date in the question | 5 | 5 of 19 | 33 | 21 (64%) |

`disc` minus the other system (paired cluster bootstrap over the 19 questions, B = 5,000):

| against | items named | confirmed share |
|---|---|---|
| `iter` | +0.02 [-0.20, +0.26] | +0.14 [-0.07, +0.28] |
| model alone | +0.16 [+0.07, +0.34] | +0.24 [-0.04, +0.50] |
| PaperQA2 `eq` | +0.12 [+0.05, +0.29] | -0.04 [-0.26, +0.28] |
| PaperQA2 `ret` | +0.07 [-0.02, +0.20] | -0.04 [-0.27, +0.12] |
| PaperQA2 `eq`, date | +0.07 [-0.00, +0.22] | -0.30 [-0.44, -0.04] |
| PaperQA2 `ret`, date | +0.09 [-0.00, +0.22] | -0.24 [-0.45, +0.03] |

Equal list length (`equal_list.md`; the first m genes of our list against the m genes of
PaperQA2):

| against | our m genes, confirmed | PaperQA2 | confirmed share, difference | correct genes | difference |
|---|---|---|---|---|---|
| `eq` | 34, 50% | 37, 43% | +0.07 [-0.03, +0.23] | 6 against 3 | +0.05 [+0.00, +0.17] |
| `ret` | 22, 36% | 23, 43% | -0.07 [-0.30, +0.10] | 5 against 6 | -0.02 [-0.08, +0.00] |
| `eq`, date | 29, 62% | 29, 69% | -0.07 [-0.13, +0.00] | 6 against 6 | +0.00 [-0.03, +0.07] |
| `ret`, date | 32, 56% | 33, 64% | -0.07 [-0.30, +0.06] | 6 against 5 | +0.02 [-0.06, +0.09] |

**The rules of 13.5.**

- **F1, against the earlier system: not supported.** Items +0.02 with an interval from -0.20
  to +0.26; confirmed share +0.14 with zero inside the interval. `disc` finds the gold
  publication for 18 items against 6, and names an item in 9 questions against 4; `iter` gets
  7 of its 9 items in two questions, and 2 of them (contraceptives, `ABO` and `F11`) from a
  publication on another condition that the judge of `disc` puts off the question.
- **F2, against PaperQA2 on the same publications.**
  Without the date in its question: items ahead on `eq` and not on `ret`, so by the rule (both
  corpora) *not separated*; confirmed share *not separated*.
  With the date in its question: items *not separated* (both intervals touch zero); confirmed
  share *behind* (the interval is below zero on `eq`; 39% against 69% and 64%).
- **F3, equal list length: level.** Every interval holds zero.
- **Claim of an advantage over PaperQA2: not supported.** Our list names more items in every
  comparison (10 against 3 to 6) and it does so with more genes (79 against 23 to 37); at
  equal list length the two are level. When PaperQA2 knows the date of the tables, as our
  system does, its list has a higher confirmed share than ours.
- **F4, the model alone: 1 of 56 items.** The items are not in the model's memory.

**A wrong count in 13.4 and 13.7.** They say that the capecitabine question holds 13 items
and that three questions hold 25 of the 56. The question file holds 19 and 31; it was not
changed after 13.4 was written (commit 6cde2e6), the count in the text was wrong. The two
passages keep their text with a note. For the rules this changes nothing; it makes the
intervals wider than was said, and the list length of 20 (13.7) could have held all 19.

**Against what was expected in 13.7.** More items than PaperQA2 without the date: yes as a
count, with the interval above zero on one corpus of two. Confirmed share not separated: yes
without the date; with the date our list is behind, which the development slices did not show
(there the differences were -0.06 to -0.12 with zero inside). Equal list length level: yes.

**Rows that decide nothing (replays on the run, as stated in 13.7).**

| list | items | genes | confirmed | confirmed share minus `disc` |
|---|---|---|---|---|
| no condition | 10 | 128 | 31 (24%) | -0.15 [-0.25, -0.04] |
| date condition | 10 | 118 | 31 (26%) | -0.13 [-0.21, -0.03] |
| leading-finding condition | 10 | 83 | 31 (37%) | -0.02 [-0.06, +0.00] |
| date + leading-finding, K = 10 | 10 | 69 | 26 (38%) | -0.02 [-0.03, +0.02] |
| date + main-finding | 10 | 66 | 30 (45%) | +0.06 [+0.01, +0.12] |

The two list conditions do on unseen questions what they did on the development slices: the
same items with 79 genes in place of 128, and a confirmed share of 39% in place of 24%.

**Where the 46 other items are lost** (`funnel.md`): 36 in the search (18 of them one study
of capecitabine and hand-foot syndrome, 6 of contraceptives and venous thrombosis), 2 found
and not read, 5 in the reading step, 3 not a candidate. The gold publication is retrieved for
18 of 56 items, 17 of them by lane A and none by lane B. On this slice the search window is nine years
(2017 to 2026) and the gold publications are of its first three years.

**What the three slices say together.**

- Supported on unseen questions: the list conditions raise the confirmed share with no loss
  of items (rows above; the interval of the difference is above zero).
- Supported on development data only: the search lane finds more gold publications (27 against
  15 to 21 of 45; 57 against 27 of 68; on slice 2016 18 against 6) and `disc` names more items
  than the earlier system on slices 2019 and 2022; on slice 2016 the item difference is +0.02.
- Not supported: an advantage over PaperQA2 on the same publications. Our system names more
  genes and with them more correct ones; per listed gene it is level with PaperQA2, and behind
  PaperQA2 when the date of the tables is in its question.
- A limit of every run: the relevance order of PubMed is not stable (13.6).

No further change is made on these questions. The three gold windows of the ClinPGx download
(2017 to 2019, 2020 to 2022, 2023 on) are used; a further test needs new gold, for instance
the associations that ClinPGx added after the download of 2026-07-05.
