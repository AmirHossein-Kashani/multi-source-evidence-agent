# Condition `disc`: results/holdout/v9_wide_2016 (docs/HOLDOUT_PLAN.md section 13)

`disc` = the run as it was made (its settings: disc.settings.env). The `disc_*` rows are the same run with
the list made again by replay: `plain` = no condition, `after` = the date condition (2016-12-31), `main` = the
main-finding condition, `lead` = the leading-finding condition (main finding or one of the first 3 genes
of a reading record). `paperqa_eq_disc` and `paperqa_ret_disc` = PaperQA2 on the publications that the run
read and retrieved; `_date` = with the date of the tables in its question.

## Temporal hold-out: 19 questions, 56 gold items (cut-off 2016-12-31)

| system | questions | items named | in fields | in ledger | ledger candidate | questions with a named item | gold paper retrieved | gold paper read | genes/answer | beyond old tables | confirmed by 2026 tables |
|---|---|---|---|---|---|---|---|---|---|---|---|
| disc | 19 | 14/56 (25%) | 14/56 (25%) | 25/56 (45%) | 21/56 (38%) | 13/19 | 46/56 (82%) | 41/56 (73%) | 9.2 | 122 | 48 (39%) |
| disc_plain | 19 | 14/56 (25%) | 14/56 (25%) | 25/56 (45%) | 21/56 (38%) | 13/19 | 46/56 (82%) | 41/56 (73%) | 11.4 | 164 | 49 (30%) |
| disc_after | 19 | 14/56 (25%) | 14/56 (25%) | 25/56 (45%) | 21/56 (38%) | 13/19 | 46/56 (82%) | 41/56 (73%) | 10.8 | 154 | 49 (32%) |
| disc_main | 19 | 11/56 (20%) | 11/56 (20%) | 25/56 (45%) | 21/56 (38%) | 11/19 | 46/56 (82%) | 41/56 (73%) | 8.3 | 105 | 40 (38%) |
| disc_after_main | 19 | 11/56 (20%) | 11/56 (20%) | 25/56 (45%) | 21/56 (38%) | 11/19 | 46/56 (82%) | 41/56 (73%) | 8.2 | 103 | 40 (39%) |
| disc_lead | 19 | 14/56 (25%) | 14/56 (25%) | 25/56 (45%) | 21/56 (38%) | 13/19 | 46/56 (82%) | 41/56 (73%) | 9.4 | 126 | 48 (38%) |
| disc_after_lead | 19 | 14/56 (25%) | 14/56 (25%) | 25/56 (45%) | 21/56 (38%) | 13/19 | 46/56 (82%) | 41/56 (73%) | 9.2 | 122 | 48 (39%) |
| disc_after_lead_k10 | 19 | 12/56 (21%) | 12/56 (21%) | 25/56 (45%) | 21/56 (38%) | 12/19 | 46/56 (82%) | 41/56 (73%) | 8.4 | 107 | 37 (35%) |
| paperqa_eq_disc | 19 | 5/56 (9%) | 0/56 (0%) | 0/56 (0%) | 0/56 (0%) | 5/19 | 0/56 (0%) | 0/56 (0%) | 3.8 | 37 | 19 (51%) |
| paperqa_ret_disc | 19 | 8/56 (14%) | 0/56 (0%) | 0/56 (0%) | 0/56 (0%) | 8/19 | 0/56 (0%) | 0/56 (0%) | 3.8 | 44 | 25 (57%) |
| paperqa_eq_disc_date | 19 | 8/56 (14%) | 0/56 (0%) | 0/56 (0%) | 0/56 (0%) | 8/19 | 0/56 (0%) | 0/56 (0%) | 3.5 | 39 | 25 (64%) |
| paperqa_ret_disc_date | 19 | 9/56 (16%) | 0/56 (0%) | 0/56 (0%) | 0/56 (0%) | 8/19 | 0/56 (0%) | 0/56 (0%) | 4.7 | 60 | 40 (67%) |
| first_run | 19 | 10/56 (18%) | 10/56 (18%) | 18/56 (32%) | 15/56 (27%) | 9/19 | 18/56 (32%) | 16/56 (29%) | 7.2 | 79 | 31 (39%) |
| iter | 19 | 9/56 (16%) | 9/56 (16%) | 15/56 (27%) | 9/56 (16%) | 4/19 | 6/56 (11%) | 5/56 (9%) | 8.2 | 87 | 22 (25%) |
| llmonly | 19 | 1/56 (2%) | 1/56 (2%) | 0/56 (0%) | 0/56 (0%) | 1/19 | 0/56 (0%) | 0/56 (0%) | 1.7 | 13 | 2 (15%) |

