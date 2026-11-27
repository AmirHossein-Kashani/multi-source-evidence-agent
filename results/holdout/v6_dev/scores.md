# Condition `disc`: results/holdout/v6_dev (docs/HOLDOUT_PLAN.md section 13)

`disc` = the run as it was made (its settings: disc.settings.env). The `disc_*` rows are the same run with
the list made again by replay: `plain` = no condition, `after` = the date condition (2019-12-31), `main` = the
main-finding condition, `lead` = the leading-finding condition (main finding or one of the first 3 genes
of a reading record). `paperqa_eq_disc` and `paperqa_ret_disc` = PaperQA2 on the publications that the run
read and retrieved; `_date` = with the date of the tables in its question.

## Temporal hold-out: 22 questions, 45 gold items (cut-off 2019-12-31)

| system | questions | items named | in fields | in ledger | ledger candidate | questions with a named item | gold paper retrieved | gold paper read | genes/answer | beyond old tables | confirmed by 2026 tables |
|---|---|---|---|---|---|---|---|---|---|---|---|
| disc | 22 | 19/45 (42%) | 19/45 (42%) | 27/45 (60%) | 22/45 (49%) | 13/22 | 27/45 (60%) | 26/45 (58%) | 7.4 | 98 | 57 (58%) |
| disc_plain | 22 | 19/45 (42%) | 19/45 (42%) | 27/45 (60%) | 22/45 (49%) | 13/22 | 27/45 (60%) | 26/45 (58%) | 7.4 | 98 | 57 (58%) |
| disc_after | 22 | 20/45 (44%) | 20/45 (44%) | 27/45 (60%) | 22/45 (49%) | 13/22 | 27/45 (60%) | 26/45 (58%) | 7.4 | 98 | 58 (59%) |
| disc_main | 22 | 14/45 (31%) | 14/45 (31%) | 27/45 (60%) | 22/45 (49%) | 10/22 | 27/45 (60%) | 26/45 (58%) | 6.0 | 67 | 47 (70%) |
| disc_after_main | 22 | 14/45 (31%) | 14/45 (31%) | 27/45 (60%) | 22/45 (49%) | 10/22 | 27/45 (60%) | 26/45 (58%) | 5.8 | 64 | 47 (73%) |
| disc_lead | 22 | 19/45 (42%) | 19/45 (42%) | 27/45 (60%) | 22/45 (49%) | 12/22 | 27/45 (60%) | 26/45 (58%) | 6.4 | 77 | 55 (71%) |
| disc_after_lead | 22 | 19/45 (42%) | 19/45 (42%) | 27/45 (60%) | 22/45 (49%) | 12/22 | 27/45 (60%) | 26/45 (58%) | 6.2 | 73 | 55 (75%) |
| paperqa_eq_disc | 22 | 10/45 (22%) | 0/45 (0%) | 0/45 (0%) | 0/45 (0%) | 9/22 | 0/45 (0%) | 0/45 (0%) | 3.4 | 40 | 30 (75%) |
| paperqa_ret_disc | 22 | 10/45 (22%) | 0/45 (0%) | 0/45 (0%) | 0/45 (0%) | 8/22 | 0/45 (0%) | 0/45 (0%) | 3.0 | 29 | 18 (62%) |
| paperqa_eq_disc_date | 22 | 12/45 (27%) | 0/45 (0%) | 0/45 (0%) | 0/45 (0%) | 8/22 | 0/45 (0%) | 0/45 (0%) | 3.1 | 35 | 30 (86%) |
| single_v4 | 22 | 9/45 (20%) | 9/45 (20%) | 9/45 (20%) | 9/45 (20%) | 8/22 | 15/45 (33%) | 10/45 (22%) | 8.6 | 124 | 21 (17%) |
| iter_v4 | 22 | 16/45 (36%) | 16/45 (36%) | 19/45 (42%) | 18/45 (40%) | 10/22 | 21/45 (47%) | 21/45 (47%) | 8.9 | 127 | 33 (26%) |
| single_rule12 | 22 | 9/45 (20%) | 9/45 (20%) | 9/45 (20%) | 9/45 (20%) | 8/22 | 15/45 (33%) | 10/45 (22%) | 6.5 | 76 | 19 (25%) |
| iter_rule12 | 22 | 17/45 (38%) | 17/45 (38%) | 19/45 (42%) | 18/45 (40%) | 11/22 | 21/45 (47%) | 21/45 (47%) | 6.8 | 81 | 35 (43%) |

