# Condition `disc`: results/holdout/v6_test (docs/HOLDOUT_PLAN.md section 13)

`disc` = the run as it was made (its settings: disc.settings.env). The `disc_*` rows are the same run with
the list made again by replay: `plain` = no condition, `after` = the date condition (2022-12-31), `main` = the
main-finding condition, `lead` = the leading-finding condition (main finding or one of the first 3 genes
of a reading record). `paperqa_eq_disc` and `paperqa_ret_disc` = PaperQA2 on the publications that the run
read and retrieved; `_date` = with the date of the tables in its question.

## Temporal hold-out: 33 questions, 68 gold items (cut-off 2022-12-31)

| system | questions | items named | in fields | in ledger | ledger candidate | questions with a named item | gold paper retrieved | gold paper read | genes/answer | beyond old tables | confirmed by 2026 tables |
|---|---|---|---|---|---|---|---|---|---|---|---|
| disc | 33 | 35/68 (51%) | 35/68 (51%) | 45/68 (66%) | 41/68 (60%) | 18/33 | 57/68 (84%) | 51/68 (75%) | 7.0 | 127 | 47 (37%) |
| disc_plain | 33 | 35/68 (51%) | 35/68 (51%) | 45/68 (66%) | 41/68 (60%) | 18/33 | 57/68 (84%) | 51/68 (75%) | 7.0 | 127 | 47 (37%) |
| disc_after | 33 | 36/68 (53%) | 36/68 (53%) | 45/68 (66%) | 41/68 (60%) | 18/33 | 57/68 (84%) | 51/68 (75%) | 6.5 | 112 | 48 (43%) |
| disc_main | 33 | 35/68 (51%) | 35/68 (51%) | 45/68 (66%) | 41/68 (60%) | 18/33 | 57/68 (84%) | 51/68 (75%) | 5.8 | 88 | 45 (51%) |
| disc_after_main | 33 | 36/68 (53%) | 36/68 (53%) | 45/68 (66%) | 41/68 (60%) | 18/33 | 57/68 (84%) | 51/68 (75%) | 5.7 | 83 | 46 (55%) |
| disc_lead | 33 | 35/68 (51%) | 35/68 (51%) | 45/68 (66%) | 41/68 (60%) | 18/33 | 57/68 (84%) | 51/68 (75%) | 6.2 | 102 | 46 (45%) |
| disc_after_lead | 33 | 36/68 (53%) | 36/68 (53%) | 45/68 (66%) | 41/68 (60%) | 18/33 | 57/68 (84%) | 51/68 (75%) | 6.0 | 94 | 47 (50%) |
| disc_after_lead_k20 | 33 | 39/68 (57%) | 39/68 (57%) | 45/68 (66%) | 41/68 (60%) | 18/33 | 57/68 (84%) | 51/68 (75%) | 6.2 | 102 | 50 (49%) |
| paperqa_eq_disc | 33 | 25/68 (37%) | 0/68 (0%) | 0/68 (0%) | 0/68 (0%) | 18/33 | 0/68 (0%) | 0/68 (0%) | 3.3 | 56 | 30 (54%) |
| paperqa_ret_disc | 33 | 26/68 (38%) | 0/68 (0%) | 0/68 (0%) | 0/68 (0%) | 17/33 | 0/68 (0%) | 0/68 (0%) | 3.9 | 63 | 33 (52%) |
| paperqa_eq_disc_date | 33 | 24/68 (35%) | 0/68 (0%) | 0/68 (0%) | 0/68 (0%) | 17/33 | 0/68 (0%) | 0/68 (0%) | 3.7 | 56 | 31 (55%) |
| paperqa_ret_disc_date | 33 | 36/68 (53%) | 0/68 (0%) | 0/68 (0%) | 0/68 (0%) | 17/33 | 0/68 (0%) | 0/68 (0%) | 4.2 | 67 | 41 (61%) |
| single_v4 | 33 | 19/68 (28%) | 19/68 (28%) | 28/68 (41%) | 26/68 (38%) | 13/33 | 27/68 (40%) | 27/68 (40%) | 8.3 | 169 | 34 (20%) |
| iter_v4 | 33 | 20/68 (29%) | 20/68 (29%) | 28/68 (41%) | 24/68 (35%) | 12/33 | 27/68 (40%) | 24/68 (35%) | 8.2 | 164 | 42 (26%) |
| single_rule12 | 33 | 22/68 (32%) | 22/68 (32%) | 28/68 (41%) | 26/68 (38%) | 14/33 | 27/68 (40%) | 27/68 (40%) | 5.6 | 80 | 35 (44%) |
| iter_rule12 | 33 | 18/68 (26%) | 18/68 (26%) | 28/68 (41%) | 24/68 (35%) | 11/33 | 27/68 (40%) | 24/68 (35%) | 5.5 | 75 | 32 (43%) |

