# Answer step, second candidate rule: development slice (docs/HOLDOUT_PLAN.md section 12)

Replay on stored runs (replay_answer_step.py): `*_new` = AMG_CANDIDATE_RULE=question, `*_old` = the stored answer (K most confident).

## New rule against the first rule, runs with the second reading step (v4_dev)

## Temporal hold-out: 22 questions, 45 gold items (cut-off 2019-12-31)

| system | questions | items named | in fields | in ledger | ledger candidate | questions with a named item | gold paper retrieved | gold paper read | genes/answer | beyond old tables | confirmed by 2026 tables |
|---|---|---|---|---|---|---|---|---|---|---|---|
| iter_new | 22 | 17/45 (38%) | 17/45 (38%) | 19/45 (42%) | 18/45 (40%) | 11/22 | 21/45 (47%) | 21/45 (47%) | 6.4 | 72 | 33 (46%) |
| iter_old | 22 | 16/45 (36%) | 16/45 (36%) | 19/45 (42%) | 18/45 (40%) | 10/22 | 21/45 (47%) | 21/45 (47%) | 8.9 | 127 | 33 (26%) |

## Item recall (named), cluster bootstrap over questions, B=5000; paired difference to `iter_old`

| system | recall | 95% interval | difference to reference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|
| iter_new | 0.38 | [0.17, 0.66] | +0.02 | [+0.00, +0.08] | 0.703 |
| iter_old | 0.36 | [0.15, 0.64] | (reference) | | |

## Paired differences to `iter_old` (cluster bootstrap over questions, B=5000)

| system | measure | system | reference | difference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|---|
| iter_new | named, item recall (main measure) | 0.38 | 0.36 | +0.02 | [+0.00, +0.08] | 0.712 |
| iter_new | named, per-question recall | 0.43 | 0.41 | +0.02 | [+0.00, +0.07] | 0.712 |
| iter_new | in ledger, item recall | 0.42 | 0.42 | +0.00 | [+0.00, +0.00] | 1.000 |
| iter_new | ledger candidate, item recall | 0.40 | 0.40 | +0.00 | [+0.00, +0.00] | 1.000 |
| iter_new | gold paper retrieved | 0.47 | 0.47 | +0.00 | [+0.00, +0.00] | 1.000 |
| iter_new | genes beyond the old tables, confirmed share | 0.46 | 0.26 | +0.20 | [+0.07, +0.42] | 0.001 |
| iter_new | genes beyond the old tables, per question | 3.27 | 5.77 | -2.50 | [-3.50, -1.55] | 0.000 |

## Temporal hold-out: 22 questions, 45 gold items (cut-off 2019-12-31)

| system | questions | items named | in fields | in ledger | ledger candidate | questions with a named item | gold paper retrieved | gold paper read | genes/answer | beyond old tables | confirmed by 2026 tables |
|---|---|---|---|---|---|---|---|---|---|---|---|
| single_new | 22 | 9/45 (20%) | 9/45 (20%) | 9/45 (20%) | 9/45 (20%) | 8/22 | 15/45 (33%) | 10/45 (22%) | 5.6 | 57 | 16 (28%) |
| single_old | 22 | 9/45 (20%) | 9/45 (20%) | 9/45 (20%) | 9/45 (20%) | 8/22 | 15/45 (33%) | 10/45 (22%) | 8.6 | 124 | 21 (17%) |

## Item recall (named), cluster bootstrap over questions, B=5000; paired difference to `single_old`

| system | recall | 95% interval | difference to reference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|
| single_new | 0.20 | [0.07, 0.42] | +0.00 | [+0.00, +0.00] | 1.000 |
| single_old | 0.20 | [0.08, 0.41] | (reference) | | |

## Paired differences to `single_old` (cluster bootstrap over questions, B=5000)

| system | measure | system | reference | difference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|---|
| single_new | named, item recall (main measure) | 0.20 | 0.20 | +0.00 | [+0.00, +0.00] | 1.000 |
| single_new | named, per-question recall | 0.34 | 0.34 | +0.00 | [+0.00, +0.00] | 1.000 |
| single_new | in ledger, item recall | 0.20 | 0.20 | +0.00 | [+0.00, +0.00] | 1.000 |
| single_new | ledger candidate, item recall | 0.20 | 0.20 | +0.00 | [+0.00, +0.00] | 1.000 |
| single_new | gold paper retrieved | 0.33 | 0.33 | +0.00 | [+0.00, +0.00] | 1.000 |
| single_new | genes beyond the old tables, confirmed share | 0.28 | 0.17 | +0.11 | [+0.03, +0.30] | 0.005 |
| single_new | genes beyond the old tables, per question | 2.59 | 5.64 | -3.05 | [-4.55, -1.68] | 0.000 |

## `iter`, first reading step (v2_dev): new rule, first rule and PaperQA2 on the publications of the run

## Temporal hold-out: 22 questions, 45 gold items (cut-off 2019-12-31)

