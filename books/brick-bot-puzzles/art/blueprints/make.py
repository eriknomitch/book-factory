"""The four puzzles of Brick Bot Puzzles as data: prove each has exactly one right answer, then draw the layouts.

    python3 books/brick-bot-puzzles/art/blueprints/make.py           check the puzzles and draw every layout
    python3 books/brick-bot-puzzles/art/blueprints/make.py --check   check only

A spatial puzzle is wrong if one square is out of place, and an image model cannot be trusted with that.
So the pictures that carry a puzzle are laid out here, by arithmetic, as flat diagrams at the size of a page.
The quality model then redraws a layout in the book's style (`factory.art finalize`), and the result is
compared with the layout by eye before it becomes a master. See ADR 0035 and research/2026-11-28-the-four-puzzles.md.

The layouts are square, 1600 px for the 8.75 in of a master (the trim plus bleed). Positions below are in inches
from the top-left corner of the trimmed page, the same measure the labels in a lesson.yaml use. The script prints
where the letters A to D go.
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
BOOK = HERE.parent.parent
PX = 1600
PPI = PX / 8.75

PAPER = "#f3f6f8"
NAVY = "#16284a"
SHADOW = "#d5dde3"
RED, BLUE, YELLOW, GREEN = "#e23b2e", "#2f6fd0", "#ffcf33", "#2fae5a"
DARK = {RED: "#b32a20", BLUE: "#2354a3", YELLOW: "#d9a91c", GREEN: "#218546", "#3bb3a6": "#2b8a80"}
TEAL = "#3bb3a6"
SLATE = "#4d5b73"
ORANGE = "#f26a1b"
ACCENT = "#e8452c"
CARD = "#ffffff"


# ----------------------------------------------------------------- puzzle 1: the view from above

# The plate has 3 x 3 places. Row 0 is the back, row 2 the front; column 0 is the left.
# Each tower: (row, column, colour, height in bricks).
TOWERS = [(0, 0, RED, 4), (1, 2, GREEN, 3), (2, 0, BLUE, 2), (2, 2, YELLOW, 1)]


def top_view(towers) -> dict:
    return {(r, c): colour for r, c, colour, _ in towers}


def mirrored(view: dict) -> dict:
    return {(r, 2 - c): colour for (r, c), colour in view.items()}


def turned(view: dict) -> dict:
    """A quarter turn clockwise of a 3 x 3 view."""
    return {(c, 2 - r): colour for (r, c), colour in view.items()}


def turns(view: dict) -> list[dict]:
    out = [view]
    for _ in range(3):
        out.append(turned(out[-1]))
    return out


def swapped(view: dict, a: str, b: str) -> dict:
    return {k: (b if v == a else a if v == b else v) for k, v in view.items()}


P1_TRUE = top_view(TOWERS)
P1_CHOICES = {
    "A": "front",                          # a view from the front, not from above
    "B": mirrored(P1_TRUE),
    "C": P1_TRUE,
    "D": swapped(P1_TRUE, RED, BLUE),
}
P1_ANSWER = "C"


def check_p1() -> None:
    right = [k for k, v in P1_CHOICES.items() if isinstance(v, dict) and any(t == P1_TRUE for t in turns(v))]
    assert right == [P1_ANSWER], f"puzzle 1: the choices that match, at any turn of the photo, are {right}"
    # from the front, a low tower must not hide a taller one behind it, or the scene would not show every tower
    for r, c, _, h in TOWERS:
        assert all(h2 < h for r2, c2, _, h2 in TOWERS if c2 == c and r2 > r), "puzzle 1: a tower is hidden in the scene"


# ----------------------------------------------------------------- puzzle 2: the view from behind

# Cog holds the flag in his own right claw. Each photo: (which side of Cog is seen, the side of the photo the flag is on).
P2_CHOICES = {"A": ("front", "left"), "B": ("back", "left"), "C": ("front", "right"), "D": ("back", "right")}
P2_ANSWER = "D"


def flag_side(seen: str, claw: str = "right") -> str:
    """Seen from the front, Cog's own right is on the viewer's left. Seen from behind, it is on the viewer's right."""
    return {"front": {"right": "left", "left": "right"}, "back": {"right": "right", "left": "left"}}[seen][claw]


def check_p2() -> None:
    # the reader stands in front of Cog; Zip hovers behind him and looks at his back
    assert flag_side("front") == "left", "puzzle 2: the scene shows the flag on the left"
    right = [k for k, (seen, side) in P2_CHOICES.items() if seen == "back" and side == flag_side("back")]
    assert right == [P2_ANSWER], f"puzzle 2: the photos that match are {right}"


# ----------------------------------------------------------------- puzzle 3: the missing piece

