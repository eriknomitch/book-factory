"""A book's store listing: the words a shop shows beside the cover, and the pictures under them (ADR 0041).

A listing is `books/<book>/listing.yaml`. The build reads it, checks it against the store's limits in
`stores` in factory/profiles.yaml, and writes to `build/<book>/listing/`:

    listing.md         every field in the order the store's setup page asks for it, ready to paste
    description.html   the description alone, as the store takes it
    <name>.jpg         one image per entry of `images`, cut from the built pages, for the product page

A listing changes nothing in the book. The title and the subtitle are not in it: they come from book.yaml,
because the store requires them to match the cover. The price and the categories are the owner's to decide:
a listing holds recommendations for them, and listing.md prints them as such.

    python3 -m factory.build <book>     builds the listing with the book
"""
from __future__ import annotations

import html
import re
from pathlib import Path

import yaml
from PIL import Image, ImageDraw, ImageFont

from . import checks
from .book import Book, owner_text

STORES = yaml.safe_load((Path(__file__).parent / "profiles.yaml").read_text())["stores"]
TAG = re.compile(r"</?([a-zA-Z0-9]+)[^>]*>")


def load(book: Book) -> dict | None:
    f = book.dir / "listing.yaml"
    return yaml.safe_load(f.read_text()) if f.exists() else None


def plain(text: str) -> str:
    """The description as a shopper reads it: tags out, entities back to characters."""
    return html.unescape(TAG.sub("", text))


def description_html(listing: dict) -> str:
    """The description on one line per block, as the store's field takes it."""
    return "\n".join(l.strip() for l in listing["description"].strip().splitlines() if l.strip())


def check(book: Book, listing: dict, r: checks.Report) -> None:
    S = STORES[listing.get("store", "kdp")]
    title, sub = book.cfg["title"], book.cfg.get("subtitle", "")
    n = len(title) + len(sub)
    r.ok(n <= S["title_subtitle_max"], "listing: title and subtitle fit the store's field",
         f"{n} characters, limit {S['title_subtitle_max']}")
    d = description_html(listing)
    r.ok(0 < len(d) <= S["description_max"], "listing: the description fits the store's field",
         f"{len(d)} characters with its tags, limit {S['description_max']}")
    bad = sorted({t.lower() for t in TAG.findall(d)} - set(S["description_tags"]))
    r.ok(not bad, "listing: the description uses only tags the store accepts", ", ".join(bad))
    opened = [t.lower() for t in re.findall(r"<([a-zA-Z0-9]+)[^>/]*>", d) if t.lower() != "br"]
    closed = [t.lower() for t in re.findall(r"</([a-zA-Z0-9]+)>", d)]
    r.ok(sorted(opened) == sorted(closed), "listing: every tag in the description is closed",
         f"{len(opened)} opened, {len(closed)} closed")
    kw = [str(k) for k in listing.get("keywords", [])]
    r.ok(0 < len(kw) <= S["keywords_max"], "listing: no more keywords than the store takes",
         f"{len(kw)} of {S['keywords_max']}")
    long = [k for k in kw if len(k) > S["keyword_chars_max"]]
    r.ok(not long, "listing: each keyword fits its field", "; ".join(f"{k} ({len(k)})" for k in long)
         or f"limit {S['keyword_chars_max']} characters")
    # a keyword that is already in the title or subtitle is a keyword wasted
    heading = f"{title} {sub}".lower()
    wasted = [k for k in kw if k.lower() in heading]
    r.ok(not wasted, "listing: no keyword repeats the title", "; ".join(wasted))
    cats = listing.get("categories", {}).get("recommended", [])
    r.ok(len(cats) <= S["categories_max"], "listing: no more categories than the store takes",
         f"{len(cats)} of {S['categories_max']}")
    said = " ".join([plain(d)] + kw).lower()
    claims = [c for c in S["claims_not_allowed"] if c in said]
    r.ok(not claims, "listing: no claim the store's rules forbid", ", ".join(claims))
    # what the description says the book has must be what the book has
    pages = len(book.pages) + len(book.pages) % 2
    counts = [int(m) for m in re.findall(r"(\d+) pages", plain(d))]
    r.ok(all(c == pages for c in counts), "listing: the page count in the description is the book's",
         f"says {counts}, the book has {pages}")
    w, h = book.trim
    sizes = re.findall(r"([\d.]+) x ([\d.]+) in", plain(d))
    r.ok(all(float(a) == w and float(b) == h for a, b in sizes), "listing: the size in the description is the book's",
         f"says {sizes}, the book is {w} x {h} in")
    age = listing.get("age")
    if age:
        back = " ".join(str(s) for s in book.cfg.get("cover", {}).get("back", {}).get("small", []))
        nums = [int(x) for x in re.findall(r"\d+", back)]
        r.ok(not nums or nums[:2] == [age["min"], age["max"]], "listing: the age range is the cover's",
             f"listing {age['min']} to {age['max']}, cover says \"{back}\"")


