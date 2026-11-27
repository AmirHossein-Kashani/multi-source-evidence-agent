"""Per-question budget of the iterative run, for the single-pass control at equal reading.

The iterative pipeline can stop a round early, so the number of publications it reads differs
from question to question. A fixed limit cannot make the control equal; this file can:

    python make_read_budget.py <iterative results.jsonl> <questions.jsonl> <budget.json> [--n N]

writes {question id: {"publications": P, "queries": S}} from each result's `read_counts`
(publications handed to the reading stage; distinct search queries: a query that matched
nothing is relaxed and can then repeat an issued one, such repeats are not counted). A run without rounds that
is started with AMG_READ_BUDGET_FILE=<budget.json> then issues S queries in its one pass and
reads exactly P publications for that question (AMG_RAG_System._spend_first_pass_budget).

Exit code 1 (and no file) when the iterative run does not cover every question yet: the
control must not start on a part of the budget.
"""
import argparse
import json
import sys


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("results")
    ap.add_argument("questions")
    ap.add_argument("out")
    ap.add_argument("--n", type=int, default=0, help="N questions from --offset (0 = all)")
    ap.add_argument("--offset", type=int, default=0)
    args = ap.parse_args()

    ids = [json.loads(l)["id"] for l in open(args.questions, encoding="utf-8") if l.strip()]
    ids = ids[args.offset: args.offset + args.n] if args.n else ids[args.offset:]
    budget = {}
    try:
        for line in open(args.results, encoding="utf-8"):
            if not line.strip():
                continue
            r = json.loads(line)
            rc = r.get("read_counts")
            if rc and (r.get("generated_answer") or "").strip():
                budget[str(r["id"])] = {"publications": int(rc["publications"]),
                                        "queries": int(rc.get("queries_distinct", rc["queries"])),
                                        "text_parts": int(rc.get("text_parts", 0))}
    except FileNotFoundError:
        pass
    missing = [i for i in ids if str(i) not in budget]
    if missing:
        print(f"[budget] iterative run incomplete: {len(missing)} of {len(ids)} question(s) "
              f"without a result -- no budget file written")
        sys.exit(1)
    budget = {str(i): budget[str(i)] for i in ids}
    with open(args.out, "w", encoding="utf-8") as f:
        json.dump(budget, f, indent=1)
    p = [b["publications"] for b in budget.values()]
    q = [b["queries"] for b in budget.values()]
    print(f"[budget] {len(budget)} questions -> {args.out} | publications mean {sum(p) / len(p):.1f} "
          f"(min {min(p)}, max {max(p)}) | queries mean {sum(q) / len(q):.1f}")


if __name__ == "__main__":
    main()
