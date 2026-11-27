# Equal list length against PaperQA2 at equal publications, second reading step (test slice)

The view of `results/holdout/equal_list_equal_pubs.md` for the runs of `v4_test` (docs/HOLDOUT_PLAN.md 11.12; descriptive, no rule).
Our list for a question = as many of the most confident new ledger genes as PaperQA2 names beyond the old tables,
where PaperQA2 answered from the publications of the same run (eq = digested, ret = retrieved).

## `single` against `paperqa_eq_single`

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 33 | 23 (70%) | 19/68 | (reference) | | | | | |
| single | 33 | 8 (24%) | 5/68 | -0.45 | [-0.70, -0.19] | 0.000 | -0.21 | [-0.37, -0.08] | 0.000 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `single` against `paperqa_ret_single`

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 43 | 21 (49%) | 14/68 | (reference) | | | | | |
| single | 43 | 6 (14%) | 3/68 | -0.35 | [-0.57, -0.15] | 0.000 | -0.16 | [-0.30, -0.07] | 0.000 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `iter` against `paperqa_eq_iter`

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 30 | 18 (60%) | 14/68 | (reference) | | | | | |
| iter | 30 | 8 (27%) | 3/68 | -0.33 | [-0.57, -0.14] | 0.000 | -0.16 | [-0.29, -0.07] | 0.000 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `iter` against `paperqa_ret_iter`

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 46 | 26 (57%) | 21/68 | (reference) | | | | | |
| iter | 46 | 13 (28%) | 7/68 | -0.28 | [-0.47, -0.14] | 0.000 | -0.21 | [-0.35, -0.10] | 0.000 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.
