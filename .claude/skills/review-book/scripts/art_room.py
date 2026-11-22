#!/usr/bin/env python3
"""Measure, for every page with a picture, where the picture begins and where the type ends.

    python3 .claude/skills/review-book/scripts/art_room.py BOOK [--markdown]

Use it before proposing anything that puts more type on a page: a longer caption, a second line,
a line on a page that has none. "Room" is the clear paper between the type and the picture.
The first painted row may be hair, a tree, or a sparkle: look at any page this flags.
"""
import sys

import numpy as np
from PIL import Image

from _common import load_book


def picture_top(path, paper_hex: str, trim_h: float) -> float:
    """Inches from the top of the trimmed page to the first row with paint on it."""
    paper = np.array([int(paper_hex.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4)])
    im = np.asarray(Image.open(path).convert("RGB").resize((540, 540))).astype(int)
    painted = (np.abs(im - paper).max(axis=2) > 28).mean(axis=1) > 0.006
    if not painted.any():
        return trim_h
    return float(np.argmax(painted)) / 540 * (trim_h + 0.25) - 0.125   # a master carries 0.125 in of bleed


def main() -> None:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        sys.exit(__doc__)
    from factory import checks
    book, md = load_book(args[0]), "--markdown" in sys.argv
    paper, trim_h = book.cfg["colors"]["paper"], book.trim[1]
    line = book.cfg["layout"].get("caption_pt", 0) * 1.25 / 72
    if md:
        print("| Page | Source | Type ends (in) | Picture begins (in) | Room (in) |")
        print("|---|---|---|---|---|")
    for p in book.pages:
        if not p.art or not p.art.exists() or p.kind not in ("lesson", "title", "text"):
            continue
        top, bottom = picture_top(p.art, paper, trim_h), checks.text_zone_bottom(book, p)
        room = top - bottom
        if md:
            print(f"| {p.number} | `{p.source}` | {bottom:.2f} | {top:.2f} | {room:.2f} |")
        else:
            note = "  TIGHT" if room < 0.1 else ""
            print(f"p{p.number:<3} {p.source:42s} type ends {bottom:4.2f}  picture begins {top:4.2f}  room {room:5.2f}{note}")
    if not md and line:
        print(f"\nOne more caption line needs about {line:.2f} in, plus a little air.")


if __name__ == "__main__":
    main()
