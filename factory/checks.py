"""Automated checks. These cover what a script can measure.

What a script cannot measure (is the lid turning the right way, does a hand
have five fingers, is the child the same child) is covered by the review
checklist in docs/producing-a-book.md.
"""
from __future__ import annotations

import re
import shutil
import subprocess
from pathlib import Path

import numpy as np
from PIL import Image, ImageFont

from .book import Book, Page, owner_text

EPUBCHECK_JAR = Path("/opt/epubcheck/epubcheck.jar")


def run(*cmd: str) -> str:
    return subprocess.run(cmd, check=True, capture_output=True, text=True).stdout


class Report:
    def __init__(self) -> None:
        self.rows: list[tuple[str, str, str]] = []

    def add(self, status: str, name: str, detail: str = "") -> None:
        self.rows.append((status, name, detail))

    def ok(self, cond: bool, name: str, detail: str = "", warn_only: bool = False) -> None:
        self.add("PASS" if cond else ("WARN" if warn_only else "FAIL"), name, detail)

    @property
    def failed(self) -> bool:
        return any(s == "FAIL" for s, _, _ in self.rows)

    def text(self) -> str:
        counts = {s: sum(1 for r in self.rows if r[0] == s) for s in ("PASS", "WARN", "FAIL")}
        lines = [f"{s}  {n}" + (f": {d}" if d else "") for s, n, d in self.rows if s != "PASS"]
        lines.append(f"Checks: {counts['PASS']} passed, {counts['WARN']} warnings, {counts['FAIL']} failed")
        return "\n".join(lines)

    def write(self, path: Path) -> None:
        path.write_text("\n".join(f"{s}  {n}" + (f": {d}" if d else "") for s, n, d in self.rows) + "\n")


# ------------------------------------------------------------------ sources

