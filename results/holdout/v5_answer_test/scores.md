# Answer step, second candidate rule: test slice (docs/HOLDOUT_PLAN.md 12.4, rules E6a to E6d)

Replay on stored runs (replay_answer_step.py): `*_new` = AMG_CANDIDATE_RULE=question, `*_old` = the stored answer (K most confident).

## `iter`, second reader (v4_test): new rule against the first rule (E6a, E6b)

## Temporal hold-out: 33 questions, 68 gold items (cut-off 2022-12-31)

| system | questions | items named | in fields | in ledger | ledger candidate | questions with a named item | gold paper retrieved | gold paper read | genes/answer | beyond old tables | confirmed by 2026 tables |
|---|---|---|---|---|---|---|---|---|---|---|---|
| iter_new | 33 | 15/68 (22%) | 15/68 (22%) | 28/68 (41%) | 24/68 (35%) | 9/33 | 27/68 (40%) | 24/68 (35%) | 5.2 | 67 | 23 (34%) |
| iter_old | 33 | 20/68 (29%) | 20/68 (29%) | 28/68 (41%) | 24/68 (35%) | 12/33 | 27/68 (40%) | 24/68 (35%) | 8.2 | 164 | 42 (26%) |

## Item recall (named), cluster bootstrap over questions, B=5000; paired difference to `iter_old`

| system | recall | 95% interval | difference to reference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|
| iter_new | 0.22 | [0.08, 0.42] | -0.07 | [-0.18, +0.01] | 0.124 |
| iter_old | 0.29 | [0.14, 0.50] | (reference) | | |

## Paired differences to `iter_old` (cluster bootstrap over questions, B=5000)

| system | measure | system | reference | difference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|---|
| iter_new | named, item recall (main measure) | 0.22 | 0.29 | -0.07 | [-0.18, +0.00] | 0.130 |
| iter_new | named, per-question recall | 0.24 | 0.31 | -0.07 | [-0.17, +0.00] | 0.074 |
| iter_new | in ledger, item recall | 0.41 | 0.41 | +0.00 | [+0.00, +0.00] | 1.000 |
| iter_new | ledger candidate, item recall | 0.35 | 0.35 | +0.00 | [+0.00, +0.00] | 1.000 |
| iter_new | gold paper retrieved | 0.40 | 0.40 | +0.00 | [+0.00, +0.00] | 1.000 |
| iter_new | genes beyond the old tables, confirmed share | 0.34 | 0.26 | +0.09 | [-0.05, +0.29] | 0.234 |
| iter_new | genes beyond the old tables, per question | 2.03 | 4.97 | -2.94 | [-4.09, -1.91] | 0.000 |

## `iter`, second reader (v4_test): new rule against PaperQA2 on the publications of the run (E6d)

## Temporal hold-out: 33 questions, 68 gold items (cut-off 2022-12-31)

| system | questions | items named | in fields | in ledger | ledger candidate | questions with a named item | gold paper retrieved | gold paper read | genes/answer | beyond old tables | confirmed by 2026 tables |
|---|---|---|---|---|---|---|---|---|---|---|---|
| iter_new | 33 | 15/68 (22%) | 15/68 (22%) | 28/68 (41%) | 24/68 (35%) | 9/33 | 27/68 (40%) | 24/68 (35%) | 5.2 | 67 | 23 (34%) |
| paperqa_eq_iter | 33 | 14/68 (21%) | 0/68 (0%) | 0/68 (0%) | 0/68 (0%) | 12/33 | 0/68 (0%) | 0/68 (0%) | 3.2 | 30 | 18 (60%) |
| paperqa_ret_iter | 33 | 21/68 (31%) | 0/68 (0%) | 0/68 (0%) | 0/68 (0%) | 13/33 | 0/68 (0%) | 0/68 (0%) | 3.6 | 46 | 26 (57%) |

## Item recall (named), cluster bootstrap over questions, B=5000; paired difference to `iter_new`

| system | recall | 95% interval | difference to reference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|
| iter_new | 0.22 | [0.08, 0.42] | (reference) | | |
| paperqa_eq_iter | 0.21 | [0.10, 0.36] | -0.01 | [-0.19, +0.12] | 0.994 |
| paperqa_ret_iter | 0.31 | [0.15, 0.52] | +0.09 | [+0.01, +0.20] | 0.026 |

