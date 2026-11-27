"""Where the gold items of a hold-out run are found and lost, with the share of the discovery
lane (docs/HOLDOUT_PLAN.md section 13).

    python eval_discovery.py disc=results/holdout/v6_dev/disc.jsonl single=results/holdout/v4_dev/single.jsonl \
        --questions dataset/ADR_DataSet_2019/holdout_questions.jsonl

Per run, over the gold items of the questions that the run answered:

  retrieved    a gold publication is in the evidence log
  by lane A/B  ... and the discovery lane found it (`via` = discovery:A / discovery:B)
  lane only    ... and no other search stage found it
  read         a gold publication has a reading record
  in ledger    the gene has a ledger group;  candidate = a candidate group
  on question  ... a candidate whose supporting publication the judge put on the question
               (`candidate_trace.judged`; runs without stored judgements show "-")
  listed       the gene is in the answer's candidate list

and per question: publications retrieved and read, hits of the lane (A; B before and after the
judge), reading records from lane publications. No model call and no network.
"""
import argparse
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import candidate_rule                                    # noqa: E402


def load(p):
    return [json.loads(l) for l in open(p, encoding="utf-8") if l.strip()]


def pmid_of(ref):
    return str(ref or "").replace("PMID:", "").split("/")[0].split("#")[0]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("systems", nargs="+", help="name=results.jsonl")
    ap.add_argument("--questions", required=True)
    ap.add_argument("--items", action="store_true", help="one line per gold item that is not listed")
    args = ap.parse_args()
    items = {it["id"]: it for it in load(args.questions)}
    cols = ["items", "retrieved", "by lane A", "by lane B", "lane only", "read", "in ledger",
            "candidate", "on question", "listed"]
    rows, per_q, lost = [], [], []
    for spec in args.systems:
        name, path = spec.split("=", 1)
        recs = {r["id"]: r for r in load(path) if r.get("generated_answer")}
        c = dict.fromkeys(cols, 0)
        has_judged = False
        q = {"questions": 0, "retrieved": 0, "read": 0, "A": 0, "B": 0, "B_kept": 0, "lane_read": 0}
        for qid, it in items.items():
            r = recs.get(qid)
            if r is None:
                continue
            log = [e for e in r.get("evidence_log", []) if e.get("source") == "PubMed"]
            via = {}
            for e in log:
                via.setdefault(pmid_of(e.get("ref")), set()).add(
                    str(e.get("via") or "")[:11] if e.get("stage") == "discovery" else "other")
            digests = {str(d.get("pmid", "")): d for d in r.get("paper_digests", [])}
            groups = {}
            for e in r.get("gene_ledger", []):
                groups.setdefault(str(e.get("gene", "")).upper(), []).append(e)
            trace = r.get("candidate_trace") or {}
            judged = trace.get("judged")
            has_judged = has_judged or judged is not None
            listed = {str(g).upper() for g in r.get("candidate_genes") or []}
            d = r.get("discovery") or {}
            q["questions"] += 1
            q["retrieved"] += len(via)
            q["read"] += int((r.get("read_counts") or {}).get("publications", len(digests)))
            q["A"] += int(d.get("A", 0)); q["B"] += int(d.get("B", 0)); q["B_kept"] += int(d.get("B_kept", 0))
            q["lane_read"] += sum(1 for x in digests.values() if str(x.get("via", "")).startswith("discovery"))
            for x in it["bench_gold"]:
                gs = [g.upper() for g in x["genes"]]
                v = set().union(*(via.get(p, set()) for p in x["pmids"]))
                es = [e for g in gs for e in groups.get(g, [])]
                cand = [e for e in es if e.get("candidate")]
                onq = None
                if judged is not None:
                    pm = set().union(*(candidate_rule._supporting_pmids(e) for e in es)) if cand else set()
                    onq = any(judged.get(p) for p in pm)
                flags = {"items": True, "retrieved": bool(v), "by lane A": "discovery:A" in v,
                         "by lane B": "discovery:B" in v, "lane only": bool(v) and "other" not in v,
                         "read": any(p in digests for p in x["pmids"]), "in ledger": bool(es),
                         "candidate": bool(cand), "on question": bool(onq), "listed": any(g in listed for g in gs)}
                for k in cols:
                    c[k] += flags[k]
                if not flags["listed"]:
                    stage = next((k for k in ("retrieved", "read", "in ledger", "candidate", "on question")
                                  if not flags[k] and not (k == "on question" and judged is None)), "the list rule")
                    lost.append((name, it["bench_drug"], it["bench_outcome"], "/".join(gs), stage))
        if not has_judged:
            c["on question"] = "-"
        rows.append((name, c))
        per_q.append((name, q))
    print("| run | " + " | ".join(cols) + " |")
    print("|---|" + "---|" * len(cols))
    for name, c in rows:
        print(f"| {name} | " + " | ".join(str(c[k]) for k in cols) + " |")
    print()
    print("| run | questions | retrieved per question | read per question | lane A hits | lane B hits | "
          "lane B kept | reading records from the lane |")
    print("|---|---|---|---|---|---|---|---|")
    for name, q in per_q:
        n = max(q["questions"], 1)
        print(f"| {name} | {q['questions']} | {q['retrieved'] / n:.1f} | {q['read'] / n:.1f} | {q['A'] / n:.1f} | "
              f"{q['B'] / n:.1f} | {q['B_kept'] / n:.1f} | {q['lane_read'] / n:.1f} |")
    if args.items:
        print("\nGold items that the answer does not list, and the first step that lost them:\n")
        print("| run | drug | outcome | gene | lost at |")
        print("|---|---|---|---|---|")
        for row in lost:
            print("| " + " | ".join(row) + " |")


if __name__ == "__main__":
    main()
