# Where the gold items are found and lost: results/holdout/v6_dev

| run | items | retrieved | by lane A | by lane B | lane only | read | in ledger | candidate | on question | listed |
|---|---|---|---|---|---|---|---|---|---|---|
| disc | 45 | 27 | 26 | 0 | 15 | 26 | 27 | 22 | 22 | 19 |
| disc_plain | 45 | 27 | 26 | 0 | 15 | 26 | 27 | 22 | 22 | 19 |
| disc_lead | 45 | 27 | 26 | 0 | 15 | 26 | 27 | 22 | 22 | 19 |
| single_v4 | 45 | 15 | 0 | 0 | 0 | 10 | 9 | 9 | - | 9 |
| iter_v4 | 45 | 21 | 0 | 0 | 0 | 21 | 19 | 18 | - | 15 |
| single_rule12 | 45 | 15 | 0 | 0 | 0 | 10 | 9 | 9 | - | 9 |
| iter_rule12 | 45 | 21 | 0 | 0 | 0 | 21 | 19 | 18 | - | 17 |

| run | questions | retrieved per question | read per question | lane A hits | lane B hits | lane B kept | reading records from the lane |
|---|---|---|---|---|---|---|---|
| disc | 22 | 39.1 | 31.5 | 15.8 | 27.5 | 1.6 | 13.2 |
| disc_plain | 22 | 39.1 | 31.5 | 15.8 | 27.5 | 1.6 | 13.2 |
| disc_lead | 22 | 39.1 | 31.5 | 15.8 | 27.5 | 1.6 | 13.2 |
| single_v4 | 22 | 45.0 | 32.8 | 0.0 | 0.0 | 0.0 | 0.0 |
| iter_v4 | 22 | 38.0 | 32.8 | 0.0 | 0.0 | 0.0 | 0.0 |
| single_rule12 | 22 | 45.0 | 32.8 | 0.0 | 0.0 | 0.0 | 0.0 |
| iter_rule12 | 22 | 38.0 | 32.8 | 0.0 | 0.0 | 0.0 | 0.0 |

Gold items that the answer does not list, and the first step that lost them:

