"""Replay of the answer step on a stored run (docs/HOLDOUT_PLAN.md section 12).

    python replay_answer_step.py --results results/holdout/v4_test/iter.jsonl \
        --out results/holdout/v5_answer_test/iter.jsonl \
        [--kb-clinvar C --kb-rel R]          # the tables of the run (default: the 2022 slice)
        [--abstracts DIR ...] [--k 10] [--fetch]
        [--judged <outcome_match.json>]      # AMG_OUTCOME_MATCH=model (judge_outcome_match.py)
        [--judged trace]                     # the judgements that the run itself stored
        [--after YYYY-MM-DD] [--main] [--lead N]   # the date, main-finding and leading-finding conditions (section 13)

No search, no reading and no model call here: for every stored result the candidate list is made
again from its `gene_ledger` and `paper_digests` with candidate_rule.rank_candidates, the rule
that the pipeline uses with AMG_CANDIDATE_RULE=question. The text of the model stays as it was
stored (`answer_model`); only the sentence with the candidate list is written again. The search
of a run cannot move the comparison, because both rules see the same ledger.

Written: <out> (the rows of the source file with `candidate_genes`, `generated_answer`,
`candidate_trace`, `candidate_genes_first_rule`, `replay_of`), <out stem>.settings.env (the
settings of the source run plus the rule) and code_state_replay/ beside it.

Title and abstract of a publication come from files `PMID_<pmid>.txt` (title, blank line, PMID
line, blank line, abstract) in the --abstracts folders, the format of
extbase/build_pubmed_corpus.py. --fetch gets the ones that no folder holds from PubMed into the
first folder (login node). Without a file the digest title is used.
"""
import argparse
import datetime
import json
import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import candidate_rule                                   # noqa: E402

HOLD = os.path.join(HERE, "dataset", "ADR_DataSet_2022")
ABSTRACTS = ["/scratch/kashi77/ext_baselines/holdout_equal/abstract_pool",
             "/scratch/kashi77/ext_baselines/holdout/corpus_pubmed",
             "/scratch/kashi77/ext_baselines/corpus_pubmed"]
FALLBACK = "Unable to generate a reliable answer for this question."


def load(path):
    return [json.loads(l) for l in open(path, encoding="utf-8") if l.strip()]


class Abstracts:
    def __init__(self, dirs):
        self.dirs, self.cache = list(dirs), {}

    def path(self, pmid):
        for d in self.dirs:
            p = os.path.join(d, f"PMID_{pmid}.txt")
            if os.path.exists(p):
                return p
        return None

    def __call__(self, pmid):
        if pmid not in self.cache:
            p, text = self.path(pmid), ""
            if p:
                parts = open(p, encoding="utf-8").read().split("\n\n", 2)
                text = parts[0] + " \n " + (parts[2] if len(parts) > 2 else "")
            self.cache[pmid] = text
        return self.cache[pmid]


