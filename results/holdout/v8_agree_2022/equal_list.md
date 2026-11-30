## against paperqa_eq_disc
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 56 | 30 (54%) | 25/68 | (reference) | | | | | |
| ours | 49 | 28 (57%) | 21/68 | +0.04 | [-0.06, +0.16] | 0.516 | -0.06 | [-0.12, -0.01] | 0.026 |
| tiered | 49 | 27 (55%) | 20/68 | +0.02 | [-0.09, +0.15] | 0.848 | -0.07 | [-0.15, -0.02] | 0.009 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.
## against paperqa_eq_disc_date
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 56 | 31 (55%) | 24/68 | (reference) | | | | | |
| ours | 48 | 28 (58%) | 21/68 | +0.03 | [-0.09, +0.16] | 0.595 | -0.04 | [-0.12, +0.03] | 0.338 |
| tiered | 48 | 29 (60%) | 22/68 | +0.05 | [-0.04, +0.17] | 0.307 | -0.03 | [-0.08, +0.00] | 0.266 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.
## against paperqa_ret_disc
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 63 | 33 (52%) | 26/68 | (reference) | | | | | |
| ours | 52 | 31 (60%) | 23/68 | +0.07 | [-0.05, +0.19] | 0.237 | -0.04 | [-0.14, +0.04] | 0.398 |
| tiered | 52 | 31 (60%) | 23/68 | +0.07 | [-0.04, +0.20] | 0.223 | -0.04 | [-0.14, +0.02] | 0.326 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.
## against paperqa_ret_disc_date
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 67 | 41 (61%) | 36/68 | (reference) | | | | | |
| ours | 57 | 36 (63%) | 32/68 | +0.02 | [-0.12, +0.16] | 0.764 | -0.06 | [-0.16, +0.02] | 0.252 |
| tiered | 57 | 35 (61%) | 31/68 | +0.00 | [-0.13, +0.15] | 1.000 | -0.07 | [-0.17, +0.00] | 0.085 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.
