# Condition `disc`: results/holdout/v9_wide_2019 (docs/HOLDOUT_PLAN.md section 13)

`disc` = the run as it was made (its settings: disc.settings.env). The `disc_*` rows are the same run with
the list made again by replay: `plain` = no condition, `after` = the date condition (2019-12-31), `main` = the
main-finding condition, `lead` = the leading-finding condition (main finding or one of the first 3 genes
of a reading record). `paperqa_eq_disc` and `paperqa_ret_disc` = PaperQA2 on the publications that the run
read and retrieved; `_date` = with the date of the tables in its question.

## Temporal hold-out: 22 questions, 45 gold items (cut-off 2019-12-31)

| system | questions | items named | in fields | in ledger | ledger candidate | questions with a named item | gold paper retrieved | gold paper read | genes/answer | beyond old tables | confirmed by 2026 tables |
|---|---|---|---|---|---|---|---|---|---|---|---|
| disc | 22 | 24/45 (53%) | 24/45 (53%) | 30/45 (67%) | 26/45 (58%) | 16/22 | 32/45 (71%) | 32/45 (71%) | 7.4 | 93 | 64 (69%) |
| disc_plain | 22 | 26/45 (58%) | 26/45 (58%) | 30/45 (67%) | 26/45 (58%) | 18/22 | 32/45 (71%) | 32/45 (71%) | 9.8 | 146 | 69 (47%) |
| disc_after | 22 | 26/45 (58%) | 26/45 (58%) | 30/45 (67%) | 26/45 (58%) | 18/22 | 32/45 (71%) | 32/45 (71%) | 9.2 | 133 | 69 (52%) |
| disc_main | 22 | 21/45 (47%) | 21/45 (47%) | 30/45 (67%) | 26/45 (58%) | 15/22 | 32/45 (71%) | 32/45 (71%) | 7.1 | 87 | 58 (67%) |
| disc_after_main | 22 | 21/45 (47%) | 21/45 (47%) | 30/45 (67%) | 26/45 (58%) | 15/22 | 32/45 (71%) | 32/45 (71%) | 6.9 | 82 | 58 (71%) |
| disc_lead | 22 | 24/45 (53%) | 24/45 (53%) | 30/45 (67%) | 26/45 (58%) | 16/22 | 32/45 (71%) | 32/45 (71%) | 7.6 | 99 | 63 (64%) |
| disc_after_lead | 22 | 24/45 (53%) | 24/45 (53%) | 30/45 (67%) | 26/45 (58%) | 16/22 | 32/45 (71%) | 32/45 (71%) | 7.4 | 93 | 64 (69%) |
| disc_after_lead_k10 | 22 | 24/45 (53%) | 24/45 (53%) | 30/45 (67%) | 26/45 (58%) | 16/22 | 32/45 (71%) | 32/45 (71%) | 6.9 | 82 | 56 (68%) |
| paperqa_eq_disc | 22 | 14/45 (31%) | 0/45 (0%) | 0/45 (0%) | 0/45 (0%) | 11/22 | 0/45 (0%) | 0/45 (0%) | 4.0 | 43 | 34 (79%) |
| paperqa_ret_disc | 22 | 11/45 (24%) | 0/45 (0%) | 0/45 (0%) | 0/45 (0%) | 10/22 | 0/45 (0%) | 0/45 (0%) | 3.6 | 40 | 29 (72%) |
| paperqa_eq_disc_date | 22 | 12/45 (27%) | 0/45 (0%) | 0/45 (0%) | 0/45 (0%) | 9/22 | 0/45 (0%) | 0/45 (0%) | 3.8 | 48 | 30 (62%) |
| paperqa_ret_disc_date | 22 | 13/45 (29%) | 0/45 (0%) | 0/45 (0%) | 0/45 (0%) | 11/22 | 0/45 (0%) | 0/45 (0%) | 4.1 | 50 | 34 (68%) |
| first_run | 22 | 21/45 (47%) | 21/45 (47%) | 27/45 (60%) | 22/45 (49%) | 13/22 | 27/45 (60%) | 26/45 (58%) | 6.7 | 84 | 65 (77%) |

## Item recall (named), cluster bootstrap over questions, B=5000; paired difference to `disc`

