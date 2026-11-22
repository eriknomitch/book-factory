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
    kind: str                 # "lesson", "title" or "blank"
    source: str               # where the page comes from, for error messages
    headline: list[str] = field(default_factory=list)   # lines, *word* marks the accent colour
    caption: str | None = None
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
        lines = []
        for line in self.headline:
            parts = line.split("*")
            lines.append("".join(
                f'<span class="accent">{html.escape(p)}</span>' if i % 2 else html.escape(p)
                for i, p in enumerate(parts)
            ))
        return "<br/>".join(lines)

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


def _lines(text: str) -> list[str]:
    return [l.strip() for l in text.strip().splitlines() if l.strip()]


def load(name: str) -> Book:
    d = REPO / "books" / name
    cfg = yaml.safe_load((d / "book.yaml").read_text())
    pages: list[Page] = []
    for entry in cfg["pages"]:
        if isinstance(entry, dict) and "lesson" in entry:
            slug = entry["lesson"]
            ldir = d / "lessons" / slug
            lesson = yaml.safe_load((ldir / "lesson.yaml").read_text())
            for part in ("trick", "benefit"):
                p = lesson[part]
                pages.append(Page(
                    kind="lesson", source=f"lessons/{slug}:{part}",
                    headline=_lines(p["headline"]), caption=p.get("caption"),
                    alt=" ".join(p.get("alt", "").split()), art=ldir / p["art"],
                    nav_label=lesson["title"] if part == "trick" else None,
                ))
        else:
            m = yaml.safe_load((d / "matter" / f"{entry}.yaml").read_text())
            pages.append(Page(
                kind=m["template"], source=f"matter/{entry}",
                headline=_lines(m.get("headline", "")), caption=m.get("caption"),
                alt=" ".join(m.get("alt", "").split()),
                art=(d / "matter" / m["art"]) if m.get("art") else None,
                nav_label=m.get("nav_label", cfg["title"] if m["template"] == "title" else None),
            ))
    for i, p in enumerate(pages, 1):
        p.number = i
    return Book(name=name, dir=d, cfg=cfg, pages=pages)


def slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
