## Stance of the reading step against the ClinPGx annotation of the same publication

| system | view | data points (positive / negative) | gene extracted | agreement among extracted | 95% interval | "always positive" | negative recorded as refuted (recall) | 95% interval | negative recorded as supported | refuted records that ClinPGx calls negative (precision) | 95% interval | positive recorded as refuted |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| iter | all | 463 (312 / 151) | 342/463 (74%) | 312/342 (91%) | [0.87, 0.94] | 77% | 58/151 (38%) | [0.22, 0.54] | 20/151 (13%) | 58/68 (85%) | [0.68, 0.95] | 10/312 (3%) |
| iter | toxicity | 314 (212 / 102) | 222/314 (71%) | 202/222 (91%) | [0.86, 0.95] | 80% | 33/102 (32%) | [0.13, 0.57] | 12/102 (12%) | 33/41 (80%) | [0.55, 0.94] | 8/212 (4%) |
| iter | same reaction | 119 (98 / 21) | 104/119 (87%) | 97/104 (93%) | [0.87, 0.98] | 87% | 9/21 (43%) | [0.00, 0.74] | 5/21 (24%) | 9/11 (82%) | [0.00, 1.00] | 2/98 (2%) |
| single | all | 403 (302 / 101) | 306/403 (76%) | 273/306 (89%) | [0.83, 0.94] | 79% | 44/101 (44%) | [0.23, 0.67] | 20/101 (20%) | 44/57 (77%) | [0.52, 0.92] | 13/302 (4%) |
| single | toxicity | 286 (223 / 63) | 220/286 (77%) | 194/220 (88%) | [0.81, 0.94] | 81% | 25/63 (40%) | [0.18, 0.70] | 16/63 (25%) | 25/35 (71%) | [0.38, 0.91] | 10/223 (4%) |
| single | same reaction | 130 (113 / 17) | 107/130 (82%) | 100/107 (93%) | [0.88, 0.99] | 92% | 5/17 (29%) | [0.00, 0.83] | 4/17 (24%) | 5/8 (62%) | [0.00, 1.00] | 3/113 (3%) |

"Extracted" counts a gene that the digest lists on either side; a gene listed on both sides is left out of the agreement. "Always positive" is the agreement of a reader that calls every extracted gene supported.
