# Equal list length against PaperQA2, test slice (docs/HOLDOUT_PLAN.md section 12); outcome match: model (results/holdout/v5_outcome_match/outcome_match.json)

## `iter`, second reader (v4_test), PaperQA2 on the eq corpus: new rule (answer order), then the m most confident new ledger genes of the stored run
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 30 | 18 (60%) | 14/68 | (reference) | | | | | |
| iter_new | 28 | 14 (50%) | 9/68 | -0.10 | [-0.25, +0.03] | 0.115 | -0.07 | [-0.15, -0.02] | 0.006 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.
| iter_old | 30 | 8 (27%) | 3/68 | -0.33 | [-0.57, -0.14] | 0.000 | -0.16 | [-0.29, -0.07] | 0.000 |

## `iter`, second reader (v4_test), PaperQA2 on the ret corpus: new rule (answer order), then the m most confident new ledger genes of the stored run
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 46 | 26 (57%) | 21/68 | (reference) | | | | | |
| iter_new | 38 | 21 (55%) | 15/68 | -0.01 | [-0.16, +0.12] | 0.825 | -0.09 | [-0.18, -0.03] | 0.002 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.
| iter_old | 46 | 13 (28%) | 7/68 | -0.28 | [-0.47, -0.14] | 0.000 | -0.21 | [-0.35, -0.10] | 0.000 |

## `single`, second reader (v4_test), PaperQA2 on the eq corpus: new rule (answer order), then the m most confident new ledger genes of the stored run
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 33 | 23 (70%) | 19/68 | (reference) | | | | | |
| single_new | 28 | 19 (68%) | 10/68 | -0.02 | [-0.24, +0.20] | 0.792 | -0.13 | [-0.30, -0.02] | 0.010 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.
| single_old | 33 | 8 (24%) | 5/68 | -0.45 | [-0.70, -0.19] | 0.000 | -0.21 | [-0.37, -0.08] | 0.000 |

## `single`, second reader (v4_test), PaperQA2 on the ret corpus: new rule (answer order), then the m most confident new ledger genes of the stored run
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 43 | 21 (49%) | 14/68 | (reference) | | | | | |
| single_new | 33 | 16 (48%) | 12/68 | -0.00 | [-0.19, +0.21] | 0.937 | -0.03 | [-0.08, +0.00] | 0.251 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.
| single_old | 43 | 6 (14%) | 3/68 | -0.35 | [-0.57, -0.15] | 0.000 | -0.16 | [-0.30, -0.07] | 0.000 |

## `iter`, first reader (v2_test), PaperQA2 on the eq corpus: new rule (answer order), then the m most confident new ledger genes of the stored run
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 51 | 27 (53%) | 22/68 | (reference) | | | | | |
| iter_new | 33 | 17 (52%) | 9/68 | -0.01 | [-0.21, +0.19] | 0.897 | -0.19 | [-0.40, -0.03] | 0.009 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.
| iter_old | 51 | 18 (35%) | 11/68 | -0.18 | [-0.38, -0.03] | 0.020 | -0.16 | [-0.36, -0.01] | 0.049 |

## `iter`, first reader (v2_test), PaperQA2 on the ret corpus: new rule (answer order), then the m most confident new ledger genes of the stored run
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 45 | 25 (56%) | 22/68 | (reference) | | | | | |
| iter_new | 32 | 18 (56%) | 10/68 | +0.01 | [-0.16, +0.25] | 0.841 | -0.18 | [-0.39, -0.01] | 0.049 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.
| iter_old | 45 | 16 (36%) | 9/68 | -0.20 | [-0.42, -0.04] | 0.021 | -0.19 | [-0.38, -0.04] | 0.010 |

## `single`, first reader (v2_test), PaperQA2 on the eq corpus: new rule (answer order), then the m most confident new ledger genes of the stored run
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 45 | 39 (87%) | 33/68 | (reference) | | | | | |
| single_new | 38 | 28 (74%) | 20/68 | -0.13 | [-0.33, -0.00] | 0.047 | -0.19 | [-0.38, +0.00] | 0.062 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.
| single_old | 45 | 24 (53%) | 18/68 | -0.33 | [-0.54, -0.19] | 0.000 | -0.22 | [-0.39, -0.06] | 0.002 |

## `single`, first reader (v2_test), PaperQA2 on the ret corpus: new rule (answer order), then the m most confident new ledger genes of the stored run
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 56 | 41 (73%) | 37/68 | (reference) | | | | | |
| single_new | 41 | 30 (73%) | 20/68 | -0.00 | [-0.28, +0.24] | 0.914 | -0.25 | [-0.43, -0.08] | 0.004 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.
| single_old | 56 | 25 (45%) | 19/68 | -0.29 | [-0.53, -0.11] | 0.003 | -0.26 | [-0.42, -0.13] | 0.000 |