# Shapes are sets of (row, column) squares. The pad is 5 x 5 and its hole is an L.
PAD = 5
HOLE = {(1, 2), (2, 2), (3, 2), (3, 3)}
PIECES = {
    "A": {(0, 1), (1, 1), (2, 1), (2, 0)},   # the mirror image of the hole, standing upright
    "B": {(0, 0), (0, 1), (0, 2), (1, 0)},   # the hole's shape, lying on its side
    "C": {(0, 0), (0, 1), (0, 2), (1, 1)},   # a T
    "D": {(0, 0), (0, 1), (0, 2), (1, 2)},   # the mirror image, lying on its side
}
P3_ANSWER = "B"


def normal(shape: set) -> frozenset:
    r0, c0 = min(r for r, _ in shape), min(c for _, c in shape)
    return frozenset((r - r0, c - c0) for r, c in shape)


def quarter_cw(shape: set) -> set:
    return {(c, -r) for r, c in shape}


def quarter_ccw(shape: set) -> set:
    return {(-c, r) for r, c in shape}


def all_turns(shape: set) -> set:
    out, s = set(), shape
    for _ in range(4):
        out.add(normal(s))
        s = quarter_cw(s)
    return out


def check_p3() -> None:
    # a piece may be turned but not flipped over: its studs stay on top
    right = [k for k, p in PIECES.items() if normal(HOLE) in all_turns(p)]
    assert right == [P3_ANSWER], f"puzzle 3: the pieces that fit are {right}"
    assert normal(quarter_ccw(PIECES["B"])) == normal(HOLE), "puzzle 3: B does not fit after one quarter turn to the left"
    # flipped over, the two mirror pieces would fit: that is why the rule is on the page
    flip = lambda s: {(r, -c) for r, c in s}
    assert all(normal(HOLE) in all_turns(flip(PIECES[k])) for k in "AD")
    # page 24 tells the adult how many shapes four squares make: seven if a shape may be turned, five if it may be flipped too
    grown = {frozenset({(0, 0)})}
    for _ in range(3):
        grown = {normal(set(s) | {(r + dr, c + dc)}) for s in grown for r, c in s
                 for dr, dc in ((0, 1), (1, 0), (0, -1), (-1, 0)) if (r + dr, c + dc) not in s}
    turned_only = {min(tuple(sorted(t)) for t in all_turns(set(s))) for s in grown}
    flipped_too = {min(tuple(sorted(t)) for t in all_turns(set(s)) | all_turns(flip(set(s)))) for s in grown}
    assert (len(grown), len(turned_only), len(flipped_too)) == (19, 7, 5), "puzzle 3: the count of shapes on page 24 is wrong"


# ----------------------------------------------------------------- puzzle 4: the program

# The floor is 5 x 5 tiles. x counts columns from the left, y counts rows from the top of the page.
# Cog starts at the top, facing down the page, toward the reader.
GRID = 5
START, FACING = (2, 0), (0, 1)
PROGRAM = [("forward", 2), ("right", 0), ("forward", 2), ("left", 0), ("forward", 1)]
THINGS = {"magnet": (0, 3), "battery": (4, 3), "lamp": (4, 1), "oil can": (0, 1)}
P4_ANSWER = "magnet"


def run(program, start=START, facing=FACING, mirror=False) -> list[tuple[int, int]]:
    """The tiles Cog rolls over. With y down the page, a turn to Cog's own right takes (dx, dy) to (-dy, dx)."""
    (x, y), (dx, dy) = start, facing
    path = [(x, y)]
    for step, n in program:
        if step == "forward":
            for _ in range(n):
                x, y = x + dx, y + dy
                assert 0 <= x < GRID and 0 <= y < GRID, "puzzle 4: the program leaves the floor"
                path.append((x, y))
        else:
            right = (step == "right") != mirror
            dx, dy = (-dy, dx) if right else (dy, -dx)
    return path


def check_p4() -> None:
    path = run(PROGRAM)
    assert path[-1] == THINGS[P4_ANSWER], f"puzzle 4: the program ends on {path[-1]}"
    assert not any(t in path[:-1] for t in THINGS.values()), "puzzle 4: the way crosses another thing"
    assert START not in THINGS.values()
    # the wrong ways each end on a thing too, so a slip gives an answer and not an empty tile
    assert run(PROGRAM, mirror=True)[-1] == THINGS["battery"]            # left and right both taken from the reader's side
    half = [PROGRAM[0], ("left", 0), PROGRAM[2], ("left", 0), PROGRAM[4]]
    assert run(half)[-1] == THINGS["lamp"]                               # only the first turn taken from the reader's side
    slip = PROGRAM[:3] + [("right", 0), PROGRAM[4]]
    assert run(slip)[-1] == THINGS["oil can"]                            # the last turn taken the wrong way


