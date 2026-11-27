"""Score reading steps on a reading benchmark (docs/HOLDOUT_PLAN.md section 11).

    python eval_reading_bench.py v1=<folder>/v1.jsonl v2=<folder>/v2.jsonl \
        --pairs dataset/reading_bench/dev.jsonl --ci 5000 --ref v1 [--items]

A point is a (question, publication, gene) for which every ClinPGx annotation of the
publication with the question's drug has one direction (make_reading_bench.py). For a reader:

  right        the gene is listed with the curators' direction: positive as supported,
               negative as refuted                                  (the main measure, R1)
  wrong        listed with the other direction
  both         listed on both sides (possible with the first reading step only)
  not listed   the digest does not hold the gene (or there is no digest)
  glued        not listed, but a listed name is the symbol with an allele glued to it
               ("HLA-B1502" for HLA-B): the first reading step's spelling loss

Only pairs that every given reader has a row for are scored. Intervals and p values: paired
cluster bootstrap over publications (a publication's points stay together).
"""
import argparse
import collections
import json
import random
import re
import sys


def sym(g):
    return re.sub(r"\*.*$", "", str(g).strip().upper())


def load(path):
    with open(path, encoding="utf-8") as f:
        return {(r["set"], r["qid"], r["pmid"]): r for r in map(json.loads, filter(str.strip, f))}


def stance(digest, gene):
    d = digest or {}
    sup = {sym(g) for g in d.get("genes_supported", [])}
    ref = {sym(g) for g in d.get("genes_refuted", [])}
    if gene in sup and gene in ref:
        return "both"
    if gene in sup:
        return "sup"
    if gene in ref:
        return "ref"
    if any(re.fullmatch(re.escape(gene) + r"\d{1,5}[A-Z]?", x) for x in sup | ref):
        return "glued"
    return "none"


def summarise(pts):
    """pts: [(gold, stance)]"""
    c = collections.Counter()
    for gold, st in pts:
        c["n"] += 1
        c[gold] += 1
        right = (gold, st) in (("pos", "sup"), ("neg", "ref"))
        wrong = (gold, st) in (("pos", "ref"), ("neg", "sup"))
        c["right"] += right
        c["wrong"] += wrong
        c["right_" + gold] += right
        c["both"] += st == "both"
        c["glued"] += st == "glued"
        c["none"] += st in ("none", "glued")
    return c


def rate(a, b):
    return a / b if b else float("nan")


