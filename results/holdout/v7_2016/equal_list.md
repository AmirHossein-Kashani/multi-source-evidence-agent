# Equal list length against PaperQA2: results/holdout/v7_2016

The first m genes of our list against the m genes of PaperQA2, m = the number of genes that PaperQA2
names for the question (eval_ledger_ranking.py --answer-order, R4).

## `disc` against `paperqa_eq_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 37 | 16 (43%) | 3/56 | (reference) | | | | | |
| disc | 34 | 17 (50%) | 6/56 | +0.07 | [-0.03, +0.23] | 0.294 | +0.05 | [+0.00, +0.17] | 0.076 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_plain` against `paperqa_eq_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 37 | 16 (43%) | 3/56 | (reference) | | | | | |
| disc_plain | 37 | 16 (43%) | 5/56 | +0.00 | [-0.05, +0.10] | 1.000 | +0.04 | [+0.00, +0.13] | 0.245 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_after` against `paperqa_eq_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 37 | 16 (43%) | 3/56 | (reference) | | | | | |
| disc_after | 37 | 16 (43%) | 5/56 | +0.00 | [-0.05, +0.10] | 1.000 | +0.04 | [+0.00, +0.13] | 0.245 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_main` against `paperqa_eq_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 37 | 16 (43%) | 3/56 | (reference) | | | | | |
| disc_main | 31 | 16 (52%) | 5/56 | +0.08 | [-0.03, +0.20] | 0.169 | +0.04 | [+0.00, +0.13] | 0.245 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_after_main` against `paperqa_eq_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 37 | 16 (43%) | 3/56 | (reference) | | | | | |
| disc_after_main | 31 | 16 (52%) | 5/56 | +0.08 | [-0.03, +0.20] | 0.169 | +0.04 | [+0.00, +0.13] | 0.245 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_lead` against `paperqa_eq_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 37 | 16 (43%) | 3/56 | (reference) | | | | | |
| disc_lead | 35 | 17 (49%) | 6/56 | +0.05 | [-0.04, +0.20] | 0.331 | +0.05 | [+0.00, +0.17] | 0.076 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_after_lead` against `paperqa_eq_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 37 | 16 (43%) | 3/56 | (reference) | | | | | |
| disc_after_lead | 34 | 17 (50%) | 6/56 | +0.07 | [-0.03, +0.23] | 0.294 | +0.05 | [+0.00, +0.17] | 0.076 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_after_lead_k10` against `paperqa_eq_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 37 | 16 (43%) | 3/56 | (reference) | | | | | |
| disc_after_lead_k10 | 31 | 14 (45%) | 6/56 | +0.02 | [-0.09, +0.22] | 0.718 | +0.05 | [+0.00, +0.17] | 0.076 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc` against `paperqa_ret_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 23 | 10 (43%) | 6/56 | (reference) | | | | | |
| disc | 22 | 8 (36%) | 5/56 | -0.07 | [-0.30, +0.10] | 0.459 | -0.02 | [-0.08, +0.00] | 0.724 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_plain` against `paperqa_ret_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 23 | 10 (43%) | 6/56 | (reference) | | | | | |
| disc_plain | 23 | 5 (22%) | 4/56 | -0.22 | [-0.42, +0.00] | 0.093 | -0.04 | [-0.12, +0.00] | 0.260 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_after` against `paperqa_ret_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 23 | 10 (43%) | 6/56 | (reference) | | | | | |
| disc_after | 23 | 5 (22%) | 4/56 | -0.22 | [-0.42, +0.00] | 0.093 | -0.04 | [-0.12, +0.00] | 0.260 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_main` against `paperqa_ret_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 23 | 10 (43%) | 6/56 | (reference) | | | | | |
| disc_main | 21 | 5 (24%) | 4/56 | -0.20 | [-0.41, +0.05] | 0.118 | -0.04 | [-0.12, +0.00] | 0.260 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_after_main` against `paperqa_ret_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 23 | 10 (43%) | 6/56 | (reference) | | | | | |
| disc_after_main | 21 | 7 (33%) | 4/56 | -0.10 | [-0.35, +0.10] | 0.317 | -0.04 | [-0.12, +0.00] | 0.260 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_lead` against `paperqa_ret_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 23 | 10 (43%) | 6/56 | (reference) | | | | | |
| disc_lead | 22 | 6 (27%) | 5/56 | -0.16 | [-0.38, +0.07] | 0.173 | -0.02 | [-0.08, +0.00] | 0.724 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_after_lead` against `paperqa_ret_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 23 | 10 (43%) | 6/56 | (reference) | | | | | |
| disc_after_lead | 22 | 8 (36%) | 5/56 | -0.07 | [-0.30, +0.10] | 0.459 | -0.02 | [-0.08, +0.00] | 0.724 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_after_lead_k10` against `paperqa_ret_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 23 | 10 (43%) | 6/56 | (reference) | | | | | |
| disc_after_lead_k10 | 22 | 8 (36%) | 5/56 | -0.07 | [-0.30, +0.10] | 0.459 | -0.02 | [-0.08, +0.00] | 0.724 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc` against `paperqa_eq_disc_date`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 29 | 20 (69%) | 6/56 | (reference) | | | | | |
| disc | 29 | 18 (62%) | 6/56 | -0.07 | [-0.13, +0.00] | 0.258 | +0.00 | [-0.03, +0.07] | 1.000 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_plain` against `paperqa_eq_disc_date`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 29 | 20 (69%) | 6/56 | (reference) | | | | | |
| disc_plain | 29 | 18 (62%) | 6/56 | -0.07 | [-0.13, +0.00] | 0.258 | +0.00 | [-0.03, +0.07] | 1.000 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_after` against `paperqa_eq_disc_date`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 29 | 20 (69%) | 6/56 | (reference) | | | | | |
| disc_after | 29 | 18 (62%) | 6/56 | -0.07 | [-0.13, +0.00] | 0.258 | +0.00 | [-0.03, +0.07] | 1.000 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_main` against `paperqa_eq_disc_date`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 29 | 20 (69%) | 6/56 | (reference) | | | | | |
| disc_main | 29 | 18 (62%) | 6/56 | -0.07 | [-0.13, +0.00] | 0.258 | +0.00 | [-0.03, +0.07] | 1.000 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_after_main` against `paperqa_eq_disc_date`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 29 | 20 (69%) | 6/56 | (reference) | | | | | |
| disc_after_main | 29 | 18 (62%) | 6/56 | -0.07 | [-0.13, +0.00] | 0.258 | +0.00 | [-0.03, +0.07] | 1.000 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_lead` against `paperqa_eq_disc_date`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 29 | 20 (69%) | 6/56 | (reference) | | | | | |
| disc_lead | 29 | 18 (62%) | 6/56 | -0.07 | [-0.13, +0.00] | 0.258 | +0.00 | [-0.03, +0.07] | 1.000 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_after_lead` against `paperqa_eq_disc_date`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 29 | 20 (69%) | 6/56 | (reference) | | | | | |
| disc_after_lead | 29 | 18 (62%) | 6/56 | -0.07 | [-0.13, +0.00] | 0.258 | +0.00 | [-0.03, +0.07] | 1.000 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_after_lead_k10` against `paperqa_eq_disc_date`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 29 | 20 (69%) | 6/56 | (reference) | | | | | |
| disc_after_lead_k10 | 26 | 15 (58%) | 6/56 | -0.11 | [-0.16, +0.00] | 0.258 | +0.00 | [-0.03, +0.07] | 1.000 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc` against `paperqa_ret_disc_date`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 33 | 21 (64%) | 5/56 | (reference) | | | | | |
| disc | 32 | 18 (56%) | 6/56 | -0.07 | [-0.30, +0.06] | 0.280 | +0.02 | [-0.06, +0.09] | 0.791 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_plain` against `paperqa_ret_disc_date`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 33 | 21 (64%) | 5/56 | (reference) | | | | | |
| disc_plain | 33 | 16 (48%) | 5/56 | -0.15 | [-0.40, -0.05] | 0.006 | +0.00 | [-0.10, +0.08] | 1.000 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_after` against `paperqa_ret_disc_date`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 33 | 21 (64%) | 5/56 | (reference) | | | | | |
| disc_after | 33 | 16 (48%) | 5/56 | -0.15 | [-0.40, -0.05] | 0.006 | +0.00 | [-0.10, +0.08] | 1.000 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_main` against `paperqa_ret_disc_date`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 33 | 21 (64%) | 5/56 | (reference) | | | | | |
| disc_main | 31 | 16 (52%) | 5/56 | -0.12 | [-0.38, +0.00] | 0.052 | +0.00 | [-0.10, +0.08] | 1.000 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_after_main` against `paperqa_ret_disc_date`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 33 | 21 (64%) | 5/56 | (reference) | | | | | |
| disc_after_main | 31 | 17 (55%) | 5/56 | -0.09 | [-0.36, +0.06] | 0.252 | +0.00 | [-0.10, +0.08] | 1.000 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_lead` against `paperqa_ret_disc_date`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 33 | 21 (64%) | 5/56 | (reference) | | | | | |
| disc_lead | 32 | 17 (53%) | 6/56 | -0.11 | [-0.31, -0.01] | 0.036 | +0.02 | [-0.06, +0.09] | 0.791 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_after_lead` against `paperqa_ret_disc_date`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 33 | 21 (64%) | 5/56 | (reference) | | | | | |
| disc_after_lead | 32 | 18 (56%) | 6/56 | -0.07 | [-0.30, +0.06] | 0.280 | +0.02 | [-0.06, +0.09] | 0.791 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_after_lead_k10` against `paperqa_ret_disc_date`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 33 | 21 (64%) | 5/56 | (reference) | | | | | |
| disc_after_lead_k10 | 29 | 15 (52%) | 6/56 | -0.12 | [-0.31, +0.06] | 0.178 | +0.02 | [-0.06, +0.09] | 0.791 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.
