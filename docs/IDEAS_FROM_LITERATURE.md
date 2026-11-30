# Candidate ideas after the unseen test

Written 2026-11-29, after the result of `docs/HOLDOUT_PLAN.md` 13.8 (no advantage over
PaperQA2 on unseen questions). It records a literature search, five measurements on our own
data that the ranking uses, and the candidate ideas in order. Results of the candidates that
were run are in `docs/EXPERIMENT_LOG.md` (step 11 on).

## How the search was done

Five searches ran in parallel on 2026-11-29, each on one topic: (1) automation of biocuration
and pharmacogenomic text mining, (2) retrieval and reading strategy for scientific question
answering, (3) reliable information extraction with language models, (4) knowledge graphs with
language models for discovery, (5) learning from curation history and evaluation. Each search
had to cite only works that it opened and to mark what it could not verify.

Status of the references below: the numbers are as the searches reported them from the opened
pages. Checked a second time by a separate search: Khan et al. 2025 (all numbers) and LitSearch
(the two retrieval numbers given here). Checked by our own calls: the behaviour of the PubMed
search and the GWAS Catalog numbers of section 1. Everything else is not checked a second
time; open the source before a number goes into a paper.

## 1. Measurements on our own data (no model call)

**M1. Where a gold gene can be read.** For each gold item of the three slices: is the gene
symbol in the title or abstract of its gold publication, only in the PMC full text, or in
neither.

| slice | items | gene in title or abstract | only in the PMC full text | PMC text exists, symbol not in it | no PMC text, not in the abstract |
|---|---|---|---|---|---|
| 2016 | 56 | 20 | 8 | 1 | 27 |
| 2019 | 46 | 20 | 13 | 9 | 4 |
| 2022 | 68 | 59 | 1 | 2 | 6 |
| all | 170 | 99 | 22 | 12 | 37 |

So 49 of 170 items (29%) cannot be reached by a system that reads abstracts and PMC texts, and
on slice 2016 this is 28 of 56. 68 of the 170 items come from publications that name a
genome-wide study.

**M2. The GWAS Catalog does not hold the items that text cannot reach.** Of the 73 gold
publications 10 are in the Catalog (API v2, `associations?pubmed_id=`). The gold gene is among
the mapped genes for 20 of 170 items, and for 2 of the 49 items of M1 that text cannot reach.

**M3. The hit set of a PubMed query is stable; only the relevance order moves.** Three lane
queries, three calls each with `sort=relevance` and 500 results: the same set of IDs in every
call, another order in every call. `sort=pub_date` gave the same order twice. The three
queries have 49, 63 and 70 hits in all, so "the first 30 by relevance" is a random choice from
a small, complete set.

**M4. Agreement between our list and PaperQA2 marks the correct genes.** Genes beyond the old
tables, three slices, our list against one PaperQA2 run (publications read, date in the
question):

| named by | genes | confirmed | correct (gold) |
|---|---|---|---|
| both | 103 | 76% | 40 |
| our list only | 133 | 43% | 30 |
| PaperQA2 only | 17 | 18% | 2 |

It holds on each slice (2016: 71%, 18%, 0%; 2019: 97%, 70%, 0%; 2022: 64%, 43%, 25%).

**M5. The curated graph does not rank new genes.** A listed gene that the old tables hold for
another drug is confirmed in 56% of cases (105 genes), a gene that the tables do not hold at
all in 58% (131 genes).

## 2. Candidates in order

Order = how much of a measured loss the idea can remove, how strong the evidence is, and how
cheap an honest test is.

