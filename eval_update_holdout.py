"""Score the update questions: later evidence on a pair the old tables know (docs/HOLDOUT_PLAN.md 10.4b).

    python eval_update_holdout.py iter=<runA>/iter.jsonl,<runB>/iter.jsonl single=... plainrag=... \
        --questions <A>/holdout_questions.jsonl,<B>/holdout_questions.jsonl [--pair iter single] [--ci 5000] [--items]

A system is one result file per slice, in the order of --questions. Negative gold item = a gene
of a known pair and the later publication(s) that ClinPGx annotated "Not associated with".

  retrieved   the publication is in the evidence log
  read        it was handed to the reading stage (`read_pmids`; older files: it has a digest)
  refuted     the digest of that publication lists the gene in `genes_refuted`      (reading)
  U1          the publication is on the refuting side of a ledger group of the gene (main)
  wrong side  the publication is on the supporting side of a ledger group of the gene
  refuting side only / both sides / supporting side only
              the three cases apart: U1 also counts a publication that the ledger holds on
              both sides of the gene (the first reading step lists a gene on both sides; the
              second one gives one direction per gene and publication)

Later positive items (`bench_update_pos`): supporting side = correct, refuting side = false
refutation. Intervals: 95% percentile, cluster bootstrap over questions; differences paired.
"""
import argparse
import json
import random
import re

PMID = re.compile(r"PMID:(\d+)")


def load(p):
    return [json.loads(l) for l in open(p, encoding="utf-8") if l.strip()]


def sym(g):
    return re.sub(r"\*.*$", "", str(g).strip().upper())


def pmids_of(refs):
    return {m.group(1) for r in refs for m in [PMID.search(r or "")] if m}


def view(rec):
    """What one result holds, per gene and per publication."""
    retrieved = pmids_of(e.get("ref") for e in rec.get("evidence_log", []) if e.get("source") == "PubMed")
    digests = {str(d.get("pmid", "")): d for d in rec.get("paper_digests", [])}
    read = {str(p) for p in rec["read_pmids"]} if "read_pmids" in rec else set(digests)
    sup, ref, disputed = {}, {}, set()
    for e in rec.get("gene_ledger", []):
        g = sym(e["gene"])
        sup.setdefault(g, set()).update(pmids_of(e.get("supporting_refs") or [s.get("ref") for s in e.get("supporting", [])]))
        ref.setdefault(g, set()).update(pmids_of(e.get("refuting_refs") or [s.get("ref") for s in e.get("refuting", [])]))
        if e.get("disputed"):
            disputed.add(g)
    return {"retrieved": retrieved, "read": read, "digests": digests, "sup": sup, "ref": ref, "disputed": disputed,
            "has_ledger": bool(rec.get("gene_ledger"))}


def score_item(v, item):
    gs, ps = [sym(g) for g in item["genes"]], [str(p) for p in item["pmids"]]
    dg = [v["digests"][p] for p in ps if p in v["digests"]]
    led_ref = any(p in v["ref"].get(g, ()) for g in gs for p in ps)
    led_sup = any(p in v["sup"].get(g, ()) for g in gs for p in ps)
    return {
        "genes": "/".join(gs), "pmids": ",".join(ps),
        "retrieved": any(p in v["retrieved"] for p in ps),
        "read": any(p in v["read"] for p in ps),
        "refuted": any(g in {sym(x) for x in d.get("genes_refuted", [])} for d in dg for g in gs),
        "supported": any(g in {sym(x) for x in d.get("genes_supported", [])} for d in dg for g in gs),
        "ledger_ref": led_ref,
        "ledger_sup": led_sup,
        "ref_only": led_ref and not led_sup,         # one direction: the publication refutes
        "sup_only": led_sup and not led_ref,         # one direction: the publication supports
        "both": led_ref and led_sup,                 # the publication is on both sides
        "in_ledger": any(g in v["sup"] or g in v["ref"] for g in gs),
        "disputed": any(g in v["disputed"] for g in gs),
        # the text that the reading stage had for the publication (--by-source)
        "text": ("full text" if any(str(d.get("source") or "abstract") != "abstract" for d in dg)
                 else "abstract only" if dg else "no digest"),
    }


