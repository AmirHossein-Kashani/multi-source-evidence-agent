# Equal list length against PaperQA2, development slice, first-reader runs (docs/HOLDOUT_PLAN.md 12.3)

## `iter`, PaperQA2 on the eq corpus: new rule (answer order), then first rule (ledger confidence)
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 27 | 24 (89%) | 11/45 | (reference) | | | | | |
| iter_new | 20 | 16 (80%) | 11/45 | -0.09 | [-0.23, +0.00] | 0.086 | +0.00 | [+0.00, +0.00] | 1.000 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.
| iter_old | 27 | 13 (48%) | 5/45 | -0.41 | [-0.76, -0.17] | 0.000 | -0.13 | [-0.31, -0.02] | 0.025 |

## `iter`, PaperQA2 on the ret corpus: new rule (answer order), then first rule (ledger confidence)
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 26 | 16 (62%) | 11/45 | (reference) | | | | | |
| iter_new | 22 | 14 (64%) | 11/45 | +0.02 | [-0.08, +0.18] | 0.716 | +0.00 | [-0.07, +0.07] | 1.000 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.
| iter_old | 26 | 8 (31%) | 4/45 | -0.31 | [-0.60, -0.09] | 0.006 | -0.16 | [-0.34, -0.04] | 0.006 |

## `single`, PaperQA2 on the eq corpus: new rule (answer order), then first rule (ledger confidence)
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 36 | 23 (64%) | 6/45 | (reference) | | | | | |
| single_new | 24 | 17 (71%) | 6/45 | +0.07 | [-0.10, +0.35] | 0.646 | +0.00 | [+0.00, +0.00] | 1.000 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.
| single_old | 36 | 13 (36%) | 5/45 | -0.28 | [-0.50, +0.00] | 0.077 | -0.02 | [-0.12, +0.05] | 0.775 |

## `single`, PaperQA2 on the ret corpus: new rule (answer order), then first rule (ledger confidence)
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 40 | 24 (60%) | 7/45 | (reference) | | | | | |
| single_new | 26 | 17 (65%) | 6/45 | +0.05 | [-0.12, +0.40] | 0.780 | -0.02 | [-0.11, +0.06] | 0.772 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.
| single_old | 40 | 12 (30%) | 4/45 | -0.30 | [-0.53, -0.02] | 0.046 | -0.07 | [-0.21, +0.04] | 0.331 |