## Item recall (named), cluster bootstrap over questions, B=5000; paired difference to `disc_after_lead`

| system | recall | 95% interval | difference to reference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|
| disc | 0.51 | [0.33, 0.67] | -0.01 | [-0.04, +0.00] | 0.728 |
| disc_plain | 0.51 | [0.33, 0.67] | -0.01 | [-0.04, +0.00] | 0.738 |
| disc_after | 0.53 | [0.33, 0.68] | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_main | 0.51 | [0.33, 0.67] | -0.01 | [-0.04, +0.00] | 0.731 |
| disc_after_main | 0.53 | [0.34, 0.69] | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_lead | 0.51 | [0.33, 0.67] | -0.01 | [-0.04, +0.00] | 0.735 |
| disc_after_lead | 0.53 | [0.33, 0.69] | (reference) | | |
| disc_after_lead_k20 | 0.57 | [0.34, 0.76] | +0.04 | [+0.00, +0.11] | 0.717 |
| paperqa_eq_disc | 0.37 | [0.23, 0.56] | -0.16 | [-0.36, +0.06] | 0.250 |
| paperqa_ret_disc | 0.38 | [0.24, 0.57] | -0.15 | [-0.33, +0.06] | 0.248 |
| paperqa_eq_disc_date | 0.35 | [0.20, 0.56] | -0.18 | [-0.37, +0.02] | 0.131 |
| paperqa_ret_disc_date | 0.53 | [0.31, 0.72] | +0.00 | [-0.18, +0.13] | 1.000 |
| single_v4 | 0.28 | [0.15, 0.45] | -0.25 | [-0.46, +0.02] | 0.073 |
| iter_v4 | 0.29 | [0.14, 0.49] | -0.24 | [-0.48, +0.07] | 0.156 |
| single_rule12 | 0.32 | [0.16, 0.53] | -0.21 | [-0.46, +0.12] | 0.241 |
| iter_rule12 | 0.26 | [0.12, 0.47] | -0.26 | [-0.51, +0.07] | 0.139 |

## Paired differences to `disc_after_lead` (cluster bootstrap over questions, B=5000)