MEASURES = [("right", lambda c: rate(c["right"], c["n"])),
            ("positive as supported", lambda c: rate(c["right_pos"], c["pos"])),
            ("negative as refuted", lambda c: rate(c["right_neg"], c["neg"])),
            ("agreement among listed", lambda c: rate(c["right"], c["right"] + c["wrong"]))]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("readers", nargs="+", help="name=file")
    ap.add_argument("--pairs", required=True)
    ap.add_argument("--ci", type=int, default=5000, metavar="B")
    ap.add_argument("--ref", default="")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--items", action="store_true")
    args = ap.parse_args()
    with open(args.pairs, encoding="utf-8") as f:
        pairs = [json.loads(l) for l in f if l.strip()]
    readers = collections.OrderedDict((s.split("=", 1)[0], load(s.split("=", 1)[1])) for s in args.readers)
    keys = [(p["set"], p["qid"], p["pmid"]) for p in pairs]
    common = [k for k in keys if all(k in r for r in readers.values())]
    pair_of = {(p["set"], p["qid"], p["pmid"]): p for p in pairs}
    print(f"## Reading benchmark `{args.pairs}`\n")
    print(f"{len(common)} of {len(keys)} pairs have a row from every reader; "
          f"{len({k[2] for k in common})} publications, {sum(len(pair_of[k]['points']) for k in common)} points.\n")

    pts = {n: collections.defaultdict(list) for n in readers}     # reader -> pmid -> [(gold, stance)]
    vol = {n: collections.Counter() for n in readers}
    for k in common:
        p = pair_of[k]
        known = {x["gene"] for x in p["points"]} | set(p.get("mixed", []))
        for n, r in readers.items():
            d = r[k].get("digest")
            for x in p["points"]:
                pts[n][k[2]].append((x["gold"], stance(d, x["gene"])))
            listed = {sym(g) for g in (d or {}).get("genes_supported", []) + (d or {}).get("genes_refuted", [])}
            vol[n]["pairs"] += 1
            vol[n]["digest"] += d is not None
            vol[n]["fulltext"] += bool(d) and d.get("source") != "abstract"
            vol[n]["listed"] += len(listed)
            vol[n]["annotated"] += len(listed & known)
            vol[n]["refuted_listed"] += len({sym(g) for g in (d or {}).get("genes_refuted", [])})
            vol[n]["table_parts"] += (d or {}).get("table_parts_read", 0)
            vol[n]["parts"] += (d or {}).get("batches_read", 0)

    pmids = sorted({k[2] for k in common})
    print("| reader | points (positive / negative) | right (R1) | positive as supported | negative as refuted | "
          "wrong direction | both sides | not listed (glued spelling) | agreement among listed |")
    print("|---|---|---|---|---|---|---|---|---|")
    tot = {}
    for n in readers:
        c = tot[n] = summarise([x for p in pmids for x in pts[n][p]])
        print(f"| {n} | {c['n']} ({c['pos']} / {c['neg']}) | {c['right']} ({rate(c['right'], c['n']):.0%}) | "
              f"{c['right_pos']}/{c['pos']} ({rate(c['right_pos'], c['pos']):.0%}) | "
              f"{c['right_neg']}/{c['neg']} ({rate(c['right_neg'], c['neg']):.0%}) | {c['wrong']} | {c['both']} | "
              f"{c['none']} ({c['glued']}) | {c['right']}/{c['right'] + c['wrong']} "
              f"({rate(c['right'], c['right'] + c['wrong']):.0%}) |")
    print("\n| reader | pairs with a digest | of them full text | reading calls | table parts read | genes listed per pair | "
          "listed genes that ClinPGx annotates in the publication | refuted genes listed per pair |")
    print("|---|---|---|---|---|---|---|---|")
    for n in readers:
        v = vol[n]
        print(f"| {n} | {v['digest']}/{v['pairs']} | {v['fulltext']} | {v['parts']} | {v['table_parts']} | "
              f"{rate(v['listed'], v['pairs']):.1f} | {v['annotated']}/{v['listed']} ({rate(v['annotated'], v['listed']):.0%}) | "
              f"{rate(v['refuted_listed'], v['pairs']):.1f} |")

    if args.ref and args.ref in readers and args.ci:
        print(f"\n### Difference to `{args.ref}` (paired cluster bootstrap over publications, B = {args.ci})\n")
        print("| reader | measure | reader | reference | difference | 95% interval | p |")
        print("|---|---|---|---|---|---|---|")
        for n in readers:
            if n == args.ref:
                continue
            rng = random.Random(args.seed)
            draws = {m: [] for m, _ in MEASURES}
            for _ in range(args.ci):
                samp = [rng.choice(pmids) for _ in pmids]
                a = summarise([x for p in samp for x in pts[n][p]])
                b = summarise([x for p in samp for x in pts[args.ref][p]])
                for m, f in MEASURES:
                    d = f(a) - f(b)
                    if d == d:
                        draws[m].append(d)
            for m, f in MEASURES:
                v = sorted(draws[m])
                if not v:
                    continue
                lo, hi = v[int(0.025 * len(v))], v[min(len(v) - 1, int(0.975 * len(v)))]
                p = min(1.0, 2 * min(sum(1 for x in v if x <= 0), sum(1 for x in v if x >= 0)) / len(v))
                print(f"| {n} | {m} | {f(tot[n]):.3f} | {f(tot[args.ref]):.3f} | {f(tot[n]) - f(tot[args.ref]):+.3f} | "
                      f"[{lo:+.3f}, {hi:+.3f}] | {p:.3f} |")

    if args.items:
        print("\n### Points\n")
        print("| set | question | PMID | gene | ClinPGx | " + " | ".join(readers) + " |")
        print("|---|---|---|---|---|" + "---|" * len(readers))
        for k in common:
            for x in pair_of[k]["points"]:
                print(f"| {k[0]} | {k[1]} | {k[2]} | {x['gene']} | {x['gold']} | "
                      + " | ".join(stance(readers[n][k].get("digest"), x["gene"]) for n in readers) + " |")


if __name__ == "__main__":
    main()