## Paired differences to `iter_new` (cluster bootstrap over questions, B=5000)

| system | measure | system | reference | difference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|---|
| paperqa_eq_iter | named, item recall (main measure) | 0.21 | 0.22 | -0.01 | [-0.19, +0.12] | 1.000 |
| paperqa_eq_iter | named, per-question recall | 0.28 | 0.24 | +0.05 | [-0.05, +0.16] | 0.392 |
| paperqa_eq_iter | in ledger, item recall | 0.00 | 0.41 | -0.41 | [-0.65, -0.21] | 0.000 |
| paperqa_eq_iter | ledger candidate, item recall | 0.00 | 0.35 | -0.35 | [-0.58, -0.17] | 0.000 |
| paperqa_eq_iter | gold paper retrieved | 0.00 | 0.40 | -0.40 | [-0.65, -0.20] | 0.000 |
| paperqa_eq_iter | genes beyond the old tables, confirmed share | 0.60 | 0.34 | +0.26 | [+0.04, +0.50] | 0.022 |
| paperqa_eq_iter | genes beyond the old tables, per question | 0.91 | 2.03 | -1.12 | [-1.97, -0.36] | 0.001 |
| paperqa_ret_iter | named, item recall (main measure) | 0.31 | 0.22 | +0.09 | [+0.01, +0.20] | 0.023 |
| paperqa_ret_iter | named, per-question recall | 0.35 | 0.24 | +0.11 | [+0.02, +0.22] | 0.023 |
| paperqa_ret_iter | in ledger, item recall | 0.00 | 0.41 | -0.41 | [-0.65, -0.22] | 0.000 |
| paperqa_ret_iter | ledger candidate, item recall | 0.00 | 0.35 | -0.35 | [-0.57, -0.17] | 0.000 |
| paperqa_ret_iter | gold paper retrieved | 0.00 | 0.40 | -0.40 | [-0.65, -0.19] | 0.000 |
| paperqa_ret_iter | genes beyond the old tables, confirmed share | 0.57 | 0.34 | +0.22 | [+0.04, +0.44] | 0.014 |
| paperqa_ret_iter | genes beyond the old tables, per question | 1.39 | 2.03 | -0.64 | [-1.42, +0.03] | 0.070 |

## `single`, second reader (v4_test): new rule against the first rule (E6a, E6b)

## Temporal hold-out: 33 questions, 68 gold items (cut-off 2022-12-31)

| system | questions | items named | in fields | in ledger | ledger candidate | questions with a named item | gold paper retrieved | gold paper read | genes/answer | beyond old tables | confirmed by 2026 tables |
|---|---|---|---|---|---|---|---|---|---|---|---|
| single_new | 33 | 19/68 (28%) | 19/68 (28%) | 28/68 (41%) | 26/68 (38%) | 12/33 | 27/68 (40%) | 27/68 (40%) | 5.5 | 76 | 24 (32%) |
| single_old | 33 | 19/68 (28%) | 19/68 (28%) | 28/68 (41%) | 26/68 (38%) | 13/33 | 27/68 (40%) | 27/68 (40%) | 8.3 | 169 | 34 (20%) |

## Item recall (named), cluster bootstrap over questions, B=5000; paired difference to `single_old`

| system | recall | 95% interval | difference to reference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|
| single_new | 0.28 | [0.13, 0.49] | +0.00 | [-0.11, +0.11] | 1.000 |
| single_old | 0.28 | [0.15, 0.45] | (reference) | | |

## Paired differences to `single_old` (cluster bootstrap over questions, B=5000)

