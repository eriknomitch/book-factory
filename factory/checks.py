"""Automated checks. These cover what a script can measure.

What a script cannot measure (is the lid turning the right way, does a hand
have five fingers, is the child the same child) is covered by the review
checklist in docs/producing-a-book.md.
"""
from __future__ import annotations

import re
import subprocess
from pathlib import Path

import numpy as np
from PIL import Image, ImageFont

from .book import Book, Page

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


def text_zone_bottom(book: Book, page: Page) -> float:
    """Bottom of the area the type occupies, in inches from the trim top."""
    L = book.cfg["layout"]
    if page.kind == "title":
        return L["subtitle_top"] + L["subtitle_pt"] * 1.65 / 72
    if page.caption:
        return L["caption_top"] + L["caption_pt"] * 1.25 / 72
    return L["headline_top"] + len(page.headline) * L["headline_pt"] * L["headline_leading"] / 72


def busy_fraction(master: Path, book: Book, bottom_in: float) -> float:
    """Share of the text area that is not plain paper.

    The area is shrunk 8x first so paper grain averages out, then every pixel
    is compared with the median paper colour of the area.
    """
    im = Image.open(master).convert("RGB")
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
    for p in book.pages:
        if p.kind == "lesson":
            r.ok(bool(p.headline), f"{p.source}: has a headline")
            r.ok(len(p.headline) <= 2, f"{p.source}: headline is at most two lines", f"{len(p.headline)} lines")
            avail = (tw - 2 * L["side_margin"]) * 72
            for line in p.headline:
                width = bold.getlength(line.replace("*", "")) / 1000 * L["headline_pt"]
                r.ok(width <= avail, f"{p.source}: headline line fits",
                     f'"{line}" is {width:.0f} pt wide, {avail:.0f} pt available')
            if p.caption:
                width = regular.getlength(p.caption) / 1000 * L["caption_pt"]
                room = (tw - 2 * L["caption_margin"]) * 72
                r.ok(width <= room, f"{p.source}: caption fits on one line",
                     f"{width:.0f} pt wide, {room:.0f} pt available")
        if p.art:
            r.ok(bool(p.alt), f"{p.source}: has alt text")
            if not p.art.exists():
                r.add("FAIL", f"{p.source}: master artwork exists", str(p.art.relative_to(book.dir)))
                continue
            w, h = Image.open(p.art).size
            r.ok(w == h and w >= need_px, f"{p.source}: master is square and at least {need_px} px", f"{w} x {h}")
            if p.kind in ("lesson", "title"):
                busy = busy_fraction(p.art, book, text_zone_bottom(book, p))
                r.ok(busy <= 0.01, f"{p.source}: artwork leaves the text area clear",
                     f"{busy:.1%} of the text area is painted, limit 1%")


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
    smallest = min(L["caption_pt"], L["headline_pt"], L["subtitle_pt"])
    r.ok(smallest >= prof["min_font_pt"], f"{name}: smallest type size", f"{smallest} pt, minimum {prof['min_font_pt']} pt")
    r.ok(L["side_margin"] >= prof["safety"] and L["headline_top"] >= prof["safety"],
         f"{name}: type stays inside the safety margin", f"margin {L['side_margin']} in, safety {prof['safety']} in")


# --------------------------------------------------------------------- EPUB

def check_epub(epub: Path, r: Report) -> None:
    if not EPUBCHECK_JAR.exists():
        r.add("FAIL", "epub: EPUBCheck is installed", f"{EPUBCHECK_JAR} not found; see docs/producing-a-book.md")
        return
    p = subprocess.run(["java", "-jar", str(EPUBCHECK_JAR), str(epub)], capture_output=True, text=True)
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