def candidate_pmids(rec):
    out = set()
    for e in rec.get("gene_ledger", []):
        if e.get("candidate"):
            out |= candidate_rule._supporting_pmids(e)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--results", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--kb-clinvar", default=os.path.join(HOLD, "clinicalVariants.tsv"))
    ap.add_argument("--kb-rel", default=os.path.join(HOLD, "relationships.tsv"))
    ap.add_argument("--abstracts", nargs="*", default=ABSTRACTS)
    ap.add_argument("--k", type=int, default=10)
    ap.add_argument("--fetch", action="store_true", help="get missing abstracts from PubMed (login node)")
    ap.add_argument("--judged", default="",
                    help="file of judge_outcome_match.py: the outcome match of the model in place of the words")
    ap.add_argument("--after", default="", help="date condition: an on-question publication later than this day")
    ap.add_argument("--main", action="store_true", help="main-finding condition")
    ap.add_argument("--lead", type=int, default=0,
                    help="leading-finding condition: main finding or one of the first N genes of a reading record")
    ap.add_argument("--dates", default=os.path.join(HERE, "dataset", "pmid_dates.json"),
                    help="pmid -> dates (pmid_dates.py), used where a reading record holds no first_date")
    args = ap.parse_args()
    judged_all, judged_keys = None, {}
    dates = {}
    if args.after:
        from pmid_dates import fetch_dates
        want = sorted({p for r in load(args.results) for p in candidate_pmids(r) if p.isdigit()})
        dates = fetch_dates(want, verbose=False) if args.fetch else json.load(open(args.dates, encoding="utf-8"))

    def date_of(pmid):
        return (dates.get(pmid) or {}).get("first", "")

    if args.judged == "trace":
        judged_all = {}
    elif args.judged:
        store = json.load(open(args.judged, encoding="utf-8"))
        judged_all = store["judgements"]
        judged_keys = store["files"].get(os.path.relpath(os.path.abspath(args.results), HERE))
        if judged_keys is None:
            sys.exit(f"[replay] {args.judged} holds no judgements for {args.results}")

    from pgx_kb import PharmGKBSearcher
    try:
        from mesh_terms import MeshVocab
        mesh = MeshVocab(online=False)
    except Exception:
        mesh = None
    kb = PharmGKBSearcher(args.kb_clinvar, args.kb_rel, vocab=mesh)
    recs = load(args.results)
    abstracts = Abstracts(args.abstracts)

    need = sorted({p for r in recs for p in candidate_pmids(r) if p.isdigit() and not abstracts.path(p)})
    if need and args.fetch:
        sys.path.insert(0, os.path.join(HERE, "extbase"))
        from build_pubmed_corpus import efetch
        arts = efetch(need)
        for pmid, a in arts.items():
            with open(os.path.join(args.abstracts[0], f"PMID_{pmid}.txt"), "w", encoding="utf-8") as f:
                f.write(f"{a['title']}\n\nPMID: {pmid}. {a['journal']} ({a['year']}).\n\n{a['abstract']}\n")
        print(f"[replay] fetched {len(arts)} of {len(need)} abstracts")
        need = [p for p in need if p not in arts]
    if need:
        print(f"[replay] no abstract file for {len(need)} publications (digest title used): {', '.join(need[:12])}")

    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    n_old = n_new = changed = n_judged = n_unjudged = 0
    with open(args.out, "w", encoding="utf-8") as f:
        for r in recs:
            if not r.get("generated_answer") or "gene_ledger" not in r:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
                continue
            q = r.get("question", "")
            ents = kb.extract_entities(q)
            syns = [s for p in ents.get("phenotypes") or [] for s in (mesh.synonyms(p) if mesh else [])]
            words = candidate_rule.question_outcome_words(q, ents.get("drugs") or [], syns)
            judged = None
            if args.judged == "trace":
                judged = {str(p): bool(v) for p, v in ((r.get("candidate_trace") or {}).get("judged") or {}).items()}
                n_judged += len(judged)
            elif judged_all is not None:
                keys = judged_keys.get(str(r.get("id")), {})
                judged = {p: judged_all[k] for p, k in keys.items() if k in judged_all}
                n_judged += len(judged)
                n_unjudged += len(keys) - len(judged)
            top, trace = candidate_rule.rank_candidates(r.get("gene_ledger", []), r.get("paper_digests", []),
                                                        words, abstracts, k=args.k, judged=judged,
                                                        after=args.after, date_of=date_of,
                                                        require_main=args.main, lead=args.lead)
            if judged is not None and args.judged == "trace":
                trace["judged"] = judged
            old = list(r.get("candidate_genes") or [])
            text = r.get("answer_model", r.get("generated_answer", "")) or ""
            answer = text
            if top and text.strip() and text != FALLBACK:
                answer = (text.rstrip() + (candidate_rule.RULE_SENTENCE_AFTER if args.after
                                           else candidate_rule.RULE_SENTENCE) + ", ".join(top) + ".")
            n_old += len(old)
            n_new += len(top)
            changed += old != top
            f.write(json.dumps(dict(r, candidate_genes=top, generated_answer=answer, answer_model=text,
                                    candidate_trace=trace, candidate_genes_first_rule=old,
                                    replay_of=os.path.relpath(os.path.abspath(args.results), HERE)),
                               ensure_ascii=False) + "\n")
    done = [r for r in recs if r.get("generated_answer")]
    print(f"[replay] {len(done)} answers | candidates listed: {n_old} -> {n_new} | lists changed: {changed} | -> {args.out}")
    if judged_all is not None:
        print(f"[replay] outcome match of the model: {n_judged} publications judged, {n_unjudged} without a "
              f"judgement (outcome words used)")

    # the settings of the source run plus the rule, and the code that made this file
    stem = os.path.splitext(args.out)[0]
    src_env = os.path.splitext(args.results)[0] + ".settings.env"
    with open(stem + ".settings.env", "w", encoding="utf-8") as f:
        f.write(f"# replay of the answer step (replay_answer_step.py) on {datetime.date.today().isoformat()}\n"
                f"# source={os.path.abspath(args.results)}\n"
                f"# kb_clinvar={os.path.abspath(args.kb_clinvar)} kb_rel={os.path.abspath(args.kb_rel)}\n"
                f"# abstracts={' '.join(args.abstracts)}\n"
                f"AMG_CANDIDATE_RULE=question\n"
                f"AMG_OUTCOME_MATCH={'model' if args.judged else 'words'}\n"
                + (f"AMG_CANDIDATE_AFTER={args.after}\n" if args.after else "")
                + ("AMG_CANDIDATE_MAIN=1\n" if args.main else "")
                + (f"AMG_CANDIDATE_LEAD={args.lead}\n" if args.lead else "") + f"# k={args.k}\n"
                + (f"# judged={os.path.abspath(args.judged)}\n" if args.judged else ""))
        if os.path.exists(src_env):
            f.write("# --- settings of the source run ---\n" + open(src_env, encoding="utf-8").read())
        else:
            f.write(f"AMG_LEDGER_CANDIDATES={args.k}\n")
    state = os.path.join(os.path.dirname(os.path.abspath(args.out)), "code_state_replay")
    os.makedirs(state, exist_ok=True)
    for name in ("candidate_rule.py", "replay_answer_step.py", "judge_outcome_match.py"):
        shutil.copy(os.path.join(HERE, name), os.path.join(state, name))
    try:
        commit = subprocess.run(["git", "rev-parse", "HEAD"], cwd=HERE, capture_output=True, text=True).stdout.strip()
        open(os.path.join(state, "commit.txt"), "w").write(commit + "\n")
    except Exception:
        pass


if __name__ == "__main__":
    main()
