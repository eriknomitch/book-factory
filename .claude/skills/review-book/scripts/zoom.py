#!/usr/bin/env python3
"""Cut a region out of a master image at full size, with inch rulers, to look closely or to place a label.

    python3 .claude/skills/review-book/scripts/zoom.py BOOK IMAGE X0 Y0 X1 Y1 OUT.jpg

IMAGE is a path inside the book's folder, such as the `art` of a page. X0 Y0 X1 Y1 are in inches
from the top-left of the trimmed page, the same measure a label's x and y use. Use it to count
things, to check hands and faces, and to find where a word can sit.
"""
import math
import sys

from PIL import Image, ImageDraw

from _common import REPO, load_book


def main() -> None:
    if len(sys.argv) != 8:
        sys.exit(__doc__)
    book = load_book(sys.argv[1])
    x0, y0, x1, y1 = (float(v) for v in sys.argv[3:7])
    im = Image.open(REPO / "books" / book.name / sys.argv[2]).convert("RGB")
    ppi = im.width / (book.trim[0] + 0.25)       # a master covers the trim plus 0.125 in of bleed on every edge
    px = lambda inch: round((inch + 0.125) * ppi)
    crop = im.crop((px(x0), px(y0), px(x1), px(y1)))
    scale = min(1.0, 1600 / max(crop.size))
    crop = crop.resize((round(crop.width * scale), round(crop.height * scale)), Image.LANCZOS)
    step = 0.1 if (x1 - x0) <= 3 else 0.5
    d = ImageDraw.Draw(crop)
    x = math.ceil(x0 / step) * step
    while x < x1:
        at = (x - x0) * ppi * scale
        d.line((at, 0, at, 18), fill="black", width=2)
        d.text((at + 3, 20), f"{x:.1f}", fill="black")
        x += step
    y = math.ceil(y0 / step) * step
    while y < y1:
        at = (y - y0) * ppi * scale
        d.line((0, at, 18, at), fill="black", width=2)
        d.text((22, at - 6), f"{y:.1f}", fill="black")
        y += step
    crop.save(sys.argv[7], quality=90)
    print(f"{sys.argv[7]}  {crop.width} x {crop.height} px, rulers in inches from the top-left of the trimmed page")


if __name__ == "__main__":
    main()
