# Answer step, second candidate rule: test slice (docs/HOLDOUT_PLAN.md section 12)

Replay on stored runs (replay_answer_step.py), outcome match: model (results/holdout/v5_outcome_match/outcome_match.json).
`*_new` = AMG_CANDIDATE_RULE=question, `*_old` = the stored answer (the K most confident candidates).

## `iter`, second reader (v4_test): new rule against the first rule

## Temporal hold-out: 33 questions, 68 gold items (cut-off 2022-12-31)

| system | questions | items named | in fields | in ledger | ledger candidate | questions with a named item | gold paper retrieved | gold paper read | genes/answer | beyond old tables | confirmed by 2026 tables |
|---|---|---|---|---|---|---|---|---|---|---|---|
| iter_new | 33 | 18/68 (26%) | 18/68 (26%) | 28/68 (41%) | 24/68 (35%) | 11/33 | 27/68 (40%) | 24/68 (35%) | 5.5 | 75 | 32 (43%) |
| iter_old | 33 | 20/68 (29%) | 20/68 (29%) | 28/68 (41%) | 24/68 (35%) | 12/33 | 27/68 (40%) | 24/68 (35%) | 8.2 | 164 | 42 (26%) |

## Item recall (named), cluster bootstrap over questions, B=5000; paired difference to `iter_old`

| system | recall | 95% interval | difference to reference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|
| iter_new | 0.26 | [0.11, 0.48] | -0.03 | [-0.11, +0.04] | 0.586 |
| iter_old | 0.29 | [0.14, 0.50] | (reference) | | |

## Paired differences to `iter_old` (cluster bootstrap over questions, B=5000)

| system | measure | system | reference | difference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|---|
| iter_new | named, item recall (main measure) | 0.26 | 0.29 | -0.03 | [-0.11, +0.03] | 0.557 |
| iter_new | named, per-question recall | 0.28 | 0.31 | -0.03 | [-0.11, +0.02] | 0.350 |
| iter_new | in ledger, item recall | 0.41 | 0.41 | +0.00 | [+0.00, +0.00] | 1.000 |
| iter_new | ledger candidate, item recall | 0.35 | 0.35 | +0.00 | [+0.00, +0.00] | 1.000 |
| iter_new | gold paper retrieved | 0.40 | 0.40 | +0.00 | [+0.00, +0.00] | 1.000 |
| iter_new | genes beyond the old tables, confirmed share | 0.43 | 0.26 | +0.17 | [+0.01, +0.38] | 0.032 |
| iter_new | genes beyond the old tables, per question | 2.27 | 4.97 | -2.70 | [-3.73, -1.76] | 0.000 |

## `iter`, second reader (v4_test): new rule against PaperQA2 on the publications of the run

## Temporal hold-out: 33 questions, 68 gold items (cut-off 2022-12-31)

| system | questions | items named | in fields | in ledger | ledger candidate | questions with a named item | gold paper retrieved | gold paper read | genes/answer | beyond old tables | confirmed by 2026 tables |
|---|---|---|---|---|---|---|---|---|---|---|---|
| iter_new | 33 | 18/68 (26%) | 18/68 (26%) | 28/68 (41%) | 24/68 (35%) | 11/33 | 27/68 (40%) | 24/68 (35%) | 5.5 | 75 | 32 (43%) |
| paperqa_eq_iter | 33 | 14/68 (21%) | 0/68 (0%) | 0/68 (0%) | 0/68 (0%) | 12/33 | 0/68 (0%) | 0/68 (0%) | 3.2 | 30 | 18 (60%) |
| paperqa_ret_iter | 33 | 21/68 (31%) | 0/68 (0%) | 0/68 (0%) | 0/68 (0%) | 13/33 | 0/68 (0%) | 0/68 (0%) | 3.6 | 46 | 26 (57%) |

## Item recall (named), cluster bootstrap over questions, B=5000; paired difference to `iter_new`

| system | recall | 95% interval | difference to reference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|
| iter_new | 0.26 | [0.11, 0.48] | (reference) | | |
| paperqa_eq_iter | 0.21 | [0.10, 0.36] | -0.06 | [-0.24, +0.08] | 0.592 |
| paperqa_ret_iter | 0.31 | [0.15, 0.52] | +0.04 | [+0.00, +0.11] | 0.089 |

