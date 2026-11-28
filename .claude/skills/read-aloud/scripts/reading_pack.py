#!/usr/bin/env python3
"""Make the pack a reader works from: the book as it is met, one stop at a time, and nothing else.

    python3 .claude/skills/read-aloud/scripts/reading_pack.py BOOK OUT_DIR [--wpm 120] [--dpi 150]
    python3 .claude/skills/read-aloud/scripts/reading_pack.py --pdf FILE.pdf OUT_DIR [--single] [--wpm 120] [--dpi 110]

A stop is what lies open in front of the reader at one time: the front cover, then page 1 alone,
then each pair of facing pages, then the back cover. Build the book first: the pack is cut from
the built PDFs, so it shows the pages as they print.

It writes to OUT_DIR:

    stops.md                    the order of the stops, with each one's files and reading time, and no words
    stops/00.jpg, 01.jpg, ...   one image per stop, as it lies open
    stops/00.md, 01.md, ...     the printed words of that stop, with a word count and a reading time
    pages/p001.jpg, ...         each page alone and larger, for leaning in
    scores.csv                  one row per stop, the marks left empty for the reader
    events.csv                  the header only: the reader adds a row for each thing that happens
    book.csv                    one row per mark for the whole book, left empty

The pack holds only what a reader sees. It leaves out the alt text, the picture briefs, the prompts,
and the manuscript, so that a reader who is given the pack alone meets the book cold. Each stop's
words are in a file of their own, so that a reader does not see the words of a page before turning to it.

--wpm is the pace of the reading in words a minute, taken from the persona. --pdf makes a pack from
any PDF, one page of the PDF per page of the book, for a book that is not in books/. --single makes
every page its own stop, for a book read on a screen.
"""
import argparse
import csv
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image

from _common import (BOOK_COLUMNS, BOOK_MARKS, EVENT_COLUMNS, REPO, SCORE_COLUMNS, clock, load_book, plain, printed,
                     title_lines, words)

GUTTER = 3          # pixels between two facing pages in a stop image
STOP_PAGE_PX = 1000  # width of one page in a stop image
PAGE_FLOOR = 7       # seconds: the least time a page with words takes to read aloud


def render(pdf: Path, dpi: int, tmp: Path) -> list[Path]:
    subprocess.run(["pdftoppm", "-r", str(dpi), "-png", str(pdf), str(tmp / "p")], check=True)
    return sorted(tmp.glob("p-*.png"))


def side_by_side(left: Image.Image | None, right: Image.Image | None) -> Image.Image:
    ims = [im for im in (left, right) if im is not None]
    scale = STOP_PAGE_PX / ims[0].width
    ims = [im.resize((STOP_PAGE_PX, round(im.height * scale)), Image.LANCZOS) for im in ims]
    if len(ims) == 1:
        return ims[0]
    sheet = Image.new("RGB", (2 * STOP_PAGE_PX + GUTTER, ims[0].height), "#b8b2a7")
    sheet.paste(ims[0], (0, 0))
    sheet.paste(ims[1], (STOP_PAGE_PX + GUTTER, 0))
    return sheet


def book_pages(book, dpi: int, tmp: Path) -> list[dict]:
    """Every page of a factory book: its number, its image cropped to the trim, and what it prints."""
    from factory import build
    name = book.cfg["printers"][0]
    pdf = REPO / "build" / book.name / f"{book.name}-interior-{name}.pdf"
    if not pdf.exists():
        sys.exit(f"No built interior at {pdf.relative_to(REPO)}. Run: python3 -m factory.build {book.name}")
    newest = max(f.stat().st_mtime for f in book.dir.rglob("*.yaml"))
    if pdf.stat().st_mtime < newest:
        print(f"Warning: a .yaml file of the book is newer than the built PDF. Build again before reading.", file=sys.stderr)
    prof = build.PROFILES[name]
    tw, th = book.trim
    b = round(prof["bleed"] * dpi)
    inside = b if "inside" in prof["bleed_edges"] else 0
    w, h = round(tw * dpi), round(th * dpi)
    first = next((i for i, p in enumerate(book.pages) if p.source.startswith(("lessons/", "story/"))), len(book.pages))
    last = max((i for i, p in enumerate(book.pages) if p.source.startswith(("lessons/", "story/"))), default=-1)
    out = []
    for i, f in enumerate(render(pdf, dpi, tmp)):
        left = inside if (i + 1) % 2 else b       # the bind edge is on the left of a right-hand page
        im = Image.open(f).convert("RGB").crop((left, b, left + w, b + h))
        if i < len(book.pages):
            p = book.pages[i]
            unit = p.source.split(":")[0].split("/", 1)[1]
            section = "front" if i < first else "back" if i > last else "body"
            out.append({"number": i + 1, "image": im, "lines": printed(p, book.cfg), "unit": unit, "section": section})
        else:                                     # the blank page a printer needs to make the count even
            out.append({"number": i + 1, "image": im, "lines": [], "unit": "(blank)", "section": "back"})
    return out


