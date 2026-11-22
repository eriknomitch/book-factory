"""Build a book's covers: one print cover PDF per printer profile, and an ebook cover image.

A print cover is one page: back panel, spine, front panel. The paper and the
artwork are composited into one 300 ppi image, and the type is set on top as
live text, so the fonts are embedded like the interior's.

The front panel repeats the title page: the same title, subtitle and author
positions, measured from the top-left corner of the trimmed page. What goes on
the cover is in `cover` in the book's book.yaml. Where the panels sit is in
`covers` in factory/profiles.yaml.
"""
from __future__ import annotations

import html
import io
from dataclasses import dataclass
from pathlib import Path

from jinja2 import Environment, FileSystemLoader, StrictUndefined
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from weasyprint import HTML

from . import checks
from .book import Book, accent, owner_text

TEMPLATES = Path(__file__).parent / "templates"
ENV = Environment(loader=FileSystemLoader(TEMPLATES), undefined=StrictUndefined, autoescape=False)
PPI = 300
EBOOK_COVER_PX = 2560      # the separate cover file the stores ask for
EBOOK_INSIDE_PX = 1700     # the copy inside the EPUB, under the 3.2 MP cap


@dataclass
class Geometry:
    """Where things are on a cover, in inches from the top-left of the file."""
    width: float
    height: float
    spine: float
    back_x: float      # left edge of the back panel
    front_x: float     # left edge of the front panel
    panel_w: float
    panel_h: float
    panel_y: float
    trim_w: float
    trim_h: float
    safety: float

    @property
    def front_trim(self) -> tuple[float, float]:
        """Top-left of the trimmed-page square on the front panel. It is centred on the panel."""
        return self.front_x + (self.panel_w - self.trim_w) / 2, self.panel_y + (self.panel_h - self.trim_h) / 2

    @property
    def back_trim(self) -> tuple[float, float]:
        return self.back_x + (self.panel_w - self.trim_w) / 2, self.panel_y + (self.panel_h - self.trim_h) / 2


def spine_width(spec: dict, pages: int) -> float:
    if "per_page" in spec:
        return pages * spec["per_page"]
    for most, width in spec["table"]:
        if pages <= most:
            return width
    raise ValueError(f"No spine width for {pages} pages in {spec}")


def geometry(book: Book, cov: dict, pages: int) -> Geometry:
    tw, th = book.trim
    pw, ph = tw + cov["panel"]["extra_width"], th + cov["panel"]["extra_height"]
    spine, e = spine_width(cov["spine"], pages), cov["edge"]
    return Geometry(
        width=2 * e + 2 * pw + spine, height=2 * e + ph, spine=spine,
        back_x=e, front_x=e + pw + spine, panel_w=pw, panel_h=ph, panel_y=e,
        trim_w=tw, trim_h=th, safety=cov["safety"],
    )


def paper_sheet(book: Book, w_px: int, h_px: int) -> Image.Image:
    """Paper for the whole cover: the book's blank paper image, mirrored tile by tile so no seam shows."""
    tile = Image.open(book.dir / book.cfg["art"]["paper"]).convert("RGB")
    sheet = Image.new("RGB", (w_px, h_px), book.cfg["colors"]["paper"])
    for j, y in enumerate(range(0, h_px, tile.height)):
        for i, x in enumerate(range(0, w_px, tile.width)):
            t = tile
            if i % 2:
                t = t.transpose(Image.FLIP_LEFT_RIGHT)
            if j % 2:
                t = t.transpose(Image.FLIP_TOP_BOTTOM)
            sheet.paste(t, (x, y))
    return sheet


def feathered(im: Image.Image, px: int) -> Image.Image:
    """A mask that fades the picture out toward its edges, so its paper melts into the cover's paper."""
    mask = Image.new("L", im.size, 0)
    ImageDraw.Draw(mask).rectangle((px, px, im.width - px, im.height - px), fill=255)
    return mask.filter(ImageFilter.GaussianBlur(px / 2.5))