## Paired differences to `iter_new` (cluster bootstrap over questions, B=5000)

| system | measure | system | reference | difference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|---|
| paperqa_eq_iter | named, item recall (main measure) | 0.21 | 0.26 | -0.06 | [-0.23, +0.08] | 0.609 |
| paperqa_eq_iter | named, per-question recall | 0.28 | 0.28 | +0.01 | [-0.12, +0.13] | 0.915 |
| paperqa_eq_iter | in ledger, item recall | 0.00 | 0.41 | -0.41 | [-0.65, -0.21] | 0.000 |
| paperqa_eq_iter | ledger candidate, item recall | 0.00 | 0.35 | -0.35 | [-0.58, -0.17] | 0.000 |
| paperqa_eq_iter | gold paper retrieved | 0.00 | 0.40 | -0.40 | [-0.65, -0.20] | 0.000 |
| paperqa_eq_iter | genes beyond the old tables, confirmed share | 0.60 | 0.43 | +0.17 | [-0.05, +0.44] | 0.127 |
| paperqa_eq_iter | genes beyond the old tables, per question | 0.91 | 2.27 | -1.36 | [-2.18, -0.61] | 0.000 |
| paperqa_ret_iter | named, item recall (main measure) | 0.31 | 0.26 | +0.04 | [+0.00, +0.11] | 0.078 |
| paperqa_ret_iter | named, per-question recall | 0.35 | 0.28 | +0.07 | [+0.00, +0.16] | 0.078 |
| paperqa_ret_iter | in ledger, item recall | 0.00 | 0.41 | -0.41 | [-0.65, -0.22] | 0.000 |
| paperqa_ret_iter | ledger candidate, item recall | 0.00 | 0.35 | -0.35 | [-0.57, -0.17] | 0.000 |
| paperqa_ret_iter | gold paper retrieved | 0.00 | 0.40 | -0.40 | [-0.65, -0.19] | 0.000 |
| paperqa_ret_iter | genes beyond the old tables, confirmed share | 0.57 | 0.43 | +0.14 | [-0.08, +0.37] | 0.217 |
| paperqa_ret_iter | genes beyond the old tables, per question | 1.39 | 2.27 | -0.88 | [-1.70, -0.15] | 0.016 |

## `single`, second reader (v4_test): new rule against the first rule

## Temporal hold-out: 33 questions, 68 gold items (cut-off 2022-12-31)

| system | questions | items named | in fields | in ledger | ledger candidate | questions with a named item | gold paper retrieved | gold paper read | genes/answer | beyond old tables | confirmed by 2026 tables |
|---|---|---|---|---|---|---|---|---|---|---|---|
| single_new | 33 | 22/68 (32%) | 22/68 (32%) | 28/68 (41%) | 26/68 (38%) | 14/33 | 27/68 (40%) | 27/68 (40%) | 5.6 | 80 | 35 (44%) |
| single_old | 33 | 19/68 (28%) | 19/68 (28%) | 28/68 (41%) | 26/68 (38%) | 13/33 | 27/68 (40%) | 27/68 (40%) | 8.3 | 169 | 34 (20%) |

## Item recall (named), cluster bootstrap over questions, B=5000; paired difference to `single_old`

| system | recall | 95% interval | difference to reference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|
| single_new | 0.32 | [0.16, 0.53] | +0.04 | [-0.02, +0.13] | 0.326 |
| single_old | 0.28 | [0.15, 0.45] | (reference) | | |

## Paired differences to `single_old` (cluster bootstrap over questions, B=5000)

| system | measure | system | reference | difference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|---|
| single_new | named, item recall (main measure) | 0.32 | 0.28 | +0.04 | [-0.02, +0.13] | 0.344 |
| single_new | named, per-question recall | 0.34 | 0.31 | +0.03 | [-0.01, +0.08] | 0.167 |
| single_new | in ledger, item recall | 0.41 | 0.41 | +0.00 | [+0.00, +0.00] | 1.000 |
| single_new | ledger candidate, item recall | 0.38 | 0.38 | +0.00 | [+0.00, +0.00] | 1.000 |
| single_new | gold paper retrieved | 0.40 | 0.40 | +0.00 | [+0.00, +0.00] | 1.000 |
| single_new | genes beyond the old tables, confirmed share | 0.44 | 0.20 | +0.24 | [+0.09, +0.40] | 0.001 |
| single_new | genes beyond the old tables, per question | 2.42 | 5.12 | -2.70 | [-3.79, -1.70] | 0.000 |