def book_covers(book, dpi: int, tmp: Path) -> tuple[dict | None, dict | None]:
    """The front and the back cover, cut from the first printer's cover PDF at the trimmed size."""
    cfg = book.cfg.get("cover")
    name = book.cfg["printers"][0]
    pdf = REPO / "build" / book.name / f"{book.name}-cover-{name}.pdf"
    if not cfg or not pdf.exists():
        return None, None
    from factory import build, cover
    g = cover.geometry(book, build.PROFILES["covers"][name], len(build.padded_pages(book)))
    cdir = tmp / "cover"
    cdir.mkdir()
    sheet = Image.open(render(pdf, dpi, cdir)[0]).convert("RGB")

    def cut(origin):
        x, y = origin
        return sheet.crop((round(x * dpi), round(y * dpi), round((x + g.trim_w) * dpi), round((y + g.trim_h) * dpi)))

    front_lines = title_lines(book.cfg)
    back = cfg.get("back") or {}
    back_lines = [("big", plain(l)) for l in back.get("headline", [])]
    back_lines += [("text", plain(l)) for l in back.get("body", [])]
    back_lines += [("text", plain(l)) for l in back.get("small", [])]
    front = {"number": 0, "image": cut(g.front_trim), "lines": front_lines, "unit": "cover-front", "section": "cover"}
    rear = {"number": 0, "image": cut(g.back_trim), "lines": back_lines, "unit": "cover-back", "section": "cover"}
    return front, rear


def pdf_pages(pdf: Path, dpi: int, tmp: Path) -> list[dict]:
    """Every page of any PDF: its image as it is, and its words as pdftotext finds them."""
    out = []
    for i, f in enumerate(render(pdf, dpi, tmp), 1):
        text = subprocess.run(["pdftotext", "-f", str(i), "-l", str(i), "-layout", str(pdf), "-"],
                              capture_output=True, text=True, check=True).stdout
        lines = [("text", " ".join(l.split())) for l in text.splitlines() if l.strip()]
        out.append({"number": i, "image": Image.open(f).convert("RGB"), "lines": lines, "unit": "", "section": "body"})
    return out


