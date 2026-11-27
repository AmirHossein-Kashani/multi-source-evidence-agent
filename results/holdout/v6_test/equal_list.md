# Equal list length against PaperQA2: results/holdout/v6_test

The first m genes of our list against the m genes of PaperQA2, m = the number of genes that PaperQA2
names for the question (eval_ledger_ranking.py --answer-order, R4).

## `disc` against `paperqa_eq_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 56 | 30 (54%) | 25/68 | (reference) | | | | | |
| disc | 52 | 27 (52%) | 20/68 | -0.02 | [-0.12, +0.10] | 0.738 | -0.07 | [-0.13, -0.02] | 0.010 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_plain` against `paperqa_eq_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 56 | 30 (54%) | 25/68 | (reference) | | | | | |
| disc_plain | 52 | 27 (52%) | 20/68 | -0.02 | [-0.12, +0.10] | 0.738 | -0.07 | [-0.13, -0.02] | 0.010 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_after` against `paperqa_eq_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 56 | 30 (54%) | 25/68 | (reference) | | | | | |
| disc_after | 50 | 28 (56%) | 21/68 | +0.02 | [-0.07, +0.14] | 0.667 | -0.06 | [-0.12, -0.01] | 0.026 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_main` against `paperqa_eq_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 56 | 30 (54%) | 25/68 | (reference) | | | | | |
| disc_main | 48 | 27 (56%) | 20/68 | +0.03 | [-0.08, +0.15] | 0.687 | -0.07 | [-0.13, -0.02] | 0.010 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_after_main` against `paperqa_eq_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 56 | 30 (54%) | 25/68 | (reference) | | | | | |
| disc_after_main | 46 | 28 (61%) | 21/68 | +0.07 | [-0.02, +0.20] | 0.134 | -0.06 | [-0.12, -0.01] | 0.026 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_lead` against `paperqa_eq_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 56 | 30 (54%) | 25/68 | (reference) | | | | | |
| disc_lead | 51 | 27 (53%) | 20/68 | -0.01 | [-0.12, +0.11] | 0.879 | -0.07 | [-0.13, -0.02] | 0.010 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_after_lead` against `paperqa_eq_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 56 | 30 (54%) | 25/68 | (reference) | | | | | |
| disc_after_lead | 49 | 28 (57%) | 21/68 | +0.04 | [-0.06, +0.16] | 0.516 | -0.06 | [-0.12, -0.01] | 0.026 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_after_lead_k20` against `paperqa_eq_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 56 | 30 (54%) | 25/68 | (reference) | | | | | |
| disc_after_lead_k20 | 49 | 28 (57%) | 21/68 | +0.04 | [-0.06, +0.16] | 0.516 | -0.06 | [-0.12, -0.01] | 0.026 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc` against `paperqa_ret_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 63 | 33 (52%) | 26/68 | (reference) | | | | | |
| disc | 57 | 30 (53%) | 23/68 | +0.00 | [-0.09, +0.10] | 0.952 | -0.04 | [-0.13, +0.02] | 0.336 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_plain` against `paperqa_ret_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 63 | 33 (52%) | 26/68 | (reference) | | | | | |
| disc_plain | 57 | 30 (53%) | 23/68 | +0.00 | [-0.09, +0.10] | 0.952 | -0.04 | [-0.13, +0.02] | 0.336 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_after` against `paperqa_ret_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 63 | 33 (52%) | 26/68 | (reference) | | | | | |
| disc_after | 53 | 31 (58%) | 24/68 | +0.06 | [-0.04, +0.17] | 0.259 | -0.03 | [-0.12, +0.04] | 0.612 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_main` against `paperqa_ret_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 63 | 33 (52%) | 26/68 | (reference) | | | | | |
| disc_main | 53 | 30 (57%) | 23/68 | +0.04 | [-0.05, +0.14] | 0.366 | -0.04 | [-0.13, +0.02] | 0.336 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_after_main` against `paperqa_ret_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 63 | 33 (52%) | 26/68 | (reference) | | | | | |
| disc_after_main | 49 | 31 (63%) | 24/68 | +0.11 | [+0.02, +0.22] | 0.022 | -0.03 | [-0.12, +0.04] | 0.612 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_lead` against `paperqa_ret_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 63 | 33 (52%) | 26/68 | (reference) | | | | | |
| disc_lead | 56 | 30 (54%) | 22/68 | +0.01 | [-0.10, +0.12] | 0.844 | -0.06 | [-0.14, +0.02] | 0.181 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_after_lead` against `paperqa_ret_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 63 | 33 (52%) | 26/68 | (reference) | | | | | |
| disc_after_lead | 52 | 31 (60%) | 23/68 | +0.07 | [-0.05, +0.19] | 0.237 | -0.04 | [-0.14, +0.04] | 0.398 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_after_lead_k20` against `paperqa_ret_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 63 | 33 (52%) | 26/68 | (reference) | | | | | |
| disc_after_lead_k20 | 52 | 31 (60%) | 23/68 | +0.07 | [-0.05, +0.19] | 0.237 | -0.04 | [-0.14, +0.04] | 0.398 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc` against `paperqa_eq_disc_date`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 56 | 31 (55%) | 24/68 | (reference) | | | | | |
| disc | 51 | 27 (53%) | 20/68 | -0.02 | [-0.16, +0.10] | 0.716 | -0.06 | [-0.13, +0.02] | 0.181 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_plain` against `paperqa_eq_disc_date`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 56 | 31 (55%) | 24/68 | (reference) | | | | | |
| disc_plain | 51 | 27 (53%) | 20/68 | -0.02 | [-0.16, +0.10] | 0.716 | -0.06 | [-0.13, +0.02] | 0.181 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_after` against `paperqa_eq_disc_date`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 56 | 31 (55%) | 24/68 | (reference) | | | | | |
| disc_after | 49 | 28 (57%) | 21/68 | +0.02 | [-0.10, +0.14] | 0.743 | -0.04 | [-0.12, +0.03] | 0.338 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_main` against `paperqa_eq_disc_date`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 56 | 31 (55%) | 24/68 | (reference) | | | | | |
| disc_main | 48 | 27 (56%) | 20/68 | +0.01 | [-0.12, +0.13] | 0.872 | -0.06 | [-0.13, +0.02] | 0.181 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_after_main` against `paperqa_eq_disc_date`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 56 | 31 (55%) | 24/68 | (reference) | | | | | |
| disc_after_main | 47 | 28 (60%) | 21/68 | +0.04 | [-0.07, +0.17] | 0.458 | -0.04 | [-0.12, +0.03] | 0.338 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_lead` against `paperqa_eq_disc_date`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 56 | 31 (55%) | 24/68 | (reference) | | | | | |
| disc_lead | 50 | 27 (54%) | 20/68 | -0.01 | [-0.15, +0.12] | 0.845 | -0.06 | [-0.13, +0.02] | 0.181 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_after_lead` against `paperqa_eq_disc_date`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 56 | 31 (55%) | 24/68 | (reference) | | | | | |
| disc_after_lead | 48 | 28 (58%) | 21/68 | +0.03 | [-0.09, +0.16] | 0.595 | -0.04 | [-0.12, +0.03] | 0.338 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_after_lead_k20` against `paperqa_eq_disc_date`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 56 | 31 (55%) | 24/68 | (reference) | | | | | |
| disc_after_lead_k20 | 48 | 28 (58%) | 21/68 | +0.03 | [-0.09, +0.16] | 0.595 | -0.04 | [-0.12, +0.03] | 0.338 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc` against `paperqa_ret_disc_date`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 67 | 41 (61%) | 36/68 | (reference) | | | | | |
| disc | 57 | 33 (58%) | 29/68 | -0.03 | [-0.14, +0.10] | 0.628 | -0.10 | [-0.19, +0.02] | 0.118 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_plain` against `paperqa_ret_disc_date`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 67 | 41 (61%) | 36/68 | (reference) | | | | | |
| disc_plain | 57 | 33 (58%) | 29/68 | -0.03 | [-0.14, +0.10] | 0.628 | -0.10 | [-0.19, +0.02] | 0.118 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_after` against `paperqa_ret_disc_date`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 67 | 41 (61%) | 36/68 | (reference) | | | | | |
| disc_after | 54 | 34 (63%) | 30/68 | +0.02 | [-0.10, +0.16] | 0.722 | -0.09 | [-0.17, +0.02] | 0.122 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_main` against `paperqa_ret_disc_date`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 67 | 41 (61%) | 36/68 | (reference) | | | | | |
| disc_main | 53 | 33 (62%) | 29/68 | +0.01 | [-0.08, +0.13] | 0.833 | -0.10 | [-0.19, +0.02] | 0.118 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_after_main` against `paperqa_ret_disc_date`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 67 | 41 (61%) | 36/68 | (reference) | | | | | |
| disc_after_main | 51 | 34 (67%) | 30/68 | +0.05 | [-0.04, +0.18] | 0.256 | -0.09 | [-0.17, +0.02] | 0.122 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_lead` against `paperqa_ret_disc_date`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 67 | 41 (61%) | 36/68 | (reference) | | | | | |
| disc_lead | 57 | 32 (56%) | 28/68 | -0.05 | [-0.18, +0.09] | 0.472 | -0.12 | [-0.21, +0.00] | 0.088 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_after_lead` against `paperqa_ret_disc_date`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 67 | 41 (61%) | 36/68 | (reference) | | | | | |
| disc_after_lead | 54 | 33 (61%) | 29/68 | -0.00 | [-0.13, +0.15] | 0.963 | -0.10 | [-0.19, +0.00] | 0.093 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_after_lead_k20` against `paperqa_ret_disc_date`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 67 | 41 (61%) | 36/68 | (reference) | | | | | |
| disc_after_lead_k20 | 57 | 36 (63%) | 32/68 | +0.02 | [-0.12, +0.16] | 0.764 | -0.06 | [-0.16, +0.02] | 0.252 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.
