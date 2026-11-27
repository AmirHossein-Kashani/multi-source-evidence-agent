"""Update questions for the temporal hold-out: later evidence on a pair the old tables know
(docs/HOLDOUT_PLAN.md 10.4).

    python make_update_holdout.py --cutoff 2022-12-31
    python make_update_holdout.py --cutoff 2019-12-31 --gold-until 2022-12-31

Reads the old tables that make_temporal_holdout.py wrote (dataset/ADR_DataSet_<year>/) and the
ClinPGx variant annotations, and writes dataset/ADR_DataSet_<year>_update/:

  holdout_questions.jsonl   one question per drug + adverse reaction (the usual wording)
  holdout_stats.json        the funnel and the pairs whose label was set back
  clinicalVariants.tsv      copy of the old table
  relationships.tsv         copy of the old table, with one correction (below)

Gold item (`bench_gold`): a gene and a drug with a positive, significant variant annotation
from a publication up to the cut-off (a *known pair*), for which a publication after the
cut-off carries a Toxicity annotation "Not associated with" for a specific adverse reaction.
Single named drug that the old tables hold, as in the first task. `bench_update_pos` lists the
later *positive*, significant Toxicity annotations on known pairs for the same question.

Correction of the old relationships table. make_temporal_holdout.py keeps the 2026 association
label of a row it keeps. For a pair whose first negative evidence is later than the cut-off,
that label is "ambiguous", which the cut-off state did not hold: every annotation up to the
cut-off is positive. The copy written here sets the label of exactly these pairs back to
"associated" (`bench_first_negative` names them).
"""
import argparse
import collections
import csv
import json
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import make_temporal_holdout as M                                    # noqa: E402
from make_masked_recovery import QUESTION                            # noqa: E402
from pgx_kb import PharmGKBSearcher, _norm                           # noqa: E402

VAR_DRUG = os.path.join(M.TABLES, "variantAnnotations", "var_drug_ann.tsv")


