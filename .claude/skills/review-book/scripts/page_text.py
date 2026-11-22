#!/usr/bin/env python3
"""Print everything a book says, page by page and in page order, with its alt text.

    python3 .claude/skills/review-book/scripts/page_text.py BOOK [--markdown]

Use it to read the words aloud in order, to count them, and to fill the review's data file.
--markdown prints one table row per page instead of the plain listing.
"""
import re
import sys

from _common import get, load_book


def main() -> None:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        sys.exit(__doc__)
    book, md = load_book(args[0]), "--markdown" in sys.argv
    words = 0
    kinds: dict[str, int] = {}
    if md:
        print("| Page | Source | Headline | Caption | Words on the picture | Alt text |")
        print("|---|---|---|---|---|---|")
    for p in book.pages:
        kinds[p.kind] = kinds.get(p.kind, 0) + 1
        head = " / ".join(p.headline)
        lead = get(p, "caption_lead", "")
        cap = (lead + " " if lead and p.caption else "") + " / ".join(p.caption)
        labels = ", ".join(l["text"] for l in get(p, "labels", []))
        cells = ", ".join(f'{c["number"]} {c["name"]}' for c in get(p, "cells", []))
        text = " ".join([head, cap, " ".join(p.body), " ".join(p.small), p.write_in or "", labels, cells])
        words += len(re.findall(r"[\w'’]+", text.replace("*", "")))
        if md:
            print(f"| {p.number} | `{p.source}` | {head} | {cap} | {labels or cells} | {p.alt} |")
            continue
        side = "left" if p.side == "verso" else "right"
        print(f"p{p.number} ({side}, {p.kind}) {p.source}")
        for label, value in (("headline", head), ("caption", cap), ("on the picture", labels), ("cells", cells),
                             ("write-in", p.write_in or ""), ("alt", p.alt)):
            if value:
                print(f"    {label}: {value}")
        for para in p.body:
            print(f"    body: {para}")
        for line in p.small:
            print(f"    small: {line}")
    back = (book.cfg.get("cover") or {}).get("back") or {}
    if back and not md:
        print("cover, back")
        print("    headline: " + " / ".join(back.get("headline", [])))
        for para in back.get("body", []):
            print("    body: " + " ".join(str(para).split()))
        for line in back.get("small", []):
            print(f"    small: {line}")
    print()
    print(f"{len(book.pages)} pages: " + ", ".join(f"{n} {k}" for k, n in sorted(kinds.items())))
    print(f"{words} words inside the book, not counting the cover")


if __name__ == "__main__":
    main()
