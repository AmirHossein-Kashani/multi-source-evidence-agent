# Equal list length against PaperQA2 with a balanced reading budget: results/holdout/v9_wide_2016 (docs/EXPERIMENT_LOG.md step 12)

## `disc` against `paperqa_ret_disc_known`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 50 | 35 (70%) | 7/56 | (reference) | | | | | |
| disc | 49 | 27 (55%) | 7/56 | -0.15 | [-0.38, +0.17] | 0.457 | +0.00 | [-0.08, +0.09] | 1.000 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc` against `paperqa_ret_disc_date_k110`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 45 | 34 (76%) | 11/56 | (reference) | | | | | |
| disc | 43 | 25 (58%) | 11/56 | -0.17 | [-0.40, +0.12] | 0.415 | +0.00 | [-0.14, +0.16] | 1.000 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc` against `paperqa_ret_disc_known_k110`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 77 | 45 (58%) | 16/56 | (reference) | | | | | |
| disc | 65 | 31 (48%) | 13/56 | -0.11 | [-0.31, +0.10] | 0.396 | -0.05 | [-0.30, +0.15] | 0.705 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc` against `paperqa_eq_disc_known_k110`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 56 | 32 (57%) | 9/56 | (reference) | | | | | |
| disc | 55 | 29 (53%) | 9/56 | -0.04 | [-0.16, +0.09] | 0.531 | +0.00 | [-0.09, +0.08] | 1.000 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.
