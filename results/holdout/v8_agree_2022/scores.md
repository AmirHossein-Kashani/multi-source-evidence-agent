## Temporal hold-out: 33 questions, 68 gold items (cut-off 2022-12-31)

| system | questions | items named | in fields | in ledger | ledger candidate | questions with a named item | gold paper retrieved | gold paper read | genes/answer | beyond old tables | confirmed by 2026 tables |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ours | 33 | 39/68 (57%) | 39/68 (57%) | 45/68 (66%) | 41/68 (60%) | 18/33 | 57/68 (84%) | 51/68 (75%) | 6.2 | 102 | 50 (49%) |
| tiered | 33 | 39/68 (57%) | 39/68 (57%) | 45/68 (66%) | 41/68 (60%) | 18/33 | 57/68 (84%) | 51/68 (75%) | 6.2 | 102 | 50 (49%) |
| agree | 33 | 23/68 (34%) | 23/68 (34%) | 45/68 (66%) | 41/68 (60%) | 16/33 | 57/68 (84%) | 51/68 (75%) | 5.1 | 63 | 30 (48%) |
| paperqa_eq_disc | 33 | 25/68 (37%) | 0/68 (0%) | 0/68 (0%) | 0/68 (0%) | 18/33 | 0/68 (0%) | 0/68 (0%) | 3.3 | 56 | 30 (54%) |
| paperqa_eq_disc_date | 33 | 24/68 (35%) | 0/68 (0%) | 0/68 (0%) | 0/68 (0%) | 17/33 | 0/68 (0%) | 0/68 (0%) | 3.7 | 56 | 31 (55%) |
| paperqa_ret_disc | 33 | 26/68 (38%) | 0/68 (0%) | 0/68 (0%) | 0/68 (0%) | 17/33 | 0/68 (0%) | 0/68 (0%) | 3.9 | 63 | 33 (52%) |
| paperqa_ret_disc_date | 33 | 36/68 (53%) | 0/68 (0%) | 0/68 (0%) | 0/68 (0%) | 17/33 | 0/68 (0%) | 0/68 (0%) | 4.2 | 67 | 41 (61%) |

## Item recall (named), cluster bootstrap over questions, B=5000; paired difference to `agree`

| system | recall | 95% interval | difference to reference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|
| ours | 0.57 | [0.33, 0.76] | +0.24 | [+0.02, +0.47] | 0.026 |
| tiered | 0.57 | [0.33, 0.77] | +0.24 | [+0.02, +0.47] | 0.030 |
| agree | 0.34 | [0.18, 0.55] | (reference) | | |
| paperqa_eq_disc | 0.37 | [0.23, 0.56] | +0.03 | [-0.11, +0.18] | 0.737 |
| paperqa_eq_disc_date | 0.35 | [0.20, 0.57] | +0.01 | [-0.04, +0.07] | 0.795 |
| paperqa_ret_disc | 0.38 | [0.25, 0.56] | +0.04 | [-0.09, +0.20] | 0.646 |
| paperqa_ret_disc_date | 0.53 | [0.31, 0.72] | +0.19 | [-0.11, +0.46] | 0.320 |

## Paired differences to `agree` (cluster bootstrap over questions, B=5000)

