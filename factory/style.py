"""Shared art styles, and the one function that reads a book's settings.

A style is a folder under styles/ at the root of the repository. It holds what
two books painted the same way have in common: the painting technique in words,
and the blank paper sheet and its colour. A book names its style
in book.yaml (`art.style`) and keeps what is its own: its palette, its characters
and places (art/subject.txt), its composition rule (art/layout.txt), its reference
images, its budget and its ledger.

    styles/<name>/
      style.yaml    description, paper colour, paper image, what a 4K render adds, optional references
      style.txt     the painting technique; {subject} marks where the book's subject.txt goes

A book may override any of the style's settings: `art.paper` and `colors.paper`
in its book.yaml win over the style's.

The image models are in image-models.yaml at the root of the repository, for every
style and book: `quality-model` paints what is printed, `draft-model` paints drafts,
and `compare-models` is the list `compare` and `bench` run. A style may set `model`
and `draft_model` in its style.yaml, and a book `art.model` and `art.draft_model`,
to use another model than the factory's. The book's wins, then the style's.
"""
from __future__ import annotations

import sys
from pathlib import Path

import yaml

REPO = Path(__file__).resolve().parent.parent
STYLES = REPO / "styles"
IMAGE_MODELS = REPO / "image-models.yaml"


def image_models() -> dict:
    """The factory's image models: `quality-model`, `draft-model` and the list `compare-models`."""
    models = yaml.safe_load(IMAGE_MODELS.read_text()) or {}
    missing = [k for k in ("quality-model", "draft-model", "compare-models") if not models.get(k)]
    if missing:
        sys.exit(f"{IMAGE_MODELS.name} does not set {', '.join(missing)}.")
    return models


def style_dir(name: str) -> Path:
    d = STYLES / name
    if not (d / "style.yaml").is_file():
        known = ", ".join(sorted(p.name for p in STYLES.iterdir() if (p / "style.yaml").is_file())) if STYLES.is_dir() else "none"
        sys.exit(f"No such art style: {name}. Styles in {STYLES.relative_to(REPO)}/: {known}")
    return d


def load_config(book_dir: Path) -> dict:
    """The book's book.yaml with its style's settings filled in where the book does not set them.

    Paths are made absolute: `art.paper` and `art.references` point at files in the book's folder
    or in the style's folder, so callers join them to the book folder and get the right file either way.
    """
    cfg = yaml.safe_load((book_dir / "book.yaml").read_text())
    art = cfg.setdefault("art", {})
    name = art.get("style")
    if not name:
        sys.exit(f"{book_dir.relative_to(REPO)}/book.yaml names no art style. Set art.style to a folder in styles/.")
    sdir = style_dir(name)
    style = yaml.safe_load((sdir / "style.yaml").read_text()) or {}
    art["style_dir"] = sdir
    models = image_models()
    art.setdefault("model", style.get("model") or models["quality-model"])
    art.setdefault("draft_model", style.get("draft_model") or models["draft-model"])
    art["detail"] = style.get("detail", "finer detail in the same technique")
    art["paper"] = book_dir / art["paper"] if art.get("paper") else sdir / style["paper"]
    art["references"] = [book_dir / r for r in art.get("references", [])] + [sdir / r for r in style.get("references", [])]
    cfg.setdefault("colors", {}).setdefault("paper", style["paper_color"])
    return cfg


def style_text(book_dir: Path, cfg: dict) -> str:
    """The words sent with every image request of this book, before the page's own prompt:
    the style's technique with the book's subject (palette, characters, places) put in its place."""
    style = (cfg["art"]["style_dir"] / "style.txt").read_text().strip()
    subject = (book_dir / "art" / "subject.txt").read_text().strip()
    return style.replace("{subject}", subject)
