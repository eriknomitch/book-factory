#!/usr/bin/env python3
"""Check a reading's marks and events, and print the tables of its report, as Markdown.

    python3 .claude/skills/read-aloud/scripts/tally.py READING_DIR
    python3 .claude/skills/read-aloud/scripts/tally.py READING_DIR READING_DIR [READING_DIR ...]

READING_DIR holds scores.csv, events.csv, and book.csv, as reading_pack.py wrote them and the reader
filled them in. The script stops, and says why, if a mark is missing, a value is not one the
attributes allow, or a low mark has no note.

With one folder it prints the sitting in numbers, every stop with its marks, the marks by section,
the low points, the peak and the end, the problems ranked, the good moments, and the marks for the
whole book. With several folders it prints a panel: the same book read by several readers, with
the spread of each mark and the problems that more than one reading found.

A problem is ranked by its severity, then by how many readings like this one it would happen in,
then by whether it comes back on a second reading, then by what the prediction rests on.
"""
import argparse
import csv
import statistics
import sys
from collections import Counter, defaultdict
from pathlib import Path

from _common import BASIS, BOOK_MARKS, GOOD, LIKELIHOOD, LISTENER_MARKS, MARKS, PROBLEMS, clock

VALID_MARK = {"1", "2", "3", "4", "5", "na"}


def read(folder: Path, name: str) -> list[dict]:
    f = folder / name
    if not f.exists():
        sys.exit(f"{f} is missing. A reading folder holds scores.csv, events.csv, and book.csv.")
    with f.open(newline="", encoding="utf-8") as fh:
        return [{k: (v or "").strip() for k, v in row.items() if k} for row in csv.DictReader(fh)]


def load(folder: Path) -> tuple[list[dict], list[dict], list[dict]]:
    scores, events, book = read(folder, "scores.csv"), read(folder, "events.csv"), read(folder, "book.csv")
    bad = []
    stops = {r["stop"] for r in scores}
    for r in scores:
        where = f"scores.csv, stop {r['stop']}"
        for m in MARKS:
            if r.get(m) not in VALID_MARK:
                bad.append(f"{where}: {m} is {r.get(m)!r}, not 1 to 5 or na")
        if not r.get("talk_seconds", "").isdigit():
            bad.append(f"{where}: talk_seconds is {r.get('talk_seconds')!r}, not a whole number of seconds (0 for none)")
        if not r.get("mood"):
            bad.append(f"{where}: no mood. Give the listener's mood in a word or two.")
        if any(r.get(m) in ("1", "2") for m in MARKS) and not r.get("note"):
            bad.append(f"{where}: a mark of 2 or under and no note saying what was seen")
    for i, e in enumerate(events, 2):
        where = f"events.csv, line {i}"
        if e["stop"] not in stops:
            bad.append(f"{where}: stop {e['stop']!r} is not a stop in scores.csv")
        if e["kind"] not in PROBLEMS + GOOD:
            bad.append(f"{where}: kind is {e['kind']!r}. Problems: {', '.join(PROBLEMS)}. Good moments: {', '.join(GOOD)}.")
        for col in ("who", "what", "evidence"):
            if not e.get(col):
                bad.append(f"{where}: no {col}")
        if e.get("basis") not in BASIS:
            bad.append(f"{where}: basis is {e.get('basis')!r}, not one of {', '.join(BASIS)}")
        if e["kind"] in PROBLEMS:
            if e.get("severity") not in ("1", "2", "3", "4"):
                bad.append(f"{where}: severity is {e.get('severity')!r}, not 1 to 4")
            if e.get("likelihood") not in LIKELIHOOD:
                bad.append(f"{where}: likelihood is {e.get('likelihood')!r}, not one of {', '.join(LIKELIHOOD)}")
            if e.get("persists") not in ("yes", "no"):
                bad.append(f"{where}: persists is {e.get('persists')!r}, not yes or no")
            if e.get("severity") in ("2", "3", "4") and not e.get("fix"):
                bad.append(f"{where}: a problem of severity 2 or more with no fix proposed")
    got = {r["attribute"]: r for r in book}
    for m in BOOK_MARKS:
        if m not in got or got[m].get("mark") not in VALID_MARK:
            bad.append(f"book.csv: {m} is {got.get(m, {}).get('mark')!r}, not 1 to 5 or na")
        elif not got[m].get("note"):
            bad.append(f"book.csv: {m} has no note. Say in a line what the mark rests on.")
    if bad:
        sys.exit(f"{folder} is not finished:\n  " + "\n  ".join(bad))
    return scores, events, book