## Item recall (named), cluster bootstrap over questions, B=5000; paired difference to `disc`

| system | recall | 95% interval | difference to reference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|
| disc | 0.42 | [0.20, 0.73] | (reference) | | |
| disc_plain | 0.42 | [0.20, 0.72] | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after | 0.44 | [0.21, 0.76] | +0.02 | [+0.00, +0.08] | 0.697 |
| disc_main | 0.31 | [0.14, 0.55] | -0.11 | [-0.23, -0.03] | 0.008 |
| disc_after_main | 0.31 | [0.14, 0.56] | -0.11 | [-0.23, -0.03] | 0.006 |
| disc_lead | 0.42 | [0.20, 0.72] | +0.00 | [-0.07, +0.07] | 1.000 |
| disc_after_lead | 0.42 | [0.20, 0.72] | +0.00 | [-0.07, +0.06] | 1.000 |
| paperqa_eq_disc | 0.22 | [0.09, 0.43] | -0.20 | [-0.39, -0.06] | 0.004 |
| paperqa_ret_disc | 0.22 | [0.09, 0.43] | -0.20 | [-0.38, -0.08] | 0.000 |
| paperqa_eq_disc_date | 0.27 | [0.10, 0.49] | -0.16 | [-0.36, +0.00] | 0.075 |
| single_v4 | 0.20 | [0.08, 0.42] | -0.22 | [-0.47, -0.04] | 0.008 |
| iter_v4 | 0.36 | [0.15, 0.63] | -0.07 | [-0.20, +0.02] | 0.224 |
| single_rule12 | 0.20 | [0.08, 0.42] | -0.22 | [-0.47, -0.04] | 0.009 |
| iter_rule12 | 0.38 | [0.17, 0.66] | -0.04 | [-0.17, +0.04] | 0.435 |

## Paired differences to `disc` (cluster bootstrap over questions, B=5000)