def check() -> None:
    check_p1(), check_p2(), check_p3(), check_p4()
    print("Puzzle 1: only", P1_ANSWER, "matches the towers, whichever way the photo is turned.")
    print("Puzzle 2: only", P2_ANSWER, "shows Cog's back with the flag on the right.")
    print("Puzzle 3: only", P3_ANSWER, "fits the hole without being flipped: one quarter turn to the left.")
    print("Puzzle 4: the program ends on the", P4_ANSWER + ".", "Way:", " ".join(f"{x},{y}" for x, y in run(PROGRAM)))


# ----------------------------------------------------------------- drawing

def px(v: float) -> float:
    """Inches from the trim edge to pixels of the layout."""
    return (v + 0.125) * PPI


class Sheet:
    def __init__(self) -> None:
        self.im = Image.new("RGB", (PX, PX), PAPER)
        self.d = ImageDraw.Draw(self.im)
        self.w = max(3, round(0.022 * PPI))   # the outline weight

    def rect(self, x0, y0, x1, y1, fill, outline=NAVY, radius=0.0, width=None):
        box = [px(x0), px(y0), px(x1), px(y1)]
        w = self.w if width is None else width
        if radius:
            self.d.rounded_rectangle(box, radius * PPI, fill=fill, outline=outline, width=w)
        else:
            self.d.rectangle(box, fill=fill, outline=outline, width=w)

    def poly(self, pts, fill, outline=NAVY):
        p = [(px(x), px(y)) for x, y in pts]
        self.d.polygon(p, fill=fill)
        if outline:
            self.d.line(p + [p[0]], fill=outline, width=self.w, joint="curve")

    def line(self, pts, fill=NAVY, width=None):
        self.d.line([(px(x), px(y)) for x, y in pts], fill=fill, width=width or self.w, joint="curve")

    def oval(self, cx, cy, rx, ry, fill, outline=NAVY, width=None):
        self.d.ellipse([px(cx - rx), px(cy - ry), px(cx + rx), px(cy + ry)], fill=fill, outline=outline,
                       width=self.w if width is None else width)

    def paste(self, sprite: Image.Image, x: float, y: float, height: float, anchor: str = "bottom") -> tuple[float, float]:
        """Place a cut-out figure `height` inches tall with the middle of its foot (or its centre) at x, y."""
        h = round(height * PPI)
        s = sprite.resize((round(sprite.width * h / sprite.height), h), Image.LANCZOS)
        top = px(y) - (h if anchor == "bottom" else h / 2)
        self.im.paste(s, (round(px(x) - s.width / 2), round(top)), s)
        return s.width / PPI, height

    def save(self, name: str) -> None:
        self.im.save(HERE / f"{name}.png", optimize=True)
        print("drew", f"art/blueprints/{name}.png")


