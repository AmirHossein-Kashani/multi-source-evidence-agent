# Equal list length against PaperQA2: results/holdout/v9_wide_2016

The first m genes of our list against the m genes of PaperQA2, m = the number of genes that PaperQA2
names for the question (eval_ledger_ranking.py --answer-order, R4).

## `disc` against `paperqa_eq_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 37 | 19 (51%) | 5/56 | (reference) | | | | | |
| disc | 37 | 19 (51%) | 7/56 | +0.00 | [-0.12, +0.20] | 1.000 | +0.04 | [+0.00, +0.12] | 0.253 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_plain` against `paperqa_eq_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 37 | 19 (51%) | 5/56 | (reference) | | | | | |
| disc_plain | 37 | 17 (46%) | 4/56 | -0.05 | [-0.14, +0.07] | 0.437 | -0.02 | [-0.10, +0.05] | 0.793 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_after` against `paperqa_eq_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 37 | 19 (51%) | 5/56 | (reference) | | | | | |
| disc_after | 37 | 17 (46%) | 4/56 | -0.05 | [-0.14, +0.07] | 0.437 | -0.02 | [-0.10, +0.05] | 0.793 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_main` against `paperqa_eq_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 37 | 19 (51%) | 5/56 | (reference) | | | | | |
| disc_main | 37 | 17 (46%) | 4/56 | -0.05 | [-0.14, +0.07] | 0.437 | -0.02 | [-0.10, +0.05] | 0.793 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_after_main` against `paperqa_eq_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 37 | 19 (51%) | 5/56 | (reference) | | | | | |
| disc_after_main | 37 | 18 (49%) | 4/56 | -0.03 | [-0.13, +0.13] | 0.832 | -0.02 | [-0.10, +0.05] | 0.793 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_lead` against `paperqa_eq_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 37 | 19 (51%) | 5/56 | (reference) | | | | | |
| disc_lead | 37 | 18 (49%) | 7/56 | -0.03 | [-0.13, +0.14] | 0.904 | +0.04 | [+0.00, +0.12] | 0.253 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_after_lead` against `paperqa_eq_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 37 | 19 (51%) | 5/56 | (reference) | | | | | |
| disc_after_lead | 37 | 19 (51%) | 7/56 | +0.00 | [-0.12, +0.20] | 1.000 | +0.04 | [+0.00, +0.12] | 0.253 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_after_lead_k10` against `paperqa_eq_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 37 | 19 (51%) | 5/56 | (reference) | | | | | |
| disc_after_lead_k10 | 35 | 18 (51%) | 7/56 | +0.00 | [-0.11, +0.20] | 0.959 | +0.04 | [+0.00, +0.12] | 0.253 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc` against `paperqa_ret_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 44 | 25 (57%) | 8/56 | (reference) | | | | | |
| disc | 44 | 25 (57%) | 9/56 | +0.00 | [-0.13, +0.20] | 1.000 | +0.02 | [-0.05, +0.08] | 0.766 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_plain` against `paperqa_ret_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 44 | 25 (57%) | 8/56 | (reference) | | | | | |
| disc_plain | 44 | 20 (45%) | 6/56 | -0.11 | [-0.25, +0.10] | 0.252 | -0.04 | [-0.16, +0.04] | 0.545 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_after` against `paperqa_ret_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 44 | 25 (57%) | 8/56 | (reference) | | | | | |
| disc_after | 44 | 20 (45%) | 6/56 | -0.11 | [-0.25, +0.10] | 0.252 | -0.04 | [-0.16, +0.04] | 0.545 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_main` against `paperqa_ret_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 44 | 25 (57%) | 8/56 | (reference) | | | | | |
| disc_main | 43 | 20 (47%) | 6/56 | -0.10 | [-0.25, +0.13] | 0.285 | -0.04 | [-0.16, +0.04] | 0.545 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_after_main` against `paperqa_ret_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 44 | 25 (57%) | 8/56 | (reference) | | | | | |
| disc_after_main | 43 | 23 (53%) | 6/56 | -0.03 | [-0.18, +0.18] | 0.743 | -0.04 | [-0.16, +0.04] | 0.545 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_lead` against `paperqa_ret_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 44 | 25 (57%) | 8/56 | (reference) | | | | | |
| disc_lead | 44 | 22 (50%) | 9/56 | -0.07 | [-0.20, +0.15] | 0.508 | +0.02 | [-0.05, +0.08] | 0.766 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_after_lead` against `paperqa_ret_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 44 | 25 (57%) | 8/56 | (reference) | | | | | |
| disc_after_lead | 44 | 25 (57%) | 9/56 | +0.00 | [-0.13, +0.20] | 1.000 | +0.02 | [-0.05, +0.08] | 0.766 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_after_lead_k10` against `paperqa_ret_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 44 | 25 (57%) | 8/56 | (reference) | | | | | |
| disc_after_lead_k10 | 41 | 23 (56%) | 9/56 | -0.01 | [-0.14, +0.20] | 1.000 | +0.02 | [-0.05, +0.08] | 0.766 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc` against `paperqa_eq_disc_date`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 39 | 25 (64%) | 8/56 | (reference) | | | | | |
| disc | 37 | 24 (65%) | 8/56 | +0.01 | [-0.15, +0.20] | 0.948 | +0.00 | [-0.09, +0.06] | 1.000 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_plain` against `paperqa_eq_disc_date`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 39 | 25 (64%) | 8/56 | (reference) | | | | | |
| disc_plain | 38 | 22 (58%) | 7/56 | -0.06 | [-0.18, +0.07] | 0.364 | -0.02 | [-0.10, +0.03] | 0.778 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_after` against `paperqa_eq_disc_date`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 39 | 25 (64%) | 8/56 | (reference) | | | | | |
| disc_after | 38 | 22 (58%) | 7/56 | -0.06 | [-0.18, +0.07] | 0.364 | -0.02 | [-0.10, +0.03] | 0.778 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_main` against `paperqa_eq_disc_date`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 39 | 25 (64%) | 8/56 | (reference) | | | | | |
| disc_main | 36 | 22 (61%) | 7/56 | -0.03 | [-0.18, +0.14] | 0.732 | -0.02 | [-0.10, +0.03] | 0.778 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_after_main` against `paperqa_eq_disc_date`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 39 | 25 (64%) | 8/56 | (reference) | | | | | |
| disc_after_main | 36 | 23 (64%) | 7/56 | -0.00 | [-0.16, +0.19] | 1.000 | -0.02 | [-0.10, +0.03] | 0.778 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_lead` against `paperqa_eq_disc_date`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 39 | 25 (64%) | 8/56 | (reference) | | | | | |
| disc_lead | 37 | 23 (62%) | 8/56 | -0.02 | [-0.16, +0.15] | 0.848 | +0.00 | [-0.09, +0.06] | 1.000 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_after_lead` against `paperqa_eq_disc_date`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 39 | 25 (64%) | 8/56 | (reference) | | | | | |
| disc_after_lead | 37 | 24 (65%) | 8/56 | +0.01 | [-0.15, +0.20] | 0.948 | +0.00 | [-0.09, +0.06] | 1.000 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_after_lead_k10` against `paperqa_eq_disc_date`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 39 | 25 (64%) | 8/56 | (reference) | | | | | |
| disc_after_lead_k10 | 34 | 22 (65%) | 8/56 | +0.01 | [-0.14, +0.20] | 0.912 | +0.00 | [-0.09, +0.06] | 1.000 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc` against `paperqa_ret_disc_date`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 60 | 40 (67%) | 9/56 | (reference) | | | | | |
| disc | 58 | 30 (52%) | 9/56 | -0.15 | [-0.35, +0.09] | 0.313 | +0.00 | [-0.15, +0.11] | 1.000 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_plain` against `paperqa_ret_disc_date`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 60 | 40 (67%) | 9/56 | (reference) | | | | | |
| disc_plain | 59 | 26 (44%) | 7/56 | -0.23 | [-0.40, -0.02] | 0.036 | -0.04 | [-0.22, +0.08] | 0.634 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_after` against `paperqa_ret_disc_date`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 60 | 40 (67%) | 9/56 | (reference) | | | | | |
| disc_after | 59 | 26 (44%) | 7/56 | -0.23 | [-0.40, -0.02] | 0.036 | -0.04 | [-0.22, +0.08] | 0.634 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_main` against `paperqa_ret_disc_date`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 60 | 40 (67%) | 9/56 | (reference) | | | | | |
| disc_main | 53 | 23 (43%) | 5/56 | -0.23 | [-0.47, +0.03] | 0.099 | -0.07 | [-0.24, +0.01] | 0.180 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_after_main` against `paperqa_ret_disc_date`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 60 | 40 (67%) | 9/56 | (reference) | | | | | |
| disc_after_main | 53 | 26 (49%) | 5/56 | -0.18 | [-0.44, +0.11] | 0.304 | -0.07 | [-0.24, +0.01] | 0.180 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_lead` against `paperqa_ret_disc_date`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 60 | 40 (67%) | 9/56 | (reference) | | | | | |
| disc_lead | 58 | 27 (47%) | 9/56 | -0.20 | [-0.38, +0.03] | 0.090 | +0.00 | [-0.15, +0.11] | 1.000 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_after_lead` against `paperqa_ret_disc_date`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 60 | 40 (67%) | 9/56 | (reference) | | | | | |
| disc_after_lead | 58 | 30 (52%) | 9/56 | -0.15 | [-0.35, +0.09] | 0.313 | +0.00 | [-0.15, +0.11] | 1.000 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_after_lead_k10` against `paperqa_ret_disc_date`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 60 | 40 (67%) | 9/56 | (reference) | | | | | |
| disc_after_lead_k10 | 50 | 24 (48%) | 7/56 | -0.19 | [-0.42, +0.09] | 0.253 | -0.04 | [-0.17, +0.03] | 0.577 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.
