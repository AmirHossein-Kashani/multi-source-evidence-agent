# Condition `disc`: results/holdout/v6b_test (docs/HOLDOUT_PLAN.md section 13)

`disc` = the run as it was made (its settings: disc.settings.env). The `disc_*` rows are the same run with
the list made again by replay: `plain` = no condition, `after` = the date condition (2022-12-31), `main` = the
main-finding condition, `lead` = the leading-finding condition (main finding or one of the first 3 genes
of a reading record). `paperqa_eq_disc` and `paperqa_ret_disc` = PaperQA2 on the publications that the run
read and retrieved; `_date` = with the date of the tables in its question.

## Temporal hold-out: 33 questions, 68 gold items (cut-off 2022-12-31)

| system | questions | items named | in fields | in ledger | ledger candidate | questions with a named item | gold paper retrieved | gold paper read | genes/answer | beyond old tables | confirmed by 2026 tables |
|---|---|---|---|---|---|---|---|---|---|---|---|
| disc | 33 | 40/68 (59%) | 40/68 (59%) | 49/68 (72%) | 46/68 (68%) | 18/33 | 58/68 (85%) | 56/68 (82%) | 5.9 | 95 | 48 (51%) |
| disc_plain | 33 | 40/68 (59%) | 40/68 (59%) | 49/68 (72%) | 46/68 (68%) | 18/33 | 58/68 (85%) | 56/68 (82%) | 6.5 | 117 | 49 (42%) |
| disc_after | 33 | 41/68 (60%) | 41/68 (60%) | 49/68 (72%) | 46/68 (68%) | 18/33 | 58/68 (85%) | 56/68 (82%) | 6.1 | 103 | 49 (48%) |
| disc_main | 33 | 40/68 (59%) | 40/68 (59%) | 49/68 (72%) | 46/68 (68%) | 18/33 | 58/68 (85%) | 56/68 (82%) | 5.5 | 84 | 46 (55%) |
| disc_after_main | 33 | 41/68 (60%) | 41/68 (60%) | 49/68 (72%) | 46/68 (68%) | 18/33 | 58/68 (85%) | 56/68 (82%) | 5.4 | 79 | 47 (59%) |
| disc_lead | 33 | 40/68 (59%) | 40/68 (59%) | 49/68 (72%) | 46/68 (68%) | 18/33 | 58/68 (85%) | 56/68 (82%) | 6.0 | 100 | 49 (49%) |
| disc_after_lead | 33 | 41/68 (60%) | 41/68 (60%) | 49/68 (72%) | 46/68 (68%) | 18/33 | 58/68 (85%) | 56/68 (82%) | 5.8 | 91 | 49 (54%) |
| disc_after_lead_k20 | 33 | 44/68 (65%) | 44/68 (65%) | 49/68 (72%) | 46/68 (68%) | 18/33 | 58/68 (85%) | 56/68 (82%) | 6.0 | 99 | 52 (53%) |
| first_run_after_lead | 33 | 36/68 (53%) | 36/68 (53%) | 45/68 (66%) | 41/68 (60%) | 18/33 | 57/68 (84%) | 51/68 (75%) | 6.0 | 94 | 47 (50%) |
| first_run_after_lead_k20 | 33 | 39/68 (57%) | 39/68 (57%) | 45/68 (66%) | 41/68 (60%) | 18/33 | 57/68 (84%) | 51/68 (75%) | 6.2 | 102 | 50 (49%) |

## Item recall (named), cluster bootstrap over questions, B=5000; paired difference to `disc_after_lead`

| system | recall | 95% interval | difference to reference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|
| disc | 0.59 | [0.42, 0.73] | -0.01 | [-0.04, +0.00] | 0.728 |
| disc_plain | 0.59 | [0.41, 0.73] | -0.01 | [-0.04, +0.00] | 0.738 |
| disc_after | 0.60 | [0.41, 0.74] | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_main | 0.59 | [0.41, 0.73] | -0.01 | [-0.04, +0.00] | 0.731 |
| disc_after_main | 0.60 | [0.41, 0.74] | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_lead | 0.59 | [0.42, 0.73] | -0.01 | [-0.04, +0.00] | 0.735 |
| disc_after_lead | 0.60 | [0.41, 0.74] | (reference) | | |
| disc_after_lead_k20 | 0.65 | [0.42, 0.80] | +0.04 | [+0.00, +0.11] | 0.717 |
| first_run_after_lead | 0.53 | [0.33, 0.69] | -0.07 | [-0.25, +0.06] | 0.448 |
| first_run_after_lead_k20 | 0.57 | [0.34, 0.77] | -0.03 | [-0.24, +0.12] | 0.861 |

