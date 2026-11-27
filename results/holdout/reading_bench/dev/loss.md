[ClinPGx] loaded 3575 clinicalVariants rows, 104412 relationship pairs
[digest] PMID:40048458/PMC11884701: reading the 12 most finding-dense of 13 batches (37 paragraphs; top batch from ['Genetic factors associated with the total PANSS score', 'Genetic factors associated with the total PANSS score']) -- capped by AMG_DIGEST_MAX_BATCHES
[digest] PMID:41136382/PMC12552505: reading the 12 most finding-dense of 13 batches (37 paragraphs; top batch from ['Meta-analysis of two cohorts with adjusting for smoking and valproate use', 'Meta-analysis of two cohorts with adjusting for smoking and valproate use']) -- capped by AMG_DIGEST_MAX_BATCHES
[digest] PMID:42337190/PMC13558313: reading the 12 most finding-dense of 13 batches (42 paragraphs; top batch from ['GG versus GT Comparison', 'GG versus TT Comparison']) -- capped by AMG_DIGEST_MAX_BATCHES
[digest] PMID:42303966/PMC13271889: reading the 12 most finding-dense of 16 batches (46 paragraphs; top batch from ['Reference groups', 'Genotyping']) -- capped by AMG_DIGEST_MAX_BATCHES
[digest] PMID:23340505/PMC3566726: reading the 12 most finding-dense of 19 batches (34 paragraphs; top batch from ['Effects of', 'Effects of']) -- capped by AMG_DIGEST_MAX_BATCHES
[digest] PMID:25127363/PMC4134257: reading the 12 most finding-dense of 16 batches (37 paragraphs; top batch from ['Selection of the model of rs9351963 in', 'Selection of the model of rs9351963 in']) -- capped by AMG_DIGEST_MAX_BATCHES
[digest] PMID:35884569/PMC9321338: reading the 12 most finding-dense of 14 batches (22 paragraphs; top batch from ['3.2. Genomic Analysis', '3.2. Genomic Analysis']) -- capped by AMG_DIGEST_MAX_BATCHES

### Reader `v1` on `dataset/reading_bench/dev.jsonl` (351 points; tables off)

| result | positive | negative | all | share |
|---|---|---|---|---|
| right | 90 | 35 | 125 | 36% |
| symbol in a text part that was read | 32 | 33 | 65 | 19% |
| listed on both sides | 27 | 17 | 44 | 13% |
| symbol not in the text we hold (abstract only) | 14 | 22 | 36 | 10% |
| symbol not in the text we hold (full text) | 5 | 26 | 31 | 9% |
| symbol in a table that the reader did not get | 1 | 15 | 16 | 5% |
| listed with the other direction | 6 | 2 | 8 | 2% |
| listed under another spelling: HLA-B1502 | 1 | 3 | 4 | 1% |
| listed under another spelling: VEGF | 3 | 0 | 3 | 1% |
| no text (no abstract and no open full text) | 3 | 0 | 3 | 1% |
| listed under another spelling: CYP3A53 | 0 | 2 | 2 | 1% |
| listed under another spelling: HLA-B1502,HLA-B1511 | 1 | 0 | 1 | 0% |
| listed under another spelling: CYP2C83 | 0 | 1 | 1 | 0% |
| listed under another spelling: GARS | 1 | 0 | 1 | 0% |
| listed under another spelling: IL1BETA | 1 | 0 | 1 | 0% |
| listed under another spelling: CYP2C92 | 0 | 1 | 1 | 0% |
| listed under another spelling: CYP2C93 | 1 | 0 | 1 | 0% |
| listed under another spelling: UGT | 1 | 0 | 1 | 0% |
| listed under another spelling: CYP2B69 | 0 | 1 | 1 | 0% |
| listed under another spelling: NOS2A | 1 | 0 | 1 | 0% |
| listed under another spelling: HLA-B1502,HLA-B5101,HLA-B1301 | 1 | 0 | 1 | 0% |
| listed under another spelling: CES1A1 | 0 | 1 | 1 | 0% |
| listed under another spelling: CYP3A418,CYP3A41B | 0 | 1 | 1 | 0% |
| symbol in a part that was not read | 1 | 0 | 1 | 0% |
| listed under another spelling: EPHX1C337TC | 0 | 1 | 1 | 0% |