def place(sheet: Image.Image, book: Book, item: dict, origin: tuple[float, float]) -> tuple[float, float, float, float]:
    """Paste one picture. `item` gives art, an optional crop in fractions, width, and x and y in inches from `origin`.
    Returns the box it covers in inches from the top-left of the file."""
    im = Image.open(book.dir / item["art"]).convert("RGB")
    if "crop" in item:
        x0, y0, x1, y1 = item["crop"]
        im = im.crop((round(x0 * im.width), round(y0 * im.height), round(x1 * im.width), round(y1 * im.height)))
    w = round(item["width"] * PPI)
    if w > im.width:
        raise ValueError(f"{item['art']} would be printed below {PPI} ppi: {im.width} px for {item['width']} in")
    im = im.resize((w, round(w * im.height / im.width)), Image.LANCZOS)
    x, y = origin[0] + item["x"], origin[1] + item["y"]
    sheet.paste(im, (round(x * PPI), round(y * PPI)), feathered(im, max(12, w // 40)))
    return x, y, x + im.width / PPI, y + im.height / PPI


def cover_vars(book: Book) -> dict:
    cfg = book.cfg
    badge, _, rest = cfg["subtitle"].partition(" ")
    subtitle = (f'<span class="badge">{html.escape(badge)}</span>{html.escape(rest)}'
                if badge.isdigit() else html.escape(cfg["subtitle"]))
    c = cfg["cover"]
    return {
        "font": cfg["font"], "colors": cfg["colors"], "layout": cfg["layout"], "cover": c,
        "title_html": "<br/>".join(accent(l) for l in cfg["title_lines"]), "subtitle_html": subtitle,
        "author": html.escape(owner_text(cfg, "author")),
        "back_headline": "<br/>".join(accent(l) for l in c["back"]["headline"]),
        "back_body": [accent(" ".join(p.split())) for p in c["back"]["body"]],
        "back_small": [html.escape(" ".join(str(p).split())) for p in c["back"].get("small", [])],
        "font_dir": (book.dir / "fonts").as_uri(),
        "lang": cfg["language"], "book_title": html.escape(cfg["title"]),
    }


def render(book: Book, g: Geometry, background: Path, out: Path, back: bool) -> None:
    v = cover_vars(book) | {
        "g": g, "bg": background.as_uri(), "back": back,
        "fx": g.front_trim[0], "fy": g.front_trim[1], "bx": g.back_trim[0], "by": g.back_trim[1],
    }
    doc = ENV.get_template("cover.html.j2").render(**v)
    HTML(string=doc, base_url=str(book.dir)).write_pdf(out, full_fonts=True)


def build_print_cover(book: Book, name: str, cov: dict, pages: int, out: Path, r: checks.Report) -> Path:
    g = geometry(book, cov, pages)
    c = book.cfg["cover"]
    sheet = paper_sheet(book, round(g.width * PPI), round(g.height * PPI))
    place(sheet, book, c["front"], g.front_trim)
    for item in c["front"].get("pictures", []):   # small pictures from inside the book, around the main one
        place(sheet, book, item, g.front_trim)
    boxes = [place(sheet, book, item, g.back_trim) for item in c["back"].get("pictures", [])]
    bg = out / f"cover-{name}-background.jpg"
    sheet.save(bg, "JPEG", quality=95, subsampling=0, dpi=(PPI, PPI))
    pdf = out / f"{book.name}-cover-{name}.pdf"
    render(book, g, bg, pdf, back=True)

    # ---- checks
    info = checks.run("pdfinfo", str(pdf))
    import re
    m = re.search(r"Page size:\s+([\d.]+) x ([\d.]+) pts", info)
    got = float(m.group(1)) / 72, float(m.group(2)) / 72
    r.ok(abs(got[0] - g.width) < 0.01 and abs(got[1] - g.height) < 0.01, f"{name} cover: page size",
         f"{got[0]:.3f} x {got[1]:.3f} in, expected {g.width:.3f} x {g.height:.3f} in, spine {g.spine:.3f} in for {pages} pages")
    r.ok(int(re.search(r"Pages:\s+(\d+)", info).group(1)) == 1, f"{name} cover: one page")
    fonts = checks.run("pdffonts", str(pdf)).splitlines()[2:]
    r.ok(bool(fonts) and all(re.search(r"\byes\s+(yes|no)\s+(yes|no)\s+\d+\s+\d+\s*$", f) for f in fonts),
         f"{name} cover: all fonts embedded", f"{len(fonts)} fonts")
    low = [l.split()[12] for l in checks.run("pdfimages", "-list", str(pdf)).splitlines()[2:]
           if len(l.split()) > 13 and l.split()[2] == "image" and min(int(l.split()[12]), int(l.split()[13])) < PPI - 1]
    r.ok(not low, f"{name} cover: every image is at least {PPI} ppi", ", ".join(low))

    L = book.cfg["layout"]
    # The front picture must leave the title, the catchphrase and the author line clear.
    # The author line is counted even while the owner has not supplied a name.
    import numpy as np
    fx, fy = g.front_trim
    zone = sheet.crop((round((fx + L["side_margin"]) * PPI), round((fy + L["title_top"] - 0.1) * PPI),
                       round((fx + g.trim_w - L["side_margin"]) * PPI),
                       round((fy + L["author_top"] + L["author_pt"] * 1.3 / 72 + 0.1) * PPI)))
    zone = zone.resize((max(1, zone.width // 8), max(1, zone.height // 8)), Image.BOX)
    px = np.asarray(zone, dtype=np.int16)
    busy = float((np.abs(px - np.median(px.reshape(-1, 3), axis=0)).max(axis=2) > 22).mean())
    r.ok(busy <= 0.01, f"{name} cover: the picture leaves the front type clear",
         f"{busy:.1%} of the type area is painted, limit 1%")
    inset = (g.panel_w - g.trim_w) / 2 + min(L["side_margin"], L["title_top"])
    r.ok(inset >= g.safety, f"{name} cover: type stays inside the safety margin",
         f"type is {inset:.3f} in inside the panel edge, safety {g.safety} in")
    r.ok(not c.get("spine_text") or pages >= cov["spine_text_min_pages"], f"{name} cover: no spine text on a thin spine",
         f"{pages} pages, spine text needs {cov['spine_text_min_pages']}")
    # the barcode area: bottom of the back panel, next to the spine. Nothing may be placed in it.
    b = cov["barcode"]
    bx1 = g.back_x + g.panel_w - b["from_spine"]
    by1 = g.panel_y + g.panel_h - b["from_bottom"]
    area = (bx1 - b["width"], by1 - b["height"], bx1, by1)
    text_bottom = g.back_trim[1] + c["back"]["text_bottom"]
    hit = [bb for bb in boxes if bb[0] < area[2] and bb[2] > area[0] and bb[1] < area[3] and bb[3] > area[1]]
    r.ok(not hit and text_bottom <= area[1], f"{name} cover: barcode area is clear",
         f"area {b['width']} x {b['height']} in at the bottom of the back panel, next to the spine")
    return pdf


def build_ebook_cover(book: Book, out: Path, r: checks.Report) -> tuple[Path, Path]:
    """The front panel alone, at the trimmed size with no bleed, as a JPEG for the stores and a smaller one for the EPUB."""
    tw, th = book.trim
    g = Geometry(width=tw, height=th, spine=0, back_x=0, front_x=0, panel_w=tw, panel_h=th, panel_y=0,
                 trim_w=tw, trim_h=th, safety=0)
    sheet = paper_sheet(book, round(tw * PPI), round(th * PPI))
    place(sheet, book, book.cfg["cover"]["front"], (0, 0))
    for item in book.cfg["cover"]["front"].get("pictures", []):
        place(sheet, book, item, (0, 0))
    bg = out / "cover-ebook-background.jpg"
    sheet.save(bg, "JPEG", quality=95, subsampling=0, dpi=(PPI, PPI))
    pdf = out / "cover-ebook.pdf"
    render(book, g, bg, pdf, back=False)
    checks.run("pdftoppm", "-r", str(EBOOK_COVER_PX / tw), "-png", "-singlefile", str(pdf), str(out / "cover-ebook"))
    big = Image.open(out / "cover-ebook.png").convert("RGB").resize((EBOOK_COVER_PX, round(EBOOK_COVER_PX * th / tw)), Image.LANCZOS)
    store = out / f"{book.name}-cover-ebook.jpg"
    big.save(store, "JPEG", quality=92)
    inside = out / "cover-ebook-inside.jpg"
    big.resize((EBOOK_INSIDE_PX, round(EBOOK_INSIDE_PX * th / tw)), Image.LANCZOS).save(inside, "JPEG", quality=85)
    r.ok(min(big.size) >= 1600, "ebook cover: at least 1600 px on the shorter side", f"{big.width} x {big.height}")
    return store, inside