## Item recall (named), cluster bootstrap over questions, B=5000; paired difference to `disc`

| system | recall | 95% interval | difference to reference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|
| disc | 0.25 | [0.13, 0.53] | (reference) | | |
| disc_plain | 0.25 | [0.13, 0.54] | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after | 0.25 | [0.13, 0.54] | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_main | 0.20 | [0.09, 0.45] | -0.05 | [-0.17, +0.00] | 0.236 |
| disc_after_main | 0.20 | [0.10, 0.45] | -0.05 | [-0.17, +0.00] | 0.248 |
| disc_lead | 0.25 | [0.13, 0.54] | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_lead | 0.25 | [0.13, 0.54] | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_lead_k10 | 0.21 | [0.11, 0.47] | -0.04 | [-0.15, +0.00] | 0.708 |
| paperqa_eq_disc | 0.09 | [0.02, 0.26] | -0.16 | [-0.36, -0.07] | 0.000 |
| paperqa_ret_disc | 0.14 | [0.05, 0.35] | -0.11 | [-0.27, -0.01] | 0.044 |
| paperqa_eq_disc_date | 0.14 | [0.05, 0.36] | -0.11 | [-0.26, -0.02] | 0.037 |
| paperqa_ret_disc_date | 0.16 | [0.06, 0.39] | -0.09 | [-0.25, +0.02] | 0.139 |
| first_run | 0.18 | [0.08, 0.39] | -0.07 | [-0.24, +0.03] | 0.212 |
| iter | 0.16 | [0.02, 0.40] | -0.09 | [-0.42, +0.15] | 0.465 |
| llmonly | 0.02 | [0.00, 0.08] | -0.23 | [-0.50, -0.12] | 0.000 |

## Paired differences to `disc` (cluster bootstrap over questions, B=5000)