| system | measure | system | reference | difference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|---|
| single_new | named, item recall (main measure) | 0.28 | 0.28 | +0.00 | [-0.12, +0.11] | 1.000 |
| single_new | named, per-question recall | 0.30 | 0.31 | -0.01 | [-0.09, +0.07] | 0.979 |
| single_new | in ledger, item recall | 0.41 | 0.41 | +0.00 | [+0.00, +0.00] | 1.000 |
| single_new | ledger candidate, item recall | 0.38 | 0.38 | +0.00 | [+0.00, +0.00] | 1.000 |
| single_new | gold paper retrieved | 0.40 | 0.40 | +0.00 | [+0.00, +0.00] | 1.000 |
| single_new | genes beyond the old tables, confirmed share | 0.32 | 0.20 | +0.11 | [+0.00, +0.26] | 0.044 |
| single_new | genes beyond the old tables, per question | 2.30 | 5.12 | -2.82 | [-3.97, -1.73] | 0.000 |

## `single`, second reader (v4_test): new rule against PaperQA2 on the publications of the run (E6d)

## Temporal hold-out: 33 questions, 68 gold items (cut-off 2022-12-31)

| system | questions | items named | in fields | in ledger | ledger candidate | questions with a named item | gold paper retrieved | gold paper read | genes/answer | beyond old tables | confirmed by 2026 tables |
|---|---|---|---|---|---|---|---|---|---|---|---|
| single_new | 33 | 19/68 (28%) | 19/68 (28%) | 28/68 (41%) | 26/68 (38%) | 12/33 | 27/68 (40%) | 27/68 (40%) | 5.5 | 76 | 24 (32%) |
| paperqa_eq_single | 33 | 19/68 (28%) | 0/68 (0%) | 0/68 (0%) | 0/68 (0%) | 12/33 | 0/68 (0%) | 0/68 (0%) | 3.3 | 33 | 23 (70%) |
| paperqa_ret_single | 33 | 14/68 (21%) | 0/68 (0%) | 0/68 (0%) | 0/68 (0%) | 11/33 | 0/68 (0%) | 0/68 (0%) | 3.9 | 43 | 21 (49%) |

## Item recall (named), cluster bootstrap over questions, B=5000; paired difference to `single_new`

| system | recall | 95% interval | difference to reference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|
| single_new | 0.28 | [0.13, 0.49] | (reference) | | |
| paperqa_eq_single | 0.28 | [0.13, 0.49] | +0.00 | [-0.21, +0.22] | 1.000 |
| paperqa_ret_single | 0.21 | [0.10, 0.37] | -0.07 | [-0.25, +0.05] | 0.443 |

## Paired differences to `single_new` (cluster bootstrap over questions, B=5000)

| system | measure | system | reference | difference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|---|
| paperqa_eq_single | named, item recall (main measure) | 0.28 | 0.28 | +0.00 | [-0.22, +0.23] | 1.000 |
| paperqa_eq_single | named, per-question recall | 0.31 | 0.30 | +0.01 | [-0.14, +0.15] | 0.963 |
| paperqa_eq_single | in ledger, item recall | 0.00 | 0.41 | -0.41 | [-0.64, -0.22] | 0.000 |
| paperqa_eq_single | ledger candidate, item recall | 0.00 | 0.38 | -0.38 | [-0.60, -0.19] | 0.000 |
| paperqa_eq_single | gold paper retrieved | 0.00 | 0.40 | -0.40 | [-0.63, -0.20] | 0.000 |
| paperqa_eq_single | genes beyond the old tables, confirmed share | 0.70 | 0.32 | +0.38 | [+0.19, +0.58] | 0.000 |
| paperqa_eq_single | genes beyond the old tables, per question | 1.00 | 2.30 | -1.30 | [-2.36, -0.36] | 0.005 |
| paperqa_ret_single | named, item recall (main measure) | 0.21 | 0.28 | -0.07 | [-0.24, +0.05] | 0.450 |
| paperqa_ret_single | named, per-question recall | 0.26 | 0.30 | -0.05 | [-0.17, +0.08] | 0.542 |
| paperqa_ret_single | in ledger, item recall | 0.00 | 0.41 | -0.41 | [-0.65, -0.21] | 0.000 |
| paperqa_ret_single | ledger candidate, item recall | 0.00 | 0.38 | -0.38 | [-0.61, -0.19] | 0.000 |
| paperqa_ret_single | gold paper retrieved | 0.00 | 0.40 | -0.40 | [-0.63, -0.20] | 0.000 |
| paperqa_ret_single | genes beyond the old tables, confirmed share | 0.49 | 0.32 | +0.17 | [-0.00, +0.35] | 0.053 |
| paperqa_ret_single | genes beyond the old tables, per question | 1.30 | 2.30 | -1.00 | [-1.97, -0.12] | 0.025 |

