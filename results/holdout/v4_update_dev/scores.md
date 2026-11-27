## Update questions: 17 questions, 35 negative items, 15 later positive items (slices: dev 17)

### Negative items (the later publication reports no association)

| system | slice | questions | items | retrieved | read | reading: gene refuted | reading: gene supported | U1: on the refuting side of the ledger | on the supporting side | refuting side only | both sides | supporting side only | questions with a U1 item | per-question recall (U1) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| iter | all | 17 | 35 | 22/35 (63%) | 21/35 (60%) | 3/35 (9%) | 3/35 (9%) | 3/35 (9%) | 3/35 (9%) | 3/35 (9%) | 0/35 (0%) | 3/35 (9%) | 3/17 | 0.11 |
| iter | dev | 17 | 35 | 22/35 (63%) | 21/35 (60%) | 3/35 (9%) | 3/35 (9%) | 3/35 (9%) | 3/35 (9%) | 3/35 (9%) | 0/35 (0%) | 3/35 (9%) | 3/17 | 0.11 |
| single | all | 17 | 35 | 24/35 (69%) | 23/35 (66%) | 4/35 (11%) | 4/35 (11%) | 4/35 (11%) | 4/35 (11%) | 4/35 (11%) | 0/35 (0%) | 4/35 (11%) | 4/17 | 0.17 |
| single | dev | 17 | 35 | 24/35 (69%) | 23/35 (66%) | 4/35 (11%) | 4/35 (11%) | 4/35 (11%) | 4/35 (11%) | 4/35 (11%) | 0/35 (0%) | 4/35 (11%) | 4/17 | 0.17 |
| iter_old | all | 17 | 35 | 21/35 (60%) | 21/35 (60%) | 5/35 (14%) | 5/35 (14%) | 5/35 (14%) | 5/35 (14%) | 3/35 (9%) | 2/35 (6%) | 3/35 (9%) | 5/17 | 0.23 |
| iter_old | dev | 17 | 35 | 21/35 (60%) | 21/35 (60%) | 5/35 (14%) | 5/35 (14%) | 5/35 (14%) | 5/35 (14%) | 3/35 (9%) | 2/35 (6%) | 3/35 (9%) | 5/17 | 0.23 |
| single_old | all | 17 | 35 | 23/35 (66%) | 9/35 (26%) | 6/35 (17%) | 6/35 (17%) | 6/35 (17%) | 6/35 (17%) | 3/35 (9%) | 3/35 (9%) | 3/35 (9%) | 5/17 | 0.25 |
| single_old | dev | 17 | 35 | 23/35 (66%) | 9/35 (26%) | 6/35 (17%) | 6/35 (17%) | 6/35 (17%) | 6/35 (17%) | 3/35 (9%) | 3/35 (9%) | 3/35 (9%) | 5/17 | 0.25 |

### Later positive items in the same questions (the later publication reports an association)

| system | slice | items | retrieved | read | on the supporting side (correct) | on the refuting side (false refutation) |
|---|---|---|---|---|---|---|
| iter | all | 15 | 5/15 (33%) | 5/15 (33%) | 4/15 (27%) | 0/15 (0%) |
| iter | dev | 15 | 5/15 (33%) | 5/15 (33%) | 4/15 (27%) | 0/15 (0%) |
| single | all | 15 | 8/15 (53%) | 6/15 (40%) | 5/15 (33%) | 0/15 (0%) |
| single | dev | 15 | 8/15 (53%) | 6/15 (40%) | 5/15 (33%) | 0/15 (0%) |
| iter_old | all | 15 | 5/15 (33%) | 4/15 (27%) | 4/15 (27%) | 0/15 (0%) |
| iter_old | dev | 15 | 5/15 (33%) | 4/15 (27%) | 4/15 (27%) | 0/15 (0%) |
| single_old | all | 15 | 6/15 (40%) | 4/15 (27%) | 4/15 (27%) | 1/15 (7%) |
| single_old | dev | 15 | 6/15 (40%) | 4/15 (27%) | 4/15 (27%) | 1/15 (7%) |

### Subset: pairs whose first negative evidence is later than the cut-off (7 items; their label in the old table was set back to "associated")

| system | retrieved | read | U1 | the gene's ledger group is marked disputed |
|---|---|---|---|---|
| iter | 5/7 | 5/7 | 1/7 | 2/7 |
| single | 5/7 | 5/7 | 1/7 | 3/7 |
| iter_old | 5/7 | 5/7 | 2/7 | 2/7 |
| single_old | 5/7 | 2/7 | 2/7 | 3/7 |

### Paired differences `iter` minus `single` (cluster bootstrap over questions, B=5000)