def num(v: str) -> float | None:
    return float(v) if v not in ("", "na") else None


def mean(values) -> float | None:
    values = [x for x in (num(v) if isinstance(v, str) else v for v in values) if x is not None]
    return statistics.mean(values) if values else None


def show(x, fmt=".1f") -> str:
    return "-" if x is None else format(x, fmt)


def bar(v: str) -> str:
    return "-" if v == "na" else "▮" * int(v) + "▯" * (5 - int(v))


def rank(e: dict) -> tuple:
    return (-int(e["severity"]), LIKELIHOOD.index(e["likelihood"]), 0 if e["persists"] == "yes" else 1, BASIS.index(e["basis"]))


def cell(text: str) -> str:
    return text.replace("|", "/").replace("\n", " ")


def one(folder: Path) -> None:
    scores, events, book = load(folder)
    problems = sorted((e for e in events if e["kind"] in PROBLEMS), key=rank)
    good = [e for e in events if e["kind"] in GOOD]

    given = [r[m] for r in scores for m in MARKS if r[m] != "na"]
    high = sum(v in ("4", "5") for v in given) / len(given)
    held = [int(r["attention"]) for r in scores if r["attention"] != "na"]
    never_falls = len(held) > 8 and min(held) >= 4
    if high > 0.8 or never_falls:
        print(f"> Look again before using these tables. {high:.0%} of the marks are 4 or 5"
              + (", and attention never falls under 4" if never_falls else "")
              + ". A real sitting is rarely this even. Check each high mark against the behaviour written in the "
                "transcript and the anchors in references/attributes.md. If the marks stand, say so in the report.\n")
    if not problems:
        print("> No problem was recorded. A reading with none is more likely a reader who was too kind than a book "
              "with no fault. Read the transcript again for stumbles, questions, and wandering eyes.\n")

    read_s = sum(int(r["read_seconds"] or 0) for r in scores)
    talk_s = sum(int(r["talk_seconds"]) for r in scores)
    print("### The sitting in numbers\n")
    print("| Section | Stops | Words | Reading aloud | Talk and looking | In all |")
    print("|---|---|---|---|---|---|")
    sections = list(dict.fromkeys(r["section"] for r in scores))
    for s in sections:
        rows = [r for r in scores if r["section"] == s]
        rs, ts = sum(int(r["read_seconds"] or 0) for r in rows), sum(int(r["talk_seconds"]) for r in rows)
        print(f"| {s} | {len(rows)} | {sum(int(r['words'] or 0) for r in rows)} | {clock(rs)} | {clock(ts)} | {clock(rs + ts)} |")
    print(f"| **All** | {len(scores)} | {sum(int(r['words'] or 0) for r in scores)} | {clock(read_s)} | {clock(talk_s)} | {clock(read_s + talk_s)} |")

    print("\n### Stop by stop\n")
    print("| Stop | Pages | Unit | Clock | Hold | " + " | ".join(m.capitalize() for m in MARKS) + " | Mood |")
    print("|---|---|---|---|---|" + "---|" * (len(MARKS) + 1))
    t = 0
    for r in scores:
        t += int(r["read_seconds"] or 0) + int(r["talk_seconds"])
        print(f"| {r['stop']} | {r['pages']} | {r['unit']} | {clock(t)} | {bar(r['attention'])} | "
              + " | ".join(r[m] for m in MARKS) + f" | {cell(r['mood'])} |")

    print("\n### The marks\n")
    print("| Mark | Mean | Lowest | Stops at 2 or under |")
    print("|---|---|---|---|")
    for m in MARKS:
        vals = [(int(r[m]), r["stop"]) for r in scores if r[m] != "na"]
        if not vals:
            print(f"| {m} | - | - | not marked |")
            continue
        low = min(v for v, _ in vals)
        print(f"| {m} | {statistics.mean(v for v, _ in vals):.1f} | {low} | "
              + (", ".join(s for v, s in vals if v <= 2) or "none") + " |")

    if len(sections) > 1:
        print("\n### By section\n")
        print("| Section | Stops | " + " | ".join(m.capitalize() for m in MARKS) + " |")
        print("|---|---|" + "---|" * len(MARKS))
        for s in sections:
            rows = [r for r in scores if r["section"] == s]
            print(f"| {s} | {len(rows)} | " + " | ".join(show(mean(r[m] for r in rows)) for m in MARKS) + " |")

    print("\n### Low points\n")
    lows = [r for r in scores if any(r[m] in ("1", "2") for m in MARKS)]
    print("| Stop | Pages | Marks at 2 or under | What was seen |")
    print("|---|---|---|---|")
    for r in lows:
        print(f"| {r['stop']} | {r['pages']} | " + ", ".join(f"{m} {r[m]}" for m in MARKS if r[m] in ("1", "2")) + f" | {cell(r['note'])} |")
    if not lows:
        print("| - | - | none | |")
    runs, run = [], []
    for r in scores:
        if r["attention"] != "na" and int(r["attention"]) <= 3:
            run.append(r)
        else:
            if len(run) >= 2:
                runs.append(run)
            run = []
    if len(run) >= 2:
        runs.append(run)
    for run in runs:
        print(f"\nA sag: attention is 3 or under for {len(run)} stops in a row, stops {run[0]['stop']} to {run[-1]['stop']} "
              f"(pages {run[0]['pages'].split('-')[0]} to {run[-1]['pages'].split('-')[-1]}).")
    if not runs:
        print("\nNo sag: attention is never 3 or under for two stops in a row.")

    print("\n### The peak and the end\n")
    # the reader may rename the body's stops into the parts they felt the book had, so the body is what is left
    body = [r for r in scores if r["section"] not in ("cover", "front", "back")] or scores

    def listener(r):
        return mean(r[m] for m in LISTENER_MARKS)

    peak = max(body, key=lambda r: (num(r["feels"]) or 0, listener(r) or 0))
    end = body[-1]
    print("People remember a sitting mostly by its strongest moment and by how it ended.\n")
    print("| | Stop | Pages | Feels | Listener's three marks, mean | Mood |")
    print("|---|---|---|---|---|---|")
    print(f"| The peak | {peak['stop']} | {peak['pages']} | {peak['feels']} | {show(listener(peak))} | {cell(peak['mood'])} |")
    print(f"| The last stop of the body | {end['stop']} | {end['pages']} | {end['feels']} | {show(listener(end))} | {cell(end['mood'])} |")
    print(f"| All of the body | | | {show(mean(r['feels'] for r in body))} | {show(mean(listener(r) for r in body))} | |")

    print("\n### Problems, ranked\n")
    print("| # | Stop | Page | Who | Kind | Severity | How many readings | Comes back | Rests on | What happened | Evidence | Fix |")
    print("|---|---|---|---|---|---|---|---|---|---|---|---|")
    for i, e in enumerate(problems, 1):
        print(f"| {i} | {e['stop']} | {e['page']} | {e['who']} | {e['kind']} | {e['severity']} | {e['likelihood']} | {e['persists']} | "
              f"{e['basis']} | {cell(e['what'])} | {cell(e['evidence'])} | {cell(e['fix'])} |")
    if not problems:
        print("| - | | | | none | | | | | | | |")
    kinds = Counter(e["kind"] for e in problems)
    sev = Counter(e["severity"] for e in problems)
    print(f"\nProblems: {len(problems)}. " + (", ".join(f"{n} {k}" for k, n in kinds.most_common()) or "None") + ".")
    print("By severity: " + ", ".join(f"{sev.get(str(s), 0)} at {s}" for s in (4, 3, 2, 1)) + ".")
    weak = sum(e["basis"] == "guess" for e in problems)
    if weak:
        print(f"Resting on a guess: {weak}. A guess ranks last among problems of the same severity and likelihood.")

    print("\n### Good moments\n")
    print("| Stop | Page | Who | Kind | What happened | Evidence | Rests on |")
    print("|---|---|---|---|---|---|---|")
    for e in good:
        print(f"| {e['stop']} | {e['page']} | {e['who']} | {e['kind']} | {cell(e['what'])} | {cell(e['evidence'])} | {e['basis']} |")
    if not good:
        print("| - | | | none | | | |")
    print(f"\nGood moments: {len(good)}. " + (", ".join(f"{n} {k}" for k, n in Counter(e['kind'] for e in good).most_common()) or "None") + ".")

    print("\n### The whole book\n")
    print("| Mark | | Value | What it rests on |")
    print("|---|---|---|---|")
    for r in book:
        if r["attribute"] in BOOK_MARKS:
            print(f"| {r['attribute']} | {bar(r['mark'])} | {r['mark']} | {cell(r['note'])} |")