## `single`, second reader (v4_test): new rule against PaperQA2 on the publications of the run

## Temporal hold-out: 33 questions, 68 gold items (cut-off 2022-12-31)

| system | questions | items named | in fields | in ledger | ledger candidate | questions with a named item | gold paper retrieved | gold paper read | genes/answer | beyond old tables | confirmed by 2026 tables |
|---|---|---|---|---|---|---|---|---|---|---|---|
| single_new | 33 | 22/68 (32%) | 22/68 (32%) | 28/68 (41%) | 26/68 (38%) | 14/33 | 27/68 (40%) | 27/68 (40%) | 5.6 | 80 | 35 (44%) |
| paperqa_eq_single | 33 | 19/68 (28%) | 0/68 (0%) | 0/68 (0%) | 0/68 (0%) | 12/33 | 0/68 (0%) | 0/68 (0%) | 3.3 | 33 | 23 (70%) |
| paperqa_ret_single | 33 | 14/68 (21%) | 0/68 (0%) | 0/68 (0%) | 0/68 (0%) | 11/33 | 0/68 (0%) | 0/68 (0%) | 3.9 | 43 | 21 (49%) |

## Item recall (named), cluster bootstrap over questions, B=5000; paired difference to `single_new`

| system | recall | 95% interval | difference to reference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|
| single_new | 0.32 | [0.16, 0.53] | (reference) | | |
| paperqa_eq_single | 0.28 | [0.13, 0.49] | -0.04 | [-0.25, +0.15] | 0.707 |
| paperqa_ret_single | 0.21 | [0.10, 0.37] | -0.12 | [-0.28, +0.00] | 0.083 |

## Paired differences to `single_new` (cluster bootstrap over questions, B=5000)

| system | measure | system | reference | difference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|---|
| paperqa_eq_single | named, item recall (main measure) | 0.28 | 0.32 | -0.04 | [-0.25, +0.16] | 0.731 |
| paperqa_eq_single | named, per-question recall | 0.31 | 0.34 | -0.03 | [-0.18, +0.12] | 0.694 |
| paperqa_eq_single | in ledger, item recall | 0.00 | 0.41 | -0.41 | [-0.64, -0.22] | 0.000 |
| paperqa_eq_single | ledger candidate, item recall | 0.00 | 0.38 | -0.38 | [-0.60, -0.19] | 0.000 |
| paperqa_eq_single | gold paper retrieved | 0.00 | 0.40 | -0.40 | [-0.63, -0.20] | 0.000 |
| paperqa_eq_single | genes beyond the old tables, confirmed share | 0.70 | 0.44 | +0.26 | [+0.08, +0.45] | 0.003 |
| paperqa_eq_single | genes beyond the old tables, per question | 1.00 | 2.42 | -1.42 | [-2.39, -0.61] | 0.000 |
| paperqa_ret_single | named, item recall (main measure) | 0.21 | 0.32 | -0.12 | [-0.29, +0.00] | 0.079 |
| paperqa_ret_single | named, per-question recall | 0.26 | 0.34 | -0.08 | [-0.20, +0.03] | 0.191 |
| paperqa_ret_single | in ledger, item recall | 0.00 | 0.41 | -0.41 | [-0.65, -0.21] | 0.000 |
| paperqa_ret_single | ledger candidate, item recall | 0.00 | 0.38 | -0.38 | [-0.61, -0.19] | 0.000 |
| paperqa_ret_single | gold paper retrieved | 0.00 | 0.40 | -0.40 | [-0.63, -0.20] | 0.000 |
| paperqa_ret_single | genes beyond the old tables, confirmed share | 0.49 | 0.44 | +0.05 | [-0.17, +0.25] | 0.606 |
| paperqa_ret_single | genes beyond the old tables, per question | 1.30 | 2.42 | -1.12 | [-2.12, -0.21] | 0.016 |

