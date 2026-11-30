## Temporal hold-out: 22 questions, 45 gold items (cut-off 2019-12-31)

| system | questions | items named | in fields | in ledger | ledger candidate | questions with a named item | gold paper retrieved | gold paper read | genes/answer | beyond old tables | confirmed by 2026 tables |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ours | 22 | 21/45 (47%) | 21/45 (47%) | 27/45 (60%) | 22/45 (49%) | 13/22 | 27/45 (60%) | 26/45 (58%) | 6.7 | 84 | 65 (77%) |
| tiered | 22 | 21/45 (47%) | 21/45 (47%) | 27/45 (60%) | 22/45 (49%) | 13/22 | 27/45 (60%) | 26/45 (58%) | 6.7 | 84 | 65 (77%) |
| agree | 22 | 14/45 (31%) | 13/45 (29%) | 27/45 (60%) | 22/45 (49%) | 10/22 | 27/45 (60%) | 26/45 (58%) | 5.1 | 48 | 39 (81%) |
| paperqa_eq_disc | 22 | 10/45 (22%) | 0/45 (0%) | 0/45 (0%) | 0/45 (0%) | 9/22 | 0/45 (0%) | 0/45 (0%) | 3.4 | 40 | 30 (75%) |
| paperqa_eq_disc_date | 22 | 12/45 (27%) | 0/45 (0%) | 0/45 (0%) | 0/45 (0%) | 8/22 | 0/45 (0%) | 0/45 (0%) | 3.1 | 35 | 30 (86%) |
| paperqa_ret_disc | 22 | 10/45 (22%) | 0/45 (0%) | 0/45 (0%) | 0/45 (0%) | 8/22 | 0/45 (0%) | 0/45 (0%) | 3.0 | 29 | 18 (62%) |

## Item recall (named), cluster bootstrap over questions, B=5000; paired difference to `agree`

| system | recall | 95% interval | difference to reference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|
| ours | 0.47 | [0.23, 0.77] | +0.16 | [+0.04, +0.32] | 0.006 |
| tiered | 0.47 | [0.24, 0.77] | +0.16 | [+0.04, +0.33] | 0.004 |
| agree | 0.31 | [0.14, 0.55] | (reference) | | |
| paperqa_eq_disc | 0.22 | [0.10, 0.43] | -0.09 | [-0.22, +0.00] | 0.246 |
| paperqa_eq_disc_date | 0.27 | [0.11, 0.49] | -0.04 | [-0.14, +0.00] | 0.243 |
| paperqa_ret_disc | 0.22 | [0.09, 0.42] | -0.09 | [-0.21, +0.00] | 0.086 |

## Paired differences to `agree` (cluster bootstrap over questions, B=5000)