| # | Idea | Loss that it answers | Evidence in the literature | Evidence in our data | Cost of a first test | Main risk |
|---|---|---|---|---|---|---|
| C1 | **Full hit list, local ranking before reading.** Take every hit of a lane query with a stable sort, rank the abstracts locally (cross-encoder, word score or a model score), read the best. | Search: gold publication found for 32% to 84% of the items; the choice of 30 is random (M3). | The ranking step gives the gain in MedCPT (0.443 to 0.510 nDCG@10), OpenScholar (citation F1 28 without the reranker, 48 with it) and PaperQA2 (its relevance-scored summaries). Abstract screening with small local models keeps 93% to 100% of relevant records. | M3; the first 100 hits hold more gold publications than the first 30 (plan 13.2, 13.6). | Offline: the share of gold publications in the full hit sets, then recall among the best 24 for each ranker. No GPU for word scores, a short job for a cross-encoder. | The abstract may not name the new gene; a ranker trained on clicks prefers known pairs. PaperQA2 on our publications gains too. |
| C2 | **Two independent readers and levels of agreement.** List first the genes that both readers name, then the genes of our reader alone; drop the genes that only the second reader names. | Precision: 39% to 75% confirmed against 43% to 86% for PaperQA2; behind at equal list length on slice 2022. | Two models that extract independently: concordant answers 0.94 correct, discordant 0.41 and 0.50 (Khan 2025). k-of-n agreement of small open models: accuracy 92.9% to 98.2% (Courvoisier 2025). A scorer on agreement plus features: AUROC 0.75 to 0.91 (Cao 2026). | M4. | Replay on stored files, minutes, no model. | The split was seen on all three slices; a clean test needs new gold. The second reader here is PaperQA2 itself. |
| C3 | **Entity-indexed search and gene names from annotations (PubTator 3, LitVar 2).** Search by normalised drug, outcome, gene and variant; take the gene of an rs number from the annotation. | Search; aliases; variants without a gene name. | PubTator 3: top-20 precision 90.0% against 81.6% for PubMed on 12 entity pairs, with open full text; LitVar 2: about 85% of variants occur only in supplementary data. Stable order in two calls. | Aliases lost (`GARS`, `NRF2`); 12 items with a PMC text that does not hold the symbol (M1). | Offline: share of gold publications in the result sets; some hundreds of API calls. | Relations come from abstracts only; a co-mention is not a finding; no date filter in the search. |
| C4 | **A ranker learned from past curation.** Replace the hand-set weights by a small model on candidate features (agreement, main finding, position, study type, sources), trained on older slices. | Precision and the order of the list. | Curation decisions are learnable and hold prospectively for recall (Lee 2018: recall 96% to 97%, precision 26% to 82%). | Classes of listed genes: 63%, 42%, 9% confirmed (plan 13.6). | CPU, hours. | Few positives; "not curated" is a noisy negative; all slices are seen. |
| C5 | **Quote and critic for each listed gene.** Ask for the sentence, check by code that it is in the text and holds the gene, then one call that labels it (own result, cited, negated, list only). | Wrong direction, genes from an enumeration, genes from memory. | ChatExtract: precision 42.7% to 90.8% with follow-up questions; a critic step removed 41% to 59% of false relations on BioRED. | The title-only case of plan 13.6 (genes from memory). | Tens of calls per question on stored texts, under one GPU hour. | The same 14B model can repeat its error; a quote that is present is not a quote that supports. |
| C6 | **A small supervised second reader for the direction** (fine-tuned PubMedBERT class). | Direction errors. | Fine-tuned models lead prompted models on relation extraction (0.79 against 0.33 macro F1; SNP-phenotype direction 0.88 against 0.74 for Qwen2.5-14B). | Reading benchmark: 73 of 882 findings with the other direction. | Hours of training. | Findings across sentences; shift from abstracts to full text. |
| C7 | **One-hop citation expansion** from read publications with an on-question finding. | Search. | PaSa: recall 0.61 with expansion, 0.29 without; PaperQA2: more cited sources found. | None; it is close to the search rounds that did not help. | Offline reachability test, no model. | New primary studies have few links. |
| C8 | **The published PharmGKB evidence score as the candidate score.** | Order of the list. | The curators' own scoring rules are published (Whirl-Carrillo 2021). | None. | A reading job for p-value and cohort size. | 88% of annotations are level 3; a 14B reader misreads numbers. |
| C9 | **A stronger reading model.** | Reading losses. | Mixed: size matters in clinical genetics tasks, less in other reports. | One model in every run. | One GPU job on the reading benchmark. | Cost; PaperQA2 gains too. |

Evaluation, not improvement of the system:

| # | Idea | Why |
|---|---|---|
| E1 | A pooled hand check of 100 to 150 unconfirmed genes, system hidden. | "Not confirmed" is not "wrong": curators found 57 of the top 100 uncurated PGxMine associations curatable. Our longer list may hold true findings. |
| E2 | Intervals that do not rest on the normal approximation, a pooled analysis of the three slices, and a slice cut at the training date of the model. | The slices are small and clustered. |
| E3 | New gold from a new ClinPGx download. | All three gold windows are used; every result on them is a development result now. |

