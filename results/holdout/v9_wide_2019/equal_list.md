# Equal list length against PaperQA2: results/holdout/v9_wide_2019

The first m genes of our list against the m genes of PaperQA2, m = the number of genes that PaperQA2
names for the question (eval_ledger_ranking.py --answer-order, R4).

## `disc` against `paperqa_eq_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 43 | 34 (79%) | 14/45 | (reference) | | | | | |
| disc | 38 | 32 (84%) | 15/45 | +0.05 | [-0.12, +0.21] | 0.514 | +0.02 | [-0.10, +0.14] | 0.898 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_plain` against `paperqa_eq_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 43 | 34 (79%) | 14/45 | (reference) | | | | | |
| disc_plain | 39 | 32 (82%) | 14/45 | +0.03 | [-0.13, +0.18] | 0.714 | +0.00 | [-0.11, +0.11] | 1.000 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_after` against `paperqa_eq_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 43 | 34 (79%) | 14/45 | (reference) | | | | | |
| disc_after | 39 | 32 (82%) | 14/45 | +0.03 | [-0.13, +0.18] | 0.714 | +0.00 | [-0.11, +0.11] | 1.000 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_main` against `paperqa_eq_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 43 | 34 (79%) | 14/45 | (reference) | | | | | |
| disc_main | 36 | 30 (83%) | 14/45 | +0.04 | [-0.14, +0.20] | 0.604 | +0.00 | [-0.11, +0.11] | 1.000 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_after_main` against `paperqa_eq_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 43 | 34 (79%) | 14/45 | (reference) | | | | | |
| disc_after_main | 36 | 30 (83%) | 14/45 | +0.04 | [-0.14, +0.20] | 0.604 | +0.00 | [-0.11, +0.11] | 1.000 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_lead` against `paperqa_eq_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 43 | 34 (79%) | 14/45 | (reference) | | | | | |
| disc_lead | 38 | 32 (84%) | 15/45 | +0.05 | [-0.12, +0.21] | 0.514 | +0.02 | [-0.10, +0.14] | 0.898 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_after_lead` against `paperqa_eq_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 43 | 34 (79%) | 14/45 | (reference) | | | | | |
| disc_after_lead | 38 | 32 (84%) | 15/45 | +0.05 | [-0.12, +0.21] | 0.514 | +0.02 | [-0.10, +0.14] | 0.898 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_after_lead_k10` against `paperqa_eq_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 43 | 34 (79%) | 14/45 | (reference) | | | | | |
| disc_after_lead_k10 | 35 | 29 (83%) | 15/45 | +0.04 | [-0.13, +0.21] | 0.618 | +0.02 | [-0.10, +0.14] | 0.898 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc` against `paperqa_ret_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 40 | 29 (72%) | 11/45 | (reference) | | | | | |
| disc | 32 | 29 (91%) | 13/45 | +0.18 | [-0.09, +0.45] | 0.222 | +0.04 | [-0.09, +0.19] | 0.686 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_plain` against `paperqa_ret_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 40 | 29 (72%) | 11/45 | (reference) | | | | | |
| disc_plain | 36 | 30 (83%) | 13/45 | +0.11 | [-0.09, +0.27] | 0.249 | +0.04 | [-0.09, +0.19] | 0.686 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_after` against `paperqa_ret_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 40 | 29 (72%) | 11/45 | (reference) | | | | | |
| disc_after | 36 | 30 (83%) | 13/45 | +0.11 | [-0.09, +0.27] | 0.249 | +0.04 | [-0.09, +0.19] | 0.686 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_main` against `paperqa_ret_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 40 | 29 (72%) | 11/45 | (reference) | | | | | |
| disc_main | 30 | 27 (90%) | 12/45 | +0.18 | [-0.11, +0.44] | 0.242 | +0.02 | [-0.10, +0.14] | 0.898 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_after_main` against `paperqa_ret_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 40 | 29 (72%) | 11/45 | (reference) | | | | | |
| disc_after_main | 30 | 27 (90%) | 12/45 | +0.18 | [-0.11, +0.44] | 0.242 | +0.02 | [-0.10, +0.14] | 0.898 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_lead` against `paperqa_ret_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 40 | 29 (72%) | 11/45 | (reference) | | | | | |
| disc_lead | 32 | 29 (91%) | 13/45 | +0.18 | [-0.09, +0.45] | 0.222 | +0.04 | [-0.09, +0.19] | 0.686 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_after_lead` against `paperqa_ret_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 40 | 29 (72%) | 11/45 | (reference) | | | | | |
| disc_after_lead | 32 | 29 (91%) | 13/45 | +0.18 | [-0.09, +0.45] | 0.222 | +0.04 | [-0.09, +0.19] | 0.686 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_after_lead_k10` against `paperqa_ret_disc`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 40 | 29 (72%) | 11/45 | (reference) | | | | | |
| disc_after_lead_k10 | 30 | 27 (90%) | 13/45 | +0.18 | [-0.10, +0.45] | 0.232 | +0.04 | [-0.09, +0.19] | 0.686 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc` against `paperqa_eq_disc_date`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 48 | 30 (62%) | 12/45 | (reference) | | | | | |
| disc | 39 | 30 (77%) | 15/45 | +0.14 | [-0.05, +0.35] | 0.183 | +0.07 | [-0.04, +0.19] | 0.335 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_plain` against `paperqa_eq_disc_date`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 48 | 30 (62%) | 12/45 | (reference) | | | | | |
| disc_plain | 43 | 31 (72%) | 15/45 | +0.10 | [-0.04, +0.23] | 0.177 | +0.07 | [-0.04, +0.19] | 0.335 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_after` against `paperqa_eq_disc_date`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 48 | 30 (62%) | 12/45 | (reference) | | | | | |
| disc_after | 43 | 31 (72%) | 15/45 | +0.10 | [-0.04, +0.23] | 0.177 | +0.07 | [-0.04, +0.19] | 0.335 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_main` against `paperqa_eq_disc_date`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 48 | 30 (62%) | 12/45 | (reference) | | | | | |
| disc_main | 34 | 28 (82%) | 14/45 | +0.20 | [-0.03, +0.42] | 0.087 | +0.04 | [-0.05, +0.17] | 0.568 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_after_main` against `paperqa_eq_disc_date`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 48 | 30 (62%) | 12/45 | (reference) | | | | | |
| disc_after_main | 34 | 28 (82%) | 14/45 | +0.20 | [-0.03, +0.42] | 0.087 | +0.04 | [-0.05, +0.17] | 0.568 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_lead` against `paperqa_eq_disc_date`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 48 | 30 (62%) | 12/45 | (reference) | | | | | |
| disc_lead | 39 | 30 (77%) | 15/45 | +0.14 | [-0.05, +0.35] | 0.183 | +0.07 | [-0.04, +0.19] | 0.335 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_after_lead` against `paperqa_eq_disc_date`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 48 | 30 (62%) | 12/45 | (reference) | | | | | |
| disc_after_lead | 39 | 30 (77%) | 15/45 | +0.14 | [-0.05, +0.35] | 0.183 | +0.07 | [-0.04, +0.19] | 0.335 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_after_lead_k10` against `paperqa_eq_disc_date`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 48 | 30 (62%) | 12/45 | (reference) | | | | | |
| disc_after_lead_k10 | 37 | 28 (76%) | 15/45 | +0.13 | [-0.06, +0.35] | 0.228 | +0.07 | [-0.04, +0.19] | 0.335 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc` against `paperqa_ret_disc_date`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 50 | 34 (68%) | 13/45 | (reference) | | | | | |
| disc | 38 | 33 (87%) | 18/45 | +0.19 | [-0.06, +0.45] | 0.154 | +0.11 | [-0.03, +0.28] | 0.176 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_plain` against `paperqa_ret_disc_date`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 50 | 34 (68%) | 13/45 | (reference) | | | | | |
| disc_plain | 45 | 32 (71%) | 17/45 | +0.03 | [-0.18, +0.19] | 0.734 | +0.09 | [-0.07, +0.26] | 0.339 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_after` against `paperqa_ret_disc_date`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 50 | 34 (68%) | 13/45 | (reference) | | | | | |
| disc_after | 42 | 32 (76%) | 17/45 | +0.08 | [-0.15, +0.32] | 0.467 | +0.09 | [-0.07, +0.26] | 0.339 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_main` against `paperqa_ret_disc_date`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 50 | 34 (68%) | 13/45 | (reference) | | | | | |
| disc_main | 38 | 28 (74%) | 15/45 | +0.06 | [-0.22, +0.29] | 0.714 | +0.04 | [-0.10, +0.19] | 0.646 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_after_main` against `paperqa_ret_disc_date`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 50 | 34 (68%) | 13/45 | (reference) | | | | | |
| disc_after_main | 35 | 30 (86%) | 16/45 | +0.18 | [-0.08, +0.43] | 0.186 | +0.07 | [-0.06, +0.21] | 0.398 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_lead` against `paperqa_ret_disc_date`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 50 | 34 (68%) | 13/45 | (reference) | | | | | |
| disc_lead | 41 | 31 (76%) | 17/45 | +0.08 | [-0.19, +0.32] | 0.588 | +0.09 | [-0.07, +0.26] | 0.339 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_after_lead` against `paperqa_ret_disc_date`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 50 | 34 (68%) | 13/45 | (reference) | | | | | |
| disc_after_lead | 38 | 33 (87%) | 18/45 | +0.19 | [-0.06, +0.45] | 0.154 | +0.11 | [-0.03, +0.28] | 0.176 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.

## `disc_after_lead_k10` against `paperqa_ret_disc_date`
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 50 | 34 (68%) | 13/45 | (reference) | | | | | |
| disc_after_lead_k10 | 36 | 31 (86%) | 18/45 | +0.18 | [-0.07, +0.45] | 0.174 | +0.11 | [-0.03, +0.28] | 0.176 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.
