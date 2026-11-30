"""Build a book: one interior PDF per printer profile, a fixed-layout EPUB 3,
preview images, and a check report.

Usage:
    python3 -m factory.build BOOK [--no-previews]

Outputs go to build/BOOK/ (not tracked). Preview images go to
books/BOOK/previews/ (tracked, small) so they can be seen without building.
The exit code is 1 if any check fails.
"""
from __future__ import annotations

import argparse
import datetime
import html
import shutil
import sys
import zipfile
from pathlib import Path

import yaml
from jinja2 import Environment, FileSystemLoader, StrictUndefined
from PIL import Image, ImageDraw, ImageFilter
from weasyprint import HTML

from . import checks, cover, listing
from .book import NO_KERN, REPO, Book, Page, load, owner_text

TEMPLATES = Path(__file__).parent / "templates"
PROFILES = yaml.safe_load((Path(__file__).parent / "profiles.yaml").read_text())
ENV = Environment(loader=FileSystemLoader(TEMPLATES), undefined=StrictUndefined, autoescape=False)

EPUB_PX = 1700  # page and image size in the ebook: 2.89 MP, under the 3.2 MP cap in the ebook research note


def markup(text: str) -> str:
    """*word* marks the accent colour; (30) at the start becomes the round badge."""
    parts = text.split("*")
    return "".join(
        f'<span class="accent">{html.escape(p)}</span>' if i % 2 else html.escape(p)
        for i, p in enumerate(parts)
    )


def common_vars(book: Book) -> dict:
    cfg = book.cfg
    title_lines = [markup(l) for l in cfg["title_lines"]]
    badge, _, rest = cfg["subtitle"].partition(" ")
    subtitle = f'<span class="badge">{html.escape(badge)}</span>{html.escape(rest)}' if badge.isdigit() else html.escape(cfg["subtitle"])
    return {
        "font": cfg["font"], "colors": cfg["colors"], "layout": cfg["layout"], "chart": chart_layout(book),
        "no_kern": NO_KERN,
        "title_html": "<br/>".join(title_lines), "subtitle_html": subtitle,
        "author": html.escape(owner_text(cfg, "author")),
    }


def chart_layout(book: Book) -> dict:
    """Sizes of a chart page, from `layout.chart` in book.yaml, with the column width worked out."""
    c = dict(book.cfg["layout"].get("chart") or {"margin": 0.6, "top": 2.2, "cols": 3, "row_h": 1.15, "thumb": 1.0,
                                                 "text_x": 1.1, "badge": 0.36, "badge_pt": 13, "badge_y": 0.12,
                                                 "star": 0.5, "star_gap": 0.1, "name_y": 0.62, "name_pt": 11.5})
    c["col_w"] = (book.trim[0] - 2 * c["margin"]) / c["cols"]
    return c


def body_style(u, pt):
    """Inline CSS for a text page that sets its own body size or position."""
    def style(o: dict) -> str:
        css = []
        if "body_pt" in o:
            css.append(f"font-size: {pt(o['body_pt'])}")
        if "body_top" in o:
            css.append(f"top: {u(o['body_top'])}")
        if "body_margin" in o:
            css.append(f"left: {u(o['body_margin'])}; right: {u(o['body_margin'])}")
        if "body_leading" in o:
            css.append(f"line-height: {o['body_leading']}")
        if "body_align" in o:
            css.append(f"text-align: {o['body_align']}")
        return "; ".join(css)
    return style


