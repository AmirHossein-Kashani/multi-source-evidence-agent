## Temporal hold-out: 19 questions, 56 gold items (cut-off 2016-12-31)

| system | questions | items named | in fields | in ledger | ledger candidate | questions with a named item | gold paper retrieved | gold paper read | genes/answer | beyond old tables | confirmed by 2026 tables |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ours | 19 | 14/56 (25%) | 14/56 (25%) | 25/56 (45%) | 21/56 (38%) | 13/19 | 46/56 (82%) | 41/56 (73%) | 6.6 | 84 | 47 (56%) |
| eq_disc | 19 | 5/56 (9%) | 0/56 (0%) | 0/56 (0%) | 0/56 (0%) | 5/19 | 0/56 (0%) | 0/56 (0%) | 3.8 | 37 | 19 (51%) |
| eq_disc_date | 19 | 8/56 (14%) | 0/56 (0%) | 0/56 (0%) | 0/56 (0%) | 8/19 | 0/56 (0%) | 0/56 (0%) | 3.5 | 39 | 25 (64%) |
| eq_disc_known_k110 | 19 | 9/56 (16%) | 0/56 (0%) | 0/56 (0%) | 0/56 (0%) | 9/19 | 0/56 (0%) | 0/56 (0%) | 7.2 | 56 | 32 (57%) |
| ret_disc | 19 | 8/56 (14%) | 0/56 (0%) | 0/56 (0%) | 0/56 (0%) | 8/19 | 0/56 (0%) | 0/56 (0%) | 3.8 | 44 | 25 (57%) |
| ret_disc_date | 19 | 9/56 (16%) | 0/56 (0%) | 0/56 (0%) | 0/56 (0%) | 8/19 | 0/56 (0%) | 0/56 (0%) | 4.7 | 60 | 40 (67%) |
| ret_disc_date_k110 | 19 | 11/56 (20%) | 0/56 (0%) | 0/56 (0%) | 0/56 (0%) | 9/19 | 0/56 (0%) | 0/56 (0%) | 5.2 | 45 | 34 (76%) |
| ret_disc_known | 19 | 7/56 (12%) | 0/56 (0%) | 0/56 (0%) | 0/56 (0%) | 7/19 | 0/56 (0%) | 0/56 (0%) | 8.1 | 50 | 35 (70%) |
| ret_disc_known_k110 | 19 | 16/56 (29%) | 0/56 (0%) | 0/56 (0%) | 0/56 (0%) | 10/19 | 0/56 (0%) | 0/56 (0%) | 13.0 | 77 | 45 (58%) |

## Item recall (named), cluster bootstrap over questions, B=5000; paired difference to `ours`

| system | recall | 95% interval | difference to reference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|
| ours | 0.25 | [0.13, 0.53] | (reference) | | |
| eq_disc | 0.09 | [0.02, 0.25] | -0.16 | [-0.35, -0.07] | 0.000 |
| eq_disc_date | 0.14 | [0.05, 0.35] | -0.11 | [-0.26, -0.01] | 0.041 |
| eq_disc_known_k110 | 0.16 | [0.07, 0.38] | -0.09 | [-0.25, +0.00] | 0.076 |
| ret_disc | 0.14 | [0.05, 0.35] | -0.11 | [-0.28, -0.01] | 0.048 |
| ret_disc_date | 0.16 | [0.06, 0.39] | -0.09 | [-0.26, +0.02] | 0.136 |
| ret_disc_date_k110 | 0.20 | [0.08, 0.45] | -0.05 | [-0.22, +0.07] | 0.448 |
| ret_disc_known | 0.12 | [0.04, 0.31] | -0.12 | [-0.31, -0.02] | 0.022 |
| ret_disc_known_k110 | 0.29 | [0.10, 0.62] | +0.04 | [-0.18, +0.27] | 0.834 |

## Paired differences to `ours` (cluster bootstrap over questions, B=5000)

