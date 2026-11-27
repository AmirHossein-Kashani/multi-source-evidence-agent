# Reading at equal publications, test slice (docs/HOLDOUT_PLAN.md 10.3)

## `single` against PaperQA2 on the publications of `single`

## Temporal hold-out: 33 questions, 68 gold items (cut-off 2022-12-31)

| system | questions | items named | in fields | in ledger | ledger candidate | questions with a named item | gold paper retrieved | gold paper read | genes/answer | beyond old tables | confirmed by 2026 tables |
|---|---|---|---|---|---|---|---|---|---|---|---|
| single | 33 | 28/68 (41%) | 28/68 (41%) | 33/68 (49%) | 31/68 (46%) | 13/33 | 40/68 (59%) | 37/68 (54%) | 7.9 | 142 | 41 (29%) |
| paperqa_eq_single | 33 | 33/68 (49%) | 0/68 (0%) | 0/68 (0%) | 0/68 (0%) | 11/33 | 0/68 (0%) | 0/68 (0%) | 3.4 | 45 | 39 (87%) |
| paperqa_ret_single | 33 | 37/68 (54%) | 0/68 (0%) | 0/68 (0%) | 0/68 (0%) | 14/33 | 0/68 (0%) | 0/68 (0%) | 3.9 | 56 | 41 (73%) |

## Item recall (named), cluster bootstrap over questions, B=5000; paired difference to `single`

| system | recall | 95% interval | difference to reference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|
| single | 0.41 | [0.20, 0.58] | (reference) | | |
| paperqa_eq_single | 0.49 | [0.21, 0.70] | +0.07 | [-0.11, +0.24] | 0.514 |
| paperqa_ret_single | 0.54 | [0.28, 0.74] | +0.13 | [-0.04, +0.29] | 0.151 |

## Paired differences to `single` (cluster bootstrap over questions, B=5000)

| system | measure | system | reference | difference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|---|
| paperqa_eq_single | named, item recall (main measure) | 0.49 | 0.41 | +0.07 | [-0.11, +0.24] | 0.513 |
| paperqa_eq_single | named, per-question recall | 0.30 | 0.33 | -0.03 | [-0.15, +0.07] | 0.568 |
| paperqa_eq_single | in ledger, item recall | 0.00 | 0.49 | -0.49 | [-0.68, -0.25] | 0.000 |
| paperqa_eq_single | ledger candidate, item recall | 0.00 | 0.46 | -0.46 | [-0.66, -0.21] | 0.000 |
| paperqa_eq_single | gold paper retrieved | 0.00 | 0.59 | -0.59 | [-0.78, -0.33] | 0.000 |
| paperqa_ret_single | named, item recall (main measure) | 0.54 | 0.41 | +0.13 | [-0.03, +0.29] | 0.148 |
| paperqa_ret_single | named, per-question recall | 0.36 | 0.33 | +0.03 | [-0.08, +0.15] | 0.592 |
| paperqa_ret_single | in ledger, item recall | 0.00 | 0.49 | -0.49 | [-0.68, -0.25] | 0.000 |
| paperqa_ret_single | ledger candidate, item recall | 0.00 | 0.46 | -0.46 | [-0.66, -0.21] | 0.000 |
| paperqa_ret_single | gold paper retrieved | 0.00 | 0.59 | -0.59 | [-0.78, -0.33] | 0.000 |

## `iter` against PaperQA2 on the publications of `iter`

## Temporal hold-out: 33 questions, 68 gold items (cut-off 2022-12-31)

| system | questions | items named | in fields | in ledger | ledger candidate | questions with a named item | gold paper retrieved | gold paper read | genes/answer | beyond old tables | confirmed by 2026 tables |
|---|---|---|---|---|---|---|---|---|---|---|---|
| iter | 33 | 17/68 (25%) | 17/68 (25%) | 21/68 (31%) | 18/68 (26%) | 11/33 | 24/68 (35%) | 22/68 (32%) | 6.4 | 100 | 32 (32%) |
| paperqa_eq_iter | 33 | 22/68 (32%) | 0/68 (0%) | 0/68 (0%) | 0/68 (0%) | 12/33 | 0/68 (0%) | 0/68 (0%) | 3.9 | 51 | 27 (53%) |
| paperqa_ret_iter | 33 | 22/68 (32%) | 0/68 (0%) | 0/68 (0%) | 0/68 (0%) | 11/33 | 0/68 (0%) | 0/68 (0%) | 3.5 | 45 | 25 (56%) |

## Item recall (named), cluster bootstrap over questions, B=5000; paired difference to `iter`

| system | recall | 95% interval | difference to reference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|
| iter | 0.25 | [0.11, 0.43] | (reference) | | |
| paperqa_eq_iter | 0.32 | [0.15, 0.55] | +0.07 | [-0.03, +0.24] | 0.470 |
| paperqa_ret_iter | 0.32 | [0.14, 0.54] | +0.07 | [-0.05, +0.24] | 0.453 |

## Paired differences to `iter` (cluster bootstrap over questions, B=5000)

| system | measure | system | reference | difference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|---|
| paperqa_eq_iter | named, item recall (main measure) | 0.32 | 0.25 | +0.07 | [-0.04, +0.25] | 0.482 |
| paperqa_eq_iter | named, per-question recall | 0.29 | 0.27 | +0.02 | [-0.04, +0.10] | 0.658 |
| paperqa_eq_iter | in ledger, item recall | 0.00 | 0.31 | -0.31 | [-0.54, -0.15] | 0.000 |
| paperqa_eq_iter | ledger candidate, item recall | 0.00 | 0.26 | -0.26 | [-0.47, -0.11] | 0.000 |
| paperqa_eq_iter | gold paper retrieved | 0.00 | 0.35 | -0.35 | [-0.59, -0.16] | 0.000 |
| paperqa_ret_iter | named, item recall (main measure) | 0.32 | 0.25 | +0.07 | [-0.05, +0.24] | 0.457 |
| paperqa_ret_iter | named, per-question recall | 0.27 | 0.27 | +0.00 | [-0.09, +0.09] | 0.994 |
| paperqa_ret_iter | in ledger, item recall | 0.00 | 0.31 | -0.31 | [-0.53, -0.15] | 0.000 |
| paperqa_ret_iter | ledger candidate, item recall | 0.00 | 0.26 | -0.26 | [-0.47, -0.12] | 0.000 |
| paperqa_ret_iter | gold paper retrieved | 0.00 | 0.35 | -0.35 | [-0.60, -0.15] | 0.000 |