| system | recall | 95% interval | difference to reference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|
| disc | 0.53 | [0.29, 0.85] | (reference) | | |
| disc_plain | 0.58 | [0.35, 0.86] | +0.04 | [+0.00, +0.10] | 0.263 |
| disc_after | 0.58 | [0.35, 0.86] | +0.04 | [+0.00, +0.10] | 0.248 |
| disc_main | 0.47 | [0.25, 0.76] | -0.07 | [-0.16, +0.00] | 0.085 |
| disc_after_main | 0.47 | [0.25, 0.75] | -0.07 | [-0.15, +0.00] | 0.082 |
| disc_lead | 0.53 | [0.29, 0.84] | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_lead | 0.53 | [0.29, 0.83] | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_lead_k10 | 0.53 | [0.29, 0.84] | +0.00 | [+0.00, +0.00] | 1.000 |
| paperqa_eq_disc | 0.31 | [0.14, 0.56] | -0.22 | [-0.41, -0.08] | 0.001 |
| paperqa_ret_disc | 0.24 | [0.11, 0.46] | -0.29 | [-0.50, -0.12] | 0.000 |
| paperqa_eq_disc_date | 0.27 | [0.11, 0.50] | -0.27 | [-0.47, -0.12] | 0.000 |
| paperqa_ret_disc_date | 0.29 | [0.13, 0.53] | -0.24 | [-0.43, -0.10] | 0.000 |
| first_run | 0.47 | [0.24, 0.77] | -0.07 | [-0.17, +0.00] | 0.078 |

## Paired differences to `disc` (cluster bootstrap over questions, B=5000)

