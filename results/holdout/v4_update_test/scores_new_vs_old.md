# Second reading step against the first one on the update questions (rule E2 of plan 11.4)

## `iter` (new) against `iter_old`

## Update questions: 46 questions, 76 negative items, 52 later positive items (slices: test 29, dev 17)

### Negative items (the later publication reports no association)

| system | slice | questions | items | retrieved | read | reading: gene refuted | reading: gene supported | U1: on the refuting side of the ledger | on the supporting side | refuting side only | both sides | supporting side only | questions with a U1 item | per-question recall (U1) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| iter | all | 46 | 76 | 39/76 (51%) | 37/76 (49%) | 11/76 (14%) | 6/76 (8%) | 11/76 (14%) | 6/76 (8%) | 11/76 (14%) | 0/76 (0%) | 6/76 (8%) | 9/46 | 0.16 |
| iter | test | 29 | 41 | 17/41 (41%) | 16/41 (39%) | 8/41 (20%) | 3/41 (7%) | 8/41 (20%) | 3/41 (7%) | 8/41 (20%) | 0/41 (0%) | 3/41 (7%) | 6/29 | 0.18 |
| iter | dev | 17 | 35 | 22/35 (63%) | 21/35 (60%) | 3/35 (9%) | 3/35 (9%) | 3/35 (9%) | 3/35 (9%) | 3/35 (9%) | 0/35 (0%) | 3/35 (9%) | 3/17 | 0.11 |
| iter_old | all | 46 | 76 | 38/76 (50%) | 36/76 (47%) | 14/76 (18%) | 9/76 (12%) | 13/76 (17%) | 9/76 (12%) | 8/76 (11%) | 5/76 (7%) | 4/76 (5%) | 10/46 | 0.19 |
| iter_old | test | 29 | 41 | 17/41 (41%) | 15/41 (37%) | 9/41 (22%) | 4/41 (10%) | 8/41 (20%) | 4/41 (10%) | 5/41 (12%) | 3/41 (7%) | 1/41 (2%) | 5/29 | 0.17 |
| iter_old | dev | 17 | 35 | 21/35 (60%) | 21/35 (60%) | 5/35 (14%) | 5/35 (14%) | 5/35 (14%) | 5/35 (14%) | 3/35 (9%) | 2/35 (6%) | 3/35 (9%) | 5/17 | 0.23 |

### Later positive items in the same questions (the later publication reports an association)

| system | slice | items | retrieved | read | on the supporting side (correct) | on the refuting side (false refutation) |
|---|---|---|---|---|---|---|
| iter | all | 52 | 17/52 (33%) | 17/52 (33%) | 14/52 (27%) | 1/52 (2%) |
| iter | test | 37 | 12/37 (32%) | 12/37 (32%) | 10/37 (27%) | 1/37 (3%) |
| iter | dev | 15 | 5/15 (33%) | 5/15 (33%) | 4/15 (27%) | 0/15 (0%) |
| iter_old | all | 52 | 21/52 (40%) | 20/52 (38%) | 16/52 (31%) | 4/52 (8%) |
| iter_old | test | 37 | 16/37 (43%) | 16/37 (43%) | 12/37 (32%) | 4/37 (11%) |
| iter_old | dev | 15 | 5/15 (33%) | 4/15 (27%) | 4/15 (27%) | 0/15 (0%) |

### Subset: pairs whose first negative evidence is later than the cut-off (14 items; their label in the old table was set back to "associated")

| system | retrieved | read | U1 | the gene's ledger group is marked disputed |
|---|---|---|---|---|
| iter | 12/14 | 12/14 | 4/14 | 6/14 |
| iter_old | 9/14 | 8/14 | 3/14 | 4/14 |

### Paired differences `iter` minus `iter_old` (cluster bootstrap over questions, B=5000)