| system | measure | system | reference | difference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|---|
| disc | named, item recall (main measure) | 0.51 | 0.53 | -0.01 | [-0.04, +0.00] | 0.718 |
| disc | named, per-question recall | 0.50 | 0.50 | -0.00 | [-0.01, +0.00] | 0.718 |
| disc | in ledger, item recall | 0.66 | 0.66 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc | ledger candidate, item recall | 0.60 | 0.60 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc | gold paper retrieved | 0.84 | 0.84 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc | genes beyond the old tables, confirmed share | 0.37 | 0.50 | -0.13 | [-0.24, -0.05] | 0.000 |
| disc | genes beyond the old tables, per question | 3.85 | 2.85 | +1.00 | [+0.33, +1.82] | 0.000 |
| disc_plain | named, item recall (main measure) | 0.51 | 0.53 | -0.01 | [-0.04, +0.00] | 0.719 |
| disc_plain | named, per-question recall | 0.50 | 0.50 | -0.00 | [-0.01, +0.00] | 0.719 |
| disc_plain | in ledger, item recall | 0.66 | 0.66 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_plain | ledger candidate, item recall | 0.60 | 0.60 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_plain | gold paper retrieved | 0.84 | 0.84 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_plain | genes beyond the old tables, confirmed share | 0.37 | 0.50 | -0.13 | [-0.24, -0.05] | 0.000 |
| disc_plain | genes beyond the old tables, per question | 3.85 | 2.85 | +1.00 | [+0.36, +1.76] | 0.000 |
| disc_after | named, item recall (main measure) | 0.53 | 0.53 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after | named, per-question recall | 0.50 | 0.50 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after | in ledger, item recall | 0.66 | 0.66 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after | ledger candidate, item recall | 0.60 | 0.60 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after | gold paper retrieved | 0.84 | 0.84 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after | genes beyond the old tables, confirmed share | 0.43 | 0.50 | -0.07 | [-0.15, -0.01] | 0.002 |
| disc_after | genes beyond the old tables, per question | 3.39 | 2.85 | +0.55 | [+0.09, +1.21] | 0.002 |
| disc_main | named, item recall (main measure) | 0.51 | 0.53 | -0.01 | [-0.04, +0.00] | 0.722 |
| disc_main | named, per-question recall | 0.50 | 0.50 | -0.00 | [-0.01, +0.00] | 0.722 |
| disc_main | in ledger, item recall | 0.66 | 0.66 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_main | ledger candidate, item recall | 0.60 | 0.60 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_main | gold paper retrieved | 0.84 | 0.84 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_main | genes beyond the old tables, confirmed share | 0.51 | 0.50 | +0.01 | [-0.05, +0.07] | 0.728 |
| disc_main | genes beyond the old tables, per question | 2.67 | 2.85 | -0.18 | [-0.48, +0.09] | 0.267 |
| disc_after_main | named, item recall (main measure) | 0.53 | 0.53 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_main | named, per-question recall | 0.50 | 0.50 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_main | in ledger, item recall | 0.66 | 0.66 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_main | ledger candidate, item recall | 0.60 | 0.60 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_main | gold paper retrieved | 0.84 | 0.84 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_main | genes beyond the old tables, confirmed share | 0.55 | 0.50 | +0.05 | [+0.01, +0.10] | 0.009 |
| disc_after_main | genes beyond the old tables, per question | 2.52 | 2.85 | -0.33 | [-0.58, -0.12] | 0.001 |
| disc_lead | named, item recall (main measure) | 0.51 | 0.53 | -0.01 | [-0.03, +0.00] | 0.748 |
| disc_lead | named, per-question recall | 0.50 | 0.50 | -0.00 | [-0.01, +0.00] | 0.748 |
| disc_lead | in ledger, item recall | 0.66 | 0.66 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_lead | ledger candidate, item recall | 0.60 | 0.60 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_lead | gold paper retrieved | 0.84 | 0.84 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_lead | genes beyond the old tables, confirmed share | 0.45 | 0.50 | -0.05 | [-0.11, -0.01] | 0.008 |
| disc_lead | genes beyond the old tables, per question | 3.09 | 2.85 | +0.24 | [+0.03, +0.52] | 0.024 |
| disc_after_lead_k20 | named, item recall (main measure) | 0.57 | 0.53 | +0.04 | [+0.00, +0.11] | 0.689 |
| disc_after_lead_k20 | named, per-question recall | 0.51 | 0.50 | +0.01 | [+0.00, +0.02] | 0.689 |
| disc_after_lead_k20 | in ledger, item recall | 0.66 | 0.66 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_lead_k20 | ledger candidate, item recall | 0.60 | 0.60 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_lead_k20 | gold paper retrieved | 0.84 | 0.84 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_lead_k20 | genes beyond the old tables, confirmed share | 0.49 | 0.50 | -0.01 | [-0.05, +0.03] | 0.843 |
| disc_after_lead_k20 | genes beyond the old tables, per question | 3.09 | 2.85 | +0.24 | [+0.00, +0.64] | 0.233 |
| paperqa_eq_disc | named, item recall (main measure) | 0.37 | 0.53 | -0.16 | [-0.36, +0.06] | 0.267 |
| paperqa_eq_disc | named, per-question recall | 0.44 | 0.50 | -0.05 | [-0.17, +0.06] | 0.352 |
| paperqa_eq_disc | in ledger, item recall | 0.00 | 0.66 | -0.66 | [-0.85, -0.43] | 0.000 |
| paperqa_eq_disc | ledger candidate, item recall | 0.00 | 0.60 | -0.60 | [-0.79, -0.37] | 0.000 |
| paperqa_eq_disc | gold paper retrieved | 0.00 | 0.84 | -0.84 | [-0.94, -0.68] | 0.000 |
| paperqa_eq_disc | genes beyond the old tables, confirmed share | 0.54 | 0.50 | +0.04 | [-0.10, +0.17] | 0.535 |
| paperqa_eq_disc | genes beyond the old tables, per question | 1.70 | 2.85 | -1.15 | [-1.94, -0.42] | 0.002 |
| paperqa_ret_disc | named, item recall (main measure) | 0.38 | 0.53 | -0.15 | [-0.33, +0.06] | 0.252 |
| paperqa_ret_disc | named, per-question recall | 0.41 | 0.50 | -0.08 | [-0.22, +0.05] | 0.211 |
| paperqa_ret_disc | in ledger, item recall | 0.00 | 0.66 | -0.66 | [-0.84, -0.43] | 0.000 |
| paperqa_ret_disc | ledger candidate, item recall | 0.00 | 0.60 | -0.60 | [-0.79, -0.37] | 0.000 |
| paperqa_ret_disc | gold paper retrieved | 0.00 | 0.84 | -0.84 | [-0.95, -0.68] | 0.000 |
| paperqa_ret_disc | genes beyond the old tables, confirmed share | 0.52 | 0.50 | +0.02 | [-0.12, +0.18] | 0.700 |
| paperqa_ret_disc | genes beyond the old tables, per question | 1.91 | 2.85 | -0.94 | [-1.70, -0.27] | 0.006 |
| paperqa_eq_disc_date | named, item recall (main measure) | 0.35 | 0.53 | -0.18 | [-0.37, +0.02] | 0.143 |
| paperqa_eq_disc_date | named, per-question recall | 0.42 | 0.50 | -0.07 | [-0.19, +0.04] | 0.214 |
| paperqa_eq_disc_date | in ledger, item recall | 0.00 | 0.66 | -0.66 | [-0.84, -0.42] | 0.000 |
| paperqa_eq_disc_date | ledger candidate, item recall | 0.00 | 0.60 | -0.60 | [-0.80, -0.36] | 0.000 |
| paperqa_eq_disc_date | gold paper retrieved | 0.00 | 0.84 | -0.84 | [-0.94, -0.68] | 0.000 |
| paperqa_eq_disc_date | genes beyond the old tables, confirmed share | 0.55 | 0.50 | +0.05 | [-0.09, +0.20] | 0.462 |
| paperqa_eq_disc_date | genes beyond the old tables, per question | 1.70 | 2.85 | -1.15 | [-2.00, -0.39] | 0.002 |
| paperqa_ret_disc_date | named, item recall (main measure) | 0.53 | 0.53 | +0.00 | [-0.17, +0.12] | 1.000 |
| paperqa_ret_disc_date | named, per-question recall | 0.43 | 0.50 | -0.06 | [-0.20, +0.06] | 0.336 |
| paperqa_ret_disc_date | in ledger, item recall | 0.00 | 0.66 | -0.66 | [-0.84, -0.43] | 0.000 |
| paperqa_ret_disc_date | ledger candidate, item recall | 0.00 | 0.60 | -0.60 | [-0.79, -0.37] | 0.000 |
| paperqa_ret_disc_date | gold paper retrieved | 0.00 | 0.84 | -0.84 | [-0.94, -0.67] | 0.000 |
| paperqa_ret_disc_date | genes beyond the old tables, confirmed share | 0.61 | 0.50 | +0.11 | [-0.03, +0.25] | 0.127 |
| paperqa_ret_disc_date | genes beyond the old tables, per question | 2.03 | 2.85 | -0.82 | [-1.58, -0.06] | 0.033 |
| single_v4 | named, item recall (main measure) | 0.28 | 0.53 | -0.25 | [-0.47, +0.02] | 0.075 |
| single_v4 | named, per-question recall | 0.31 | 0.50 | -0.19 | [-0.33, -0.05] | 0.007 |
| single_v4 | in ledger, item recall | 0.41 | 0.66 | -0.25 | [-0.55, +0.11] | 0.214 |
| single_v4 | ledger candidate, item recall | 0.38 | 0.60 | -0.22 | [-0.53, +0.13] | 0.298 |
| single_v4 | gold paper retrieved | 0.40 | 0.84 | -0.44 | [-0.67, -0.18] | 0.000 |
| single_v4 | genes beyond the old tables, confirmed share | 0.20 | 0.50 | -0.30 | [-0.48, -0.13] | 0.000 |
| single_v4 | genes beyond the old tables, per question | 5.12 | 2.85 | +2.27 | [+0.76, +3.76] | 0.004 |
| iter_v4 | named, item recall (main measure) | 0.29 | 0.53 | -0.24 | [-0.48, +0.07] | 0.158 |
| iter_v4 | named, per-question recall | 0.31 | 0.50 | -0.19 | [-0.38, -0.00] | 0.050 |
| iter_v4 | in ledger, item recall | 0.41 | 0.66 | -0.25 | [-0.57, +0.12] | 0.243 |
| iter_v4 | ledger candidate, item recall | 0.35 | 0.60 | -0.25 | [-0.56, +0.11] | 0.209 |
| iter_v4 | gold paper retrieved | 0.40 | 0.84 | -0.44 | [-0.68, -0.16] | 0.001 |
| iter_v4 | genes beyond the old tables, confirmed share | 0.26 | 0.50 | -0.24 | [-0.43, -0.06] | 0.007 |
| iter_v4 | genes beyond the old tables, per question | 4.97 | 2.85 | +2.12 | [+0.52, +3.70] | 0.012 |
| single_rule12 | named, item recall (main measure) | 0.32 | 0.53 | -0.21 | [-0.46, +0.12] | 0.246 |
| single_rule12 | named, per-question recall | 0.34 | 0.50 | -0.16 | [-0.32, -0.01] | 0.039 |
| single_rule12 | in ledger, item recall | 0.41 | 0.66 | -0.25 | [-0.55, +0.11] | 0.222 |
| single_rule12 | ledger candidate, item recall | 0.38 | 0.60 | -0.22 | [-0.53, +0.14] | 0.307 |
| single_rule12 | gold paper retrieved | 0.40 | 0.84 | -0.44 | [-0.67, -0.17] | 0.000 |
| single_rule12 | genes beyond the old tables, confirmed share | 0.44 | 0.50 | -0.06 | [-0.26, +0.13] | 0.556 |
| single_rule12 | genes beyond the old tables, per question | 2.42 | 2.85 | -0.42 | [-1.64, +0.82] | 0.529 |
| iter_rule12 | named, item recall (main measure) | 0.26 | 0.53 | -0.26 | [-0.51, +0.06] | 0.122 |
| iter_rule12 | named, per-question recall | 0.28 | 0.50 | -0.22 | [-0.40, -0.04] | 0.016 |
| iter_rule12 | in ledger, item recall | 0.41 | 0.66 | -0.25 | [-0.57, +0.12] | 0.226 |
| iter_rule12 | ledger candidate, item recall | 0.35 | 0.60 | -0.25 | [-0.56, +0.10] | 0.219 |
| iter_rule12 | gold paper retrieved | 0.40 | 0.84 | -0.44 | [-0.68, -0.16] | 0.000 |
| iter_rule12 | genes beyond the old tables, confirmed share | 0.43 | 0.50 | -0.07 | [-0.28, +0.16] | 0.555 |
| iter_rule12 | genes beyond the old tables, per question | 2.27 | 2.85 | -0.58 | [-1.85, +0.67] | 0.382 |

