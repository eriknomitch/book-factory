"""Build a book's covers: one print cover PDF per printer profile, and an ebook cover image.

A print cover is one page: back panel, spine, front panel. The paper and the
artwork are composited into one 300 ppi image, and the type is set on top as
live text, so the fonts are embedded like the interior's.

The front panel repeats the title page: the same title, subtitle and author
positions, measured from the top-left corner of the trimmed page, unless
`cover.front` gives its own. What goes on the cover is in `cover` in the book's
book.yaml. Where the panels sit is in `covers` in factory/profiles.yaml.

A cover may also have (ADR 0040):
  band      a field of colour behind the title, across the back, the spine and the front
  captions  a line or two of type under a small picture, saying what it shows
  a bubble  words in a speech bubble, with a tail that points at the speaker
  a badge   a round mark with a few words, such as an age range
Each is type set by the build, and each has a check: a caption, a bubble or a badge
that touches a picture, or leaves the safety margin, fails the build.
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
    tile = Image.open(book.cfg["art"]["paper"]).convert("RGB")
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


def colour(book: Book, name: str) -> str:
    """A colour by its name in the book's `colors`, or as given."""
    return book.cfg["colors"].get(name, name)


def front_type(book: Book) -> dict:
    """Where the front panel's title, subtitle and author sit: the title page's positions, unless the cover gives its own."""
    L, f = book.cfg["layout"], book.cfg["cover"]["front"]
    return {k: f.get(k, L[k]) for k in ("title_top", "title_pt", "subtitle_top", "subtitle_pt", "author_top", "author_pt")}


def band_edge(band: dict, x: float, x0: float, w: float) -> float:
    """How far below the top of the trimmed page the band ends at x, on a panel that starts at x0 and is w wide.
    The edge is lowest in the middle of the panel and rises to `bottom` at its sides."""
    t = (x - x0) / w * 2 - 1
    return band["bottom"] + band.get("dip", 0) * (1 - t * t)


def paint_band(sheet: Image.Image, book: Book, g: "Geometry") -> None:
    """Paint the band across the whole cover: down to its curved edge on each panel, and straight across the spine."""
    band = book.cfg["cover"].get("band")
    if not band:
        return
    ss = 2                                  # drawn at twice the size and scaled down, for a smooth edge
    top = min(g.front_trim[1], g.back_trim[1])
    depth = round((top + band["bottom"] + band.get("dip", 0) + 0.1) * PPI)
    mask = Image.new("L", (sheet.width * ss, depth * ss), 0)
    d = ImageDraw.Draw(mask)
    panels = [(g.front_x, g.front_trim[1])] + ([(g.back_x, g.back_trim[1])] if g.spine or g.back_x != g.front_x else [])
    flat = (top + band["bottom"]) * PPI * ss
    d.rectangle((0, 0, mask.width, flat), fill=255)
    for x0, ty in panels:
        pts = [(x0 * PPI * ss, 0)]
        n = 200
        for i in range(n + 1):
            x = x0 + g.panel_w * i / n
            pts.append((x * PPI * ss, (ty + band_edge(band, x, x0, g.panel_w)) * PPI * ss))
        pts.append(((x0 + g.panel_w) * PPI * ss, 0))
        d.polygon(pts, fill=255)
    mask = mask.resize((sheet.width, depth), Image.LANCZOS)
    sheet.paste(Image.new("RGB", (sheet.width, depth), colour(book, band["color"])), (0, 0), mask)


def text_width(book: Book, text: str, pt: float, bold: bool = True) -> float:
    """The width of one line of type in inches, measured with the book's own font file."""
    f = book.cfg["font"]
    font = ImageFont.truetype(str(book.dir / "fonts" / (f["bold"] if bold else f["regular"])), 200)
    return font.getlength(text) / 200 * pt / 72


