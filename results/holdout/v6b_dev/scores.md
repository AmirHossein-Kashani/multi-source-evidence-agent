# Condition `disc`: results/holdout/v6b_dev (docs/HOLDOUT_PLAN.md section 13)

`disc` = the run as it was made (its settings: disc.settings.env). The `disc_*` rows are the same run with
the list made again by replay: `plain` = no condition, `after` = the date condition (2019-12-31), `main` = the
main-finding condition, `lead` = the leading-finding condition (main finding or one of the first 3 genes
of a reading record). `paperqa_eq_disc` and `paperqa_ret_disc` = PaperQA2 on the publications that the run
read and retrieved; `_date` = with the date of the tables in its question.

## Temporal hold-out: 22 questions, 45 gold items (cut-off 2019-12-31)

| system | questions | items named | in fields | in ledger | ledger candidate | questions with a named item | gold paper retrieved | gold paper read | genes/answer | beyond old tables | confirmed by 2026 tables |
|---|---|---|---|---|---|---|---|---|---|---|---|
| disc | 22 | 19/45 (42%) | 19/45 (42%) | 27/45 (60%) | 21/45 (47%) | 12/22 | 28/45 (62%) | 28/45 (62%) | 6.4 | 77 | 53 (69%) |
| disc_plain | 22 | 18/45 (40%) | 18/45 (40%) | 27/45 (60%) | 21/45 (47%) | 12/22 | 28/45 (62%) | 28/45 (62%) | 7.0 | 89 | 52 (58%) |
| disc_after | 22 | 19/45 (42%) | 19/45 (42%) | 27/45 (60%) | 21/45 (47%) | 12/22 | 28/45 (62%) | 28/45 (62%) | 6.9 | 88 | 53 (60%) |
| disc_main | 22 | 15/45 (33%) | 15/45 (33%) | 27/45 (60%) | 21/45 (47%) | 11/22 | 28/45 (62%) | 28/45 (62%) | 6.0 | 69 | 45 (65%) |
| disc_after_main | 22 | 15/45 (33%) | 15/45 (33%) | 27/45 (60%) | 21/45 (47%) | 11/22 | 28/45 (62%) | 28/45 (62%) | 5.9 | 66 | 45 (68%) |
| disc_lead | 22 | 19/45 (42%) | 19/45 (42%) | 27/45 (60%) | 21/45 (47%) | 12/22 | 28/45 (62%) | 28/45 (62%) | 6.5 | 79 | 52 (66%) |
| disc_after_lead | 22 | 19/45 (42%) | 19/45 (42%) | 27/45 (60%) | 21/45 (47%) | 12/22 | 28/45 (62%) | 28/45 (62%) | 6.3 | 75 | 52 (69%) |
| disc_after_lead_k20 | 22 | 21/45 (47%) | 21/45 (47%) | 27/45 (60%) | 21/45 (47%) | 13/22 | 28/45 (62%) | 28/45 (62%) | 6.8 | 86 | 61 (71%) |
| first_run_after_lead | 22 | 19/45 (42%) | 19/45 (42%) | 27/45 (60%) | 22/45 (49%) | 12/22 | 27/45 (60%) | 26/45 (58%) | 6.2 | 73 | 55 (75%) |
| first_run_plain | 22 | 19/45 (42%) | 19/45 (42%) | 27/45 (60%) | 22/45 (49%) | 13/22 | 27/45 (60%) | 26/45 (58%) | 7.4 | 98 | 57 (58%) |

## Item recall (named), cluster bootstrap over questions, B=5000; paired difference to `disc_after_lead`

| system | recall | 95% interval | difference to reference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|
| disc | 0.42 | [0.19, 0.73] | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_plain | 0.40 | [0.19, 0.69] | -0.02 | [-0.08, +0.00] | 0.718 |
| disc_after | 0.42 | [0.20, 0.73] | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_main | 0.33 | [0.16, 0.58] | -0.09 | [-0.18, -0.02] | 0.024 |
| disc_after_main | 0.33 | [0.16, 0.59] | -0.09 | [-0.18, -0.02] | 0.027 |
| disc_lead | 0.42 | [0.20, 0.72] | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_lead | 0.42 | [0.20, 0.72] | (reference) | | |
| disc_after_lead_k20 | 0.47 | [0.24, 0.76] | +0.04 | [+0.00, +0.15] | 0.715 |
| first_run_after_lead | 0.42 | [0.21, 0.74] | +0.00 | [+0.00, +0.00] | 1.000 |
| first_run_plain | 0.42 | [0.20, 0.73] | +0.00 | [-0.07, +0.07] | 1.000 |

