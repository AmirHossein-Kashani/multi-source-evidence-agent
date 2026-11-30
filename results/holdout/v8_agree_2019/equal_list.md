## against paperqa_eq_disc
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 40 | 30 (75%) | 10/45 | (reference) | | | | | |
| ours | 34 | 31 (91%) | 9/45 | +0.16 | [-0.06, +0.44] | 0.293 | -0.02 | [-0.12, +0.05] | 0.769 |
| tiered | 34 | 32 (94%) | 11/45 | +0.19 | [-0.02, +0.46] | 0.141 | +0.02 | [+0.00, +0.08] | 0.735 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.
## against paperqa_eq_disc_date
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 35 | 30 (86%) | 12/45 | (reference) | | | | | |
| ours | 33 | 29 (88%) | 8/45 | +0.02 | [-0.08, +0.20] | 0.812 | -0.09 | [-0.23, +0.00] | 0.078 |
| tiered | 33 | 30 (91%) | 11/45 | +0.05 | [-0.04, +0.22] | 0.436 | -0.02 | [-0.08, +0.00] | 0.719 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.
## against paperqa_ret_disc
### R4. Equal list length against PaperQA2 (per question the first m genes of the answer's candidate list, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 29 | 18 (62%) | 10/45 | (reference) | | | | | |
| ours | 22 | 20 (91%) | 10/45 | +0.29 | [-0.01, +0.49] | 0.103 | +0.00 | [-0.07, +0.06] | 1.000 |
| tiered | 22 | 21 (95%) | 12/45 | +0.33 | [+0.06, +0.51] | 0.023 | +0.04 | [+0.00, +0.12] | 0.250 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.