def boot(keys, stat, B, seed):
    rng = random.Random(seed)
    vals = []
    for _ in range(B):
        x = stat([rng.choice(keys) for _ in keys])
        if x is not None and x == x:
            vals.append(x)
    if not vals:
        return float("nan"), float("nan"), float("nan")
    vals.sort()
    p = 2 * min(sum(x <= 0 for x in vals), sum(x >= 0 for x in vals)) / len(vals)
    return vals[int(0.025 * len(vals))], vals[min(len(vals) - 1, int(0.975 * len(vals)))], min(1.0, p)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("systems", nargs="+", help="name=file[,file of the next slice ...]")
    ap.add_argument("--questions", required=True, help="question file per slice, comma-separated")
    ap.add_argument("--slices", default="", help="names of the slices, comma-separated (default: s0,s1,...)")
    ap.add_argument("--pair", nargs=2, default=["iter", "single"], metavar=("A", "B"))
    ap.add_argument("--ci", type=int, default=5000, metavar="B")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--items", action="store_true")
    ap.add_argument("--by-source", action="store_true",
                    help="read negative items by the text the reading stage had (full text or abstract only)")
    args = ap.parse_args()

    qfiles = args.questions.split(",")
    names = args.slices.split(",") if args.slices else [f"s{i}" for i in range(len(qfiles))]
    items = {(k, it["id"]): it for k, qf in enumerate(qfiles) for it in load(qf)}
    rows = {}                                    # system -> key -> {"neg": [...], "pos": [...]}
    for spec in args.systems:
        name, paths = spec.split("=", 1)
        rows[name] = {}
        for k, path in enumerate(paths.split(",")):
            if not path:
                continue
            for rec in load(path):
                key = (k, rec["id"])
                if key in items and rec.get("generated_answer"):
                    v = view(rec)
                    rows[name][key] = {"neg": [score_item(v, x) for x in items[key]["bench_gold"]],
                                       "pos": [score_item(v, x) for x in items[key].get("bench_update_pos", [])],
                                       "has_ledger": v["has_ledger"]}
    n_neg = sum(len(it["bench_gold"]) for it in items.values())
    n_pos = sum(len(it.get("bench_update_pos", [])) for it in items.values())
    print(f"## Update questions: {len(items)} questions, {n_neg} negative items, {n_pos} later positive items "
          f"(slices: {', '.join(f'{n} {sum(1 for k in items if k[0] == i)}' for i, n in enumerate(names))})\n")

    def cnt(name, keys, side, field):
        return sum(r[field] for k in keys if k in rows[name] for r in rows[name][k][side])

    def tot(name, keys, side):
        return sum(len(rows[name][k][side]) for k in keys if k in rows[name])

    def pq(name, keys, field="ledger_ref"):          # per-question recall
        vals = [sum(r[field] for r in rows[name][k]["neg"]) / len(rows[name][k]["neg"])
                for k in keys if k in rows[name] and rows[name][k]["neg"]]
        return sum(vals) / len(vals) if vals else float("nan")

    scopes = [("all", sorted(items))] + [(n, sorted(k for k in items if k[0] == i)) for i, n in enumerate(names)]
    print("### Negative items (the later publication reports no association)\n")
    print("| system | slice | questions | items | retrieved | read | reading: gene refuted | reading: gene supported | "
          "U1: on the refuting side of the ledger | on the supporting side | refuting side only | both sides | "
          "supporting side only | questions with a U1 item | per-question recall (U1) |")
    print("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for name in rows:
        for sname, keys in scopes:
            keys = [k for k in keys if k in rows[name]]
            n = tot(name, keys, "neg")
            if not n:
                continue
            f = lambda field: f"{cnt(name, keys, 'neg', field)}/{n} ({cnt(name, keys, 'neg', field) / n:.0%})"   # noqa: E731
            led = any(rows[name][k]["has_ledger"] for k in keys)
            anyq = sum(1 for k in keys if any(r["ledger_ref"] for r in rows[name][k]["neg"]))
            print(f"| {name} | {sname} | {len(keys)} | {n} | {f('retrieved')} | {f('read')} | "
                  + (f"{f('refuted')} | {f('supported')} | {f('ledger_ref')} | {f('ledger_sup')} | {f('ref_only')} | "
                     f"{f('both')} | {f('sup_only')} | {anyq}/{len(keys)} | {pq(name, keys):.2f} |"
                     if led else "- | - | - | - | - | - | - | - | - |"))

    if n_pos:
        print("\n### Later positive items in the same questions (the later publication reports an association)\n")
        print("| system | slice | items | retrieved | read | on the supporting side (correct) | on the refuting side (false refutation) |")
        print("|---|---|---|---|---|---|---|")
        for name in rows:
            for sname, keys in scopes:
                keys = [k for k in keys if k in rows[name]]
                n = tot(name, keys, "pos")
                if not n:
                    continue
                f = lambda field: f"{cnt(name, keys, 'pos', field)}/{n} ({cnt(name, keys, 'pos', field) / n:.0%})"   # noqa: E731
                led = any(rows[name][k]["has_ledger"] for k in keys)
                print(f"| {name} | {sname} | {n} | {f('retrieved')} | {f('read')} | "
                      + (f"{f('ledger_sup')} | {f('ledger_ref')} |" if led else "- | - |"))

    fn = [(k, i) for k, it in items.items() for i, x in enumerate(it["bench_gold"])
          if x["genes"][0] in it.get("bench_first_negative", [])]
    if fn:
        print(f"\n### Subset: pairs whose first negative evidence is later than the cut-off ({len(fn)} items; "
              "their label in the old table was set back to \"associated\")\n")
        print("| system | retrieved | read | U1 | the gene's ledger group is marked disputed |\n|---|---|---|---|---|")
        for name in rows:
            got = [rows[name][k]["neg"][i] for k, i in fn if k in rows[name]]
            if got and any(rows[name][k]["has_ledger"] for k, _ in fn if k in rows[name]):
                print(f"| {name} | {sum(r['retrieved'] for r in got)}/{len(got)} | {sum(r['read'] for r in got)}/{len(got)} | "
                      f"{sum(r['ledger_ref'] for r in got)}/{len(got)} | {sum(r['disputed'] for r in got)}/{len(got)} |")

    if args.by_source:
        print("\n### Read negative items by the text that the reading stage had (all slices)\n")
        print("| system | text | read items | U1 | refuting side only | both sides | supporting side only | gene on neither side |")
        print("|---|---|---|---|---|---|---|---|")
        for name in rows:
            got = [r for k in sorted(items) if k in rows[name] for r in rows[name][k]["neg"] if r["read"]]
            for label in ("full text", "abstract only", "no digest"):
                g = [r for r in got if r["text"] == label]
                if g:
                    c = lambda field: sum(r[field] for r in g)   # noqa: E731
                    print(f"| {name} | {label} | {len(g)} | {c('ledger_ref')} | {c('ref_only')} | {c('both')} | {c('sup_only')} | "
                          f"{sum(not r['ledger_ref'] and not r['ledger_sup'] for r in g)} |")

    A, B_ = args.pair
    if args.ci and A in rows and B_ in rows:
        print(f"\n### Paired differences `{A}` minus `{B_}` (cluster bootstrap over questions, B={args.ci})\n")
        print(f"| slice | measure | {A} | {B_} | difference | 95% interval | p |\n|---|---|---|---|---|---|---|")
        for sname, keys in scopes:
            keys = [k for k in keys if k in rows[A] and k in rows[B_]]
            if not keys:
                continue
            for label, field in (("U1, item recall (main measure)", "ledger_ref"), ("retrieved, item recall", "retrieved"),
                                 ("read, item recall", "read"), ("reading: gene refuted, item recall", "refuted"),
                                 ("refuting side only, item share", "ref_only"), ("both sides, item share", "both"),
                                 ("supporting side only, item share", "sup_only")):
                def stat(ks, field=field):
                    n = tot(A, ks, "neg")
                    return (cnt(A, ks, "neg", field) - cnt(B_, ks, "neg", field)) / n if n else None
                n = tot(A, keys, "neg")
                a, b = cnt(A, keys, "neg", field) / n, cnt(B_, keys, "neg", field) / n
                lo, hi, p = boot(keys, stat, args.ci, args.seed)
                print(f"| {sname} | {label} | {a:.2f} | {b:.2f} | {a - b:+.2f} | [{lo:+.2f}, {hi:+.2f}] | {p:.3f} |")
            lo, hi, p = boot(keys, lambda ks: pq(A, ks) - pq(B_, ks), args.ci, args.seed)
            print(f"| {sname} | U1, per-question recall | {pq(A, keys):.2f} | {pq(B_, keys):.2f} | "
                  f"{pq(A, keys) - pq(B_, keys):+.2f} | [{lo:+.2f}, {hi:+.2f}] | {p:.3f} |")

    if args.items:
        flag = lambda r: "".join(c for c, f in (("r", "retrieved"), ("R", "read"), ("x", "refuted"), ("U", "ledger_ref"),   # noqa: E731
                                                ("s", "ledger_sup")) if r[f]) or "-"
        print("\n### Per negative item (r = retrieved, R = read, x = reading refuted the gene, U = refuting side of the "
              "ledger, s = supporting side)\n")
        print("| slice | drug | adverse reaction | gene | publication | " + " | ".join(rows) + " |")
        print("|---|---|---|---|---|" + "---|" * len(rows))
        for key in sorted(items):
            it = items[key]
            for i, x in enumerate(it["bench_gold"]):
                cells = [flag(rows[n][key]["neg"][i]) if key in rows[n] else "." for n in rows]
                print(f"| {names[key[0]]} | {it['bench_drug']} | {it['bench_outcome']} | {x['genes'][0]} | "
                      f"{','.join(x['pmids'])} | " + " | ".join(cells) + " |")


if __name__ == "__main__":
    main()