## Paired differences to `disc_after_lead` (cluster bootstrap over questions, B=5000)

| system | measure | system | reference | difference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|---|
| disc | named, item recall (main measure) | 0.42 | 0.42 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc | named, per-question recall | 0.52 | 0.52 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc | in ledger, item recall | 0.60 | 0.60 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc | ledger candidate, item recall | 0.47 | 0.47 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc | gold paper retrieved | 0.62 | 0.62 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc | genes beyond the old tables, confirmed share | 0.69 | 0.69 | -0.01 | [-0.03, +0.01] | 0.821 |
| disc | genes beyond the old tables, per question | 3.50 | 3.41 | +0.09 | [+0.00, +0.23] | 0.235 |
| disc_plain | named, item recall (main measure) | 0.40 | 0.42 | -0.02 | [-0.08, +0.00] | 0.702 |
| disc_plain | named, per-question recall | 0.50 | 0.52 | -0.02 | [-0.07, +0.00] | 0.702 |
| disc_plain | in ledger, item recall | 0.60 | 0.60 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_plain | ledger candidate, item recall | 0.47 | 0.47 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_plain | gold paper retrieved | 0.62 | 0.62 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_plain | genes beyond the old tables, confirmed share | 0.58 | 0.69 | -0.11 | [-0.22, -0.00] | 0.032 |
| disc_plain | genes beyond the old tables, per question | 4.05 | 3.41 | +0.64 | [+0.09, +1.45] | 0.008 |
| disc_after | named, item recall (main measure) | 0.42 | 0.42 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after | named, per-question recall | 0.52 | 0.52 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after | in ledger, item recall | 0.60 | 0.60 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after | ledger candidate, item recall | 0.47 | 0.47 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after | gold paper retrieved | 0.62 | 0.62 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after | genes beyond the old tables, confirmed share | 0.60 | 0.69 | -0.09 | [-0.20, +0.00] | 0.092 |
| disc_after | genes beyond the old tables, per question | 4.00 | 3.41 | +0.59 | [+0.05, +1.36] | 0.025 |
| disc_main | named, item recall (main measure) | 0.33 | 0.42 | -0.09 | [-0.18, -0.02] | 0.022 |
| disc_main | named, per-question recall | 0.45 | 0.52 | -0.07 | [-0.15, -0.01] | 0.022 |
| disc_main | in ledger, item recall | 0.60 | 0.60 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_main | ledger candidate, item recall | 0.47 | 0.47 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_main | gold paper retrieved | 0.62 | 0.62 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_main | genes beyond the old tables, confirmed share | 0.65 | 0.69 | -0.04 | [-0.10, +0.02] | 0.174 |
| disc_main | genes beyond the old tables, per question | 3.14 | 3.41 | -0.27 | [-0.55, +0.00] | 0.063 |
| disc_after_main | named, item recall (main measure) | 0.33 | 0.42 | -0.09 | [-0.19, -0.02] | 0.024 |
| disc_after_main | named, per-question recall | 0.45 | 0.52 | -0.07 | [-0.15, -0.01] | 0.024 |
| disc_after_main | in ledger, item recall | 0.60 | 0.60 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_main | ledger candidate, item recall | 0.47 | 0.47 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_main | gold paper retrieved | 0.62 | 0.62 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_main | genes beyond the old tables, confirmed share | 0.68 | 0.69 | -0.01 | [-0.05, +0.03] | 0.468 |
| disc_after_main | genes beyond the old tables, per question | 3.00 | 3.41 | -0.41 | [-0.59, -0.23] | 0.000 |
| disc_lead | named, item recall (main measure) | 0.42 | 0.42 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_lead | named, per-question recall | 0.52 | 0.52 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_lead | in ledger, item recall | 0.60 | 0.60 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_lead | ledger candidate, item recall | 0.47 | 0.47 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_lead | gold paper retrieved | 0.62 | 0.62 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_lead | genes beyond the old tables, confirmed share | 0.66 | 0.69 | -0.04 | [-0.08, +0.00] | 0.256 |
| disc_lead | genes beyond the old tables, per question | 3.59 | 3.41 | +0.18 | [+0.00, +0.50] | 0.256 |
| disc_after_lead_k20 | named, item recall (main measure) | 0.47 | 0.42 | +0.04 | [+0.00, +0.15] | 0.723 |
| disc_after_lead_k20 | named, per-question recall | 0.55 | 0.52 | +0.03 | [+0.00, +0.09] | 0.723 |
| disc_after_lead_k20 | in ledger, item recall | 0.60 | 0.60 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_lead_k20 | ledger candidate, item recall | 0.47 | 0.47 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_lead_k20 | gold paper retrieved | 0.62 | 0.62 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_lead_k20 | genes beyond the old tables, confirmed share | 0.71 | 0.69 | +0.02 | [+0.00, +0.03] | 0.295 |
| disc_after_lead_k20 | genes beyond the old tables, per question | 3.91 | 3.41 | +0.50 | [+0.00, +1.45] | 0.256 |
| first_run_after_lead | named, item recall (main measure) | 0.42 | 0.42 | +0.00 | [+0.00, +0.00] | 1.000 |
| first_run_after_lead | named, per-question recall | 0.52 | 0.52 | +0.00 | [+0.00, +0.00] | 1.000 |
| first_run_after_lead | in ledger, item recall | 0.60 | 0.60 | +0.00 | [-0.07, +0.07] | 1.000 |
| first_run_after_lead | ledger candidate, item recall | 0.49 | 0.47 | +0.02 | [+0.00, +0.09] | 0.702 |
| first_run_after_lead | gold paper retrieved | 0.60 | 0.62 | -0.02 | [-0.09, +0.00] | 0.716 |
| first_run_after_lead | genes beyond the old tables, confirmed share | 0.75 | 0.69 | +0.06 | [+0.01, +0.13] | 0.028 |
| first_run_after_lead | genes beyond the old tables, per question | 3.32 | 3.41 | -0.09 | [-0.41, +0.23] | 0.700 |
| first_run_plain | named, item recall (main measure) | 0.42 | 0.42 | +0.00 | [-0.07, +0.07] | 1.000 |
| first_run_plain | named, per-question recall | 0.55 | 0.52 | +0.02 | [-0.07, +0.14] | 0.932 |
| first_run_plain | in ledger, item recall | 0.60 | 0.60 | +0.00 | [-0.06, +0.07] | 1.000 |
| first_run_plain | ledger candidate, item recall | 0.49 | 0.47 | +0.02 | [+0.00, +0.08] | 0.720 |
| first_run_plain | gold paper retrieved | 0.60 | 0.62 | -0.02 | [-0.08, +0.00] | 0.717 |
| first_run_plain | genes beyond the old tables, confirmed share | 0.58 | 0.69 | -0.11 | [-0.24, +0.03] | 0.108 |
| first_run_plain | genes beyond the old tables, per question | 4.45 | 3.41 | +1.05 | [+0.14, +2.23] | 0.016 |