| system | questions | items named | in fields | in ledger | ledger candidate | questions with a named item | gold paper retrieved | gold paper read | genes/answer | beyond old tables | confirmed by 2026 tables |
|---|---|---|---|---|---|---|---|---|---|---|---|
| iter_new | 22 | 15/45 (33%) | 15/45 (33%) | 16/45 (36%) | 15/45 (33%) | 9/22 | 20/45 (44%) | 20/45 (44%) | 5.5 | 53 | 24 (45%) |
| iter_old | 22 | 15/45 (33%) | 15/45 (33%) | 16/45 (36%) | 15/45 (33%) | 9/22 | 20/45 (44%) | 20/45 (44%) | 8.1 | 110 | 36 (33%) |
| paperqa_eq_iter | 22 | 11/45 (24%) | 0/45 (0%) | 0/45 (0%) | 0/45 (0%) | 7/22 | 0/45 (0%) | 0/45 (0%) | 3.2 | 27 | 24 (89%) |
| paperqa_ret_iter | 22 | 11/45 (24%) | 0/45 (0%) | 0/45 (0%) | 0/45 (0%) | 7/22 | 0/45 (0%) | 0/45 (0%) | 3.3 | 26 | 16 (62%) |

## Item recall (named), cluster bootstrap over questions, B=5000; paired difference to `iter_new`

| system | recall | 95% interval | difference to reference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|
| iter_new | 0.33 | [0.14, 0.60] | (reference) | | |
| iter_old | 0.33 | [0.14, 0.59] | +0.00 | [+0.00, +0.00] | 1.000 |
| paperqa_eq_iter | 0.24 | [0.08, 0.47] | -0.09 | [-0.23, +0.00] | 0.071 |
| paperqa_ret_iter | 0.24 | [0.08, 0.48] | -0.09 | [-0.26, +0.03] | 0.236 |

## Paired differences to `iter_new` (cluster bootstrap over questions, B=5000)

| system | measure | system | reference | difference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|---|
| iter_old | named, item recall (main measure) | 0.33 | 0.33 | +0.00 | [+0.00, +0.00] | 1.000 |
| iter_old | named, per-question recall | 0.38 | 0.38 | +0.00 | [+0.00, +0.00] | 1.000 |
| iter_old | in ledger, item recall | 0.36 | 0.36 | +0.00 | [+0.00, +0.00] | 1.000 |
| iter_old | ledger candidate, item recall | 0.33 | 0.33 | +0.00 | [+0.00, +0.00] | 1.000 |
| iter_old | gold paper retrieved | 0.44 | 0.44 | +0.00 | [+0.00, +0.00] | 1.000 |
| iter_old | genes beyond the old tables, confirmed share | 0.33 | 0.45 | -0.13 | [-0.28, -0.00] | 0.039 |
| iter_old | genes beyond the old tables, per question | 5.00 | 2.41 | +2.59 | [+1.45, +3.82] | 0.000 |
| paperqa_eq_iter | named, item recall (main measure) | 0.24 | 0.33 | -0.09 | [-0.23, +0.00] | 0.078 |
| paperqa_eq_iter | named, per-question recall | 0.28 | 0.38 | -0.09 | [-0.20, +0.00] | 0.078 |
| paperqa_eq_iter | in ledger, item recall | 0.00 | 0.36 | -0.36 | [-0.63, -0.16] | 0.000 |
| paperqa_eq_iter | ledger candidate, item recall | 0.00 | 0.33 | -0.33 | [-0.61, -0.14] | 0.000 |
| paperqa_eq_iter | gold paper retrieved | 0.00 | 0.44 | -0.44 | [-0.75, -0.21] | 0.000 |
| paperqa_eq_iter | genes beyond the old tables, confirmed share | 0.89 | 0.45 | +0.44 | [+0.31, +0.60] | 0.000 |
| paperqa_eq_iter | genes beyond the old tables, per question | 1.23 | 2.41 | -1.18 | [-2.27, -0.18] | 0.016 |
| paperqa_ret_iter | named, item recall (main measure) | 0.24 | 0.33 | -0.09 | [-0.26, +0.03] | 0.259 |
| paperqa_ret_iter | named, per-question recall | 0.31 | 0.38 | -0.07 | [-0.23, +0.09] | 0.508 |
| paperqa_ret_iter | in ledger, item recall | 0.00 | 0.36 | -0.36 | [-0.62, -0.15] | 0.000 |
| paperqa_ret_iter | ledger candidate, item recall | 0.00 | 0.33 | -0.33 | [-0.60, -0.14] | 0.000 |
| paperqa_ret_iter | gold paper retrieved | 0.00 | 0.44 | -0.44 | [-0.76, -0.20] | 0.000 |
| paperqa_ret_iter | genes beyond the old tables, confirmed share | 0.62 | 0.45 | +0.16 | [-0.02, +0.35] | 0.084 |
| paperqa_ret_iter | genes beyond the old tables, per question | 1.18 | 2.41 | -1.23 | [-2.27, -0.36] | 0.002 |

## `single`, first reading step (v2_dev): new rule, first rule and PaperQA2 on the publications of the run