| run | drug | outcome | gene | lost at |
|---|---|---|---|---|
| disc | clozapine | neutropenia | ELAVL2 | the list rule |
| disc | cyclophosphamide | graft vs host disease | GSTT1 | retrieved |
| disc | ethanol | alcohol abuse | CADM2 | retrieved |
| disc | ethanol | alcohol abuse | DPP6 | retrieved |
| disc | ethanol | alcohol abuse | MED19/TMX2 | retrieved |
| disc | ethanol | alcohol abuse | SLC39A8 | retrieved |
| disc | ethanol | alcohol abuse | THSD7B | retrieved |
| disc | ethanol | alcohol abuse | PDE4B | retrieved |
| disc | ethanol | alcohol abuse | GCKR | retrieved |
| disc | ethanol | alcohol abuse | FUT2 | retrieved |
| disc | ethanol | alcohol abuse | SLC4A8 | retrieved |
| disc | ethanol | alcohol abuse | ARID4A | retrieved |
| disc | ethanol | alcohol abuse | TNRC6A | retrieved |
| disc | isoniazid | liver injury | HLA-B | retrieved |
| disc | isoniazid | liver injury | ASTN2 | retrieved |
| disc | mercaptopurine | infectious disease | SLC22A1 | retrieved |
| disc | mercaptopurine | leukopenia | CYP2A7 | retrieved |
| disc | methadone | pruritus | NECTIN4 | retrieved |
| disc | sorafenib | dermatologic toxicity | MAP2K6 | in ledger |
| disc | sorafenib | diarrhea | WWOX | candidate |
| disc | sorafenib | diarrhea | MAP2K6 | candidate |
| disc | sorafenib | diarrhea | CDH13 | candidate |
| disc | sorafenib | hypertension | PRKCE | in ledger |
| disc | vincristine | peripheral neuropathy | NDRG1 | the list rule |
| disc | vincristine | peripheral neuropathy | GARS1 | in ledger |
| disc | vincristine | peripheral neuropathy | FGD4 | the list rule |
| disc_plain | clozapine | neutropenia | ELAVL2 | the list rule |
| disc_plain | cyclophosphamide | graft vs host disease | GSTT1 | retrieved |
| disc_plain | ethanol | alcohol abuse | CADM2 | retrieved |
| disc_plain | ethanol | alcohol abuse | DPP6 | retrieved |
| disc_plain | ethanol | alcohol abuse | MED19/TMX2 | retrieved |
| disc_plain | ethanol | alcohol abuse | SLC39A8 | retrieved |
| disc_plain | ethanol | alcohol abuse | THSD7B | retrieved |
| disc_plain | ethanol | alcohol abuse | PDE4B | retrieved |
| disc_plain | ethanol | alcohol abuse | GCKR | retrieved |
| disc_plain | ethanol | alcohol abuse | FUT2 | retrieved |
| disc_plain | ethanol | alcohol abuse | SLC4A8 | retrieved |
| disc_plain | ethanol | alcohol abuse | ARID4A | retrieved |
| disc_plain | ethanol | alcohol abuse | TNRC6A | retrieved |
| disc_plain | isoniazid | liver injury | HLA-B | retrieved |
| disc_plain | isoniazid | liver injury | ASTN2 | retrieved |
| disc_plain | mercaptopurine | infectious disease | SLC22A1 | retrieved |
| disc_plain | mercaptopurine | leukopenia | CYP2A7 | retrieved |
| disc_plain | methadone | pruritus | NECTIN4 | retrieved |
| disc_plain | sorafenib | dermatologic toxicity | MAP2K6 | in ledger |
| disc_plain | sorafenib | diarrhea | WWOX | candidate |
| disc_plain | sorafenib | diarrhea | MAP2K6 | candidate |
| disc_plain | sorafenib | diarrhea | CDH13 | candidate |
| disc_plain | sorafenib | hypertension | PRKCE | in ledger |
| disc_plain | vincristine | peripheral neuropathy | NDRG1 | the list rule |
| disc_plain | vincristine | peripheral neuropathy | GARS1 | in ledger |
| disc_plain | vincristine | peripheral neuropathy | FGD4 | the list rule |
| disc_lead | allopurinol | severe cutaneous adverse reactions | PSORS1C2 | read |
| disc_lead | cyclophosphamide | graft vs host disease | GSTT1 | retrieved |
| disc_lead | ethanol | alcohol abuse | CADM2 | retrieved |
| disc_lead | ethanol | alcohol abuse | DPP6 | retrieved |
| disc_lead | ethanol | alcohol abuse | MED19/TMX2 | retrieved |
| disc_lead | ethanol | alcohol abuse | SLC39A8 | retrieved |
| disc_lead | ethanol | alcohol abuse | THSD7B | retrieved |
| disc_lead | ethanol | alcohol abuse | PDE4B | retrieved |
| disc_lead | ethanol | alcohol abuse | GCKR | retrieved |
| disc_lead | ethanol | alcohol abuse | FUT2 | retrieved |
| disc_lead | ethanol | alcohol abuse | SLC4A8 | retrieved |
| disc_lead | ethanol | alcohol abuse | ARID4A | retrieved |
| disc_lead | ethanol | alcohol abuse | TNRC6A | retrieved |
| disc_lead | isoniazid | liver injury | HLA-B | retrieved |
| disc_lead | isoniazid | liver injury | ASTN2 | retrieved |
| disc_lead | mercaptopurine | infectious disease | SLC22A1 | retrieved |
| disc_lead | mercaptopurine | leukopenia | CYP2A7 | retrieved |
| disc_lead | methadone | pruritus | NECTIN4 | retrieved |
| disc_lead | sorafenib | dermatologic toxicity | MAP2K6 | in ledger |
| disc_lead | sorafenib | diarrhea | WWOX | candidate |
| disc_lead | sorafenib | diarrhea | MAP2K6 | candidate |
| disc_lead | sorafenib | diarrhea | CDH13 | candidate |
| disc_lead | sorafenib | hypertension | PRKCE | in ledger |
| disc_lead | vincristine | peripheral neuropathy | NDRG1 | the list rule |
| disc_lead | vincristine | peripheral neuropathy | GARS1 | in ledger |
| disc_lead | vincristine | peripheral neuropathy | FGD4 | the list rule |
| single_v4 | allopurinol | severe cutaneous adverse reactions | PSORS1C2 | retrieved |
| single_v4 | clozapine | leukopenia | TRAC | retrieved |
| single_v4 | clozapine | neutropenia | TRAT1 | read |
| single_v4 | clozapine | neutropenia | ELAVL2 | read |
| single_v4 | cyclophosphamide | graft vs host disease | GSTT1 | retrieved |
| single_v4 | ethanol | alcohol abuse | CADM2 | retrieved |
| single_v4 | ethanol | alcohol abuse | DPP6 | retrieved |
| single_v4 | ethanol | alcohol abuse | MED19/TMX2 | retrieved |
| single_v4 | ethanol | alcohol abuse | SLC39A8 | retrieved |
| single_v4 | ethanol | alcohol abuse | THSD7B | retrieved |
| single_v4 | ethanol | alcohol abuse | PDE4B | retrieved |
| single_v4 | ethanol | alcohol abuse | GCKR | retrieved |
| single_v4 | ethanol | alcohol abuse | FUT2 | retrieved |
| single_v4 | ethanol | alcohol abuse | SLC4A8 | retrieved |
| single_v4 | ethanol | alcohol abuse | ARID4A | retrieved |
| single_v4 | ethanol | alcohol abuse | TNRC6A | retrieved |
| single_v4 | infliximab | liver injury | HLA-DQB1 | retrieved |
| single_v4 | infliximab | liver injury | HLA-DPB1 | retrieved |
| single_v4 | infliximab | liver injury | HLA-B | retrieved |
| single_v4 | infliximab | liver injury | HLA-C | retrieved |
| single_v4 | isoniazid | liver injury | HLA-B | retrieved |
| single_v4 | isoniazid | liver injury | ASTN2 | retrieved |
| single_v4 | mercaptopurine | infectious disease | SLC22A1 | retrieved |
| single_v4 | mercaptopurine | leukopenia | CYP2A7 | retrieved |
| single_v4 | methadone | pruritus | NECTIN4 | retrieved |
| single_v4 | pegaspargase | hypersensitivity | HLA-DQA1 | read |
| single_v4 | pegaspargase | hypersensitivity | HLA-DQB1 | read |
| single_v4 | pegaspargase | hypersensitivity | HLA-DRB1 | read |
| single_v4 | sorafenib | dermatologic toxicity | MAP2K6 | in ledger |
| single_v4 | sorafenib | diarrhea | WWOX | retrieved |
| single_v4 | sorafenib | diarrhea | MAP2K6 | retrieved |
| single_v4 | sorafenib | diarrhea | CDH13 | retrieved |
| single_v4 | sorafenib | hypertension | PRKCE | in ledger |
| single_v4 | vincristine | peripheral neuropathy | NDRG1 | retrieved |
| single_v4 | vincristine | peripheral neuropathy | GARS1 | retrieved |
| single_v4 | vincristine | peripheral neuropathy | FGD4 | retrieved |
| iter_v4 | allopurinol | severe cutaneous adverse reactions | PSORS1C2 | retrieved |
| iter_v4 | aspirin | peptic ulcer disease | EYA1 | retrieved |
| iter_v4 | clozapine | leukopenia | TRAC | the list rule |
| iter_v4 | clozapine | neutropenia | TRAT1 | the list rule |
| iter_v4 | clozapine | neutropenia | ELAVL2 | the list rule |
| iter_v4 | cyclophosphamide | graft vs host disease | GSTT1 | retrieved |
| iter_v4 | ethanol | alcohol abuse | CADM2 | retrieved |
| iter_v4 | ethanol | alcohol abuse | DPP6 | retrieved |
| iter_v4 | ethanol | alcohol abuse | MED19/TMX2 | retrieved |
| iter_v4 | ethanol | alcohol abuse | SLC39A8 | retrieved |
| iter_v4 | ethanol | alcohol abuse | THSD7B | retrieved |
| iter_v4 | ethanol | alcohol abuse | PDE4B | retrieved |
| iter_v4 | ethanol | alcohol abuse | GCKR | retrieved |
| iter_v4 | ethanol | alcohol abuse | FUT2 | retrieved |
| iter_v4 | ethanol | alcohol abuse | SLC4A8 | retrieved |
| iter_v4 | ethanol | alcohol abuse | ARID4A | retrieved |
| iter_v4 | ethanol | alcohol abuse | TNRC6A | retrieved |
| iter_v4 | isoniazid | liver injury | ASTN2 | candidate |
| iter_v4 | mercaptopurine | hepatotoxicity | COMT | retrieved |
| iter_v4 | mercaptopurine | infectious disease | SLC22A1 | retrieved |
| iter_v4 | mercaptopurine | leukopenia | CYP2A7 | retrieved |
| iter_v4 | methadone | pruritus | NECTIN4 | retrieved |
| iter_v4 | sorafenib | dermatologic toxicity | MAP2K6 | in ledger |
| iter_v4 | sorafenib | diarrhea | WWOX | retrieved |
| iter_v4 | sorafenib | diarrhea | MAP2K6 | retrieved |
| iter_v4 | sorafenib | diarrhea | CDH13 | retrieved |
| iter_v4 | sorafenib | hypertension | PRKCE | in ledger |
| iter_v4 | vincristine | peripheral neuropathy | NDRG1 | retrieved |
| iter_v4 | vincristine | peripheral neuropathy | GARS1 | retrieved |
| iter_v4 | vincristine | peripheral neuropathy | FGD4 | retrieved |
| single_rule12 | allopurinol | severe cutaneous adverse reactions | PSORS1C2 | retrieved |
| single_rule12 | clozapine | leukopenia | TRAC | retrieved |
| single_rule12 | clozapine | neutropenia | TRAT1 | read |
| single_rule12 | clozapine | neutropenia | ELAVL2 | read |
| single_rule12 | cyclophosphamide | graft vs host disease | GSTT1 | retrieved |
| single_rule12 | ethanol | alcohol abuse | CADM2 | retrieved |
| single_rule12 | ethanol | alcohol abuse | DPP6 | retrieved |
| single_rule12 | ethanol | alcohol abuse | MED19/TMX2 | retrieved |
| single_rule12 | ethanol | alcohol abuse | SLC39A8 | retrieved |
| single_rule12 | ethanol | alcohol abuse | THSD7B | retrieved |
| single_rule12 | ethanol | alcohol abuse | PDE4B | retrieved |
| single_rule12 | ethanol | alcohol abuse | GCKR | retrieved |
| single_rule12 | ethanol | alcohol abuse | FUT2 | retrieved |
| single_rule12 | ethanol | alcohol abuse | SLC4A8 | retrieved |
| single_rule12 | ethanol | alcohol abuse | ARID4A | retrieved |
| single_rule12 | ethanol | alcohol abuse | TNRC6A | retrieved |
| single_rule12 | infliximab | liver injury | HLA-DQB1 | retrieved |
| single_rule12 | infliximab | liver injury | HLA-DPB1 | retrieved |
| single_rule12 | infliximab | liver injury | HLA-B | retrieved |
| single_rule12 | infliximab | liver injury | HLA-C | retrieved |
| single_rule12 | isoniazid | liver injury | HLA-B | retrieved |
| single_rule12 | isoniazid | liver injury | ASTN2 | retrieved |
| single_rule12 | mercaptopurine | infectious disease | SLC22A1 | retrieved |
| single_rule12 | mercaptopurine | leukopenia | CYP2A7 | retrieved |
| single_rule12 | methadone | pruritus | NECTIN4 | retrieved |
| single_rule12 | pegaspargase | hypersensitivity | HLA-DQA1 | read |
| single_rule12 | pegaspargase | hypersensitivity | HLA-DQB1 | read |
| single_rule12 | pegaspargase | hypersensitivity | HLA-DRB1 | read |
| single_rule12 | sorafenib | dermatologic toxicity | MAP2K6 | in ledger |
| single_rule12 | sorafenib | diarrhea | WWOX | retrieved |
| single_rule12 | sorafenib | diarrhea | MAP2K6 | retrieved |
| single_rule12 | sorafenib | diarrhea | CDH13 | retrieved |
| single_rule12 | sorafenib | hypertension | PRKCE | in ledger |
| single_rule12 | vincristine | peripheral neuropathy | NDRG1 | retrieved |
| single_rule12 | vincristine | peripheral neuropathy | GARS1 | retrieved |
| single_rule12 | vincristine | peripheral neuropathy | FGD4 | retrieved |
| iter_rule12 | allopurinol | severe cutaneous adverse reactions | PSORS1C2 | retrieved |
| iter_rule12 | aspirin | peptic ulcer disease | EYA1 | retrieved |
| iter_rule12 | clozapine | neutropenia | ELAVL2 | the list rule |
| iter_rule12 | cyclophosphamide | graft vs host disease | GSTT1 | retrieved |
| iter_rule12 | ethanol | alcohol abuse | CADM2 | retrieved |
| iter_rule12 | ethanol | alcohol abuse | DPP6 | retrieved |
| iter_rule12 | ethanol | alcohol abuse | MED19/TMX2 | retrieved |
| iter_rule12 | ethanol | alcohol abuse | SLC39A8 | retrieved |
| iter_rule12 | ethanol | alcohol abuse | THSD7B | retrieved |
| iter_rule12 | ethanol | alcohol abuse | PDE4B | retrieved |
| iter_rule12 | ethanol | alcohol abuse | GCKR | retrieved |
| iter_rule12 | ethanol | alcohol abuse | FUT2 | retrieved |
| iter_rule12 | ethanol | alcohol abuse | SLC4A8 | retrieved |
| iter_rule12 | ethanol | alcohol abuse | ARID4A | retrieved |
| iter_rule12 | ethanol | alcohol abuse | TNRC6A | retrieved |
| iter_rule12 | isoniazid | liver injury | ASTN2 | candidate |
| iter_rule12 | mercaptopurine | hepatotoxicity | COMT | retrieved |
| iter_rule12 | mercaptopurine | infectious disease | SLC22A1 | retrieved |
| iter_rule12 | mercaptopurine | leukopenia | CYP2A7 | retrieved |
| iter_rule12 | methadone | pruritus | NECTIN4 | retrieved |
| iter_rule12 | sorafenib | dermatologic toxicity | MAP2K6 | in ledger |
| iter_rule12 | sorafenib | diarrhea | WWOX | retrieved |
| iter_rule12 | sorafenib | diarrhea | MAP2K6 | retrieved |
| iter_rule12 | sorafenib | diarrhea | CDH13 | retrieved |
| iter_rule12 | sorafenib | hypertension | PRKCE | in ledger |
| iter_rule12 | vincristine | peripheral neuropathy | NDRG1 | retrieved |
| iter_rule12 | vincristine | peripheral neuropathy | GARS1 | retrieved |
| iter_rule12 | vincristine | peripheral neuropathy | FGD4 | retrieved |