## Cost per question (mean; min-max)

| system | questions | publications read | reading calls | search queries issued | distinct search queries | read publications from the new lane |
|---|---|---|---|---|---|---|
| disc | 33 | 31.8 (18-36) | 193.5 (92-306) | 21.9 (20-22) | 17.8 (14-20) | 75% |
| disc_plain | 33 | 31.8 (18-36) | 193.5 (92-306) | 21.9 (20-22) | 17.8 (14-20) | 75% |
| disc_after | 33 | 31.8 (18-36) | 193.5 (92-306) | 21.9 (20-22) | 17.8 (14-20) | 75% |
| disc_main | 33 | 31.8 (18-36) | 193.5 (92-306) | 21.9 (20-22) | 17.8 (14-20) | 75% |
| disc_after_main | 33 | 31.8 (18-36) | 193.5 (92-306) | 21.9 (20-22) | 17.8 (14-20) | 75% |
| disc_lead | 33 | 31.8 (18-36) | 193.5 (92-306) | 21.9 (20-22) | 17.8 (14-20) | 75% |
| disc_after_lead | 33 | 31.8 (18-36) | 193.5 (92-306) | 21.9 (20-22) | 17.8 (14-20) | 75% |
| disc_after_lead_k20 | 33 | 31.8 (18-36) | 193.5 (92-306) | 21.9 (20-22) | 17.8 (14-20) | 75% |
| single_v4 | 33 | 33.9 (23-36) | 192.7 (117-294) | 32.3 (26-38) | 25.6 (22-29) | 56% |
| iter_v4 | 33 | 33.9 (23-36) | 173.8 (102-312) | 31.9 (30-32) | 25.8 (22-29) | 47% |
| single_rule12 | 33 | 33.9 (23-36) | 192.7 (117-294) | 32.3 (26-38) | 25.6 (22-29) | 56% |
| iter_rule12 | 33 | 33.9 (23-36) | 173.8 (102-312) | 31.9 (30-32) | 25.8 (22-29) | 47% |