Dropped, with the reason:

- **Graph priors, graph link prediction, graph-based RAG.** M5; and in the literature the
  graph gains are on multi-hop questions, they shrink under time splits (0.95 to 0.80 to 0.70
  AUROC), and no study validates a graph prediction of gene, drug and adverse reaction against
  later curation. Our task is one hop per finding.
- **The GWAS Catalog as a second source.** M2.
- **Query expansion by a model (HyDE and similar).** Mixed or negative on biomedical sets.
- **More search rounds, a better single reading prompt, tables as text.** Tested before
  (`docs/ACHIEVEMENTS_v1.5.md` N1, N11, N12).

**Chosen for the next step: C1 and C2.** They answer the two measured weak points (search and
precision), both have a first test that needs no long GPU run, and C2 can use what C1 finds.

## 3. References (as the searches reported them; see the status note above)

Retrieval and reading
- Skarlinski MD, et al. Language agents achieve superhuman synthesis of scientific knowledge (PaperQA2). arXiv:2409.13740, 2024.
- Asai A, et al. OpenScholar: synthesizing scientific literature with retrieval-augmented LMs. arXiv:2411.14199, 2024.
- Jin Q, et al. MedCPT. Bioinformatics 2023. doi:10.1093/bioinformatics/btad651; arXiv:2307.00589.
- Xiong G, et al. Benchmarking retrieval-augmented generation for medicine (MIRAGE). arXiv:2402.13178, 2024.
- Ajith A, et al. LitSearch. EMNLP 2024, pp. 15068-15083. arXiv:2407.18940. (BM25 recall@5 50.0, best dense retriever 74.8, +4.4 with a model as reranker.)
- Weller O, et al. When do generative query and document expansions fail? EACL Findings 2024. arXiv:2309.08541.
- Fang Y, et al. A critical evaluation of generative query expansion on biomedical literature retrieval. JAMIA 2026. doi:10.1093/jamia/ocag037.
- Sanghera R, et al. High-performance automated abstract screening with large language model ensembles. JAMIA 2025. doi:10.1093/jamia/ocaf050.
- Sciurti A, et al. Compact large language models for title and abstract screening. Res Synth Methods 2025. doi:10.1017/rsm.2025.10044.
- He Y, et al. PaSa: an LLM agent for comprehensive academic paper search. arXiv:2501.10120, 2025.
- Fiorini N, et al. Best Match: new relevance search for PubMed. PLoS Biol 2018. doi:10.1371/journal.pbio.2005343.
- Kiester L, Turp C. Artificial intelligence behind the scenes: PubMed's Best Match algorithm. J Med Libr Assoc 2022. doi:10.5195/jmla.2022.1236.

Curation and pharmacogenomic text mining
- Wei CH, et al. PubTator 3.0. Nucleic Acids Res 2024;52(W1):W540-W546. doi:10.1093/nar/gkae235.
- Allot A, et al. LitVar 2.0. Nat Genet 2023;55:901-903. doi:10.1038/s41588-023-01414-x.
- Lever J, et al. PGxMine: text mining for curation of PharmGKB. Pac Symp Biocomput 2020;25:611-622. PMID 31797632.
- Cerezo M, et al. The NHGRI-EBI GWAS Catalog. Nucleic Acids Res 2025;53(D1):D998-D1005. doi:10.1093/nar/gkae1070.
- McInnes G, et al. Genomewide association studies in pharmacogenomics. Clin Pharmacol Ther 2021;110(3):637-648. doi:10.1002/cpt.2349.
- Whirl-Carrillo M, et al. An evidence-based framework for evaluating pharmacogenomics knowledge for personalized medicine. Clin Pharmacol Ther 2021;110(3):563-572. doi:10.1002/cpt.2350.
- Li S, et al. AutoPM3. Bioinformatics 2025;41(7):btaf382. doi:10.1093/bioinformatics/btaf382.
- Lee K, et al. Scaling up data curation using deep learning: literature triage in genomic variation resources. PLoS Comput Biol 2018;14(8):e1006390. doi:10.1371/journal.pcbi.1006390.
- Natarajan S, et al. VariantBench. ICLR 2026 workshop on logical reasoning of LLMs (built from ClinPGx curations).