def rows_of(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def genes_of(r):
    return [x.strip().upper() for x in r["Gene"].split(",") if x.strip()]


def stance(r):
    a, s = r["Is/Is Not associated"].strip(), r["Significance"].strip()
    if a == "Not associated with":
        return "neg"
    return "pos" if a == "Associated with" and s == "yes" else "other"


def main():
    csv.field_size_limit(10 ** 9)
    ap = argparse.ArgumentParser()
    ap.add_argument("--cutoff", default="2022-12-31")
    ap.add_argument("--gold-until", default="", help="last day of the publications that give gold items")
    args = ap.parse_args()
    cut, until = args.cutoff, args.gold_until or "9999"
    src = os.path.join(HERE, "dataset", f"ADR_DataSet_{cut[:4]}")
    out = src + "_update"
    for f in ("clinicalVariants.tsv", "relationships.tsv"):
        if not os.path.exists(os.path.join(src, f)):
            sys.exit(f"missing {src}/{f}: run make_temporal_holdout.py --cutoff {cut} first")
    os.makedirs(out, exist_ok=True)
    dates = json.load(open(os.path.join(HERE, "dataset", "pmid_dates.json")))

    def first(p):
        return dates.get(p, {}).get("first", "")

    vp, vd = rows_of(M.VAR_PHENO), rows_of(VAR_DRUG)
    old = collections.defaultdict(collections.Counter)      # (GENE, drug) -> stances up to the cut-off
    for r in vp + vd:
        d1 = first(r["PMID"].strip())
        if d1 and d1 <= cut:
            for d in [_norm(x) for x in r["Drug(s)"].split(",") if x.strip()]:
                for g in genes_of(r):
                    old[(g, d)][stance(r)] += 1

    kb = PharmGKBSearcher(os.path.join(src, "clinicalVariants.tsv"), os.path.join(src, "relationships.tsv"))
    funnel = collections.Counter()
    neg = collections.defaultdict(lambda: collections.defaultdict(set))      # (drug, outcome) -> gene -> pmids
    pos = collections.defaultdict(lambda: collections.defaultdict(set))
    for r in vp:
        p = r["PMID"].strip()
        d1 = first(p)
        if not d1 or d1 <= cut or d1 > until or "Toxicity" not in r["Phenotype Category"]:
            continue
        st = stance(r)
        if st == "other":
            continue
        funnel[f"later toxicity annotations, {'negative' if st == 'neg' else 'positive and significant'}"] += 1
        df = r["Drug(s)"].strip()
        if not M.single_drug(df):
            funnel[f"{st}: dropped, combination, regimen or drug class"] += 1
            continue
        drug = _norm(df)
        if drug not in kb.drug_vocab:
            funnel[f"{st}: dropped, drug absent from the old tables"] += 1
            continue
        eff = [m.group(2).strip() for m in M._PHENO.finditer(r["Phenotype"]) if m.group(1) == "Side Effect"]
        if not eff or _norm(eff[0]) in M.GENERIC_OUTCOMES:
            funnel[f"{st}: dropped, no specific adverse reaction named"] += 1
            continue
        outcome = M.OUTCOME_NAMES.get(_norm(eff[0]), _norm(eff[0]))
        for g in genes_of(r):
            if old[(g, drug)]["pos"] == 0:
                funnel[f"{st}: gene dropped, no positive annotation up to the cut-off (not a known pair)"] += 1
                continue
            (neg if st == "neg" else pos)[(drug, outcome)][g].add(p)
            funnel[f"{st}: gene instances on a known pair"] += 1

    questions, reset = [], set()
    for (drug, outcome), genes in sorted(neg.items()):
        question = QUESTION.format(drug=drug, outcome=outcome)
        if kb.extract_entities(question)["drugs"] != [drug]:         # the pipeline must read the same drug
            funnel["question dropped: drug not read back unambiguously"] += 1
            continue
        first_neg = sorted(g for g in genes if old[(g, drug)]["neg"] == 0)
        reset.update((g, drug) for g in first_neg)
        gold = [{"genes": [g], "pmids": sorted(ps)} for g, ps in sorted(genes.items())]
        later_pos = [{"genes": [g], "pmids": sorted(ps)} for g, ps in sorted(pos.get((drug, outcome), {}).items())]
        questions.append({
            "id": len(questions), "question": question, "reference": "",
            "bench_drug": drug, "bench_outcome": outcome, "bench_task": "update",
            "bench_gold": gold, "bench_gold_pmids": sorted({p for x in gold for p in x["pmids"]}),
            "bench_update_pos": later_pos, "bench_first_negative": first_neg, "bench_cutoff": cut})

    # ---- tables: copy, and set the label of the first-negative pairs back -------------------
    shutil.copyfile(os.path.join(src, "clinicalVariants.tsv"), os.path.join(out, "clinicalVariants.tsv"))
    changed = collections.Counter()
    with open(os.path.join(src, "relationships.tsv"), newline="", encoding="utf-8") as f, \
            open(os.path.join(out, "relationships.tsv"), "w", newline="", encoding="utf-8") as g:
        rd = csv.reader(f, delimiter="\t")
        w = csv.writer(g, delimiter="\t")
        head = next(rd)
        w.writerow(head)
        H = {h: i for i, h in enumerate(head)}
        for r in rd:
            types = {r[H["Entity1_type"]], r[H["Entity2_type"]]}
            if types == {"Gene", "Chemical"}:
                gene, chem = ((r[H["Entity1_name"]], r[H["Entity2_name"]]) if r[H["Entity1_type"]] == "Gene"
                              else (r[H["Entity2_name"]], r[H["Entity1_name"]]))
                key = (gene.strip().upper(), _norm(chem))
                if key in reset:
                    changed[f"{key[0]} + {key[1]}: {r[H['Association']]}"] += 1
                    if _norm(r[H["Association"]]) == "ambiguous":
                        r = list(r)
                        r[H["Association"]] = "associated"
            w.writerow(r)

    with open(os.path.join(out, "holdout_questions.jsonl"), "w", encoding="utf-8") as f:
        for q in questions:
            f.write(json.dumps(q, ensure_ascii=False) + "\n")
    n_items = sum(len(q["bench_gold"]) for q in questions)
    stats = {"task": "update", "cutoff": cut, "gold_until": args.gold_until, "source_tables": src,
             "questions": len(questions), "negative_items": n_items,
             "negative_publications": len({p for q in questions for p in q["bench_gold_pmids"]}),
             "later_positive_items": sum(len(q["bench_update_pos"]) for q in questions),
             "first_negative_pairs_label_set_back": sorted(f"{g} + {d}" for g, d in reset),
             "relationship_rows_of_these_pairs_by_old_label": dict(changed),
             "funnel": dict(funnel)}
    json.dump(stats, open(os.path.join(out, "holdout_stats.json"), "w"), indent=1)
    print(f"[update] cut-off {cut}: {len(questions)} questions, {n_items} negative items, "
          f"{stats['later_positive_items']} later positive items, {len(reset)} pair(s) set back -> {out}")
    for k, v in sorted(funnel.items()):
        print(f"   {v:5d}  {k}")
    print("   label rows of the pairs set back:", dict(changed))
    print("   largest questions:", sorted(((len(q['bench_gold']), q['bench_drug'], q['bench_outcome'])
                                           for q in questions), reverse=True)[:4])


if __name__ == "__main__":
    main()