| system | measure | system | reference | difference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|---|
| disc_plain | named, item recall (main measure) | 0.25 | 0.25 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_plain | named, per-question recall | 0.52 | 0.52 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_plain | in ledger, item recall | 0.45 | 0.45 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_plain | ledger candidate, item recall | 0.38 | 0.38 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_plain | gold paper retrieved | 0.82 | 0.82 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_plain | genes beyond the old tables, confirmed share | 0.30 | 0.39 | -0.09 | [-0.17, -0.03] | 0.000 |
| disc_plain | genes beyond the old tables, per question | 8.63 | 6.42 | +2.21 | [+0.79, +3.95] | 0.000 |
| disc_after | named, item recall (main measure) | 0.25 | 0.25 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after | named, per-question recall | 0.52 | 0.52 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after | in ledger, item recall | 0.45 | 0.45 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after | ledger candidate, item recall | 0.38 | 0.38 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after | gold paper retrieved | 0.82 | 0.82 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after | genes beyond the old tables, confirmed share | 0.32 | 0.39 | -0.08 | [-0.13, -0.02] | 0.001 |
| disc_after | genes beyond the old tables, per question | 8.11 | 6.42 | +1.68 | [+0.58, +3.05] | 0.000 |
| disc_main | named, item recall (main measure) | 0.20 | 0.25 | -0.05 | [-0.17, +0.00] | 0.262 |
| disc_main | named, per-question recall | 0.48 | 0.52 | -0.05 | [-0.13, +0.00] | 0.262 |
| disc_main | in ledger, item recall | 0.45 | 0.45 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_main | ledger candidate, item recall | 0.38 | 0.38 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_main | gold paper retrieved | 0.82 | 0.82 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_main | genes beyond the old tables, confirmed share | 0.38 | 0.39 | -0.01 | [-0.08, +0.05] | 0.612 |
| disc_main | genes beyond the old tables, per question | 5.53 | 6.42 | -0.89 | [-1.63, -0.26] | 0.001 |
| disc_after_main | named, item recall (main measure) | 0.20 | 0.25 | -0.05 | [-0.17, +0.00] | 0.246 |
| disc_after_main | named, per-question recall | 0.48 | 0.52 | -0.05 | [-0.13, +0.00] | 0.246 |
| disc_after_main | in ledger, item recall | 0.45 | 0.45 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_main | ledger candidate, item recall | 0.38 | 0.38 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_main | gold paper retrieved | 0.82 | 0.82 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_main | genes beyond the old tables, confirmed share | 0.39 | 0.39 | -0.01 | [-0.07, +0.05] | 0.795 |
| disc_after_main | genes beyond the old tables, per question | 5.42 | 6.42 | -1.00 | [-1.74, -0.42] | 0.000 |
| disc_lead | named, item recall (main measure) | 0.25 | 0.25 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_lead | named, per-question recall | 0.52 | 0.52 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_lead | in ledger, item recall | 0.45 | 0.45 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_lead | ledger candidate, item recall | 0.38 | 0.38 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_lead | gold paper retrieved | 0.82 | 0.82 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_lead | genes beyond the old tables, confirmed share | 0.38 | 0.39 | -0.01 | [-0.04, +0.00] | 0.238 |
| disc_lead | genes beyond the old tables, per question | 6.63 | 6.42 | +0.21 | [+0.00, +0.58] | 0.238 |
| disc_after_lead | named, item recall (main measure) | 0.25 | 0.25 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_lead | named, per-question recall | 0.52 | 0.52 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_lead | in ledger, item recall | 0.45 | 0.45 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_lead | ledger candidate, item recall | 0.38 | 0.38 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_lead | gold paper retrieved | 0.82 | 0.82 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_lead | genes beyond the old tables, confirmed share | 0.39 | 0.39 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_lead | genes beyond the old tables, per question | 6.42 | 6.42 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_lead_k10 | named, item recall (main measure) | 0.21 | 0.25 | -0.04 | [-0.14, +0.00] | 0.708 |
| disc_after_lead_k10 | named, per-question recall | 0.49 | 0.52 | -0.04 | [-0.11, +0.00] | 0.708 |
| disc_after_lead_k10 | in ledger, item recall | 0.45 | 0.45 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_lead_k10 | ledger candidate, item recall | 0.38 | 0.38 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_lead_k10 | gold paper retrieved | 0.82 | 0.82 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_lead_k10 | genes beyond the old tables, confirmed share | 0.35 | 0.39 | -0.05 | [-0.08, +0.00] | 0.245 |
| disc_after_lead_k10 | genes beyond the old tables, per question | 5.63 | 6.42 | -0.79 | [-2.05, +0.00] | 0.074 |
| paperqa_eq_disc | named, item recall (main measure) | 0.09 | 0.25 | -0.16 | [-0.35, -0.07] | 0.000 |
| paperqa_eq_disc | named, per-question recall | 0.24 | 0.52 | -0.29 | [-0.47, -0.11] | 0.000 |
| paperqa_eq_disc | in ledger, item recall | 0.00 | 0.45 | -0.45 | [-0.82, -0.23] | 0.000 |
| paperqa_eq_disc | ledger candidate, item recall | 0.00 | 0.38 | -0.38 | [-0.71, -0.19] | 0.000 |
| paperqa_eq_disc | gold paper retrieved | 0.00 | 0.82 | -0.82 | [-0.98, -0.51] | 0.000 |
| paperqa_eq_disc | genes beyond the old tables, confirmed share | 0.51 | 0.39 | +0.12 | [-0.12, +0.28] | 0.459 |
| paperqa_eq_disc | genes beyond the old tables, per question | 1.95 | 6.42 | -4.47 | [-6.05, -3.11] | 0.000 |
| paperqa_ret_disc | named, item recall (main measure) | 0.14 | 0.25 | -0.11 | [-0.27, -0.01] | 0.045 |
| paperqa_ret_disc | named, per-question recall | 0.32 | 0.52 | -0.20 | [-0.38, -0.04] | 0.010 |
| paperqa_ret_disc | in ledger, item recall | 0.00 | 0.45 | -0.45 | [-0.82, -0.22] | 0.000 |
| paperqa_ret_disc | ledger candidate, item recall | 0.00 | 0.38 | -0.38 | [-0.71, -0.19] | 0.000 |
| paperqa_ret_disc | gold paper retrieved | 0.00 | 0.82 | -0.82 | [-0.98, -0.52] | 0.000 |
| paperqa_ret_disc | genes beyond the old tables, confirmed share | 0.57 | 0.39 | +0.17 | [-0.02, +0.30] | 0.082 |
| paperqa_ret_disc | genes beyond the old tables, per question | 2.32 | 6.42 | -4.11 | [-5.58, -2.79] | 0.000 |
| paperqa_eq_disc_date | named, item recall (main measure) | 0.14 | 0.25 | -0.11 | [-0.27, -0.01] | 0.041 |
| paperqa_eq_disc_date | named, per-question recall | 0.35 | 0.52 | -0.17 | [-0.34, -0.03] | 0.010 |
| paperqa_eq_disc_date | in ledger, item recall | 0.00 | 0.45 | -0.45 | [-0.82, -0.23] | 0.000 |
| paperqa_eq_disc_date | ledger candidate, item recall | 0.00 | 0.38 | -0.38 | [-0.71, -0.19] | 0.000 |
| paperqa_eq_disc_date | gold paper retrieved | 0.00 | 0.82 | -0.82 | [-0.98, -0.52] | 0.000 |
| paperqa_eq_disc_date | genes beyond the old tables, confirmed share | 0.64 | 0.39 | +0.25 | [+0.02, +0.43] | 0.035 |
| paperqa_eq_disc_date | genes beyond the old tables, per question | 2.05 | 6.42 | -4.37 | [-6.00, -2.89] | 0.000 |
| paperqa_ret_disc_date | named, item recall (main measure) | 0.16 | 0.25 | -0.09 | [-0.24, +0.02] | 0.147 |
| paperqa_ret_disc_date | named, per-question recall | 0.35 | 0.52 | -0.17 | [-0.36, +0.00] | 0.057 |
| paperqa_ret_disc_date | in ledger, item recall | 0.00 | 0.45 | -0.45 | [-0.83, -0.22] | 0.000 |
| paperqa_ret_disc_date | ledger candidate, item recall | 0.00 | 0.38 | -0.38 | [-0.72, -0.19] | 0.000 |
| paperqa_ret_disc_date | gold paper retrieved | 0.00 | 0.82 | -0.82 | [-0.98, -0.53] | 0.000 |
| paperqa_ret_disc_date | genes beyond the old tables, confirmed share | 0.67 | 0.39 | +0.27 | [+0.03, +0.43] | 0.021 |
| paperqa_ret_disc_date | genes beyond the old tables, per question | 3.16 | 6.42 | -3.26 | [-4.47, -2.16] | 0.000 |
| first_run | named, item recall (main measure) | 0.18 | 0.25 | -0.07 | [-0.24, +0.02] | 0.176 |
| first_run | named, per-question recall | 0.34 | 0.52 | -0.19 | [-0.41, +0.03] | 0.094 |
| first_run | in ledger, item recall | 0.32 | 0.45 | -0.12 | [-0.35, +0.00] | 0.070 |
| first_run | ledger candidate, item recall | 0.27 | 0.38 | -0.11 | [-0.32, +0.02] | 0.112 |
| first_run | gold paper retrieved | 0.32 | 0.82 | -0.50 | [-0.78, -0.12] | 0.000 |
| first_run | genes beyond the old tables, confirmed share | 0.39 | 0.39 | -0.00 | [-0.13, +0.14] | 0.896 |
| first_run | genes beyond the old tables, per question | 4.16 | 6.42 | -2.26 | [-3.68, -1.00] | 0.000 |
| iter | named, item recall (main measure) | 0.16 | 0.25 | -0.09 | [-0.41, +0.16] | 0.448 |
| iter | named, per-question recall | 0.17 | 0.52 | -0.36 | [-0.59, -0.11] | 0.006 |
| iter | in ledger, item recall | 0.27 | 0.45 | -0.18 | [-0.44, -0.04] | 0.015 |
| iter | ledger candidate, item recall | 0.16 | 0.38 | -0.21 | [-0.50, -0.06] | 0.007 |
| iter | gold paper retrieved | 0.11 | 0.82 | -0.71 | [-0.91, -0.39] | 0.000 |
| iter | genes beyond the old tables, confirmed share | 0.25 | 0.39 | -0.14 | [-0.29, +0.05] | 0.138 |
| iter | genes beyond the old tables, per question | 4.58 | 6.42 | -1.84 | [-3.37, -0.26] | 0.028 |
| llmonly | named, item recall (main measure) | 0.02 | 0.25 | -0.23 | [-0.50, -0.12] | 0.000 |
| llmonly | named, per-question recall | 0.05 | 0.52 | -0.47 | [-0.68, -0.27] | 0.000 |
| llmonly | in ledger, item recall | 0.00 | 0.45 | -0.45 | [-0.83, -0.23] | 0.000 |
| llmonly | ledger candidate, item recall | 0.00 | 0.38 | -0.38 | [-0.72, -0.19] | 0.000 |
| llmonly | gold paper retrieved | 0.00 | 0.82 | -0.82 | [-0.98, -0.52] | 0.000 |
| llmonly | genes beyond the old tables, confirmed share | 0.15 | 0.39 | -0.24 | [-0.49, +0.00] | 0.057 |
| llmonly | genes beyond the old tables, per question | 0.68 | 6.42 | -5.74 | [-8.11, -3.63] | 0.000 |