| set | q | PMID | source | gene | ClinPGx | reading | where |
|---|---|---|---|---|---|---|---|
| dev | 0 | 29193002 | - | CYCSP5 | pos | none | no text (no abstract and no open full text) |
| dev | 0 | 29193002 | - | NOTCH4 | pos | none | no text (no abstract and no open full text) |
| dev | 1 | 18595682 | - | FCER1A | neg | none | symbol in a text part that was read |
| dev | 1 | 18595682 | - | FCER1G | pos | none | symbol in a text part that was read |
| dev | 1 | 19019667 | - | ADORA1 | pos | none | symbol in a text part that was read |
| dev | 1 | 19448967 | abstract | IL1B | pos | none | listed under another spelling: IL1BETA |
| dev | 1 | 20513247 | pmc_xml | FSIP1 | pos | both | listed on both sides |
| dev | 1 | 21072201 | pmc_xml | CEP68 | pos | both | listed on both sides |
| dev | 2 | 20168265 | - | HTR3A | pos | none | symbol in a text part that was read |
| dev | 2 | 22722500 | - | ABCB1 | pos | none | symbol in a text part that was read |
| dev | 2 | 22722500 | - | ANKK1 | neg | none | symbol in a text part that was read |
| dev | 2 | 22722500 | - | CYP2D6 | neg | none | symbol in a text part that was read |
| dev | 2 | 22722500 | - | HRH1 | neg | none | symbol in a text part that was read |
| dev | 2 | 40048458 | pmc_xml | ABCB1 | pos | ref | listed with the other direction |
| dev | 2 | 40048458 | pmc_xml | CYP1A2 | pos | both | listed on both sides |
| dev | 2 | 40048458 | pmc_xml | CYP2C19 | pos | both | listed on both sides |
| dev | 2 | 40048458 | pmc_xml | CYP2D6 | pos | ref | listed with the other direction |
| dev | 2 | 40048458 | pmc_xml | DRD4 | pos | none | symbol in a text part that was read |
| dev | 2 | 40048458 | pmc_xml | UGT1A1 | pos | ref | listed with the other direction |
| dev | 2 | 40048458 | pmc_xml | UGT1A4 | pos | ref | listed with the other direction |
| dev | 3 | 41136382 | pmc_xml | UGT2B7 | pos | none | listed under another spelling: UGT |
| dev | 4 | 24533712 | - | ADH1C | pos | none | symbol in a text part that was read |
| dev | 4 | 24533712 | - | ERCC5 | neg | none | symbol in a text part that was read |
| dev | 4 | 24533712 | - | MUTYH | pos | none | symbol in a text part that was read |
| dev | 4 | 24533712 | - | NQO1 | neg | none | symbol in a text part that was read |
| dev | 4 | 24533712 | - | TPMT | pos | none | symbol in a text part that was read |
| dev | 5 | 23873118 | pmc_xml | ADRA2A | neg | both | listed on both sides |
| dev | 6 | 26531821 | - | ABCB1 | pos | none | symbol in a text part that was read |
| dev | 7 | 23172109 | abstract | CYP2A6 | neg | none | symbol not in the text we hold (abstract only) |
| dev | 7 | 23172109 | abstract | NR1I3 | pos | none | symbol not in the text we hold (abstract only) |
| dev | 7 | 23172109 | abstract | UGT2B7 | neg | none | symbol not in the text we hold (abstract only) |
| dev | 7 | 24477223 | abstract | CYP3A4 | neg | none | listed under another spelling: CYP3A418,CYP3A41B |
| dev | 7 | 24477223 | abstract | CYP3A5 | neg | none | listed under another spelling: CYP3A53 |
| dev | 7 | 26774523 | abstract | ABCC9 | neg | none | symbol not in the text we hold (abstract only) |
| dev | 7 | 26774523 | abstract | HNF4A | pos | none | symbol not in the text we hold (abstract only) |
| dev | 7 | 42337190 | pmc_xml | CYP2A7P1 | pos | none | symbol not in the text we hold (full text) |
| dev | 9 | 19132693 | pmc_xml | CHRNA3 | pos | both | listed on both sides |
| dev | 9 | 19132693 | pmc_xml | CHRNA5 | pos | both | listed on both sides |
| dev | 10 | 18565259 | - | TNFRSF1B | pos | none | symbol in a text part that was read |
| dev | 10 | 19005160 | - | FCGR3A | pos | none | no text (no abstract and no open full text) |
| dev | 10 | 24253594 | - | IL6 | pos | none | symbol not in the text we hold (abstract only) |
| dev | 10 | 25823782 | - | FCGR3A | neg | none | symbol in a text part that was read |
| dev | 10 | 32024945 | abstract | HLA-DPB1 | pos | none | symbol in a text part that was read |
| dev | 10 | 32024945 | abstract | HLA-DQB1 | pos | none | symbol not in the text we hold (abstract only) |
| dev | 10 | 32024945 | abstract | HLA-DRB1 | pos | none | symbol in a text part that was read |
| dev | 11 | 22341855 | abstract | NOS2 | pos | none | listed under another spelling: NOS2A |
| dev | 11 | 22341855 | abstract | XPO1 | pos | none | symbol not in the text we hold (abstract only) |
| dev | 11 | 33135175 | abstract | ASTN2 | pos | none | symbol not in the text we hold (abstract only) |
| dev | 11 | 40237651 | abstract | NAT2 | neg | none | symbol in a text part that was read |
| dev | 13 | 18685564 | pmc_xml | ITPA | pos | both | listed on both sides |
| dev | 13 | 25217962 | pmc_xml | HLA-DQA1 | pos | both | listed on both sides |
| dev | 13 | 25217962 | pmc_xml | HLA-DRB1 | pos | both | listed on both sides |
| dev | 14 | 28418010 | abstract | ITPA | neg | none | symbol not in the text we hold (abstract only) |
| dev | 14 | 28418010 | abstract | MTHFR | neg | none | symbol not in the text we hold (abstract only) |
| dev | 14 | 28418010 | abstract | SLCO1B1 | neg | none | symbol not in the text we hold (abstract only) |
| dev | 14 | 28418010 | abstract | TPMT | neg | none | symbol not in the text we hold (abstract only) |
| dev | 15 | 16338275 | - | CYP2B6 | pos | none | symbol in a text part that was read |
| dev | 15 | 16338275 | - | CYP2C19 | neg | none | symbol in a text part that was read |
| dev | 15 | 16338275 | - | CYP2C9 | neg | none | symbol in a text part that was read |
| dev | 15 | 16583408 | - | DRD2 | neg | none | symbol in a text part that was read |
| dev | 15 | 24230997 | - | ALDH5A1 | pos | none | symbol in a text part that was read |
| dev | 15 | 25456329 | pmc_xml | ABCB1 | pos | ref | listed with the other direction |
| dev | 15 | 25456329 | pmc_xml | CYP2B6 | pos | both | listed on both sides |
| dev | 15 | 25556837 | - | ABCB1 | neg | none | symbol in a text part that was read |
| dev | 15 | 25556837 | - | ANKK1 | neg | none | symbol not in the text we hold (abstract only) |
| dev | 15 | 25556837 | - | CYP2B6 | neg | none | symbol in a text part that was read |
| dev | 15 | 25556837 | - | CYP2C19 | neg | none | symbol in a text part that was read |
| dev | 15 | 25556837 | - | CYP3A5 | neg | none | symbol in a text part that was read |
| dev | 15 | 25556837 | - | DRD2 | neg | none | symbol in a text part that was read |
| dev | 15 | 25556837 | - | OPRM1 | neg | none | symbol in a text part that was read |
| dev | 15 | 30907440 | - | CYP2B6 | neg | none | symbol in a text part that was read |
| dev | 15 | 30907440 | - | CYP2D6 | neg | none | symbol in a text part that was read |
| dev | 15 | 38124280 | - | CYP2B6 | pos | none | symbol in a text part that was read |
| dev | 15 | 38993001 | - | ABCB1 | pos | none | symbol in a text part that was read |
| dev | 15 | 38993001 | - | CYP2B6 | pos | none | symbol in a text part that was read |
| dev | 15 | 40346879 | pmc_xml | ABCB1 | neg | both | listed on both sides |
| dev | 15 | 40346879 | pmc_xml | COMT | neg | both | listed on both sides |
| dev | 15 | 40346879 | pmc_xml | OPRM1 | neg | both | listed on both sides |
| dev | 15 | 40346879 | pmc_xml | SLC22A1 | neg | both | listed on both sides |
| dev | 17 | 22912756 | pmc_xml | UGT1A9 | pos | both | listed on both sides |
| dev | 17 | 26830973 | pmc_xml | KDR | pos | none | symbol not in the text we hold (full text) |
| dev | 17 | 26830973 | pmc_xml | VEGFA | pos | none | listed under another spelling: VEGF |
| dev | 18 | 22912756 | pmc_xml | UGT1A9 | pos | both | listed on both sides |
| dev | 18 | 26830973 | pmc_xml | KDR | pos | none | symbol not in the text we hold (full text) |
| dev | 18 | 26830973 | pmc_xml | VEGFA | pos | none | listed under another spelling: VEGF |
| dev | 18 | 27533851 | abstract | UGT1A1 | pos | none | symbol in a text part that was read |
| dev | 19 | 20630084 | pmc_xml | KDR | pos | none | symbol not in the text we hold (full text) |
| dev | 19 | 22912756 | pmc_xml | UGT1A9 | pos | both | listed on both sides |
| dev | 19 | 23237922 | - | ABCC2 | pos | none | symbol in a text part that was read |
| dev | 19 | 23237922 | - | CYP3A5 | neg | none | symbol in a text part that was read |
| dev | 19 | 23237922 | - | UGT1A1 | neg | none | symbol in a text part that was read |
| dev | 19 | 25816720 | abstract | HIF1A | pos | none | symbol not in the text we hold (abstract only) |
| dev | 19 | 25816720 | abstract | KDR | pos | none | symbol not in the text we hold (abstract only) |
| dev | 19 | 26830973 | pmc_xml | KDR | pos | none | symbol not in the text we hold (full text) |
| dev | 19 | 26830973 | pmc_xml | VEGFA | pos | none | listed under another spelling: VEGF |
| dev | 19 | 28289864 | - | ABCG2 | pos | none | symbol in a text part that was read |
| dev | 19 | 39864574 | abstract | KDR | pos | none | symbol not in the text we hold (abstract only) |
| dev | 20 | 15952058 | - | CYP2D6 | neg | none | symbol in a text part that was read |
| dev | 20 | 15952058 | - | UGT2B15 | neg | none | symbol in a text part that was read |
| dev | 20 | 27110128 | - | ABCC2 | pos | none | symbol in a text part that was read |
| dev | 20 | 36373739 | abstract | SLCO2B1 | pos | ref | listed with the other direction |
| dev | 21 | 24614921 | pmc_xml | AGO1 | neg | none | symbol not in the text we hold (full text) |
| dev | 21 | 24614921 | pmc_xml | C5ORF22 | neg | none | symbol not in the text we hold (full text) |
| dev | 21 | 24614921 | pmc_xml | CNOT1 | neg | none | symbol in a table that the reader did not get |
| dev | 21 | 24614921 | pmc_xml | DDX20 | neg | none | symbol in a table that the reader did not get |
| dev | 21 | 24614921 | pmc_xml | GEMIN4 | neg | none | symbol in a table that the reader did not get |
| dev | 21 | 24614921 | pmc_xml | MIR1206 | neg | none | symbol not in the text we hold (full text) |
| dev | 21 | 24614921 | pmc_xml | MIR1307 | neg | none | symbol not in the text we hold (full text) |
| dev | 21 | 24614921 | pmc_xml | MIR146A | neg | none | symbol not in the text we hold (full text) |
| dev | 21 | 24614921 | pmc_xml | MIR2053 | neg | none | symbol not in the text we hold (full text) |
| dev | 21 | 24614921 | pmc_xml | MIR300 | neg | none | symbol not in the text we hold (full text) |
| dev | 21 | 24614921 | pmc_xml | MIR423 | neg | none | symbol not in the text we hold (full text) |
| dev | 21 | 24614921 | pmc_xml | MIR449B | neg | none | symbol not in the text we hold (full text) |
| dev | 21 | 24614921 | pmc_xml | MIR492 | neg | none | symbol not in the text we hold (full text) |
| dev | 21 | 24614921 | pmc_xml | MIR577 | neg | none | symbol not in the text we hold (full text) |
| dev | 21 | 24614921 | pmc_xml | MIR604 | neg | none | symbol not in the text we hold (full text) |
| dev | 21 | 24614921 | pmc_xml | MIR618 | neg | none | symbol not in the text we hold (full text) |
| dev | 21 | 24614921 | pmc_xml | TNRC6A | neg | none | symbol in a table that the reader did not get |
| dev | 21 | 24614921 | pmc_xml | TNRC6B | neg | none | symbol in a table that the reader did not get |
| dev | 21 | 24614921 | pmc_xml | XPO5 | neg | none | symbol in a table that the reader did not get |
| dev | 21 | 30723315 | abstract | ATP5F1E | neg | none | symbol not in the text we hold (abstract only) |
| dev | 21 | 30723315 | abstract | BPHL | neg | none | symbol not in the text we hold (abstract only) |
| dev | 21 | 30723315 | abstract | KANSL1 | neg | none | symbol not in the text we hold (abstract only) |
| update_dev | 1 | 19019667 | - | ADORA1 | pos | none | symbol in a text part that was read |
| update_dev | 1 | 20513247 | pmc_xml | FSIP1 | pos | both | listed on both sides |
| update_dev | 2 | 17600820 | abstract | HTR1D | neg | none | symbol not in the text we hold (abstract only) |
| update_dev | 2 | 17600820 | abstract | HTR2A | neg | none | symbol not in the text we hold (abstract only) |
| update_dev | 2 | 17600820 | abstract | HTR2C | neg | none | symbol not in the text we hold (abstract only) |
| update_dev | 2 | 17600820 | abstract | HTR3A | neg | none | symbol not in the text we hold (abstract only) |
| update_dev | 2 | 17600820 | abstract | HTR5A | neg | none | symbol not in the text we hold (abstract only) |
| update_dev | 2 | 17600820 | abstract | HTR6 | neg | none | symbol not in the text we hold (abstract only) |
| update_dev | 2 | 17600820 | abstract | SLC6A4 | neg | none | symbol in a text part that was read |
| update_dev | 2 | 26376374 | pmc_xml | SLCO1B1 | neg | sup | listed with the other direction |
| update_dev | 2 | 28940218 | abstract | ABCG2 | neg | none | symbol not in the text we hold (abstract only) |
| update_dev | 2 | 31806882 | abstract | CYP2C9 | neg | none | symbol in a text part that was read |
| update_dev | 2 | 32453264 | pmc_xml | SLCO1B1 | neg | both | listed on both sides |
| update_dev | 2 | 33805706 | pmc_xml | CYP3A5 | pos | both | listed on both sides |
| update_dev | 2 | 33805706 | pmc_xml | SLCO1B1 | pos | both | listed on both sides |
| update_dev | 2 | 34114646 | pmc_xml | SLCO1B1 | neg | both | listed on both sides |
| update_dev | 2 | 38254988 | pmc_xml | SLCO1B1 | pos | both | listed on both sides |
| update_dev | 2 | 38493369 | abstract | CYP3A4 | pos | none | symbol in a text part that was read |
| update_dev | 2 | 38809397 | - | ABCG2 | pos | none | symbol in a text part that was read |
| update_dev | 2 | 38809397 | - | SLCO1B1 | pos | none | symbol in a text part that was read |
| update_dev | 2 | 40281622 | pmc_xml | SLCO1B1 | pos | both | listed on both sides |
| update_dev | 3 | 20345939 | abstract | HLA-B | pos | none | listed under another spelling: HLA-B1502 |
| update_dev | 3 | 23551241 | abstract | HLA-B | neg | none | listed under another spelling: HLA-B1502 |
| update_dev | 3 | 34350628 | abstract | EPHX1 | neg | none | listed under another spelling: EPHX1C337TC |
| update_dev | 4 | 21917426 | abstract | HLA-C | neg | none | symbol not in the text we hold (abstract only) |
| update_dev | 4 | 23551241 | abstract | HLA-B | neg | none | listed under another spelling: HLA-B1502 |
| update_dev | 4 | 24496695 | abstract | HLA-B | pos | none | listed under another spelling: HLA-B1502,HLA-B1511 |
| update_dev | 5 | 27213804 | pmc_xml | B4GALT2 | pos | both | listed on both sides |
| update_dev | 5 | 30020015 | abstract | CYP2C19 | pos | none | symbol in a text part that was read |
| update_dev | 5 | 40184070 | pmc_xml | CYP2C19 | pos | both | listed on both sides |
| update_dev | 5 | 42303966 | pmc_xml | ABCB1 | pos | both | listed on both sides |
| update_dev | 5 | 42303966 | pmc_xml | CES1 | neg | none | listed under another spelling: CES1A1 |
| update_dev | 5 | 42303966 | pmc_xml | CYP2C19 | pos | both | listed on both sides |
| update_dev | 5 | 42303966 | pmc_xml | CYP2C9 | pos | both | listed on both sides |
| update_dev | 6 | 24262617 | abstract | CYP2B6 | neg | none | listed under another spelling: CYP2B69 |
| update_dev | 6 | 24262617 | abstract | CYP2C8 | neg | none | listed under another spelling: CYP2C83 |
| update_dev | 6 | 24262617 | abstract | CYP2C9 | neg | none | listed under another spelling: CYP2C92 |
| update_dev | 6 | 24262617 | abstract | CYP3A5 | neg | none | listed under another spelling: CYP3A53 |
| update_dev | 7 | 27213804 | pmc_xml | B4GALT2 | pos | both | listed on both sides |
| update_dev | 7 | 30020015 | abstract | CYP2C19 | pos | none | symbol in a text part that was read |
| update_dev | 8 | 20838391 | pmc_xml | HTR3B | neg | both | listed on both sides |
| update_dev | 8 | 23340505 | pmc_xml | SLC6A3 | pos | none | symbol in a part that was not read |
| update_dev | 9 | 23188068 | pmc_xml | ABCC2 | neg | both | listed on both sides |
| update_dev | 9 | 23188068 | pmc_xml | SLCO1B3 | neg | both | listed on both sides |
| update_dev | 9 | 24193570 | abstract | HNF4A | pos | none | symbol not in the text we hold (abstract only) |
| update_dev | 9 | 24193570 | abstract | NR1I2 | pos | none | symbol in a text part that was read |
| update_dev | 9 | 24193570 | abstract | NR1I3 | pos | none | symbol in a text part that was read |
| update_dev | 9 | 24193570 | abstract | RXRA | pos | none | symbol not in the text we hold (abstract only) |
| update_dev | 9 | 37898586 | abstract | CCL2 | pos | none | symbol not in the text we hold (abstract only) |
| update_dev | 9 | 37898586 | abstract | IL6 | pos | none | symbol not in the text we hold (abstract only) |
| update_dev | 9 | 37898586 | abstract | TNF | pos | none | symbol in a text part that was read |
| update_dev | 9 | 37898586 | abstract | TYMS | pos | none | symbol in a text part that was read |
| update_dev | 10 | 22664479 | abstract | PDZRN3 | pos | none | symbol in a text part that was read |
| update_dev | 10 | 22664479 | abstract | SEMA3C | pos | none | symbol not in the text we hold (abstract only) |
| update_dev | 10 | 25127363 | pmc_xml | KCNQ1 | neg | none | symbol in a text part that was read |
| update_dev | 10 | 25127363 | pmc_xml | SLC1A1 | neg | none | symbol in a table that the reader did not get |
| update_dev | 10 | 25127363 | pmc_xml | SLC25A13 | neg | none | symbol in a table that the reader did not get |
| update_dev | 10 | 25127363 | pmc_xml | TOMM40L | neg | none | symbol in a table that the reader did not get |
| update_dev | 11 | 24241962 | abstract | ABCC2 | neg | none | symbol in a text part that was read |
| update_dev | 11 | 24241962 | abstract | ABCG2 | neg | none | symbol in a text part that was read |
| update_dev | 11 | 24241962 | abstract | SLC19A1 | neg | none | symbol in a text part that was read |
| update_dev | 11 | 27399166 | abstract | ABCB1 | neg | none | symbol in a text part that was read |
| update_dev | 11 | 27399166 | abstract | ATIC | neg | none | symbol in a text part that was read |
| update_dev | 11 | 27399166 | abstract | MTHFR | neg | none | symbol in a text part that was read |
| update_dev | 11 | 33794950 | pmc_xml | ABCB1 | neg | both | listed on both sides |
| update_dev | 11 | 33794950 | pmc_xml | ABCC2 | neg | both | listed on both sides |
| update_dev | 11 | 33794950 | pmc_xml | HTR3A | neg | both | listed on both sides |
| update_dev | 11 | 33794950 | pmc_xml | HTR3B | neg | both | listed on both sides |
| update_dev | 11 | 33794950 | pmc_xml | SLC19A1 | neg | both | listed on both sides |
| update_dev | 11 | 33794950 | pmc_xml | SLCO1B1 | neg | both | listed on both sides |
| update_dev | 11 | 40732356 | pmc_xml | SLCO1B1 | pos | both | listed on both sides |
| update_dev | 11 | 40732356 | pmc_xml | SLCO1B3 | pos | both | listed on both sides |
| update_dev | 14 | 38809628 | pmc_xml | ABCB1 | pos | both | listed on both sides |
| update_dev | 15 | 23551241 | abstract | CYP2C19 | neg | sup | listed with the other direction |
| update_dev | 15 | 23551241 | abstract | HLA-B | neg | none | listed under another spelling: HLA-B1502 |
| update_dev | 15 | 30270535 | abstract | CYP2C9 | pos | none | listed under another spelling: CYP2C93 |
| update_dev | 15 | 30270535 | abstract | HLA-B | pos | none | listed under another spelling: HLA-B1502,HLA-B5101,HLA-B1301 |
| update_dev | 15 | 31646624 | abstract | CYP2C19 | neg | none | symbol in a text part that was read |
| update_dev | 16 | 24614921 | pmc_xml | AGO1 | neg | none | symbol not in the text we hold (full text) |
| update_dev | 16 | 24614921 | pmc_xml | C5ORF22 | neg | none | symbol not in the text we hold (full text) |
| update_dev | 16 | 24614921 | pmc_xml | CNOT1 | neg | none | symbol in a table that the reader did not get |
| update_dev | 16 | 24614921 | pmc_xml | DDX20 | neg | none | symbol in a table that the reader did not get |
| update_dev | 16 | 24614921 | pmc_xml | GEMIN4 | neg | none | symbol in a table that the reader did not get |
| update_dev | 16 | 24614921 | pmc_xml | MIR1206 | neg | none | symbol not in the text we hold (full text) |
| update_dev | 16 | 24614921 | pmc_xml | MIR1307 | neg | none | symbol not in the text we hold (full text) |
| update_dev | 16 | 24614921 | pmc_xml | MIR146A | neg | none | symbol not in the text we hold (full text) |
| update_dev | 16 | 24614921 | pmc_xml | MIR2053 | neg | none | symbol not in the text we hold (full text) |
| update_dev | 16 | 24614921 | pmc_xml | MIR300 | neg | none | symbol not in the text we hold (full text) |
| update_dev | 16 | 24614921 | pmc_xml | MIR423 | neg | none | symbol not in the text we hold (full text) |
| update_dev | 16 | 24614921 | pmc_xml | MIR449B | neg | none | symbol not in the text we hold (full text) |
| update_dev | 16 | 24614921 | pmc_xml | MIR492 | neg | none | symbol not in the text we hold (full text) |
| update_dev | 16 | 24614921 | pmc_xml | MIR577 | neg | none | symbol not in the text we hold (full text) |
| update_dev | 16 | 24614921 | pmc_xml | MIR604 | neg | none | symbol not in the text we hold (full text) |
| update_dev | 16 | 24614921 | pmc_xml | MIR618 | neg | none | symbol not in the text we hold (full text) |
| update_dev | 16 | 24614921 | pmc_xml | TNRC6A | neg | none | symbol in a table that the reader did not get |
| update_dev | 16 | 24614921 | pmc_xml | TNRC6B | neg | none | symbol in a table that the reader did not get |
| update_dev | 16 | 24614921 | pmc_xml | XPO5 | neg | none | symbol in a table that the reader did not get |
| update_dev | 16 | 29115708 | pmc_xml | CYP3A5 | neg | both | listed on both sides |
| update_dev | 16 | 30723315 | abstract | ATP5F1E | neg | none | symbol not in the text we hold (abstract only) |
| update_dev | 16 | 30723315 | abstract | BPHL | neg | none | symbol not in the text we hold (abstract only) |
| update_dev | 16 | 30723315 | abstract | KANSL1 | neg | none | symbol not in the text we hold (abstract only) |
| update_dev | 16 | 35884569 | pmc_xml | GARS1 | pos | none | listed under another spelling: GARS |
| update_dev | 16 | 35884569 | pmc_xml | NDRG1 | pos | none | symbol in a table that the reader did not get |
[digest] PMID:42337190/PMC13558313: reading the 12 most finding-dense of 15 batches (45 paragraphs; top batch from ['GG versus GT Comparison', 'GG versus TT Comparison']) -- capped by AMG_DIGEST_MAX_BATCHES
[digest] PMID:26830973/PMC4735712: reading the 12 most finding-dense of 13 batches (33 paragraphs; top batch from ['Table', 'Table']) -- capped by AMG_DIGEST_MAX_BATCHES
[digest] PMID:26830973/PMC4735712: reading the 12 most finding-dense of 13 batches (33 paragraphs; top batch from ['Table', 'Table']) -- capped by AMG_DIGEST_MAX_BATCHES
[digest] PMID:26830973/PMC4735712: reading the 12 most finding-dense of 13 batches (33 paragraphs; top batch from ['Table', 'Table']) -- capped by AMG_DIGEST_MAX_BATCHES
[digest] PMID:42303966/PMC13271889: reading the 12 most finding-dense of 19 batches (50 paragraphs; top batch from ['Reference groups', 'Genotyping']) -- capped by AMG_DIGEST_MAX_BATCHES
[digest] PMID:23340505/PMC3566726: reading the 12 most finding-dense of 21 batches (38 paragraphs; top batch from ['Effects of', 'Effects of']) -- capped by AMG_DIGEST_MAX_BATCHES
[digest] PMID:25127363/PMC4134257: reading the 12 most finding-dense of 19 batches (40 paragraphs; top batch from ['Selection of the model of rs9351963 in', 'Selection of the model of rs9351963 in']) -- capped by AMG_DIGEST_MAX_BATCHES
[digest] PMID:35884569/PMC9321338: reading the 12 most finding-dense of 17 batches (25 paragraphs; top batch from ['Table']) -- capped by AMG_DIGEST_MAX_BATCHES