def caption_boxes(book: Book, origin: tuple[float, float]) -> list[dict]:
    """The captions of the front panel's small pictures. A caption is centred under its picture, `caption_gap`
    below it, unless the picture gives `caption_y` (inches from the top of the trimmed page). Returns, for each,
    its lines and the box its type covers, in inches from the top-left of the file."""
    f = book.cfg["cover"]["front"]
    pt, gap = f.get("caption_pt", 12), f.get("caption_gap", 0.08)
    lead = pt * 1.12 / 72
    out = []
    for item in f.get("pictures", []):
        lines = item.get("caption")
        if not lines:
            continue
        lines = [lines] if isinstance(lines, str) else list(lines)
        im = Image.open(book.dir / item["art"])
        w, h = im.size
        if "crop" in item:
            x0, y0, x1, y1 = item["crop"]
            w, h = (x1 - x0) * w, (y1 - y0) * h
        cx = origin[0] + item["x"] + item["width"] / 2
        top = origin[1] + (item["caption_y"] if "caption_y" in item else item["y"] + item["width"] * h / w + gap)
        tw = max(text_width(book, l.replace("*", ""), pt) for l in lines)
        out.append({"lines": lines, "cx": cx, "top": top, "pt": pt,
                    "box": (cx - tw / 2, top, cx + tw / 2, top + lead * len(lines))})
    return out


def painted(sheet: Image.Image, base: Image.Image, box: tuple[float, float, float, float]) -> float:
    """The share of a box, given in inches, where the pictures changed the cover. `base` is the cover before any picture."""
    import numpy as np
    px = tuple(round(v * PPI) for v in box)
    a = np.asarray(sheet.crop(px), dtype=np.int16)
    b = np.asarray(base.crop(px), dtype=np.int16)
    return float((np.abs(a - b).max(axis=2) > 22).mean()) if a.size else 0.0


def place(sheet: Image.Image, book: Book, item: dict, origin: tuple[float, float]) -> tuple[float, float, float, float]:
    """Paste one picture. `item` gives art, an optional crop in fractions, width, and x and y in inches from `origin`.
    `erase` is a list of boxes, in fractions of the master, that are painted over with paper before the crop.
    Returns the box it covers in inches from the top-left of the file."""
    im = Image.open(book.dir / item["art"]).convert("RGB")
    for x0, y0, x1, y1 in item.get("erase", []):   # a neighbouring thing the crop cannot leave out, painted over with paper
        ImageDraw.Draw(im).rectangle((round(x0 * im.width), round(y0 * im.height), round(x1 * im.width), round(y1 * im.height)),
                                     fill=book.cfg["colors"]["paper"])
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
    band = c.get("band")
    ink = {k: colour(book, (band or {}).get(k, d)) for k, d in (("title", "blue"), ("accent", "red"), ("text", "blue"))}
    f = c["front"]
    return {
        "font": cfg["font"], "colors": cfg["colors"], "layout": cfg["layout"], "cover": c,
        "ft": front_type(book), "band": band, "ink": ink,
        "sub_color": ink["text"] if band else cfg["colors"]["red"],
        "title_html": "<br/>".join(accent(l) for l in cfg["title_lines"]), "subtitle_html": subtitle,
        "author": html.escape(owner_text(cfg, "author")),
        "back_headline": "<br/>".join(accent(l) for l in c["back"]["headline"]),
        "back_lead": [accent(" ".join(p.split())) for p in c["back"].get("lead", [])],
        "back_body": [accent(" ".join(p.split())) for p in c["back"]["body"]],
        "back_small": [html.escape(" ".join(str(p).split())) for p in c["back"].get("small", [])],
        "caption_color": colour(book, f.get("caption_color", "blue")),
        "bubble": f.get("bubble"), "badge_mark": f.get("badge"),
        "bubble_html": "<br/>".join(html.escape(l) for l in (f.get("bubble") or {}).get("lines", [])),
        "badge_html": "<br/>".join(html.escape(l) for l in (f.get("badge") or {}).get("lines", [])),
        "c": lambda name: colour(book, name),
        "font_dir": (book.dir / "fonts").as_uri(),
        "lang": cfg["language"], "book_title": html.escape(cfg["title"]),
    }


