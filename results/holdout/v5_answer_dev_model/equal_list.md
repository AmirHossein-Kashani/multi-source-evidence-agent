# Equal list length against PaperQA2, dev slice (docs/HOLDOUT_PLAN.md section 12); outcome match: model (results/holdout/v5_outcome_match/outcome_match.json)

## `iter`, first reader (v2_dev), PaperQA2 on the eq corpus: new rule (answer order), then the m most confident new ledger genes of the stored run
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 27 | 24 (89%) | 11/45 | (reference) | | | | | |
| iter_new | 21 | 17 (81%) | 11/45 | -0.08 | [-0.21, +0.00] | 0.101 | +0.00 | [+0.00, +0.00] | 1.000 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.
| iter_old | 27 | 13 (48%) | 5/45 | -0.41 | [-0.76, -0.17] | 0.000 | -0.13 | [-0.31, -0.02] | 0.025 |

## `iter`, first reader (v2_dev), PaperQA2 on the ret corpus: new rule (answer order), then the m most confident new ledger genes of the stored run
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 26 | 16 (62%) | 11/45 | (reference) | | | | | |
| iter_new | 23 | 15 (65%) | 11/45 | +0.04 | [-0.05, +0.18] | 0.488 | +0.00 | [-0.07, +0.07] | 1.000 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.
| iter_old | 26 | 8 (31%) | 4/45 | -0.31 | [-0.60, -0.09] | 0.006 | -0.16 | [-0.34, -0.04] | 0.006 |

## `single`, first reader (v2_dev), PaperQA2 on the eq corpus: new rule (answer order), then the m most confident new ledger genes of the stored run
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 36 | 23 (64%) | 6/45 | (reference) | | | | | |
| single_new | 25 | 18 (72%) | 6/45 | +0.08 | [-0.09, +0.36] | 0.570 | +0.00 | [+0.00, +0.00] | 1.000 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.
| single_old | 36 | 13 (36%) | 5/45 | -0.28 | [-0.50, +0.00] | 0.077 | -0.02 | [-0.12, +0.05] | 0.775 |

## `single`, first reader (v2_dev), PaperQA2 on the ret corpus: new rule (answer order), then the m most confident new ledger genes of the stored run
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 40 | 24 (60%) | 7/45 | (reference) | | | | | |
| single_new | 26 | 18 (69%) | 6/45 | +0.09 | [-0.08, +0.43] | 0.619 | -0.02 | [-0.11, +0.06] | 0.772 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.
| single_old | 40 | 12 (30%) | 4/45 | -0.30 | [-0.53, -0.02] | 0.046 | -0.07 | [-0.21, +0.04] | 0.331 |
