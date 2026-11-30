## Temporal hold-out: 19 questions, 56 gold items (cut-off 2016-12-31)

| system | questions | items named | in fields | in ledger | ledger candidate | questions with a named item | gold paper retrieved | gold paper read | genes/answer | beyond old tables | confirmed by 2026 tables |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ours | 19 | 10/56 (18%) | 10/56 (18%) | 18/56 (32%) | 15/56 (27%) | 9/19 | 18/56 (32%) | 16/56 (29%) | 7.2 | 79 | 31 (39%) |
| tiered | 19 | 10/56 (18%) | 10/56 (18%) | 18/56 (32%) | 15/56 (27%) | 9/19 | 18/56 (32%) | 16/56 (29%) | 7.2 | 79 | 31 (39%) |
| agree | 19 | 8/56 (14%) | 6/56 (11%) | 18/56 (32%) | 15/56 (27%) | 7/19 | 18/56 (32%) | 16/56 (29%) | 5.1 | 39 | 25 (64%) |
| paperqa_eq_disc | 19 | 3/56 (5%) | 0/56 (0%) | 0/56 (0%) | 0/56 (0%) | 3/19 | 0/56 (0%) | 0/56 (0%) | 4.2 | 37 | 16 (43%) |
| paperqa_eq_disc_date | 19 | 6/56 (11%) | 0/56 (0%) | 0/56 (0%) | 0/56 (0%) | 6/19 | 0/56 (0%) | 0/56 (0%) | 3.4 | 29 | 20 (69%) |
| paperqa_ret_disc | 19 | 6/56 (11%) | 0/56 (0%) | 0/56 (0%) | 0/56 (0%) | 6/19 | 0/56 (0%) | 0/56 (0%) | 2.8 | 23 | 10 (43%) |
| paperqa_ret_disc_date | 19 | 5/56 (9%) | 0/56 (0%) | 0/56 (0%) | 0/56 (0%) | 5/19 | 0/56 (0%) | 0/56 (0%) | 3.5 | 33 | 21 (64%) |

## Item recall (named), cluster bootstrap over questions, B=5000; paired difference to `agree`

| system | recall | 95% interval | difference to reference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|
| ours | 0.18 | [0.08, 0.38] | +0.04 | [+0.00, +0.12] | 0.255 |
| tiered | 0.18 | [0.09, 0.38] | +0.04 | [+0.00, +0.12] | 0.239 |
| agree | 0.14 | [0.06, 0.31] | (reference) | | |
| paperqa_eq_disc | 0.05 | [0.00, 0.15] | -0.09 | [-0.22, -0.02] | 0.025 |
| paperqa_eq_disc_date | 0.11 | [0.04, 0.23] | -0.04 | [-0.15, +0.00] | 0.706 |
| paperqa_ret_disc | 0.11 | [0.03, 0.28] | -0.04 | [-0.15, +0.08] | 0.632 |
| paperqa_ret_disc_date | 0.09 | [0.02, 0.26] | -0.05 | [-0.17, +0.06] | 0.407 |

## Paired differences to `agree` (cluster bootstrap over questions, B=5000)

