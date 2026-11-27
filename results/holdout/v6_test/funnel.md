# Where the gold items are found and lost: results/holdout/v6_test

| run | items | retrieved | by lane A | by lane B | lane only | read | in ledger | candidate | on question | listed |
|---|---|---|---|---|---|---|---|---|---|---|
| disc | 68 | 57 | 30 | 22 | 33 | 51 | 45 | 41 | 39 | 35 |
| disc_plain | 68 | 57 | 30 | 22 | 33 | 51 | 45 | 41 | 39 | 35 |
| disc_lead | 68 | 57 | 30 | 22 | 33 | 51 | 45 | 41 | 39 | 35 |
| single_v4 | 68 | 27 | 0 | 0 | 0 | 27 | 28 | 26 | - | 17 |
| iter_v4 | 68 | 27 | 0 | 0 | 0 | 24 | 28 | 24 | - | 20 |
| single_rule12 | 68 | 27 | 0 | 0 | 0 | 27 | 28 | 26 | - | 22 |
| iter_rule12 | 68 | 27 | 0 | 0 | 0 | 24 | 28 | 24 | - | 17 |

| run | questions | retrieved per question | read per question | lane A hits | lane B hits | lane B kept | reading records from the lane |
|---|---|---|---|---|---|---|---|
| disc | 33 | 38.6 | 31.8 | 14.5 | 26.8 | 2.1 | 12.8 |
| disc_plain | 33 | 38.6 | 31.8 | 14.5 | 26.8 | 2.1 | 12.8 |
| disc_lead | 33 | 38.6 | 31.8 | 14.5 | 26.8 | 2.1 | 12.8 |
| single_v4 | 33 | 45.0 | 33.9 | 0.0 | 0.0 | 0.0 | 0.0 |
| iter_v4 | 33 | 38.7 | 33.9 | 0.0 | 0.0 | 0.0 | 0.0 |
| single_rule12 | 33 | 45.0 | 33.9 | 0.0 | 0.0 | 0.0 | 0.0 |
| iter_rule12 | 33 | 38.7 | 33.9 | 0.0 | 0.0 | 0.0 | 0.0 |

Gold items that the answer does not list, and the first step that lost them:

| run | drug | outcome | gene | lost at |
|---|---|---|---|---|
| disc | asparaginase | hypersensitivity | ATL2 | in ledger |
| disc | asparaginase | venous thromboembolism | F5 | retrieved |
| disc | bevacizumab | hypertension | KCNAB1 | candidate |
| disc | carbamazepine | hypersensitivity | HLA-DQA1 | in ledger |
| disc | cisplatin | nephrotoxicity | TRPA1 | retrieved |
| disc | cisplatin | ototoxicity | CERS6 | retrieved |
| disc | cisplatin | ototoxicity | TLR4 | retrieved |
| disc | clopidogrel | hemorrhage | MIR6076 | retrieved |
| disc | imatinib | hypersensitivity | CCL5 | in ledger |
| disc | imatinib | myelosuppression | NR1I2 | retrieved |
| disc | irinotecan | neutropenia | HLA-DQB3 | read |
| disc | irinotecan | neutropenia | HLA-B | read |
| disc | irinotecan | neutropenia | ALOX5 | read |
| disc | irinotecan | neutropenia | NR3C1 | read |
| disc | irinotecan | neutropenia | VKORC1 | read |
| disc | methamphetamine | psychosis | DRD4 | on question |
| disc | morphine | nausea | BDNF | on question |
| disc | morphine | nausea | IL2 | candidate |
| disc | paclitaxel | anemia | CYP2E1 | retrieved |
| disc | paclitaxel | peripheral neuropathy | CYP17A1 | retrieved |
| disc | paclitaxel | peripheral neuropathy | CYP2E1 | retrieved |
| disc | paclitaxel | peripheral neuropathy | CYP2D6 | retrieved |
| disc | penicillin g | hypersensitivity | HLA-DPB1 | retrieved |
| disc | sulfasalazine | severe cutaneous adverse reactions | HLA-A | read |
| disc | sunitinib | cardiotoxicity | CYP4F2 | in ledger |
| disc | valproic acid | hepatotoxicity | ACOT1 | in ledger |
| disc | valproic acid | hepatotoxicity | GABPA | in ledger |
| disc | valproic acid | hepatotoxicity | NQO1 | in ledger |
| disc | valproic acid | hepatotoxicity | PPARA | in ledger |
| disc | vincristine | neurotoxicity | ACTN1 | the list rule |
| disc | vincristine | neurotoxicity | ARHGAP5 | the list rule |
| disc | vincristine | neurotoxicity | VTI1A | the list rule |
| disc | vincristine | neurotoxicity | ZFAND3 | the list rule |
| disc_plain | asparaginase | hypersensitivity | ATL2 | in ledger |
| disc_plain | asparaginase | venous thromboembolism | F5 | retrieved |
| disc_plain | bevacizumab | hypertension | KCNAB1 | candidate |
| disc_plain | carbamazepine | hypersensitivity | HLA-DQA1 | in ledger |
| disc_plain | cisplatin | nephrotoxicity | TRPA1 | retrieved |
| disc_plain | cisplatin | ototoxicity | CERS6 | retrieved |
| disc_plain | cisplatin | ototoxicity | TLR4 | retrieved |
| disc_plain | clopidogrel | hemorrhage | MIR6076 | retrieved |
| disc_plain | imatinib | hypersensitivity | CCL5 | in ledger |
| disc_plain | imatinib | myelosuppression | NR1I2 | retrieved |
| disc_plain | irinotecan | neutropenia | HLA-DQB3 | read |
| disc_plain | irinotecan | neutropenia | HLA-B | read |
| disc_plain | irinotecan | neutropenia | ALOX5 | read |
| disc_plain | irinotecan | neutropenia | NR3C1 | read |
| disc_plain | irinotecan | neutropenia | VKORC1 | read |
| disc_plain | methamphetamine | psychosis | DRD4 | on question |
| disc_plain | morphine | nausea | BDNF | on question |
| disc_plain | morphine | nausea | IL2 | candidate |
| disc_plain | paclitaxel | anemia | CYP2E1 | retrieved |
| disc_plain | paclitaxel | peripheral neuropathy | CYP17A1 | retrieved |
| disc_plain | paclitaxel | peripheral neuropathy | CYP2E1 | retrieved |
| disc_plain | paclitaxel | peripheral neuropathy | CYP2D6 | retrieved |
| disc_plain | penicillin g | hypersensitivity | HLA-DPB1 | retrieved |
| disc_plain | sulfasalazine | severe cutaneous adverse reactions | HLA-A | read |
| disc_plain | sunitinib | cardiotoxicity | CYP4F2 | in ledger |
| disc_plain | valproic acid | hepatotoxicity | ACOT1 | in ledger |
| disc_plain | valproic acid | hepatotoxicity | GABPA | in ledger |
| disc_plain | valproic acid | hepatotoxicity | NQO1 | in ledger |
| disc_plain | valproic acid | hepatotoxicity | PPARA | in ledger |
| disc_plain | vincristine | neurotoxicity | ACTN1 | the list rule |
| disc_plain | vincristine | neurotoxicity | ARHGAP5 | the list rule |
| disc_plain | vincristine | neurotoxicity | VTI1A | the list rule |
| disc_plain | vincristine | neurotoxicity | ZFAND3 | the list rule |
| disc_lead | asparaginase | hypersensitivity | ATL2 | in ledger |
| disc_lead | asparaginase | venous thromboembolism | F5 | retrieved |
| disc_lead | bevacizumab | hypertension | KCNAB1 | candidate |
| disc_lead | carbamazepine | hypersensitivity | HLA-DQA1 | in ledger |
| disc_lead | cisplatin | nephrotoxicity | TRPA1 | retrieved |
| disc_lead | cisplatin | ototoxicity | CERS6 | retrieved |
| disc_lead | cisplatin | ototoxicity | TLR4 | retrieved |
| disc_lead | clopidogrel | hemorrhage | MIR6076 | retrieved |
| disc_lead | imatinib | hypersensitivity | CCL5 | in ledger |
| disc_lead | imatinib | myelosuppression | NR1I2 | retrieved |
| disc_lead | irinotecan | neutropenia | HLA-DQB3 | read |
| disc_lead | irinotecan | neutropenia | HLA-B | read |
| disc_lead | irinotecan | neutropenia | ALOX5 | read |
| disc_lead | irinotecan | neutropenia | NR3C1 | read |
| disc_lead | irinotecan | neutropenia | VKORC1 | read |
| disc_lead | methamphetamine | psychosis | DRD4 | on question |
| disc_lead | morphine | nausea | BDNF | on question |
| disc_lead | morphine | nausea | IL2 | candidate |
| disc_lead | paclitaxel | anemia | CYP2E1 | retrieved |
| disc_lead | paclitaxel | peripheral neuropathy | CYP17A1 | retrieved |
| disc_lead | paclitaxel | peripheral neuropathy | CYP2E1 | retrieved |
| disc_lead | paclitaxel | peripheral neuropathy | CYP2D6 | retrieved |
| disc_lead | penicillin g | hypersensitivity | HLA-DPB1 | retrieved |
| disc_lead | sulfasalazine | severe cutaneous adverse reactions | HLA-A | read |
| disc_lead | sunitinib | cardiotoxicity | CYP4F2 | in ledger |
| disc_lead | valproic acid | hepatotoxicity | ACOT1 | in ledger |
| disc_lead | valproic acid | hepatotoxicity | GABPA | in ledger |
| disc_lead | valproic acid | hepatotoxicity | NQO1 | in ledger |
| disc_lead | valproic acid | hepatotoxicity | PPARA | in ledger |
| disc_lead | vincristine | neurotoxicity | ACTN1 | the list rule |
| disc_lead | vincristine | neurotoxicity | ARHGAP5 | the list rule |
| disc_lead | vincristine | neurotoxicity | METTL8 | the list rule |
| disc_lead | vincristine | neurotoxicity | VTI1A | the list rule |
| single_v4 | apixaban | intracranial hemorrhage | APOE | retrieved |
| single_v4 | asparaginase | hypersensitivity | ATL2 | retrieved |
| single_v4 | asparaginase | thrombosis | IL16 | retrieved |
| single_v4 | asparaginase | venous thromboembolism | F5 | retrieved |
| single_v4 | azathioprine | leukopenia | RRM1 | retrieved |
| single_v4 | bevacizumab | hypertension | KCNAB1 | candidate |
| single_v4 | bortezomib | peripheral neuropathy | CBS | retrieved |
| single_v4 | carbamazepine | hypersensitivity | HLA-DQA1 | retrieved |
| single_v4 | cisplatin | nephrotoxicity | TRPA1 | retrieved |
| single_v4 | cisplatin | ototoxicity | CERS6 | retrieved |
| single_v4 | clopidogrel | hemorrhage | MIR6076 | retrieved |
| single_v4 | dexmedetomidine | bradycardia | CACNA2D2 | the list rule |
| single_v4 | dexmedetomidine | bradycardia | UGT2B10 | the list rule |
| single_v4 | dexmedetomidine | bradycardia | NR1I2 | the list rule |
| single_v4 | imatinib | hypersensitivity | CCL5 | in ledger |
| single_v4 | imatinib | myelosuppression | NR1I2 | retrieved |
| single_v4 | imatinib | myelosuppression | MAPK1 | the list rule |
| single_v4 | imatinib | myelosuppression | SHC1 | the list rule |
| single_v4 | irinotecan | neutropenia | NR3C1 | the list rule |
| single_v4 | irinotecan | neutropenia | VKORC1 | the list rule |
| single_v4 | methamphetamine | psychosis | DRD4 | retrieved |
| single_v4 | morphine | nausea | IL6 | retrieved |
| single_v4 | morphine | nausea | IL6R | retrieved |
| single_v4 | morphine | nausea | BDNF | retrieved |
| single_v4 | morphine | nausea | IL2 | retrieved |
| single_v4 | paclitaxel | anemia | CYP2E1 | retrieved |
| single_v4 | paclitaxel | peripheral neuropathy | CYP17A1 | retrieved |
| single_v4 | paclitaxel | peripheral neuropathy | CYP2E1 | retrieved |
| single_v4 | paclitaxel | peripheral neuropathy | CYP2D6 | retrieved |
| single_v4 | penicillin g | hypersensitivity | HLA-DPB1 | retrieved |
| single_v4 | regorafenib | erythema multiforme | RORC | the list rule |
| single_v4 | sulfasalazine | severe cutaneous adverse reactions | HLA-A | retrieved |
| single_v4 | sunitinib | cardiotoxicity | CYP4F2 | in ledger |
| single_v4 | valproic acid | hepatotoxicity | ACOT1 | retrieved |
| single_v4 | valproic acid | hepatotoxicity | GABPA | retrieved |
| single_v4 | valproic acid | hepatotoxicity | NQO1 | retrieved |
| single_v4 | valproic acid | hepatotoxicity | PPARA | retrieved |
| single_v4 | varenicline | sleep disorders | ICAM5 | retrieved |
| single_v4 | vincristine | neurotoxicity | ACTN1 | retrieved |
| single_v4 | vincristine | neurotoxicity | PAPPA | retrieved |
| single_v4 | vincristine | neurotoxicity | NRG3 | retrieved |
| single_v4 | vincristine | neurotoxicity | LRRTM3 | retrieved |
| single_v4 | vincristine | neurotoxicity | ARHGAP5 | retrieved |
| single_v4 | vincristine | neurotoxicity | METTL8 | retrieved |
| single_v4 | vincristine | neurotoxicity | NFIB | retrieved |
| single_v4 | vincristine | neurotoxicity | MCM3AP | retrieved |
| single_v4 | vincristine | neurotoxicity | SPDYA | retrieved |
| single_v4 | vincristine | neurotoxicity | PDE4D | retrieved |
| single_v4 | vincristine | neurotoxicity | FBN2 | retrieved |
| single_v4 | vincristine | neurotoxicity | VTI1A | retrieved |
| single_v4 | vincristine | neurotoxicity | ZFAND3 | retrieved |
| iter_v4 | allopurinol | severe cutaneous adverse reactions | CCHCR1 | retrieved |
| iter_v4 | apixaban | intracranial hemorrhage | APOE | retrieved |
| iter_v4 | asparaginase | hypersensitivity | ATL2 | retrieved |
| iter_v4 | asparaginase | thrombosis | IL16 | retrieved |
| iter_v4 | asparaginase | venous thromboembolism | F5 | retrieved |
| iter_v4 | azathioprine | leukopenia | RRM1 | retrieved |
| iter_v4 | bevacizumab | hypertension | KCNAB1 | candidate |
| iter_v4 | carbamazepine | hypersensitivity | HLA-DQA1 | read |
| iter_v4 | cisplatin | nephrotoxicity | TRPA1 | retrieved |
| iter_v4 | cisplatin | ototoxicity | CERS6 | retrieved |
| iter_v4 | cisplatin | ototoxicity | TLR4 | retrieved |
| iter_v4 | clopidogrel | hemorrhage | MIR6076 | retrieved |
| iter_v4 | dexmedetomidine | bradycardia | CACNA2D2 | the list rule |
| iter_v4 | dexmedetomidine | bradycardia | ADRA2B | the list rule |
| iter_v4 | dexmedetomidine | bradycardia | NR1I2 | the list rule |
| iter_v4 | escitalopram | long QT syndrome | KCNH2 | retrieved |
| iter_v4 | imatinib | hypersensitivity | CCL5 | in ledger |
| iter_v4 | imatinib | myelosuppression | MAPK1 | read |
| iter_v4 | imatinib | myelosuppression | SHC1 | read |
| iter_v4 | methamphetamine | psychosis | DRD4 | retrieved |
| iter_v4 | morphine | nausea | IL6 | retrieved |
| iter_v4 | morphine | nausea | IL6R | retrieved |
| iter_v4 | morphine | nausea | BDNF | retrieved |
| iter_v4 | morphine | nausea | IL2 | retrieved |
| iter_v4 | paclitaxel | peripheral neuropathy | CYP17A1 | retrieved |
| iter_v4 | paclitaxel | peripheral neuropathy | CYP2E1 | retrieved |
| iter_v4 | paclitaxel | peripheral neuropathy | CYP2D6 | retrieved |
| iter_v4 | penicillin g | hypersensitivity | HLA-DPB1 | retrieved |
| iter_v4 | rivaroxaban | hemorrhage | SUSD3 | retrieved |
| iter_v4 | sunitinib | cardiotoxicity | CYP4F2 | retrieved |
| iter_v4 | valproic acid | hepatotoxicity | ACOT1 | retrieved |
| iter_v4 | valproic acid | hepatotoxicity | GABPA | retrieved |
| iter_v4 | valproic acid | hepatotoxicity | NQO1 | retrieved |
| iter_v4 | valproic acid | hepatotoxicity | PPARA | retrieved |
| iter_v4 | varenicline | sleep disorders | ICAM5 | retrieved |
| iter_v4 | vincristine | neurotoxicity | ACTN1 | retrieved |
| iter_v4 | vincristine | neurotoxicity | PAPPA | retrieved |
| iter_v4 | vincristine | neurotoxicity | NRG3 | retrieved |
| iter_v4 | vincristine | neurotoxicity | LRRTM3 | retrieved |
| iter_v4 | vincristine | neurotoxicity | ARHGAP5 | retrieved |
| iter_v4 | vincristine | neurotoxicity | METTL8 | retrieved |
| iter_v4 | vincristine | neurotoxicity | NFIB | retrieved |
| iter_v4 | vincristine | neurotoxicity | MCM3AP | retrieved |
| iter_v4 | vincristine | neurotoxicity | SPDYA | retrieved |
| iter_v4 | vincristine | neurotoxicity | PDE4D | retrieved |
| iter_v4 | vincristine | neurotoxicity | FBN2 | retrieved |
| iter_v4 | vincristine | neurotoxicity | VTI1A | retrieved |
| iter_v4 | vincristine | neurotoxicity | ZFAND3 | retrieved |
| single_rule12 | apixaban | intracranial hemorrhage | APOE | retrieved |
| single_rule12 | asparaginase | hypersensitivity | ATL2 | retrieved |
| single_rule12 | asparaginase | thrombosis | IL16 | retrieved |
| single_rule12 | asparaginase | venous thromboembolism | F5 | retrieved |
| single_rule12 | azathioprine | leukopenia | RRM1 | retrieved |
| single_rule12 | bevacizumab | hypertension | KCNAB1 | candidate |
| single_rule12 | bortezomib | peripheral neuropathy | CBS | retrieved |
| single_rule12 | carbamazepine | hypersensitivity | HLA-DQA1 | retrieved |
| single_rule12 | cisplatin | nephrotoxicity | TRPA1 | retrieved |
| single_rule12 | cisplatin | ototoxicity | CERS6 | retrieved |
| single_rule12 | clopidogrel | hemorrhage | MIR6076 | retrieved |
| single_rule12 | dexmedetomidine | bradycardia | CACNB2 | the list rule |
| single_rule12 | dexmedetomidine | bradycardia | CACNA2D2 | the list rule |
| single_rule12 | dexmedetomidine | bradycardia | UGT2B10 | the list rule |
| single_rule12 | dexmedetomidine | bradycardia | NR1I2 | the list rule |
| single_rule12 | imatinib | hypersensitivity | CCL5 | in ledger |
| single_rule12 | imatinib | myelosuppression | NR1I2 | retrieved |
| single_rule12 | methamphetamine | psychosis | DRD4 | retrieved |
| single_rule12 | morphine | nausea | IL6 | retrieved |
| single_rule12 | morphine | nausea | IL6R | retrieved |
| single_rule12 | morphine | nausea | BDNF | retrieved |
| single_rule12 | morphine | nausea | IL2 | retrieved |
| single_rule12 | paclitaxel | anemia | CYP2E1 | retrieved |
| single_rule12 | paclitaxel | peripheral neuropathy | CYP17A1 | retrieved |
| single_rule12 | paclitaxel | peripheral neuropathy | CYP2E1 | retrieved |
| single_rule12 | penicillin g | hypersensitivity | HLA-DPB1 | retrieved |
| single_rule12 | sulfasalazine | severe cutaneous adverse reactions | HLA-A | retrieved |
| single_rule12 | sunitinib | cardiotoxicity | CYP4F2 | in ledger |
| single_rule12 | valproic acid | hepatotoxicity | ACOT1 | retrieved |
| single_rule12 | valproic acid | hepatotoxicity | GABPA | retrieved |
| single_rule12 | valproic acid | hepatotoxicity | NQO1 | retrieved |
| single_rule12 | valproic acid | hepatotoxicity | PPARA | retrieved |
| single_rule12 | varenicline | sleep disorders | ICAM5 | retrieved |
| single_rule12 | vincristine | neurotoxicity | ACTN1 | retrieved |
| single_rule12 | vincristine | neurotoxicity | PAPPA | retrieved |
| single_rule12 | vincristine | neurotoxicity | NRG3 | retrieved |
| single_rule12 | vincristine | neurotoxicity | LRRTM3 | retrieved |
| single_rule12 | vincristine | neurotoxicity | ARHGAP5 | retrieved |
| single_rule12 | vincristine | neurotoxicity | METTL8 | retrieved |
| single_rule12 | vincristine | neurotoxicity | NFIB | retrieved |
| single_rule12 | vincristine | neurotoxicity | MCM3AP | retrieved |
| single_rule12 | vincristine | neurotoxicity | SPDYA | retrieved |
| single_rule12 | vincristine | neurotoxicity | PDE4D | retrieved |
| single_rule12 | vincristine | neurotoxicity | FBN2 | retrieved |
| single_rule12 | vincristine | neurotoxicity | VTI1A | retrieved |
| single_rule12 | vincristine | neurotoxicity | ZFAND3 | retrieved |
| iter_rule12 | allopurinol | severe cutaneous adverse reactions | CCHCR1 | retrieved |
| iter_rule12 | apixaban | intracranial hemorrhage | APOE | retrieved |
| iter_rule12 | asparaginase | hypersensitivity | ATL2 | retrieved |
| iter_rule12 | asparaginase | thrombosis | IL16 | retrieved |
| iter_rule12 | asparaginase | venous thromboembolism | F5 | retrieved |
| iter_rule12 | azathioprine | leukopenia | RRM1 | retrieved |
| iter_rule12 | bevacizumab | hypertension | KCNAB1 | candidate |
| iter_rule12 | carbamazepine | hypersensitivity | HLA-DQA1 | read |
| iter_rule12 | cisplatin | nephrotoxicity | TRPA1 | retrieved |
| iter_rule12 | cisplatin | ototoxicity | CERS6 | retrieved |
| iter_rule12 | cisplatin | ototoxicity | TLR4 | retrieved |
| iter_rule12 | clopidogrel | hemorrhage | MIR6076 | retrieved |
| iter_rule12 | dexmedetomidine | bradycardia | CACNB2 | the list rule |
| iter_rule12 | dexmedetomidine | bradycardia | CACNA2D2 | the list rule |
| iter_rule12 | dexmedetomidine | bradycardia | UGT2B10 | the list rule |
| iter_rule12 | dexmedetomidine | bradycardia | ADRA2B | the list rule |
| iter_rule12 | dexmedetomidine | bradycardia | NR1I2 | the list rule |
| iter_rule12 | escitalopram | long QT syndrome | KCNH2 | retrieved |
| iter_rule12 | imatinib | hypersensitivity | CCL5 | in ledger |
| iter_rule12 | imatinib | myelosuppression | MAPK1 | read |
| iter_rule12 | imatinib | myelosuppression | SHC1 | read |
| iter_rule12 | methamphetamine | psychosis | DRD4 | retrieved |
| iter_rule12 | morphine | nausea | IL6 | retrieved |
| iter_rule12 | morphine | nausea | IL6R | retrieved |
| iter_rule12 | morphine | nausea | BDNF | retrieved |
| iter_rule12 | morphine | nausea | IL2 | retrieved |
| iter_rule12 | paclitaxel | anemia | CYP2E1 | the list rule |
| iter_rule12 | paclitaxel | peripheral neuropathy | CYP17A1 | retrieved |
| iter_rule12 | paclitaxel | peripheral neuropathy | CYP2E1 | retrieved |
| iter_rule12 | penicillin g | hypersensitivity | HLA-DPB1 | retrieved |
| iter_rule12 | rivaroxaban | hemorrhage | SUSD3 | retrieved |
| iter_rule12 | sulfasalazine | severe cutaneous adverse reactions | HLA-A | retrieved |
| iter_rule12 | sunitinib | cardiotoxicity | CYP4F2 | retrieved |
| iter_rule12 | valproic acid | hepatotoxicity | ACOT1 | retrieved |
| iter_rule12 | valproic acid | hepatotoxicity | GABPA | retrieved |
| iter_rule12 | valproic acid | hepatotoxicity | NQO1 | retrieved |
| iter_rule12 | valproic acid | hepatotoxicity | PPARA | retrieved |
| iter_rule12 | varenicline | sleep disorders | ICAM5 | retrieved |
| iter_rule12 | vincristine | neurotoxicity | ACTN1 | retrieved |
| iter_rule12 | vincristine | neurotoxicity | PAPPA | retrieved |
| iter_rule12 | vincristine | neurotoxicity | NRG3 | retrieved |
| iter_rule12 | vincristine | neurotoxicity | LRRTM3 | retrieved |
| iter_rule12 | vincristine | neurotoxicity | ARHGAP5 | retrieved |
| iter_rule12 | vincristine | neurotoxicity | METTL8 | retrieved |
| iter_rule12 | vincristine | neurotoxicity | NFIB | retrieved |
| iter_rule12 | vincristine | neurotoxicity | MCM3AP | retrieved |
| iter_rule12 | vincristine | neurotoxicity | SPDYA | retrieved |
| iter_rule12 | vincristine | neurotoxicity | PDE4D | retrieved |
| iter_rule12 | vincristine | neurotoxicity | FBN2 | retrieved |
| iter_rule12 | vincristine | neurotoxicity | VTI1A | retrieved |
| iter_rule12 | vincristine | neurotoxicity | ZFAND3 | retrieved |