def panel(folders: list[Path]) -> None:
    data = [load(f) for f in folders]
    ids = [[r["stop"] for r in scores] for scores, _, _ in data]
    if any(x != ids[0] for x in ids):
        sys.exit("The readings do not have the same stops. A panel compares readings made from the same pack.")
    n = len(folders)
    print(f"### The panel: {n} readings of the same book\n")
    for i, f in enumerate(folders, 1):
        print(f"- Reading {i}: `{f}`")
    print("\nEach cell is the mean of the readings, with the lowest and highest in brackets where they differ.\n")
    print("| Stop | Pages | " + " | ".join(m.capitalize() for m in MARKS) + " |")
    print("|---|---|" + "---|" * len(MARKS))
    for k, r0 in enumerate(data[0][0]):
        cells = []
        for m in MARKS:
            vals = [int(scores[k][m]) for scores, _, _ in data if scores[k][m] != "na"]
            if not vals:
                cells.append("-")
            elif min(vals) == max(vals):
                cells.append(str(vals[0]))
            else:
                cells.append(f"{statistics.mean(vals):.1f} ({min(vals)}-{max(vals)})")
        print(f"| {r0['stop']} | {r0['pages']} | " + " | ".join(cells) + " |")

    print("\n| Mark | " + " | ".join(f"Reading {i}" for i in range(1, n + 1)) + " | Widest gap at one stop |")
    print("|---|" + "---|" * (n + 1))
    for m in MARKS:
        gaps = []
        for k in range(len(ids[0])):
            vals = [int(scores[k][m]) for scores, _, _ in data if scores[k][m] != "na"]
            if len(vals) > 1:
                gaps.append((max(vals) - min(vals), ids[0][k]))
        gap = max(gaps, default=(0, "-"))
        print(f"| {m} | " + " | ".join(show(mean(r[m] for r in scores)) for scores, _, _ in data)
              + f" | {gap[0]} at stop {gap[1]} |")

    found = defaultdict(list)
    for i, (_, events, _) in enumerate(data, 1):
        for e in events:
            if e["kind"] in PROBLEMS:
                found[(int(e["stop"]) if e["stop"].isdigit() else e["stop"], e["kind"])].append((i, e))
    shared = {k: v for k, v in found.items() if len({i for i, _ in v}) > 1}
    alone = {k: v for k, v in found.items() if k not in shared}

    def table(group):
        print("| Stop | Kind | Readings | Highest severity | What each reading saw |")
        print("|---|---|---|---|---|")
        for (stop, kind), hits in sorted(group.items(), key=lambda kv: (-len({i for i, _ in kv[1]}), -max(int(e["severity"]) for _, e in kv[1]), str(kv[0][0]))):
            who = sorted({i for i, _ in hits})
            print(f"| {stop} | {kind} | {', '.join(map(str, who))} of {n} | {max(int(e['severity']) for _, e in hits)} | "
                  + " / ".join(f"{i}: {cell(e['what'])}" for i, e in hits) + " |")
        if not group:
            print("| - | none | | | |")

    print("\n### Problems that more than one reading found\n")
    print("The same kind of problem at the same stop. These are the findings to trust first.\n")
    table(shared)
    print("\n### Problems that one reading found\n")
    print("One reader finds only part of what is there, so these are not wrong for being alone. Check each against the page.\n")
    table(alone)
    print(f"\nDifferent problems in all: {len(found)}. Found by more than one reading: {len(shared)}. Found by one: {len(alone)}.")
    print("\n### The whole book, by reading\n")
    print("| Mark | " + " | ".join(f"Reading {i}" for i in range(1, n + 1)) + " |")
    print("|---|" + "---|" * n)
    for m in BOOK_MARKS:
        print(f"| {m} | " + " | ".join(next(r["mark"] for r in book if r["attribute"] == m) for _, _, book in data) + " |")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("reading", nargs="+", help="a folder that holds scores.csv, events.csv, and book.csv")
    a = ap.parse_args()
    folders = [Path(f) for f in a.reading]
    if len(folders) == 1:
        one(folders[0])
    else:
        panel(folders)


if __name__ == "__main__":
    main()