| system | measure | system | reference | difference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|---|
| ours | named, item recall (main measure) | 0.57 | 0.34 | +0.24 | [+0.02, +0.48] | 0.027 |
| ours | named, per-question recall | 0.51 | 0.42 | +0.09 | [+0.02, +0.18] | 0.027 |
| ours | in ledger, item recall | 0.66 | 0.66 | +0.00 | [+0.00, +0.00] | 1.000 |
| ours | ledger candidate, item recall | 0.60 | 0.60 | +0.00 | [+0.00, +0.00] | 1.000 |
| ours | gold paper retrieved | 0.84 | 0.84 | +0.00 | [+0.00, +0.00] | 1.000 |
| ours | genes beyond the old tables, confirmed share | 0.49 | 0.48 | +0.01 | [-0.11, +0.15] | 1.000 |
| ours | genes beyond the old tables, per question | 3.09 | 1.91 | +1.18 | [+0.48, +2.12] | 0.000 |
| tiered | named, item recall (main measure) | 0.57 | 0.34 | +0.24 | [+0.02, +0.48] | 0.026 |
| tiered | named, per-question recall | 0.51 | 0.42 | +0.09 | [+0.02, +0.19] | 0.026 |
| tiered | in ledger, item recall | 0.66 | 0.66 | +0.00 | [+0.00, +0.00] | 1.000 |
| tiered | ledger candidate, item recall | 0.60 | 0.60 | +0.00 | [+0.00, +0.00] | 1.000 |
| tiered | gold paper retrieved | 0.84 | 0.84 | +0.00 | [+0.00, +0.00] | 1.000 |
| tiered | genes beyond the old tables, confirmed share | 0.49 | 0.48 | +0.01 | [-0.11, +0.15] | 0.988 |
| tiered | genes beyond the old tables, per question | 3.09 | 1.91 | +1.18 | [+0.48, +2.09] | 0.000 |
| paperqa_eq_disc | named, item recall (main measure) | 0.37 | 0.34 | +0.03 | [-0.11, +0.17] | 0.748 |
| paperqa_eq_disc | named, per-question recall | 0.44 | 0.42 | +0.03 | [-0.08, +0.14] | 0.638 |
| paperqa_eq_disc | in ledger, item recall | 0.00 | 0.66 | -0.66 | [-0.84, -0.43] | 0.000 |
| paperqa_eq_disc | ledger candidate, item recall | 0.00 | 0.60 | -0.60 | [-0.79, -0.37] | 0.000 |
| paperqa_eq_disc | gold paper retrieved | 0.00 | 0.84 | -0.84 | [-0.94, -0.68] | 0.000 |
| paperqa_eq_disc | genes beyond the old tables, confirmed share | 0.54 | 0.48 | +0.06 | [-0.10, +0.19] | 0.394 |
| paperqa_eq_disc | genes beyond the old tables, per question | 1.70 | 1.91 | -0.21 | [-0.73, +0.30] | 0.454 |
| paperqa_eq_disc_date | named, item recall (main measure) | 0.35 | 0.34 | +0.01 | [-0.04, +0.07] | 0.795 |
| paperqa_eq_disc_date | named, per-question recall | 0.42 | 0.42 | +0.01 | [-0.08, +0.09] | 0.920 |
| paperqa_eq_disc_date | in ledger, item recall | 0.00 | 0.66 | -0.66 | [-0.84, -0.43] | 0.000 |
| paperqa_eq_disc_date | ledger candidate, item recall | 0.00 | 0.60 | -0.60 | [-0.79, -0.37] | 0.000 |
| paperqa_eq_disc_date | gold paper retrieved | 0.00 | 0.84 | -0.84 | [-0.94, -0.68] | 0.000 |
| paperqa_eq_disc_date | genes beyond the old tables, confirmed share | 0.55 | 0.48 | +0.08 | [-0.04, +0.19] | 0.193 |
| paperqa_eq_disc_date | genes beyond the old tables, per question | 1.70 | 1.91 | -0.21 | [-0.67, +0.21] | 0.372 |
| paperqa_ret_disc | named, item recall (main measure) | 0.38 | 0.34 | +0.04 | [-0.09, +0.19] | 0.670 |
| paperqa_ret_disc | named, per-question recall | 0.41 | 0.42 | -0.00 | [-0.13, +0.12] | 0.984 |
| paperqa_ret_disc | in ledger, item recall | 0.00 | 0.66 | -0.66 | [-0.84, -0.43] | 0.000 |
| paperqa_ret_disc | ledger candidate, item recall | 0.00 | 0.60 | -0.60 | [-0.79, -0.37] | 0.000 |
| paperqa_ret_disc | gold paper retrieved | 0.00 | 0.84 | -0.84 | [-0.94, -0.69] | 0.000 |
| paperqa_ret_disc | genes beyond the old tables, confirmed share | 0.52 | 0.48 | +0.05 | [-0.12, +0.20] | 0.561 |
| paperqa_ret_disc | genes beyond the old tables, per question | 1.91 | 1.91 | +0.00 | [-0.61, +0.58] | 1.000 |
| paperqa_ret_disc_date | named, item recall (main measure) | 0.53 | 0.34 | +0.19 | [-0.12, +0.45] | 0.354 |
| paperqa_ret_disc_date | named, per-question recall | 0.43 | 0.42 | +0.02 | [-0.11, +0.15] | 0.814 |
| paperqa_ret_disc_date | in ledger, item recall | 0.00 | 0.66 | -0.66 | [-0.84, -0.43] | 0.000 |
| paperqa_ret_disc_date | ledger candidate, item recall | 0.00 | 0.60 | -0.60 | [-0.78, -0.37] | 0.000 |
| paperqa_ret_disc_date | gold paper retrieved | 0.00 | 0.84 | -0.84 | [-0.94, -0.68] | 0.000 |
| paperqa_ret_disc_date | genes beyond the old tables, confirmed share | 0.61 | 0.48 | +0.14 | [-0.07, +0.32] | 0.233 |
| paperqa_ret_disc_date | genes beyond the old tables, per question | 2.03 | 1.91 | +0.12 | [-0.64, +1.03] | 0.902 |