def chart_art(book: Book, page: Page, out: Path) -> Path:
    """The page image of a chart page: the book's paper with one small picture per lesson, cut from the masters.
    The pictures fade into the paper at their edges, as on the cover. Numbers, names and stars are type, set on top."""
    c, px = chart_layout(book), book.cfg["art"]["master_px"]
    ppi = px / (book.trim[0] + 0.25)
    sheet = Image.open(book.cfg["art"]["paper"]).convert("RGB").resize((px, px), Image.LANCZOS)
    side = round(c["thumb"] * ppi)
    for i, cell in enumerate(page.cells):
        im = Image.open(cell["art"]).convert("RGB")
        x0, y0, x1, y1 = cell["crop"]
        im = im.crop((round(x0 * im.width), round(y0 * im.height), round(x1 * im.width), round(y1 * im.height)))
        im.thumbnail((side, side), Image.LANCZOS)
        mask = Image.new("L", im.size, 0)
        f = max(6, side // 14)
        ImageDraw.Draw(mask).rectangle((f, f, im.width - f, im.height - f), fill=255)
        mask = mask.filter(ImageFilter.GaussianBlur(f / 2.5))
        x = (0.125 + c["margin"] + (i % c["cols"]) * c["col_w"]) * ppi + (side - im.width) / 2
        y = (0.125 + c["top"] + (i // c["cols"]) * c["row_h"]) * ppi + (c["row_h"] * ppi - im.height) / 2
        sheet.paste(im, (round(x), round(y)), mask)
    dest = out / f"chart-page-{page.number:03}.jpg"
    sheet.save(dest, "JPEG", quality=92, subsampling=0)
    return dest


def picture_art(book: Book, page: Page, out: Path) -> Path:
    """The page image of a puzzles page that carries small pictures: the book's paper with each picture cut
    from a master and faded into the paper at its edges. `x`, `y` and `width` are inches on the trimmed page."""
    px = book.cfg["art"]["master_px"]
    ppi = px / (book.trim[0] + 0.25)
    sheet = Image.open(book.cfg["art"]["paper"]).convert("RGB").resize((px, px), Image.LANCZOS)
    for pic in page.pictures:
        im = Image.open(pic["art"]).convert("RGB")
        x0, y0, x1, y1 = pic["crop"]
        im = im.crop((round(x0 * im.width), round(y0 * im.height), round(x1 * im.width), round(y1 * im.height)))
        w = round(pic["width"] * ppi)
        im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
        f = max(8, w // 12)
        mask = Image.new("L", im.size, 0)
        ImageDraw.Draw(mask).rectangle((f, f, im.width - f, im.height - f), fill=255)
        mask = mask.filter(ImageFilter.GaussianBlur(f / 2.5))
        sheet.paste(im, (round((0.125 + pic["x"]) * ppi), round((0.125 + pic["y"]) * ppi)), mask)
    dest = out / f"puzzles-page-{page.number:03}.jpg"
    sheet.save(dest, "JPEG", quality=92, subsampling=0)
    return dest


def padded_pages(book: Book) -> list[Page]:
    """Printers need an even page count; add a blank paper page if the count is odd."""
    pages = list(book.pages)
    if len(pages) % 2:
        blank = Page(kind="blank", source="(padding)", art=book.cfg["art"]["paper"])
        blank.number = len(pages) + 1
        pages.append(blank)
    return pages


def art_for(book: Book, page: Page) -> Path | None:
    """Text-only pages sit on the blank paper image of the book's style (or the book's own) so every page has the same paper."""
    return page.art or book.cfg["art"]["paper"]


# ---------------------------------------------------------------- print PDF

def build_pdf(book: Book, profile_name: str, out: Path) -> Path:
    prof = PROFILES[profile_name]
    tw, th = book.trim
    b = prof["bleed"]
    inside = b if "inside" in prof["bleed_edges"] else 0
    v = common_vars(book) | {
        "u": lambda x: f"{x:.4f}in", "pt": lambda x: f"{x:.2f}pt",
        "page_w": tw + b + inside, "page_h": th + 2 * b,
        "trim_w": tw, "trim_h": th, "trim_top": b,
        "trim_left_recto": inside,   # bind edge is on the left of a right-hand page
        "trim_left_verso": b,        # outside edge is on the left of a left-hand page
        "art_bleed": b, "font_dir": (book.dir / "fonts").as_uri(),
    }
    v["body_style"] = body_style(v["u"], v["pt"])
    css = ENV.get_template("layout.css.j2").render(**v)
    css += f"\n@page {{ size: {v['page_w']}in {v['page_h']}in; margin: 0; }}\n.page {{ break-after: page; }}\n"
    page_t = ENV.get_template("page.html.j2")
    sections = []
    for p in padded_pages(book):
        art = art_for(book, p)
        inner = page_t.render(page=p, art_src=art.as_uri() if art else None, **v)
        sections.append(f'<section class="page {p.side}">{inner}</section>')
    doc = (
        f'<!doctype html><html lang="{book.cfg["language"]}"><head><meta charset="utf-8"/>'
        f'<title>{html.escape(book.cfg["title"])}</title><style>{css}</style></head>'
        f'<body>{"".join(sections)}</body></html>'
    )
    pdf = out / f"{book.name}-interior-{profile_name}.pdf"
    HTML(string=doc, base_url=str(book.dir)).write_pdf(pdf, full_fonts=True)
    return pdf


# --------------------------------------------------------------------- EPUB

XHTML = (
    '<?xml version="1.0" encoding="utf-8"?>\n<!DOCTYPE html>\n'
    '<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" lang="{lang}" xml:lang="{lang}">'
    '<head><meta charset="utf-8"/><title>{title}</title>{head}</head><body{cls}>{body}</body></html>\n'
)


def ebook_image(master: Path, dest: Path, book: Book) -> None:
    """The ebook has no bleed: crop the master to the trimmed page, then downscale."""
    im = Image.open(master).convert("RGB")
    tw, _ = book.trim
    bleed_px = round(im.width * 0.125 / (tw + 0.25))
    im = im.crop((bleed_px, bleed_px, im.width - bleed_px, im.height - bleed_px))
    im.resize((EPUB_PX, EPUB_PX), Image.LANCZOS).save(dest, "JPEG", quality=85)


def build_epub(book: Book, out: Path, cover_image: Path | None = None) -> Path:
    cfg = book.cfg
    tw, th = book.trim
    ppi = EPUB_PX / tw
    root = out / "epub"
    shutil.rmtree(root, ignore_errors=True)
    o = root / "OEBPS"
    (root / "META-INF").mkdir(parents=True)
    (o / "images").mkdir(parents=True)
    (o / "fonts").mkdir()
    for f in (cfg["font"]["bold"], cfg["font"]["regular"]):
        shutil.copy(book.dir / "fonts" / f, o / "fonts" / f)

    v = common_vars(book) | {
        "u": lambda x: f"{x * ppi:.1f}px", "pt": lambda x: f"{x / 72 * ppi:.1f}px",
        "page_w": tw, "page_h": th, "trim_w": tw, "trim_h": th,
        "trim_top": 0, "trim_left_recto": 0, "trim_left_verso": 0,
        "art_bleed": 0, "font_dir": "fonts",
    }
    v["body_style"] = body_style(v["u"], v["pt"])
    (o / "style.css").write_text(ENV.get_template("layout.css.j2").render(**v))
    (root / "mimetype").write_text("application/epub+zip")
    (root / "META-INF/container.xml").write_text(
        '<?xml version="1.0"?>\n<container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container">'
        '<rootfiles><rootfile full-path="OEBPS/package.opf" media-type="application/oebps-package+xml"/></rootfiles></container>\n'
    )

    page_t = ENV.get_template("page.html.j2")
    head = (
        f'<meta name="viewport" content="width={EPUB_PX}, height={EPUB_PX}"/>'
        '<link rel="stylesheet" type="text/css" href="style.css"/>'
    )
    manifest, spine, nav, images = [], [], [], {}
    if cover_image:
        # The cover image is declared, with no cover page of its own: Kindle asks for no HTML cover page.
        shutil.copy(cover_image, o / "images" / "cover.jpg")
        manifest.append('<item id="cover" href="images/cover.jpg" media-type="image/jpeg" properties="cover-image"/>')
    for p in book.pages:
        art = art_for(book, p)
        src = None
        if art:
            if art not in images:
                images[art] = f"images/img-{len(images) + 1:03}.jpg"
                ebook_image(art, o / images[art], book)
                manifest.append(f'<item id="img{len(images)}" href="{images[art]}" media-type="image/jpeg"/>')
            src = images[art]
        name = f"page-{p.number:03}.xhtml"
        label = p.nav_label or p.headline_plain or f"Page {p.number}"
        (o / name).write_text(XHTML.format(
            lang=cfg["language"], title=html.escape(label), head=head,
            cls=f' class="page {p.side}"', body=page_t.render(page=p, art_src=src, **v),
        ))
        svg = ' properties="svg"' if p.kind == "chart" else ""   # the stars are inline SVG
        manifest.append(f'<item id="p{p.number}" href="{name}" media-type="application/xhtml+xml"{svg}/>')
        spread = "page-spread-right" if p.side == "recto" else "page-spread-left"
        spine.append(f'<itemref idref="p{p.number}" properties="{spread}"/>')
        if p.nav_label:
            nav.append(f'<li><a href="{name}">{html.escape(p.nav_label)}</a></li>')

    (o / "nav.xhtml").write_text(XHTML.format(
        lang=cfg["language"], title="Contents", head="", cls="",
        body=f'<nav epub:type="toc"><h1>Contents</h1><ol>{"".join(nav)}</ol></nav>',
    ))
    modified = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    (o / "package.opf").write_text(
        '<?xml version="1.0" encoding="utf-8"?>\n'
        f'<package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="uid" xml:lang="{cfg["language"]}" '
        'prefix="rendition: http://www.idpf.org/vocab/rendition/# schema: http://schema.org/ '
        'ibooks: http://vocabulary.itunes.apple.com/rdf/ibooks/vocabulary-extensions-1.0/">\n'
        '<metadata xmlns:dc="http://purl.org/dc/elements/1.1/">\n'
        f'<dc:identifier id="uid">{html.escape(cfg["identifier"])}</dc:identifier>\n'
        f'<dc:title>{html.escape(cfg["title"])}</dc:title>\n<dc:language>{cfg["language"]}</dc:language>\n'
        f'<meta property="dcterms:modified">{modified}</meta>\n'
        '<meta property="rendition:layout">pre-paginated</meta>\n'
        '<meta property="rendition:orientation">auto</meta>\n<meta property="rendition:spread">auto</meta>\n'
        '<meta property="ibooks:specified-fonts">true</meta>\n'
        f'<meta name="original-resolution" content="{EPUB_PX}x{EPUB_PX}"/>\n<meta name="book-type" content="children"/>\n'
        + ('<meta name="cover" content="cover"/>\n' if cover_image else "") +
        '<meta property="schema:accessMode">textual</meta>\n<meta property="schema:accessMode">visual</meta>\n'
        '<meta property="schema:accessModeSufficient">textual,visual</meta>\n'
        '<meta property="schema:accessibilityFeature">alternativeText</meta>\n'
        '<meta property="schema:accessibilityHazard">none</meta>\n'
        '<meta property="schema:accessibilitySummary">Fixed-layout picture book. All text is live text, '
        'and every illustration has a text alternative.</meta>\n'
        '</metadata>\n<manifest>\n'
        '<item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/>\n'
        '<item id="css" href="style.css" media-type="text/css"/>\n'
        + "".join(f'<item id="font{i}" href="fonts/{f}" media-type="font/ttf"/>\n'
                  for i, f in enumerate((cfg["font"]["bold"], cfg["font"]["regular"])))
        + "\n".join(manifest) + "\n</manifest>\n<spine>\n" + "\n".join(spine) + "\n</spine>\n</package>\n"
    )
    epub = out / f"{book.name}.epub"
    with zipfile.ZipFile(epub, "w") as z:
        z.write(root / "mimetype", "mimetype", compress_type=zipfile.ZIP_STORED)  # must be first and uncompressed
        for f in sorted(root.rglob("*")):
            if f.is_file() and f.name != "mimetype":
                z.write(f, f.relative_to(root).as_posix(), compress_type=zipfile.ZIP_DEFLATED)
    return epub


# ----------------------------------------------------------------- previews

def build_previews(book: Book, pdf: Path, profile_name: str, out: Path) -> list[Path]:
    """Render the PDF, crop each page to its trim, and pair pages into reader spreads."""
    prof = PROFILES[profile_name]
    dpi = 100
    raw = out / "pages"
    shutil.rmtree(raw, ignore_errors=True)
    raw.mkdir()
    checks.run("pdftoppm", "-r", str(dpi), "-png", str(pdf), str(raw / "p"))
    tw, th = book.trim
    b = round(prof["bleed"] * dpi)
    inside = b if "inside" in prof["bleed_edges"] else 0
    w, h = round(tw * dpi), round(th * dpi)
    trimmed = []
    for i, f in enumerate(sorted(raw.glob("p-*.png")), 1):
        left = inside if i % 2 else b
        trimmed.append(Image.open(f).convert("RGB").crop((left, b, left + w, b + h)))

    dest = book.dir / "previews"
    for old in dest.glob("spread-*.jpg"):
        old.unlink()
    dest.mkdir(exist_ok=True)
    pairs = [(None, trimmed[0])] + [
        (trimmed[i], trimmed[i + 1] if i + 1 < len(trimmed) else None) for i in range(1, len(trimmed), 2)
    ]
    files = []
    for n, (l, r) in enumerate(pairs, 1):
        sheet = Image.new("RGB", (2 * w + 2, h), "#d9d4cb")
        if l:
            sheet.paste(l, (0, 0))
        if r:
            sheet.paste(r, (w + 2, 0))
        f = dest / f"spread-{n:02}.jpg"
        sheet.save(f, "JPEG", quality=82)
        files.append(f)

    # one overview image with every spread, small
    cols, tile_w = 2, 800
    tile_h = round(tile_w * h / (2 * w + 2))
    rows = -(-len(files) // cols)
    gap = 20
    sheet = Image.new("RGB", (cols * tile_w + (cols + 1) * gap, rows * tile_h + (rows + 1) * gap), "#55514b")
    for i, f in enumerate(files):
        im = Image.open(f).resize((tile_w, tile_h), Image.LANCZOS)
        sheet.paste(im, (gap + (i % cols) * (tile_w + gap), gap + (i // cols) * (tile_h + gap)))
    overview = dest / "contact-sheet.jpg"
    sheet.save(overview, "JPEG", quality=82)
    return files + [overview]


# --------------------------------------------------------------------- main

def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("book")
    ap.add_argument("--no-previews", action="store_true")
    a = ap.parse_args()

    book = load(a.book)
    out = REPO / "build" / book.name
    out.mkdir(parents=True, exist_ok=True)
    report = checks.Report()
    for p in book.pages:
        if p.kind == "chart" and all(c["art"].exists() for c in p.cells):
            p.art = chart_art(book, p, out)
        if p.kind == "puzzles" and p.pictures and all(c["art"].exists() for c in p.pictures):
            p.art = picture_art(book, p, out)

    checks.check_sources(book, report)
    missing = [p.source for p in book.pages if p.art and not p.art.exists()]
    if missing:
        report.write(out / "checks.txt")
        sys.exit("Cannot build: master artwork missing for " + ", ".join(missing))

    pdfs = {}
    for name in book.cfg["printers"]:
        pdfs[name] = build_pdf(book, name, out)
        checks.check_pdf(book, pdfs[name], PROFILES[name], name, report)
    covers, cover_inside = [], None
    if book.cfg.get("cover"):
        pages = len(padded_pages(book))
        for name in book.cfg["printers"]:
            covers.append(cover.build_print_cover(book, name, PROFILES["covers"][name], pages, out, report))
        store, cover_inside = cover.build_ebook_cover(book, out, report)
        covers.append(store)
    epub = build_epub(book, out, cover_inside)
    checks.check_epub(epub, report)
    if not a.no_previews:
        first = book.cfg["printers"][0]
        build_previews(book, pdfs[first], first, out)
        for f in covers:  # small images of the covers, beside the spreads
            dest = book.dir / "previews" / (f.stem.replace(book.name + "-", "") + ".jpg")
            if f.suffix == ".pdf":
                checks.run("pdftoppm", "-r", "60", "-jpeg", "-singlefile", str(f), str(dest.with_suffix("")))
            else:
                Image.open(f).resize((850, 850), Image.LANCZOS).save(dest, "JPEG", quality=82)

    first = book.cfg["printers"][0]   # the store listing, if the book has one: checked, and written out with its pictures
    listed = listing.build(book, pdfs[first], PROFILES[first], out, report, previews=not a.no_previews)

    report.write(out / "checks.txt")
    print(report.text())
    for f in list(pdfs.values()) + covers + [epub] + listed[:1]:
        print(f"built {f.relative_to(REPO)}  {f.stat().st_size / 1e6:.1f} MB")
    sys.exit(1 if report.failed else 0)


if __name__ == "__main__":
    main()
