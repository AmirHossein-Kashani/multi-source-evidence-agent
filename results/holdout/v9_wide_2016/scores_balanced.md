## Temporal hold-out: 19 questions, 56 gold items (cut-off 2016-12-31)

| system | questions | items named | in fields | in ledger | ledger candidate | questions with a named item | gold paper retrieved | gold paper read | genes/answer | beyond old tables | confirmed by 2026 tables |
|---|---|---|---|---|---|---|---|---|---|---|---|
| disc | 19 | 14/56 (25%) | 14/56 (25%) | 25/56 (45%) | 21/56 (38%) | 13/19 | 46/56 (82%) | 41/56 (73%) | 9.2 | 122 | 48 (39%) |
| pqa_ret_date | 19 | 9/56 (16%) | 0/56 (0%) | 0/56 (0%) | 0/56 (0%) | 8/19 | 0/56 (0%) | 0/56 (0%) | 4.7 | 60 | 40 (67%) |
| pqa_eq_date | 19 | 8/56 (14%) | 0/56 (0%) | 0/56 (0%) | 0/56 (0%) | 8/19 | 0/56 (0%) | 0/56 (0%) | 3.5 | 39 | 25 (64%) |
| pqa_ret_known | 19 | 7/56 (12%) | 0/56 (0%) | 0/56 (0%) | 0/56 (0%) | 7/19 | 0/56 (0%) | 0/56 (0%) | 8.1 | 50 | 35 (70%) |
| pqa_ret_date_k110 | 19 | 11/56 (20%) | 0/56 (0%) | 0/56 (0%) | 0/56 (0%) | 9/19 | 0/56 (0%) | 0/56 (0%) | 5.2 | 45 | 34 (76%) |
| pqa_ret_known_k110 | 19 | 16/56 (29%) | 0/56 (0%) | 0/56 (0%) | 0/56 (0%) | 10/19 | 0/56 (0%) | 0/56 (0%) | 13.0 | 77 | 45 (58%) |
| pqa_eq_known_k110 | 19 | 9/56 (16%) | 0/56 (0%) | 0/56 (0%) | 0/56 (0%) | 9/19 | 0/56 (0%) | 0/56 (0%) | 7.2 | 56 | 32 (57%) |

## Item recall (named), cluster bootstrap over questions, B=5000; paired difference to `disc`

| system | recall | 95% interval | difference to reference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|
| disc | 0.25 | [0.13, 0.53] | (reference) | | |
| pqa_ret_date | 0.16 | [0.06, 0.40] | -0.09 | [-0.25, +0.02] | 0.150 |
| pqa_eq_date | 0.14 | [0.05, 0.35] | -0.11 | [-0.26, -0.01] | 0.041 |
| pqa_ret_known | 0.12 | [0.04, 0.31] | -0.12 | [-0.31, -0.03] | 0.018 |
| pqa_ret_date_k110 | 0.20 | [0.07, 0.45] | -0.05 | [-0.23, +0.07] | 0.456 |
| pqa_ret_known_k110 | 0.29 | [0.11, 0.62] | +0.04 | [-0.18, +0.27] | 0.846 |
| pqa_eq_known_k110 | 0.16 | [0.08, 0.38] | -0.09 | [-0.25, +0.00] | 0.092 |

## Paired differences to `disc` (cluster bootstrap over questions, B=5000)

