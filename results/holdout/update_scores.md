## Update questions: 46 questions, 76 negative items, 52 later positive items (slices: test 29, dev 17)

### Negative items (the later publication reports no association)

| system | slice | questions | items | retrieved | read | reading: gene refuted | reading: gene supported | U1: on the refuting side of the ledger | on the supporting side | questions with a U1 item | per-question recall (U1) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| iter | all | 46 | 76 | 38/76 (50%) | 36/76 (47%) | 14/76 (18%) | 9/76 (12%) | 13/76 (17%) | 9/76 (12%) | 10/46 | 0.19 |
| iter | test | 29 | 41 | 17/41 (41%) | 15/41 (37%) | 9/41 (22%) | 4/41 (10%) | 8/41 (20%) | 4/41 (10%) | 5/29 | 0.17 |
| iter | dev | 17 | 35 | 21/35 (60%) | 21/35 (60%) | 5/35 (14%) | 5/35 (14%) | 5/35 (14%) | 5/35 (14%) | 5/17 | 0.23 |
| single | all | 46 | 76 | 40/76 (53%) | 25/76 (33%) | 15/76 (20%) | 10/76 (13%) | 14/76 (18%) | 10/76 (13%) | 11/46 | 0.18 |
| single | test | 29 | 41 | 17/41 (41%) | 16/41 (39%) | 9/41 (22%) | 4/41 (10%) | 8/41 (20%) | 4/41 (10%) | 6/29 | 0.13 |
| single | dev | 17 | 35 | 23/35 (66%) | 9/35 (26%) | 6/35 (17%) | 6/35 (17%) | 6/35 (17%) | 6/35 (17%) | 5/17 | 0.25 |
| plainrag | all | 46 | 76 | 35/76 (46%) | 0/76 (0%) | - | - | - | - | - | - |
| plainrag | test | 29 | 41 | 13/41 (32%) | 0/41 (0%) | - | - | - | - | - | - |
| plainrag | dev | 17 | 35 | 22/35 (63%) | 0/35 (0%) | - | - | - | - | - | - |

### Later positive items in the same questions (the later publication reports an association)

| system | slice | items | retrieved | read | on the supporting side (correct) | on the refuting side (false refutation) |
|---|---|---|---|---|---|---|
| iter | all | 52 | 21/52 (40%) | 20/52 (38%) | 16/52 (31%) | 4/52 (8%) |
| iter | test | 37 | 16/37 (43%) | 16/37 (43%) | 12/37 (32%) | 4/37 (11%) |
| iter | dev | 15 | 5/15 (33%) | 4/15 (27%) | 4/15 (27%) | 0/15 (0%) |
| single | all | 52 | 25/52 (48%) | 20/52 (38%) | 18/52 (35%) | 6/52 (12%) |
| single | test | 37 | 19/37 (51%) | 16/37 (43%) | 14/37 (38%) | 5/37 (14%) |
| single | dev | 15 | 6/15 (40%) | 4/15 (27%) | 4/15 (27%) | 1/15 (7%) |
| plainrag | all | 52 | 14/52 (27%) | 0/52 (0%) | - | - |
| plainrag | test | 37 | 9/37 (24%) | 0/37 (0%) | - | - |
| plainrag | dev | 15 | 5/15 (33%) | 0/15 (0%) | - | - |

### Subset: pairs whose first negative evidence is later than the cut-off (14 items; their label in the old table was set back to "associated")

| system | retrieved | read | U1 | the gene's ledger group is marked disputed |
|---|---|---|---|---|
| iter | 9/14 | 8/14 | 3/14 | 4/14 |
| single | 12/14 | 9/14 | 5/14 | 8/14 |

### Paired differences `iter` minus `single` (cluster bootstrap over questions, B=5000)

