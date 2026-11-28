# Condition `disc`: results/holdout/v7_2016 (docs/HOLDOUT_PLAN.md section 13)

`disc` = the run as it was made (its settings: disc.settings.env). The `disc_*` rows are the same run with
the list made again by replay: `plain` = no condition, `after` = the date condition (2016-12-31), `main` = the
main-finding condition, `lead` = the leading-finding condition (main finding or one of the first 3 genes
of a reading record). `paperqa_eq_disc` and `paperqa_ret_disc` = PaperQA2 on the publications that the run
read and retrieved; `_date` = with the date of the tables in its question.

## Temporal hold-out: 19 questions, 56 gold items (cut-off 2016-12-31)

| system | questions | items named | in fields | in ledger | ledger candidate | questions with a named item | gold paper retrieved | gold paper read | genes/answer | beyond old tables | confirmed by 2026 tables |
|---|---|---|---|---|---|---|---|---|---|---|---|
| disc | 19 | 10/56 (18%) | 10/56 (18%) | 18/56 (32%) | 15/56 (27%) | 9/19 | 18/56 (32%) | 16/56 (29%) | 7.2 | 79 | 31 (39%) |
| disc_plain | 19 | 10/56 (18%) | 10/56 (18%) | 18/56 (32%) | 15/56 (27%) | 9/19 | 18/56 (32%) | 16/56 (29%) | 9.8 | 128 | 31 (24%) |
| disc_after | 19 | 10/56 (18%) | 10/56 (18%) | 18/56 (32%) | 15/56 (27%) | 9/19 | 18/56 (32%) | 16/56 (29%) | 9.3 | 118 | 31 (26%) |
| disc_main | 19 | 10/56 (18%) | 8/56 (14%) | 18/56 (32%) | 15/56 (27%) | 9/19 | 18/56 (32%) | 16/56 (29%) | 6.6 | 68 | 30 (44%) |
| disc_after_main | 19 | 10/56 (18%) | 8/56 (14%) | 18/56 (32%) | 15/56 (27%) | 9/19 | 18/56 (32%) | 16/56 (29%) | 6.5 | 66 | 30 (45%) |
| disc_lead | 19 | 10/56 (18%) | 10/56 (18%) | 18/56 (32%) | 15/56 (27%) | 9/19 | 18/56 (32%) | 16/56 (29%) | 7.4 | 83 | 31 (37%) |
| disc_after_lead | 19 | 10/56 (18%) | 10/56 (18%) | 18/56 (32%) | 15/56 (27%) | 9/19 | 18/56 (32%) | 16/56 (29%) | 7.2 | 79 | 31 (39%) |
| disc_after_lead_k10 | 19 | 10/56 (18%) | 10/56 (18%) | 18/56 (32%) | 15/56 (27%) | 9/19 | 18/56 (32%) | 16/56 (29%) | 6.7 | 69 | 26 (38%) |
| paperqa_eq_disc | 19 | 3/56 (5%) | 0/56 (0%) | 0/56 (0%) | 0/56 (0%) | 3/19 | 0/56 (0%) | 0/56 (0%) | 4.2 | 37 | 16 (43%) |
| paperqa_ret_disc | 19 | 6/56 (11%) | 0/56 (0%) | 0/56 (0%) | 0/56 (0%) | 6/19 | 0/56 (0%) | 0/56 (0%) | 2.8 | 23 | 10 (43%) |
| paperqa_eq_disc_date | 19 | 6/56 (11%) | 0/56 (0%) | 0/56 (0%) | 0/56 (0%) | 6/19 | 0/56 (0%) | 0/56 (0%) | 3.4 | 29 | 20 (69%) |
| paperqa_ret_disc_date | 19 | 5/56 (9%) | 0/56 (0%) | 0/56 (0%) | 0/56 (0%) | 5/19 | 0/56 (0%) | 0/56 (0%) | 3.5 | 33 | 21 (64%) |
| iter | 19 | 9/56 (16%) | 9/56 (16%) | 15/56 (27%) | 9/56 (16%) | 4/19 | 6/56 (11%) | 5/56 (9%) | 8.2 | 87 | 22 (25%) |
| llmonly | 19 | 1/56 (2%) | 1/56 (2%) | 0/56 (0%) | 0/56 (0%) | 1/19 | 0/56 (0%) | 0/56 (0%) | 1.7 | 13 | 2 (15%) |

## Item recall (named), cluster bootstrap over questions, B=5000; paired difference to `disc`