## Paired differences to `disc_after_lead` (cluster bootstrap over questions, B=5000)

| system | measure | system | reference | difference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|---|
| disc | named, item recall (main measure) | 0.59 | 0.60 | -0.01 | [-0.04, +0.00] | 0.718 |
| disc | named, per-question recall | 0.50 | 0.50 | -0.00 | [-0.01, +0.00] | 0.718 |
| disc | in ledger, item recall | 0.72 | 0.72 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc | ledger candidate, item recall | 0.68 | 0.68 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc | gold paper retrieved | 0.85 | 0.85 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc | genes beyond the old tables, confirmed share | 0.51 | 0.54 | -0.03 | [-0.07, -0.01] | 0.022 |
| disc | genes beyond the old tables, per question | 2.88 | 2.76 | +0.12 | [+0.00, +0.27] | 0.070 |
| disc_plain | named, item recall (main measure) | 0.59 | 0.60 | -0.01 | [-0.04, +0.00] | 0.719 |
| disc_plain | named, per-question recall | 0.50 | 0.50 | -0.00 | [-0.01, +0.00] | 0.719 |
| disc_plain | in ledger, item recall | 0.72 | 0.72 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_plain | ledger candidate, item recall | 0.68 | 0.68 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_plain | gold paper retrieved | 0.85 | 0.85 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_plain | genes beyond the old tables, confirmed share | 0.42 | 0.54 | -0.12 | [-0.22, -0.04] | 0.000 |
| disc_plain | genes beyond the old tables, per question | 3.55 | 2.76 | +0.79 | [+0.24, +1.48] | 0.000 |
| disc_after | named, item recall (main measure) | 0.60 | 0.60 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after | named, per-question recall | 0.50 | 0.50 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after | in ledger, item recall | 0.72 | 0.72 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after | ledger candidate, item recall | 0.68 | 0.68 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after | gold paper retrieved | 0.85 | 0.85 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after | genes beyond the old tables, confirmed share | 0.48 | 0.54 | -0.06 | [-0.15, +0.00] | 0.078 |
| disc_after | genes beyond the old tables, per question | 3.12 | 2.76 | +0.36 | [+0.00, +0.91] | 0.078 |
| disc_main | named, item recall (main measure) | 0.59 | 0.60 | -0.01 | [-0.04, +0.00] | 0.722 |
| disc_main | named, per-question recall | 0.50 | 0.50 | -0.00 | [-0.01, +0.00] | 0.722 |
| disc_main | in ledger, item recall | 0.72 | 0.72 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_main | ledger candidate, item recall | 0.68 | 0.68 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_main | gold paper retrieved | 0.85 | 0.85 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_main | genes beyond the old tables, confirmed share | 0.55 | 0.54 | +0.01 | [-0.05, +0.08] | 0.793 |
| disc_main | genes beyond the old tables, per question | 2.55 | 2.76 | -0.21 | [-0.52, +0.09] | 0.192 |
| disc_after_main | named, item recall (main measure) | 0.60 | 0.60 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_main | named, per-question recall | 0.50 | 0.50 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_main | in ledger, item recall | 0.72 | 0.72 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_main | ledger candidate, item recall | 0.68 | 0.68 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_main | gold paper retrieved | 0.85 | 0.85 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_main | genes beyond the old tables, confirmed share | 0.59 | 0.54 | +0.06 | [+0.01, +0.11] | 0.018 |
| disc_after_main | genes beyond the old tables, per question | 2.39 | 2.76 | -0.36 | [-0.61, -0.15] | 0.000 |
| disc_lead | named, item recall (main measure) | 0.59 | 0.60 | -0.01 | [-0.03, +0.00] | 0.748 |
| disc_lead | named, per-question recall | 0.50 | 0.50 | -0.00 | [-0.01, +0.00] | 0.748 |
| disc_lead | in ledger, item recall | 0.72 | 0.72 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_lead | ledger candidate, item recall | 0.68 | 0.68 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_lead | gold paper retrieved | 0.85 | 0.85 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_lead | genes beyond the old tables, confirmed share | 0.49 | 0.54 | -0.05 | [-0.10, -0.01] | 0.010 |
| disc_lead | genes beyond the old tables, per question | 3.03 | 2.76 | +0.27 | [+0.03, +0.58] | 0.024 |
| disc_after_lead_k20 | named, item recall (main measure) | 0.65 | 0.60 | +0.04 | [+0.00, +0.11] | 0.689 |
| disc_after_lead_k20 | named, per-question recall | 0.51 | 0.50 | +0.01 | [+0.00, +0.02] | 0.689 |
| disc_after_lead_k20 | in ledger, item recall | 0.72 | 0.72 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_lead_k20 | ledger candidate, item recall | 0.68 | 0.68 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_lead_k20 | gold paper retrieved | 0.85 | 0.85 | +0.00 | [+0.00, +0.00] | 1.000 |
| disc_after_lead_k20 | genes beyond the old tables, confirmed share | 0.53 | 0.54 | -0.01 | [-0.06, +0.03] | 0.788 |
| disc_after_lead_k20 | genes beyond the old tables, per question | 3.00 | 2.76 | +0.24 | [+0.00, +0.64] | 0.233 |
| first_run_after_lead | named, item recall (main measure) | 0.53 | 0.60 | -0.07 | [-0.25, +0.06] | 0.464 |
| first_run_after_lead | named, per-question recall | 0.50 | 0.50 | +0.00 | [-0.12, +0.12] | 1.000 |
| first_run_after_lead | in ledger, item recall | 0.66 | 0.72 | -0.06 | [-0.22, +0.04] | 0.744 |
| first_run_after_lead | ledger candidate, item recall | 0.60 | 0.68 | -0.07 | [-0.25, +0.06] | 0.464 |
| first_run_after_lead | gold paper retrieved | 0.84 | 0.85 | -0.01 | [-0.10, +0.04] | 0.927 |
| first_run_after_lead | genes beyond the old tables, confirmed share | 0.50 | 0.54 | -0.04 | [-0.11, +0.01] | 0.131 |
| first_run_after_lead | genes beyond the old tables, per question | 2.85 | 2.76 | +0.09 | [-0.52, +0.76] | 0.809 |
| first_run_after_lead_k20 | named, item recall (main measure) | 0.57 | 0.60 | -0.03 | [-0.23, +0.12] | 0.865 |
| first_run_after_lead_k20 | named, per-question recall | 0.51 | 0.50 | +0.01 | [-0.11, +0.13] | 0.951 |
| first_run_after_lead_k20 | in ledger, item recall | 0.66 | 0.72 | -0.06 | [-0.22, +0.04] | 0.740 |
| first_run_after_lead_k20 | ledger candidate, item recall | 0.60 | 0.68 | -0.07 | [-0.25, +0.06] | 0.452 |
| first_run_after_lead_k20 | gold paper retrieved | 0.84 | 0.85 | -0.01 | [-0.09, +0.04] | 0.899 |
| first_run_after_lead_k20 | genes beyond the old tables, confirmed share | 0.49 | 0.54 | -0.05 | [-0.12, +0.01] | 0.119 |
| first_run_after_lead_k20 | genes beyond the old tables, per question | 3.09 | 2.76 | +0.33 | [-0.33, +1.09] | 0.376 |

