"""Load a book folder into a flat list of pages.

A book is `books/<name>/book.yaml` plus one folder per lesson under `lessons/`,
per story spread under `story/`, or per spread of letter puzzles under `puzzles/`,
and one YAML file per front or back matter page under `matter/`.
"""
from __future__ import annotations

import html
import re
from dataclasses import dataclass, field
from pathlib import Path

import yaml

from . import puzzles as letter_puzzles
from .style import load_config

REPO = Path(__file__).resolve().parent.parent
NO_KERN = 'font-kerning: none; font-feature-settings: "kern" 0'


@dataclass
class Page:
    kind: str                 # "lesson", "story", "puzzles", "title", "text", "chart" or "blank"
    source: str               # where the page comes from, for error messages
    headline: list[str] = field(default_factory=list)   # lines, *word* marks the accent colour
    caption: list[str] = field(default_factory=list)    # lines, at most two
    text: list[str] = field(default_factory=list)       # a story page: its words, line by line as they are set
    caption_lead: str = ""                              # words set bold in the accent colour before the caption, e.g. "Your turn:"
    trick_no: int | None = None                         # the lesson's number, printed in a badge on its first page
    number_bottom: float | None = None                  # the badge's distance from the bottom trim on this page, where the book's place hides something
    labels: list[dict] = field(default_factory=list)    # words set in live type on top of the picture
    cells: list[dict] = field(default_factory=list)     # a chart page: one cell per lesson
    opts: dict = field(default_factory=dict)            # per-page layout overrides of a text page: body_pt, body_top, ...
    headline_pt: float | None = None                    # set only where a saying is too long for the book's size
    kern: bool = True                                   # False where the typeface's kerning ruins a pair of letters on this page
    body: list[str] = field(default_factory=list)       # paragraphs of a text page
    small: list[str] = field(default_factory=list)      # small print at the foot of a text page
    write_in: str | None = None                         # a label with a line to write on, e.g. "This book belongs to"
    chapter: str = ""                                   # a story page that opens a chapter: the small line, e.g. "Chapter 1"
    heading: str = ""                                   # and the chapter's title, set above the text
    puzzles: list[dict] = field(default_factory=list)   # a puzzles page: its letter puzzles, numbered through the spread
    last: dict | None = None                            # a puzzles page: the story's last line and the boxes of its last word
    code: bool = False                                  # a puzzles page: print the number code A = 1 ... Z = 26
    pictures: list[dict] = field(default_factory=list)  # a puzzles page: small pictures cut from masters
    unit: dict | None = None                            # on the last page of a puzzles spread: word, boxes, answers, for the checks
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
    def headline_style(self) -> str:
        css = []
        if self.headline_pt:
            css.append("font-size: {pt}")
        if not self.kern:
            css.append(NO_KERN)
        return "; ".join(css)

    @property
    def text_html(self) -> str:
        return "<br/>".join(blank_boxes(accent(line)) for line in self.text)

    @property
    def caption_html(self) -> str:
        lead = f'<span class="lead">{html.escape(self.caption_lead)}</span> ' if self.caption_lead else ""
        return lead + "<br/>".join(html.escape(line) for line in self.caption)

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


BLANKS = re.compile(r"\[(_+)\]")


def blank_boxes(escaped: str) -> str:
    """[______] in a line of a story is a word left out: one short rule to write on for each letter."""
    return BLANKS.sub(lambda m: '<span class="blanks">' + '<span class="blank"></span>' * len(m.group(1)) + "</span>", escaped)


def _lines(text: str | None) -> list[str]:
    return [l.strip() for l in (text or "").strip().splitlines() if l.strip()]


def _paragraphs(value) -> list[str]:
    """A YAML list of paragraphs, each folded to one line."""
    return [" ".join(str(v).split()) for v in (value or []) if str(v).strip()]


def owner_text(cfg: dict, key: str) -> str:
    """Text only the owner can supply (author, copyright line, dedication). Empty until they do."""
    return str((cfg.get("owner") or {}).get(key) or "").strip()