## `iter`, first reader (v2_test): new rule against the first rule

## Temporal hold-out: 33 questions, 68 gold items (cut-off 2022-12-31)

| system | questions | items named | in fields | in ledger | ledger candidate | questions with a named item | gold paper retrieved | gold paper read | genes/answer | beyond old tables | confirmed by 2026 tables |
|---|---|---|---|---|---|---|---|---|---|---|---|
| iter_new | 33 | 12/68 (18%) | 12/68 (18%) | 21/68 (31%) | 18/68 (26%) | 9/33 | 24/68 (35%) | 22/68 (32%) | 5.1 | 59 | 24 (41%) |
| iter_old | 33 | 17/68 (25%) | 17/68 (25%) | 21/68 (31%) | 18/68 (26%) | 11/33 | 24/68 (35%) | 22/68 (32%) | 6.4 | 100 | 32 (32%) |

## Item recall (named), cluster bootstrap over questions, B=5000; paired difference to `iter_old`

| system | recall | 95% interval | difference to reference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|
| iter_new | 0.18 | [0.07, 0.32] | -0.07 | [-0.19, +0.00] | 0.084 |
| iter_old | 0.25 | [0.11, 0.43] | (reference) | | |

## Paired differences to `iter_old` (cluster bootstrap over questions, B=5000)

| system | measure | system | reference | difference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|---|
| iter_new | named, item recall (main measure) | 0.18 | 0.25 | -0.07 | [-0.18, +0.00] | 0.090 |
| iter_new | named, per-question recall | 0.19 | 0.27 | -0.08 | [-0.18, +0.00] | 0.090 |
| iter_new | in ledger, item recall | 0.31 | 0.31 | +0.00 | [+0.00, +0.00] | 1.000 |
| iter_new | ledger candidate, item recall | 0.26 | 0.26 | +0.00 | [+0.00, +0.00] | 1.000 |
| iter_new | gold paper retrieved | 0.35 | 0.35 | +0.00 | [+0.00, +0.00] | 1.000 |
| iter_new | genes beyond the old tables, confirmed share | 0.41 | 0.32 | +0.09 | [-0.01, +0.23] | 0.068 |
| iter_new | genes beyond the old tables, per question | 1.79 | 3.03 | -1.24 | [-1.73, -0.82] | 0.000 |

## `iter`, first reader (v2_test): new rule against PaperQA2 on the publications of the run

## Temporal hold-out: 33 questions, 68 gold items (cut-off 2022-12-31)

| system | questions | items named | in fields | in ledger | ledger candidate | questions with a named item | gold paper retrieved | gold paper read | genes/answer | beyond old tables | confirmed by 2026 tables |
|---|---|---|---|---|---|---|---|---|---|---|---|
| iter_new | 33 | 12/68 (18%) | 12/68 (18%) | 21/68 (31%) | 18/68 (26%) | 9/33 | 24/68 (35%) | 22/68 (32%) | 5.1 | 59 | 24 (41%) |
| paperqa_eq_iter | 33 | 22/68 (32%) | 0/68 (0%) | 0/68 (0%) | 0/68 (0%) | 12/33 | 0/68 (0%) | 0/68 (0%) | 3.9 | 51 | 27 (53%) |
| paperqa_ret_iter | 33 | 22/68 (32%) | 0/68 (0%) | 0/68 (0%) | 0/68 (0%) | 11/33 | 0/68 (0%) | 0/68 (0%) | 3.5 | 45 | 25 (56%) |

## Item recall (named), cluster bootstrap over questions, B=5000; paired difference to `iter_new`

| system | recall | 95% interval | difference to reference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|
| iter_new | 0.18 | [0.07, 0.32] | (reference) | | |
| paperqa_eq_iter | 0.32 | [0.15, 0.55] | +0.15 | [+0.00, +0.34] | 0.095 |
| paperqa_ret_iter | 0.32 | [0.14, 0.54] | +0.15 | [-0.02, +0.33] | 0.114 |

