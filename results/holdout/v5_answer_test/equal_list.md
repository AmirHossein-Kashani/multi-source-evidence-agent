# Equal list length against PaperQA2, test slice (docs/HOLDOUT_PLAN.md 12.4, rule E6c): outcome match by words

## `iter` (v4_test), PaperQA2 on the eq corpus: new rule (answer order), then first rule (ledger confidence)
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 30 | 18 (60%) | 14/68 | (reference) | | | | | |
| iter_new | 26 | 13 (50%) | 8/68 | -0.10 | [-0.25, +0.04] | 0.133 | -0.09 | [-0.18, -0.03] | 0.002 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.
| iter_old | 30 | 8 (27%) | 3/68 | -0.33 | [-0.57, -0.14] | 0.000 | -0.16 | [-0.29, -0.07] | 0.000 |

## `iter` (v4_test), PaperQA2 on the ret corpus: new rule (answer order), then first rule (ledger confidence)
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 46 | 26 (57%) | 21/68 | (reference) | | | | | |
| iter_new | 36 | 19 (53%) | 13/68 | -0.04 | [-0.18, +0.09] | 0.583 | -0.12 | [-0.24, -0.04] | 0.002 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.
| iter_old | 46 | 13 (28%) | 7/68 | -0.28 | [-0.47, -0.14] | 0.000 | -0.21 | [-0.35, -0.10] | 0.000 |

## `single` (v4_test), PaperQA2 on the eq corpus: new rule (answer order), then first rule (ledger confidence)
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 33 | 23 (70%) | 19/68 | (reference) | | | | | |
| single_new | 21 | 12 (57%) | 9/68 | -0.13 | [-0.42, +0.14] | 0.344 | -0.15 | [-0.32, -0.03] | 0.003 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.
| single_old | 33 | 8 (24%) | 5/68 | -0.45 | [-0.70, -0.19] | 0.000 | -0.21 | [-0.37, -0.08] | 0.000 |

## `single` (v4_test), PaperQA2 on the ret corpus: new rule (answer order), then first rule (ledger confidence)
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 43 | 21 (49%) | 14/68 | (reference) | | | | | |
| single_new | 31 | 14 (45%) | 11/68 | -0.04 | [-0.23, +0.19] | 0.670 | -0.04 | [-0.11, +0.00] | 0.083 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.
| single_old | 43 | 6 (14%) | 3/68 | -0.35 | [-0.57, -0.15] | 0.000 | -0.16 | [-0.30, -0.07] | 0.000 |

## `iter_reader1` (v2_test), PaperQA2 on the eq corpus: new rule (answer order), then first rule (ledger confidence)
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 51 | 27 (53%) | 22/68 | (reference) | | | | | |
| iter_new | 26 | 9 (35%) | 7/68 | -0.18 | [-0.45, +0.08] | 0.175 | -0.22 | [-0.43, -0.06] | 0.000 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.
| iter_old | 51 | 18 (35%) | 11/68 | -0.18 | [-0.38, -0.03] | 0.020 | -0.16 | [-0.36, -0.01] | 0.049 |

## `iter_reader1` (v2_test), PaperQA2 on the ret corpus: new rule (answer order), then first rule (ledger confidence)
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 45 | 25 (56%) | 22/68 | (reference) | | | | | |
| iter_new | 24 | 10 (42%) | 8/68 | -0.14 | [-0.38, +0.18] | 0.435 | -0.21 | [-0.42, -0.03] | 0.020 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.
| iter_old | 45 | 16 (36%) | 9/68 | -0.20 | [-0.42, -0.04] | 0.021 | -0.19 | [-0.38, -0.04] | 0.010 |

## `single_reader1` (v2_test), PaperQA2 on the eq corpus: new rule (answer order), then first rule (ledger confidence)
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 45 | 39 (87%) | 33/68 | (reference) | | | | | |
| single_new | 32 | 20 (62%) | 18/68 | -0.24 | [-0.55, -0.08] | 0.001 | -0.22 | [-0.41, -0.04] | 0.010 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.
| single_old | 45 | 24 (53%) | 18/68 | -0.33 | [-0.54, -0.19] | 0.000 | -0.22 | [-0.39, -0.06] | 0.002 |

## `single_reader1` (v2_test), PaperQA2 on the ret corpus: new rule (answer order), then first rule (ledger confidence)
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 56 | 41 (73%) | 37/68 | (reference) | | | | | |
| single_new | 33 | 19 (58%) | 17/68 | -0.16 | [-0.50, +0.05] | 0.145 | -0.29 | [-0.48, -0.13] | 0.000 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.
| single_old | 56 | 25 (45%) | 19/68 | -0.29 | [-0.53, -0.11] | 0.003 | -0.26 | [-0.42, -0.13] | 0.000 |
