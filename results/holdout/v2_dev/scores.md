## Temporal hold-out: 22 questions, 45 gold items (cut-off 2019-12-31)

| system | questions | items named | in fields | in ledger | ledger candidate | questions with a named item | gold paper retrieved | gold paper read | genes/answer | beyond old tables | confirmed by 2026 tables |
|---|---|---|---|---|---|---|---|---|---|---|---|
| iter | 22 | 15/45 (33%) | 15/45 (33%) | 16/45 (36%) | 15/45 (33%) | 9/22 | 20/45 (44%) | 20/45 (44%) | 8.1 | 110 | 36 (33%) |
| single | 22 | 10/45 (22%) | 10/45 (22%) | 13/45 (29%) | 12/45 (27%) | 9/22 | 19/45 (42%) | 16/45 (36%) | 8.2 | 111 | 36 (32%) |
| plainrag | 22 | 1/45 (2%) | 1/45 (2%) | 0/45 (0%) | 0/45 (0%) | 1/22 | 15/45 (33%) | 0/45 (0%) | 3.3 | 5 | 1 (20%) |

## Item recall (named), cluster bootstrap over questions, B=5000; paired difference to `iter`

| system | recall | 95% interval | difference to reference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|
| iter | 0.33 | [0.14, 0.60] | (reference) | | |
| single | 0.22 | [0.09, 0.42] | -0.11 | [-0.31, +0.05] | 0.239 |
| plainrag | 0.02 | [0.00, 0.09] | -0.31 | [-0.57, -0.12] | 0.000 |

## Paired differences to `iter` (cluster bootstrap over questions, B=5000)

| system | measure | system | reference | difference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|---|
| single | named, item recall (main measure) | 0.22 | 0.33 | -0.11 | [-0.30, +0.05] | 0.248 |
| single | named, per-question recall | 0.33 | 0.38 | -0.05 | [-0.19, +0.10] | 0.501 |
| single | in ledger, item recall | 0.29 | 0.36 | -0.07 | [-0.25, +0.11] | 0.563 |
| single | ledger candidate, item recall | 0.27 | 0.33 | -0.07 | [-0.26, +0.12] | 0.561 |
| single | gold paper retrieved | 0.42 | 0.44 | -0.02 | [-0.27, +0.24] | 0.974 |
| plainrag | named, item recall (main measure) | 0.02 | 0.33 | -0.31 | [-0.57, -0.12] | 0.000 |
| plainrag | named, per-question recall | 0.05 | 0.38 | -0.33 | [-0.52, -0.16] | 0.000 |
| plainrag | in ledger, item recall | 0.00 | 0.36 | -0.36 | [-0.63, -0.16] | 0.000 |
| plainrag | ledger candidate, item recall | 0.00 | 0.33 | -0.33 | [-0.61, -0.14] | 0.000 |
| plainrag | gold paper retrieved | 0.33 | 0.44 | -0.11 | [-0.39, +0.16] | 0.462 |

## Cost per question (mean; min-max)

| system | questions | publications read | reading calls | search queries issued | distinct search queries | read publications from the new lane |
|---|---|---|---|---|---|---|
| iter | 22 | 42.3 (17-48) | 217.3 (50-331) | 37.5 (32-38) | 30.8 (19-34) | 59% |
| single | 22 | 42.3 (17-48) | 226.9 (89-318) | 37.0 (25-45) | 30.3 (19-34) | 65% |
| plainrag | 22 | 0.0 (0-0) | 0.0 (0-0) | 20.0 (20-20) | 16.2 (13-20) | 0% |

`single` minus `iter`, per question (22 questions): publications +0.0 (equal in 22), distinct queries -0.5 (equal in 15), reading calls +9.6 (total 4992 against 4781)

## Correct genes in the ledger against publications read (ledger; ledger candidates in brackets)

| publications read (up to) | iter | single | plainrag |
|---|---|---|---|
| 12 | 5 (5) | 8 (7) | 0 (0) |
| 24 | 13 (13) | 9 (8) | 0 (0) |
| 36 | 15 (15) | 13 (12) | 0 (0) |
| 48 | 16 (15) | 13 (12) | 0 (0) |

Gold items: 45. A question that read fewer publications keeps its last state in the later rows.

## `iter` by step (state after the step; a stopped question keeps its last state)

| step | questions that reached it | publications read (mean) | queries (mean) | correct genes in ledger | as ledger candidates |
|---|---|---|---|---|---|
| base | 22 | 12.0 | 20.0 | 5 | 5 |
| round1 | 22 | 23.6 | 26.0 | 13 | 13 |
| round2 | 22 | 34.1 | 32.0 | 15 | 15 |
| round3 | 20 | 42.3 | 37.5 | 16 | 15 |

## Source of the publications that support a found gold gene (ledger)

