#!/usr/bin/env python3
"""List the places in a book's words that a voice or an ear may trip on, as Markdown.

    python3 .claude/skills/read-aloud/scripts/sound_check.py BOOK [--long 15]

It reads the printed words of every page, in order, and prints:

    Sentences     the longest, in words. A sentence is one breath or two.
    Line ends     printed lines that end on a small word, so that the break falls inside a phrase
    Mouthfuls     runs of words that start with the same sound, hissing runs, and an s that meets an s
    Counts        every line that names a number, a side, or a colour: the picture has to agree
    Voices        pages with speech: how many quotations, and whether each has a speaker
    Said twice    sentences and phrases that come back, which a listener can join in on
    Words         the long words, the names, and every word but the commonest, for judging against the listener's age

Everything it prints is a place to say aloud and to look at. None of it is a fault by itself:
a script cannot hear. --long sets how many words make a sentence worth listing (15 without it).
"""
import argparse
import re
from collections import Counter, defaultdict

from _common import load_book, printed, syllables, words

SMALL = {"a", "an", "the", "of", "to", "and", "or", "but", "in", "on", "at", "for", "with", "his", "her", "its",
         "their", "my", "your", "our", "is", "was", "as", "that", "who", "by", "from"}
NUMBERS = {"one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve",
           "twenty", "thirty", "forty", "fifty", "hundred", "first", "second", "third", "both", "pair", "pairs",
           "twice", "double", "half", "dozen"}
SIDES = {"left", "right", "top", "bottom", "above", "below", "under", "over", "behind", "between", "beside",
         "front", "back", "up", "down", "inside", "outside"}
COLOURS = {"red", "blue", "green", "yellow", "orange", "purple", "pink", "brown", "black", "white", "grey",
           "gray", "gold", "silver", "navy", "teal", "cream"}
HISS_START = re.compile(r"^(s|z|sh|ch|ce|ci)")
HISS_END = re.compile(r"(s|x|z|sh|ch|ce|se)$")
COMMON = set("""the a an and but or of to in on at for with from by as is was are were be been am do did does not no
yes he she it they we you i him her his its their our my your me us them this that these those there here then when
where what who how why so if up down out into over had has have will would can could said went got came come go get
one two all too very just now""".split())
QUOTE = re.compile(r"[“\"]([^”\"]+)[”\"]")
SAID = re.compile(r"\b(said|asked|called|cried|shouted|whispered|sang|says|asks|yelled|laughed|told|replied|answered)\b", re.I)


def onset(word: str) -> str:
    """The sound a word starts with, near enough: its consonants before the first vowel."""
    w = word.lower()
    for two, one in (("ph", "f"), ("kn", "n"), ("wr", "r"), ("wh", "w"), ("ce", "s"), ("ci", "s")):
        if w.startswith(two):
            return one
    m = re.match(r"[^aeiouy0-9]+", w)
    return (m.group(0)[:2] if m and m.group(0)[:2] in ("sh", "ch", "th") else m.group(0)[:1]) if m else ""


