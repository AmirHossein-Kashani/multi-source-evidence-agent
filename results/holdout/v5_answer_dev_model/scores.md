# Answer step, second candidate rule: dev slice (docs/HOLDOUT_PLAN.md section 12)

Replay on stored runs (replay_answer_step.py), outcome match: model (results/holdout/v5_outcome_match/outcome_match.json).
`*_new` = AMG_CANDIDATE_RULE=question, `*_old` = the stored answer (the K most confident candidates).

## `iter`, second reader (v4_dev): new rule against the first rule

## Temporal hold-out: 22 questions, 45 gold items (cut-off 2019-12-31)

| system | questions | items named | in fields | in ledger | ledger candidate | questions with a named item | gold paper retrieved | gold paper read | genes/answer | beyond old tables | confirmed by 2026 tables |
|---|---|---|---|---|---|---|---|---|---|---|---|
| iter_new | 22 | 17/45 (38%) | 17/45 (38%) | 19/45 (42%) | 18/45 (40%) | 11/22 | 21/45 (47%) | 21/45 (47%) | 6.8 | 81 | 35 (43%) |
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
| iter_new | genes beyond the old tables, confirmed share | 0.43 | 0.26 | +0.17 | [+0.05, +0.37] | 0.000 |
| iter_new | genes beyond the old tables, per question | 3.68 | 5.77 | -2.09 | [-3.00, -1.27] | 0.000 |

## `single`, second reader (v4_dev): new rule against the first rule

## Temporal hold-out: 22 questions, 45 gold items (cut-off 2019-12-31)

| system | questions | items named | in fields | in ledger | ledger candidate | questions with a named item | gold paper retrieved | gold paper read | genes/answer | beyond old tables | confirmed by 2026 tables |
|---|---|---|---|---|---|---|---|---|---|---|---|
| single_new | 22 | 9/45 (20%) | 9/45 (20%) | 9/45 (20%) | 9/45 (20%) | 8/22 | 15/45 (33%) | 10/45 (22%) | 6.5 | 76 | 19 (25%) |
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
| single_new | genes beyond the old tables, confirmed share | 0.25 | 0.17 | +0.08 | [+0.02, +0.22] | 0.000 |
| single_new | genes beyond the old tables, per question | 3.45 | 5.64 | -2.18 | [-3.36, -1.14] | 0.000 |

## `iter`, first reader (v2_dev): new rule against the first rule

## Temporal hold-out: 22 questions, 45 gold items (cut-off 2019-12-31)

| system | questions | items named | in fields | in ledger | ledger candidate | questions with a named item | gold paper retrieved | gold paper read | genes/answer | beyond old tables | confirmed by 2026 tables |
|---|---|---|---|---|---|---|---|---|---|---|---|
| iter_new | 22 | 15/45 (33%) | 15/45 (33%) | 16/45 (36%) | 15/45 (33%) | 9/22 | 20/45 (44%) | 20/45 (44%) | 5.6 | 56 | 26 (46%) |
| iter_old | 22 | 15/45 (33%) | 15/45 (33%) | 16/45 (36%) | 15/45 (33%) | 9/22 | 20/45 (44%) | 20/45 (44%) | 8.1 | 110 | 36 (33%) |

## Item recall (named), cluster bootstrap over questions, B=5000; paired difference to `iter_old`

| system | recall | 95% interval | difference to reference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|
| iter_new | 0.33 | [0.14, 0.60] | +0.00 | [+0.00, +0.00] | 1.000 |
| iter_old | 0.33 | [0.14, 0.59] | (reference) | | |

## Paired differences to `iter_old` (cluster bootstrap over questions, B=5000)

| system | measure | system | reference | difference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|---|
| iter_new | named, item recall (main measure) | 0.33 | 0.33 | +0.00 | [+0.00, +0.00] | 1.000 |
| iter_new | named, per-question recall | 0.38 | 0.38 | +0.00 | [+0.00, +0.00] | 1.000 |
| iter_new | in ledger, item recall | 0.36 | 0.36 | +0.00 | [+0.00, +0.00] | 1.000 |
| iter_new | ledger candidate, item recall | 0.33 | 0.33 | +0.00 | [+0.00, +0.00] | 1.000 |
| iter_new | gold paper retrieved | 0.44 | 0.44 | +0.00 | [+0.00, +0.00] | 1.000 |
| iter_new | genes beyond the old tables, confirmed share | 0.46 | 0.33 | +0.14 | [+0.01, +0.30] | 0.030 |
| iter_new | genes beyond the old tables, per question | 2.55 | 5.00 | -2.45 | [-3.73, -1.32] | 0.000 |

## `iter`, first reader (v2_dev): new rule against PaperQA2 on the publications of the run

## Temporal hold-out: 22 questions, 45 gold items (cut-off 2019-12-31)