## Temporal hold-out: 22 questions, 45 gold items (cut-off 2019-12-31)

| system | questions | items named | in fields | in ledger | ledger candidate | questions with a named item | gold paper retrieved | gold paper read | genes/answer | beyond old tables | confirmed by 2026 tables |
|---|---|---|---|---|---|---|---|---|---|---|---|
| single_new | 22 | 10/45 (22%) | 10/45 (22%) | 13/45 (29%) | 12/45 (27%) | 8/22 | 19/45 (42%) | 16/45 (36%) | 6.4 | 70 | 28 (40%) |
| single_old | 22 | 10/45 (22%) | 10/45 (22%) | 13/45 (29%) | 12/45 (27%) | 9/22 | 19/45 (42%) | 16/45 (36%) | 8.2 | 111 | 36 (32%) |
| paperqa_eq_single | 22 | 6/45 (13%) | 0/45 (0%) | 0/45 (0%) | 0/45 (0%) | 6/22 | 0/45 (0%) | 0/45 (0%) | 3.3 | 36 | 23 (64%) |
| paperqa_ret_single | 22 | 7/45 (16%) | 0/45 (0%) | 0/45 (0%) | 0/45 (0%) | 6/22 | 0/45 (0%) | 0/45 (0%) | 3.5 | 40 | 24 (60%) |

## Item recall (named), cluster bootstrap over questions, B=5000; paired difference to `single_new`

| system | recall | 95% interval | difference to reference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|
| single_new | 0.22 | [0.08, 0.45] | (reference) | | |
| single_old | 0.22 | [0.09, 0.42] | +0.00 | [-0.07, +0.06] | 1.000 |
| paperqa_eq_single | 0.13 | [0.04, 0.29] | -0.09 | [-0.25, +0.00] | 0.236 |
| paperqa_ret_single | 0.16 | [0.05, 0.33] | -0.07 | [-0.25, +0.07] | 0.473 |

## Paired differences to `single_new` (cluster bootstrap over questions, B=5000)

| system | measure | system | reference | difference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|---|
| single_old | named, item recall (main measure) | 0.22 | 0.22 | +0.00 | [-0.07, +0.06] | 1.000 |
| single_old | named, per-question recall | 0.33 | 0.33 | -0.01 | [-0.07, +0.05] | 0.926 |
| single_old | in ledger, item recall | 0.29 | 0.29 | +0.00 | [+0.00, +0.00] | 1.000 |
| single_old | ledger candidate, item recall | 0.27 | 0.27 | +0.00 | [+0.00, +0.00] | 1.000 |
| single_old | gold paper retrieved | 0.42 | 0.42 | +0.00 | [+0.00, +0.00] | 1.000 |
| single_old | genes beyond the old tables, confirmed share | 0.32 | 0.40 | -0.08 | [-0.26, +0.10] | 0.390 |
| single_old | genes beyond the old tables, per question | 5.05 | 3.18 | +1.86 | [+0.86, +3.05] | 0.000 |
| paperqa_eq_single | named, item recall (main measure) | 0.13 | 0.22 | -0.09 | [-0.26, +0.00] | 0.250 |
| paperqa_eq_single | named, per-question recall | 0.24 | 0.33 | -0.09 | [-0.23, +0.00] | 0.250 |
| paperqa_eq_single | in ledger, item recall | 0.00 | 0.29 | -0.29 | [-0.53, -0.13] | 0.000 |
| paperqa_eq_single | ledger candidate, item recall | 0.00 | 0.27 | -0.27 | [-0.51, -0.11] | 0.000 |
| paperqa_eq_single | gold paper retrieved | 0.00 | 0.42 | -0.42 | [-0.74, -0.20] | 0.000 |
| paperqa_eq_single | genes beyond the old tables, confirmed share | 0.64 | 0.40 | +0.24 | [+0.03, +0.40] | 0.018 |
| paperqa_eq_single | genes beyond the old tables, per question | 1.64 | 3.18 | -1.55 | [-2.91, -0.41] | 0.006 |
| paperqa_ret_single | named, item recall (main measure) | 0.16 | 0.22 | -0.07 | [-0.24, +0.07] | 0.454 |
| paperqa_ret_single | named, per-question recall | 0.26 | 0.33 | -0.08 | [-0.26, +0.09] | 0.476 |
| paperqa_ret_single | in ledger, item recall | 0.00 | 0.29 | -0.29 | [-0.53, -0.13] | 0.000 |
| paperqa_ret_single | ledger candidate, item recall | 0.00 | 0.27 | -0.27 | [-0.50, -0.11] | 0.000 |
| paperqa_ret_single | gold paper retrieved | 0.00 | 0.42 | -0.42 | [-0.74, -0.20] | 0.000 |
| paperqa_ret_single | genes beyond the old tables, confirmed share | 0.60 | 0.40 | +0.20 | [-0.12, +0.46] | 0.240 |
| paperqa_ret_single | genes beyond the old tables, per question | 1.82 | 3.18 | -1.36 | [-2.86, +0.09] | 0.072 |