def label_list(value, where: str) -> list[dict]:
    """Labels are words set by the build on top of a picture, because the artwork carries no lettering.
    Each has text (*word* takes the accent colour), x and y (inches from the top-left of the trimmed page, at
    the label's centre), and may have
    pt, color ("blue", "red" or "paper"), rotate (degrees), plate (a paper-coloured patch behind the word) and width."""
    out = []
    for i, l in enumerate(value or []):
        missing = [k for k in ("text", "x", "y") if k not in l]
        if missing:
            raise ValueError(f"{where}: label {i + 1} has no {', '.join(missing)}")
        out.append({"text": str(l["text"]).replace("*", ""), "html": accent(str(l["text"])),
                    "x": float(l["x"]), "y": float(l["y"]), "pt": l.get("pt"),
                    "color": l.get("color", "blue"), "rotate": float(l.get("rotate", 0)),
                    "plate": bool(l.get("plate", False)), "width": l.get("width"), "regular": bool(l.get("regular", False))})
    return out


def lesson_pages(d: Path, slug: str, cfg: dict | None = None, number: int | None = None) -> list[Page]:
    ldir = d / "lessons" / slug
    lesson = yaml.safe_load((ldir / "lesson.yaml").read_text())
    turn_lead = ((cfg or {}).get("layout") or {}).get("turn_lead", "")
    pages = []
    for part in ("trick", "benefit"):
        p = lesson[part]
        turn = _lines(p.get("turn"))
        pages.append(Page(
            kind="lesson", source=f"lessons/{slug}:{part}",
            headline=_lines(p["headline"]), caption=turn or _lines(p.get("caption")),
            caption_lead=turn_lead if turn else "",
            headline_pt=p.get("headline_pt"), kern=bool(p.get("kern", True)),
            trick_no=number if part == "trick" else None,
            number_bottom=p.get("number_bottom") if part == "trick" else None,
            labels=label_list(p.get("labels"), f"lessons/{slug}:{part}"),
            alt=" ".join(p.get("alt", "").split()), art=ldir / p["art"],
            nav_label=lesson["title"] if part == "trick" else None,
        ))
    return pages


def story_pages(d: Path, slug: str) -> list[Page]:
    """The pages of one story spread, from story/SLUG/spread.yaml: `left`, then `right`. A spread that has
    only one of the two is a single page, such as the right-hand page a story opens on."""
    sdir = d / "story" / slug
    spread = yaml.safe_load((sdir / "spread.yaml").read_text())
    pages = []
    for part in ("left", "right"):
        if part not in spread:
            continue
        p = spread[part]
        pages.append(Page(
            kind="story", source=f"story/{slug}:{part}", text=_lines(p.get("text")),
            chapter=str(p.get("chapter", "")), heading=str(p.get("heading", "")),
            kern=bool(p.get("kern", True)), labels=label_list(p.get("labels"), f"story/{slug}:{part}"),
            alt=" ".join(p.get("alt", "").split()), art=sdir / p.get("art", f"{part}.jpg"),
            nav_label=spread.get("nav_label") if not pages else None,
        ))
    return pages


def puzzle_pages(d: Path, slug: str) -> list[Page]:
    """The two pages of one spread of letter puzzles, from puzzles/SLUG/puzzles.yaml (ADR 0038).

    Each puzzle's answer is one letter. The letters, put in the boxes that carry their numbers, spell `word`:
    the last word of the story so far. `boxes` gives, for each letter of the word from left to right, the
    number of the puzzle that supplies it; without it the puzzles spell the word in order."""
    pdir = d / "puzzles" / slug
    unit = yaml.safe_load((pdir / "puzzles.yaml").read_text())
    word = str(unit["word"]).upper()
    boxes = [int(b) for b in unit.get("boxes") or range(1, len(word) + 1)]
    pages, answers, number = [], {}, 0
    for part in ("left", "right"):
        p = unit[part]
        items = []
        for q in p.get("puzzles") or []:
            number += 1
            answers[number] = {"letter": str(q["answer"]).upper(), "fits": letter_puzzles.solve(q), "kind": q["kind"]}
            items.append({"number": number, "kind": q["kind"], "text": letter_puzzles.wording(q),
                          "text_html": accent(letter_puzzles.wording(q)),
                          "show": letter_puzzles.show(q), "show_html": letter_puzzles.show_html(letter_puzzles.show(q))})
        last = None
        if p.get("last"):
            last = {"lines": _lines(p["last"]), "html": "<br/>".join(accent(l) for l in _lines(p["last"])),
                    "boxes": boxes, "end": str(p.get("last_end", "."))}
        pages.append(Page(
            kind="puzzles", source=f"puzzles/{slug}:{part}", headline=_lines(p.get("headline", "")),
            headline_pt=p.get("headline_pt"), caption=_lines(p.get("caption")), puzzles=items, last=last,
            code=bool(p.get("code", False)),
            pictures=[{**pic, "art": d / pic["art"]} for pic in p.get("pictures") or []],
            labels=label_list(p.get("labels"), f"puzzles/{slug}:{part}"),
            alt=" ".join(str(p.get("alt", "")).split()),
            nav_label=unit.get("nav_label") if part == "left" else None,
        ))
    pages[-1].unit = {"slug": slug, "word": word, "boxes": boxes, "answers": answers}
    return pages