| system | gold genes in ledger | first pass only | targeted rounds only | both | round provenance of the supporting papers |
|---|---|---|---|---|---|
| iter | 16 | 2 | 8 | 6 | followup 5, hypothesised 3, path:A 8 |
| single | 13 | 13 | 0 | 0 | - |

## Fixed candidate rule for other K (model text + risk_genes + K most confident ledger candidates)

| system | K | items named | questions with a named item | genes beyond old tables | confirmed by 2026 tables |
|---|---|---|---|---|---|
| iter | 5 | 13/45 (29%) | 9 | 86 | 29 (34%) |
| iter | 10 | 15/45 (33%) | 9 | 110 | 36 (33%) |
| iter | 15 | 15/45 (33%) | 9 | 120 | 41 (34%) |
| iter | 20 | 15/45 (33%) | 9 | 120 | 41 (34%) |
| single | 5 | 6/45 (13%) | 6 | 82 | 21 (26%) |
| single | 10 | 10/45 (22%) | 9 | 111 | 36 (32%) |
| single | 15 | 12/45 (27%) | 9 | 126 | 43 (34%) |
| single | 20 | 12/45 (27%) | 9 | 133 | 49 (37%) |

## Per item (N = named, F = in fields, L = in ledger, C = ledger candidate, r = gold paper retrieved, R = gold paper read)

| drug | adverse reaction | gold | iter | single | plainrag |
|---|---|---|---|---|---|
| allopurinol | severe cutaneous adverse reactions | PSORS1C2 | - | - | - |
| aspirin | peptic ulcer disease | EYA1 | L | NFLCrR | - |
| clozapine | leukopenia | TRAC | NFLCrR | NFLCrR | r |
| clozapine | neutropenia | TRAT1 | NFLCrR | LCrR | r |
| clozapine | neutropenia | ELAVL2 | NFLCrR | NFLCrR | r |
| cyclophosphamide | graft vs host disease | GSTT1 | - | - | - |
| dexmedetomidine | heart rate | GABRA2 | NFLCrR | NFLCrR | r |
| digoxin | shortened qt interval | NOS1AP | - | r | r |
| efavirenz | hypersensitivity | HLA-C | NFLCrR | NFLCrR | r |
| enalapril | cough | PCGF3 | NFLCrR | NFLCrR | r |
| enalapril | cough | PNPT1 | NFLCrR | NFLCrR | r |
| ethanol | alcohol abuse | CADM2 | - | - | - |
| ethanol | alcohol abuse | DPP6 | - | - | - |
| ethanol | alcohol abuse | MED19/TMX2 | - | - | - |
| ethanol | alcohol abuse | SLC39A8 | - | - | - |
| ethanol | alcohol abuse | THSD7B | - | - | - |
| ethanol | alcohol abuse | PDE4B | - | - | - |
| ethanol | alcohol abuse | GCKR | - | - | - |
| ethanol | alcohol abuse | FUT2 | - | - | - |
| ethanol | alcohol abuse | SLC4A8 | - | - | - |
| ethanol | alcohol abuse | ARID4A | - | - | - |
| ethanol | alcohol abuse | TNRC6A | - | - | - |
| infliximab | liver injury | HLA-DQB1 | rR | - | - |
| infliximab | liver injury | HLA-DPB1 | NFLCrR | - | - |
| infliximab | liver injury | HLA-B | NFLCrR | - | - |
| infliximab | liver injury | HLA-C | NFLCrR | - | - |
| isoniazid | liver injury | HLA-B | NFLCrR | L | - |
| isoniazid | liver injury | ASTN2 | rR | - | - |
| mercaptopurine | hepatotoxicity | COMT | - | - | - |
| mercaptopurine | infectious disease | SLC22A1 | - | - | - |
| mercaptopurine | leukopenia | CYP2A7 | - | - | - |
| methadone | pruritus | NECTIN4 | - | - | - |
| pegaspargase | hypersensitivity | HLA-DQA1 | NFLCrR | r | - |
| pegaspargase | hypersensitivity | HLA-DQB1 | NFLCrR | r | - |
| pegaspargase | hypersensitivity | HLA-DRB1 | NFLCrR | NFLCrR | - |
| sorafenib | dermatologic toxicity | MAP2K6 | rR | rR | r |
| sorafenib | diarrhea | WWOX | - | rR | r |
| sorafenib | diarrhea | MAP2K6 | - | rR | r |
| sorafenib | diarrhea | CDH13 | - | rR | r |
| sorafenib | hypertension | PRKCE | rR | rR | r |
| sorafenib | hypertension | ADAMTS18 | rR | rR | r |
| tamoxifen | dizziness | SLCO1A2 | NFLCrR | NFLCrR | NFr |
| vincristine | peripheral neuropathy | NDRG1 | - | LC | - |
| vincristine | peripheral neuropathy | GARS1 | - | - | - |
| vincristine | peripheral neuropathy | FGD4 | - | NFLC | - |