| system | measure | system | reference | difference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|---|
| ours | named, item recall (main measure) | 0.47 | 0.31 | +0.16 | [+0.04, +0.33] | 0.007 |
| ours | named, per-question recall | 0.55 | 0.41 | +0.14 | [+0.03, +0.27] | 0.007 |
| ours | in ledger, item recall | 0.60 | 0.60 | +0.00 | [+0.00, +0.00] | 1.000 |
| ours | ledger candidate, item recall | 0.49 | 0.49 | +0.00 | [+0.00, +0.00] | 1.000 |
| ours | gold paper retrieved | 0.60 | 0.60 | +0.00 | [+0.00, +0.00] | 1.000 |
| ours | genes beyond the old tables, confirmed share | 0.77 | 0.81 | -0.04 | [-0.13, +0.05] | 0.352 |
| ours | genes beyond the old tables, per question | 3.82 | 2.18 | +1.64 | [+0.91, +2.64] | 0.000 |
| tiered | named, item recall (main measure) | 0.47 | 0.31 | +0.16 | [+0.04, +0.33] | 0.007 |
| tiered | named, per-question recall | 0.55 | 0.41 | +0.14 | [+0.03, +0.28] | 0.007 |
| tiered | in ledger, item recall | 0.60 | 0.60 | +0.00 | [+0.00, +0.00] | 1.000 |
| tiered | ledger candidate, item recall | 0.49 | 0.49 | +0.00 | [+0.00, +0.00] | 1.000 |
| tiered | gold paper retrieved | 0.60 | 0.60 | +0.00 | [+0.00, +0.00] | 1.000 |
| tiered | genes beyond the old tables, confirmed share | 0.77 | 0.81 | -0.04 | [-0.13, +0.05] | 0.344 |
| tiered | genes beyond the old tables, per question | 3.82 | 2.18 | +1.64 | [+0.86, +2.68] | 0.000 |
| paperqa_eq_disc | named, item recall (main measure) | 0.22 | 0.31 | -0.09 | [-0.22, +0.00] | 0.246 |
| paperqa_eq_disc | named, per-question recall | 0.36 | 0.41 | -0.05 | [-0.14, +0.00] | 0.246 |
| paperqa_eq_disc | in ledger, item recall | 0.00 | 0.60 | -0.60 | [-0.86, -0.36] | 0.000 |
| paperqa_eq_disc | ledger candidate, item recall | 0.00 | 0.49 | -0.49 | [-0.79, -0.25] | 0.000 |
| paperqa_eq_disc | gold paper retrieved | 0.00 | 0.60 | -0.60 | [-0.90, -0.33] | 0.000 |
| paperqa_eq_disc | genes beyond the old tables, confirmed share | 0.75 | 0.81 | -0.06 | [-0.28, +0.13] | 0.666 |
| paperqa_eq_disc | genes beyond the old tables, per question | 1.82 | 2.18 | -0.36 | [-1.09, +0.41] | 0.334 |
| paperqa_eq_disc_date | named, item recall (main measure) | 0.27 | 0.31 | -0.04 | [-0.13, +0.00] | 0.247 |
| paperqa_eq_disc_date | named, per-question recall | 0.32 | 0.41 | -0.09 | [-0.23, +0.00] | 0.247 |
| paperqa_eq_disc_date | in ledger, item recall | 0.00 | 0.60 | -0.60 | [-0.86, -0.37] | 0.000 |
| paperqa_eq_disc_date | ledger candidate, item recall | 0.00 | 0.49 | -0.49 | [-0.79, -0.24] | 0.000 |
| paperqa_eq_disc_date | gold paper retrieved | 0.00 | 0.60 | -0.60 | [-0.91, -0.32] | 0.000 |
| paperqa_eq_disc_date | genes beyond the old tables, confirmed share | 0.86 | 0.81 | +0.04 | [-0.23, +0.20] | 0.686 |
| paperqa_eq_disc_date | genes beyond the old tables, per question | 1.59 | 2.18 | -0.59 | [-1.09, -0.14] | 0.012 |
| paperqa_ret_disc | named, item recall (main measure) | 0.22 | 0.31 | -0.09 | [-0.21, +0.00] | 0.072 |
| paperqa_ret_disc | named, per-question recall | 0.33 | 0.41 | -0.09 | [-0.21, +0.00] | 0.072 |
| paperqa_ret_disc | in ledger, item recall | 0.00 | 0.60 | -0.60 | [-0.86, -0.36] | 0.000 |
| paperqa_ret_disc | ledger candidate, item recall | 0.00 | 0.49 | -0.49 | [-0.80, -0.25] | 0.000 |
| paperqa_ret_disc | gold paper retrieved | 0.00 | 0.60 | -0.60 | [-0.90, -0.32] | 0.000 |
| paperqa_ret_disc | genes beyond the old tables, confirmed share | 0.62 | 0.81 | -0.19 | [-0.36, +0.10] | 0.201 |
| paperqa_ret_disc | genes beyond the old tables, per question | 1.32 | 2.18 | -0.86 | [-2.68, +0.41] | 0.310 |