def sprites() -> dict[str, Image.Image]:
    """The two robots, cut out of the character sheet: the sheet's background and ground shadows are made clear."""
    sheet = Image.open(BOOK / "art" / "references" / "cast.jpg").convert("RGB")
    boxes = {"cog-front": (125, 235, 705, 1300), "cog-back": (780, 235, 1360, 1300), "cog-side": (1400, 235, 1800, 1300),
             "zip-front": (1850, 380, 2262, 900), "zip-top": (2270, 480, 2660, 830)}
    out = {}
    for name, box in boxes.items():
        im = sheet.crop(box).convert("RGB")
        key = (255, 0, 255)
        w, h = im.size
        seeds = [(2, 2), (w - 3, 2), (2, h - 3), (w - 3, h - 3), (w // 2, 2), (2, h // 2), (w - 3, h // 2)]
        seeds += [(x, h - 3) for x in range(10, w - 10, 20)] + [(x, y) for y in range(h - 70, h - 3, 8) for x in range(4, w - 4, 12)]
        for s in seeds:
            if im.getpixel(s) != key and min(im.getpixel(s)) > 185:   # pale sheet or its ground shadow, never an outline
                ImageDraw.floodfill(im, s, key, thresh=38)
        rgba = im.convert("RGBA")
        import numpy as np
        a = np.array(rgba)
        a[(a[..., :3] == key).all(axis=2), 3] = 0
        rgba = Image.fromarray(a)
        out[name] = rgba.crop(rgba.getbbox())
    return out


def brick_top(s: Sheet, x: float, y: float, size: float, colour: str, studs: int = 2, outline: bool = True) -> None:
    """A square brick seen from straight above, with studs x studs round studs."""
    s.rect(x, y, x + size, y + size, colour, NAVY if outline else None)
    step = size / studs
    for i in range(studs):
        for j in range(studs):
            s.oval(x + (i + 0.5) * step, y + (j + 0.5) * step, step * 0.29, step * 0.29, colour, width=max(2, s.w - 1))


def card(s: Sheet, x: float, y: float, size: float) -> None:
    """A photo: a white card with a soft shadow."""
    s.rect(x + 0.05, y + 0.06, x + size + 0.05, y + size + 0.06, SHADOW, None, radius=0.08)
    s.rect(x, y, x + size, y + size, CARD, radius=0.08)


def cards(x0=1.25, y0=2.85, letter=0.45, size=2.3, gap_x=0.5, gap_y=0.35) -> dict[str, tuple[float, float]]:
    """Where four photos go, two by two, each with room for its letter on the left."""
    return {k: (x0 + letter + col * (letter + size + gap_x), y0 + row * (size + gap_y))
            for k, (row, col) in zip("ABCD", ((0, 0), (0, 1), (1, 0), (1, 1)))}


def letters(name: str, where: dict[str, tuple[float, float]]) -> None:
    print(f"  labels for {name}:")
    for k, (x, y) in where.items():
        print(f'    - {{text: "{k}", x: {x:.2f}, y: {y:.2f}}}')


# The photos are drawn large, to fill the layout, because the model redrew small ones loosely: it changed
# the size of bricks on one card and moved a flag on another. The render is then promoted with
# `--shrink BIG_SHRINK`, which stands the whole picture, smaller, on the bottom edge of the page.
BIG = dict(x0=0.35, y0=0.2, letter=0.0, size=3.4, gap_x=1.0, gap_y=0.5)
BIG_SHRINK = 64


def shrunk(x: float, y: float, percent: float = BIG_SHRINK) -> tuple[float, float]:
    """Where a point of a layout lands on the page once the picture is promoted with --shrink."""
    k, full = percent / 100, 8.75
    fx, fy = (x + 0.125) / full, (y + 0.125) / full
    return (0.5 + k * (fx - 0.5)) * full - 0.125, (1 - k * (1 - fy)) * full - 0.125


def plate_top(s: Sheet, x: float, y: float, size: float, view: dict) -> None:
    """The 3 x 3 plate from straight above."""
    s.rect(x, y, x + size, y + size, "#9fd3c7")
    cell = size / 3
    for r in range(3):
        for c in range(3):
            if (r, c) in view:
                brick_top(s, x + c * cell, y + r * cell, cell, view[(r, c)])
            else:
                brick_top(s, x + c * cell, y + r * cell, cell, "#9fd3c7", outline=False)
    s.rect(x, y, x + size, y + size, None)


def plate_front(s: Sheet, x: float, y: float, size: float) -> None:
    """The towers from the front, at table height: what Cog sees. The low towers stand in front of the tall ones."""
    cell, bh = size / 3.6, size / 6.2
    ground = y + size * 0.86
    left = x + (size - 3 * cell) / 2
    s.rect(left - 0.08, ground, left + 3 * cell + 0.08, ground + 0.1, "#9fd3c7")
    for r, c, colour, h in sorted(TOWERS):   # back rows first
        bx = left + c * cell
        for i in range(h):
            s.rect(bx, ground - (i + 1) * bh, bx + cell, ground - i * bh, colour)
        for k in range(2):   # the studs on top of the tower, from the side
            sx = bx + cell * (0.25 + 0.5 * k)
            s.rect(sx - cell * 0.13, ground - h * bh - bh * 0.22, sx + cell * 0.13, ground - h * bh, colour)


def box(s: Sheet, x: float, y: float, w: float, d: float, h: float, colour: str, origin, k=(0.42, 0.40), seams: int = 0,
        studs: int = 2) -> None:
    """A block in an oblique view: its front face is a true rectangle, and depth runs up and to the right."""
    ox, oy = origin

    def at(wx, wy, wz):
        return ox + wx + k[0] * wy, oy - wz - k[1] * wy

    dark = DARK.get(colour, colour)
    s.poly([at(x, y, h), at(x + w, y, h), at(x + w, y + d, h), at(x, y + d, h)], colour)             # top
    s.poly([at(x + w, y, 0), at(x + w, y + d, 0), at(x + w, y + d, h), at(x + w, y, h)], dark)        # right side
    s.poly([at(x, y, 0), at(x + w, y, 0), at(x + w, y, h), at(x, y, h)], colour)                      # front
    for i in range(1, seams + 1):
        z = h * i / (seams + 1)
        s.line([at(x, y, z), at(x + w, y, z), at(x + w, y + d, z)], width=max(2, s.w - 1))
    for i in range(studs):
        for j in range(studs):
            cx, cy = at(x + w * (i + 0.5) / studs, y + d * (j + 0.5) / studs, h)
            r = w / studs * 0.27
            s.oval(cx, cy - 0.035, r, r * 0.55, colour, width=max(2, s.w - 1))


def plate_scene(s: Sheet, ox: float, oy: float, cell: float) -> None:
    """The plate and its towers from the front and a little above, as the reader sees them in puzzle 1."""
    box(s, 0, 0, 3 * cell, 3 * cell, 0.12, "#9fd3c7", (ox, oy), studs=6)
    bh = cell * 0.62
    for r, c, colour, h in sorted(TOWERS, key=lambda t: (t[0], t[1])):   # back to front, left to right
        box(s, c * cell, (2 - r) * cell, cell, cell, h * bh, colour, (ox, oy - 0.12), seams=h - 1)


def pad_scene(s: Sheet, ox: float, oy: float, cell: float, k=(0.42, 0.40), thick: float = 0.16) -> None:
    """The landing pad lying on the workbench, from the front and a little above, in the view of puzzle 1's plate:
    its front edge runs across the page and its back is higher up. The hole is the hole of the top view."""
    def at(col, row, z=thick):   # a corner of the grid: columns run to the right, rows from the back (0) to the front (5)
        depth = (PAD - row) * cell
        return ox + col * cell + k[0] * depth, oy - z - k[1] * depth

    side = PAD * cell
    s.poly([at(0, PAD, 0), at(PAD, PAD, 0), at(PAD, PAD), at(0, PAD)], TEAL)                 # front
    s.poly([at(PAD, PAD, 0), at(PAD, 0, 0), at(PAD, 0), at(PAD, PAD)], DARK[TEAL])          # right side
    s.poly([at(0, PAD), at(PAD, PAD), at(PAD, 0), at(0, 0)], TEAL)                          # top
    for r in range(PAD):
        for c in range(PAD):
            quad = [at(c, r + 1), at(c + 1, r + 1), at(c + 1, r), at(c, r)]
            if (r, c) in HOLE:
                s.poly(quad, "#2a3550", outline=None)
            else:
                s.line(quad + [quad[0]], width=max(2, s.w - 1))
                cx = sum(x for x, _ in quad) / 4
                cy = sum(y for _, y in quad) / 4
                s.oval(cx, cy - 0.03, cell * 0.27, cell * 0.15, TEAL, width=max(2, s.w - 1))
    for r, c in HOLE:   # the hole's edge
        for (dr, dc), seg in (((-1, 0), [at(c, r), at(c + 1, r)]), ((1, 0), [at(c, r + 1), at(c + 1, r + 1)]),
                              ((0, -1), [at(c, r), at(c, r + 1)]), ((0, 1), [at(c + 1, r), at(c + 1, r + 1)])):
            if (r + dr, c + dc) not in HOLE:
                s.line(seg)
    s.line([at(0, PAD), at(PAD, PAD), at(PAD, 0), at(0, 0), at(0, PAD)])


def arrow(s: Sheet, pts, colour=ACCENT, width=0.09, head=0.26) -> None:
    """A thick line through the points, ending in an arrowhead."""
    (x0, y0), (x1, y1) = pts[-2], pts[-1]
    a = math.atan2(y1 - y0, x1 - x0)
    tip = (x1, y1)
    base = (x1 - head * math.cos(a), y1 - head * math.sin(a))
    s.line(pts[:-1] + [base], fill=colour, width=round(width * PPI))
    n = (math.sin(a) * head * 0.55, -math.cos(a) * head * 0.55)
    s.poly([tip, (base[0] + n[0], base[1] + n[1]), (base[0] - n[0], base[1] - n[1])], colour, outline=None)


def piece(s: Sheet, x: float, y: float, cell: float, shape: set, colour: str = YELLOW) -> None:
    """A flat piece seen from above: one square brick with one stud for each of its squares, then its outline."""
    shape = normal(shape)
    for r, c in shape:
        brick_top(s, x + c * cell, y + r * cell, cell, colour, studs=1, outline=False)
    for r, c in shape:   # outline only the outer edges, with thin seams between its squares
        x0, y0 = x + c * cell, y + r * cell
        for (dr, dc), seg in (((-1, 0), [(x0, y0), (x0 + cell, y0)]), ((1, 0), [(x0, y0 + cell), (x0 + cell, y0 + cell)]),
                              ((0, -1), [(x0, y0), (x0, y0 + cell)]), ((0, 1), [(x0 + cell, y0), (x0 + cell, y0 + cell)])):
            s.line(seg, width=s.w if (r + dr, c + dc) not in shape else max(1, s.w - 2))


def pad(s: Sheet, x: float, y: float, cell: float, filled: bool) -> None:
    """Zip's landing pad from above: teal squares with one stud each, and the hole, or the piece that fills it."""
    for r in range(PAD):
        for c in range(PAD):
            if (r, c) in HOLE:
                s.rect(x + c * cell, y + r * cell, x + (c + 1) * cell, y + (r + 1) * cell, "#2a3550", None)
            else:
                brick_top(s, x + c * cell, y + r * cell, cell, TEAL, studs=1)
    if filled:
        r0, c0 = min(r for r, _ in HOLE), min(c for _, c in HOLE)
        piece(s, x + c0 * cell, y + r0 * cell, cell, HOLE)
    else:   # the hole's edge, so the dark squares read as one opening
        for r, c in HOLE:
            x0, y0 = x + c * cell, y + r * cell
            for (dr, dc), seg in (((-1, 0), [(x0, y0), (x0 + cell, y0)]), ((1, 0), [(x0, y0 + cell), (x0 + cell, y0 + cell)]),
                                  ((0, -1), [(x0, y0), (x0, y0 + cell)]), ((0, 1), [(x0 + cell, y0), (x0 + cell, y0 + cell)])):
                if (r + dr, c + dc) not in HOLE:
                    s.line(seg)
    s.rect(x, y, x + PAD * cell, y + PAD * cell, None)


def thing(s: Sheet, name: str, cx: float, cy: float, u: float) -> None:
    """One of the four things on the floor, drawn simply inside a square of side u centred on cx, cy."""
    if name == "magnet":   # a red horseshoe, open at the top, with grey tips
        s.d.pieslice([px(cx - u * .34), px(cy - u * .30), px(cx + u * .34), px(cy + u * .38)], 0, 180, fill=RED, outline=NAVY, width=s.w)
        s.rect(cx - u * .34, cy - u * .22, cx - u * .12, cy + u * .06, RED)
        s.rect(cx + u * .12, cy - u * .22, cx + u * .34, cy + u * .06, RED)
        s.d.pieslice([px(cx - u * .12), px(cy - u * .10), px(cx + u * .12), px(cy + u * .16)], 0, 180, fill="#b9d2d8", outline=NAVY, width=s.w)
        s.rect(cx - u * .34, cy - u * .36, cx - u * .12, cy - u * .20, "#c9d2da")
        s.rect(cx + u * .12, cy - u * .36, cx + u * .34, cy - u * .20, "#c9d2da")
    elif name == "battery":   # a green battery standing up, with a grey cap and a yellow band
        s.rect(cx - u * .08, cy - u * .40, cx + u * .08, cy - u * .30, "#c9d2da")
        s.rect(cx - u * .20, cy - u * .31, cx + u * .20, cy + u * .36, GREEN, radius=0.04)
        s.rect(cx - u * .20, cy - u * .06, cx + u * .20, cy + u * .10, YELLOW)
    elif name == "lamp":   # a light bulb: a yellow globe on a grey screw base
        s.rect(cx - u * .13, cy + u * .12, cx + u * .13, cy + u * .38, "#c9d2da")
        s.line([(cx - u * .13, cy + u * .21), (cx + u * .13, cy + u * .21)], width=max(2, s.w - 1))
        s.line([(cx - u * .13, cy + u * .30), (cx + u * .13, cy + u * .30)], width=max(2, s.w - 1))
        s.oval(cx, cy - u * .10, u * .28, u * .28, YELLOW)
    elif name == "oil can":   # a blue can with a handle on the right and a long spout to the left
        s.line([(cx - u * .05, cy - u * .12), (cx - u * .36, cy - u * .34)], fill=NAVY, width=round(u * PPI * .09))
        s.line([(cx - u * .05, cy - u * .12), (cx - u * .34, cy - u * .325)], fill="#c9d2da", width=round(u * PPI * .045))
        s.d.arc([px(cx + u * .10), px(cy - u * .14), px(cx + u * .40), px(cy + u * .24)], -90, 90, fill=NAVY, width=round(u * PPI * .07))
        s.rect(cx - u * .08, cy - u * .30, cx + u * .08, cy - u * .16, "#c9d2da")
        s.poly([(cx - u * .16, cy - u * .17), (cx + u * .16, cy - u * .17), (cx + u * .26, cy + u * .36), (cx - u * .26, cy + u * .36)], BLUE)


def floor(s: Sheet, x: float, y: float, tile: float, things: bool = True, start: bool = True) -> None:
    """The 5 x 5 floor from above, with the start tile in yellow and the four things on their tiles."""
    for gy in range(GRID):
        for gx in range(GRID):
            fill = "#ffe07a" if start and (gx, gy) == START else ("#c7dde2" if (gx + gy) % 2 else "#dbe9ec")
            s.rect(x + gx * tile, y + gy * tile, x + (gx + 1) * tile, y + (gy + 1) * tile, fill, width=max(2, s.w - 1))
    s.rect(x, y, x + GRID * tile, y + GRID * tile, None)
    if things:
        for name, (gx, gy) in THINGS.items():
            thing(s, name, x + (gx + 0.5) * tile, y + (gy + 0.5) * tile, tile)


def flag(s: Sheet, x: float, y: float, side: str, height: float) -> None:
    """A red pennant on a grey pole standing in a claw at x, y. It flies away from Cog, toward `side`."""
    top = y - height
    s.line([(x, y + 0.05), (x, top)], fill=NAVY, width=round(0.07 * PPI))
    s.line([(x, y + 0.04), (x, top + 0.01)], fill="#c9d2da", width=round(0.035 * PPI))
    sign = -1 if side == "left" else 1
    s.poly([(x, top), (x + sign * height * 0.42, top + height * 0.16), (x, top + height * 0.32)], RED)


def cog_with_flag(s: Sheet, sp: dict, seen: str, side: str, cx: float, foot: float, height: float) -> None:
    """Cog from the front or the back, with the flag in the claw on that side of the picture."""
    w, _ = s.paste(sp[f"cog-{seen}"], cx, foot, height)
    claw_x = cx + (-1 if side == "left" else 1) * w * 0.455
    flag(s, claw_x, foot - height * 0.20, side, height * 0.62)


def zip_back(sp: dict) -> Image.Image:
    """Zip from behind: the same robot with a plain back plate where the lens is."""
    im = sp["zip-front"].copy()
    d = ImageDraw.Draw(im)
    w, h = im.size
    cx, cy, r = w * 0.455, h * 0.555, w * 0.20
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill="#ffffff")
    for i in (-1, 0, 1):   # three vent slots
        d.rounded_rectangle([cx - r * 0.55, cy + i * r * 0.42 - 5, cx + r * 0.55, cy + i * r * 0.42 + 5], 4, fill="#8a96a8", outline=NAVY, width=3)
    return im


def draw() -> None:
    sp = sprites()

    # Puzzle 1, the scene: only the plate and its towers. Cog and Zip are added by the page's prompt.
    s = Sheet()
    plate_scene(s, 1.4, 7.5, 0.8)
    s.save("p1-plate")

    # Puzzle 1, the four photos
    s, where = Sheet(), cards(**BIG)
    for k, (x, y) in where.items():
        card(s, x, y, 3.4)
        if P1_CHOICES[k] == "front":
            plate_front(s, x + 0.3, y + 0.3, 2.8)
        else:
            plate_top(s, x + 0.35, y + 0.35, 2.7, P1_CHOICES[k])
    s.save("p1-choices")
    letters(f"p1-choices, promoted with --shrink {BIG_SHRINK}", {k: shrunk(x - 0.42, y + 0.5) for k, (x, y) in where.items()})

    # Puzzle 1, the answer: the photo from above, large, with Zip beside it
    s = Sheet()
    card(s, 0.9, 3.35, 4.3)
    plate_top(s, 1.3, 3.75, 3.5, P1_TRUE)
    s.oval(6.6, 7.55, 0.6, 0.09, SHADOW, None)
    s.paste(sp["zip-front"], 6.6, 6.3, 1.7)
    s.save("p1-answer")

    # Puzzle 2, the scene: Cog from the front with the flag on the reader's left. Zip hovers behind him.
    s = Sheet()
    s.poly([(1.2, 7.95), (7.3, 7.95), (6.5, 6.7), (2.0, 6.7)], "#dbe9ec")
    s.oval(5.75, 7.0, 0.5, 0.1, SHADOW, None)
    s.paste(sp["zip-front"], 5.75, 4.9, 1.25)
    s.oval(3.9, 7.62, 1.5, 0.16, SHADOW, None)
    cog_with_flag(s, sp, "front", "left", 3.9, 7.7, 4.3)
    s.save("p2-scene")

    # Puzzle 2, the four photos
    s, where = Sheet(), cards(**BIG)
    for k, (x, y) in where.items():
        card(s, x, y, 3.4)
        seen, side = P2_CHOICES[k]
        cog_with_flag(s, sp, seen, side, x + 1.7, y + 3.18, 2.8)
    s.save("p2-choices")
    letters(f"p2-choices, promoted with --shrink {BIG_SHRINK}", {k: shrunk(x - 0.42, y + 0.5) for k, (x, y) in where.items()})

    # Puzzle 2, the answer: the same moment from where Zip is. Zip is near and large, seen from behind.
    s = Sheet()
    s.poly([(1.0, 7.95), (7.5, 7.95), (6.6, 6.5), (1.9, 6.5)], "#dbe9ec")
    s.oval(4.6, 7.2, 1.2, 0.14, SHADOW, None)
    cog_with_flag(s, sp, "back", "right", 4.6, 7.28, 3.6)
    s.paste(zip_back(sp), 1.75, 6.9, 2.0)
    s.save("p2-answer")

    # Puzzle 3, the scene: only the pad with its hole, lying on the workbench. Cog and Zip are added by the page's prompt.
    s = Sheet()
    pad_scene(s, 1.1, 7.6, 0.72)
    s.save("p3-pad")

    # Puzzle 3, the pad with its hole and the four loose pieces
    s = Sheet()
    pad(s, 0.75, 3.75, 0.62, filled=False)
    spots = {"A": (4.85, 3.15), "B": (6.35, 3.4), "C": (4.5, 6.15), "D": (6.4, 6.15)}
    for k, (x, y) in spots.items():
        piece(s, x, y, 0.44, PIECES[k])
    s.save("p3-choices")
    letters("p3-choices", {k: (x - 0.32, y + 0.2) for k, (x, y) in spots.items()})

    # Puzzle 3, the answer: piece B as it lay, one quarter turn to the left, and the pad made whole
    s = Sheet()
    piece(s, 1.0, 3.2, 0.48, PIECES["B"])
    s.d.arc([px(0.55), px(4.25), px(2.05), px(5.75)], 20, 150, fill=ACCENT, width=round(0.09 * PPI))   # under the piece, ending on the right with its head pointing up: a turn to the left
    a = math.radians(20)
    tip = (1.3 + 0.75 * math.cos(a), 5.0 + 0.75 * math.sin(a))
    s.poly([(tip[0] - 0.02, tip[1] - 0.3), (tip[0] - 0.19, tip[1] + 0.06), (tip[0] + 0.18, tip[1] + 0.02)], ACCENT, outline=None)
    piece(s, 1.25, 6.2, 0.48, normal(quarter_ccw(PIECES["B"])))
    arrow(s, [(2.65, 6.9), (3.75, 6.9)])
    pad(s, 4.25, 3.9, 0.66, filled=True)
    s.save("p3-answer")

    # Puzzle 4, the program: an empty screen for the five lines of type, Zip beaming it up, Cog reading
    s = Sheet()
    s.poly([(6.15, 6.75), (2.4, 6.05), (6.0, 6.05)], "#cdeff0", outline=None)
    s.rect(1.3, 2.95, 7.2, 6.05, "#e3f4f3", radius=0.18)
    s.oval(2.5, 7.9, 0.75, 0.09, SHADOW, None)
    s.paste(sp["cog-front"], 2.5, 7.95, 1.75)
    s.paste(sp["zip-front"], 6.3, 7.75, 1.35)
    s.save("p4-program")

    # Puzzle 4, the floor: Cog on the start tile, facing the reader
    tile, gx0, gy0 = 0.9, 2.0, 3.35
    s = Sheet()
    floor(s, gx0, gy0, tile)
    s.paste(sp["cog-front"], gx0 + (START[0] + 0.5) * tile, gy0 + (START[1] + 0.9) * tile, 1.2)
    s.save("p4-floor")

    # Puzzle 4, the answer: the floor page itself, with the way Cog rolls drawn on it as one arrow.
    # It is drawn on the master of the floor page, so that the four things look the same on both pages.
    master = BOOK / "lessons" / "program" / "benefit.jpg"
    way = run(PROGRAM)
    corners = [way[0]] + [way[i] for i in range(1, len(way) - 1)
                          if (way[i][0] - way[i - 1][0], way[i][1] - way[i - 1][1]) != (way[i + 1][0] - way[i][0], way[i + 1][1] - way[i][1])]
    end = way[-1]
    s = Sheet()
    if master.exists():
        import numpy as np
        s.im = Image.open(master).convert("RGB").resize((PX, PX), Image.LANCZOS)
        s.d = ImageDraw.Draw(s.im)
        a = np.asarray(s.im).astype(int)
        navy = (a[..., 0] < 80) & (a[..., 1] < 90) & (a[..., 2] < 120)
        cols = np.where(navy.sum(axis=0) > 0.3 * PX)[0]     # the long upright lines of the grid
        rows = np.where(navy.sum(axis=1) > 0.3 * PX)[0]
        gx0, gy0 = cols.min() / PPI - 0.125, rows.min() / PPI - 0.125
        tw, th = (cols.max() - cols.min()) / PPI / GRID, (rows.max() - rows.min()) / PPI / GRID   # the model drew the tiles a little wide
        assert 0.6 < tw < 1.1 and 0.6 < th < 1.1, "puzzle 4: the floor was not found on the master"
    else:
        tw = th = tile
        floor(s, gx0, gy0, tile)
        s.paste(sp["cog-front"], gx0 + (START[0] + 0.5) * tile, gy0 + (START[1] + 0.9) * tile, 1.2)
    pts = [(gx0 + (x + 0.5) * tw, gy0 + (y + 0.5) * th) for x, y in corners]
    pts[0] = (pts[0][0], gy0 + (START[1] + 1) * th + 0.04)                 # the arrow starts under Cog's feet
    pts.append((gx0 + (end[0] + 0.5) * tw, gy0 + end[1] * th - 0.03))     # and stops at the edge of the last tile
    arrow(s, pts, width=0.11, head=0.32)
    s.save("p4-answer")

    # The page for the child's own puzzle: the same floor, empty
    s = Sheet()
    floor(s, gx0, 3.1, tile, things=False, start=False)
    s.save("own-floor")


if __name__ == "__main__":
    check()
    if "--check" not in sys.argv:
        draw()