| system | measure | system | reference | difference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|---|
| disc_plain | named, item recall (main measure) | 0.58 | 0.53 | +0.04 | [+0.00, +0.10] | 0.253 |
| disc_plain | named, per-question recall | 0.72 | 0.67 | +0.05 | [+0.00, +0.14] | 0.253 |
| disc_plain | in ledger, item recall | 0.67 | 0.67 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_plain | ledger candidate, item recall | 0.58 | 0.58 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_plain | gold paper retrieved | 0.71 | 0.71 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_plain | genes beyond the old tables, confirmed share | 0.47 | 0.69 | -0.22 | [-0.32, -0.08] | 0.000 |
| disc_plain | genes beyond the old tables, per question | 6.64 | 4.23 | +2.41 | [+0.91, +4.18] | 0.000 |
| disc_after | named, item recall (main measure) | 0.58 | 0.53 | +0.04 | [+0.00, +0.10] | 0.237 |
| disc_after | named, per-question recall | 0.72 | 0.67 | +0.05 | [+0.00, +0.14] | 0.237 |
| disc_after | in ledger, item recall | 0.67 | 0.67 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after | ledger candidate, item recall | 0.58 | 0.58 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after | gold paper retrieved | 0.71 | 0.71 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after | genes beyond the old tables, confirmed share | 0.52 | 0.69 | -0.17 | [-0.27, -0.06] | 0.002 |
| disc_after | genes beyond the old tables, per question | 6.05 | 4.23 | +1.82 | [+0.68, +3.23] | 0.000 |
| disc_main | named, item recall (main measure) | 0.47 | 0.53 | -0.07 | [-0.16, +0.00] | 0.078 |
| disc_main | named, per-question recall | 0.61 | 0.67 | -0.06 | [-0.13, +0.00] | 0.078 |
| disc_main | in ledger, item recall | 0.67 | 0.67 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_main | ledger candidate, item recall | 0.58 | 0.58 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_main | gold paper retrieved | 0.71 | 0.71 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_main | genes beyond the old tables, confirmed share | 0.67 | 0.69 | -0.02 | [-0.11, +0.07] | 0.614 |
| disc_main | genes beyond the old tables, per question | 3.95 | 4.23 | -0.27 | [-0.82, +0.23] | 0.317 |
| disc_after_main | named, item recall (main measure) | 0.47 | 0.53 | -0.07 | [-0.16, +0.00] | 0.082 |
| disc_after_main | named, per-question recall | 0.61 | 0.67 | -0.06 | [-0.14, +0.00] | 0.082 |
| disc_after_main | in ledger, item recall | 0.67 | 0.67 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_main | ledger candidate, item recall | 0.58 | 0.58 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_main | gold paper retrieved | 0.71 | 0.71 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_main | genes beyond the old tables, confirmed share | 0.71 | 0.69 | +0.02 | [-0.04, +0.10] | 0.694 |
| disc_after_main | genes beyond the old tables, per question | 3.73 | 4.23 | -0.50 | [-0.95, -0.18] | 0.001 |
| disc_lead | named, item recall (main measure) | 0.53 | 0.53 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_lead | named, per-question recall | 0.67 | 0.67 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_lead | in ledger, item recall | 0.67 | 0.67 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_lead | ledger candidate, item recall | 0.58 | 0.58 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_lead | gold paper retrieved | 0.71 | 0.71 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_lead | genes beyond the old tables, confirmed share | 0.64 | 0.69 | -0.05 | [-0.11, +0.00] | 0.081 |
| disc_lead | genes beyond the old tables, per question | 4.50 | 4.23 | +0.27 | [+0.00, +0.68] | 0.249 |
| disc_after_lead | named, item recall (main measure) | 0.53 | 0.53 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_lead | named, per-question recall | 0.67 | 0.67 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_lead | in ledger, item recall | 0.67 | 0.67 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_lead | ledger candidate, item recall | 0.58 | 0.58 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_lead | gold paper retrieved | 0.71 | 0.71 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_lead | genes beyond the old tables, confirmed share | 0.69 | 0.69 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_lead | genes beyond the old tables, per question | 4.23 | 4.23 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_lead_k10 | named, item recall (main measure) | 0.53 | 0.53 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_lead_k10 | named, per-question recall | 0.67 | 0.67 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_lead_k10 | in ledger, item recall | 0.67 | 0.67 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_lead_k10 | ledger candidate, item recall | 0.58 | 0.58 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_lead_k10 | gold paper retrieved | 0.71 | 0.71 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_lead_k10 | genes beyond the old tables, confirmed share | 0.68 | 0.69 | -0.01 | [-0.02, +0.02] | 0.790 |
| disc_after_lead_k10 | genes beyond the old tables, per question | 3.73 | 4.23 | -0.50 | [-1.45, +0.00] | 0.256 |
| paperqa_eq_disc | named, item recall (main measure) | 0.31 | 0.53 | -0.22 | [-0.41, -0.08] | 0.000 |
| paperqa_eq_disc | named, per-question recall | 0.47 | 0.67 | -0.19 | [-0.34, -0.07] | 0.000 |
| paperqa_eq_disc | in ledger, item recall | 0.00 | 0.67 | -0.67 | [-0.91, -0.45] | 0.000 |
| paperqa_eq_disc | ledger candidate, item recall | 0.00 | 0.58 | -0.58 | [-0.87, -0.35] | 0.000 |
| paperqa_eq_disc | gold paper retrieved | 0.00 | 0.71 | -0.71 | [-1.00, -0.42] | 0.000 |
| paperqa_eq_disc | genes beyond the old tables, confirmed share | 0.79 | 0.69 | +0.10 | [-0.08, +0.25] | 0.287 |
| paperqa_eq_disc | genes beyond the old tables, per question | 1.95 | 4.23 | -2.27 | [-3.50, -1.14] | 0.000 |
| paperqa_ret_disc | named, item recall (main measure) | 0.24 | 0.53 | -0.29 | [-0.50, -0.12] | 0.000 |
| paperqa_ret_disc | named, per-question recall | 0.40 | 0.67 | -0.27 | [-0.43, -0.11] | 0.000 |
| paperqa_ret_disc | in ledger, item recall | 0.00 | 0.67 | -0.67 | [-0.91, -0.45] | 0.000 |
| paperqa_ret_disc | ledger candidate, item recall | 0.00 | 0.58 | -0.58 | [-0.87, -0.35] | 0.000 |
| paperqa_ret_disc | gold paper retrieved | 0.00 | 0.71 | -0.71 | [-1.00, -0.41] | 0.000 |
| paperqa_ret_disc | genes beyond the old tables, confirmed share | 0.72 | 0.69 | +0.04 | [-0.23, +0.30] | 0.775 |
| paperqa_ret_disc | genes beyond the old tables, per question | 1.82 | 4.23 | -2.41 | [-3.77, -1.14] | 0.000 |
| paperqa_eq_disc_date | named, item recall (main measure) | 0.27 | 0.53 | -0.27 | [-0.47, -0.12] | 0.000 |
| paperqa_eq_disc_date | named, per-question recall | 0.38 | 0.67 | -0.28 | [-0.46, -0.13] | 0.000 |
| paperqa_eq_disc_date | in ledger, item recall | 0.00 | 0.67 | -0.67 | [-0.91, -0.45] | 0.000 |
| paperqa_eq_disc_date | ledger candidate, item recall | 0.00 | 0.58 | -0.58 | [-0.86, -0.35] | 0.000 |
| paperqa_eq_disc_date | gold paper retrieved | 0.00 | 0.71 | -0.71 | [-1.00, -0.41] | 0.000 |
| paperqa_eq_disc_date | genes beyond the old tables, confirmed share | 0.62 | 0.69 | -0.06 | [-0.27, +0.14] | 0.534 |
| paperqa_eq_disc_date | genes beyond the old tables, per question | 2.18 | 4.23 | -2.05 | [-3.50, -0.68] | 0.002 |
| paperqa_ret_disc_date | named, item recall (main measure) | 0.29 | 0.53 | -0.24 | [-0.44, -0.10] | 0.000 |
| paperqa_ret_disc_date | named, per-question recall | 0.44 | 0.67 | -0.23 | [-0.38, -0.10] | 0.000 |
| paperqa_ret_disc_date | in ledger, item recall | 0.00 | 0.67 | -0.67 | [-0.91, -0.46] | 0.000 |
| paperqa_ret_disc_date | ledger candidate, item recall | 0.00 | 0.58 | -0.58 | [-0.87, -0.35] | 0.000 |
| paperqa_ret_disc_date | gold paper retrieved | 0.00 | 0.71 | -0.71 | [-1.00, -0.42] | 0.000 |
| paperqa_ret_disc_date | genes beyond the old tables, confirmed share | 0.68 | 0.69 | -0.01 | [-0.25, +0.23] | 0.989 |
| paperqa_ret_disc_date | genes beyond the old tables, per question | 2.27 | 4.23 | -1.95 | [-3.41, -0.59] | 0.004 |
| first_run | named, item recall (main measure) | 0.47 | 0.53 | -0.07 | [-0.17, +0.00] | 0.084 |
| first_run | named, per-question recall | 0.55 | 0.67 | -0.11 | [-0.25, +0.00] | 0.084 |
| first_run | in ledger, item recall | 0.60 | 0.67 | -0.07 | [-0.14, +0.00] | 0.077 |
| first_run | ledger candidate, item recall | 0.49 | 0.58 | -0.09 | [-0.18, -0.02] | 0.026 |
| first_run | gold paper retrieved | 0.60 | 0.71 | -0.11 | [-0.27, -0.02] | 0.028 |
| first_run | genes beyond the old tables, confirmed share | 0.77 | 0.69 | +0.09 | [-0.02, +0.21] | 0.104 |
| first_run | genes beyond the old tables, per question | 3.82 | 4.23 | -0.41 | [-1.18, +0.27] | 0.294 |