def make_stops(pages: list[dict], front: dict | None, rear: dict | None, single: bool) -> list[list[dict]]:
    stops = [[front]] if front else []
    if single:
        stops += [[p] for p in pages]
    else:
        stops.append([pages[0]])                  # page 1 is a right-hand page with nothing facing it
        stops += [pages[i:i + 2] for i in range(1, len(pages), 2)]
    if rear:
        stops.append([rear])
    return stops


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("book", nargs="?", help="a folder name under books/")
    ap.add_argument("out", help="where the pack is written")
    ap.add_argument("--pdf", help="make the pack from this PDF, and not from a book in books/")
    ap.add_argument("--single", action="store_true", help="every page is its own stop")
    ap.add_argument("--wpm", type=int, default=120, help="the reader's pace, in words a minute")
    ap.add_argument("--dpi", type=int, help="resolution of the page images: 150 for a book, 110 for --pdf")
    a = ap.parse_args()
    if a.pdf and a.book:
        ap.error("with --pdf, give only OUT_DIR, and no book")
    if not a.pdf and not a.book:
        ap.error("give a book's folder name, or --pdf FILE.pdf")

    out = Path(a.out)
    for sub in ("stops", "pages"):
        shutil.rmtree(out / sub, ignore_errors=True)
        (out / sub).mkdir(parents=True)
    tmp = Path(tempfile.mkdtemp(prefix="reading-pack-"))
    try:
        if a.pdf:
            title, pages = Path(a.pdf).stem, pdf_pages(Path(a.pdf), a.dpi or 110, tmp)
            front = rear = None
        else:
            book = load_book(a.book)
            title, pages = book.cfg["title"], book_pages(book, a.dpi or 150, tmp)
            front, rear = book_covers(book, a.dpi or 150, tmp)
        stops = make_stops(pages, front, rear, a.single)

        for p in pages:
            p["file"] = f"pages/p{p['number']:03}.jpg"
            p["image"].save(out / p["file"], "JPEG", quality=88)
        index = [f"# Stops: {title}", "",
                 f"Each stop is what lies open at one time. Go down this list in order. At each stop open its words "
                 f"and its image, and finish its entry in the transcript before opening anything of the next stop. "
                 f"Reading times are for {a.wpm} words a minute, and at least {PAGE_FLOOR} seconds for a page with "
                 f"any words, with no talk. Small print is not counted.", "",
                 "| Stop | What lies open | Words | Image | Closer | Aloud |", "|---|---|---|---|---|---|"]
        rows, total_words, total_seconds = [], 0, 0
        for n, stop in enumerate(stops):
            image = f"stops/{n:02}.jpg"
            side_by_side(stop[0]["image"], stop[1]["image"] if len(stop) > 1 else None).save(out / image, "JPEG", quality=88)
            cover = stop[0]["section"] == "cover"
            if cover:
                where = "the front cover" if stop[0]["unit"] == "cover-front" else "the back cover"
                pages_label = stop[0]["unit"]
            else:
                nums = [p["number"] for p in stop]
                where = f"page {nums[0]}" if len(nums) == 1 else f"pages {nums[0]} and {nums[1]}"
                pages_label = "-".join(str(x) for x in nums)
            per_page = [sum(len(words(t)) for k, t in p["lines"] if k != "small") for p in stop]
            count = sum(per_page)
            total_words += count
            # a page with any words costs about 7 seconds, however few they are (research note, fact 10.4)
            seconds = round(sum(max(PAGE_FLOOR, n / a.wpm * 60) for n in per_page if n))
            total_seconds += seconds
            closer = "" if cover else ", ".join(f"`{p['file']}`" for p in stop)
            index.append(f"| {n} | {where} | `stops/{n:02}.md` | `{image}` | {closer} | {count} words, {seconds} s |")
            text = [f"# Stop {n}: {where}", "",
                    f"Words: {count}. About {seconds} seconds aloud." if count else "No words to read aloud.", ""]
            for p in stop:
                if not cover and len(stop) > 1:
                    text += [f"Page {p['number']} ({'right' if p['number'] % 2 else 'left'})", ""]
                if not p["lines"]:
                    text += ["(no words)", ""]
                for kind, line in p["lines"]:
                    tag = {"big": "", "text": "", "picture": " (set on the picture)", "write-in": " (with a line to write on)",
                           "small": " (small print)"}[kind]
                    text.append(f"> {'**' + line + '**' if kind == 'big' else line}{tag}  ")
                text.append("")
            (out / f"stops/{n:02}.md").write_text("\n".join(text), encoding="utf-8")
            units = list(dict.fromkeys(p["unit"] for p in stop if p["unit"]))
            sections = [p["section"] for p in stop]
            section = "body" if "body" in sections else sections[0]   # a stop that holds a page of the book's body counts as body
            rows.append({"stop": n, "pages": pages_label, "unit": " + ".join(units), "section": section,
                         "words": count, "read_seconds": seconds})
        index += ["", f"{len(stops)} stops, {len(pages)} pages, {total_words} words to read aloud: "
                  f"{clock(total_seconds)} at {a.wpm} words a minute, before any talk.", ""]
        (out / "stops.md").write_text("\n".join(index), encoding="utf-8")

        with (out / "scores.csv").open("w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=SCORE_COLUMNS, restval="")
            w.writeheader()
            w.writerows(rows)
        with (out / "events.csv").open("w", newline="", encoding="utf-8") as f:
            csv.writer(f).writerow(EVENT_COLUMNS)
        with (out / "book.csv").open("w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(BOOK_COLUMNS)
            w.writerows([m, "", ""] for m in BOOK_MARKS)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    print(f"{out}: {len(stops)} stops, {len(pages)} pages, {total_words} words, "
          f"{clock(total_seconds)} aloud at {a.wpm} words a minute")
    print(f"The order is in {out / 'stops.md'}. Each stop's words and image are in {out / 'stops'}.")


if __name__ == "__main__":
    main()