| slice | measure | iter | iter_old | difference | 95% interval | p |
|---|---|---|---|---|---|---|
| all | U1, item recall (main measure) | 0.14 | 0.17 | -0.03 | [-0.13, +0.06] | 0.689 |
| all | retrieved, item recall | 0.51 | 0.50 | +0.01 | [-0.12, +0.15] | 0.992 |
| all | read, item recall | 0.49 | 0.47 | +0.01 | [-0.12, +0.15] | 0.983 |
| all | reading: gene refuted, item recall | 0.14 | 0.18 | -0.04 | [-0.14, +0.04] | 0.456 |
| all | refuting side only, item share | 0.14 | 0.11 | +0.04 | [-0.02, +0.11] | 0.252 |
| all | both sides, item share | 0.00 | 0.07 | -0.07 | [-0.15, -0.01] | 0.030 |
| all | supporting side only, item share | 0.08 | 0.05 | +0.03 | [-0.05, +0.11] | 0.579 |
| all | U1, per-question recall | 0.16 | 0.19 | -0.04 | [-0.16, +0.09] | 0.608 |
| test | U1, item recall (main measure) | 0.20 | 0.20 | +0.00 | [-0.16, +0.15] | 1.000 |
| test | retrieved, item recall | 0.41 | 0.41 | +0.00 | [-0.22, +0.23] | 1.000 |
| test | read, item recall | 0.39 | 0.37 | +0.02 | [-0.21, +0.25] | 0.974 |
| test | reading: gene refuted, item recall | 0.20 | 0.22 | -0.02 | [-0.18, +0.11] | 0.902 |
| test | refuting side only, item share | 0.20 | 0.12 | +0.07 | [-0.03, +0.18] | 0.248 |
| test | both sides, item share | 0.00 | 0.07 | -0.07 | [-0.20, +0.00] | 0.248 |
| test | supporting side only, item share | 0.07 | 0.02 | +0.05 | [+0.00, +0.13] | 0.243 |
| test | U1, per-question recall | 0.18 | 0.17 | +0.01 | [-0.16, +0.17] | 0.954 |
| dev | U1, item recall (main measure) | 0.09 | 0.14 | -0.06 | [-0.21, +0.00] | 0.244 |
| dev | retrieved, item recall | 0.63 | 0.60 | +0.03 | [+0.00, +0.14] | 0.717 |
| dev | read, item recall | 0.60 | 0.60 | +0.00 | [-0.10, +0.11] | 1.000 |
| dev | reading: gene refuted, item recall | 0.09 | 0.14 | -0.06 | [-0.21, +0.00] | 0.244 |
| dev | refuting side only, item share | 0.09 | 0.09 | +0.00 | [+0.00, +0.00] | 1.000 |
| dev | both sides, item share | 0.00 | 0.06 | -0.06 | [-0.21, +0.00] | 0.244 |
| dev | supporting side only, item share | 0.09 | 0.09 | +0.00 | [-0.17, +0.18] | 1.000 |
| dev | U1, per-question recall | 0.11 | 0.23 | -0.12 | [-0.29, +0.00] | 0.244 |

## `single` (new) against `single_old`

## Update questions: 46 questions, 76 negative items, 52 later positive items (slices: test 29, dev 17)

### Negative items (the later publication reports no association)

| system | slice | questions | items | retrieved | read | reading: gene refuted | reading: gene supported | U1: on the refuting side of the ledger | on the supporting side | refuting side only | both sides | supporting side only | questions with a U1 item | per-question recall (U1) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| single | all | 46 | 76 | 42/76 (55%) | 40/76 (53%) | 10/76 (13%) | 9/76 (12%) | 10/76 (13%) | 9/76 (12%) | 10/76 (13%) | 0/76 (0%) | 9/76 (12%) | 8/46 | 0.13 |
| single | test | 29 | 41 | 18/41 (44%) | 17/41 (41%) | 6/41 (15%) | 5/41 (12%) | 6/41 (15%) | 5/41 (12%) | 6/41 (15%) | 0/41 (0%) | 5/41 (12%) | 4/29 | 0.11 |
| single | dev | 17 | 35 | 24/35 (69%) | 23/35 (66%) | 4/35 (11%) | 4/35 (11%) | 4/35 (11%) | 4/35 (11%) | 4/35 (11%) | 0/35 (0%) | 4/35 (11%) | 4/17 | 0.17 |
| single_old | all | 46 | 76 | 40/76 (53%) | 25/76 (33%) | 15/76 (20%) | 10/76 (13%) | 14/76 (18%) | 10/76 (13%) | 8/76 (11%) | 6/76 (8%) | 4/76 (5%) | 11/46 | 0.18 |
| single_old | test | 29 | 41 | 17/41 (41%) | 16/41 (39%) | 9/41 (22%) | 4/41 (10%) | 8/41 (20%) | 4/41 (10%) | 5/41 (12%) | 3/41 (7%) | 1/41 (2%) | 6/29 | 0.13 |
| single_old | dev | 17 | 35 | 23/35 (66%) | 9/35 (26%) | 6/35 (17%) | 6/35 (17%) | 6/35 (17%) | 6/35 (17%) | 3/35 (9%) | 3/35 (9%) | 3/35 (9%) | 5/17 | 0.25 |