def page_image(pdf: Path, number: int, book: Book, prof: dict, px: int, out: Path) -> Image.Image:
    """One page of the interior PDF, trimmed, px wide."""
    tw, th = book.trim
    dpi = max(72, round(px / tw * 1.5))
    stem = out / f"page-{number}"
    checks.run("pdftoppm", "-r", str(dpi), "-png", "-singlefile", "-f", str(number), "-l", str(number), str(pdf), str(stem))
    im = Image.open(stem.with_suffix(".png")).convert("RGB")
    b = round(prof["bleed"] * dpi)
    left = (b if "inside" in prof["bleed_edges"] else 0) if number % 2 else b
    im = im.crop((left, b, left + round(tw * dpi), b + round(th * dpi)))
    stem.with_suffix(".png").unlink()
    return im.resize((px, round(px * th / tw)), Image.LANCZOS)


def number_of(book: Book, source: str) -> int:
    for p in book.pages:
        if p.source == source:
            return p.number
    raise ValueError(f"listing.yaml names a page the book does not have: {source}")


def make_image(book: Book, spec: dict, pdf: Path, prof: dict, out: Path) -> Path:
    """`page`: one page. `spread`: two facing pages on paper. `banner`: a headline on the book's colour beside pages."""
    W, H = spec["size"]
    colors = book.cfg["colors"]
    canvas = Image.new("RGB", (W, H), colors["paper"])
    pages = [number_of(book, s) for s in ([spec["page"]] if "page" in spec else spec["pages"])]
    kind = spec["kind"]
    if kind == "page":
        im = page_image(pdf, pages[0], book, prof, min(W, H), out)
        canvas.paste(im, ((W - im.width) // 2, (H - im.height) // 2))
    elif kind == "spread":
        side = min(W // 2, H)
        for i, n in enumerate(pages[:2]):
            canvas.paste(page_image(pdf, n, book, prof, side, out), (W // 2 - side + i * side, (H - side) // 2))
    elif kind == "banner":
        side = H
        text_w = W - side * len(pages)
        ImageDraw.Draw(canvas).rectangle((0, 0, text_w, H), fill=colors[spec.get("color", "blue")])
        for i, n in enumerate(pages):
            canvas.paste(page_image(pdf, n, book, prof, side, out), (text_w + i * side, 0))
        font_file = str(book.dir / "fonts" / book.cfg["font"]["bold"])
        lines = spec["headline"]
        size = spec.get("pt", 64)
        while size > 20:   # the largest size at which every line fits the text panel
            font = ImageFont.truetype(font_file, size)
            if max(font.getlength(l.replace("*", "")) for l in lines) <= text_w * 0.84:
                break
            size -= 2
        d = ImageDraw.Draw(canvas)
        lead = round(size * 1.15)
        y = (H - lead * len(lines)) // 2
        for line in lines:
            x = (text_w - font.getlength(line.replace("*", ""))) / 2
            for i, part in enumerate(line.split("*")):     # *word* takes the accent colour, as elsewhere
                d.text((x, y), part, font=font, fill=colors["yellow" if i % 2 else "paper"])
                x += font.getlength(part)
            y += lead
    else:
        raise ValueError(f"listing.yaml: unknown kind of image: {kind}")
    f = out / f"{spec['name']}.jpg"
    canvas.save(f, "JPEG", quality=90)
    return f


def markdown(book: Book, listing: dict, images: list[tuple[dict, Path]]) -> str:
    """Every field of the listing in the order the store's setup page asks for it."""
    cfg = book.cfg
    kw = listing.get("keywords", [])
    L = [f"# Store listing: {cfg['title']}", "",
         "Written by the build from `listing.yaml`. Paste each field into the store's setup page.",
         "Fields marked **the owner decides** hold a recommendation, and fields marked **the owner's words** are empty until the owner writes them.", "",
         "## Book details", "",
         "| Field | Value |", "|---|---|",
         f"| Language | {cfg['language']} |",
         f"| Title | {cfg['title']} |",
         f"| Subtitle | {cfg.get('subtitle', '')} |",
         f"| Series | {listing.get('series') or 'None'} |",
         f"| Author | {owner_text(cfg, 'author') or '**the owner’s words**'} |"]
    age = listing.get("age")
    if age:
        L.append(f"| Reading age | {age['min']} to {age['max']} |")
    if listing.get("grade"):
        L.append(f"| US grade range | {listing['grade']['min']} to {listing['grade']['max']} |")
    L += ["", "## Description", "", "```html", description_html(listing), "```", "",
          f"{len(description_html(listing))} characters with its tags.", ""]
    if "ai_line" in listing:
        L += ["A line about how the pictures were made (**the owner's words**, ADR 0015): "
              + (f"\"{listing['ai_line']}\"" if listing["ai_line"] else "not written yet. Where a store requires it in the description, it is added at the end."), ""]
    L += ["## Keywords", ""] + [f"{i}. {k}" for i, k in enumerate(kw, 1)] + [""]
    cats = listing.get("categories", {})
    L += ["## Categories (the owner decides)", "", cats.get("note", ""), ""] + [f"- {c}" for c in cats.get("recommended", [])] + [""]
    price = listing.get("price", {})
    if price:
        L += ["## Price (the owner decides)", "", "| Format | Recommended | Why |", "|---|---|---|"]
        L += [f"| {p['format']} | {p['recommended']} | {p['why']} |" for p in price.get("formats", [])] + [""]
    if listing.get("author_bio") is not None:
        L += ["## About the author (the owner's words)", "", listing["author_bio"] or "Not written yet.", ""]
    if listing.get("aplus"):
        L += ["## Product page pictures (A+ Content)", "",
              "Each module is one row under the description. The image files are beside this file.", "",
              "| # | Module | Image | Headline | Text |", "|---|---|---|---|---|"]
        files = {s["name"]: f.name for s, f in images}
        for i, m in enumerate(listing["aplus"], 1):
            imgs = ", ".join(f"`{files.get(n, n + '.jpg')}`" for n in m.get("images", []))
            L.append(f"| {i} | {m['module']} | {imgs} | {m.get('headline', '')} | {' '.join(str(m.get('text', '')).split())} |")
        L.append("")
    return "\n".join(L)


def build(book: Book, pdf: Path, prof: dict, out: Path, r: checks.Report, previews: bool) -> list[Path]:
    listing = load(book)
    if listing is None:
        return []
    check(book, listing, r)
    dest = out / "listing"
    dest.mkdir(exist_ok=True)
    S = STORES[listing.get("store", "kdp")]
    images = []
    for spec in listing.get("images", []):
        f = make_image(book, spec, pdf, prof, dest)
        images.append((spec, f))
        mb = f.stat().st_size / 1e6
        r.ok(mb <= S["image_mb_max"], f"listing: image {spec['name']} is under the store's size limit",
             f"{mb:.2f} MB, limit {S['image_mb_max']} MB")
    named = {s["name"] for s, _ in images}
    missing = [n for m in listing.get("aplus", []) for n in m.get("images", []) if n not in named]
    r.ok(not missing, "listing: every picture a module names is made", ", ".join(missing))
    (dest / "description.html").write_text(description_html(listing) + "\n")
    (dest / "listing.md").write_text(markdown(book, listing, images))
    if previews and images:   # one sheet of the listing's pictures, beside the book's other previews
        tiles = [Image.open(f) for _, f in images]
        h = 300
        tiles = [t.resize((round(t.width * h / t.height), h), Image.LANCZOS) for t in tiles]
        gap, row_w = 16, 1600
        rows, row = [], []
        for t in tiles:
            if row and sum(x.width + gap for x in row) + t.width > row_w:
                rows.append(row)
                row = []
            row.append(t)
        rows.append(row)
        sheet = Image.new("RGB", (row_w + 2 * gap, len(rows) * (h + gap) + gap), "#55514b")
        for j, row in enumerate(rows):
            x = gap
            for t in row:
                sheet.paste(t, (x, gap + j * (h + gap)))
                x += t.width + gap
        (book.dir / "previews").mkdir(exist_ok=True)
        sheet.save(book.dir / "previews" / "listing-images.jpg", "JPEG", quality=82)
    return [dest / "listing.md"] + [f for _, f in images]