| system | questions | items named | in fields | in ledger | ledger candidate | questions with a named item | gold paper retrieved | gold paper read | genes/answer | beyond old tables | confirmed by 2026 tables |
|---|---|---|---|---|---|---|---|---|---|---|---|
| iter_new | 22 | 15/45 (33%) | 15/45 (33%) | 16/45 (36%) | 15/45 (33%) | 9/22 | 20/45 (44%) | 20/45 (44%) | 5.6 | 56 | 26 (46%) |
| paperqa_eq_iter | 22 | 11/45 (24%) | 0/45 (0%) | 0/45 (0%) | 0/45 (0%) | 7/22 | 0/45 (0%) | 0/45 (0%) | 3.2 | 27 | 24 (89%) |
| paperqa_ret_iter | 22 | 11/45 (24%) | 0/45 (0%) | 0/45 (0%) | 0/45 (0%) | 7/22 | 0/45 (0%) | 0/45 (0%) | 3.3 | 26 | 16 (62%) |

## Item recall (named), cluster bootstrap over questions, B=5000; paired difference to `iter_new`

| system | recall | 95% interval | difference to reference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|
| iter_new | 0.33 | [0.14, 0.60] | (reference) | | |
| paperqa_eq_iter | 0.24 | [0.08, 0.48] | -0.09 | [-0.23, +0.00] | 0.080 |
| paperqa_ret_iter | 0.24 | [0.08, 0.47] | -0.09 | [-0.26, +0.03] | 0.215 |

## Paired differences to `iter_new` (cluster bootstrap over questions, B=5000)

| system | measure | system | reference | difference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|---|
| paperqa_eq_iter | named, item recall (main measure) | 0.24 | 0.33 | -0.09 | [-0.23, +0.00] | 0.076 |
| paperqa_eq_iter | named, per-question recall | 0.28 | 0.38 | -0.09 | [-0.20, +0.00] | 0.076 |
| paperqa_eq_iter | in ledger, item recall | 0.00 | 0.36 | -0.36 | [-0.63, -0.15] | 0.000 |
| paperqa_eq_iter | ledger candidate, item recall | 0.00 | 0.33 | -0.33 | [-0.60, -0.14] | 0.000 |
| paperqa_eq_iter | gold paper retrieved | 0.00 | 0.44 | -0.44 | [-0.76, -0.21] | 0.000 |
| paperqa_eq_iter | genes beyond the old tables, confirmed share | 0.89 | 0.46 | +0.42 | [+0.28, +0.59] | 0.000 |
| paperqa_eq_iter | genes beyond the old tables, per question | 1.23 | 2.55 | -1.32 | [-2.36, -0.32] | 0.010 |
| paperqa_ret_iter | named, item recall (main measure) | 0.24 | 0.33 | -0.09 | [-0.26, +0.03] | 0.236 |
| paperqa_ret_iter | named, per-question recall | 0.31 | 0.38 | -0.07 | [-0.23, +0.09] | 0.480 |
| paperqa_ret_iter | in ledger, item recall | 0.00 | 0.36 | -0.36 | [-0.63, -0.16] | 0.000 |
| paperqa_ret_iter | ledger candidate, item recall | 0.00 | 0.33 | -0.33 | [-0.61, -0.14] | 0.000 |
| paperqa_ret_iter | gold paper retrieved | 0.00 | 0.44 | -0.44 | [-0.75, -0.21] | 0.000 |
| paperqa_ret_iter | genes beyond the old tables, confirmed share | 0.62 | 0.46 | +0.15 | [-0.06, +0.34] | 0.158 |
| paperqa_ret_iter | genes beyond the old tables, per question | 1.18 | 2.55 | -1.36 | [-2.45, -0.55] | 0.000 |

## `single`, first reader (v2_dev): new rule against the first rule

## Temporal hold-out: 22 questions, 45 gold items (cut-off 2019-12-31)

| system | questions | items named | in fields | in ledger | ledger candidate | questions with a named item | gold paper retrieved | gold paper read | genes/answer | beyond old tables | confirmed by 2026 tables |
|---|---|---|---|---|---|---|---|---|---|---|---|
| single_new | 22 | 10/45 (22%) | 10/45 (22%) | 13/45 (29%) | 12/45 (27%) | 8/22 | 19/45 (42%) | 16/45 (36%) | 6.5 | 72 | 30 (42%) |
| single_old | 22 | 10/45 (22%) | 10/45 (22%) | 13/45 (29%) | 12/45 (27%) | 9/22 | 19/45 (42%) | 16/45 (36%) | 8.2 | 111 | 36 (32%) |

## Item recall (named), cluster bootstrap over questions, B=5000; paired difference to `single_old`

| system | recall | 95% interval | difference to reference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|
| single_new | 0.22 | [0.08, 0.45] | +0.00 | [-0.06, +0.07] | 1.000 |
| single_old | 0.22 | [0.09, 0.42] | (reference) | | |

