#!/usr/bin/env python3
"""Find pairs of letters in a book's printed text that the typeface pulls too close together.

    python3 .claude/skills/review-book/scripts/kerning_scan.py BOOK

A typeface's kerning table can pull a letter into its neighbour until a narrow letter or a word
space all but disappears. This lists every pair in the book's text whose kerning is large, with the
widths of the two glyphs. A pair is a fault when the kerning is most of the narrower glyph's width:
look at each on the page. The fix is the page's `kern: false` (see the runbook).
"""
import sys

from fontTools.ttLib import TTFont

from _common import REPO, load_book, printed_strings


def kerning(path):
    font = TTFont(path)
    cmap, hmtx = font.getBestCmap(), font["hmtx"]
    lookups = font["GPOS"].table.LookupList.Lookup if "GPOS" in font else []

    def pair(left: str, right: str) -> int:
        total = 0
        for lookup in lookups:
            for st in lookup.SubTable:
                if st.LookupType == 9:
                    st = st.ExtSubTable
                if st.LookupType != 2 or left not in st.Coverage.glyphs:
                    continue
                if st.Format == 1:
                    for rec in st.PairSet[st.Coverage.glyphs.index(left)].PairValueRecord:
                        if rec.SecondGlyph == right and rec.Value1:
                            total += rec.Value1.XAdvance or 0
                else:
                    c1 = st.ClassDef1.classDefs.get(left, 0)
                    c2 = st.ClassDef2.classDefs.get(right, 0)
                    value = st.Class1Record[c1].Class2Record[c2].Value1
                    if value:
                        total += value.XAdvance or 0
        return total

    return cmap, hmtx, pair


def main() -> None:
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    book = load_book(sys.argv[1])
    fdir = REPO / "books" / book.name / "fonts"
    fonts = {"bold": kerning(fdir / book.cfg["font"]["bold"]), "regular": kerning(fdir / book.cfg["font"]["regular"])}
    seen, faults, missing = set(), 0, set()
    strings = printed_strings(book)
    for weight, where, text in strings:
        cmap, hmtx, pair = fonts[weight]
        for a, b in zip(text, text[1:]):
            ga, gb = cmap.get(ord(a)), cmap.get(ord(b))
            for ch, g in ((a, ga), (b, gb)):
                if g is None and not ch.isspace() and (weight, ch) not in missing:
                    missing.add((weight, ch))
                    print(f"NO GLYPH  {weight}: {ch!r} (U+{ord(ch):04X}) in {where}: {text}")
            if ga is None or gb is None or (weight, a, b) in seen or where.endswith("(kerning off)"):
                continue
            k = pair(ga, gb)
            narrow = min(hmtx[ga][0], hmtx[gb][0])
            if k <= -80 or (k < 0 and -k > 0.35 * narrow):
                seen.add((weight, a, b))
                share = -k / narrow if narrow else 0
                flag = "FAULT?" if share >= 0.5 else "look  "
                faults += share >= 0.5
                print(f"{flag}  {weight:7s} {a + b!r:6s} kerning {k:5d}, glyph widths {hmtx[ga][0]} and {hmtx[gb][0]}, "
                      f"{share:.0%} of the narrower.  {where}: {text}")
    print(f"\n{len(strings)} strings checked. {faults} pair(s) lose half or more of the narrower glyph: look at those first.")


if __name__ == "__main__":
    main()