Reliable extraction
- Khan MA, et al. Collaborative large language models for automated data extraction in living systematic reviews. JAMIA 2025;32(4):638-647. doi:10.1093/jamia/ocae325. (Checked a second time.)
- Courvoisier DS, et al. Beyond human gold standards: a multimodel framework for automated abstract classification and information extraction. Res Synth Methods 2025. doi:10.1017/rsm.2025.10054.
- Cao S, et al. Beyond agreement: scoring panel-surfaced biomedical entity candidates for curator triage. arXiv:2605.30826, 2026.
- Polak MP, Morgan D. Extracting accurate materials data from research papers with conversational language models and prompt engineering (ChatExtract). arXiv:2303.05352.
- Assi A, et al. Reasoning vs. critic-based verification for biomedical relation extraction with large language models. PromptEng 2026, CEUR-WS Vol-4258.
- Tang L, Laban P, Durrett G. MiniCheck. EMNLP 2024. arXiv:2404.10774.
- Chen Q, et al. Benchmarking large language models for biomedical natural language processing applications and recommendations. Nat Commun 2025. doi:10.1038/s41467-025-56989-2.
- Creanga C, Marchitan T, Dinu LP. Benchmarking large language models for biomedical relation extraction. KES 2025. arXiv:2609.19071.

Graphs
- Xiang Z, et al. When to use graphs in RAG (GraphRAG-Bench). arXiv:2506.05690, 2025.
- Han H, et al. RAG vs. GraphRAG: a systematic evaluation and key insights. arXiv:2502.11371, 2025.
- Jiménez Gutiérrez B, et al. From RAG to memory (HippoRAG 2). arXiv:2502.14802, 2025.
- Xiong G, et al. TruthHypo. arXiv:2505.14599, 2025.
- Mayers M, et al. Time-resolved evaluation of compound repositioning predictions on a text-mined knowledge network. BMC Bioinformatics 2019;20:653. doi:10.1186/s12859-019-3297-0.
- Zietz M, et al. The probability of edge existence due to node degree. GigaScience 2024;13:giae001. doi:10.1093/gigascience/giae001.
- Hansen NT, Brunak S, Altman RB. Generating genome-scale candidate gene lists for pharmacogenomics. Clin Pharmacol Ther 2009;86(2):183-189. doi:10.1038/clpt.2009.42.

Evaluation
- Miller E. Adding error bars to evals. arXiv:2411.00640, 2024.
- Bowyer S, Aitchison L, Ivanova DR. Position: don't use the CLT in LLM evals with fewer than a few hundred datapoints. ICML 2025. arXiv:2503.01747.
- Jain S, White M, Radivojac P. Recovering true classifier performance in positive-unlabeled learning. arXiv:1702.00518, 2017.

## 4. First results of the two chosen candidates (2026-11-29; details in `docs/EXPERIMENT_LOG.md`, step 11)

- **C2, levels of agreement: no advantage.** The level-1 list (genes that our list and PaperQA2
  both name) is not separated from PaperQA2 on any slice (items 14, 23, 8 against 12, 24, 6;
  confirmed share 81%, 48%, 64% against 86%, 55%, 69%). Level 1 is nearly the answer of
  PaperQA2 itself. The use that stays is a label of confidence inside our list.
- **C1, full hit list with a local order: a large effect before reading.** The full hit sets of
  our own lane queries hold the gold publication for 147 of 170 items; the runs read it for 94.
  A fixed word score puts it among the first 24 for 139 items (slice 2016: 42 in place of 16).
  The end-to-end runs are jobs 29015116 to 29015118.
- **C1, MedCPT as a second order:** the trained cross-encoder is level with the six fixed
  features (gold publication among the first 24: 137 against 139 items; BM25 123). As the
  tie-break of the word score it adds at 12 places (136 against 116). It is not in the system.
- **C1 end to end, slice 2016 (`results/holdout/v9_wide_2016/`):** gold publication read for 41
  of 56 items (first run 16), items listed 14 (first run 10; difference not separated, -0.07
  [-0.25, +0.02] for the first run), confirmed share 39% on both. For the 28 items whose gene a
  text holds: 9 lost by search, 5 by the reading places, 0 by reading, 3 by the list, 11
  listed. The other 28 items have no text with the gene (M1), so the search can not reach them.

