# One-off analysis scripts (kept for the record)

These scripts made numbers that `docs/EXPERIMENT_LOG.md` reports. They are not part of the
pipeline. They were run on the Nibi login node and hold fixed paths of that cluster
(`/scratch/kashi77/...`); change the paths at the top of a script before a new run.

## `step11_offline/` (experiment log, step 11: full hit list with a local order)

| file | what it does |
|---|---|
| `gold_anatomy.py` -> `gold_anatomy_rows.json` | measurement M1: where the gold gene stands in the text of its publication (title or abstract, PMC full text only, no text) |
| `gwas_cat2.py` -> `gwas_cat_v2.json` | measurement M2: gold publications and genes in the GWAS Catalog (API v2) |
| `cands.py`, `wide.py` -> `wide_sets.json`, `wide_rows.json` | the full hit sets of the two lane queries of every question (PubMed, sort by date) |
| `fetch_abs.py` -> `wide_abs.jsonl` (27 MB, in the transfer archive, not in git) | title and abstract of the 13,571 publications of the hit sets |
| `medcpt_score.py` -> `medcpt_scores.json` | MedCPT cross-encoder score of every (question, publication) pair (CPU job) |
| `rank_eval.py` | gold publication among the first N of the full list: by date, BM25, word score (`lane_rank.py`), MedCPT |

## `step12_audit/`

`paperqa_access_audit.py <run> <slice folder>`: per question, what PaperQA2 gets against what our
run gets (publications, characters, evidence chunks, sources cited, gold publication in its
corpus and in its evidence). Needs the PaperQA2 corpora under
`/scratch/kashi77/ext_baselines/holdout_equal/` (`extbase/build_equal_corpus.py` builds them again).