| system | measure | system | reference | difference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|---|
| pqa_ret_date | named, item recall (main measure) | 0.16 | 0.25 | -0.09 | [-0.26, +0.02] | 0.141 |
| pqa_ret_date | named, per-question recall | 0.35 | 0.52 | -0.17 | [-0.37, +0.00] | 0.057 |
| pqa_ret_date | in ledger, item recall | 0.00 | 0.45 | -0.45 | [-0.82, -0.23] | 0.000 |
| pqa_ret_date | ledger candidate, item recall | 0.00 | 0.38 | -0.38 | [-0.71, -0.19] | 0.000 |
| pqa_ret_date | gold paper retrieved | 0.00 | 0.82 | -0.82 | [-0.98, -0.51] | 0.000 |
| pqa_ret_date | genes beyond the old tables, confirmed share | 0.67 | 0.39 | +0.27 | [+0.03, +0.43] | 0.023 |
| pqa_ret_date | genes beyond the old tables, per question | 3.16 | 6.42 | -3.26 | [-4.42, -2.16] | 0.000 |
| pqa_eq_date | named, item recall (main measure) | 0.14 | 0.25 | -0.11 | [-0.27, -0.01] | 0.045 |
| pqa_eq_date | named, per-question recall | 0.35 | 0.52 | -0.17 | [-0.34, -0.03] | 0.006 |
| pqa_eq_date | in ledger, item recall | 0.00 | 0.45 | -0.45 | [-0.83, -0.22] | 0.000 |
| pqa_eq_date | ledger candidate, item recall | 0.00 | 0.38 | -0.38 | [-0.72, -0.19] | 0.000 |
| pqa_eq_date | gold paper retrieved | 0.00 | 0.82 | -0.82 | [-0.98, -0.54] | 0.000 |
| pqa_eq_date | genes beyond the old tables, confirmed share | 0.64 | 0.39 | +0.25 | [+0.01, +0.43] | 0.042 |
| pqa_eq_date | genes beyond the old tables, per question | 2.05 | 6.42 | -4.37 | [-6.05, -2.89] | 0.000 |
| pqa_ret_known | named, item recall (main measure) | 0.12 | 0.25 | -0.12 | [-0.31, -0.02] | 0.025 |
| pqa_ret_known | named, per-question recall | 0.27 | 0.52 | -0.25 | [-0.45, -0.07] | 0.002 |
| pqa_ret_known | in ledger, item recall | 0.00 | 0.45 | -0.45 | [-0.82, -0.22] | 0.000 |
| pqa_ret_known | ledger candidate, item recall | 0.00 | 0.38 | -0.38 | [-0.71, -0.18] | 0.000 |
| pqa_ret_known | gold paper retrieved | 0.00 | 0.82 | -0.82 | [-0.98, -0.52] | 0.000 |
| pqa_ret_known | genes beyond the old tables, confirmed share | 0.70 | 0.39 | +0.31 | [+0.01, +0.48] | 0.040 |
| pqa_ret_known | genes beyond the old tables, per question | 2.63 | 6.42 | -3.79 | [-5.11, -2.58] | 0.000 |
| pqa_ret_date_k110 | named, item recall (main measure) | 0.20 | 0.25 | -0.05 | [-0.22, +0.07] | 0.471 |
| pqa_ret_date_k110 | named, per-question recall | 0.38 | 0.52 | -0.14 | [-0.31, +0.01] | 0.068 |
| pqa_ret_date_k110 | in ledger, item recall | 0.00 | 0.45 | -0.45 | [-0.83, -0.23] | 0.000 |
| pqa_ret_date_k110 | ledger candidate, item recall | 0.00 | 0.38 | -0.38 | [-0.71, -0.19] | 0.000 |
| pqa_ret_date_k110 | gold paper retrieved | 0.00 | 0.82 | -0.82 | [-0.98, -0.53] | 0.000 |
| pqa_ret_date_k110 | genes beyond the old tables, confirmed share | 0.76 | 0.39 | +0.36 | [+0.12, +0.58] | 0.002 |
| pqa_ret_date_k110 | genes beyond the old tables, per question | 2.37 | 6.42 | -4.05 | [-6.11, -2.32] | 0.000 |
| pqa_ret_known_k110 | named, item recall (main measure) | 0.29 | 0.25 | +0.04 | [-0.17, +0.27] | 0.830 |
| pqa_ret_known_k110 | named, per-question recall | 0.45 | 0.52 | -0.07 | [-0.31, +0.16] | 0.532 |
| pqa_ret_known_k110 | in ledger, item recall | 0.00 | 0.45 | -0.45 | [-0.82, -0.22] | 0.000 |
| pqa_ret_known_k110 | ledger candidate, item recall | 0.00 | 0.38 | -0.38 | [-0.71, -0.19] | 0.000 |
| pqa_ret_known_k110 | gold paper retrieved | 0.00 | 0.82 | -0.82 | [-0.98, -0.51] | 0.000 |
| pqa_ret_known_k110 | genes beyond the old tables, confirmed share | 0.58 | 0.39 | +0.19 | [-0.04, +0.43] | 0.107 |
| pqa_ret_known_k110 | genes beyond the old tables, per question | 4.05 | 6.42 | -2.37 | [-4.05, -0.74] | 0.004 |
| pqa_eq_known_k110 | named, item recall (main measure) | 0.16 | 0.25 | -0.09 | [-0.25, +0.00] | 0.090 |
| pqa_eq_known_k110 | named, per-question recall | 0.40 | 0.52 | -0.12 | [-0.31, +0.07] | 0.216 |
| pqa_eq_known_k110 | in ledger, item recall | 0.00 | 0.45 | -0.45 | [-0.82, -0.22] | 0.000 |
| pqa_eq_known_k110 | ledger candidate, item recall | 0.00 | 0.38 | -0.38 | [-0.71, -0.19] | 0.000 |
| pqa_eq_known_k110 | gold paper retrieved | 0.00 | 0.82 | -0.82 | [-0.98, -0.53] | 0.000 |
| pqa_eq_known_k110 | genes beyond the old tables, confirmed share | 0.57 | 0.39 | +0.18 | [+0.06, +0.29] | 0.004 |
| pqa_eq_known_k110 | genes beyond the old tables, per question | 2.95 | 6.42 | -3.47 | [-4.95, -2.16] | 0.000 |