| slice | measure | iter | single | difference | 95% interval | p |
|---|---|---|---|---|---|---|
| all | U1, item recall (main measure) | 0.17 | 0.18 | -0.01 | [-0.10, +0.08] | 0.900 |
| all | retrieved, item recall | 0.50 | 0.53 | -0.03 | [-0.16, +0.09] | 0.811 |
| all | read, item recall | 0.47 | 0.33 | +0.14 | [-0.16, +0.43] | 0.564 |
| all | reading: gene refuted, item recall | 0.18 | 0.20 | -0.01 | [-0.10, +0.08] | 0.900 |
| all | U1, per-question recall | 0.19 | 0.18 | +0.01 | [-0.07, +0.10] | 0.794 |
| test | U1, item recall (main measure) | 0.20 | 0.20 | +0.00 | [-0.14, +0.16] | 1.000 |
| test | retrieved, item recall | 0.41 | 0.41 | +0.00 | [-0.22, +0.19] | 0.990 |
| test | read, item recall | 0.37 | 0.39 | -0.02 | [-0.24, +0.19] | 0.997 |
| test | reading: gene refuted, item recall | 0.22 | 0.22 | +0.00 | [-0.14, +0.16] | 1.000 |
| test | U1, per-question recall | 0.17 | 0.13 | +0.04 | [-0.09, +0.17] | 0.566 |
| dev | U1, item recall (main measure) | 0.14 | 0.17 | -0.03 | [-0.12, +0.00] | 0.725 |
| dev | retrieved, item recall | 0.60 | 0.66 | -0.06 | [-0.20, +0.00] | 0.252 |
| dev | read, item recall | 0.60 | 0.26 | +0.34 | [-0.20, +0.68] | 0.705 |
| dev | reading: gene refuted, item recall | 0.14 | 0.17 | -0.03 | [-0.12, +0.00] | 0.725 |
| dev | U1, per-question recall | 0.23 | 0.25 | -0.03 | [-0.09, +0.00] | 0.725 |

### Per negative item (r = retrieved, R = read, x = reading refuted the gene, U = refuting side of the ledger, s = supporting side)