### Later positive items in the same questions (the later publication reports an association)

| system | slice | items | retrieved | read | on the supporting side (correct) | on the refuting side (false refutation) |
|---|---|---|---|---|---|---|
| single | all | 52 | 21/52 (40%) | 19/52 (37%) | 16/52 (31%) | 1/52 (2%) |
| single | test | 37 | 13/37 (35%) | 13/37 (35%) | 11/37 (30%) | 1/37 (3%) |
| single | dev | 15 | 8/15 (53%) | 6/15 (40%) | 5/15 (33%) | 0/15 (0%) |
| single_old | all | 52 | 25/52 (48%) | 20/52 (38%) | 18/52 (35%) | 6/52 (12%) |
| single_old | test | 37 | 19/37 (51%) | 16/37 (43%) | 14/37 (38%) | 5/37 (14%) |
| single_old | dev | 15 | 6/15 (40%) | 4/15 (27%) | 4/15 (27%) | 1/15 (7%) |

### Subset: pairs whose first negative evidence is later than the cut-off (14 items; their label in the old table was set back to "associated")

| system | retrieved | read | U1 | the gene's ledger group is marked disputed |
|---|---|---|---|---|
| single | 12/14 | 12/14 | 4/14 | 7/14 |
| single_old | 12/14 | 9/14 | 5/14 | 8/14 |

### Paired differences `single` minus `single_old` (cluster bootstrap over questions, B=5000)

| slice | measure | single | single_old | difference | 95% interval | p |
|---|---|---|---|---|---|---|
| all | U1, item recall (main measure) | 0.13 | 0.18 | -0.05 | [-0.16, +0.05] | 0.379 |
| all | retrieved, item recall | 0.55 | 0.53 | +0.03 | [-0.04, +0.10] | 0.534 |
| all | read, item recall | 0.53 | 0.33 | +0.20 | [-0.03, +0.46] | 0.299 |
| all | reading: gene refuted, item recall | 0.13 | 0.20 | -0.07 | [-0.18, +0.03] | 0.222 |
| all | refuting side only, item share | 0.13 | 0.11 | +0.03 | [-0.05, +0.11] | 0.560 |
| all | both sides, item share | 0.00 | 0.08 | -0.08 | [-0.17, -0.02] | 0.008 |
| all | supporting side only, item share | 0.12 | 0.05 | +0.07 | [-0.03, +0.17] | 0.193 |
| all | U1, per-question recall | 0.13 | 0.18 | -0.04 | [-0.16, +0.07] | 0.489 |
| test | U1, item recall (main measure) | 0.15 | 0.20 | -0.05 | [-0.21, +0.11] | 0.714 |
| test | retrieved, item recall | 0.44 | 0.41 | +0.02 | [-0.08, +0.14] | 0.845 |
| test | read, item recall | 0.41 | 0.39 | +0.02 | [-0.06, +0.12] | 0.779 |
| test | reading: gene refuted, item recall | 0.15 | 0.22 | -0.07 | [-0.22, +0.08] | 0.475 |
| test | refuting side only, item share | 0.15 | 0.12 | +0.02 | [-0.10, +0.15] | 0.802 |
| test | both sides, item share | 0.00 | 0.07 | -0.07 | [-0.20, +0.00] | 0.271 |
| test | supporting side only, item share | 0.12 | 0.02 | +0.10 | [+0.00, +0.23] | 0.085 |
| test | U1, per-question recall | 0.11 | 0.13 | -0.02 | [-0.16, +0.12] | 0.913 |
| dev | U1, item recall (main measure) | 0.11 | 0.17 | -0.06 | [-0.24, +0.06] | 0.442 |
| dev | retrieved, item recall | 0.69 | 0.66 | +0.03 | [+0.00, +0.14] | 0.724 |
| dev | read, item recall | 0.66 | 0.26 | +0.40 | [-0.10, +0.71] | 0.441 |
| dev | reading: gene refuted, item recall | 0.11 | 0.17 | -0.06 | [-0.24, +0.06] | 0.442 |
| dev | refuting side only, item share | 0.11 | 0.09 | +0.03 | [+0.00, +0.14] | 0.724 |
| dev | both sides, item share | 0.00 | 0.09 | -0.09 | [-0.27, +0.00] | 0.077 |
| dev | supporting side only, item share | 0.11 | 0.09 | +0.03 | [-0.17, +0.19] | 0.815 |
| dev | U1, per-question recall | 0.17 | 0.25 | -0.09 | [-0.29, +0.12] | 0.487 |