def luminance(hex_color: str) -> float:
    rgb = [int(hex_color.lstrip("#")[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    lin = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def contrast(a: str, b: str) -> float:
    la, lb = sorted((luminance(a), luminance(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def wrapped_lines(text: str, font: ImageFont.FreeTypeFont, size_pt: float, width_pt: float) -> int:
    """How many lines a paragraph takes at a type size, by greedy word wrap. `font` is loaded at 1000 units."""
    lines, line = 1, ""
    for word in text.replace("*", "").split():
        trial = f"{line} {word}".strip()
        if line and font.getlength(trial) / 1000 * size_pt > width_pt:
            lines, line = lines + 1, word
        else:
            line = trial
    return lines


def line_width(text: str, font: ImageFont.FreeTypeFont, size_pt: float, kern: bool = True) -> float:
    """Width of one line in points. `font` is loaded at 1000 units. With kerning off, the letters' own widths add up."""
    units = font.getlength(text) if kern else sum(font.getlength(ch) for ch in text)
    return units / 1000 * size_pt


def body_bottom(book: Book, page: Page) -> float:
    """Bottom of a text page's body, in inches from the trim top."""
    L = book.cfg["layout"] | page.opts   # a text page may set its own body size and position
    tw, _ = book.trim
    regular = ImageFont.truetype(str(book.dir / "fonts" / book.cfg["font"]["regular"]), size=1000)
    width = (tw - 2 * L["body_margin"]) * 72
    lines = sum(wrapped_lines(para, regular, L["body_pt"], width) for para in page.body)
    gaps = max(0, len(page.body) - 1) * L["body_pt"] * L["body_gap"]
    return L["body_top"] + (lines * L["body_pt"] * L["body_leading"] + gaps) / 72


def text_zone_bottom(book: Book, page: Page) -> float:
    """Bottom of the area the type occupies, in inches from the trim top."""
    L = book.cfg["layout"]
    if page.kind == "title":
        # the author line is counted even while the owner has not supplied a name, so the room is kept
        return L["author_top"] + L["author_pt"] * 1.3 / 72
    if page.kind == "text" and page.body:
        return body_bottom(book, page)
    if page.kind == "story":
        head = L["chapter"]["height"] if page.heading else 0   # a chapter's title pushes the text down
        return L["headline_top"] + head + len(page.text) * L["story_pt"] * L["story_leading"] / 72
    if page.caption:
        return L["caption_top"] + len(page.caption) * L["caption_pt"] * 1.25 / 72
    size = page.headline_pt or L["headline_pt"]
    return L["headline_top"] + len(page.headline) * size * L["headline_leading"] / 72


def busy_fraction(master: Path | Image.Image, book: Book, bottom_in: float) -> float:
    """Share of the text area that is not plain paper.

    The area is shrunk 8x first so paper grain averages out, then every pixel
    is compared with the median paper colour of the area.
    """
    im = (master if isinstance(master, Image.Image) else Image.open(master)).convert("RGB")
    tw, _ = book.trim
    ppi = im.width / (tw + 0.25)  # masters cover the trim plus 0.125 in bleed on every edge
    L = book.cfg["layout"]
    box = (
        round((0.125 + L["side_margin"]) * ppi), round((0.125 + L["headline_top"] - 0.1) * ppi),
        round((0.125 + tw - L["side_margin"]) * ppi), round((0.125 + bottom_in + 0.1) * ppi),
    )
    region = im.crop(box)
    region = region.resize((max(1, region.width // 8), max(1, region.height // 8)), Image.BOX)
    a = np.asarray(region, dtype=np.int16)
    median = np.median(a.reshape(-1, 3), axis=0)
    return float((np.abs(a - median).max(axis=2) > 22).mean())


def check_sources(book: Book, r: Report) -> None:
    cfg, L = book.cfg, book.cfg["layout"]
    tw, _ = book.trim
    need_px = cfg["art"]["master_px"]
    paper = cfg["colors"]["paper"]

    r.ok(contrast(cfg["colors"]["blue"], paper) >= 4.5, "contrast: blue text on paper",
         f"{contrast(cfg['colors']['blue'], paper):.1f}:1, small text needs 4.5:1")
    r.ok(contrast(cfg["colors"]["red"], paper) >= 3.0, "contrast: red accent on paper",
         f"{contrast(cfg['colors']['red'], paper):.1f}:1, large text needs 3:1")

    bold = ImageFont.truetype(str(book.dir / "fonts" / cfg["font"]["bold"]), size=1000)
    regular = ImageFont.truetype(str(book.dir / "fonts" / cfg["font"]["regular"]), size=1000)
    # Text only the owner can supply. The book is not publishable without it.
    for key, what in (("author", "author name"), ("copyright", "copyright line")):
        r.ok(bool(owner_text(cfg, key)), f"owner: {what} is set in book.yaml",
             "" if owner_text(cfg, key) else "empty: only the owner can supply it")
    if owner_text(cfg, "author"):
        width = regular.getlength(owner_text(cfg, "author")) / 1000 * L["author_pt"]
        r.ok(width <= (tw - 2 * L["side_margin"]) * 72, "title page: author line fits", f"{width:.0f} pt wide")

    lessons = [e for e in cfg["pages"] if isinstance(e, dict) and "lesson" in e]
    first = next((p for p in book.pages if p.kind == "lesson"), None)
    if first:
        r.ok(first.side == "verso", "lessons start on a left-hand page, so each lesson is one spread",
             f"first lesson page is page {first.number}")
    promised = cfg["subtitle"].partition(" ")[0]
    if promised.isdigit():
        r.ok(len(lessons) == int(promised), "lesson count matches the number in the subtitle",
             f"{len(lessons)} lessons, the subtitle says {promised}")
    charted = [c["number"] for p in book.pages if p.kind == "chart" for c in p.cells]
    if any(p.kind == "chart" for p in book.pages):
        r.ok(charted == list(range(1, len(lessons) + 1)), "the chart shows every lesson once, in order",
             f"{len(charted)} cells for {len(lessons)} lessons")
    turns = [p for p in book.pages if p.kind == "lesson" and not p.trick_no]
    if any(p.caption_lead for p in turns):
        without = [p.source for p in turns if not p.caption_lead]
        r.ok(not without, 'every right-hand lesson page has its "turn" line', ", ".join(without))

    for p in book.pages:
        if p.kind == "story":
            # a spread reads as one opening only if its left page is a left-hand page
            part = p.source.rpartition(":")[2]
            r.ok(p.side == ("verso" if part == "left" else "recto"), f"{p.source}: is a {part}-hand page",
                 f"page {p.number}")
            most = L["story_lines"] - (L["chapter"]["lines"] if p.heading else 0)   # a chapter's title takes the room of some lines
            r.ok(len(p.text) <= most, f"{p.source}: text is at most {most} lines", f"{len(p.text)} lines")
            avail = (tw - 2 * L["side_margin"]) * 72
            if p.heading:
                width = line_width(p.heading, bold, L["chapter"]["pt"])
                r.ok(width <= avail, f"{p.source}: chapter title fits", f'"{p.heading}" is {width:.0f} pt wide, {avail:.0f} pt available')
            for line in p.text:
                # a word left out, [____], is set as one rule of 0.9 em for each letter: an "n" is no narrower in any typeface used
                line = re.sub(r"\[(_+)\]", lambda m: "nn" * len(m.group(1)), line)
                width = line_width(line.replace("*", ""), regular, L["story_pt"], p.kern)
                r.ok(width <= avail, f"{p.source}: text line fits",
                     f'"{line}" is {width:.0f} pt wide, {avail:.0f} pt available')
        if p.kind == "puzzles":
            check_puzzles(book, p, r, bold, regular)
        if p.kind in ("lesson", "text", "chart", "puzzles") and (p.headline or p.kind not in ("text", "puzzles")):
            size = p.headline_pt or L["headline_pt"]
            r.ok(bool(p.headline), f"{p.source}: has a headline")
            r.ok(len(p.headline) <= 2, f"{p.source}: headline is at most two lines", f"{len(p.headline)} lines")
            r.ok(size <= L["headline_pt"], f"{p.source}: headline is not larger than the book's size", f"{size} pt")
            avail = (tw - 2 * L["side_margin"]) * 72
            for line in p.headline:
                width = line_width(line.replace("*", ""), bold, size, p.kern)
                r.ok(width <= avail, f"{p.source}: headline line fits",
                     f'"{line}" is {width:.0f} pt wide, {avail:.0f} pt available')
        if p.kind == "lesson" and p.caption:
            r.ok(len(p.caption) <= 2, f"{p.source}: caption is at most two lines", f"{len(p.caption)} lines")
            room = (tw - 2 * L["caption_margin"]) * 72
            lead = bold.getlength(p.caption_lead + " ") / 1000 * L["caption_pt"] if p.caption_lead else 0
            for i, line in enumerate(p.caption):
                width = line_width(line, regular, L["caption_pt"], p.kern) + (lead if i == 0 else 0)
                r.ok(width <= room, f"{p.source}: caption line fits",
                     f'"{line}" is {width:.0f} pt wide, {room:.0f} pt available')
        if p.kind == "text" and p.body:
            # the body must end above the small print, or above the safety margin if there is none
            small_top = book.trim[1] - L["small_bottom"] - len(p.small) * L["small_pt"] * 1.4 / 72
            floor = small_top - 0.15 if p.small else book.trim[1] - L["side_margin"]
            if not p.art:
                r.ok(body_bottom(book, p) <= floor, f"{p.source}: body text fits the page",
                     f"ends {body_bottom(book, p):.2f} in from the top, room to {floor:.2f} in")
        safe = 0.5   # the widest safety margin of the printers in factory/profiles.yaml
        if p.number_bottom is not None:
            # a page may lift its lesson number off something the picture needs; it must stay on the page
            top = book.trim[1] - p.number_bottom - L["number"]["size"]
            r.ok(p.number_bottom >= safe and top >= safe, f"{p.source}: the moved lesson number is inside the safety margin",
                 f"{p.number_bottom} in above the bottom trim")
        for l in p.labels:
            size = l["pt"] or L["label_pt"]
            half = (regular if l["regular"] else bold).getlength(l["text"]) / 1000 * size / 72 / 2
            tall = size * 0.6 / 72
            if l["rotate"] % 180:
                half, tall = tall, half
            inside = (safe <= l["x"] - half and l["x"] + half <= tw - safe
                      and safe <= l["y"] - tall and l["y"] + tall <= book.trim[1] - safe)
            r.ok(inside, f'{p.source}: label "{l["text"]}" is inside the safety margin',
                 f'centre {l["x"]} x {l["y"]} in, {2 * half:.2f} in wide')
            if L.get("label_min_pt"):
                # a word too small to read does not carry what the page teaches; a warning, because
                # some pictures leave no room for more
                r.ok(size >= L["label_min_pt"],
                     f'{p.source}: label "{l["text"]}" is at least {L["label_min_pt"]} pt',
                     f'{size} pt', warn_only=True)
        if p.kind == "chart":
            C = cfg["layout"]["chart"]
            col_w = (tw - 2 * C["margin"]) / C["cols"]
            rows = -(-len(p.cells) // C["cols"])
            r.ok(C["top"] + rows * C["row_h"] <= book.trim[1] - safe, f"{p.source}: the chart ends inside the safety margin",
                 f'{len(p.cells)} cells end {C["top"] + rows * C["row_h"]:.2f} in from the top')
            room = (col_w - C["text_x"] - 0.05) * 72
            for c in p.cells:
                lines = wrapped_lines(c["name"], bold, C["name_pt"], room)
                r.ok(lines <= 2, f'{p.source}: the name of trick {c["number"]} fits two lines', f'"{c["name"]}" takes {lines}')
                if c["art"].exists():
                    w, h = Image.open(c["art"]).size
                    x0, y0, x1, y1 = c["crop"]
                    got = max((x1 - x0) * w, (y1 - y0) * h) / C["thumb"]
                    r.ok(got >= 300, f'{p.source}: the small picture of trick {c["number"]} is at least 300 ppi', f"{got:.0f} ppi")
        if p.art:
            r.ok(bool(p.alt), f"{p.source}: has alt text")
            if not p.art.exists():
                r.add("FAIL", f"{p.source}: master artwork exists", str(p.art.relative_to(book.dir)))
                continue
            w, h = Image.open(p.art).size
            r.ok(w == h and w >= need_px, f"{p.source}: master is square and at least {need_px} px", f"{w} x {h}")
            if p.kind in ("lesson", "title", "text") or (p.kind == "story" and p.text):
                busy = busy_fraction(p.art, book, text_zone_bottom(book, p))
                r.ok(busy <= 0.01, f"{p.source}: artwork leaves the text area clear",
                     f"{busy:.1%} of the text area is painted, limit 1%")


def check_puzzles(book: Book, p: Page, r: Report, bold: ImageFont.FreeTypeFont, regular: ImageFont.FreeTypeFont) -> None:
    """A page of letter puzzles (ADR 0038): each puzzle has one answer, the answers spell the word, and the page holds them."""
    L, Z = book.cfg["layout"], book.cfg["layout"]["puzzle"]
    tw, th = book.trim
    part = p.source.rpartition(":")[2]
    r.ok(p.side == ("verso" if part == "left" else "recto"), f"{p.source}: is a {part}-hand page", f"page {p.number}")
    # room: the puzzles share the height between the headline and the foot, and each needs its words and what it shows
    top = Z["top"] if p.headline else Z["top_plain"]
    bottom = Z["last_top"] if p.last else (Z["code_top"] if p.code else th - L["side_margin"])
    width = (tw - 2 * L["side_margin"] - Z["num"] - 0.25) * 72
    if p.puzzles:
        each = (bottom - top - Z["gap"]) / len(p.puzzles) * 72
        for q in p.puzzles:
            need = wrapped_lines(q["text"], regular, Z["pt"], width) * Z["pt"] * 1.3
            if q["show"]:
                need += Z["pt"] * 0.3 + (Z["dot"] * 72 * 1.4 if "dots" in q["show"] else Z["show_pt"] * 1.25)
                r.ok(show_width(q["show"], bold, Z) <= width, f"{p.source}: puzzle {q['number']} fits the width",
                     f"{show_width(q['show'], bold, Z):.0f} pt wide, {width:.0f} pt available")
            r.ok(need + 8 <= each, f"{p.source}: puzzle {q['number']} fits its share of the page",
                 f"needs {need:.0f} pt, has {each:.0f} pt")
    if p.last:
        avail = (tw - 2 * L["side_margin"]) * 72
        for line in p.last["lines"]:
            w = line_width(line.replace("*", ""), regular, Z["last_pt"])
            r.ok(w <= avail, f"{p.source}: last line fits", f'"{line}" is {w:.0f} pt wide, {avail:.0f} pt available')
        boxes = len(p.last["boxes"]) * (Z["box"] + 0.12 + 5 / 72) * 72 + Z["last_pt"]
        r.ok(boxes <= avail, f"{p.source}: the boxes of the last word fit", f"{boxes:.0f} pt wide, {avail:.0f} pt available")
        end = Z["last_top"] + (len(p.last["lines"]) * Z["last_pt"] * 1.35 + Z["last_pt"] * 0.55) / 72 + Z["box"] + 0.2 + Z["num"] * 0.62
        r.ok(end <= th - 0.5, f"{p.source}: the last word ends inside the safety margin", f"ends {end:.2f} in from the top")
    if p.code:
        end = Z["code_top"] + (Z["code_pt"] * 0.8 * 1.3 + 3 + 2 * (Z["code_pt"] * 1.72 * 1.15 + 4)) / 72
        r.ok(end <= th - 0.5, f"{p.source}: the code ends inside the safety margin", f"ends {end:.2f} in from the top")
    if p.unit:
        u = p.unit
        for n, a in u["answers"].items():
            r.ok(a["fits"] == {a["letter"]}, f"puzzles/{u['slug']}: puzzle {n} has exactly one answer, and it is {a['letter']}",
                 f"a {a['kind']} puzzle whose data gives {', '.join(sorted(a['fits'])) or 'no letter'}")
        r.ok(sorted(u["boxes"]) == list(range(1, len(u["answers"]) + 1)) and len(u["boxes"]) == len(u["word"]),
             f"puzzles/{u['slug']}: every puzzle fills one box of the word", f"boxes {u['boxes']} for {len(u['answers'])} puzzles")
        spelled = "".join(u["answers"].get(b, {}).get("letter", "?") for b in u["boxes"])
        r.ok(spelled == u["word"], f"puzzles/{u['slug']}: the answers spell the word", f"{spelled}, the word is {u['word']}")
        pages = [q for q in book.pages if q.kind == "puzzles" and q.source.startswith(f"puzzles/{u['slug']}:")]
        counted = any(a["kind"] == "count" for a in u["answers"].values())
        r.ok(not counted or any(q.code for q in pages), f"puzzles/{u['slug']}: a puzzle that counts has the number code on its spread")
        r.ok(any(q.last for q in pages), f"puzzles/{u['slug']}: the spread has the boxes of its word")


def show_width(show: dict, bold: ImageFont.FreeTypeFont, Z: dict) -> float:
    """Width in points of what a puzzle sets large: letters in cells of 1.25 em, words with their spacing, or dots."""
    if "dots" in show:
        return sum(n * Z["dot"] * 1.28 + Z["dot"] * 0.9 for n in show["dots"]) * 72 + sum(show["dots"]) * 3
    if "letters" in show:
        return len(show["letters"]) * 1.25 * Z["show_pt"]
    return sum(bold.getlength(w) / 1000 * Z["show_pt"] * 1.0 + (0.06 * len(w) + 0.7) * Z["show_pt"] for w in show["words"])


# ---------------------------------------------------------------------- PDF

def check_pdf(book: Book, pdf: Path, prof: dict, name: str, r: Report) -> None:
    tw, th = book.trim
    b = prof["bleed"]
    want_w = (tw + b + (b if "inside" in prof["bleed_edges"] else 0)) * 72
    want_h = (th + 2 * b) * 72
    info = run("pdfinfo", str(pdf))
    m = re.search(r"Page size:\s+([\d.]+) x ([\d.]+) pts", info)
    got = (float(m.group(1)), float(m.group(2)))
    r.ok(abs(got[0] - want_w) < 0.5 and abs(got[1] - want_h) < 0.5, f"{name}: page size",
         f"{got[0] / 72:.3f} x {got[1] / 72:.3f} in, expected {want_w / 72:.3f} x {want_h / 72:.3f} in")
    pages = int(re.search(r"Pages:\s+(\d+)", info).group(1))
    r.ok(pages % 2 == 0, f"{name}: even page count", f"{pages} pages")
    r.ok(pages >= prof["min_pages"], f"{name}: page count meets the printer minimum",
         f"{pages} pages, minimum {prof['min_pages']}")
    r.ok(bool(re.search(r"Encrypted:\s+no", info)), f"{name}: not encrypted")

    fonts = run("pdffonts", str(pdf)).splitlines()[2:]
    r.ok(bool(fonts) and all(re.search(r"\byes\s+(yes|no)\s+(yes|no)\s+\d+\s+\d+\s*$", f) for f in fonts),
         f"{name}: all fonts embedded", f"{len(fonts)} fonts")

    low = []
    for line in run("pdfimages", "-list", str(pdf)).splitlines()[2:]:
        c = line.split()
        if len(c) > 13 and c[2] == "image" and min(int(c[12]), int(c[13])) < prof["min_image_ppi"]:
            low.append(f"page {c[0]}: {c[12]} ppi")
    r.ok(not low, f"{name}: every image is at least {prof['min_image_ppi']} ppi", "; ".join(low))

    L = book.cfg["layout"]
    sizes = [L[k] for k in ("caption_pt", "headline_pt", "subtitle_pt", "author_pt", "body_pt", "small_pt", "write_in_pt")]
    sizes += [l["pt"] or L["label_pt"] for p in book.pages for l in p.labels]
    sizes += [p.opts["body_pt"] for p in book.pages if "body_pt" in p.opts]
    if any(p.trick_no for p in book.pages):
        sizes.append(L["number"]["pt"])
    if any(p.kind == "story" for p in book.pages):
        sizes.append(L["story_pt"])
    if any(p.heading for p in book.pages):
        sizes += [L["chapter"]["pt"], L["chapter"]["no_pt"]]
    if any(p.kind == "puzzles" for p in book.pages):
        Z = L["puzzle"]
        sizes += [Z["pt"], Z["intro_pt"], Z["num_pt"] * 0.62, Z["last_pt"], Z["code_pt"] * 0.72]
    if any(p.kind == "chart" for p in book.pages):
        sizes += [L["chart"]["name_pt"], L["chart"]["badge_pt"]]
    smallest = min(sizes + [p.headline_pt for p in book.pages if p.headline_pt])
    r.ok(smallest >= prof["min_font_pt"], f"{name}: smallest type size", f"{smallest} pt, minimum {prof['min_font_pt']} pt")
    r.ok(L["side_margin"] >= prof["safety"] and L["headline_top"] >= prof["safety"],
         f"{name}: type stays inside the safety margin", f"margin {L['side_margin']} in, safety {prof['safety']} in")
    if any(p.trick_no for p in book.pages):
        N = L["number"]
        r.ok(min(N["x"], N["bottom"]) >= prof["safety"], f"{name}: the lesson number stays inside the safety margin",
             f"{min(N['x'], N['bottom'])} in from the trim, safety {prof['safety']} in")


# --------------------------------------------------------------------- EPUB

def check_epub(epub: Path, r: Report) -> None:
    if EPUBCHECK_JAR.exists():
        cmd = ["java", "-jar", str(EPUBCHECK_JAR)]
    elif shutil.which("epubcheck"):
        cmd = ["epubcheck"]
    else:
        r.add("FAIL", "epub: EPUBCheck is installed",
              f"neither {EPUBCHECK_JAR} nor an epubcheck command found; see docs/producing-a-book.md")
        return
    p = subprocess.run([*cmd, str(epub)], capture_output=True, text=True)
    out = p.stdout + p.stderr
    m = re.search(r"Messages: (\d+) fatals? / (\d+) errors? / (\d+) warnings?", out)
    problems = [l for l in out.splitlines() if re.match(r"(FATAL|ERROR|WARNING)", l)]
    r.ok(bool(m) and m.group(1) == m.group(2) == "0", "epub: EPUBCheck reports no errors", "; ".join(problems[:5]))
    if m:
        r.ok(m.group(3) == "0", "epub: EPUBCheck reports no warnings", "; ".join(problems[:5]), warn_only=True)
    with __import__("zipfile").ZipFile(epub) as z:
        too_big = []
        for n in z.namelist():
            if n.lower().endswith((".jpg", ".jpeg", ".png")):
                w, h = Image.open(z.open(n)).size
                if w * h > 3_200_000:
                    too_big.append(f"{n}: {w * h / 1e6:.1f} MP")
    r.ok(not too_big, "epub: every image is under 3.2 million pixels", "; ".join(too_big))