| slice | measure | iter | single | difference | 95% interval | p |
|---|---|---|---|---|---|---|
| all | U1, item recall (main measure) | 0.09 | 0.11 | -0.03 | [-0.13, +0.00] | 0.724 |
| all | retrieved, item recall | 0.63 | 0.69 | -0.06 | [-0.24, +0.05] | 0.449 |
| all | read, item recall | 0.60 | 0.66 | -0.06 | [-0.25, +0.05] | 0.424 |
| all | reading: gene refuted, item recall | 0.09 | 0.11 | -0.03 | [-0.13, +0.00] | 0.724 |
| all | refuting side only, item share | 0.09 | 0.11 | -0.03 | [-0.13, +0.00] | 0.724 |
| all | both sides, item share | 0.00 | 0.00 | +0.00 | [+0.00, +0.00] | 1.000 |
| all | supporting side only, item share | 0.09 | 0.11 | -0.03 | [-0.18, +0.09] | 0.792 |
| all | U1, per-question recall | 0.11 | 0.17 | -0.06 | [-0.18, +0.00] | 0.724 |
| dev | U1, item recall (main measure) | 0.09 | 0.11 | -0.03 | [-0.13, +0.00] | 0.724 |
| dev | retrieved, item recall | 0.63 | 0.69 | -0.06 | [-0.24, +0.05] | 0.449 |
| dev | read, item recall | 0.60 | 0.66 | -0.06 | [-0.25, +0.05] | 0.424 |
| dev | reading: gene refuted, item recall | 0.09 | 0.11 | -0.03 | [-0.13, +0.00] | 0.724 |
| dev | refuting side only, item share | 0.09 | 0.11 | -0.03 | [-0.13, +0.00] | 0.724 |
| dev | both sides, item share | 0.00 | 0.00 | +0.00 | [+0.00, +0.00] | 1.000 |
| dev | supporting side only, item share | 0.09 | 0.11 | -0.03 | [-0.18, +0.09] | 0.792 |
| dev | U1, per-question recall | 0.11 | 0.17 | -0.06 | [-0.18, +0.00] | 0.724 |

### Per negative item (r = retrieved, R = read, x = reading refuted the gene, U = refuting side of the ledger, s = supporting side)

| slice | drug | adverse reaction | gene | publication | iter | single | iter_old | single_old |
|---|---|---|---|---|---|---|---|---|
| dev | apixaban | hemorrhage | ABCG2 | 36186466 | rRs | rRs | rRxUs | rRxUs |
| dev | aspirin | adverse cardiovascular events | PEAR1 | 32562573 | - | - | - | - |
| dev | atorvastatin | statin-related myopathy | SLCO1B1 | 32453264,33150478,34114646 | r | rRs | rRxUs | rRxUs |
| dev | carbamazepine | severe cutaneous adverse reactions | EPHX1 | 34350628 | rRxU | rRxU | rRxU | rRxU |
| dev | carbamazepine | severe cutaneous adverse reactions | HLA-A | 33356553,34350628 | rR | rR | rRs | rRs |
| dev | carbamazepine | severe cutaneous adverse reactions | HLA-B | 34350628 | rR | rR | rRs | rRs |
| dev | carbamazepine | toxic epidermal necrolysis | HLA-B | 33910375 | rRs | - | - | - |
| dev | clopidogrel | hemorrhage | CYP2C19 | 32897581 | - | - | - | - |
| dev | clopidogrel | major adverse cardiac events (mace) | CYP2C19 | 32472697 | - | - | - | - |
| dev | clopidogrel | thrombosis | CYP2C19 | 33722066 | - | - | - | - |
| dev | cocaine | cocaine dependence | CHRNA5 | 32152934 | - | rRs | - | rRs |
| dev | docetaxel | neutropenia | CYP3A5 | 34988655 | - | rRxU | - | - |
| dev | irinotecan | diarrhea | UGT1A1 | 36239106 | - | - | - | - |
| dev | methotrexate | mucositis | ABCC2 | 34346513 | rR | rR | rR | r |
| dev | methotrexate | mucositis | ABCC4 | 34346513 | rR | rR | rR | r |
| dev | methotrexate | mucositis | ABCG2 | 34346513 | rR | rR | rR | r |
| dev | methotrexate | mucositis | ATIC | 34346513 | rR | rR | rR | r |
| dev | methotrexate | mucositis | CCND1 | 34346513 | rR | rR | rR | r |
| dev | methotrexate | mucositis | FPGS | 34346513 | rR | rR | rR | r |
| dev | methotrexate | mucositis | GGH | 34346513 | rR | rR | rR | r |
| dev | methotrexate | mucositis | GSTP1 | 34346513 | rR | rR | rR | r |
| dev | methotrexate | mucositis | MTHFD1 | 34346513 | rR | rR | rR | r |
| dev | methotrexate | mucositis | MTHFR | 34346513,35157101 | rRs | rRs | rRs | r |
| dev | methotrexate | mucositis | MTR | 34346513 | rR | rR | rR | r |
| dev | methotrexate | mucositis | MTRR | 34346513 | rR | rR | rR | r |
| dev | methotrexate | mucositis | SLC28A2 | 34346513 | rR | rR | rR | r |
| dev | methotrexate | mucositis | SLCO1B1 | 34346513 | rR | rR | rR | r |
| dev | methotrexate | mucositis | TYMS | 35157101 | - | - | - | - |
| dev | morphine | nausea | SLC22A1 | 34599645 | - | - | - | - |
| dev | oseltamivir | depression | CES1 | 32015454 | rRxU | rRxU | rRxU | rRxU |
| dev | paclitaxel | peripheral neuropathy | ABCB1 | 34280009 | - | - | - | - |
| dev | phenytoin | severe cutaneous adverse reactions | CYP2C9 | 34175889 | - | - | - | - |
| dev | phenytoin | severe cutaneous adverse reactions | HLA-B | 34175889 | - | - | - | - |
| dev | vincristine | peripheral neuropathy | CEP72 | 35150001 | - | r | - | rRxUs |
| dev | vincristine | peripheral neuropathy | CYP3A5 | 35158880 | rRxU | rRxU | rRxU | rRxU |