| system | measure | system | reference | difference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|---|
| ours | named, item recall (main measure) | 0.18 | 0.14 | +0.04 | [+0.00, +0.12] | 0.225 |
| ours | named, per-question recall | 0.34 | 0.26 | +0.08 | [+0.00, +0.21] | 0.225 |
| ours | in ledger, item recall | 0.32 | 0.32 | +0.00 | [+0.00, +0.00] | 1.000 |
| ours | ledger candidate, item recall | 0.27 | 0.27 | +0.00 | [+0.00, +0.00] | 1.000 |
| ours | gold paper retrieved | 0.32 | 0.32 | +0.00 | [+0.00, +0.00] | 1.000 |
| ours | genes beyond the old tables, confirmed share | 0.39 | 0.64 | -0.25 | [-0.41, -0.03] | 0.028 |
| ours | genes beyond the old tables, per question | 4.16 | 2.05 | +2.11 | [+1.16, +3.21] | 0.000 |
| tiered | named, item recall (main measure) | 0.18 | 0.14 | +0.04 | [+0.00, +0.12] | 0.235 |
| tiered | named, per-question recall | 0.34 | 0.26 | +0.08 | [+0.00, +0.21] | 0.235 |
| tiered | in ledger, item recall | 0.32 | 0.32 | +0.00 | [+0.00, +0.00] | 1.000 |
| tiered | ledger candidate, item recall | 0.27 | 0.27 | +0.00 | [+0.00, +0.00] | 1.000 |
| tiered | gold paper retrieved | 0.32 | 0.32 | +0.00 | [+0.00, +0.00] | 1.000 |
| tiered | genes beyond the old tables, confirmed share | 0.39 | 0.64 | -0.25 | [-0.41, -0.03] | 0.033 |
| tiered | genes beyond the old tables, per question | 4.16 | 2.05 | +2.11 | [+1.16, +3.21] | 0.000 |
| paperqa_eq_disc | named, item recall (main measure) | 0.05 | 0.14 | -0.09 | [-0.22, -0.02] | 0.018 |
| paperqa_eq_disc | named, per-question recall | 0.11 | 0.26 | -0.14 | [-0.30, -0.01] | 0.018 |
| paperqa_eq_disc | in ledger, item recall | 0.00 | 0.32 | -0.32 | [-0.56, -0.16] | 0.000 |
| paperqa_eq_disc | ledger candidate, item recall | 0.00 | 0.27 | -0.27 | [-0.52, -0.13] | 0.000 |
| paperqa_eq_disc | gold paper retrieved | 0.00 | 0.32 | -0.32 | [-0.67, -0.12] | 0.000 |
| paperqa_eq_disc | genes beyond the old tables, confirmed share | 0.43 | 0.64 | -0.21 | [-0.54, +0.02] | 0.080 |
| paperqa_eq_disc | genes beyond the old tables, per question | 1.95 | 2.05 | -0.11 | [-1.11, +0.84] | 0.859 |
| paperqa_eq_disc_date | named, item recall (main measure) | 0.11 | 0.14 | -0.04 | [-0.14, +0.00] | 0.717 |
| paperqa_eq_disc_date | named, per-question recall | 0.22 | 0.26 | -0.04 | [-0.11, +0.00] | 0.717 |
| paperqa_eq_disc_date | in ledger, item recall | 0.00 | 0.32 | -0.32 | [-0.56, -0.16] | 0.000 |
| paperqa_eq_disc_date | ledger candidate, item recall | 0.00 | 0.27 | -0.27 | [-0.51, -0.13] | 0.000 |
| paperqa_eq_disc_date | gold paper retrieved | 0.00 | 0.32 | -0.32 | [-0.68, -0.12] | 0.000 |
| paperqa_eq_disc_date | genes beyond the old tables, confirmed share | 0.69 | 0.64 | +0.05 | [-0.18, +0.19] | 0.767 |
| paperqa_eq_disc_date | genes beyond the old tables, per question | 1.53 | 2.05 | -0.53 | [-1.11, -0.05] | 0.032 |
| paperqa_ret_disc | named, item recall (main measure) | 0.11 | 0.14 | -0.04 | [-0.15, +0.08] | 0.593 |
| paperqa_ret_disc | named, per-question recall | 0.25 | 0.26 | -0.01 | [-0.19, +0.16] | 0.874 |
| paperqa_ret_disc | in ledger, item recall | 0.00 | 0.32 | -0.32 | [-0.56, -0.16] | 0.000 |
| paperqa_ret_disc | ledger candidate, item recall | 0.00 | 0.27 | -0.27 | [-0.51, -0.13] | 0.000 |
| paperqa_ret_disc | gold paper retrieved | 0.00 | 0.32 | -0.32 | [-0.68, -0.11] | 0.000 |
| paperqa_ret_disc | genes beyond the old tables, confirmed share | 0.43 | 0.64 | -0.21 | [-0.40, +0.10] | 0.171 |
| paperqa_ret_disc | genes beyond the old tables, per question | 1.21 | 2.05 | -0.84 | [-2.32, +0.26] | 0.211 |
| paperqa_ret_disc_date | named, item recall (main measure) | 0.09 | 0.14 | -0.05 | [-0.17, +0.06] | 0.375 |
| paperqa_ret_disc_date | named, per-question recall | 0.24 | 0.26 | -0.02 | [-0.19, +0.15] | 0.813 |
| paperqa_ret_disc_date | in ledger, item recall | 0.00 | 0.32 | -0.32 | [-0.56, -0.16] | 0.000 |
| paperqa_ret_disc_date | ledger candidate, item recall | 0.00 | 0.27 | -0.27 | [-0.51, -0.13] | 0.000 |
| paperqa_ret_disc_date | gold paper retrieved | 0.00 | 0.32 | -0.32 | [-0.68, -0.12] | 0.000 |
| paperqa_ret_disc_date | genes beyond the old tables, confirmed share | 0.64 | 0.64 | -0.00 | [-0.21, +0.14] | 1.000 |
| paperqa_ret_disc_date | genes beyond the old tables, per question | 1.74 | 2.05 | -0.32 | [-1.16, +0.37] | 0.462 |