| system | recall | 95% interval | difference to reference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|
| disc | 0.18 | [0.08, 0.38] | (reference) | | |
| disc_plain | 0.18 | [0.09, 0.38] | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after | 0.18 | [0.09, 0.38] | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_main | 0.18 | [0.08, 0.38] | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_main | 0.18 | [0.09, 0.39] | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_lead | 0.18 | [0.09, 0.39] | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_lead | 0.18 | [0.09, 0.38] | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_lead_k10 | 0.18 | [0.09, 0.39] | +0.00 | [+0.00, +0.00] | 1.000 |
| paperqa_eq_disc | 0.05 | [0.00, 0.15] | -0.12 | [-0.29, -0.05] | 0.001 |
| paperqa_ret_disc | 0.11 | [0.03, 0.27] | -0.07 | [-0.20, +0.02] | 0.168 |
| paperqa_eq_disc_date | 0.11 | [0.04, 0.24] | -0.07 | [-0.22, +0.00] | 0.072 |
| paperqa_ret_disc_date | 0.09 | [0.02, 0.25] | -0.09 | [-0.22, +0.00] | 0.091 |
| iter | 0.16 | [0.02, 0.40] | -0.02 | [-0.26, +0.20] | 0.865 |
| llmonly | 0.02 | [0.00, 0.09] | -0.16 | [-0.34, -0.07] | 0.000 |

## Paired differences to `disc` (cluster bootstrap over questions, B=5000)