## `iter`, first reader (v2_test): new rule against the first rule (E6a, E6b)

## Temporal hold-out: 33 questions, 68 gold items (cut-off 2022-12-31)

| system | questions | items named | in fields | in ledger | ledger candidate | questions with a named item | gold paper retrieved | gold paper read | genes/answer | beyond old tables | confirmed by 2026 tables |
|---|---|---|---|---|---|---|---|---|---|---|---|
| iter_new | 33 | 8/68 (12%) | 8/68 (12%) | 21/68 (31%) | 18/68 (26%) | 6/33 | 24/68 (35%) | 22/68 (32%) | 4.8 | 48 | 12 (25%) |
| iter_old | 33 | 17/68 (25%) | 17/68 (25%) | 21/68 (31%) | 18/68 (26%) | 11/33 | 24/68 (35%) | 22/68 (32%) | 6.4 | 100 | 32 (32%) |

## Item recall (named), cluster bootstrap over questions, B=5000; paired difference to `iter_old`

| system | recall | 95% interval | difference to reference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|
| iter_new | 0.12 | [0.03, 0.25] | -0.13 | [-0.29, -0.03] | 0.006 |
| iter_old | 0.25 | [0.11, 0.43] | (reference) | | |

## Paired differences to `iter_old` (cluster bootstrap over questions, B=5000)

| system | measure | system | reference | difference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|---|
| iter_new | named, item recall (main measure) | 0.12 | 0.25 | -0.13 | [-0.29, -0.03] | 0.009 |
| iter_new | named, per-question recall | 0.15 | 0.27 | -0.13 | [-0.24, -0.03] | 0.009 |
| iter_new | in ledger, item recall | 0.31 | 0.31 | +0.00 | [+0.00, +0.00] | 1.000 |
| iter_new | ledger candidate, item recall | 0.26 | 0.26 | +0.00 | [+0.00, +0.00] | 1.000 |
| iter_new | gold paper retrieved | 0.35 | 0.35 | +0.00 | [+0.00, +0.00] | 1.000 |
| iter_new | genes beyond the old tables, confirmed share | 0.25 | 0.32 | -0.07 | [-0.26, +0.13] | 0.546 |
| iter_new | genes beyond the old tables, per question | 1.45 | 3.03 | -1.58 | [-2.33, -0.97] | 0.000 |

## `iter`, first reader (v2_test): new rule against PaperQA2 on the publications of the run (E6d)

## Temporal hold-out: 33 questions, 68 gold items (cut-off 2022-12-31)

| system | questions | items named | in fields | in ledger | ledger candidate | questions with a named item | gold paper retrieved | gold paper read | genes/answer | beyond old tables | confirmed by 2026 tables |
|---|---|---|---|---|---|---|---|---|---|---|---|
| iter_new | 33 | 8/68 (12%) | 8/68 (12%) | 21/68 (31%) | 18/68 (26%) | 6/33 | 24/68 (35%) | 22/68 (32%) | 4.8 | 48 | 12 (25%) |
| paperqa_eq_iter | 33 | 22/68 (32%) | 0/68 (0%) | 0/68 (0%) | 0/68 (0%) | 12/33 | 0/68 (0%) | 0/68 (0%) | 3.9 | 51 | 27 (53%) |
| paperqa_ret_iter | 33 | 22/68 (32%) | 0/68 (0%) | 0/68 (0%) | 0/68 (0%) | 11/33 | 0/68 (0%) | 0/68 (0%) | 3.5 | 45 | 25 (56%) |

## Item recall (named), cluster bootstrap over questions, B=5000; paired difference to `iter_new`

| system | recall | 95% interval | difference to reference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|
| iter_new | 0.12 | [0.03, 0.25] | (reference) | | |
| paperqa_eq_iter | 0.32 | [0.15, 0.55] | +0.21 | [+0.04, +0.42] | 0.003 |
| paperqa_ret_iter | 0.32 | [0.14, 0.54] | +0.21 | [+0.03, +0.41] | 0.016 |

