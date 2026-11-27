# Reading at equal publications, development slice (docs/HOLDOUT_PLAN.md 10.3)

## `single` against PaperQA2 on the publications of `single`

## Temporal hold-out: 22 questions, 45 gold items (cut-off 2019-12-31)

| system | questions | items named | in fields | in ledger | ledger candidate | questions with a named item | gold paper retrieved | gold paper read | genes/answer | beyond old tables | confirmed by 2026 tables |
|---|---|---|---|---|---|---|---|---|---|---|---|
| single | 22 | 10/45 (22%) | 10/45 (22%) | 13/45 (29%) | 12/45 (27%) | 9/22 | 19/45 (42%) | 16/45 (36%) | 8.2 | 111 | 36 (32%) |
| paperqa_eq_single | 22 | 6/45 (13%) | 0/45 (0%) | 0/45 (0%) | 0/45 (0%) | 6/22 | 0/45 (0%) | 0/45 (0%) | 3.3 | 36 | 23 (64%) |
| paperqa_ret_single | 22 | 7/45 (16%) | 0/45 (0%) | 0/45 (0%) | 0/45 (0%) | 6/22 | 0/45 (0%) | 0/45 (0%) | 3.5 | 40 | 24 (60%) |

## Item recall (named), cluster bootstrap over questions, B=5000; paired difference to `single`

| system | recall | 95% interval | difference to reference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|
| single | 0.22 | [0.09, 0.43] | (reference) | | |
| paperqa_eq_single | 0.13 | [0.04, 0.29] | -0.09 | [-0.22, +0.00] | 0.072 |
| paperqa_ret_single | 0.16 | [0.04, 0.33] | -0.07 | [-0.22, +0.05] | 0.398 |

## Paired differences to `single` (cluster bootstrap over questions, B=5000)

| system | measure | system | reference | difference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|---|
| paperqa_eq_single | named, item recall (main measure) | 0.13 | 0.22 | -0.09 | [-0.22, +0.00] | 0.080 |
| paperqa_eq_single | named, per-question recall | 0.24 | 0.33 | -0.08 | [-0.20, +0.00] | 0.080 |
| paperqa_eq_single | in ledger, item recall | 0.00 | 0.29 | -0.29 | [-0.54, -0.13] | 0.000 |
| paperqa_eq_single | ledger candidate, item recall | 0.00 | 0.27 | -0.27 | [-0.52, -0.11] | 0.000 |
| paperqa_eq_single | gold paper retrieved | 0.00 | 0.42 | -0.42 | [-0.76, -0.20] | 0.000 |
| paperqa_ret_single | named, item recall (main measure) | 0.16 | 0.22 | -0.07 | [-0.23, +0.06] | 0.397 |
| paperqa_ret_single | named, per-question recall | 0.26 | 0.33 | -0.07 | [-0.23, +0.09] | 0.440 |
| paperqa_ret_single | in ledger, item recall | 0.00 | 0.29 | -0.29 | [-0.53, -0.13] | 0.000 |
| paperqa_ret_single | ledger candidate, item recall | 0.00 | 0.27 | -0.27 | [-0.51, -0.11] | 0.000 |
| paperqa_ret_single | gold paper retrieved | 0.00 | 0.42 | -0.42 | [-0.74, -0.20] | 0.000 |

## `iter` against PaperQA2 on the publications of `iter`

## Temporal hold-out: 22 questions, 45 gold items (cut-off 2019-12-31)

| system | questions | items named | in fields | in ledger | ledger candidate | questions with a named item | gold paper retrieved | gold paper read | genes/answer | beyond old tables | confirmed by 2026 tables |
|---|---|---|---|---|---|---|---|---|---|---|---|
| iter | 22 | 15/45 (33%) | 15/45 (33%) | 16/45 (36%) | 15/45 (33%) | 9/22 | 20/45 (44%) | 20/45 (44%) | 8.1 | 110 | 36 (33%) |
| paperqa_eq_iter | 22 | 11/45 (24%) | 0/45 (0%) | 0/45 (0%) | 0/45 (0%) | 7/22 | 0/45 (0%) | 0/45 (0%) | 3.2 | 27 | 24 (89%) |
| paperqa_ret_iter | 22 | 11/45 (24%) | 0/45 (0%) | 0/45 (0%) | 0/45 (0%) | 7/22 | 0/45 (0%) | 0/45 (0%) | 3.3 | 26 | 16 (62%) |

## Item recall (named), cluster bootstrap over questions, B=5000; paired difference to `iter`

| system | recall | 95% interval | difference to reference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|
| iter | 0.33 | [0.14, 0.60] | (reference) | | |
| paperqa_eq_iter | 0.24 | [0.08, 0.48] | -0.09 | [-0.23, +0.00] | 0.080 |
| paperqa_ret_iter | 0.24 | [0.08, 0.47] | -0.09 | [-0.26, +0.03] | 0.215 |

## Paired differences to `iter` (cluster bootstrap over questions, B=5000)

| system | measure | system | reference | difference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|---|
| paperqa_eq_iter | named, item recall (main measure) | 0.24 | 0.33 | -0.09 | [-0.23, +0.00] | 0.076 |
| paperqa_eq_iter | named, per-question recall | 0.28 | 0.38 | -0.09 | [-0.20, +0.00] | 0.076 |
| paperqa_eq_iter | in ledger, item recall | 0.00 | 0.36 | -0.36 | [-0.63, -0.15] | 0.000 |
| paperqa_eq_iter | ledger candidate, item recall | 0.00 | 0.33 | -0.33 | [-0.60, -0.14] | 0.000 |
| paperqa_eq_iter | gold paper retrieved | 0.00 | 0.44 | -0.44 | [-0.76, -0.21] | 0.000 |
| paperqa_ret_iter | named, item recall (main measure) | 0.24 | 0.33 | -0.09 | [-0.26, +0.03] | 0.236 |
| paperqa_ret_iter | named, per-question recall | 0.31 | 0.38 | -0.07 | [-0.23, +0.09] | 0.480 |
| paperqa_ret_iter | in ledger, item recall | 0.00 | 0.36 | -0.36 | [-0.63, -0.16] | 0.000 |
| paperqa_ret_iter | ledger candidate, item recall | 0.00 | 0.33 | -0.33 | [-0.61, -0.14] | 0.000 |
| paperqa_ret_iter | gold paper retrieved | 0.00 | 0.44 | -0.44 | [-0.75, -0.21] | 0.000 |