### Reader `v2` on `dataset/reading_bench/dev.jsonl` (351 points; tables on)

| result | positive | negative | all | share |
|---|---|---|---|---|
| right | 145 | 70 | 215 | 61% |
| symbol not in the text we hold (abstract only) | 13 | 22 | 35 | 10% |
| symbol in a text part that was read | 15 | 20 | 35 | 10% |
| symbol not in the text we hold (full text) | 5 | 21 | 26 | 7% |
| listed with the other direction | 3 | 15 | 18 | 5% |
| symbol in a table part that was read | 0 | 12 | 12 | 3% |
| listed under another spelling: VEGF | 3 | 0 | 3 | 1% |
| no text (no abstract and no open full text) | 3 | 0 | 3 | 1% |
| symbol in a part that was not read | 1 | 0 | 1 | 0% |
| listed under another spelling: PON1CYP2C19 | 0 | 1 | 1 | 0% |
| listed under another spelling: NOS2A | 1 | 0 | 1 | 0% |
| listed under another spelling: GARS | 1 | 0 | 1 | 0% |

| set | q | PMID | source | gene | ClinPGx | reading | where |
|---|---|---|---|---|---|---|---|
| dev | 0 | 29193002 | - | CYCSP5 | pos | none | no text (no abstract and no open full text) |
| dev | 0 | 29193002 | - | NOTCH4 | pos | none | no text (no abstract and no open full text) |
| dev | 1 | 18595682 | abstract | FCER1A | neg | none | symbol in a text part that was read |
| dev | 2 | 22722500 | abstract | ABCB1 | pos | none | symbol in a text part that was read |
| dev | 2 | 22722500 | abstract | ANKK1 | neg | none | symbol in a text part that was read |
| dev | 2 | 22722500 | abstract | HRH1 | neg | none | symbol in a text part that was read |
| dev | 4 | 24533712 | - | ADH1C | pos | none | symbol in a text part that was read |
| dev | 4 | 24533712 | - | ERCC5 | neg | none | symbol in a text part that was read |
| dev | 4 | 24533712 | - | MUTYH | pos | none | symbol in a text part that was read |
| dev | 4 | 24533712 | - | NQO1 | neg | none | symbol in a text part that was read |
| dev | 4 | 24533712 | - | TPMT | pos | none | symbol in a text part that was read |
| dev | 4 | 35606478 | abstract | CYP2C9 | neg | none | symbol in a text part that was read |
| dev | 5 | 23873118 | pmc_xml | ADRA2A | neg | sup | listed with the other direction |
| dev | 7 | 23172109 | abstract | CYP2A6 | neg | none | symbol not in the text we hold (abstract only) |
| dev | 7 | 23172109 | abstract | NR1I3 | pos | none | symbol not in the text we hold (abstract only) |
| dev | 7 | 23172109 | abstract | UGT2B7 | neg | none | symbol not in the text we hold (abstract only) |
| dev | 7 | 26774523 | abstract | ABCC9 | neg | none | symbol not in the text we hold (abstract only) |
| dev | 7 | 26774523 | abstract | HNF4A | pos | none | symbol not in the text we hold (abstract only) |
| dev | 7 | 36226442 | abstract | HLA-DRB1 | pos | ref | listed with the other direction |
| dev | 7 | 42337190 | pmc_xml | CYP2A7P1 | pos | none | symbol not in the text we hold (full text) |
| dev | 10 | 19005160 | - | FCGR3A | pos | none | no text (no abstract and no open full text) |
| dev | 10 | 32024945 | abstract | HLA-DPB1 | pos | none | symbol in a text part that was read |
| dev | 10 | 32024945 | abstract | HLA-DQB1 | pos | none | symbol not in the text we hold (abstract only) |
| dev | 10 | 32024945 | abstract | HLA-DRB1 | pos | none | symbol in a text part that was read |
| dev | 11 | 22341855 | abstract | NOS2 | pos | none | listed under another spelling: NOS2A |
| dev | 11 | 22341855 | abstract | XPO1 | pos | none | symbol not in the text we hold (abstract only) |
| dev | 11 | 33135175 | abstract | ASTN2 | pos | none | symbol not in the text we hold (abstract only) |
| dev | 11 | 40237651 | abstract | NAT2 | neg | none | symbol in a text part that was read |
| dev | 14 | 28418010 | abstract | ITPA | neg | none | symbol not in the text we hold (abstract only) |
| dev | 14 | 28418010 | abstract | MTHFR | neg | none | symbol not in the text we hold (abstract only) |
| dev | 14 | 28418010 | abstract | SLCO1B1 | neg | none | symbol not in the text we hold (abstract only) |
| dev | 14 | 28418010 | abstract | TPMT | neg | none | symbol not in the text we hold (abstract only) |
| dev | 15 | 25556837 | abstract | ANKK1 | neg | none | symbol not in the text we hold (abstract only) |
| dev | 15 | 30907440 | abstract | CYP2B6 | neg | sup | listed with the other direction |
| dev | 15 | 40346879 | pmc_xml | COMT | neg | sup | listed with the other direction |
| dev | 17 | 26830973 | pmc_xml | KDR | pos | none | symbol not in the text we hold (full text) |
| dev | 17 | 26830973 | pmc_xml | VEGFA | pos | none | listed under another spelling: VEGF |
| dev | 18 | 26830973 | pmc_xml | KDR | pos | none | symbol not in the text we hold (full text) |
| dev | 18 | 26830973 | pmc_xml | VEGFA | pos | none | listed under another spelling: VEGF |
| dev | 18 | 27533851 | abstract | UGT1A1 | pos | ref | listed with the other direction |
| dev | 19 | 20630084 | pmc_xml | KDR | pos | none | symbol not in the text we hold (full text) |
| dev | 19 | 23237922 | abstract | CYP3A5 | neg | none | symbol in a text part that was read |
| dev | 19 | 23237922 | abstract | UGT1A1 | neg | none | symbol in a text part that was read |
| dev | 19 | 25816720 | abstract | HIF1A | pos | none | symbol not in the text we hold (abstract only) |
| dev | 19 | 25816720 | abstract | KDR | pos | none | symbol not in the text we hold (abstract only) |
| dev | 19 | 26830973 | pmc_xml | KDR | pos | none | symbol not in the text we hold (full text) |
| dev | 19 | 26830973 | pmc_xml | VEGFA | pos | none | listed under another spelling: VEGF |
| dev | 19 | 39864574 | abstract | KDR | pos | none | symbol not in the text we hold (abstract only) |
| dev | 20 | 15952058 | abstract | UGT2B15 | neg | sup | listed with the other direction |
| dev | 20 | 36373739 | abstract | SLCO2B1 | pos | none | symbol in a text part that was read |
| dev | 20 | 40375591 | abstract | CYP2D6 | pos | ref | listed with the other direction |
| dev | 21 | 24614921 | pmc_xml | AGO1 | neg | none | symbol not in the text we hold (full text) |
| dev | 21 | 24614921 | pmc_xml | C5ORF22 | neg | none | symbol not in the text we hold (full text) |
| dev | 21 | 24614921 | pmc_xml | CNOT1 | neg | none | symbol in a table part that was read |
| dev | 21 | 24614921 | pmc_xml | DDX20 | neg | none | symbol in a table part that was read |
| dev | 21 | 24614921 | pmc_xml | GEMIN4 | neg | none | symbol in a table part that was read |
| dev | 21 | 24614921 | pmc_xml | MIR1206 | neg | none | symbol not in the text we hold (full text) |
| dev | 21 | 24614921 | pmc_xml | MIR1307 | neg | none | symbol not in the text we hold (full text) |
| dev | 21 | 24614921 | pmc_xml | MIR146A | neg | none | symbol not in the text we hold (full text) |
| dev | 21 | 24614921 | pmc_xml | MIR2053 | neg | none | symbol not in the text we hold (full text) |
| dev | 21 | 24614921 | pmc_xml | MIR300 | neg | sup | listed with the other direction |
| dev | 21 | 24614921 | pmc_xml | MIR423 | neg | none | symbol not in the text we hold (full text) |
| dev | 21 | 24614921 | pmc_xml | MIR449B | neg | none | symbol not in the text we hold (full text) |
| dev | 21 | 24614921 | pmc_xml | MIR577 | neg | none | symbol not in the text we hold (full text) |
| dev | 21 | 24614921 | pmc_xml | MIR618 | neg | none | symbol not in the text we hold (full text) |
| dev | 21 | 24614921 | pmc_xml | TNRC6A | neg | none | symbol in a table part that was read |
| dev | 21 | 24614921 | pmc_xml | TNRC6B | neg | none | symbol in a table part that was read |
| dev | 21 | 24614921 | pmc_xml | XPO5 | neg | none | symbol in a table part that was read |
| dev | 21 | 30723315 | abstract | ATP5F1E | neg | none | symbol not in the text we hold (abstract only) |
| dev | 21 | 30723315 | abstract | BPHL | neg | none | symbol not in the text we hold (abstract only) |
| dev | 21 | 30723315 | abstract | KANSL1 | neg | none | symbol not in the text we hold (abstract only) |
| update_dev | 2 | 17600820 | abstract | HTR1D | neg | none | symbol not in the text we hold (abstract only) |
| update_dev | 2 | 17600820 | abstract | HTR2A | neg | none | symbol not in the text we hold (abstract only) |
| update_dev | 2 | 17600820 | abstract | HTR2C | neg | none | symbol not in the text we hold (abstract only) |
| update_dev | 2 | 17600820 | abstract | HTR3A | neg | none | symbol not in the text we hold (abstract only) |
| update_dev | 2 | 17600820 | abstract | HTR5A | neg | none | symbol not in the text we hold (abstract only) |
| update_dev | 2 | 17600820 | abstract | HTR6 | neg | none | symbol not in the text we hold (abstract only) |
| update_dev | 2 | 17600820 | abstract | SLC6A4 | neg | none | symbol in a text part that was read |
| update_dev | 2 | 26376374 | pmc_xml | SLCO1B1 | neg | sup | listed with the other direction |
| update_dev | 2 | 28940218 | abstract | ABCG2 | neg | none | symbol not in the text we hold (abstract only) |
| update_dev | 2 | 31806882 | abstract | CYP2C9 | neg | none | symbol in a text part that was read |
| update_dev | 2 | 32453264 | pmc_xml | SLCO1B1 | neg | sup | listed with the other direction |
| update_dev | 2 | 34114646 | pmc_xml | SLCO1B1 | neg | sup | listed with the other direction |
| update_dev | 2 | 38493369 | abstract | CYP3A4 | pos | none | symbol in a text part that was read |
| update_dev | 4 | 21917426 | abstract | HLA-C | neg | none | symbol not in the text we hold (abstract only) |
| update_dev | 5 | 30020015 | abstract | CYP2C19 | pos | none | symbol in a text part that was read |
| update_dev | 5 | 42303966 | pmc_xml | CES1 | neg | none | symbol not in the text we hold (full text) |
| update_dev | 6 | 24262617 | abstract | PON1 | neg | none | listed under another spelling: PON1CYP2C19 |
| update_dev | 7 | 30020015 | abstract | CYP2C19 | pos | none | symbol in a text part that was read |
| update_dev | 8 | 20838391 | pmc_xml | HTR3B | neg | sup | listed with the other direction |
| update_dev | 8 | 23340505 | pmc_xml | SLC6A3 | pos | none | symbol in a part that was not read |
| update_dev | 9 | 23188068 | pmc_xml | ABCC2 | neg | sup | listed with the other direction |
| update_dev | 9 | 23188068 | pmc_xml | SLCO1B3 | neg | sup | listed with the other direction |
| update_dev | 9 | 24193570 | abstract | HNF4A | pos | none | symbol not in the text we hold (abstract only) |
| update_dev | 9 | 24193570 | abstract | NR1I2 | pos | none | symbol in a text part that was read |
| update_dev | 9 | 24193570 | abstract | NR1I3 | pos | none | symbol in a text part that was read |
| update_dev | 9 | 24193570 | abstract | RXRA | pos | none | symbol not in the text we hold (abstract only) |
| update_dev | 9 | 37898586 | abstract | CCL2 | pos | none | symbol not in the text we hold (abstract only) |
| update_dev | 9 | 37898586 | abstract | IL6 | pos | none | symbol not in the text we hold (abstract only) |
| update_dev | 9 | 37898586 | abstract | TNF | pos | none | symbol in a text part that was read |
| update_dev | 9 | 37898586 | abstract | TYMS | pos | none | symbol in a text part that was read |
| update_dev | 10 | 17185998 | abstract | UGT1A1 | neg | none | symbol in a text part that was read |
| update_dev | 10 | 22664479 | abstract | PDZRN3 | pos | none | symbol in a text part that was read |
| update_dev | 10 | 22664479 | abstract | SEMA3C | pos | none | symbol not in the text we hold (abstract only) |
| update_dev | 10 | 25127363 | pmc_xml | KCNQ1 | neg | none | symbol in a text part that was read |
| update_dev | 11 | 24241962 | abstract | ABCC2 | neg | none | symbol in a text part that was read |
| update_dev | 11 | 24241962 | abstract | ABCG2 | neg | none | symbol in a text part that was read |
| update_dev | 11 | 24241962 | abstract | SLC19A1 | neg | none | symbol in a text part that was read |
| update_dev | 11 | 27399166 | abstract | ABCB1 | neg | none | symbol in a text part that was read |
| update_dev | 11 | 27399166 | abstract | ATIC | neg | none | symbol in a text part that was read |
| update_dev | 11 | 27399166 | abstract | MTHFR | neg | none | symbol in a text part that was read |
| update_dev | 15 | 23551241 | abstract | CYP2C19 | neg | sup | listed with the other direction |
| update_dev | 15 | 31646624 | abstract | CYP2C19 | neg | none | symbol in a text part that was read |
| update_dev | 16 | 24614921 | pmc_xml | AGO1 | neg | none | symbol not in the text we hold (full text) |
| update_dev | 16 | 24614921 | pmc_xml | C5ORF22 | neg | none | symbol not in the text we hold (full text) |
| update_dev | 16 | 24614921 | pmc_xml | CNOT1 | neg | none | symbol in a table part that was read |
| update_dev | 16 | 24614921 | pmc_xml | DDX20 | neg | none | symbol in a table part that was read |
| update_dev | 16 | 24614921 | pmc_xml | GEMIN4 | neg | none | symbol in a table part that was read |
| update_dev | 16 | 24614921 | pmc_xml | MIR1206 | neg | none | symbol not in the text we hold (full text) |
| update_dev | 16 | 24614921 | pmc_xml | MIR1307 | neg | none | symbol not in the text we hold (full text) |
| update_dev | 16 | 24614921 | pmc_xml | MIR146A | neg | none | symbol not in the text we hold (full text) |
| update_dev | 16 | 24614921 | pmc_xml | MIR2053 | neg | none | symbol not in the text we hold (full text) |
| update_dev | 16 | 24614921 | pmc_xml | MIR300 | neg | sup | listed with the other direction |
| update_dev | 16 | 24614921 | pmc_xml | MIR423 | neg | none | symbol not in the text we hold (full text) |
| update_dev | 16 | 24614921 | pmc_xml | MIR449B | neg | none | symbol not in the text we hold (full text) |
| update_dev | 16 | 24614921 | pmc_xml | MIR492 | neg | sup | listed with the other direction |
| update_dev | 16 | 24614921 | pmc_xml | MIR577 | neg | none | symbol not in the text we hold (full text) |
| update_dev | 16 | 24614921 | pmc_xml | MIR618 | neg | none | symbol not in the text we hold (full text) |
| update_dev | 16 | 24614921 | pmc_xml | TNRC6A | neg | none | symbol in a table part that was read |
| update_dev | 16 | 24614921 | pmc_xml | TNRC6B | neg | none | symbol in a table part that was read |
| update_dev | 16 | 24614921 | pmc_xml | XPO5 | neg | none | symbol in a table part that was read |
| update_dev | 16 | 29115708 | pmc_xml | CYP3A5 | neg | sup | listed with the other direction |
| update_dev | 16 | 30723315 | abstract | ATP5F1E | neg | none | symbol not in the text we hold (abstract only) |
| update_dev | 16 | 30723315 | abstract | BPHL | neg | none | symbol not in the text we hold (abstract only) |
| update_dev | 16 | 30723315 | abstract | KANSL1 | neg | none | symbol not in the text we hold (abstract only) |
| update_dev | 16 | 35884569 | pmc_xml | GARS1 | pos | none | listed under another spelling: GARS |