def sentences(text: str) -> list[str]:
    return [s.strip() for s in re.split(r"(?<=[.!?…])[”\"’']?\s+", text) if s.strip()]


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("book")
    ap.add_argument("--long", type=int, default=15)
    a = ap.parse_args()
    book = load_book(a.book)

    pages = []     # (page number, kind of page, [lines read aloud])
    blocks = []    # (page number, kind of page, text): a headline is a block of its own, and so is each paragraph
    for p in book.pages:
        if p.kind == "title":
            continue
        got = [(k, t) for k, t in printed(p, book.cfg) if k in ("big", "text")]
        if not got:
            continue
        pages.append((p.number, p.kind, [t for k, t in got]))
        big = " ".join(t for k, t in got if k == "big")
        if big:
            blocks.append((p.number, p.kind, big))
        if p.kind == "story":          # story text is one passage set over several lines
            blocks.append((p.number, p.kind, " ".join(t for k, t in got if k == "text")))
        else:
            blocks += [(p.number, p.kind, t) for k, t in got if k == "text"]

    print(f"# Sound check: {book.cfg['title']}\n")
    print("Places to say aloud and to look at. A script cannot hear: none of these is a fault by itself.\n")

    print(f"## Sentences of {a.long} words or more\n")
    rows = []
    for n, kind, text in blocks:
        for s in sentences(text):
            if len(words(s)) >= a.long:
                rows.append((len(words(s)), n, s))
    print("| Page | Words | Sentence |\n|---|---|---|")
    for count, n, s in sorted(rows, key=lambda r: -r[0]):
        print(f"| {n} | {count} | {s} |")
    if not rows:
        print("| - | - | none |")
    all_s = [len(words(s)) for n, kind, text in blocks for s in sentences(text)]
    story = [len(words(s)) for n, kind, text in blocks if kind in ("story", "lesson") for s in sentences(text)]
    if all_s:
        print(f"\n{len(all_s)} sentences in all, {sum(all_s) / len(all_s):.1f} words each on average, the longest {max(all_s)}.")
    if story:
        print(f"On the story and lesson pages: {len(story)} sentences, {sum(story) / len(story):.1f} words each, the longest {max(story)}.")

    print("\n## Lines that end on a small word\n")
    print("Only pages whose lines are set as written (story text and headlines). The break falls inside a phrase.\n")
    print("| Page | Line | Next line |\n|---|---|---|")
    found = False
    for p in book.pages:
        set_lines = [l.replace("*", "") for l in (list(p.headline) + list(getattr(p, "text", [])))]
        for i, line in enumerate(set_lines[:-1]):
            ws = words(line)
            if ws and ws[-1].lower() in SMALL and not re.search(r"[.!?,;:]$", line.strip()):
                print(f"| {p.number} | {line} | {set_lines[i + 1]} |")
                found = True
    if not found:
        print("| - | none | |")

    print("\n## Mouthfuls\n")
    print("| Page | Kind | Words |\n|---|---|---|")
    found = False
    for n, kind, lines in pages:
        for line in lines:
            ws = words(line)
            run = [ws[0]] if ws else []
            for prev, w in zip(ws, ws[1:]):
                if onset(w) and onset(w) == onset(prev):
                    run.append(w)
                else:
                    if len(run) >= 3:
                        print(f"| {n} | same first sound | {' '.join(run)} |")
                        found = True
                    run = [w]
            if len(run) >= 3:
                print(f"| {n} | same first sound | {' '.join(run)} |")
                found = True
            i = 0
            while i < len(ws) - 2:
                four = ws[i:i + 4]
                if sum(bool(HISS_START.match(w.lower())) for w in four) >= 3 and len({w.lower() for w in four}) > 2:
                    print(f"| {n} | hissing run | {' '.join(four)} |")
                    found = True
                    i += 4
                else:
                    i += 1
            for prev, w in re.findall(r"([A-Za-z’']+) (?=([A-Za-z’']+))", line):   # only pairs with nothing but a space between
                if HISS_END.search(prev.lower()) and HISS_START.match(w.lower()) and len(prev) > 2:
                    print(f"| {n} | an s meets an s | {prev} {w} |")
                    found = True
    if not found:
        print("| - | none | |")

    print("\n## Counts, sides, and colours the picture has to agree with\n")
    print("Look at the picture for each. Count what the line counts.\n")
    print("| Page | Names | Line |\n|---|---|---|")
    for n, kind, lines in pages:
        for line in lines:
            ws = {w.lower() for w in words(line)}
            hits = sorted((ws & NUMBERS) | {w for w in ws if w.isdigit()}) + sorted(ws & SIDES) + sorted(ws & COLOURS)
            if hits:
                print(f"| {n} | {', '.join(hits)} | {line} |")

    print("\n## Voices\n")
    print("| Page | Quotations | With a speaker named | Lines |\n|---|---|---|---|")
    found = False
    for n, kind, lines in pages:
        text = " ".join(lines)
        quotes = QUOTE.findall(text)
        if quotes:
            tagged = len(SAID.findall(QUOTE.sub("", text)))
            print(f"| {n} | {len(quotes)} | {min(tagged, len(quotes))} | {text} |")
            found = True
    if not found:
        print("| - | none | | |")

    print("\n## Said more than once\n")
    seen = defaultdict(list)
    for n, kind, text in blocks:
        if kind not in ("story", "lesson"):
            continue
        for s in sentences(text):
            seen[re.sub(r"[^a-z ]", "", s.lower()).strip()].append(n)
    grams = defaultdict(set)
    for n, kind, lines in pages:
        if kind not in ("story", "lesson"):
            continue
        ws = [w.lower() for w in words(" ".join(lines))]
        for i in range(len(ws) - 2):
            grams[" ".join(ws[i:i + 3])].add(n)
    print("| What | Pages |\n|---|---|")
    repeated = {k: v for k, v in seen.items() if len(v) > 1 and k}
    for k, v in repeated.items():
        print(f"| sentence: {k} | {', '.join(map(str, v))} |")
    for k, v in sorted(grams.items(), key=lambda kv: -len(kv[1])):
        if len(v) > 1 and not any(k in s for s in repeated) and not all(w in SMALL for w in k.split()):
            print(f"| phrase: {k} | {', '.join(map(str, sorted(v)))} |")
    if not repeated and not any(len(v) > 1 for v in grams.values()):
        print("| none | |")

    print("\n## Words\n")
    count, where = Counter(), {}
    for n, kind, lines in pages:
        for w in words(" ".join(lines)):
            key = w.lower()
            count[key] += 1
            where.setdefault(key, n)
    total = sum(count.values())
    print(f"{total} words read aloud, {len(count)} different. The listener has to know, or be told, each of these.\n")
    long_words = sorted((w for w in count if syllables(w) >= 3), key=lambda w: (-syllables(w), w))
    print("Three syllables or more (the count is a rough one):\n")
    print(", ".join(f"{w} (p{where[w]})" for w in long_words) or "none")
    names = sorted({m.replace("’s", "") for n, kind, text in blocks
                    for m in re.findall(r"(?<![.!?…:“”\"] )(?<![“\"(])(?<!^)\b[A-Z][\w’-]+", text)} - {"I"})
    print("\nNames and other capitalised words inside a sentence (each has to be said the same way every time):\n")
    print(", ".join(names) or "none")
    rest = sorted(w for w in count if w not in COMMON and not w.isdigit())
    print(f"\nEvery word but the commonest ({len(rest)}). A number after a word is how often it comes:\n")
    print(", ".join(w + (f" {count[w]}" if count[w] > 1 else "") for w in rest) or "none")


if __name__ == "__main__":
    main()
