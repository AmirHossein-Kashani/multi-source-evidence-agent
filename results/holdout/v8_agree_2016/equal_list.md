## against paperqa_eq_disc
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 37 | 16 (43%) | 3/56 | (reference) | | | | | |
| ours | 34 | 17 (50%) | 6/56 | +0.07 | [-0.03, +0.23] | 0.294 | +0.05 | [+0.00, +0.17] | 0.076 |
| tiered | 34 | 18 (53%) | 5/56 | +0.10 | [-0.02, +0.30] | 0.156 | +0.04 | [+0.00, +0.13] | 0.242 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.
## against paperqa_eq_disc_date
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 29 | 20 (69%) | 6/56 | (reference) | | | | | |
| ours | 29 | 18 (62%) | 6/56 | -0.07 | [-0.13, +0.00] | 0.258 | +0.00 | [-0.03, +0.07] | 1.000 |
| tiered | 29 | 19 (66%) | 6/56 | -0.03 | [-0.06, +0.00] | 0.728 | +0.00 | [+0.00, +0.00] | 1.000 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.
## against paperqa_ret_disc
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 23 | 10 (43%) | 6/56 | (reference) | | | | | |
| ours | 22 | 8 (36%) | 5/56 | -0.07 | [-0.30, +0.10] | 0.459 | -0.02 | [-0.08, +0.00] | 0.724 |
| tiered | 22 | 8 (36%) | 5/56 | -0.07 | [-0.30, +0.10] | 0.459 | -0.02 | [-0.08, +0.00] | 0.724 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.
## against paperqa_ret_disc_date
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 33 | 21 (64%) | 5/56 | (reference) | | | | | |
| ours | 32 | 18 (56%) | 6/56 | -0.07 | [-0.30, +0.06] | 0.280 | +0.02 | [-0.06, +0.09] | 0.791 |
| tiered | 32 | 19 (59%) | 5/56 | -0.04 | [-0.21, +0.09] | 0.530 | +0.00 | [-0.07, +0.05] | 1.000 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.
