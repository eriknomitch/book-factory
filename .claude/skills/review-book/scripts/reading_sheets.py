#!/usr/bin/env python3
"""Stack a book's spread previews into a few tall sheets, in page order, for reading the book through.

    python3 .claude/skills/review-book/scripts/reading_sheets.py BOOK OUT_DIR [--per 3] [--width 1280]

Build the book first: the previews are written by the build. Then open the sheets one after another
and read every spread in order. A single spread at full size is books/BOOK/previews/spread-NN.jpg.
"""
import sys
from pathlib import Path

from PIL import Image

from _common import REPO


def main() -> None:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(args) < 2:
        sys.exit(__doc__)
    opt = {sys.argv[i]: int(sys.argv[i + 1]) for i in range(len(sys.argv) - 1) if sys.argv[i] in ("--per", "--width")}
    per, width = opt.get("--per", 3), opt.get("--width", 1280)
    files = sorted((REPO / "books" / args[0] / "previews").glob("spread-*.jpg"))
    if not files:
        sys.exit(f"No spread previews in books/{args[0]}/previews. Run: python3 -m factory.build {args[0]}")
    out = Path(args[1])
    out.mkdir(parents=True, exist_ok=True)
    for k in range(0, len(files), per):
        ims = [Image.open(f).convert("RGB") for f in files[k:k + per]]
        w, h = ims[0].size
        sheet = Image.new("RGB", (w, h * len(ims) + 6 * (len(ims) - 1)), "#555555")
        for i, im in enumerate(ims):
            sheet.paste(im, (0, i * (h + 6)))
        sheet = sheet.resize((width, round(sheet.height * width / w)), Image.LANCZOS)
        dest = out / f"read-{k // per + 1:02}.jpg"
        sheet.save(dest, quality=85)
        print(f"{dest}  spreads {k + 1} to {k + len(ims)}")


if __name__ == "__main__":
    main()