| system | measure | system | reference | difference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|---|
| disc_plain | named, item recall (main measure) | 0.18 | 0.18 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_plain | named, per-question recall | 0.34 | 0.34 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_plain | in ledger, item recall | 0.32 | 0.32 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_plain | ledger candidate, item recall | 0.27 | 0.27 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_plain | gold paper retrieved | 0.32 | 0.32 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_plain | genes beyond the old tables, confirmed share | 0.24 | 0.39 | -0.15 | [-0.25, -0.04] | 0.000 |
| disc_plain | genes beyond the old tables, per question | 6.74 | 4.16 | +2.58 | [+0.47, +5.00] | 0.000 |
| disc_after | named, item recall (main measure) | 0.18 | 0.18 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after | named, per-question recall | 0.34 | 0.34 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after | in ledger, item recall | 0.32 | 0.32 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after | ledger candidate, item recall | 0.27 | 0.27 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after | gold paper retrieved | 0.32 | 0.32 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after | genes beyond the old tables, confirmed share | 0.26 | 0.39 | -0.13 | [-0.21, -0.03] | 0.000 |
| disc_after | genes beyond the old tables, per question | 6.21 | 4.16 | +2.05 | [+0.37, +4.26] | 0.000 |
| disc_main | named, item recall (main measure) | 0.18 | 0.18 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_main | named, per-question recall | 0.34 | 0.34 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_main | in ledger, item recall | 0.32 | 0.32 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_main | ledger candidate, item recall | 0.27 | 0.27 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_main | gold paper retrieved | 0.32 | 0.32 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_main | genes beyond the old tables, confirmed share | 0.44 | 0.39 | +0.05 | [-0.02, +0.11] | 0.177 |
| disc_main | genes beyond the old tables, per question | 3.58 | 4.16 | -0.58 | [-1.16, -0.11] | 0.019 |
| disc_after_main | named, item recall (main measure) | 0.18 | 0.18 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_main | named, per-question recall | 0.34 | 0.34 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_main | in ledger, item recall | 0.32 | 0.32 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_main | ledger candidate, item recall | 0.27 | 0.27 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_main | gold paper retrieved | 0.32 | 0.32 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_main | genes beyond the old tables, confirmed share | 0.45 | 0.39 | +0.06 | [+0.01, +0.12] | 0.015 |
| disc_after_main | genes beyond the old tables, per question | 3.47 | 4.16 | -0.68 | [-1.21, -0.21] | 0.000 |
| disc_lead | named, item recall (main measure) | 0.18 | 0.18 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_lead | named, per-question recall | 0.34 | 0.34 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_lead | in ledger, item recall | 0.32 | 0.32 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_lead | ledger candidate, item recall | 0.27 | 0.27 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_lead | gold paper retrieved | 0.32 | 0.32 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_lead | genes beyond the old tables, confirmed share | 0.37 | 0.39 | -0.02 | [-0.06, +0.00] | 0.238 |
| disc_lead | genes beyond the old tables, per question | 4.37 | 4.16 | +0.21 | [+0.00, +0.58] | 0.238 |
| disc_after_lead | named, item recall (main measure) | 0.18 | 0.18 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_lead | named, per-question recall | 0.34 | 0.34 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_lead | in ledger, item recall | 0.32 | 0.32 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_lead | ledger candidate, item recall | 0.27 | 0.27 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_lead | gold paper retrieved | 0.32 | 0.32 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_lead | genes beyond the old tables, confirmed share | 0.39 | 0.39 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_lead | genes beyond the old tables, per question | 4.16 | 4.16 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_lead_k10 | named, item recall (main measure) | 0.18 | 0.18 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_lead_k10 | named, per-question recall | 0.34 | 0.34 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_lead_k10 | in ledger, item recall | 0.32 | 0.32 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_lead_k10 | ledger candidate, item recall | 0.27 | 0.27 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_lead_k10 | gold paper retrieved | 0.32 | 0.32 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_lead_k10 | genes beyond the old tables, confirmed share | 0.38 | 0.39 | -0.02 | [-0.03, +0.02] | 0.964 |
| disc_after_lead_k10 | genes beyond the old tables, per question | 3.63 | 4.16 | -0.53 | [-1.58, +0.00] | 0.721 |
| paperqa_eq_disc | named, item recall (main measure) | 0.05 | 0.18 | -0.12 | [-0.29, -0.05] | 0.001 |
| paperqa_eq_disc | named, per-question recall | 0.11 | 0.34 | -0.22 | [-0.41, -0.06] | 0.001 |
| paperqa_eq_disc | in ledger, item recall | 0.00 | 0.32 | -0.32 | [-0.56, -0.16] | 0.000 |
| paperqa_eq_disc | ledger candidate, item recall | 0.00 | 0.27 | -0.27 | [-0.52, -0.13] | 0.000 |
| paperqa_eq_disc | gold paper retrieved | 0.00 | 0.32 | -0.32 | [-0.67, -0.12] | 0.000 |
| paperqa_eq_disc | genes beyond the old tables, confirmed share | 0.43 | 0.39 | +0.04 | [-0.28, +0.26] | 0.914 |
| paperqa_eq_disc | genes beyond the old tables, per question | 1.95 | 4.16 | -2.21 | [-3.74, -0.89] | 0.001 |
| paperqa_ret_disc | named, item recall (main measure) | 0.11 | 0.18 | -0.07 | [-0.20, +0.02] | 0.171 |
| paperqa_ret_disc | named, per-question recall | 0.25 | 0.34 | -0.09 | [-0.27, +0.10] | 0.333 |
| paperqa_ret_disc | in ledger, item recall | 0.00 | 0.32 | -0.32 | [-0.56, -0.16] | 0.000 |
| paperqa_ret_disc | ledger candidate, item recall | 0.00 | 0.27 | -0.27 | [-0.50, -0.13] | 0.000 |
| paperqa_ret_disc | gold paper retrieved | 0.00 | 0.32 | -0.32 | [-0.69, -0.12] | 0.000 |
| paperqa_ret_disc | genes beyond the old tables, confirmed share | 0.43 | 0.39 | +0.04 | [-0.12, +0.27] | 0.591 |
| paperqa_ret_disc | genes beyond the old tables, per question | 1.21 | 4.16 | -2.95 | [-5.16, -1.21] | 0.000 |
| paperqa_eq_disc_date | named, item recall (main measure) | 0.11 | 0.18 | -0.07 | [-0.22, +0.00] | 0.074 |
| paperqa_eq_disc_date | named, per-question recall | 0.22 | 0.34 | -0.11 | [-0.25, +0.00] | 0.074 |
| paperqa_eq_disc_date | in ledger, item recall | 0.00 | 0.32 | -0.32 | [-0.56, -0.16] | 0.000 |
| paperqa_eq_disc_date | ledger candidate, item recall | 0.00 | 0.27 | -0.27 | [-0.51, -0.13] | 0.000 |
| paperqa_eq_disc_date | gold paper retrieved | 0.00 | 0.32 | -0.32 | [-0.68, -0.12] | 0.000 |
| paperqa_eq_disc_date | genes beyond the old tables, confirmed share | 0.69 | 0.39 | +0.30 | [+0.04, +0.44] | 0.018 |
| paperqa_eq_disc_date | genes beyond the old tables, per question | 1.53 | 4.16 | -2.63 | [-4.00, -1.42] | 0.000 |
| paperqa_ret_disc_date | named, item recall (main measure) | 0.09 | 0.18 | -0.09 | [-0.22, +0.00] | 0.085 |
| paperqa_ret_disc_date | named, per-question recall | 0.24 | 0.34 | -0.10 | [-0.29, +0.08] | 0.280 |
| paperqa_ret_disc_date | in ledger, item recall | 0.00 | 0.32 | -0.32 | [-0.56, -0.16] | 0.000 |
| paperqa_ret_disc_date | ledger candidate, item recall | 0.00 | 0.27 | -0.27 | [-0.51, -0.12] | 0.000 |
| paperqa_ret_disc_date | gold paper retrieved | 0.00 | 0.32 | -0.32 | [-0.68, -0.12] | 0.000 |
| paperqa_ret_disc_date | genes beyond the old tables, confirmed share | 0.64 | 0.39 | +0.24 | [-0.03, +0.45] | 0.091 |
| paperqa_ret_disc_date | genes beyond the old tables, per question | 1.74 | 4.16 | -2.42 | [-3.84, -1.26] | 0.000 |
| iter | named, item recall (main measure) | 0.16 | 0.18 | -0.02 | [-0.26, +0.20] | 0.869 |
| iter | named, per-question recall | 0.17 | 0.34 | -0.17 | [-0.41, +0.07] | 0.170 |
| iter | in ledger, item recall | 0.27 | 0.32 | -0.05 | [-0.22, +0.08] | 0.491 |
| iter | ledger candidate, item recall | 0.16 | 0.27 | -0.11 | [-0.30, +0.00] | 0.072 |
| iter | gold paper retrieved | 0.11 | 0.32 | -0.21 | [-0.54, -0.03] | 0.016 |
| iter | genes beyond the old tables, confirmed share | 0.25 | 0.39 | -0.14 | [-0.28, +0.07] | 0.170 |
| iter | genes beyond the old tables, per question | 4.58 | 4.16 | +0.42 | [-1.32, +2.26] | 0.666 |
| llmonly | named, item recall (main measure) | 0.02 | 0.18 | -0.16 | [-0.34, -0.07] | 0.000 |
| llmonly | named, per-question recall | 0.05 | 0.34 | -0.28 | [-0.48, -0.11] | 0.000 |
| llmonly | in ledger, item recall | 0.00 | 0.32 | -0.32 | [-0.56, -0.16] | 0.000 |
| llmonly | ledger candidate, item recall | 0.00 | 0.27 | -0.27 | [-0.50, -0.13] | 0.000 |
| llmonly | gold paper retrieved | 0.00 | 0.32 | -0.32 | [-0.67, -0.12] | 0.000 |
| llmonly | genes beyond the old tables, confirmed share | 0.15 | 0.39 | -0.24 | [-0.50, +0.04] | 0.096 |
| llmonly | genes beyond the old tables, per question | 0.68 | 4.16 | -3.47 | [-6.00, -1.42] | 0.000 |