## Cost per question (mean; min-max)

| system | questions | publications read | reading calls | search queries issued | distinct search queries | read publications from the new lane |
|---|---|---|---|---|---|---|
| disc | 22 | 31.5 (17-36) | 186.3 (67-310) | 22.0 (22-22) | 18.2 (15-21) | 77% |
| disc_plain | 22 | 31.5 (17-36) | 186.3 (67-310) | 22.0 (22-22) | 18.2 (15-21) | 77% |
| disc_after | 22 | 31.5 (17-36) | 186.3 (67-310) | 22.0 (22-22) | 18.2 (15-21) | 77% |
| disc_main | 22 | 31.5 (17-36) | 186.3 (67-310) | 22.0 (22-22) | 18.2 (15-21) | 77% |
| disc_after_main | 22 | 31.5 (17-36) | 186.3 (67-310) | 22.0 (22-22) | 18.2 (15-21) | 77% |
| disc_lead | 22 | 31.5 (17-36) | 186.3 (67-310) | 22.0 (22-22) | 18.2 (15-21) | 77% |
| disc_after_lead | 22 | 31.5 (17-36) | 186.3 (67-310) | 22.0 (22-22) | 18.2 (15-21) | 77% |
| disc_after_lead_k20 | 22 | 31.5 (17-36) | 186.3 (67-310) | 22.0 (22-22) | 18.2 (15-21) | 77% |
| first_run_after_lead | 22 | 31.5 (17-36) | 191.4 (67-332) | 22.0 (22-22) | 18.2 (15-21) | 81% |
| first_run_plain | 22 | 31.5 (17-36) | 191.4 (67-332) | 22.0 (22-22) | 18.2 (15-21) | 81% |