| system | measure | system | reference | difference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|---|
| eq_disc | named, item recall (main measure) | 0.09 | 0.25 | -0.16 | [-0.35, -0.07] | 0.000 |
| eq_disc | named, per-question recall | 0.24 | 0.52 | -0.29 | [-0.48, -0.11] | 0.000 |
| eq_disc | in ledger, item recall | 0.00 | 0.45 | -0.45 | [-0.82, -0.23] | 0.000 |
| eq_disc | ledger candidate, item recall | 0.00 | 0.38 | -0.38 | [-0.71, -0.19] | 0.000 |
| eq_disc | gold paper retrieved | 0.00 | 0.82 | -0.82 | [-0.98, -0.51] | 0.000 |
| eq_disc | genes beyond the old tables, confirmed share | 0.51 | 0.56 | -0.05 | [-0.28, +0.10] | 0.537 |
| eq_disc | genes beyond the old tables, per question | 1.95 | 4.42 | -2.47 | [-3.53, -1.53] | 0.000 |
| eq_disc_date | named, item recall (main measure) | 0.14 | 0.25 | -0.11 | [-0.27, -0.01] | 0.045 |
| eq_disc_date | named, per-question recall | 0.35 | 0.52 | -0.17 | [-0.34, -0.03] | 0.006 |
| eq_disc_date | in ledger, item recall | 0.00 | 0.45 | -0.45 | [-0.83, -0.22] | 0.000 |
| eq_disc_date | ledger candidate, item recall | 0.00 | 0.38 | -0.38 | [-0.72, -0.19] | 0.000 |
| eq_disc_date | gold paper retrieved | 0.00 | 0.82 | -0.82 | [-0.98, -0.54] | 0.000 |
| eq_disc_date | genes beyond the old tables, confirmed share | 0.64 | 0.56 | +0.08 | [-0.13, +0.26] | 0.470 |
| eq_disc_date | genes beyond the old tables, per question | 2.05 | 4.42 | -2.37 | [-3.42, -1.42] | 0.000 |
| eq_disc_known_k110 | named, item recall (main measure) | 0.16 | 0.25 | -0.09 | [-0.25, +0.00] | 0.096 |
| eq_disc_known_k110 | named, per-question recall | 0.40 | 0.52 | -0.12 | [-0.32, +0.07] | 0.214 |
| eq_disc_known_k110 | in ledger, item recall | 0.00 | 0.45 | -0.45 | [-0.82, -0.22] | 0.000 |
| eq_disc_known_k110 | ledger candidate, item recall | 0.00 | 0.38 | -0.38 | [-0.71, -0.18] | 0.000 |
| eq_disc_known_k110 | gold paper retrieved | 0.00 | 0.82 | -0.82 | [-0.98, -0.52] | 0.000 |
| eq_disc_known_k110 | genes beyond the old tables, confirmed share | 0.57 | 0.56 | +0.01 | [-0.12, +0.14] | 0.907 |
| eq_disc_known_k110 | genes beyond the old tables, per question | 2.95 | 4.42 | -1.47 | [-2.47, -0.53] | 0.002 |
| ret_disc | named, item recall (main measure) | 0.14 | 0.25 | -0.11 | [-0.27, -0.02] | 0.043 |
| ret_disc | named, per-question recall | 0.32 | 0.52 | -0.20 | [-0.38, -0.04] | 0.008 |
| ret_disc | in ledger, item recall | 0.00 | 0.45 | -0.45 | [-0.83, -0.23] | 0.000 |
| ret_disc | ledger candidate, item recall | 0.00 | 0.38 | -0.38 | [-0.71, -0.19] | 0.000 |
| ret_disc | gold paper retrieved | 0.00 | 0.82 | -0.82 | [-0.98, -0.53] | 0.000 |
| ret_disc | genes beyond the old tables, confirmed share | 0.57 | 0.56 | +0.01 | [-0.16, +0.12] | 1.000 |
| ret_disc | genes beyond the old tables, per question | 2.32 | 4.42 | -2.11 | [-2.95, -1.32] | 0.000 |
| ret_disc_date | named, item recall (main measure) | 0.16 | 0.25 | -0.09 | [-0.25, +0.02] | 0.142 |
| ret_disc_date | named, per-question recall | 0.35 | 0.52 | -0.17 | [-0.36, +0.00] | 0.057 |
| ret_disc_date | in ledger, item recall | 0.00 | 0.45 | -0.45 | [-0.82, -0.22] | 0.000 |
| ret_disc_date | ledger candidate, item recall | 0.00 | 0.38 | -0.38 | [-0.71, -0.19] | 0.000 |
| ret_disc_date | gold paper retrieved | 0.00 | 0.82 | -0.82 | [-0.98, -0.51] | 0.000 |
| ret_disc_date | genes beyond the old tables, confirmed share | 0.67 | 0.56 | +0.11 | [-0.09, +0.23] | 0.273 |
| ret_disc_date | genes beyond the old tables, per question | 3.16 | 4.42 | -1.26 | [-2.42, +0.16] | 0.079 |
| ret_disc_date_k110 | named, item recall (main measure) | 0.20 | 0.25 | -0.05 | [-0.22, +0.08] | 0.473 |
| ret_disc_date_k110 | named, per-question recall | 0.38 | 0.52 | -0.14 | [-0.31, +0.01] | 0.074 |
| ret_disc_date_k110 | in ledger, item recall | 0.00 | 0.45 | -0.45 | [-0.82, -0.22] | 0.000 |
| ret_disc_date_k110 | ledger candidate, item recall | 0.00 | 0.38 | -0.38 | [-0.71, -0.19] | 0.000 |
| ret_disc_date_k110 | gold paper retrieved | 0.00 | 0.82 | -0.82 | [-0.98, -0.53] | 0.000 |
| ret_disc_date_k110 | genes beyond the old tables, confirmed share | 0.76 | 0.56 | +0.20 | [-0.01, +0.40] | 0.062 |
| ret_disc_date_k110 | genes beyond the old tables, per question | 2.37 | 4.42 | -2.05 | [-4.00, -0.21] | 0.035 |
| ret_disc_known | named, item recall (main measure) | 0.12 | 0.25 | -0.12 | [-0.31, -0.03] | 0.017 |
| ret_disc_known | named, per-question recall | 0.27 | 0.52 | -0.25 | [-0.45, -0.07] | 0.001 |
| ret_disc_known | in ledger, item recall | 0.00 | 0.45 | -0.45 | [-0.82, -0.22] | 0.000 |
| ret_disc_known | ledger candidate, item recall | 0.00 | 0.38 | -0.38 | [-0.70, -0.19] | 0.000 |
| ret_disc_known | gold paper retrieved | 0.00 | 0.82 | -0.82 | [-0.98, -0.52] | 0.000 |
| ret_disc_known | genes beyond the old tables, confirmed share | 0.70 | 0.56 | +0.14 | [-0.11, +0.30] | 0.244 |
| ret_disc_known | genes beyond the old tables, per question | 2.63 | 4.42 | -1.79 | [-3.05, -0.37] | 0.017 |
| ret_disc_known_k110 | named, item recall (main measure) | 0.29 | 0.25 | +0.04 | [-0.19, +0.27] | 0.856 |
| ret_disc_known_k110 | named, per-question recall | 0.45 | 0.52 | -0.07 | [-0.31, +0.16] | 0.529 |
| ret_disc_known_k110 | in ledger, item recall | 0.00 | 0.45 | -0.45 | [-0.82, -0.23] | 0.000 |
| ret_disc_known_k110 | ledger candidate, item recall | 0.00 | 0.38 | -0.38 | [-0.71, -0.19] | 0.000 |
| ret_disc_known_k110 | gold paper retrieved | 0.00 | 0.82 | -0.82 | [-0.98, -0.51] | 0.000 |
| ret_disc_known_k110 | genes beyond the old tables, confirmed share | 0.58 | 0.56 | +0.02 | [-0.14, +0.20] | 0.746 |
| ret_disc_known_k110 | genes beyond the old tables, per question | 4.05 | 4.42 | -0.37 | [-2.00, +1.37] | 0.684 |
