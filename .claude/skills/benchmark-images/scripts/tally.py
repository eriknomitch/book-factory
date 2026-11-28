#!/usr/bin/env python3
"""Join a benchmark run's scores to its key and print the tables of a scorecard, as Markdown.

    python3 .claude/skills/benchmark-images/scripts/tally.py build/benchmarks/<run>

Reads results.csv (written by `python3 -m factory.art bench`) and scores.csv (filled in by the
scorer, one row per image). Stops if a score is missing or is not a value the rubric allows.

Models are ranked by the share of their images that pass every gate, then by the mean of their
marks, then by cost. With --by case the first table has one row per prompt in place of one per
model, for a run that compares wordings on one model.
"""
import argparse
import csv
import statistics
import sys
from pathlib import Path

GATES = ["correct", "hands", "no_text", "clear_top"]
MARKS = ["style", "character", "composition", "appeal"]


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("run", help="a folder in build/benchmarks/")
    ap.add_argument("--by", choices=["model", "case"], default="model")
    a = ap.parse_args()
    by, run = a.by, Path(a.run)
    results = {(r["case"], r["tile"]): r for r in csv.DictReader((run / "results.csv").open()) if r["file"]}
    failed = [r for r in csv.DictReader((run / "results.csv").open()) if not r["file"]]
    scores = {(r["case"], r["tile"]): r for r in csv.DictReader((run / "scores.csv").open())}

    bad = []
    for key in results:
        s = scores.get(key)
        if s is None:
            bad.append(f"{key[0]} {key[1]}: no row in scores.csv")
            continue
        for g in GATES:
            if s[g] not in ("pass", "fail", "na"):
                bad.append(f"{key[0]} {key[1]}: {g} is {s[g]!r}, not pass, fail or na")
        for m in MARKS:
            if s[m] not in ("1", "2", "3", "4", "5", "na"):
                bad.append(f"{key[0]} {key[1]}: {m} is {s[m]!r}, not 1 to 5 or na")
    if bad:
        sys.exit("scores.csv is not finished:\n  " + "\n  ".join(bad))

    def mean(values):
        values = [float(v) for v in values if v not in ("", "na")]
        return statistics.mean(values) if values else None

    def show(x, fmt):
        return "-" if x is None else format(x, fmt)

    groups = {}
    for key, r in results.items():
        groups.setdefault(r[by], []).append((r, scores[key]))
    rows = []
    for name, pairs in groups.items():
        clean = sum(all(s[g] != "fail" for g in GATES) for _, s in pairs)
        marks = mean([v for _, s in pairs for v in (s[m] for m in MARKS)])
        rows.append({
            "name": name, "n": len(pairs), "clean": clean / len(pairs), "marks": marks,
            "fails": {g: sum(s[g] == "fail" for _, s in pairs) for g in GATES},
            "each": {m: mean([s[m] for _, s in pairs]) for m in MARKS},
            "cost": mean([r["cost_usd"] for r, _ in pairs]), "seconds": mean([r["seconds"] for r, _ in pairs]),
            "painted": mean([r["top_painted"] for r, _ in pairs]), "paper": mean([r["paper_off"] for r, _ in pairs]),
        })
    rows.sort(key=lambda x: (-x["clean"], -(x["marks"] or 0), x["cost"] or 0))

    print(f"### Ranking, by {by}\n")
    print(f"| # | {by.capitalize()} | Images | Pass every gate | Fails: " + " / ".join(GATES) + " | Mean mark | "
          + " | ".join(m.capitalize() for m in MARKS) + " |")
    print("|---|---|---|---|---|---|" + "---|" * len(MARKS))
    for i, x in enumerate(rows, 1):
        print(f"| {i} | `{x['name']}` | {x['n']} | {x['clean']:.0%} | " + " / ".join(str(x["fails"][g]) for g in GATES)
              + f" | {show(x['marks'], '.2f')} | " + " | ".join(show(x["each"][m], ".1f") for m in MARKS) + " |")

    print("\n### Measured\n")
    print(f"| {by.capitalize()} | Cost per image | Seconds per image | Empty area painted | Paper tone off |")
    print("|---|---|---|---|---|")
    for x in rows:
        print(f"| `{x['name']}` | US${show(x['cost'], '.3f')} | {show(x['seconds'], '.0f')} | {show(x['painted'], '.1%')} | {show(x['paper'], '.1%')} |")

    print("\n### Every image\n")
    print("| Case | Image | Model | " + " | ".join(GATES + MARKS) + " | Notes |")
    print("|---|---|---|" + "---|" * (len(GATES) + len(MARKS) + 1))
    for key in sorted(results):
        r, s = results[key], scores[key]
        print(f"| {key[0]} | {key[1]} | `{r['model']}` | " + " | ".join(s[c] for c in GATES + MARKS) + f" | {s['notes']} |")
    if failed:
        print("\n### Requests that failed\n")
        for r in failed:
            print(f"- {r['case']}, `{r['model']}`: {r['error']}")
    total = sum(float(r["cost_usd"]) for r in results.values())
    print(f"\n{len(results)} images, US${total:.2f}.")


if __name__ == "__main__":
    main()
