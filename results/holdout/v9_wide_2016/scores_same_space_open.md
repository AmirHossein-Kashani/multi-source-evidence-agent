## Temporal hold-out: 19 questions, 56 gold items (cut-off 2016-12-31)

| system | questions | items named | in fields | in ledger | ledger candidate | questions with a named item | gold paper retrieved | gold paper read | genes/answer | beyond old tables | confirmed by 2026 tables |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ours | 19 | 14/56 (25%) | 14/56 (25%) | 25/56 (45%) | 21/56 (38%) | 13/19 | 46/56 (82%) | 41/56 (73%) | 8.2 | 114 | 47 (41%) |
| eq_disc | 19 | 5/56 (9%) | 0/56 (0%) | 0/56 (0%) | 0/56 (0%) | 5/19 | 0/56 (0%) | 0/56 (0%) | 3.9 | 40 | 19 (48%) |
| eq_disc_date | 19 | 8/56 (14%) | 0/56 (0%) | 0/56 (0%) | 0/56 (0%) | 8/19 | 0/56 (0%) | 0/56 (0%) | 3.6 | 41 | 25 (61%) |
| eq_disc_known_k110 | 19 | 9/56 (16%) | 0/56 (0%) | 0/56 (0%) | 0/56 (0%) | 9/19 | 0/56 (0%) | 0/56 (0%) | 8.1 | 72 | 32 (44%) |
| ret_disc | 19 | 8/56 (14%) | 0/56 (0%) | 0/56 (0%) | 0/56 (0%) | 8/19 | 0/56 (0%) | 0/56 (0%) | 4.1 | 49 | 25 (51%) |
| ret_disc_date | 19 | 9/56 (16%) | 0/56 (0%) | 0/56 (0%) | 0/56 (0%) | 8/19 | 0/56 (0%) | 0/56 (0%) | 4.9 | 64 | 40 (62%) |
| ret_disc_date_k110 | 19 | 11/56 (20%) | 0/56 (0%) | 0/56 (0%) | 0/56 (0%) | 9/19 | 0/56 (0%) | 0/56 (0%) | 5.5 | 52 | 34 (65%) |
| ret_disc_known | 19 | 7/56 (12%) | 0/56 (0%) | 0/56 (0%) | 0/56 (0%) | 7/19 | 0/56 (0%) | 0/56 (0%) | 8.4 | 56 | 35 (62%) |
| ret_disc_known_k110 | 19 | 16/56 (29%) | 0/56 (0%) | 0/56 (0%) | 0/56 (0%) | 10/19 | 0/56 (0%) | 0/56 (0%) | 13.8 | 93 | 45 (48%) |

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
| eq_disc | genes beyond the old tables, confirmed share | 0.47 | 0.41 | +0.06 | [-0.15, +0.20] | 0.696 |
| eq_disc | genes beyond the old tables, per question | 2.11 | 6.00 | -3.89 | [-5.37, -2.58] | 0.000 |
| eq_disc_date | named, item recall (main measure) | 0.14 | 0.25 | -0.11 | [-0.27, -0.01] | 0.045 |
| eq_disc_date | named, per-question recall | 0.35 | 0.52 | -0.17 | [-0.34, -0.03] | 0.006 |
| eq_disc_date | in ledger, item recall | 0.00 | 0.45 | -0.45 | [-0.83, -0.22] | 0.000 |
| eq_disc_date | ledger candidate, item recall | 0.00 | 0.38 | -0.38 | [-0.72, -0.19] | 0.000 |
| eq_disc_date | gold paper retrieved | 0.00 | 0.82 | -0.82 | [-0.98, -0.54] | 0.000 |
| eq_disc_date | genes beyond the old tables, confirmed share | 0.61 | 0.41 | +0.20 | [-0.01, +0.37] | 0.072 |
| eq_disc_date | genes beyond the old tables, per question | 2.16 | 6.00 | -3.84 | [-5.53, -2.37] | 0.000 |
| eq_disc_known_k110 | named, item recall (main measure) | 0.16 | 0.25 | -0.09 | [-0.25, +0.00] | 0.096 |
| eq_disc_known_k110 | named, per-question recall | 0.40 | 0.52 | -0.12 | [-0.32, +0.07] | 0.214 |
| eq_disc_known_k110 | in ledger, item recall | 0.00 | 0.45 | -0.45 | [-0.82, -0.22] | 0.000 |
| eq_disc_known_k110 | ledger candidate, item recall | 0.00 | 0.38 | -0.38 | [-0.71, -0.18] | 0.000 |
| eq_disc_known_k110 | gold paper retrieved | 0.00 | 0.82 | -0.82 | [-0.98, -0.52] | 0.000 |
| eq_disc_known_k110 | genes beyond the old tables, confirmed share | 0.44 | 0.41 | +0.03 | [-0.09, +0.16] | 0.599 |
| eq_disc_known_k110 | genes beyond the old tables, per question | 3.79 | 6.00 | -2.21 | [-3.79, -0.79] | 0.002 |
| ret_disc | named, item recall (main measure) | 0.14 | 0.25 | -0.11 | [-0.27, -0.02] | 0.043 |
| ret_disc | named, per-question recall | 0.32 | 0.52 | -0.20 | [-0.38, -0.04] | 0.008 |
| ret_disc | in ledger, item recall | 0.00 | 0.45 | -0.45 | [-0.83, -0.23] | 0.000 |
| ret_disc | ledger candidate, item recall | 0.00 | 0.38 | -0.38 | [-0.71, -0.19] | 0.000 |
| ret_disc | gold paper retrieved | 0.00 | 0.82 | -0.82 | [-0.98, -0.53] | 0.000 |
| ret_disc | genes beyond the old tables, confirmed share | 0.51 | 0.41 | +0.10 | [-0.06, +0.22] | 0.278 |
| ret_disc | genes beyond the old tables, per question | 2.58 | 6.00 | -3.42 | [-4.89, -2.16] | 0.000 |
| ret_disc_date | named, item recall (main measure) | 0.16 | 0.25 | -0.09 | [-0.25, +0.02] | 0.142 |
| ret_disc_date | named, per-question recall | 0.35 | 0.52 | -0.17 | [-0.36, +0.00] | 0.057 |
| ret_disc_date | in ledger, item recall | 0.00 | 0.45 | -0.45 | [-0.82, -0.22] | 0.000 |
| ret_disc_date | ledger candidate, item recall | 0.00 | 0.38 | -0.38 | [-0.71, -0.19] | 0.000 |
| ret_disc_date | gold paper retrieved | 0.00 | 0.82 | -0.82 | [-0.98, -0.51] | 0.000 |
| ret_disc_date | genes beyond the old tables, confirmed share | 0.62 | 0.41 | +0.21 | [-0.00, +0.37] | 0.054 |
| ret_disc_date | genes beyond the old tables, per question | 3.37 | 6.00 | -2.63 | [-3.74, -1.47] | 0.000 |
| ret_disc_date_k110 | named, item recall (main measure) | 0.20 | 0.25 | -0.05 | [-0.22, +0.08] | 0.473 |
| ret_disc_date_k110 | named, per-question recall | 0.38 | 0.52 | -0.14 | [-0.31, +0.01] | 0.074 |
| ret_disc_date_k110 | in ledger, item recall | 0.00 | 0.45 | -0.45 | [-0.82, -0.22] | 0.000 |
| ret_disc_date_k110 | ledger candidate, item recall | 0.00 | 0.38 | -0.38 | [-0.71, -0.19] | 0.000 |
| ret_disc_date_k110 | gold paper retrieved | 0.00 | 0.82 | -0.82 | [-0.98, -0.53] | 0.000 |
| ret_disc_date_k110 | genes beyond the old tables, confirmed share | 0.65 | 0.41 | +0.24 | [-0.00, +0.47] | 0.053 |
| ret_disc_date_k110 | genes beyond the old tables, per question | 2.74 | 6.00 | -3.26 | [-5.26, -1.58] | 0.000 |
| ret_disc_known | named, item recall (main measure) | 0.12 | 0.25 | -0.12 | [-0.31, -0.03] | 0.017 |
| ret_disc_known | named, per-question recall | 0.27 | 0.52 | -0.25 | [-0.45, -0.07] | 0.001 |
| ret_disc_known | in ledger, item recall | 0.00 | 0.45 | -0.45 | [-0.82, -0.22] | 0.000 |
| ret_disc_known | ledger candidate, item recall | 0.00 | 0.38 | -0.38 | [-0.70, -0.19] | 0.000 |
| ret_disc_known | gold paper retrieved | 0.00 | 0.82 | -0.82 | [-0.98, -0.52] | 0.000 |
| ret_disc_known | genes beyond the old tables, confirmed share | 0.62 | 0.41 | +0.21 | [-0.05, +0.39] | 0.112 |
| ret_disc_known | genes beyond the old tables, per question | 2.95 | 6.00 | -3.05 | [-4.21, -1.95] | 0.000 |
| ret_disc_known_k110 | named, item recall (main measure) | 0.29 | 0.25 | +0.04 | [-0.19, +0.27] | 0.856 |
| ret_disc_known_k110 | named, per-question recall | 0.45 | 0.52 | -0.07 | [-0.31, +0.16] | 0.529 |
| ret_disc_known_k110 | in ledger, item recall | 0.00 | 0.45 | -0.45 | [-0.82, -0.23] | 0.000 |
| ret_disc_known_k110 | ledger candidate, item recall | 0.00 | 0.38 | -0.38 | [-0.71, -0.19] | 0.000 |
| ret_disc_known_k110 | gold paper retrieved | 0.00 | 0.82 | -0.82 | [-0.98, -0.51] | 0.000 |
| ret_disc_known_k110 | genes beyond the old tables, confirmed share | 0.48 | 0.41 | +0.07 | [-0.14, +0.32] | 0.582 |
| ret_disc_known_k110 | genes beyond the old tables, per question | 4.89 | 6.00 | -1.11 | [-2.63, +0.42] | 0.168 |