## Cost per question (mean; min-max)

| system | questions | publications read | reading calls | search queries issued | distinct search queries | read publications from the new lane |
|---|---|---|---|---|---|---|
| disc | 22 | 36.0 (36-36) | 227.9 (167-296) | 21.0 (21-21) | 16.8 (14-19) | 89% |
| disc_plain | 22 | 36.0 (36-36) | 227.9 (167-296) | 21.0 (21-21) | 16.8 (14-19) | 89% |
| disc_after | 22 | 36.0 (36-36) | 227.9 (167-296) | 21.0 (21-21) | 16.8 (14-19) | 89% |
| disc_main | 22 | 36.0 (36-36) | 227.9 (167-296) | 21.0 (21-21) | 16.8 (14-19) | 89% |
| disc_after_main | 22 | 36.0 (36-36) | 227.9 (167-296) | 21.0 (21-21) | 16.8 (14-19) | 89% |
| disc_lead | 22 | 36.0 (36-36) | 227.9 (167-296) | 21.0 (21-21) | 16.8 (14-19) | 89% |
| disc_after_lead | 22 | 36.0 (36-36) | 227.9 (167-296) | 21.0 (21-21) | 16.8 (14-19) | 89% |
| disc_after_lead_k10 | 22 | 36.0 (36-36) | 227.9 (167-296) | 21.0 (21-21) | 16.8 (14-19) | 89% |
| first_run | 22 | 31.5 (17-36) | 191.4 (67-332) | 22.0 (22-22) | 18.2 (15-21) | 81% |
