"""Shared by the read-aloud scripts: find the repository, load a book, list what a page prints,
and name the marks and the kinds of event that a reading records."""
from __future__ import annotations

import re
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

# The marks given at every stop, 1 to 5 or "na". Their anchors are in references/attributes.md.
MARKS = ["attention", "follows", "feels", "says", "picture", "turn", "reader"]
LISTENER_MARKS = ["attention", "follows", "feels"]

# The marks given once, for the whole book, after the last page.
BOOK_MARKS = ["cover", "opening", "length", "ending", "again", "rereads", "talk", "keeps"]

# Kinds of event. A problem carries a severity from 1 to 4. A good moment carries none.
PROBLEMS = ["stumble", "unknown-word", "confusion", "mismatch", "continuity", "hard-question", "drift",
            "upset", "flat", "too-long", "legibility", "awkward", "other-problem"]
GOOD = ["laugh", "join-in", "point", "surprise", "tender", "question", "again", "other-good"]
LIKELIHOOD = ["most", "some", "few"]            # how many readings like this one it would happen in
BASIS = ["page", "age", "persona", "guess"]     # what the prediction rests on, strongest first

SCORE_COLUMNS = ["stop", "pages", "unit", "section", "words", "read_seconds", "talk_seconds", *MARKS, "mood", "note"]
EVENT_COLUMNS = ["stop", "page", "who", "kind", "severity", "likelihood", "persists", "basis", "what", "evidence", "fix"]
BOOK_COLUMNS = ["attribute", "mark", "note"]


def load_book(name: str):
    from factory.book import load
    if not (REPO / "books" / name / "book.yaml").exists():
        have = sorted(p.name for p in (REPO / "books").iterdir() if (p / "book.yaml").exists())
        sys.exit(f"No book.yaml in books/{name}. Books here: {', '.join(have) or 'none'}")
    return load(name)


def get(obj, name, default=None):
    """Read a page field that an older or newer factory may not have."""
    return getattr(obj, name, default)


def plain(text: str) -> str:
    """A line as it is printed: the marks for the accent colour removed, white space folded."""
    return " ".join(str(text).replace("*", "").split())


def title_lines(cfg: dict) -> list[tuple[str, str]]:
    """What a title page and a front cover print: the title, the subtitle, the author."""
    out = [("big", plain(" ".join(cfg.get("title_lines") or [cfg.get("title", "")])))]
    if cfg.get("subtitle"):
        out.append(("text", plain(cfg["subtitle"])))
    author = str((cfg.get("owner") or {}).get("author") or "").strip()
    if author:
        out.append(("text", author))
    return out


def printed(page, cfg: dict | None = None) -> list[tuple[str, str]]:
    """What one page prints, in the order the eye meets it, as (kind, line). Kinds: "big" for a headline,
    "text" for running text a reader says aloud, "picture" for words set on the picture, "write-in" for a line
    to write on, and "small" for small print nobody reads aloud. Alt text, prompts, and anything else that
    is not printed are left out on purpose: a reader does not see them."""
    if page.kind == "title":        # the template prints the book's title here, and nothing from the page's file
        return [(k, t) for k, t in title_lines(cfg or {}) if t]
    out: list[tuple[str, str]] = []
    for line in page.headline:
        out.append(("big", plain(line)))
    lead = get(page, "caption_lead", "")
    for i, line in enumerate(page.caption):
        out.append(("text", plain((lead + " " if lead and i == 0 else "") + line)))
    for line in get(page, "text", []):
        out.append(("text", plain(line)))
    if page.write_in:
        out.append(("write-in", plain(page.write_in)))
    for para in page.body:
        out.append(("text", plain(para)))
    if get(page, "trick_no"):
        out.append(("picture", str(page.trick_no)))
    for label in get(page, "labels", []):
        out.append(("picture", plain(label["text"])))
    for cell in get(page, "cells", []):
        out.append(("picture", f'{cell["number"]} {plain(cell["name"])}'))
    for line in page.small:
        out.append(("small", plain(line)))
    return [(k, t) for k, t in out if t]


def words(text: str) -> list[str]:
    """The words of a line, as a reader would count them. A number in digits is one word."""
    return re.findall(r"[A-Za-z0-9]+(?:[’'-][A-Za-z0-9]+)*", text)


def syllables(word: str) -> int:
    """A rough count of the syllables in an English word. It is right for most short words and is only
    used to sort long words to the top of a list."""
    w = re.sub(r"[^a-z]", "", word.lower())
    if not w:
        return 1
    groups = re.findall(r"[aeiouy]+", w)
    n = len(groups)
    if w.endswith("e") and not w.endswith(("le", "ee", "ye")) and n > 1:
        n -= 1
    if w.endswith(("ed",)) and not w.endswith(("ted", "ded")) and n > 1:
        n -= 1
    return max(n, 1)


def clock(seconds: float) -> str:
    seconds = round(seconds)
    return f"{seconds // 60}:{seconds % 60:02}"
