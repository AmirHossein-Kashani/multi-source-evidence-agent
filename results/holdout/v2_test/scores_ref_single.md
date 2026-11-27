## Temporal hold-out: 33 questions, 68 gold items (cut-off 2022-12-31)

| system | questions | items named | in fields | in ledger | ledger candidate | questions with a named item | gold paper retrieved | gold paper read | genes/answer | beyond old tables | confirmed by 2026 tables |
|---|---|---|---|---|---|---|---|---|---|---|---|
| single | 33 | 28/68 (41%) | 28/68 (41%) | 33/68 (49%) | 31/68 (46%) | 13/33 | 40/68 (59%) | 37/68 (54%) | 7.9 | 142 | 41 (29%) |
| paperqa | 33 | 19/68 (28%) | 0/68 (0%) | 0/68 (0%) | 0/68 (0%) | 12/33 | 0/68 (0%) | 0/68 (0%) | 2.8 | 38 | 22 (58%) |
| iter | 33 | 17/68 (25%) | 17/68 (25%) | 21/68 (31%) | 18/68 (26%) | 11/33 | 24/68 (35%) | 22/68 (32%) | 6.4 | 100 | 32 (32%) |
| iter_nodate | 33 | 18/68 (26%) | 18/68 (26%) | 23/68 (34%) | 19/68 (28%) | 11/33 | 22/68 (32%) | 22/68 (32%) | 6.4 | 91 | 33 (36%) |
| plainrag | 33 | 3/68 (4%) | 3/68 (4%) | 0/68 (0%) | 0/68 (0%) | 2/33 | 21/68 (31%) | 0/68 (0%) | 3.7 | 19 | 6 (32%) |

## Item recall (named), cluster bootstrap over questions, B=5000; paired difference to `single`

| system | recall | 95% interval | difference to reference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|
| single | 0.41 | [0.20, 0.58] | (reference) | | |
| paperqa | 0.28 | [0.14, 0.47] | -0.13 | [-0.39, +0.20] | 0.490 |
| iter | 0.25 | [0.11, 0.44] | -0.16 | [-0.39, +0.05] | 0.305 |
| iter_nodate | 0.26 | [0.12, 0.46] | -0.15 | [-0.38, +0.12] | 0.397 |
| plainrag | 0.04 | [0.00, 0.13] | -0.37 | [-0.54, -0.15] | 0.000 |

## Paired differences to `single` (cluster bootstrap over questions, B=5000)

| system | measure | system | reference | difference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|---|
| paperqa | named, item recall (main measure) | 0.28 | 0.41 | -0.13 | [-0.39, +0.20] | 0.475 |
| paperqa | named, per-question recall | 0.27 | 0.33 | -0.06 | [-0.23, +0.11] | 0.511 |
| paperqa | in ledger, item recall | 0.00 | 0.49 | -0.49 | [-0.68, -0.25] | 0.000 |
| paperqa | ledger candidate, item recall | 0.00 | 0.46 | -0.46 | [-0.66, -0.21] | 0.000 |
| paperqa | gold paper retrieved | 0.00 | 0.59 | -0.59 | [-0.78, -0.33] | 0.000 |
| iter | named, item recall (main measure) | 0.25 | 0.41 | -0.16 | [-0.38, +0.05] | 0.314 |
| iter | named, per-question recall | 0.27 | 0.33 | -0.06 | [-0.20, +0.09] | 0.452 |
| iter | in ledger, item recall | 0.31 | 0.49 | -0.18 | [-0.45, +0.08] | 0.412 |
| iter | ledger candidate, item recall | 0.26 | 0.46 | -0.19 | [-0.45, +0.05] | 0.314 |
| iter | gold paper retrieved | 0.35 | 0.59 | -0.24 | [-0.51, +0.02] | 0.120 |
| iter_nodate | named, item recall (main measure) | 0.26 | 0.41 | -0.15 | [-0.39, +0.12] | 0.382 |
| iter_nodate | named, per-question recall | 0.29 | 0.33 | -0.04 | [-0.21, +0.14] | 0.657 |
| iter_nodate | in ledger, item recall | 0.34 | 0.49 | -0.15 | [-0.43, +0.16] | 0.508 |
| iter_nodate | ledger candidate, item recall | 0.28 | 0.46 | -0.18 | [-0.45, +0.12] | 0.371 |
| iter_nodate | gold paper retrieved | 0.32 | 0.59 | -0.26 | [-0.54, +0.00] | 0.064 |
| plainrag | named, item recall (main measure) | 0.04 | 0.41 | -0.37 | [-0.54, -0.16] | 0.000 |
| plainrag | named, per-question recall | 0.06 | 0.33 | -0.27 | [-0.41, -0.14] | 0.000 |
| plainrag | in ledger, item recall | 0.00 | 0.49 | -0.49 | [-0.68, -0.25] | 0.000 |
| plainrag | ledger candidate, item recall | 0.00 | 0.46 | -0.46 | [-0.66, -0.21] | 0.000 |
| plainrag | gold paper retrieved | 0.31 | 0.59 | -0.28 | [-0.55, +0.02] | 0.103 |