## Cost per question (mean; min-max)

| system | questions | publications read | reading calls | search queries issued | distinct search queries | read publications from the new lane |
|---|---|---|---|---|---|---|
| disc | 33 | 31.8 (18-36) | 188.2 (92-267) | 21.9 (20-22) | 17.7 (14-21) | 72% |
| disc_plain | 33 | 31.8 (18-36) | 188.2 (92-267) | 21.9 (20-22) | 17.7 (14-21) | 72% |
| disc_after | 33 | 31.8 (18-36) | 188.2 (92-267) | 21.9 (20-22) | 17.7 (14-21) | 72% |
| disc_main | 33 | 31.8 (18-36) | 188.2 (92-267) | 21.9 (20-22) | 17.7 (14-21) | 72% |
| disc_after_main | 33 | 31.8 (18-36) | 188.2 (92-267) | 21.9 (20-22) | 17.7 (14-21) | 72% |
| disc_lead | 33 | 31.8 (18-36) | 188.2 (92-267) | 21.9 (20-22) | 17.7 (14-21) | 72% |
| disc_after_lead | 33 | 31.8 (18-36) | 188.2 (92-267) | 21.9 (20-22) | 17.7 (14-21) | 72% |
| disc_after_lead_k20 | 33 | 31.8 (18-36) | 188.2 (92-267) | 21.9 (20-22) | 17.7 (14-21) | 72% |
| first_run_after_lead | 33 | 31.8 (18-36) | 193.5 (92-306) | 21.9 (20-22) | 17.8 (14-20) | 75% |
| first_run_after_lead_k20 | 33 | 31.8 (18-36) | 193.5 (92-306) | 21.9 (20-22) | 17.8 (14-20) | 75% |