def render(book: Book, g: Geometry, background: Path, out: Path, back: bool) -> None:
    v = cover_vars(book) | {
        "g": g, "bg": background.as_uri(), "back": back,
        "captions": [{"html": "<br/>".join(accent(l) for l in cp["lines"]), "cx": cp["cx"], "top": cp["top"], "pt": cp["pt"]}
                     for cp in caption_boxes(book, g.front_trim)],
        "fx": g.front_trim[0], "fy": g.front_trim[1], "bx": g.back_trim[0], "by": g.back_trim[1],
    }
    doc = ENV.get_template("cover.html.j2").render(**v)
    HTML(string=doc, base_url=str(book.dir)).write_pdf(out, full_fonts=True)


def compose(book: Book, g: Geometry, back: bool) -> tuple[Image.Image, Image.Image, list]:
    """The cover's background: paper, the band if there is one, and the pictures. Returns it, the same sheet
    before any picture was placed, and the boxes of the back panel's pictures."""
    c = book.cfg["cover"]
    sheet = paper_sheet(book, round(g.width * PPI), round(g.height * PPI))
    paint_band(sheet, book, g)
    base = sheet.copy()
    place(sheet, book, c["front"], g.front_trim)
    for item in c["front"].get("pictures", []):   # small pictures from inside the book, around the main one
        place(sheet, book, item, g.front_trim)
    boxes = [place(sheet, book, item, g.back_trim) for item in c["back"].get("pictures", [])] if back else []
    return sheet, base, boxes