def chart_cells(d: Path, cfg: dict, first: int, last: int) -> list[dict]:
    """One cell per lesson from `first` to `last`, counted in page order: its number, its short name, and
    the square piece of one of its masters that stands for it. These come from `chart` in each lesson.yaml."""
    cells = []
    slugs = [e["lesson"] for e in cfg["pages"] if isinstance(e, dict) and "lesson" in e]
    for n, slug in enumerate(slugs, 1):
        if not first <= n <= last:
            continue
        ldir = d / "lessons" / slug
        lesson = yaml.safe_load((ldir / "lesson.yaml").read_text())
        c = lesson.get("chart")
        if not c:
            raise ValueError(f"lessons/{slug}: lesson.yaml has no `chart` entry, which the chart page needs")
        cells.append({"number": n, "slug": slug, "name": str(c["name"]),
                      "art": ldir / lesson[c.get("page", "trick")]["art"], "crop": [float(x) for x in c["crop"]]})
    return cells


def matter_page(d: Path, cfg: dict, entry: str) -> Page:
    m = yaml.safe_load((d / "matter" / f"{entry}.yaml").read_text())
    cells = chart_cells(d, cfg, int(m["first"]), int(m["last"])) if m["template"] == "chart" else []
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
        labels=label_list(m.get("labels"), f"matter/{entry}"), cells=cells,
        opts={k: m[k] for k in ("body_pt", "body_top", "body_margin", "body_leading", "body_gap", "body_align") if k in m},
    )


def load(name: str) -> Book:
    d = REPO / "books" / name
    cfg = load_config(d)
    pages: list[Page] = []
    lesson_no = 0
    for entry in cfg["pages"]:
        if isinstance(entry, dict) and "lesson" in entry:
            lesson_no += 1
            pages += lesson_pages(d, entry["lesson"], cfg, lesson_no)
        elif isinstance(entry, dict) and "story" in entry:
            pages += story_pages(d, entry["story"])
        elif isinstance(entry, dict) and "puzzles" in entry:
            pages += puzzle_pages(d, entry["puzzles"])
        else:
            pages.append(matter_page(d, cfg, entry))
    for i, p in enumerate(pages, 1):
        p.number = i
    return Book(name=name, dir=d, cfg=cfg, pages=pages)


def page_for(book: Book, target: str) -> Page:
    """The page for lessons/SLUG:trick, lessons/SLUG:benefit, story/SLUG:left, story/SLUG:right or matter/NAME,
    whether or not it is in the page order yet."""
    path, _, part = target.partition(":")
    if part and path.startswith("story/"):
        return next(p for p in story_pages(book.dir, path.split("/", 1)[1]) if p.source == target)
    if part and path.startswith("puzzles/"):
        return next(p for p in puzzle_pages(book.dir, path.split("/", 1)[1]) if p.source == target)
    if part:
        return next(p for p in lesson_pages(book.dir, path.split("/", 1)[1], book.cfg) if p.source == target)
    return matter_page(book.dir, book.cfg, path.split("/", 1)[1])


def slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