## Paired differences to `iter_new` (cluster bootstrap over questions, B=5000)

| system | measure | system | reference | difference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|---|
| paperqa_eq_iter | named, item recall (main measure) | 0.32 | 0.12 | +0.21 | [+0.04, +0.41] | 0.002 |
| paperqa_eq_iter | named, per-question recall | 0.29 | 0.15 | +0.15 | [+0.04, +0.27] | 0.002 |
| paperqa_eq_iter | in ledger, item recall | 0.00 | 0.31 | -0.31 | [-0.54, -0.15] | 0.000 |
| paperqa_eq_iter | ledger candidate, item recall | 0.00 | 0.26 | -0.26 | [-0.47, -0.11] | 0.000 |
| paperqa_eq_iter | gold paper retrieved | 0.00 | 0.35 | -0.35 | [-0.59, -0.16] | 0.000 |
| paperqa_eq_iter | genes beyond the old tables, confirmed share | 0.53 | 0.25 | +0.28 | [+0.05, +0.54] | 0.016 |
| paperqa_eq_iter | genes beyond the old tables, per question | 1.55 | 1.45 | +0.09 | [-0.70, +0.82] | 0.820 |
| paperqa_ret_iter | named, item recall (main measure) | 0.32 | 0.12 | +0.21 | [+0.03, +0.42] | 0.026 |
| paperqa_ret_iter | named, per-question recall | 0.27 | 0.15 | +0.13 | [-0.01, +0.26] | 0.075 |
| paperqa_ret_iter | in ledger, item recall | 0.00 | 0.31 | -0.31 | [-0.53, -0.15] | 0.000 |
| paperqa_ret_iter | ledger candidate, item recall | 0.00 | 0.26 | -0.26 | [-0.47, -0.12] | 0.000 |
| paperqa_ret_iter | gold paper retrieved | 0.00 | 0.35 | -0.35 | [-0.60, -0.15] | 0.000 |
| paperqa_ret_iter | genes beyond the old tables, confirmed share | 0.56 | 0.25 | +0.31 | [+0.07, +0.62] | 0.011 |
| paperqa_ret_iter | genes beyond the old tables, per question | 1.36 | 1.45 | -0.09 | [-0.85, +0.61] | 0.871 |

## `single`, first reader (v2_test): new rule against the first rule (E6a, E6b)

## Temporal hold-out: 33 questions, 68 gold items (cut-off 2022-12-31)

| system | questions | items named | in fields | in ledger | ledger candidate | questions with a named item | gold paper retrieved | gold paper read | genes/answer | beyond old tables | confirmed by 2026 tables |
|---|---|---|---|---|---|---|---|---|---|---|---|
| single_new | 33 | 23/68 (34%) | 23/68 (34%) | 33/68 (49%) | 31/68 (46%) | 11/33 | 40/68 (59%) | 37/68 (54%) | 5.9 | 75 | 26 (35%) |
| single_old | 33 | 28/68 (41%) | 28/68 (41%) | 33/68 (49%) | 31/68 (46%) | 13/33 | 40/68 (59%) | 37/68 (54%) | 7.9 | 142 | 41 (29%) |

## Item recall (named), cluster bootstrap over questions, B=5000; paired difference to `single_old`

| system | recall | 95% interval | difference to reference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|
| single_new | 0.34 | [0.13, 0.54] | -0.07 | [-0.22, +0.03] | 0.336 |
| single_old | 0.41 | [0.21, 0.58] | (reference) | | |

## Paired differences to `single_old` (cluster bootstrap over questions, B=5000)

| system | measure | system | reference | difference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|---|
| single_new | named, item recall (main measure) | 0.34 | 0.41 | -0.07 | [-0.23, +0.03] | 0.352 |
| single_new | named, per-question recall | 0.28 | 0.33 | -0.05 | [-0.14, +0.00] | 0.267 |
| single_new | in ledger, item recall | 0.49 | 0.49 | +0.00 | [+0.00, +0.00] | 1.000 |
| single_new | ledger candidate, item recall | 0.46 | 0.46 | +0.00 | [+0.00, +0.00] | 1.000 |
| single_new | gold paper retrieved | 0.59 | 0.59 | +0.00 | [+0.00, +0.00] | 1.000 |
| single_new | genes beyond the old tables, confirmed share | 0.35 | 0.29 | +0.06 | [-0.11, +0.24] | 0.466 |
| single_new | genes beyond the old tables, per question | 2.27 | 4.30 | -2.03 | [-2.91, -1.27] | 0.000 |