## Paired differences to `iter_new` (cluster bootstrap over questions, B=5000)

| system | measure | system | reference | difference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|---|
| paperqa_eq_iter | named, item recall (main measure) | 0.32 | 0.18 | +0.15 | [+0.00, +0.34] | 0.097 |
| paperqa_eq_iter | named, per-question recall | 0.29 | 0.19 | +0.10 | [+0.00, +0.23] | 0.072 |
| paperqa_eq_iter | in ledger, item recall | 0.00 | 0.31 | -0.31 | [-0.54, -0.15] | 0.000 |
| paperqa_eq_iter | ledger candidate, item recall | 0.00 | 0.26 | -0.26 | [-0.47, -0.11] | 0.000 |
| paperqa_eq_iter | gold paper retrieved | 0.00 | 0.35 | -0.35 | [-0.59, -0.16] | 0.000 |
| paperqa_eq_iter | genes beyond the old tables, confirmed share | 0.53 | 0.41 | +0.12 | [-0.08, +0.36] | 0.257 |
| paperqa_eq_iter | genes beyond the old tables, per question | 1.55 | 1.79 | -0.24 | [-1.03, +0.42] | 0.554 |
| paperqa_ret_iter | named, item recall (main measure) | 0.32 | 0.18 | +0.15 | [-0.02, +0.34] | 0.115 |
| paperqa_ret_iter | named, per-question recall | 0.27 | 0.19 | +0.08 | [-0.05, +0.21] | 0.230 |
| paperqa_ret_iter | in ledger, item recall | 0.00 | 0.31 | -0.31 | [-0.53, -0.15] | 0.000 |
| paperqa_ret_iter | ledger candidate, item recall | 0.00 | 0.26 | -0.26 | [-0.47, -0.12] | 0.000 |
| paperqa_ret_iter | gold paper retrieved | 0.00 | 0.35 | -0.35 | [-0.60, -0.15] | 0.000 |
| paperqa_ret_iter | genes beyond the old tables, confirmed share | 0.56 | 0.41 | +0.15 | [-0.04, +0.42] | 0.147 |
| paperqa_ret_iter | genes beyond the old tables, per question | 1.36 | 1.79 | -0.42 | [-1.09, +0.18] | 0.212 |

## `single`, first reader (v2_test): new rule against the first rule

## Temporal hold-out: 33 questions, 68 gold items (cut-off 2022-12-31)

| system | questions | items named | in fields | in ledger | ledger candidate | questions with a named item | gold paper retrieved | gold paper read | genes/answer | beyond old tables | confirmed by 2026 tables |
|---|---|---|---|---|---|---|---|---|---|---|---|
| single_new | 33 | 25/68 (37%) | 25/68 (37%) | 33/68 (49%) | 31/68 (46%) | 12/33 | 40/68 (59%) | 37/68 (54%) | 6.2 | 87 | 36 (41%) |
| single_old | 33 | 28/68 (41%) | 28/68 (41%) | 33/68 (49%) | 31/68 (46%) | 13/33 | 40/68 (59%) | 37/68 (54%) | 7.9 | 142 | 41 (29%) |

## Item recall (named), cluster bootstrap over questions, B=5000; paired difference to `single_old`

| system | recall | 95% interval | difference to reference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|
| single_new | 0.37 | [0.16, 0.57] | -0.04 | [-0.19, +0.03] | 0.740 |
| single_old | 0.41 | [0.21, 0.58] | (reference) | | |

## Paired differences to `single_old` (cluster bootstrap over questions, B=5000)

| system | measure | system | reference | difference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|---|
| single_new | named, item recall (main measure) | 0.37 | 0.41 | -0.04 | [-0.19, +0.03] | 0.755 |
| single_new | named, per-question recall | 0.31 | 0.33 | -0.02 | [-0.07, +0.01] | 0.741 |
| single_new | in ledger, item recall | 0.49 | 0.49 | +0.00 | [+0.00, +0.00] | 1.000 |
| single_new | ledger candidate, item recall | 0.46 | 0.46 | +0.00 | [+0.00, +0.00] | 1.000 |
| single_new | gold paper retrieved | 0.59 | 0.59 | +0.00 | [+0.00, +0.00] | 1.000 |
| single_new | genes beyond the old tables, confirmed share | 0.41 | 0.29 | +0.13 | [+0.03, +0.26] | 0.004 |
| single_new | genes beyond the old tables, per question | 2.64 | 4.30 | -1.67 | [-2.39, -1.00] | 0.000 |