## Paired differences to `single_old` (cluster bootstrap over questions, B=5000)

| system | measure | system | reference | difference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|---|
| single_new | named, item recall (main measure) | 0.22 | 0.22 | +0.00 | [-0.06, +0.07] | 1.000 |
| single_new | named, per-question recall | 0.33 | 0.33 | +0.01 | [-0.05, +0.07] | 0.926 |
| single_new | in ledger, item recall | 0.29 | 0.29 | +0.00 | [+0.00, +0.00] | 1.000 |
| single_new | ledger candidate, item recall | 0.27 | 0.27 | +0.00 | [+0.00, +0.00] | 1.000 |
| single_new | gold paper retrieved | 0.42 | 0.42 | +0.00 | [+0.00, +0.00] | 1.000 |
| single_new | genes beyond the old tables, confirmed share | 0.42 | 0.32 | +0.09 | [-0.08, +0.28] | 0.274 |
| single_new | genes beyond the old tables, per question | 3.27 | 5.05 | -1.77 | [-2.95, -0.77] | 0.000 |

## `single`, first reader (v2_dev): new rule against PaperQA2 on the publications of the run

## Temporal hold-out: 22 questions, 45 gold items (cut-off 2019-12-31)

| system | questions | items named | in fields | in ledger | ledger candidate | questions with a named item | gold paper retrieved | gold paper read | genes/answer | beyond old tables | confirmed by 2026 tables |
|---|---|---|---|---|---|---|---|---|---|---|---|
| single_new | 22 | 10/45 (22%) | 10/45 (22%) | 13/45 (29%) | 12/45 (27%) | 8/22 | 19/45 (42%) | 16/45 (36%) | 6.5 | 72 | 30 (42%) |
| paperqa_eq_single | 22 | 6/45 (13%) | 0/45 (0%) | 0/45 (0%) | 0/45 (0%) | 6/22 | 0/45 (0%) | 0/45 (0%) | 3.3 | 36 | 23 (64%) |
| paperqa_ret_single | 22 | 7/45 (16%) | 0/45 (0%) | 0/45 (0%) | 0/45 (0%) | 6/22 | 0/45 (0%) | 0/45 (0%) | 3.5 | 40 | 24 (60%) |

## Item recall (named), cluster bootstrap over questions, B=5000; paired difference to `single_new`

| system | recall | 95% interval | difference to reference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|
| single_new | 0.22 | [0.08, 0.45] | (reference) | | |
| paperqa_eq_single | 0.13 | [0.04, 0.29] | -0.09 | [-0.25, +0.00] | 0.246 |
| paperqa_ret_single | 0.16 | [0.04, 0.33] | -0.07 | [-0.24, +0.06] | 0.434 |

## Paired differences to `single_new` (cluster bootstrap over questions, B=5000)

| system | measure | system | reference | difference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|---|
| paperqa_eq_single | named, item recall (main measure) | 0.13 | 0.22 | -0.09 | [-0.25, +0.00] | 0.236 |
| paperqa_eq_single | named, per-question recall | 0.24 | 0.33 | -0.09 | [-0.23, +0.00] | 0.236 |
| paperqa_eq_single | in ledger, item recall | 0.00 | 0.29 | -0.29 | [-0.54, -0.13] | 0.000 |
| paperqa_eq_single | ledger candidate, item recall | 0.00 | 0.27 | -0.27 | [-0.52, -0.11] | 0.000 |
| paperqa_eq_single | gold paper retrieved | 0.00 | 0.42 | -0.42 | [-0.76, -0.20] | 0.000 |
| paperqa_eq_single | genes beyond the old tables, confirmed share | 0.64 | 0.42 | +0.22 | [+0.01, +0.38] | 0.040 |
| paperqa_eq_single | genes beyond the old tables, per question | 1.64 | 3.27 | -1.64 | [-3.00, -0.50] | 0.004 |
| paperqa_ret_single | named, item recall (main measure) | 0.16 | 0.22 | -0.07 | [-0.26, +0.07] | 0.448 |
| paperqa_ret_single | named, per-question recall | 0.26 | 0.33 | -0.08 | [-0.27, +0.11] | 0.467 |
| paperqa_ret_single | in ledger, item recall | 0.00 | 0.29 | -0.29 | [-0.53, -0.13] | 0.000 |
| paperqa_ret_single | ledger candidate, item recall | 0.00 | 0.27 | -0.27 | [-0.51, -0.11] | 0.000 |
| paperqa_ret_single | gold paper retrieved | 0.00 | 0.42 | -0.42 | [-0.74, -0.20] | 0.000 |
| paperqa_ret_single | genes beyond the old tables, confirmed share | 0.60 | 0.42 | +0.18 | [-0.15, +0.44] | 0.305 |
| paperqa_ret_single | genes beyond the old tables, per question | 1.82 | 3.27 | -1.45 | [-3.05, +0.00] | 0.058 |