## Cost per question (mean; min-max)

| system | questions | publications read | reading calls | search queries issued | distinct search queries | read publications from the new lane |
|---|---|---|---|---|---|---|
| disc | 19 | 35.1 (26-36) | 203.5 (121-285) | 21.8 (20-22) | 18.3 (14-21) | 85% |
| disc_plain | 19 | 35.1 (26-36) | 203.5 (121-285) | 21.8 (20-22) | 18.3 (14-21) | 85% |
| disc_after | 19 | 35.1 (26-36) | 203.5 (121-285) | 21.8 (20-22) | 18.3 (14-21) | 85% |
| disc_main | 19 | 35.1 (26-36) | 203.5 (121-285) | 21.8 (20-22) | 18.3 (14-21) | 85% |
| disc_after_main | 19 | 35.1 (26-36) | 203.5 (121-285) | 21.8 (20-22) | 18.3 (14-21) | 85% |
| disc_lead | 19 | 35.1 (26-36) | 203.5 (121-285) | 21.8 (20-22) | 18.3 (14-21) | 85% |
| disc_after_lead | 19 | 35.1 (26-36) | 203.5 (121-285) | 21.8 (20-22) | 18.3 (14-21) | 85% |
| disc_after_lead_k10 | 19 | 35.1 (26-36) | 203.5 (121-285) | 21.8 (20-22) | 18.3 (14-21) | 85% |
| iter | 19 | 34.7 (24-36) | 174.3 (93-278) | 31.6 (26-32) | 27.3 (23-30) | 65% |
| llmonly | 19 | 0.0 (0-0) | 0.0 (0-0) | 0.0 (0-0) | 0.0 (0-0) | 0% |