| system | measure | system | reference | difference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|---|
| disc_plain | named, item recall (main measure) | 0.42 | 0.42 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_plain | named, per-question recall | 0.55 | 0.55 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_plain | in ledger, item recall | 0.60 | 0.60 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_plain | ledger candidate, item recall | 0.49 | 0.49 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_plain | gold paper retrieved | 0.60 | 0.60 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_plain | genes beyond the old tables, confirmed share | 0.58 | 0.58 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_plain | genes beyond the old tables, per question | 4.45 | 4.45 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after | named, item recall (main measure) | 0.44 | 0.42 | +0.02 | [+0.00, +0.08] | 0.702 |
| disc_after | named, per-question recall | 0.57 | 0.55 | +0.02 | [+0.00, +0.07] | 0.702 |
| disc_after | in ledger, item recall | 0.60 | 0.60 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after | ledger candidate, item recall | 0.49 | 0.49 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after | gold paper retrieved | 0.60 | 0.60 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after | genes beyond the old tables, confirmed share | 0.59 | 0.58 | +0.01 | [+0.00, +0.03] | 0.702 |
| disc_after | genes beyond the old tables, per question | 4.45 | 4.45 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_main | named, item recall (main measure) | 0.31 | 0.42 | -0.11 | [-0.23, -0.03] | 0.007 |
| disc_main | named, per-question recall | 0.41 | 0.55 | -0.14 | [-0.28, -0.03] | 0.007 |
| disc_main | in ledger, item recall | 0.60 | 0.60 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_main | ledger candidate, item recall | 0.49 | 0.49 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_main | gold paper retrieved | 0.60 | 0.60 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_main | genes beyond the old tables, confirmed share | 0.70 | 0.58 | +0.12 | [+0.00, +0.24] | 0.044 |
| disc_main | genes beyond the old tables, per question | 3.05 | 4.45 | -1.41 | [-2.50, -0.55] | 0.000 |
| disc_after_main | named, item recall (main measure) | 0.31 | 0.42 | -0.11 | [-0.23, -0.03] | 0.007 |
| disc_after_main | named, per-question recall | 0.41 | 0.55 | -0.14 | [-0.28, -0.03] | 0.007 |
| disc_after_main | in ledger, item recall | 0.60 | 0.60 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_main | ledger candidate, item recall | 0.49 | 0.49 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_main | gold paper retrieved | 0.60 | 0.60 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_main | genes beyond the old tables, confirmed share | 0.73 | 0.58 | +0.15 | [+0.01, +0.30] | 0.037 |
| disc_after_main | genes beyond the old tables, per question | 2.91 | 4.45 | -1.55 | [-2.68, -0.59] | 0.000 |
| disc_lead | named, item recall (main measure) | 0.42 | 0.42 | +0.00 | [-0.07, +0.07] | 1.000 |
| disc_lead | named, per-question recall | 0.52 | 0.55 | -0.02 | [-0.14, +0.07] | 0.929 |
| disc_lead | in ledger, item recall | 0.60 | 0.60 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_lead | ledger candidate, item recall | 0.49 | 0.49 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_lead | gold paper retrieved | 0.60 | 0.60 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_lead | genes beyond the old tables, confirmed share | 0.71 | 0.58 | +0.13 | [+0.02, +0.25] | 0.012 |
| disc_lead | genes beyond the old tables, per question | 3.50 | 4.45 | -0.95 | [-2.00, -0.18] | 0.002 |
| disc_after_lead | named, item recall (main measure) | 0.42 | 0.42 | +0.00 | [-0.07, +0.06] | 1.000 |
| disc_after_lead | named, per-question recall | 0.52 | 0.55 | -0.02 | [-0.14, +0.07] | 0.909 |
| disc_after_lead | in ledger, item recall | 0.60 | 0.60 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_lead | ledger candidate, item recall | 0.49 | 0.49 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_lead | gold paper retrieved | 0.60 | 0.60 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_lead | genes beyond the old tables, confirmed share | 0.75 | 0.58 | +0.17 | [+0.02, +0.32] | 0.014 |
| disc_after_lead | genes beyond the old tables, per question | 3.32 | 4.45 | -1.14 | [-2.23, -0.23] | 0.003 |
| paperqa_eq_disc | named, item recall (main measure) | 0.22 | 0.42 | -0.20 | [-0.39, -0.06] | 0.002 |
| paperqa_eq_disc | named, per-question recall | 0.36 | 0.55 | -0.19 | [-0.33, -0.06] | 0.002 |
| paperqa_eq_disc | in ledger, item recall | 0.00 | 0.60 | -0.60 | [-0.86, -0.37] | 0.000 |
| paperqa_eq_disc | ledger candidate, item recall | 0.00 | 0.49 | -0.49 | [-0.80, -0.25] | 0.000 |
| paperqa_eq_disc | gold paper retrieved | 0.00 | 0.60 | -0.60 | [-0.91, -0.33] | 0.000 |
| paperqa_eq_disc | genes beyond the old tables, confirmed share | 0.75 | 0.58 | +0.17 | [-0.08, +0.39] | 0.210 |
| paperqa_eq_disc | genes beyond the old tables, per question | 1.82 | 4.45 | -2.64 | [-4.27, -1.05] | 0.000 |
| paperqa_ret_disc | named, item recall (main measure) | 0.22 | 0.42 | -0.20 | [-0.38, -0.07] | 0.001 |
| paperqa_ret_disc | named, per-question recall | 0.33 | 0.55 | -0.22 | [-0.38, -0.08] | 0.001 |
| paperqa_ret_disc | in ledger, item recall | 0.00 | 0.60 | -0.60 | [-0.86, -0.36] | 0.000 |
| paperqa_ret_disc | ledger candidate, item recall | 0.00 | 0.49 | -0.49 | [-0.80, -0.25] | 0.000 |
| paperqa_ret_disc | gold paper retrieved | 0.00 | 0.60 | -0.60 | [-0.90, -0.33] | 0.000 |
| paperqa_ret_disc | genes beyond the old tables, confirmed share | 0.62 | 0.58 | +0.04 | [-0.16, +0.32] | 0.699 |
| paperqa_ret_disc | genes beyond the old tables, per question | 1.32 | 4.45 | -3.14 | [-4.82, -1.55] | 0.000 |
| paperqa_eq_disc_date | named, item recall (main measure) | 0.27 | 0.42 | -0.16 | [-0.35, +0.00] | 0.083 |
| paperqa_eq_disc_date | named, per-question recall | 0.32 | 0.55 | -0.22 | [-0.40, -0.05] | 0.012 |
| paperqa_eq_disc_date | in ledger, item recall | 0.00 | 0.60 | -0.60 | [-0.86, -0.37] | 0.000 |
| paperqa_eq_disc_date | ledger candidate, item recall | 0.00 | 0.49 | -0.49 | [-0.80, -0.25] | 0.000 |
| paperqa_eq_disc_date | gold paper retrieved | 0.00 | 0.60 | -0.60 | [-0.91, -0.32] | 0.000 |
| paperqa_eq_disc_date | genes beyond the old tables, confirmed share | 0.86 | 0.58 | +0.28 | [+0.04, +0.42] | 0.018 |
| paperqa_eq_disc_date | genes beyond the old tables, per question | 1.59 | 4.45 | -2.86 | [-4.55, -1.23] | 0.001 |
| single_v4 | named, item recall (main measure) | 0.20 | 0.42 | -0.22 | [-0.47, -0.04] | 0.010 |
| single_v4 | named, per-question recall | 0.34 | 0.55 | -0.20 | [-0.39, -0.05] | 0.010 |
| single_v4 | in ledger, item recall | 0.20 | 0.60 | -0.40 | [-0.64, -0.19] | 0.000 |
| single_v4 | ledger candidate, item recall | 0.20 | 0.49 | -0.29 | [-0.55, -0.08] | 0.001 |
| single_v4 | gold paper retrieved | 0.33 | 0.60 | -0.27 | [-0.54, -0.06] | 0.006 |
| single_v4 | genes beyond the old tables, confirmed share | 0.17 | 0.58 | -0.41 | [-0.58, -0.26] | 0.000 |
| single_v4 | genes beyond the old tables, per question | 5.64 | 4.45 | +1.18 | [-0.32, +2.82] | 0.149 |
| iter_v4 | named, item recall (main measure) | 0.36 | 0.42 | -0.07 | [-0.19, +0.03] | 0.244 |
| iter_v4 | named, per-question recall | 0.41 | 0.55 | -0.14 | [-0.30, +0.00] | 0.103 |
| iter_v4 | in ledger, item recall | 0.42 | 0.60 | -0.18 | [-0.37, -0.03] | 0.031 |
| iter_v4 | ledger candidate, item recall | 0.40 | 0.49 | -0.09 | [-0.24, +0.02] | 0.186 |
| iter_v4 | gold paper retrieved | 0.47 | 0.60 | -0.13 | [-0.37, +0.06] | 0.244 |
| iter_v4 | genes beyond the old tables, confirmed share | 0.26 | 0.58 | -0.32 | [-0.50, -0.16] | 0.000 |
| iter_v4 | genes beyond the old tables, per question | 5.77 | 4.45 | +1.32 | [-0.18, +2.64] | 0.088 |
| single_rule12 | named, item recall (main measure) | 0.20 | 0.42 | -0.22 | [-0.47, -0.04] | 0.004 |
| single_rule12 | named, per-question recall | 0.34 | 0.55 | -0.20 | [-0.39, -0.05] | 0.004 |
| single_rule12 | in ledger, item recall | 0.20 | 0.60 | -0.40 | [-0.64, -0.19] | 0.000 |
| single_rule12 | ledger candidate, item recall | 0.20 | 0.49 | -0.29 | [-0.55, -0.08] | 0.002 |
| single_rule12 | gold paper retrieved | 0.33 | 0.60 | -0.27 | [-0.52, -0.06] | 0.009 |
| single_rule12 | genes beyond the old tables, confirmed share | 0.25 | 0.58 | -0.33 | [-0.51, -0.12] | 0.005 |
| single_rule12 | genes beyond the old tables, per question | 3.45 | 4.45 | -1.00 | [-2.14, +0.14] | 0.090 |
| iter_rule12 | named, item recall (main measure) | 0.38 | 0.42 | -0.04 | [-0.16, +0.04] | 0.449 |
| iter_rule12 | named, per-question recall | 0.43 | 0.55 | -0.11 | [-0.27, +0.02] | 0.174 |
| iter_rule12 | in ledger, item recall | 0.42 | 0.60 | -0.18 | [-0.38, -0.02] | 0.035 |
| iter_rule12 | ledger candidate, item recall | 0.40 | 0.49 | -0.09 | [-0.25, +0.02] | 0.188 |
| iter_rule12 | gold paper retrieved | 0.47 | 0.60 | -0.13 | [-0.38, +0.06] | 0.239 |
| iter_rule12 | genes beyond the old tables, confirmed share | 0.43 | 0.58 | -0.15 | [-0.38, +0.10] | 0.225 |
| iter_rule12 | genes beyond the old tables, per question | 3.68 | 4.45 | -0.77 | [-2.05, +0.32] | 0.208 |

