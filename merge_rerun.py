"""A run file in which the rows of a second run replace the rows of a first run
(docs/HOLDOUT_PLAN.md 13.6: the questions whose reading changes with a new switch are run
again, the other questions keep their stored rows).

    python merge_rerun.py <first run file> <second run file> <out file>

Rows are matched by `id`. Every row of the out file gets `merged_from` (the file it came from).
The settings of the two parts are not the same: read the out file through replays of the answer
step (score_disc.bash with REF=<a replay>), not through its lists as they were made.
"""
import json
import os
import sys


def main():
    first, second, out = sys.argv[1:4]
    rows = {}
    for src in (first, second):
        for line in open(src, encoding="utf-8"):
            if line.strip():
                r = json.loads(line)
                rows[r["id"]] = dict(r, merged_from=src)
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        for i in sorted(rows):
            f.write(json.dumps(rows[i], ensure_ascii=False) + "\n")
    n2 = sum(r["merged_from"] == second for r in rows.values())
    print(f"[merge] {len(rows)} questions -> {out} ({n2} from {second}, {len(rows) - n2} from {first})")


if __name__ == "__main__":
    main()
