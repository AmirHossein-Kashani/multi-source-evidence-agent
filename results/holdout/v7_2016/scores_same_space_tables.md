## Temporal hold-out: 19 questions, 56 gold items (cut-off 2016-12-31)

| system | questions | items named | in fields | in ledger | ledger candidate | questions with a named item | gold paper retrieved | gold paper read | genes/answer | beyond old tables | confirmed by 2026 tables |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ours | 19 | 10/56 (18%) | 10/56 (18%) | 18/56 (32%) | 15/56 (27%) | 9/19 | 18/56 (32%) | 16/56 (29%) | 4.9 | 51 | 28 (55%) |
| eq_disc | 19 | 3/56 (5%) | 0/56 (0%) | 0/56 (0%) | 0/56 (0%) | 3/19 | 0/56 (0%) | 0/56 (0%) | 4.2 | 37 | 16 (43%) |
| eq_disc_date | 19 | 6/56 (11%) | 0/56 (0%) | 0/56 (0%) | 0/56 (0%) | 6/19 | 0/56 (0%) | 0/56 (0%) | 3.4 | 29 | 20 (69%) |
| ret_disc | 19 | 6/56 (11%) | 0/56 (0%) | 0/56 (0%) | 0/56 (0%) | 6/19 | 0/56 (0%) | 0/56 (0%) | 2.8 | 23 | 10 (43%) |
| ret_disc_date | 19 | 5/56 (9%) | 0/56 (0%) | 0/56 (0%) | 0/56 (0%) | 5/19 | 0/56 (0%) | 0/56 (0%) | 3.5 | 33 | 21 (64%) |

## Item recall (named), cluster bootstrap over questions, B=5000; paired difference to `ours`

| system | recall | 95% interval | difference to reference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|
| ours | 0.18 | [0.08, 0.38] | (reference) | | |
| eq_disc | 0.05 | [0.00, 0.15] | -0.12 | [-0.29, -0.04] | 0.002 |
| eq_disc_date | 0.11 | [0.04, 0.24] | -0.07 | [-0.21, +0.00] | 0.083 |
| ret_disc | 0.11 | [0.03, 0.28] | -0.07 | [-0.20, +0.02] | 0.183 |
| ret_disc_date | 0.09 | [0.02, 0.25] | -0.09 | [-0.22, +0.00] | 0.090 |

## Paired differences to `ours` (cluster bootstrap over questions, B=5000)

| system | measure | system | reference | difference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|---|
| eq_disc | named, item recall (main measure) | 0.05 | 0.18 | -0.12 | [-0.29, -0.05] | 0.002 |
| eq_disc | named, per-question recall | 0.11 | 0.34 | -0.22 | [-0.41, -0.06] | 0.002 |
| eq_disc | in ledger, item recall | 0.00 | 0.32 | -0.32 | [-0.56, -0.16] | 0.000 |
| eq_disc | ledger candidate, item recall | 0.00 | 0.27 | -0.27 | [-0.51, -0.12] | 0.000 |
| eq_disc | gold paper retrieved | 0.00 | 0.32 | -0.32 | [-0.68, -0.12] | 0.000 |
| eq_disc | genes beyond the old tables, confirmed share | 0.43 | 0.55 | -0.12 | [-0.39, +0.04] | 0.176 |
| eq_disc | genes beyond the old tables, per question | 1.95 | 2.68 | -0.74 | [-1.53, +0.00] | 0.052 |
| eq_disc_date | named, item recall (main measure) | 0.11 | 0.18 | -0.07 | [-0.22, +0.00] | 0.070 |
| eq_disc_date | named, per-question recall | 0.22 | 0.34 | -0.11 | [-0.25, +0.00] | 0.070 |
| eq_disc_date | in ledger, item recall | 0.00 | 0.32 | -0.32 | [-0.56, -0.16] | 0.000 |
| eq_disc_date | ledger candidate, item recall | 0.00 | 0.27 | -0.27 | [-0.51, -0.12] | 0.000 |
| eq_disc_date | gold paper retrieved | 0.00 | 0.32 | -0.32 | [-0.68, -0.12] | 0.000 |
| eq_disc_date | genes beyond the old tables, confirmed share | 0.69 | 0.55 | +0.14 | [-0.09, +0.26] | 0.240 |
| eq_disc_date | genes beyond the old tables, per question | 1.53 | 2.68 | -1.16 | [-1.84, -0.58] | 0.000 |
| ret_disc | named, item recall (main measure) | 0.11 | 0.18 | -0.07 | [-0.20, +0.02] | 0.166 |
| ret_disc | named, per-question recall | 0.25 | 0.34 | -0.09 | [-0.28, +0.10] | 0.346 |
| ret_disc | in ledger, item recall | 0.00 | 0.32 | -0.32 | [-0.56, -0.16] | 0.000 |
| ret_disc | ledger candidate, item recall | 0.00 | 0.27 | -0.27 | [-0.52, -0.13] | 0.000 |
| ret_disc | gold paper retrieved | 0.00 | 0.32 | -0.32 | [-0.67, -0.12] | 0.000 |
| ret_disc | genes beyond the old tables, confirmed share | 0.43 | 0.55 | -0.11 | [-0.28, +0.12] | 0.390 |
| ret_disc | genes beyond the old tables, per question | 1.21 | 2.68 | -1.47 | [-2.95, -0.47] | 0.000 |
| ret_disc_date | named, item recall (main measure) | 0.09 | 0.18 | -0.09 | [-0.22, +0.00] | 0.085 |
| ret_disc_date | named, per-question recall | 0.24 | 0.34 | -0.10 | [-0.28, +0.09] | 0.291 |
| ret_disc_date | in ledger, item recall | 0.00 | 0.32 | -0.32 | [-0.56, -0.16] | 0.000 |
| ret_disc_date | ledger candidate, item recall | 0.00 | 0.27 | -0.27 | [-0.51, -0.13] | 0.000 |
| ret_disc_date | gold paper retrieved | 0.00 | 0.32 | -0.32 | [-0.68, -0.12] | 0.000 |
| ret_disc_date | genes beyond the old tables, confirmed share | 0.64 | 0.55 | +0.09 | [-0.12, +0.27] | 0.418 |
| ret_disc_date | genes beyond the old tables, per question | 1.74 | 2.68 | -0.95 | [-1.53, -0.47] | 0.000 |
