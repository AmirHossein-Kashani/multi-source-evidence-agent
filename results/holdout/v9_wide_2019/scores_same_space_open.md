## Temporal hold-out: 22 questions, 45 gold items (cut-off 2019-12-31)

| system | questions | items named | in fields | in ledger | ledger candidate | questions with a named item | gold paper retrieved | gold paper read | genes/answer | beyond old tables | confirmed by 2026 tables |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ours | 22 | 24/45 (53%) | 24/45 (53%) | 30/45 (67%) | 26/45 (58%) | 16/22 | 32/45 (71%) | 32/45 (71%) | 6.5 | 88 | 62 (70%) |
| eq_disc | 22 | 14/45 (31%) | 0/45 (0%) | 0/45 (0%) | 0/45 (0%) | 11/22 | 0/45 (0%) | 0/45 (0%) | 4.2 | 46 | 34 (74%) |
| eq_disc_date | 22 | 12/45 (27%) | 0/45 (0%) | 0/45 (0%) | 0/45 (0%) | 9/22 | 0/45 (0%) | 0/45 (0%) | 4.1 | 55 | 30 (55%) |
| ret_disc | 22 | 11/45 (24%) | 0/45 (0%) | 0/45 (0%) | 0/45 (0%) | 10/22 | 0/45 (0%) | 0/45 (0%) | 3.9 | 45 | 29 (64%) |
| ret_disc_date | 22 | 13/45 (29%) | 0/45 (0%) | 0/45 (0%) | 0/45 (0%) | 11/22 | 0/45 (0%) | 0/45 (0%) | 4.5 | 59 | 34 (58%) |

## Item recall (named), cluster bootstrap over questions, B=5000; paired difference to `ours`

| system | recall | 95% interval | difference to reference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|
| ours | 0.53 | [0.29, 0.85] | (reference) | | |
| eq_disc | 0.31 | [0.14, 0.57] | -0.22 | [-0.41, -0.09] | 0.000 |
| eq_disc_date | 0.27 | [0.11, 0.50] | -0.27 | [-0.47, -0.12] | 0.000 |
| ret_disc | 0.24 | [0.11, 0.45] | -0.29 | [-0.50, -0.12] | 0.000 |
| ret_disc_date | 0.29 | [0.13, 0.54] | -0.24 | [-0.44, -0.10] | 0.000 |

## Paired differences to `ours` (cluster bootstrap over questions, B=5000)

| system | measure | system | reference | difference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|---|
| eq_disc | named, item recall (main measure) | 0.31 | 0.53 | -0.22 | [-0.41, -0.08] | 0.000 |
| eq_disc | named, per-question recall | 0.47 | 0.67 | -0.19 | [-0.34, -0.07] | 0.000 |
| eq_disc | in ledger, item recall | 0.00 | 0.67 | -0.67 | [-0.91, -0.45] | 0.000 |
| eq_disc | ledger candidate, item recall | 0.00 | 0.58 | -0.58 | [-0.87, -0.35] | 0.000 |
| eq_disc | gold paper retrieved | 0.00 | 0.71 | -0.71 | [-1.00, -0.41] | 0.000 |
| eq_disc | genes beyond the old tables, confirmed share | 0.74 | 0.70 | +0.03 | [-0.11, +0.15] | 0.686 |
| eq_disc | genes beyond the old tables, per question | 2.09 | 4.00 | -1.91 | [-3.14, -0.82] | 0.000 |
| eq_disc_date | named, item recall (main measure) | 0.27 | 0.53 | -0.27 | [-0.48, -0.12] | 0.000 |
| eq_disc_date | named, per-question recall | 0.38 | 0.67 | -0.28 | [-0.45, -0.14] | 0.000 |
| eq_disc_date | in ledger, item recall | 0.00 | 0.67 | -0.67 | [-0.91, -0.46] | 0.000 |
| eq_disc_date | ledger candidate, item recall | 0.00 | 0.58 | -0.58 | [-0.87, -0.36] | 0.000 |
| eq_disc_date | gold paper retrieved | 0.00 | 0.71 | -0.71 | [-1.00, -0.42] | 0.000 |
| eq_disc_date | genes beyond the old tables, confirmed share | 0.55 | 0.70 | -0.16 | [-0.33, +0.03] | 0.099 |
| eq_disc_date | genes beyond the old tables, per question | 2.50 | 4.00 | -1.50 | [-2.91, -0.14] | 0.030 |
| ret_disc | named, item recall (main measure) | 0.24 | 0.53 | -0.29 | [-0.50, -0.12] | 0.000 |
| ret_disc | named, per-question recall | 0.40 | 0.67 | -0.27 | [-0.42, -0.11] | 0.000 |
| ret_disc | in ledger, item recall | 0.00 | 0.67 | -0.67 | [-0.91, -0.45] | 0.000 |
| ret_disc | ledger candidate, item recall | 0.00 | 0.58 | -0.58 | [-0.86, -0.35] | 0.000 |
| ret_disc | gold paper retrieved | 0.00 | 0.71 | -0.71 | [-1.00, -0.41] | 0.000 |
| ret_disc | genes beyond the old tables, confirmed share | 0.64 | 0.70 | -0.06 | [-0.30, +0.16] | 0.601 |
| ret_disc | genes beyond the old tables, per question | 2.05 | 4.00 | -1.95 | [-3.36, -0.64] | 0.001 |
| ret_disc_date | named, item recall (main measure) | 0.29 | 0.53 | -0.24 | [-0.43, -0.10] | 0.000 |
| ret_disc_date | named, per-question recall | 0.44 | 0.67 | -0.23 | [-0.38, -0.10] | 0.000 |
| ret_disc_date | in ledger, item recall | 0.00 | 0.67 | -0.67 | [-0.91, -0.45] | 0.000 |
| ret_disc_date | ledger candidate, item recall | 0.00 | 0.58 | -0.58 | [-0.86, -0.34] | 0.000 |
| ret_disc_date | gold paper retrieved | 0.00 | 0.71 | -0.71 | [-1.00, -0.40] | 0.000 |
| ret_disc_date | genes beyond the old tables, confirmed share | 0.58 | 0.70 | -0.13 | [-0.33, +0.06] | 0.211 |
| ret_disc_date | genes beyond the old tables, per question | 2.68 | 4.00 | -1.32 | [-2.77, +0.05] | 0.066 |
