"""Model judgements "the study measured the outcome of the question" for stored runs
(docs/HOLDOUT_PLAN.md 12.6): the one model step of the candidate rule with
AMG_OUTCOME_MATCH=model, run on stored result files so that the answer step can be replayed.

    python judge_outcome_match.py --out results/holdout/v5_answer_dev/outcome_match.json \
        results/holdout/v4_dev/iter.jsonl results/holdout/v4_dev/single.jsonl ...

For every question of every file: the supporting publications of the ledger candidates
(candidate_rule.candidate_publications) go to the pipeline's own `_judge_outcomes` (prompt and
parser of candidate_rule.py, batches of ten). No search and no reading.

Output: {"judgements": {key: true|false}, "files": {file: {question id: {pmid: key}}}} with
key = sha1(question, endpoint, title). A judgement is made once per key, so the same
publication record gets the same judgement in every run file of a question. Keys that are in
the output file already are not asked again, so a job can be run again.
replay_answer_step.py --judged reads the file.
"""
import argparse
import hashlib
import importlib.util
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import candidate_rule                                   # noqa: E402


def key_of(question, pub):
    raw = "\x1f".join([str(question).strip(), pub.get("endpoint", ""), pub.get("title", "")])
    return hashlib.sha1(raw.encode("utf-8")).hexdigest()


def load(path):
    return [json.loads(l) for l in open(path, encoding="utf-8") if l.strip()]


def save(store, path):
    with open(path + ".tmp", "w", encoding="utf-8") as f:
        json.dump(store, f)
    os.replace(path + ".tmp", path)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("results", nargs="+")
    ap.add_argument("--out", required=True)
    ap.add_argument("--limit", type=int, default=0, help="first N questions of each file (test)")
    args = ap.parse_args()

    store = {"judgements": {}, "files": {}}
    if os.path.exists(args.out):
        store = json.load(open(args.out, encoding="utf-8"))
    spec = importlib.util.spec_from_file_location("amg_kg", os.path.join(HERE, "AMG-with-KG.py"))
    amg = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(amg)
    S = amg.AMG_RAG_System(use_openai=True, openai_key=os.environ.get("OPENAI_API_KEY", "ollama"))

    t0, asked, calls = time.monotonic(), 0, 0
    for path in args.results:
        name = os.path.relpath(os.path.abspath(path), HERE)
        per_file = store["files"].setdefault(name, {})
        recs = [r for r in load(path) if r.get("generated_answer")]
        if args.limit:
            recs = recs[:args.limit]
        for r in recs:
            q = r.get("question", "")
            pubs = candidate_rule.candidate_publications(r.get("gene_ledger", []), r.get("paper_digests", []))
            keys = {p["pmid"]: key_of(q, p) for p in pubs}
            todo, seen = [], set()
            for p in pubs:                               # one judgement per distinct record
                k = keys[p["pmid"]]
                if k not in store["judgements"] and k not in seen:
                    seen.add(k)
                    todo.append(p)
            if todo:
                got = S._judge_outcomes(q, todo)
                asked += len(todo)
                calls += -(-len(todo) // candidate_rule.JUDGE_BATCH)
                for p in todo:
                    if p["pmid"] in got:
                        store["judgements"][keys[p["pmid"]]] = bool(got[p["pmid"]])
            per_file[str(r["id"])] = keys
            if todo:                                     # after every question: a time limit loses little
                save(store, args.out)
        save(store, args.out)
        n = sum(len(v) for v in per_file.values())
        miss = sum(1 for v in per_file.values() for k in v.values() if k not in store["judgements"])
        print(f"[judge] {name}: {len(recs)} questions, {n} publications, {miss} without a judgement", flush=True)
    yes = sum(store["judgements"].values())
    print(f"[judge] asked {asked} publications in {calls} calls, {time.monotonic() - t0:.0f} s; "
          f"{len(store['judgements'])} judgements in the file, {yes} on the question")


if __name__ == "__main__":
    main()
