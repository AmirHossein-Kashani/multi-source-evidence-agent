"""Build the temporal hold-out task: an older knowledge graph, questions about what came later.

The masked-recovery task hides curated rows by hand. This task hides them by DATE: the two
tables the pipeline reads are cut back to what was known at a cut-off (default 2022-12-31),
and the questions ask for associations that ClinPGx curated from papers published after it.
A configuration that only reads the old tables cannot name those genes; a configuration that
reads the literature can. The task therefore measures what reading adds to an outdated graph.

How the old tables are built (the download carries no dated snapshots, so the slice is
reconstructed from the dates the download does carry):

  relationships.tsv     a row is kept if it cites no PMID (labels, guidelines, pathways: these
                        cannot be dated, and keeping them is the conservative choice) or if at
                        least one cited PMID was public by the cut-off; its PMID list is cut to
                        those. A row whose PMIDs are ALL later is removed.
  clinicalVariants.tsv  each row is one summary (clinical) annotation; it is kept if the
                        annotation's first history entry is dated by the cut-off
                        (summaryAnnotations/summary_ann_history.tsv).

"Public by the cut-off" uses pmid_dates.py (earliest of PubMed entry, e-publication and
publication date). Limits of the reconstruction, stated in holdout_stats.json: the
Association label and the evidence level of a kept row are today's, and rows ClinPGx deleted
since the cut-off are absent.

Gold: a (gene, drug, adverse reaction) is a hold-out item when
  - a variant annotation of category Toxicity, significant and "Associated with", reports it
    from a paper published after the cut-off, for a single named drug;
  - today's relationships.tsv calls the gene-drug pair "associated" and every PMID behind it
    is later than the cut-off (the pair is absent from the old table);
  - the old tables hold no row for the gene with the drug, its synonyms or its class
    (PharmGKBSearcher.association_detailed on the old tables: the class-aware check of the
    masked task).
One question per (drug, adverse reaction), same wording as the masked task.

    python make_temporal_holdout.py                     # cut-off 2022-12-31, every eligible question
    python make_temporal_holdout.py --cutoff 2021-12-31 --n 40 --seed 1    # a random sample
"""
import argparse
import collections
import csv
import json
import os
import random
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from pgx_kb import DEFAULT_CLINVAR, DEFAULT_REL, PharmGKBSearcher, _norm
from pmid_dates import fetch_dates
from make_masked_recovery import QUESTION

TABLES = os.path.join(HERE, "dataset", "ADR_DataSet", "ADR_DataSet")
SUMMARY = os.path.join(TABLES, "summaryAnnotations", "summary_annotations.tsv")
HISTORY = os.path.join(TABLES, "summaryAnnotations", "summary_ann_history.tsv")
VAR_PHENO = os.path.join(TABLES, "variantAnnotations", "var_pheno_ann.tsv")

# ClinPGx phenotype names are MeSH-like headings; these read badly after "<drug>-induced".
OUTCOME_NAMES = {
    "neurotoxicity syndromes": "neurotoxicity",
    "peripheral nervous system diseases": "peripheral neuropathy",
    "toxic liver disease": "hepatotoxicity",
    "drug-induced liver injury": "liver injury",
    "chemical and drug induced liver injury": "liver injury",
    "hypotensive disorder": "hypotension",
    "drug hypersensitivity": "hypersensitivity",
    "kidney diseases": "nephrotoxicity",
    "heart diseases": "cardiotoxicity",
    "acquired long qt syndrome (alqts)": "long QT syndrome",
    "drug psychosis": "psychosis",
    "thrombotic disease": "thrombosis",
    "intracranial hemorrhages": "intracranial hemorrhage",
}
# Too generic to make a question ("<drug>-induced adverse events").
GENERIC_OUTCOMES = {"drug toxicity", "adverse events", "adverse drug event", "toxicity",
                    "side effects", "death", "drug-related side effects and adverse reactions",
                    "overall survival", "progression-free survival",
                    # treatment decisions, not reactions
                    "dose reduction", "discontinuation", "treatment discontinuation",
                    "drug discontinuation"}
# Words that mark a class, a regimen or a procedure rather than one drug.
CLASS_WORDS = {"agents", "inhibitors", "antagonists", "blockers", "analogues", "derivatives",
               "compounds", "drugs", "combinations", "platinum", "radiotherapy", "chemotherapy",
               "therapy", "regimen", "anesthesia", "vaccine", "vaccines", "plain", "and", "other"}
