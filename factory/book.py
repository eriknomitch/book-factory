"""Load a book folder into a flat list of pages.

A book is `books/<name>/book.yaml` plus one folder per lesson under `lessons/`
and one YAML file per front or back matter page under `matter/`.
"""
from __future__ import annotations

import html
import re
from dataclasses import dataclass, field
from pathlib import Path

import yaml

REPO = Path(__file__).resolve().parent.parent


@dataclass
class Page:
    kind: str                 # "lesson", "title", "text" or "blank"
    source: str               # where the page comes from, for error messages
    headline: list[str] = field(default_factory=list)   # lines, *word* marks the accent colour
    caption: list[str] = field(default_factory=list)    # lines, at most two
    headline_pt: float | None = None                    # set only where a saying is too long for the book's size
    body: list[str] = field(default_factory=list)       # paragraphs of a text page
    small: list[str] = field(default_factory=list)      # small print at the foot of a text page
    write_in: str | None = None                         # a label with a line to write on, e.g. "This book belongs to"
    alt: str = ""
    art: Path | None = None   # master image, or None for a text-only page
    nav_label: str | None = None
    number: int = 0           # 1-based, filled in by load()

    @property
    def side(self) -> str:
        """Page 1 is a right-hand page, so odd pages are recto."""
        return "recto" if self.number % 2 else "verso"

    @property
    def headline_html(self) -> str:
        return "<br/>".join(accent(line) for line in self.headline)

    @property
    def caption_html(self) -> str:
        return "<br/>".join(html.escape(line) for line in self.caption)

    @property
    def body_html(self) -> list[str]:
        return [accent(para) for para in self.body]

    @property
    def small_html(self) -> list[str]:
        return [html.escape(line) for line in self.small]

    @property
    def headline_plain(self) -> str:
        return " ".join(l.replace("*", "") for l in self.headline)


@dataclass
class Book:
    name: str
    dir: Path
    cfg: dict
    pages: list[Page]

    @property
    def trim(self) -> tuple[float, float]:
        return float(self.cfg["trim"]["width"]), float(self.cfg["trim"]["height"])


def accent(text: str) -> str:
    """Escape text for HTML; *word* is set in the accent colour."""
    return "".join(
        f'<span class="accent">{html.escape(p)}</span>' if i % 2 else html.escape(p)
        for i, p in enumerate(text.split("*"))
    )


def _lines(text: str | None) -> list[str]:
    return [l.strip() for l in (text or "").strip().splitlines() if l.strip()]


def _paragraphs(value) -> list[str]:
    """A YAML list of paragraphs, each folded to one line."""
    return [" ".join(str(v).split()) for v in (value or []) if str(v).strip()]


def owner_text(cfg: dict, key: str) -> str:
    """Text only the owner can supply (author, copyright line, dedication). Empty until they do."""
    return str((cfg.get("owner") or {}).get(key) or "").strip()


def lesson_pages(d: Path, slug: str) -> list[Page]:
    ldir = d / "lessons" / slug
    lesson = yaml.safe_load((ldir / "lesson.yaml").read_text())
    pages = []
    for part in ("trick", "benefit"):
        p = lesson[part]
        pages.append(Page(
            kind="lesson", source=f"lessons/{slug}:{part}",
            headline=_lines(p["headline"]), caption=_lines(p.get("caption")),
            headline_pt=p.get("headline_pt"),
            alt=" ".join(p.get("alt", "").split()), art=ldir / p["art"],
            nav_label=lesson["title"] if part == "trick" else None,
        ))
    return pages


def matter_page(d: Path, cfg: dict, entry: str) -> Page:
    m = yaml.safe_load((d / "matter" / f"{entry}.yaml").read_text())
    return Page(
        kind=m["template"], source=f"matter/{entry}",
        headline=_lines(m.get("headline", "")), caption=_lines(m.get("caption")),
        headline_pt=m.get("headline_pt"),
        body=_paragraphs(m.get("body")), write_in=m.get("write_in"),
        # owner_small names the owner's lines that are printed here once they exist
        small=[t for t in (owner_text(cfg, k) for k in m.get("owner_small", [])) if t] + _paragraphs(m.get("small")),
        alt=" ".join(m.get("alt", "").split()),
        art=(d / "matter" / m["art"]) if m.get("art") else None,
        nav_label=m.get("nav_label", cfg["title"] if m["template"] == "title" else None),
    )


def load(name: str) -> Book:
    d = REPO / "books" / name
    cfg = yaml.safe_load((d / "book.yaml").read_text())
    pages: list[Page] = []
    for entry in cfg["pages"]:
        if isinstance(entry, dict) and "lesson" in entry:
            pages += lesson_pages(d, entry["lesson"])
        else:
            pages.append(matter_page(d, cfg, entry))
    for i, p in enumerate(pages, 1):
        p.number = i
    return Book(name=name, dir=d, cfg=cfg, pages=pages)


def page_for(book: Book, target: str) -> Page:
    """The page for lessons/SLUG:trick, lessons/SLUG:benefit or matter/NAME, whether or not it is in the page order yet."""
    path, _, part = target.partition(":")
    if part:
        return next(p for p in lesson_pages(book.dir, path.split("/", 1)[1]) if p.source == target)
    return matter_page(book.dir, book.cfg, path.split("/", 1)[1])


def slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