def check_front(book: Book, g: Geometry, sheet: Image.Image, base: Image.Image, edge: float, r: checks.Report, name: str) -> None:
    """Checks of the front panel that the print covers and the ebook cover share. `edge` is how far inside the
    trimmed page type must stay."""
    c, ft = book.cfg["cover"], front_type(book)
    L = book.cfg["layout"]
    fx, fy = g.front_trim
    # The pictures must leave the title, the catchphrase and the author line clear.
    # The author line is counted even while the owner has not supplied a name.
    zone = (fx + L["side_margin"], fy + ft["title_top"] - 0.1,
            fx + g.trim_w - L["side_margin"], fy + ft["author_top"] + ft["author_pt"] * 1.3 / 72 + 0.1)
    busy = painted(sheet, base, zone)
    r.ok(busy <= 0.01, f"{name}: the picture leaves the front type clear",
         f"{busy:.1%} of the type area is painted, limit 1%")
    band = c.get("band")
    author = owner_text(book.cfg, "author") or "An Author's Name"
    if band:
        # the lowest line of front type is the author line: under its ends, the band must still be there
        low = ft["author_top"] + ft["author_pt"] * 1.3 / 72
        half = text_width(book, author, ft["author_pt"], bold=False) / 2
        edge_here = band_edge(band, fx + g.trim_w / 2 - half, g.front_x, g.panel_w)
        r.ok(low <= edge_here - 0.05, f"{name}: the title, catchphrase and author line are on the band",
             f"the author line ends {low:.2f} in down, and the band ends {edge_here:.2f} in down under its ends")
    mark = c["front"].get("badge")
    if mark:
        lead, hit = ft["title_pt"] * 1.02 / 72, []
        for i, line in enumerate(book.cfg["title_lines"]):
            top = ft["title_top"] + i * lead
            right = g.trim_w / 2 + text_width(book, line.replace("*", ""), ft["title_pt"]) / 2
            if top < mark["y"] + mark["size"] and top + lead > mark["y"] and right > mark["x"] - 0.1:
                hit.append(line.replace("*", ""))
        r.ok(not hit, f"{name}: the badge is clear of the title", ", ".join(hit))
    inside = (fx + edge, fy + edge, fx + g.trim_w - edge, fy + g.trim_h - edge)

    def within(box):
        return box[0] >= inside[0] - 0.005 and box[1] >= inside[1] - 0.005 and box[2] <= inside[2] + 0.005 and box[3] <= inside[3] + 0.005

    caps = caption_boxes(book, g.front_trim)
    if caps:
        hit = [f"{' '.join(cp['lines'])} ({painted(sheet, base, cp['box']):.0%})" for cp in caps
               if painted(sheet, base, cp["box"]) > 0.02]
        r.ok(not hit, f"{name}: no caption sits on a picture", "; ".join(hit) or f"{len(caps)} captions")
        out = [" ".join(cp["lines"]) for cp in caps if not within(cp["box"])]
        r.ok(not out, f"{name}: captions stay inside the safety margin", "; ".join(out) or f"{edge:.3f} in from the trim")
    marks = []
    if c["front"].get("bubble"):
        b = c["front"]["bubble"]
        pad = b.get("pad", 0.16)
        lines = b["lines"]
        w = max(text_width(book, l, b["pt"]) for l in lines) + 2 * pad
        r.ok(w <= b["width"] + 0.005, f"{name}: the bubble's words fit it", f"{w:.2f} in of {b['width']} in")
        h = len(lines) * b["pt"] * 1.1 / 72 + 2 * pad
        marks.append(("bubble", (fx + b["x"], fy + b["y"], fx + b["x"] + b["width"], fy + b["y"] + h), 0.02))
    if c["front"].get("badge"):
        m = c["front"]["badge"]
        marks.append(("badge", (fx + m["x"], fy + m["y"], fx + m["x"] + m["size"], fy + m["y"] + m["size"]), 0.0))
        w = max(text_width(book, l, m["pt"]) for l in m["lines"])
        r.ok(w <= m["size"] * 0.8, f"{name}: the badge's words fit it", f"{w:.2f} in across a badge of {m['size']} in")
    for what, box, limit in marks:
        share = painted(sheet, base, box)
        r.ok(share <= limit and within(box), f"{name}: the {what} is clear of the pictures and inside the safety margin",
             f"{share:.1%} of it lies on a picture, limit {limit:.0%}")


def build_print_cover(book: Book, name: str, cov: dict, pages: int, out: Path, r: checks.Report) -> Path:
    g = geometry(book, cov, pages)
    c = book.cfg["cover"]
    sheet, base, boxes = compose(book, g, back=True)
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

    L, ft = book.cfg["layout"], front_type(book)
    panel_inset = (g.panel_w - g.trim_w) / 2
    check_front(book, g, sheet, base, max(0.0, g.safety - panel_inset), r, f"{name} cover")
    inset = panel_inset + min(L["side_margin"], ft["title_top"])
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
    band = c.get("band")
    if band:
        # on the band, the back panel's headline and lead must end above the band's edge at the panel's sides
        end = c["back"].get("band_text_bottom")
        r.ok(end is not None and end <= band["bottom"], f"{name} cover: the back panel's band text ends on the band",
             f"`cover.back.band_text_bottom` is {end}, and the band ends {band['bottom']} in down at a panel's sides")
    return pdf


def build_ebook_cover(book: Book, out: Path, r: checks.Report) -> tuple[Path, Path]:
    """The front panel alone, at the trimmed size with no bleed, as a JPEG for the stores and a smaller one for the EPUB."""
    tw, th = book.trim
    g = Geometry(width=tw, height=th, spine=0, back_x=0, front_x=0, panel_w=tw, panel_h=th, panel_y=0,
                 trim_w=tw, trim_h=th, safety=0)
    sheet, base, _ = compose(book, g, back=False)
    if any(book.cfg["cover"]["front"].get(k) for k in ("bubble", "badge")) or caption_boxes(book, (0, 0)):
        check_front(book, g, sheet, base, 0.0, r, "ebook cover")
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