## Cost per question (mean; min-max)

| system | questions | publications read | reading calls | search queries issued | distinct search queries | read publications from the new lane |
|---|---|---|---|---|---|---|
| disc | 19 | 36.0 (36-36) | 228.7 (167-312) | 20.8 (19-21) | 17.4 (14-20) | 90% |
| disc_plain | 19 | 36.0 (36-36) | 228.7 (167-312) | 20.8 (19-21) | 17.4 (14-20) | 90% |
| disc_after | 19 | 36.0 (36-36) | 228.7 (167-312) | 20.8 (19-21) | 17.4 (14-20) | 90% |
| disc_main | 19 | 36.0 (36-36) | 228.7 (167-312) | 20.8 (19-21) | 17.4 (14-20) | 90% |
| disc_after_main | 19 | 36.0 (36-36) | 228.7 (167-312) | 20.8 (19-21) | 17.4 (14-20) | 90% |
| disc_lead | 19 | 36.0 (36-36) | 228.7 (167-312) | 20.8 (19-21) | 17.4 (14-20) | 90% |
| disc_after_lead | 19 | 36.0 (36-36) | 228.7 (167-312) | 20.8 (19-21) | 17.4 (14-20) | 90% |
| disc_after_lead_k10 | 19 | 36.0 (36-36) | 228.7 (167-312) | 20.8 (19-21) | 17.4 (14-20) | 90% |
| first_run | 19 | 35.1 (26-36) | 203.5 (121-285) | 21.8 (20-22) | 18.3 (14-21) | 85% |
| iter | 19 | 34.7 (24-36) | 174.3 (93-278) | 31.6 (26-32) | 27.3 (23-30) | 65% |
| llmonly | 19 | 0.0 (0-0) | 0.0 (0-0) | 0.0 (0-0) | 0.0 (0-0) | 0% |