## Cost per question (mean; min-max)

| system | questions | publications read | reading calls | search queries issued | distinct search queries | read publications from the new lane |
|---|---|---|---|---|---|---|
| disc | 22 | 31.5 (17-36) | 191.4 (67-332) | 22.0 (22-22) | 18.2 (15-21) | 81% |
| disc_plain | 22 | 31.5 (17-36) | 191.4 (67-332) | 22.0 (22-22) | 18.2 (15-21) | 81% |
| disc_after | 22 | 31.5 (17-36) | 191.4 (67-332) | 22.0 (22-22) | 18.2 (15-21) | 81% |
| disc_main | 22 | 31.5 (17-36) | 191.4 (67-332) | 22.0 (22-22) | 18.2 (15-21) | 81% |
| disc_after_main | 22 | 31.5 (17-36) | 191.4 (67-332) | 22.0 (22-22) | 18.2 (15-21) | 81% |
| disc_lead | 22 | 31.5 (17-36) | 191.4 (67-332) | 22.0 (22-22) | 18.2 (15-21) | 81% |
| disc_after_lead | 22 | 31.5 (17-36) | 191.4 (67-332) | 22.0 (22-22) | 18.2 (15-21) | 81% |
| single_v4 | 22 | 32.8 (14-36) | 184.9 (75-252) | 33.6 (27-44) | 25.7 (22-30) | 66% |
| iter_v4 | 22 | 32.8 (14-36) | 181.3 (58-253) | 32.0 (31-32) | 26.2 (23-30) | 61% |
| single_rule12 | 22 | 32.8 (14-36) | 184.9 (75-252) | 33.6 (27-44) | 25.7 (22-30) | 66% |
| iter_rule12 | 22 | 32.8 (14-36) | 181.3 (58-253) | 32.0 (31-32) | 26.2 (23-30) | 61% |