| slice | drug | adverse reaction | gene | publication | iter | single | plainrag |
|---|---|---|---|---|---|---|---|
| test | allopurinol | severe cutaneous adverse reactions | HLA-B | 39586937,41035243 | - | - | - |
| test | apixaban | hemorrhage | ABCB1 | 38943286 | rRxU | rRxU | r |
| test | apixaban | hemorrhage | CYP3A5 | 38943286 | rRxU | rR | r |
| test | azathioprine | leukopenia | NUDT15 | 39078179 | rRxUs | rRxUs | - |
| test | azathioprine | leukopenia | TPMT | 39078179 | rRxUs | rRxUs | - |
| test | carbamazepine | drug reaction with eosinophilia and systemic symptoms | HLA-B | 37503628 | rR | - | - |
| test | carbamazepine | maculopapular exanthema | HLA-B | 37503628 | - | - | - |
| test | carbamazepine | stevens-johnson syndrome | HLA-A | 37503628 | rR | - | - |
| test | clopidogrel | hemorrhage | CYP2C19 | 36829258 | - | - | - |
| test | clopidogrel | hemorrhage | PON1 | 37148265 | - | - | - |
| test | clopidogrel | major adverse cardiac events (mace) | PON1 | 37148265 | - | - | - |
| test | cyclophosphamide | infectious disease | CYP2B6 | 37611146 | - | - | - |
| test | dabigatran | hemorrhage | ABCB1 | 42058494 | - | - | - |
| test | doxorubicin | cardiotoxicity | RARG | 36630266 | rRxU | rR | r |
| test | doxorubicin | cardiotoxicity | SLC28A3 | 36630266 | rRxU | rRxU | r |
| test | efavirenz | headache | CYP2B6 | 42110547 | - | - | - |
| test | enalapril | cough | BDKRB2 | 37201212 | rR | rR | r |
| test | enalapril | cough | SLCO1B1 | 37201212 | rRs | rRs | r |
| test | ethanol | alcohol abuse | DRD2 | 37466123 | - | - | - |
| test | ethanol | alcohol abuse | OPRM1 | 37466123 | - | - | - |
| test | fluorouracil | myelosuppression | DPYD | 41020253 | - | - | - |
| test | irinotecan | neutropenia | UGT1A1 | 38497131 | - | - | - |
| test | mercaptopurine | hepatotoxicity | NUDT15 | 37794799 | rRxUs | - | - |
| test | mercaptopurine | myelosuppression | TPMT | 41630471 | - | - | - |
| test | mercaptopurine | neutropenia | FTO | 37256334 | r | rRxU | r |
| test | mercaptopurine | neutropenia | NUDT15 | 41560623 | - | - | - |
| test | mercaptopurine | neutropenia | TPMT | 37251339,41560623 | - | - | - |
| test | methotrexate | liver injury | MTHFR | 36708065 | - | rR | r |
| test | methotrexate | liver injury | PTPN22 | 36708065 | - | rR | r |
| test | methotrexate | liver injury | RAVER2 | 36708065 | - | rRxU | r |
| test | methotrexate | liver injury | SPATA9 | 36708065 | - | rRxU | r |
| test | methotrexate | myelosuppression | ABCB1 | 40029037 | - | - | - |
| test | pegaspargase | hypersensitivity | ARHGAP28 | 41229266 | rRx | rRx | - |
| test | risperidone | extrapyramidal symptoms | DRD2 | 40172663 | - | - | - |
| test | risperidone | extrapyramidal symptoms | HTR2A | 40172663 | - | - | - |
| test | risperidone | hyperprolactinemia | HTR2A | 40172663 | - | - | - |
| test | risperidone | weight gain | DRD2 | 40172663 | rR | - | - |
| test | tamoxifen | asthenia | CYP2D6 | 40214721 | r | rRxUs | r |
| test | ticagrelor | hemorrhage | CYP2C19 | 36890711 | - | - | - |
| test | valproic acid | liver injury | UGT1A6 | 39564784 | rR | rR | r |
| test | warfarin | hemorrhage | VKORC1 | 38470454 | rRxU | r | - |
| dev | apixaban | hemorrhage | ABCG2 | 36186466 | rRxUs | rRxUs | r |
| dev | aspirin | adverse cardiovascular events | PEAR1 | 32562573 | - | - | - |
| dev | atorvastatin | statin-related myopathy | SLCO1B1 | 32453264,33150478,34114646 | rRxUs | rRxUs | r |
| dev | carbamazepine | severe cutaneous adverse reactions | EPHX1 | 34350628 | rRxU | rRxU | r |
| dev | carbamazepine | severe cutaneous adverse reactions | HLA-A | 33356553,34350628 | rRs | rRs | r |
| dev | carbamazepine | severe cutaneous adverse reactions | HLA-B | 34350628 | rRs | rRs | r |
| dev | carbamazepine | toxic epidermal necrolysis | HLA-B | 33910375 | - | - | - |
| dev | clopidogrel | hemorrhage | CYP2C19 | 32897581 | - | - | - |
| dev | clopidogrel | major adverse cardiac events (mace) | CYP2C19 | 32472697 | - | - | - |
| dev | clopidogrel | thrombosis | CYP2C19 | 33722066 | - | - | - |
| dev | cocaine | cocaine dependence | CHRNA5 | 32152934 | - | rRs | r |
| dev | docetaxel | neutropenia | CYP3A5 | 34988655 | - | - | - |
| dev | irinotecan | diarrhea | UGT1A1 | 36239106 | - | - | - |
| dev | methotrexate | mucositis | ABCC2 | 34346513 | rR | r | r |
| dev | methotrexate | mucositis | ABCC4 | 34346513 | rR | r | r |
| dev | methotrexate | mucositis | ABCG2 | 34346513 | rR | r | r |
| dev | methotrexate | mucositis | ATIC | 34346513 | rR | r | r |
| dev | methotrexate | mucositis | CCND1 | 34346513 | rR | r | r |
| dev | methotrexate | mucositis | FPGS | 34346513 | rR | r | r |
| dev | methotrexate | mucositis | GGH | 34346513 | rR | r | r |
| dev | methotrexate | mucositis | GSTP1 | 34346513 | rR | r | r |
| dev | methotrexate | mucositis | MTHFD1 | 34346513 | rR | r | r |
| dev | methotrexate | mucositis | MTHFR | 34346513,35157101 | rRs | r | r |
| dev | methotrexate | mucositis | MTR | 34346513 | rR | r | r |
| dev | methotrexate | mucositis | MTRR | 34346513 | rR | r | r |
| dev | methotrexate | mucositis | SLC28A2 | 34346513 | rR | r | r |
| dev | methotrexate | mucositis | SLCO1B1 | 34346513 | rR | r | r |
| dev | methotrexate | mucositis | TYMS | 35157101 | - | - | - |
| dev | morphine | nausea | SLC22A1 | 34599645 | - | - | - |
| dev | oseltamivir | depression | CES1 | 32015454 | rRxU | rRxU | r |
| dev | paclitaxel | peripheral neuropathy | ABCB1 | 34280009 | - | - | - |
| dev | phenytoin | severe cutaneous adverse reactions | CYP2C9 | 34175889 | - | - | - |
| dev | phenytoin | severe cutaneous adverse reactions | HLA-B | 34175889 | - | - | - |
| dev | vincristine | peripheral neuropathy | CEP72 | 35150001 | - | rRxUs | r |
| dev | vincristine | peripheral neuropathy | CYP3A5 | 35158880 | rRxU | rRxU | - |