## `single`, first reader (v2_test): new rule against PaperQA2 on the publications of the run

## Temporal hold-out: 33 questions, 68 gold items (cut-off 2022-12-31)

| system | questions | items named | in fields | in ledger | ledger candidate | questions with a named item | gold paper retrieved | gold paper read | genes/answer | beyond old tables | confirmed by 2026 tables |
|---|---|---|---|---|---|---|---|---|---|---|---|
| single_new | 33 | 25/68 (37%) | 25/68 (37%) | 33/68 (49%) | 31/68 (46%) | 12/33 | 40/68 (59%) | 37/68 (54%) | 6.2 | 87 | 36 (41%) |
| paperqa_eq_single | 33 | 33/68 (49%) | 0/68 (0%) | 0/68 (0%) | 0/68 (0%) | 11/33 | 0/68 (0%) | 0/68 (0%) | 3.4 | 45 | 39 (87%) |
| paperqa_ret_single | 33 | 37/68 (54%) | 0/68 (0%) | 0/68 (0%) | 0/68 (0%) | 14/33 | 0/68 (0%) | 0/68 (0%) | 3.9 | 56 | 41 (73%) |

## Item recall (named), cluster bootstrap over questions, B=5000; paired difference to `single_new`

| system | recall | 95% interval | difference to reference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|
| single_new | 0.37 | [0.16, 0.57] | (reference) | | |
| paperqa_eq_single | 0.49 | [0.21, 0.70] | +0.12 | [-0.09, +0.32] | 0.334 |
| paperqa_ret_single | 0.54 | [0.28, 0.74] | +0.18 | [-0.02, +0.37] | 0.087 |

## Paired differences to `single_new` (cluster bootstrap over questions, B=5000)

| system | measure | system | reference | difference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|---|
| paperqa_eq_single | named, item recall (main measure) | 0.49 | 0.37 | +0.12 | [-0.10, +0.32] | 0.336 |
| paperqa_eq_single | named, per-question recall | 0.30 | 0.31 | -0.01 | [-0.14, +0.11] | 0.925 |
| paperqa_eq_single | in ledger, item recall | 0.00 | 0.49 | -0.49 | [-0.68, -0.25] | 0.000 |
| paperqa_eq_single | ledger candidate, item recall | 0.00 | 0.46 | -0.46 | [-0.66, -0.21] | 0.000 |
| paperqa_eq_single | gold paper retrieved | 0.00 | 0.59 | -0.59 | [-0.78, -0.33] | 0.000 |
| paperqa_eq_single | genes beyond the old tables, confirmed share | 0.87 | 0.41 | +0.45 | [+0.24, +0.66] | 0.000 |
| paperqa_eq_single | genes beyond the old tables, per question | 1.36 | 2.64 | -1.27 | [-2.55, -0.39] | 0.002 |
| paperqa_ret_single | named, item recall (main measure) | 0.54 | 0.37 | +0.18 | [-0.02, +0.37] | 0.092 |
| paperqa_ret_single | named, per-question recall | 0.36 | 0.31 | +0.06 | [-0.07, +0.19] | 0.426 |
| paperqa_ret_single | in ledger, item recall | 0.00 | 0.49 | -0.49 | [-0.68, -0.25] | 0.000 |
| paperqa_ret_single | ledger candidate, item recall | 0.00 | 0.46 | -0.46 | [-0.66, -0.21] | 0.000 |
| paperqa_ret_single | gold paper retrieved | 0.00 | 0.59 | -0.59 | [-0.78, -0.33] | 0.000 |
| paperqa_ret_single | genes beyond the old tables, confirmed share | 0.73 | 0.41 | +0.32 | [+0.06, +0.57] | 0.012 |
| paperqa_ret_single | genes beyond the old tables, per question | 1.70 | 2.64 | -0.94 | [-2.15, +0.03] | 0.066 |