## `single`, first reader (v2_test): new rule against PaperQA2 on the publications of the run (E6d)

## Temporal hold-out: 33 questions, 68 gold items (cut-off 2022-12-31)

| system | questions | items named | in fields | in ledger | ledger candidate | questions with a named item | gold paper retrieved | gold paper read | genes/answer | beyond old tables | confirmed by 2026 tables |
|---|---|---|---|---|---|---|---|---|---|---|---|
| single_new | 33 | 23/68 (34%) | 23/68 (34%) | 33/68 (49%) | 31/68 (46%) | 11/33 | 40/68 (59%) | 37/68 (54%) | 5.9 | 75 | 26 (35%) |
| paperqa_eq_single | 33 | 33/68 (49%) | 0/68 (0%) | 0/68 (0%) | 0/68 (0%) | 11/33 | 0/68 (0%) | 0/68 (0%) | 3.4 | 45 | 39 (87%) |
| paperqa_ret_single | 33 | 37/68 (54%) | 0/68 (0%) | 0/68 (0%) | 0/68 (0%) | 14/33 | 0/68 (0%) | 0/68 (0%) | 3.9 | 56 | 41 (73%) |

## Item recall (named), cluster bootstrap over questions, B=5000; paired difference to `single_new`

| system | recall | 95% interval | difference to reference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|
| single_new | 0.34 | [0.13, 0.54] | (reference) | | |
| paperqa_eq_single | 0.49 | [0.21, 0.70] | +0.15 | [-0.04, +0.34] | 0.165 |
| paperqa_ret_single | 0.54 | [0.28, 0.74] | +0.21 | [+0.02, +0.40] | 0.036 |

## Paired differences to `single_new` (cluster bootstrap over questions, B=5000)

| system | measure | system | reference | difference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|---|
| paperqa_eq_single | named, item recall (main measure) | 0.49 | 0.34 | +0.15 | [-0.04, +0.34] | 0.187 |
| paperqa_eq_single | named, per-question recall | 0.30 | 0.28 | +0.02 | [-0.09, +0.13] | 0.756 |
| paperqa_eq_single | in ledger, item recall | 0.00 | 0.49 | -0.49 | [-0.68, -0.25] | 0.000 |
| paperqa_eq_single | ledger candidate, item recall | 0.00 | 0.46 | -0.46 | [-0.66, -0.21] | 0.000 |
| paperqa_eq_single | gold paper retrieved | 0.00 | 0.59 | -0.59 | [-0.78, -0.33] | 0.000 |
| paperqa_eq_single | genes beyond the old tables, confirmed share | 0.87 | 0.35 | +0.52 | [+0.28, +0.72] | 0.000 |
| paperqa_eq_single | genes beyond the old tables, per question | 1.36 | 2.27 | -0.91 | [-2.21, +0.06] | 0.075 |
| paperqa_ret_single | named, item recall (main measure) | 0.54 | 0.34 | +0.21 | [+0.02, +0.40] | 0.036 |
| paperqa_ret_single | named, per-question recall | 0.36 | 0.28 | +0.09 | [-0.04, +0.22] | 0.192 |
| paperqa_ret_single | in ledger, item recall | 0.00 | 0.49 | -0.49 | [-0.68, -0.25] | 0.000 |
| paperqa_ret_single | ledger candidate, item recall | 0.00 | 0.46 | -0.46 | [-0.66, -0.21] | 0.000 |
| paperqa_ret_single | gold paper retrieved | 0.00 | 0.59 | -0.59 | [-0.78, -0.33] | 0.000 |
| paperqa_ret_single | genes beyond the old tables, confirmed share | 0.73 | 0.35 | +0.39 | [+0.14, +0.62] | 0.000 |
| paperqa_ret_single | genes beyond the old tables, per question | 1.70 | 2.27 | -0.58 | [-1.82, +0.45] | 0.340 |
