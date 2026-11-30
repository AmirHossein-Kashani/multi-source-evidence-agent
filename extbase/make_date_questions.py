"""The questions of a hold-out run with the date of the tables in the question
(docs/HOLDOUT_PLAN.md 13.5: PaperQA2 with the date in its question).

    python extbase/make_date_questions.py results/holdout/v6_dev 2019-12-31
        -> results/holdout/v6_dev/questions_date.jsonl

Our system has the date of the tables as a setting (AMG_PUBMED_AFTER, and AMG_CANDIDATE_AFTER
when the list uses the date condition). PaperQA2 gets the same fact as a sentence after the
question; everything else of the question file is unchanged. Use with
EXT_STAGE=paperqa_equal EQ_QUESTIONS=questions_date.jsonl EQ_SUFFIX=_date.

    python extbase/make_date_questions.py results/holdout/v9_wide_2016 2016-12-31 --known dataset/ADR_DataSet_2016
        -> also results/holdout/v9_wide_2016/questions_known.jsonl

--known <slice folder> (docs/EXPERIMENT_LOG.md step 12): our system holds the old tables, so its
list leaves out the genes that the tables hold for the drug. PaperQA2 does not know them and
uses a part of its answer for them. questions_known.jsonl gives it the date sentence and those
genes (every gene of the old tables that is associated with the drug, exact or by drug class:
the test the scorer uses for "beyond the old tables"). No gene of a later table enters.
"""
import json
import os
import sys

SENTENCE = (" The curated pharmacogenomic tables hold the associations that were published up to {cut}."
            " Give particular attention to genes that studies published after {cut} report for this drug"
            " and this outcome.")
KNOWN = (" The curated tables already hold these genes for this drug: {genes}. Name also every"
         " further gene that the publications associate with this drug and this outcome.")
NO_KNOWN = (" The curated tables hold no gene for this drug. Name every gene that the publications"
            " associate with this drug and this outcome.")


def known_genes(slice_dir):
    """drug -> sorted genes that the old tables of the slice hold for it (exact or class match)."""
    here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    sys.path.insert(0, here)
    from pgx_kb import PharmGKBSearcher
    try:
        from mesh_terms import MeshVocab
        mesh = MeshVocab(online=False)
    except Exception:
        mesh = None
    kb = PharmGKBSearcher(os.path.join(slice_dir, "clinicalVariants.tsv"),
                          os.path.join(slice_dir, "relationships.tsv"), vocab=mesh)
    vocab = sorted({g.upper() for g in kb.gene_vocab if "," not in g})
    cache = {}

    def of(drug):
        if drug not in cache:
            cache[drug] = [g for g in vocab if kb.association_detailed(g, drug) is not None]
        return cache[drug]
    return of


def main():
    folder, cut = sys.argv[1], sys.argv[2]
    src, out = os.path.join(folder, "questions.jsonl"), os.path.join(folder, "questions_date.jsonl")
    rows = [json.loads(l) for l in open(src, encoding="utf-8") if l.strip()]
    with open(out, "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(dict(r, question=r["question"].rstrip() + SENTENCE.format(cut=cut),
                                    question_without_date=r["question"]), ensure_ascii=False) + "\n")
    print(f"[date questions] {len(rows)} questions -> {out}")
    if "--known" in sys.argv:
        of = known_genes(sys.argv[sys.argv.index("--known") + 1])
        out = os.path.join(folder, "questions_known.jsonl")
        counts = []
        with open(out, "w", encoding="utf-8") as f:
            for r in rows:
                genes = of(r["bench_drug"])
                gold = {g.upper() for x in r.get("bench_gold", []) for g in x["genes"]}
                assert not gold & set(genes), f"a gold gene is in the old tables for {r['bench_drug']}"
                counts.append(len(genes))
                q = (r["question"].rstrip() + SENTENCE.format(cut=cut)
                     + (KNOWN.format(genes=", ".join(genes)) if genes else NO_KNOWN))
                f.write(json.dumps(dict(r, question=q, question_without_date=r["question"],
                                        known_genes=genes), ensure_ascii=False) + "\n")
        print(f"[known questions] {len(rows)} questions, genes of the old tables per question: "
              f"min {min(counts)}, median {sorted(counts)[len(counts) // 2]}, max {max(counts)} -> {out}")


if __name__ == "__main__":
    main()
