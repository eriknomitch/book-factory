#!/usr/bin/env python3
"""Render a few pages of a book in seconds, side by side, without running the whole build.

    python3 .claude/skills/review-book/scripts/quick_pages.py BOOK OUT.jpg SOURCE [SOURCE ...] [--dpi 100] [--ruler]

SOURCE is any part of a page's source, as page_text.py prints it: a unit's folder name, a unit and
its part joined by a colon, or a matter page's name. Use it while moving words set on a picture, or trying a line of text, where a full build
for every try would take a minute each.

At --dpi 100, one inch of the page is 100 pixels, so a position read off the image in pixels is
the position in inches times 100. --ruler draws inch marks along the top and left edges.
The pages are cropped to the trim, as the book's previews are.
"""
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw

from _common import load_book


def main() -> None:
    argv = sys.argv[1:]
    dpi = int(argv[argv.index("--dpi") + 1]) if "--dpi" in argv else 100
    args = [a for i, a in enumerate(argv) if not a.startswith("--") and (i == 0 or argv[i - 1] != "--dpi")]
    if len(args) < 3:
        sys.exit(__doc__)
    from factory import build
    book, out, want = load_book(args[0]), Path(args[1]), args[2:]
    tmp = Path(tempfile.mkdtemp(prefix="quick-pages-"))
    try:
        pages = [p for p in book.pages if any(w in p.source for w in want)]
        if not pages:
            sys.exit("No page matches. Sources are: " + ", ".join(p.source for p in book.pages))
        for p in pages:
            if p.kind == "chart" and hasattr(build, "chart_art"):
                p.art = build.chart_art(book, p, tmp)
        book.pages = pages
        build.padded_pages = lambda b: list(b.pages)   # no blank page added to a short selection
        name = book.cfg["printers"][0]
        prof = build.PROFILES[name]
        pdf = build.build_pdf(book, name, tmp)
        subprocess.run(["pdftoppm", "-r", str(dpi), "-png", str(pdf), str(tmp / "p")], check=True)
        tw, th = book.trim
        b = round(prof["bleed"] * dpi)
        inside = b if "inside" in prof["bleed_edges"] else 0
        w, h = round(tw * dpi), round(th * dpi)
        crops = []
        for p, f in zip(pages, sorted(tmp.glob("p-*.png"))):
            left = inside if p.number % 2 else b      # the bind edge is on the left of a right-hand page
            im = Image.open(f).convert("RGB").crop((left, b, left + w, b + h))
            if "--ruler" in argv:
                d = ImageDraw.Draw(im)
                for i in range(1, int(max(tw, th)) + 1):
                    d.line((i * dpi, 0, i * dpi, 14), fill="black", width=2)
                    d.text((i * dpi + 3, 2), str(i), fill="black")
                    d.line((0, i * dpi, 14, i * dpi), fill="black", width=2)
                    d.text((16, i * dpi - 6), str(i), fill="black")
            crops.append(im)
        sheet = Image.new("RGB", (w * len(crops) + 4 * (len(crops) - 1), h), "#888888")
        for i, im in enumerate(crops):
            sheet.paste(im, (i * (w + 4), 0))
        out.parent.mkdir(parents=True, exist_ok=True)
        sheet.save(out, quality=88)
        print(f"{out}  " + ", ".join(f"p{p.number} {p.source}" for p in pages))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    main()
