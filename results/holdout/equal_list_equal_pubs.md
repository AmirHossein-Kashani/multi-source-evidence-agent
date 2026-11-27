# Equal list length against PaperQA2 at equal publications

Extra view, added on 2026-11-21 after R4 (docs/HOLDOUT_PLAN.md 10.1) and the 10.3 scores were seen; no rule.
Our list for a question = as many of the most confident new ledger genes as PaperQA2 names beyond the old tables,
where PaperQA2 answered from the publications of the same run (eq = digested, ret = retrieved).

## test slice: `single` against `paperqa_eq_single`

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 45 | 39 (87%) | 33/68 | (reference) | | | | | |
| single | 45 | 24 (53%) | 18/68 | -0.33 | [-0.54, -0.19] | 0.000 | -0.22 | [-0.39, -0.06] | 0.002 |

## test slice: `single` against `paperqa_ret_single`

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 56 | 41 (73%) | 37/68 | (reference) | | | | | |
| single | 56 | 25 (45%) | 19/68 | -0.29 | [-0.53, -0.11] | 0.003 | -0.26 | [-0.42, -0.13] | 0.000 |

## test slice: `iter` against `paperqa_eq_iter`

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 51 | 27 (53%) | 22/68 | (reference) | | | | | |
| iter | 51 | 18 (35%) | 11/68 | -0.18 | [-0.38, -0.03] | 0.020 | -0.16 | [-0.36, -0.01] | 0.049 |

## test slice: `iter` against `paperqa_ret_iter`

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 45 | 25 (56%) | 22/68 | (reference) | | | | | |
| iter | 45 | 16 (36%) | 9/68 | -0.20 | [-0.42, -0.04] | 0.021 | -0.19 | [-0.38, -0.04] | 0.010 |

## dev slice: `single` against `paperqa_eq_single`

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 36 | 23 (64%) | 6/45 | (reference) | | | | | |
| single | 36 | 13 (36%) | 5/45 | -0.28 | [-0.50, +0.00] | 0.077 | -0.02 | [-0.12, +0.05] | 0.775 |

## dev slice: `single` against `paperqa_ret_single`

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 40 | 24 (60%) | 7/45 | (reference) | | | | | |
| single | 40 | 12 (30%) | 4/45 | -0.30 | [-0.53, -0.02] | 0.046 | -0.07 | [-0.21, +0.04] | 0.331 |

## dev slice: `iter` against `paperqa_eq_iter`

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 27 | 24 (89%) | 11/45 | (reference) | | | | | |
| iter | 27 | 13 (48%) | 5/45 | -0.41 | [-0.76, -0.17] | 0.000 | -0.13 | [-0.31, -0.02] | 0.025 |

## dev slice: `iter` against `paperqa_ret_iter`

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 26 | 16 (62%) | 11/45 | (reference) | | | | | |
| iter | 26 | 8 (31%) | 4/45 | -0.31 | [-0.60, -0.09] | 0.006 | -0.16 | [-0.34, -0.04] | 0.006 |
