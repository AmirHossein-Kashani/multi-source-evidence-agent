# Equal list length against PaperQA2: results/holdout/v6_dev

The first m genes of our list against the m genes of PaperQA2, m = the number of genes that PaperQA2
names for the question (eval_ledger_ranking.py --answer-order, R4).

## `disc` against `paperqa_eq_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 40 | 30 (75%) | 10/45 | (reference) | | | | | |
| disc | 32 | 27 (84%) | 9/45 | +0.09 | [-0.10, +0.33] | 0.489 | -0.02 | [-0.12, +0.05] | 0.769 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_plain` against `paperqa_eq_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 40 | 30 (75%) | 10/45 | (reference) | | | | | |
| disc_plain | 32 | 27 (84%) | 9/45 | +0.09 | [-0.10, +0.33] | 0.489 | -0.02 | [-0.12, +0.05] | 0.769 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_after` against `paperqa_eq_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 40 | 30 (75%) | 10/45 | (reference) | | | | | |
| disc_after | 32 | 27 (84%) | 9/45 | +0.09 | [-0.10, +0.33] | 0.489 | -0.02 | [-0.12, +0.05] | 0.769 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_main` against `paperqa_eq_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 40 | 30 (75%) | 10/45 | (reference) | | | | | |
| disc_main | 28 | 24 (86%) | 8/45 | +0.11 | [-0.13, +0.40] | 0.524 | -0.04 | [-0.14, +0.00] | 0.242 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_after_main` against `paperqa_eq_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 40 | 30 (75%) | 10/45 | (reference) | | | | | |
| disc_after_main | 28 | 24 (86%) | 8/45 | +0.11 | [-0.13, +0.40] | 0.524 | -0.04 | [-0.14, +0.00] | 0.242 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_lead` against `paperqa_eq_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 40 | 30 (75%) | 10/45 | (reference) | | | | | |
| disc_lead | 31 | 27 (87%) | 9/45 | +0.12 | [-0.10, +0.41] | 0.468 | -0.02 | [-0.12, +0.05] | 0.769 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_after_lead` against `paperqa_eq_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 40 | 30 (75%) | 10/45 | (reference) | | | | | |
| disc_after_lead | 31 | 27 (87%) | 9/45 | +0.12 | [-0.10, +0.41] | 0.468 | -0.02 | [-0.12, +0.05] | 0.769 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc` against `paperqa_ret_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 29 | 18 (62%) | 10/45 | (reference) | | | | | |
| disc | 24 | 18 (75%) | 10/45 | +0.13 | [-0.11, +0.33] | 0.478 | +0.00 | [-0.07, +0.06] | 1.000 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_plain` against `paperqa_ret_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 29 | 18 (62%) | 10/45 | (reference) | | | | | |
| disc_plain | 24 | 18 (75%) | 10/45 | +0.13 | [-0.11, +0.33] | 0.478 | +0.00 | [-0.07, +0.06] | 1.000 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_after` against `paperqa_ret_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 29 | 18 (62%) | 10/45 | (reference) | | | | | |
| disc_after | 24 | 18 (75%) | 10/45 | +0.13 | [-0.11, +0.33] | 0.478 | +0.00 | [-0.07, +0.06] | 1.000 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_main` against `paperqa_ret_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 29 | 18 (62%) | 10/45 | (reference) | | | | | |
| disc_main | 18 | 15 (83%) | 9/45 | +0.21 | [-0.13, +0.47] | 0.284 | -0.02 | [-0.09, +0.00] | 0.707 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_after_main` against `paperqa_ret_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 29 | 18 (62%) | 10/45 | (reference) | | | | | |
| disc_after_main | 18 | 15 (83%) | 9/45 | +0.21 | [-0.13, +0.47] | 0.284 | -0.02 | [-0.09, +0.00] | 0.707 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_lead` against `paperqa_ret_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 29 | 18 (62%) | 10/45 | (reference) | | | | | |
| disc_lead | 22 | 19 (86%) | 10/45 | +0.24 | [-0.07, +0.47] | 0.206 | +0.00 | [-0.07, +0.06] | 1.000 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_after_lead` against `paperqa_ret_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 29 | 18 (62%) | 10/45 | (reference) | | | | | |
| disc_after_lead | 22 | 19 (86%) | 10/45 | +0.24 | [-0.07, +0.47] | 0.206 | +0.00 | [-0.07, +0.06] | 1.000 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.