_PHENO = re.compile(r'"?(Side Effect|Disease|Other|Efficacy|PK)\s*:\s*(.+?)"?'
                    r'(?=,\s*"?(?:Side Effect|Disease|Other|Efficacy|PK)\s*:|$)')


def read_tsv(path):
    with open(path, newline="", encoding="utf-8") as f:
        rdr = csv.reader(f, delimiter="\t")
        header = next(rdr)
        return header, [row for row in rdr]


def pmids_of(field):
    return [p.strip() for p in re.split(r"[;,]", field or "") if p.strip()]


def as_set(field, seps=";,"):
    for s in seps:
        field = (field or "").replace(s, "|")
    return frozenset(t.strip().lower() for t in field.split("|") if t.strip())


def single_drug(name: str) -> bool:
    """One named drug: no combination, no regimen acronym, no class name."""
    if not name or "/" in name or "," in name or name != name.lower():
        return False
    words = re.findall(r"[a-z0-9\-]+", name)
    if not words or any(w in CLASS_WORDS for w in words):
        return False
    last = words[-1]
    return not (last.endswith("s") and not last.endswith(("us", "is", "ss")))   # plural = class


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cutoff", default="2022-12-31", help="last day of the old knowledge graph")
    ap.add_argument("--outdir", default="")
    ap.add_argument("--n", type=int, default=0, help="questions to sample (0 = all eligible)")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--gold-until", default="",
                    help="gold only from papers public up to this day (a development slice that "
                         "does not share gold papers with a later test slice); empty = no limit")
    ap.add_argument("--mesh-online", type=int, default=1,
                    help="1: look up drug classes in MeSH for the class-aware check (login node)")
    args = ap.parse_args()
    cut = args.cutoff
    outdir = args.outdir or os.path.join(HERE, "dataset", f"ADR_DataSet_{cut[:4]}")
    os.makedirs(outdir, exist_ok=True)
    stats = {"cutoff": cut, "source_tables": "ClinPGx download of 2026-07-05"}
    if args.gold_until:
        stats["gold_until"] = args.gold_until

    # ---- dates ------------------------------------------------------------------------
    rel_header, rel_rows = read_tsv(DEFAULT_REL)
    R = {h: i for i, h in enumerate(rel_header)}
    vp_header, vp_rows = read_tsv(VAR_PHENO)
    V = {h: i for i, h in enumerate(vp_header)}
    all_pmids = {p for r in rel_rows for p in pmids_of(r[R["PMIDs"]])}
    all_pmids |= {r[V["PMID"]].strip() for r in vp_rows}
    dates = fetch_dates(all_pmids)

    def later(pmid):            # public only after the cut-off (undated PMIDs count as earlier)
        d = dates.get(pmid, {}).get("first", "")
        return bool(d) and d > cut

    # ---- relationships.tsv as of the cut-off --------------------------------------------
    kept = dropped = trimmed = undated = 0
    new_pairs = {}                                  # (GENE, drug) -> {"assoc": set, "pmids": set}
    rel_out = os.path.join(outdir, "relationships.tsv")
    with open(rel_out, "w", newline="", encoding="utf-8") as g:
        w = csv.writer(g, delimiter="\t")
        w.writerow(rel_header)
        for r in rel_rows:
            pm = pmids_of(r[R["PMIDs"]])
            if not pm:
                undated += 1
                w.writerow(r)
                continue
            old = [p for p in pm if not later(p)]
            if old:
                if len(old) < len(pm):
                    trimmed += 1
                    r = list(r)
                    r[R["PMIDs"]] = ";".join(old)
                kept += 1
                w.writerow(r)
                continue
            dropped += 1
            types = {r[R["Entity1_type"]], r[R["Entity2_type"]]}
            if types == {"Gene", "Chemical"}:
                gene, chem = ((r[R["Entity1_name"]], r[R["Entity2_name"]])
                              if r[R["Entity1_type"]] == "Gene"
                              else (r[R["Entity2_name"]], r[R["Entity1_name"]]))
                e = new_pairs.setdefault((gene.strip().upper(), _norm(chem)),
                                         {"assoc": set(), "pmids": set()})
                e["assoc"].add(_norm(r[R["Association"]]))
                e["pmids"].update(pm)
    stats["relationships"] = {"rows": len(rel_rows), "kept_dated": kept, "kept_without_pmid": undated,
                              "kept_with_pmid_list_cut": trimmed, "removed_all_pmids_later": dropped,
                              "gene_drug_pairs_removed": len(new_pairs)}

    # ---- clinicalVariants.tsv as of the cut-off -------------------------------------------
    _, hist = read_tsv(HISTORY)
    created = {}
    for h in hist:
        if h[0] not in created or h[1] < created[h[0]]:
            created[h[0]] = h[1]
    sa_header, sa_rows = read_tsv(SUMMARY)
    S = {h: i for i, h in enumerate(sa_header)}
    by_key, by_full = collections.defaultdict(list), collections.defaultdict(list)
    for a in sa_rows:
        d = created.get(a[S["Summary Annotation ID"]], "")
        key = (as_set(a[S["Variant/Haplotypes"]]), as_set(a[S["Gene"]]), as_set(a[S["Drug(s)"]]))
        by_key[key].append(d)
        by_full[key + (as_set(a[S["Phenotype Category"]]), a[S["Level of Evidence"]].strip(),
                       as_set(a[S["Phenotype(s)"]]))].append(d)
    cv_header, cv_rows = read_tsv(DEFAULT_CLINVAR)
    C = {h: i for i, h in enumerate(cv_header)}
    cv_kept = cv_dropped = cv_unmatched = 0
    with open(os.path.join(outdir, "clinicalVariants.tsv"), "w", newline="", encoding="utf-8") as g:
        w = csv.writer(g, delimiter="\t")
        w.writerow(cv_header)
        for r in cv_rows:
            key = (as_set(r[C["variant"]]), as_set(r[C["gene"]]), as_set(r[C["chemicals"]]))
            cand = (by_full.get(key + (as_set(r[C["type"]]), r[C["level of evidence"]].strip(),
                                       as_set(r[C["phenotypes"]])))
                    or by_key.get(key))
            if not cand:
                cv_unmatched += 1           # no dated annotation found: keep (conservative)
                w.writerow(r)
                continue
            if min(cand) <= cut:            # several annotations share the key: earliest date
                cv_kept += 1
                w.writerow(r)
            else:
                cv_dropped += 1
    stats["clinicalVariants"] = {"rows": len(cv_rows), "kept": cv_kept, "removed_created_later": cv_dropped,
                                 "kept_undated": cv_unmatched}

    # ---- gold: toxicity associations curated from later papers ----------------------------
    vocab = None
    try:
        from mesh_terms import MeshVocab
        vocab = MeshVocab(online=bool(args.mesh_online))
    except Exception as e:
        print(f"[holdout] MeSH vocabulary unavailable ({e}); class check uses the static tables")
    old_kb = PharmGKBSearcher(os.path.join(outdir, "clinicalVariants.tsv"), rel_out, vocab=vocab)

    funnel = collections.Counter()
    groups = collections.defaultdict(list)          # (drug, outcome) -> [{"genes", "pmid", ...}]
    class_cache = {}
    for r in vp_rows:
        pmid = r[V["PMID"]].strip()
        if not later(pmid) or "Toxicity" not in r[V["Phenotype Category"]]:
            continue
        if args.gold_until and dates.get(pmid, {}).get("first", "") > args.gold_until:
            funnel["skipped: paper after --gold-until"] += 1
            continue
        funnel["toxicity annotations from later papers"] += 1
        if r[V["Significance"]].strip() != "yes" or r[V["Is/Is Not associated"]].strip() != "Associated with":
            continue
        funnel["... significant and associated"] += 1
        drug_field = r[V["Drug(s)"]].strip()
        drug = _norm(drug_field)
        if not single_drug(drug_field):
            funnel["dropped: combination, regimen or drug class"] += 1
            continue
        if drug not in old_kb.drug_vocab:
            funnel["dropped: drug absent from the old tables"] += 1
            continue
        effects = [m.group(2).strip() for m in _PHENO.finditer(r[V["Phenotype"]])
                   if m.group(1) == "Side Effect"]
        if not effects or _norm(effects[0]) in GENERIC_OUTCOMES:
            funnel["dropped: no specific adverse reaction named"] += 1
            continue
        outcome = OUTCOME_NAMES.get(_norm(effects[0]), _norm(effects[0]))
        genes = []
        for gname in (x.strip().upper() for x in r[V["Gene"]].split(",") if x.strip()):
            pair = new_pairs.get((gname, drug))
            if not pair or pair["assoc"] != {"associated"}:
                funnel["gene dropped: pair already in the old relationships table (or not 'associated')"] += 1
                continue
            ck = (gname, drug)
            if ck not in class_cache:
                class_cache[ck] = old_kb.association_detailed(gname, drug)
            if class_cache[ck] is not None:
                funnel["gene dropped: old tables hold the gene for the drug's class"] += 1
                continue
            genes.append(gname)
        if not genes:
            continue
        funnel["annotations that yield a hold-out item"] += 1
        groups[(drug, outcome)].append({"genes": genes, "pmid": pmid,
                                        "variant": r[V["Variant/Haplotypes"]].strip(),
                                        "sentence": r[V["Sentence"]].strip()[:300]})
    if vocab is not None:
        vocab.save()

    # one gold item per gene; genes annotated together on one variant are alternatives
    eligible = []
    for (drug, outcome), anns in sorted(groups.items()):
        items = []                                   # [{"genes": set, "pmids": set}]
        for a in anns:
            gs, merged = set(a["genes"]), {a["pmid"]}
            for it in [it for it in items if it["genes"] & gs]:
                gs |= it["genes"]; merged |= it["pmids"]; items.remove(it)
            items.append({"genes": gs, "pmids": merged})
        question = QUESTION.format(drug=drug, outcome=outcome)
        ents = old_kb.extract_entities(question)
        if ents["drugs"] != [drug]:                 # the pipeline must read the same drug
            funnel["question dropped: drug not read back unambiguously"] += 1
            continue
        eligible.append({
            "drug": drug, "outcome": outcome, "question": question,
            "outcome_in_old_vocabulary": (ents["phenotypes"] or [""])[0],
            "gold": [{"genes": sorted(it["genes"]), "pmids": sorted(it["pmids"])} for it in items],
            "annotations": anns})
    funnel["eligible questions"] = len(eligible)
    funnel["gold items in eligible questions"] = sum(len(e["gold"]) for e in eligible)

    rng = random.Random(args.seed)
    chosen = eligible if not args.n or args.n >= len(eligible) else rng.sample(eligible, args.n)
    chosen = sorted(chosen, key=lambda e: (e["drug"], e["outcome"]))
    qpath = os.path.join(outdir, "holdout_questions.jsonl")
    with open(qpath, "w", encoding="utf-8") as f:
        for i, e in enumerate(chosen):
            f.write(json.dumps({
                "id": i, "question": e["question"], "reference": "",
                "bench_drug": e["drug"], "bench_outcome": e["outcome"],
                "bench_gold": e["gold"],
                "bench_gold_pmids": sorted({p for it in e["gold"] for p in it["pmids"]}),
                "bench_cutoff": cut}) + "\n")
    with open(os.path.join(outdir, "holdout_pairs.json"), "w", encoding="utf-8") as f:
        json.dump({"cutoff": cut, "seed": args.seed, "chosen": chosen,
                   "eligible_not_chosen": [{"drug": e["drug"], "outcome": e["outcome"],
                                            "gold": e["gold"]} for e in eligible if e not in chosen]},
                  f, indent=1)
    stats["funnel"] = dict(funnel)
    stats["questions"] = {"sampled": len(chosen), "seed": args.seed,
                          "gold_items": sum(len(e["gold"]) for e in chosen),
                          "distinct_drugs": len({e["drug"] for e in chosen}),
                          "gold_papers": len({p for e in chosen for it in e["gold"] for p in it["pmids"]})}
    stats["limits"] = ["Association labels and evidence levels of kept rows are those of the 2026 download",
                       "rows deleted by ClinPGx since the cut-off are absent",
                       "rows without PMIDs cannot be dated and are kept",
                       "relationships rows are dated by publication, summary annotations by curation"]
    with open(os.path.join(outdir, "holdout_stats.json"), "w", encoding="utf-8") as f:
        json.dump(stats, f, indent=1)

    print(json.dumps(stats, indent=1))
    print(f"\nquestions: {qpath}")
    for e in chosen:
        print(f"  {e['drug']:22s} {e['outcome'][:34]:34s} "
              + "; ".join("/".join(it["genes"]) for it in e["gold"]))


if __name__ == "__main__":
    main()
