"""Letter puzzles: small puzzles whose answer is one letter (ADR 0038).

A puzzle is written as data, and its kind says how the answer follows from the data. `solve` works the
answer out again from the data alone, so the build can check that each puzzle has exactly one answer
and that it is the letter the book says. `wording` and `show` turn the same data into what is printed,
so the page cannot say one thing while the check tests another.

Kinds:
    gap      row: "L M _ O P"            a run of the alphabet with one letter missing
    odd      row: "C C C O C C"          one letter is not like the others
    once     row: "B L S B K S K"        every letter is there twice, except one
    common   words: [CAT, MAP, HAND]     the one letter that is in every word
    in-out   in: [RAIN], out: [PAIN]     the one letter that is in every `in` word and in no `out` word
    count    dots: [5, 2] or sum: [10, 10]   a number, read as a letter with A = 1 ... Z = 26
    swap     from: LOG, to: DOG, clue    one letter is changed; the answer is the new letter
    add      from: RAIN, to: TRAIN, clue one letter is added; the answer is that letter
    first    word: FISH, clue            the first letter of the thing the clue describes
    sound    word: sea, clue             the letter whose name sounds like the word

`first` and `sound` rest on a clue in words. The script checks the letter against the word, and a person
checks that the clue can mean nothing else.
"""
from __future__ import annotations

import html
import string

ALPHABET = string.ascii_uppercase
# How a letter's name sounds, as a word a child knows. Only letters with such a word are listed.
SOUNDS = {
    "B": {"bee", "be"}, "C": {"sea", "see"}, "I": {"eye"}, "O": {"oh"}, "P": {"pea"},
    "R": {"are", "arr"}, "T": {"tea"}, "U": {"you"}, "Y": {"why"},
}
DEFAULT_TEXT = {
    "gap": "Which letter is missing?",
    "odd": "One letter is not like the others. Which one?",
    "once": "Every letter here has a twin, except one. Which one?",
    "common": "Which letter is in every one of these words?",
    "swap": "Change one letter to make {clue}.",
    "add": "Add one letter to make {clue}.",
    "first": "{clue} What letter do I start with?",
    "sound": "{clue}",
}


def _letters(row: str) -> list[str]:
    return [c for c in str(row).upper().split()]


def solve(q: dict) -> set[str]:
    """Every letter that answers the puzzle, worked out from its data. A good puzzle gives exactly one."""
    kind = q["kind"]
    if kind == "gap":
        row = _letters(q["row"])
        if row.count("_") != 1 or len(row) < 3:
            return set()
        i = row.index("_")
        start = ALPHABET.find(row[0] if i else row[1]) - (0 if i else 1)
        if start < 0 or start + len(row) > 26:
            return set()
        run = list(ALPHABET[start:start + len(row)])
        return {run[i]} if all(a == b or a == "_" for a, b in zip(row, run)) else set()
    if kind == "odd":
        row = _letters(q["row"])
        return {c for c in set(row) if row.count(c) == 1} if len(set(row)) == 2 else set()
    if kind == "once":
        row = _letters(q["row"])
        return {c for c in set(row) if row.count(c) == 1} if all(row.count(c) <= 2 for c in row) else set()
    if kind == "common":
        return set.intersection(*(set(w.upper()) for w in q["words"]))
    if kind == "in-out":
        inside = set.intersection(*(set(w.upper()) for w in q["in"]))
        return inside - set("".join(q["out"]).upper())
    if kind == "count":
        n = sum(q.get("dots") or q.get("sum") or [])
        return {ALPHABET[n - 1]} if 1 <= n <= 26 else set()
    if kind == "swap":
        a, b = q["from"].upper(), q["to"].upper()
        diff = [i for i in range(len(a)) if a[i] != b[i]] if len(a) == len(b) else []
        return {b[diff[0]]} if len(diff) == 1 else set()
    if kind == "add":
        a, b = q["from"].upper(), q["to"].upper()
        return {b[i] for i in range(len(b)) if b[:i] + b[i + 1:] == a} if len(b) == len(a) + 1 else set()
    if kind == "first":
        return {q["word"].upper()[0]}
    if kind == "sound":
        return {l for l, words in SOUNDS.items() if q["word"].lower() in words}
    raise ValueError(f"unknown puzzle kind: {kind}")


def wording(q: dict) -> str:
    """The words of a puzzle. `text` in the data wins; otherwise the kind's own words, with the clue."""
    if q.get("text"):
        return " ".join(str(q["text"]).split())
    kind = q["kind"]
    if kind == "in-out":
        return (" ".join(f"I am in {w.upper()}." for w in q["in"]) + " "
                + " ".join(f"I am not in {w.upper()}." for w in q["out"]) + " Which letter am I?")
    if kind == "count":
        if q.get("dots"):
            return "Count the flashes of the lamp. Then use the lamp code."
        return "Add the numbers. Then use the lamp code."
    return DEFAULT_TEXT[kind].format(clue=" ".join(str(q.get("clue", "")).split()))


def show(q: dict) -> dict | None:
    """What a puzzle sets large under its words: letters, words, a sum, or dots to count. None for words alone."""
    kind = q["kind"]
    if kind in ("gap", "odd", "once"):
        return {"letters": _letters(q["row"])}
    if kind == "common":
        return {"words": [w.upper() for w in q["words"]]}
    if kind == "count":
        if q.get("dots"):
            return {"dots": [int(n) for n in q["dots"]]}
        return {"words": [" + ".join(str(n) for n in q["sum"])]}
    if kind == "swap":
        a, b = q["from"].upper(), q["to"].upper()
        i = next((i for i in range(min(len(a), len(b))) if a[i] != b[i]), 0)
        return {"words": [a, "→", b[:i] + "_" + b[i + 1:]]}
    if kind == "add":
        a, b = q["from"].upper(), q["to"].upper()
        i = next((i for i in range(len(b)) if b[:i] + b[i + 1:] == a), 0)
        return {"words": [a, "→", b[:i] + "_" + b[i + 1:]]}
    return None


def show_html(s: dict | None) -> str:
    if not s:
        return ""
    if "dots" in s:
        return "".join('<span class="dots">' + '<span class="dot"></span>' * n + "</span>" for n in s["dots"])
    items = s.get("letters") or s["words"]
    cls = "ltr" if "letters" in s else "wrd"
    return "".join(
        '<span class="gap"></span>' if i == "_" else f'<span class="{cls}">{blanks(html.escape(i))}</span>'
        for i in items)


def blanks(escaped: str) -> str:
    """An underscore inside a word becomes a short rule to write on."""
    return escaped.replace("_", '<span class="gap in"></span>')
