"""Shared by the review scripts: find the repository, load a book, collect what it prints."""
from __future__ import annotations

import sys
from pathlib import Path


def repo_root() -> Path:
    """The folder that holds factory/ and books/, found by walking up from this file."""
    for p in Path(__file__).resolve().parents:
        if (p / "factory").is_dir() and (p / "books").is_dir():
            return p
    sys.exit("Cannot find the repository root: no folder above this script holds factory/ and books/.")


REPO = repo_root()
sys.path.insert(0, str(REPO))


def load_book(name: str):
    from factory.book import load
    if not (REPO / "books" / name / "book.yaml").exists():
        have = sorted(p.name for p in (REPO / "books").iterdir() if (p / "book.yaml").exists())
        sys.exit(f"No book.yaml in books/{name}. Books here: {', '.join(have) or 'none'}")
    return load(name)


def get(obj, name, default=None):
    """Read a page field that an older or newer factory may not have."""
    return getattr(obj, name, default)


def printed_strings(book) -> list[tuple[str, str, str]]:
    """Every string the book prints, as (weight, where, text). Weight is "bold" or "regular".
    Marks for the accent colour are removed. Where a page has kerning switched off, `where` says so."""
    out = []
    for p in book.pages:
        off = "" if get(p, "kern", True) else " (kerning off)"
        for line in p.headline:
            out.append(("bold", p.source + off, line.replace("*", "")))
        lead = get(p, "caption_lead", "")
        for i, line in enumerate(p.caption):
            out.append(("regular", p.source + off, (lead + " " if lead and i == 0 else "") + line))
        for para in p.body:
            out.append(("regular", p.source, para.replace("*", "")))
        for line in p.small:
            out.append(("regular", p.source, line))
        if p.write_in:
            out.append(("bold", p.source, p.write_in))
        for label in get(p, "labels", []):
            out.append(("regular" if label.get("regular") else "bold", p.source, label["text"]))
        for cell in get(p, "cells", []):
            # the page stylesheet sets chart names without kerning
            out.append(("bold", p.source + " (kerning off)", cell["name"]))
    cfg = book.cfg
    for line in cfg.get("title_lines", []) + [cfg.get("subtitle", "")]:
        out.append(("bold", "title", str(line).replace("*", "")))
    back = (cfg.get("cover") or {}).get("back") or {}
    for line in back.get("headline", []):
        out.append(("bold", "cover back", str(line).replace("*", "")))
    for line in list(back.get("body", [])) + list(back.get("small", [])):
        out.append(("regular", "cover back", " ".join(str(line).replace("*", "").split())))
    return [(w, s, t) for w, s, t in out if t.strip()]
