"""Generate illustration candidates through the OpenRouter image API.

Candidates are written under build/ (not tracked). A candidate becomes a master
only when it is promoted with `python3 -m factory.art promote`, after review.

Every call is appended to the book's spend ledger, and the tool refuses to call
the API once the book's art budget is used up.

Usage:
    python3 -m factory.art page BOOK TARGET [--resolution 1K|2K|4K] [--count N] [--model ID]
        TARGET is lessons/SLUG:trick, lessons/SLUG:benefit, story/SLUG:left, story/SLUG:right, or matter/NAME.
        The prompt is the book's art style (styles/<name>/style.txt, with the book's
        art/subject.txt in its place), then the page's own prompt, then the book's
        art/layout.txt. The references are the book's, then the style's.
    python3 -m factory.art finalize BOOK TARGET DRAFT [--resolution 4K]
        Re-render an approved low-resolution draft at print resolution, keeping
        its composition. Review the result again: it is a new painting.
    python3 -m factory.art generate BOOK NAME --prompt-file FILE [--ref IMG ...]
        [--model ID] [--resolution 1K|2K|4K] [--aspect 1:1] [--count N]
    python3 -m factory.art compare BOOK TARGET [--models ID ...] [--seed N] [--resolution 1K|2K|4K] [--quality Q]
    python3 -m factory.art compare BOOK NAME --prompt-file FILE [--ref IMG ...] [--aspect 1:1] ...
        One prompt on several image models, to see them side by side. With a TARGET the
        prompt and references are the page's, as `page` builds them. Each model is sent
        the same prompt, references, aspect ratio and seed, as far as it accepts them:
        a seed goes only to models that take one, and the report says which did.
        Without --models the models are COMPARE_MODELS below. The images and a labelled
        sheet.jpg go to build/BOOK/art/NAME/compare/NN-seedN/. Every image is counted
        against the budget and logged like any other.
    python3 -m factory.art clear BOOK TARGET IMAGE [IMAGE ...]
        How much of the page's text area a draft or a render has painted, measured
        the way the build measures a master. Spends nothing.
    python3 -m factory.art promote BOOK CANDIDATE MASTER [--fade-top PERCENT]
        Corrects the paper tone to the book's paper colour, resizes to the master
        size, and saves a JPEG inside the book folder. --fade-top fades the picture
        into blank paper above that height, for a render that let a tree trunk or a
        wall grow up into the headline area when its draft had stopped short.
        --shrink makes the whole picture that percent of its size, standing on the
        bottom edge with blank paper around it, when the type needs more room above.
        --mirror flips the picture left to right, for a figure that moves or looks
        the wrong way across a spread. Not for a picture where left and right matter.
    python3 -m factory.art paper BOOK MASTER
        Makes a blank paper image for text-only pages from the empty top of a master.
        It is written to the book's art/paper.jpg; set art.paper to use it in place of the style's.
    python3 -m factory.art spend BOOK
    python3 -m factory.art model [ID]
        What an image model accepts and what it costs, per provider. Needs no key
        and spends nothing. The same lookup decides what each request sends.
"""
from __future__ import annotations

import argparse
import base64
import concurrent.futures
import csv
import datetime
import functools
import io
import os
import random
import sys
import time
from pathlib import Path

import requests
import yaml
from PIL import Image

from .style import load_config, style_text

REPO = Path(__file__).resolve().parent.parent
API = "https://openrouter.ai/api/v1/images"
DEFAULT_MODEL = "google/gemini-nano-banana-2.1"
# What `compare` runs a prompt on when no --models are given. The owner's list, 2026-11-28.
COMPARE_MODELS = [
    "openai/gpt-image-2.5-sunburst",
    "google/gemini-2.5-flash-image",
    "google/gemini-nano-banana-2.1",
    "google/gemini-3.1-flash-image",
    "meta/muse-image",
    "black-forest-labs/flux.2-pro",
    "black-forest-labs/flux.2-klein-4b",
    "black-forest-labs/flux.2-max",
    "black-forest-labs/flux.2-flex",
    "black-forest-labs/flux-3-image-klein",
    "black-forest-labs/flux-3-image",
]
LEDGER_FIELDS = ["date", "model", "resolution", "cost_usd", "purpose", "output"]


def book_dir(book: str) -> Path:
    d = REPO / "books" / book
    if not d.is_dir():
        sys.exit(f"No such book: {d}")
    return d


def ledger_path(book: str) -> Path:
    return book_dir(book) / "art" / "spend.csv"


def spent(book: str) -> float:
    p = ledger_path(book)
    if not p.exists():
        return 0.0
    with p.open() as f:
        return sum(float(r["cost_usd"] or 0) for r in csv.DictReader(f))


def budget(book: str) -> float:
    return float(load_config(book_dir(book))["art"]["budget_usd"])


def log_spend(book: str, row: dict) -> None:
    p = ledger_path(book)
    new = not p.exists()
    with p.open("a", newline="") as f:
        w = csv.DictWriter(f, fieldnames=LEDGER_FIELDS)
        if new:
            w.writeheader()
        w.writerow(row)


def as_data_url(path: Path, max_side: int = 1536) -> str:
    """Reference images are sent downscaled: the model needs the look, not the pixels."""
    im = Image.open(path).convert("RGB")
    im.thumbnail((max_side, max_side), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=90)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()


@functools.lru_cache(maxsize=None)
def endpoints(model: str) -> list:
    """What each provider of an image model accepts and charges. This lookup is public."""
    r = requests.get(f"{API}/models/{model}/endpoints", timeout=60)
    if r.status_code == 404:
        sys.exit(f"No such image model: {model}. The list is at {API}/models")
    r.raise_for_status()
    return r.json().get("endpoints") or []


def accepted(model: str) -> dict:
    """The parameters a model accepts, merged over its providers."""
    merged: dict = {}
    for e in endpoints(model):
        for name, spec in (e.get("supported_parameters") or {}).items():
            have = merged.setdefault(name, dict(spec))
            if spec.get("type") == "enum":
                have["values"] = have["values"] + [v for v in spec["values"] if v not in have["values"]]
            elif spec.get("type") == "range":
                have["max"] = max(have["max"], spec["max"])
    return merged


def build_payload(prompt: str, refs: list[Path], model: str, resolution: str, aspect: str, quality: str | None,
                  seed: int | None = None, trim_refs: bool = False) -> dict:
    """The request for one image, holding only parameters the model accepts.

    Models differ: on 2026-11-22 the Gemini and Flux models took a resolution tier
    and the OpenAI models took a quality tier instead. The model's own parameter
    list decides, so a value the model would refuse stops the run before any spend.

    A seed is sent only to a model that takes one: `"seed" in payload` tells the caller.
    With trim_refs, a model that takes fewer references gets the first ones it has room for.
    """
    params = accepted(model)

    def takes(name: str, value: str) -> bool:
        spec = params.get(name)
        if spec is None:
            return False
        if spec.get("type") == "enum" and value not in spec["values"]:
            sys.exit(f"{model} does not accept {name} {value!r}. It accepts: {', '.join(spec['values'])}")
        return True

    payload = {"model": model, "prompt": prompt}
    if takes("aspect_ratio", aspect):
        payload["aspect_ratio"] = aspect
    if takes("resolution", resolution):
        payload["resolution"] = resolution
    if "quality" in params and (quality or "resolution" not in params) and takes("quality", quality or "high"):
        payload["quality"] = quality or "high"
    if "png" in params.get("output_format", {}).get("values", []):
        payload["output_format"] = "png"
    if seed is not None and "seed" in params:
        payload["seed"] = seed
    if refs:
        most = params.get("input_references", {}).get("max", 0)
        if trim_refs:
            refs = refs[:most]
        if len(refs) > most:
            sys.exit(f"{model} takes at most {most} reference images. {len(refs)} were given.")
        if refs:
            payload["input_references"] = [
                {"type": "image_url", "image_url": {"url": as_data_url(r)}} for r in refs
            ]
    return payload


def call(payload: dict):
    # In cloud sessions the network proxy injects the real key; the variable is
    # only read when the tool runs somewhere without that proxy.
    key = os.environ.get("OPENROUTER_API_KEY", "proxy-injected")
    last = None
    for attempt in range(8):
        r = requests.post(API, json=payload, headers={"Authorization": f"Bearer {key}"}, timeout=900)
        if r.status_code == 200:
            body = r.json()
            return base64.b64decode(body["data"][0]["b64_json"]), float(body.get("usage", {}).get("cost") or 0)
        last = f"{r.status_code}: {r.text[:400]}"
        # OpenRouter reserves credit for every request in flight. With a small
        # balance, parallel requests are refused with this 402 until others finish.
        in_flight = r.status_code == 402 and "in_flight" in r.text
        if r.status_code in (400, 401, 402, 403) and not in_flight:
            break  # a retry cannot fix these
        time.sleep(20 if in_flight else 10 * (attempt + 1))
    raise RuntimeError(f"Image API failed ({payload['model']}) {last}")


def page_spec(book: str, target: str) -> tuple[str, dict]:
    """Return (candidate name, page data) for lessons/SLUG:trick, lessons/SLUG:benefit, story/SLUG:left,
    story/SLUG:right or matter/NAME."""
    path, _, part = target.partition(":")
    d = book_dir(book)
    if part:
        data = "spread.yaml" if path.startswith("story/") else "lesson.yaml"
        return f"{path}/{part}", yaml.safe_load((d / path / data).read_text())[part]
    return path, yaml.safe_load((d / f"{path}.yaml").read_text())


def page_request(book: str, target: str) -> tuple[str, str, list[str], dict]:
    """Return (candidate name, full prompt, reference images, art settings) for a page of a book."""
    d = book_dir(book)
    book_cfg = load_config(d)
    cfg = book_cfg["art"]
    name, page = page_spec(book, target)
    layout = (d / "art" / "layout.txt").read_text().format(clear_top=page.get("clear_top", cfg["clear_top"]))
    prompt = "\n\n".join([style_text(d, book_cfg), page["prompt"].strip(), layout.strip()])
    return name, prompt, [str(d / r) for r in cfg["references"] + page.get("references", [])], cfg


def cmd_page(a) -> None:
    name, a.prompt_text, a.ref, cfg = page_request(a.book, a.target)
    a.name, a.model, a.aspect, a.quality = name, a.model or cfg["model"], "1:1", None
    cmd_generate(a)


FINALIZE = (
    "Repaint the first reference image at high resolution. Keep it the same picture: the same composition, "
    "the same positions and sizes of everything, the same poses, expressions, colours and empty areas, and the "
    "same number of fingers, objects and arrows pointing the same way. Only add {detail}. "
    "Do not add, remove or move anything."
)


def cmd_finalize(a) -> None:
    d = book_dir(a.book)
    book_cfg = load_config(d)
    cfg = book_cfg["art"]
    name, _ = page_spec(a.book, a.target)
    style = style_text(d, book_cfg)
    a.prompt_text = FINALIZE.format(detail=cfg["detail"]) + "\n\n" + style
    a.ref = [a.draft] + [str(d / r) for r in cfg["references"][:1]]
    a.name, a.model, a.aspect, a.quality, a.count = name + "/final", a.model or cfg["model"], "1:1", None, 1
    cmd_generate(a)


def cmd_generate(a) -> None:
    total, cap = spent(a.book), budget(a.book)
    if total >= cap:
        sys.exit(f"Art budget used up: ${total:.2f} of ${cap:.2f}. Raising it is the owner's decision.")
    prompt = getattr(a, "prompt_text", None) or Path(a.prompt_file).read_text().strip()
    refs = [Path(r) for r in a.ref]
    payload = build_payload(prompt, refs, a.model, a.resolution, a.aspect, a.quality)
    out_dir = REPO / "build" / a.book / "art" / a.name
    out_dir.mkdir(parents=True, exist_ok=True)
    existing = len(list(out_dir.glob("*.png")))
    tag = a.model.split("/")[-1]

    def one(i: int):
        data, cost = call(payload)
        im = Image.open(io.BytesIO(data)).convert("RGB")
        out = out_dir / f"{existing + i + 1:02}-{tag}-{a.resolution}.png"
        im.save(out)
        return out, im.size, cost

    with concurrent.futures.ThreadPoolExecutor(max_workers=a.count) as ex:
        futures = [ex.submit(one, i) for i in range(a.count)]
        for f in concurrent.futures.as_completed(futures):
            try:
                out, size, cost = f.result()
            except Exception as e:  # report and keep the other candidates
                print(f"FAILED: {e}")
                continue
            log_spend(a.book, {
                "date": datetime.date.today().isoformat(), "model": a.model,
                "resolution": a.resolution, "cost_usd": f"{cost:.4f}",
                "purpose": a.name, "output": out.relative_to(REPO).as_posix(),
            })
            print(f"{out.relative_to(REPO)}  {size[0]}x{size[1]}  ${cost:.4f}")
    print(f"Spent so far: ${spent(a.book):.2f} of ${cap:.2f}")


def contact_sheet(shots: list[tuple[str, Path]], out: Path, height: int = 768) -> None:
    """The images side by side at one height, each with its label underneath."""
    from PIL import ImageDraw, ImageFont
    font = ImageFont.load_default(size=22)
    gap, strip = 16, 44
    tiles = []
    for label, path in shots:
        im = Image.open(path).convert("RGB")
        tiles.append((label, im.resize((round(im.width * height / im.height), height), Image.LANCZOS)))
    sheet = Image.new("RGB", (sum(t.width for _, t in tiles) + gap * (len(tiles) + 1), height + strip + gap), "white")
    draw, x = ImageDraw.Draw(sheet), gap
    for label, tile in tiles:
        sheet.paste(tile, (x, gap))
        draw.text((x, gap + height + 8), label, fill="black", font=font)
        x += tile.width + gap
    sheet.save(out, "JPEG", quality=90)


def cmd_compare(a) -> None:
    """One prompt on several models, each sent the same request as far as it accepts it."""
    total, cap = spent(a.book), budget(a.book)
    if total >= cap:
        sys.exit(f"Art budget used up: ${total:.2f} of ${cap:.2f}. Raising it is the owner's decision.")
    if a.prompt_file:
        name, prompt, refs = a.target, Path(a.prompt_file).read_text().strip(), a.ref
    else:
        name, prompt, refs, _ = page_request(a.book, a.target)
        refs = refs + a.ref
    models = list(dict.fromkeys(a.models or COMPARE_MODELS))
    seed = a.seed if a.seed is not None else random.randrange(2**31)

    # Build every request first. A model that would refuse a value is left out, and the others still run.
    jobs = []
    for model in models:
        try:
            payload = build_payload(prompt, [Path(r) for r in refs], model, a.resolution, a.aspect, a.quality,
                                    seed=seed, trim_refs=True)
        except SystemExit as e:
            print(f"SKIPPED {model}: {e}")
            continue
        notes = [f"seed {seed}" if "seed" in payload else "takes no seed"]
        notes += [f"{k} {payload[k]}" for k in ("resolution", "quality") if k in payload]
        sent = len(payload.get("input_references", []))
        if sent < len(refs):
            notes.append(f"first {sent} of {len(refs)} references")
        jobs.append((model, payload, ", ".join(notes)))
    if not jobs:
        sys.exit("No model could take this request.")

    parent = REPO / "build" / a.book / "art" / name / "compare"
    parent.mkdir(parents=True, exist_ok=True)
    out_dir = parent / f"{len([p for p in parent.iterdir() if p.is_dir()]) + 1:02}-seed{seed}"
    out_dir.mkdir()
    (out_dir / "prompt.txt").write_text(prompt + "\n")

    def one(model: str, payload: dict):
        data, cost = call(payload)
        im = Image.open(io.BytesIO(data)).convert("RGB")
        out = out_dir / (model.replace("/", "--") + ".png")
        im.save(out)
        return out, im.size, cost

    shots = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=len(jobs)) as ex:
        futures = {ex.submit(one, model, payload): (model, notes) for model, payload, notes in jobs}
        for f in concurrent.futures.as_completed(futures):
            model, notes = futures[f]
            try:
                out, size, cost = f.result()
            except Exception as e:  # report and keep the other models
                print(f"FAILED  {model}: {e}")
                continue
            log_spend(a.book, {
                "date": datetime.date.today().isoformat(), "model": model,
                "resolution": a.resolution, "cost_usd": f"{cost:.4f}",
                "purpose": f"{name}/compare", "output": out.relative_to(REPO).as_posix(),
            })
            shots[model] = out
            print(f"{out.relative_to(REPO)}  {size[0]}x{size[1]}  ${cost:.4f}  ({notes})")
    if shots:
        sheet = out_dir / "sheet.jpg"
        contact_sheet([(m, shots[m]) for m in models if m in shots], sheet)
        print(f"Side by side: {sheet.relative_to(REPO)}")
    print(f"Spent so far: ${spent(a.book):.2f} of ${cap:.2f}")


def match_paper(im: Image.Image, target_hex: str) -> Image.Image:
    """Scale each colour channel so the empty paper at the top of the image has the book's paper colour.

    Every generated image comes back with a slightly different paper tone. Facing
    pages would not match, and text-only pages use a flat fill of the paper colour.
    """
    import numpy as np
    a = np.asarray(im, dtype=np.float32)
    h, w = a.shape[:2]
    band = a[int(h * 0.03):int(h * 0.2), int(w * 0.05):int(w * 0.95)].reshape(-1, 3)
    target = np.array([int(target_hex.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4)], dtype=np.float32)
    gain = target / np.median(band, axis=0)
    if np.abs(gain - 1).max() > 0.08:
        sys.exit(f"Paper tone is too far from the book's paper colour to correct (gain {gain.round(3)}). Is the top of the image empty paper?")
    return Image.fromarray(np.clip(a * gain, 0, 255).round().astype(np.uint8))


def cmd_clear(a) -> None:
    """Share of the page's text area that is painted, for candidates that are not masters yet."""
    from . import checks
    from .book import load, page_for
    book = load(a.book)
    page = page_for(book, a.target)
    bottom = checks.text_zone_bottom(book, page)
    bad = False
    for f in a.image:
        busy = checks.busy_fraction(Path(f), book, bottom)
        bad = bad or busy > 0.01
        print(f"{'ok  ' if busy <= 0.01 else 'FAIL'} {busy:6.1%} of the text area is painted (limit 1%)  {f}")
    sys.exit(1 if bad else 0)


def fade_top(im: Image.Image, paper: Image.Image, percent: float) -> Image.Image:
    """Blank paper above (percent - 5)% of the height, the untouched picture below percent%, a soft ramp between."""
    import numpy as np
    h = im.height
    y = np.arange(h, dtype=np.float32) / h * 100
    ramp = np.clip((y - (percent - 5)) / 5, 0, 1)
    ramp = ramp * ramp * (3 - 2 * ramp)  # ease in and out, like a wash running dry
    mask = Image.fromarray((np.repeat(ramp[:, None], im.width, axis=1) * 255).astype(np.uint8))
    return Image.composite(im, paper.resize(im.size, Image.LANCZOS), mask)


def shrink(im: Image.Image, paper: Image.Image, percent: float) -> Image.Image:
    """The picture at percent% of its size, centred on the bottom edge of a sheet of blank paper, edges faded in."""
    from PIL import ImageDraw, ImageFilter
    w = round(im.width * percent / 100)
    small = im.resize((w, w), Image.LANCZOS)
    out = paper.resize(im.size, Image.LANCZOS)
    edge = max(12, w // 40)
    mask = Image.new("L", small.size, 0)
    # no fade along the bottom, where the picture still meets the page edge
    ImageDraw.Draw(mask).rectangle((edge, edge, w - edge, w + edge), fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(edge / 2.5))
    out.paste(small, ((im.width - w) // 2, im.height - w), mask)
    return out


def cmd_promote(a) -> None:
    """Copy a reviewed candidate into the book as a master (JPEG, quality 95, full chroma)."""
    cfg = load_config(book_dir(a.book))
    size = a.size or cfg["art"]["master_px"]
    src, dst = Path(a.candidate), book_dir(a.book) / a.master
    im = Image.open(src).convert("RGB")
    if im.width != im.height or im.width < size:
        sys.exit(f"Candidate is {im.width} x {im.height}; a master must be square and at least {size} px.")
    if not a.keep_paper:
        im = match_paper(im, cfg["colors"]["paper"])
    im = im.resize((size, size), Image.LANCZOS)
    if a.mirror:
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
    if a.shrink:
        im = shrink(im, Image.open(cfg["art"]["paper"]).convert("RGB"), a.shrink)
    if a.fade_top:
        im = fade_top(im, Image.open(cfg["art"]["paper"]).convert("RGB"), a.fade_top)
    dst.parent.mkdir(parents=True, exist_ok=True)
    im.save(dst, "JPEG", quality=95, subsampling=0)
    print(f"{dst.relative_to(REPO)}  {im.size[0]}x{im.size[1]}  {dst.stat().st_size / 1e6:.1f} MB")


def cmd_paper(a) -> None:
    """Make the blank paper image for text-only pages from the empty top of a master."""
    src = Image.open(book_dir(a.book) / a.master).convert("RGB")
    band = src.crop((0, 0, src.width, int(src.height * a.fraction)))
    flipped = band.transpose(Image.FLIP_TOP_BOTTOM)
    out = Image.new("RGB", src.size)
    y, i = 0, 0
    while y < src.height:  # mirror the band down the page so the joins fall on matching edges
        out.paste(band if i % 2 == 0 else flipped, (0, y))
        y, i = y + band.height, i + 1
    # Paint out stray specks: anything that stands out from its blurred surroundings
    # by more than paper grain does is replaced with the surrounding tone.
    import numpy as np
    from PIL import ImageFilter
    soft = out.filter(ImageFilter.GaussianBlur(20))
    x, y0 = np.asarray(out, dtype=np.int16), np.asarray(soft, dtype=np.int16)
    mask = Image.fromarray(((np.abs(x - y0).max(axis=2) > 12) * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(9))
    out = Image.composite(soft, out, mask.filter(ImageFilter.GaussianBlur(2)))
    # Written to the book, never to the shared style: other books use the style's sheet.
    dst = book_dir(a.book) / "art" / "paper.jpg"
    out.save(dst, "JPEG", quality=95, subsampling=0)
    print(f"{dst.relative_to(REPO)}  {out.size[0]}x{out.size[1]}")
    print("To use it, set `art.paper: art/paper.jpg` in book.yaml. Until then the book uses its style's paper.")


def cmd_spend(a) -> None:
    print(f"${spent(a.book):.2f} of ${budget(a.book):.2f}")


def cmd_model(a) -> None:
    def show(spec: dict) -> str:
        if spec.get("type") == "enum":
            return " | ".join(spec["values"])
        if spec.get("type") == "range":
            return f"{spec['min']} to {spec['max']}"
        return "accepted"

    print(a.model)
    for e in endpoints(a.model):
        print(f"\n  Provider: {e.get('provider_name')}")
        for name, spec in (e.get("supported_parameters") or {}).items():
            print(f"    {name}: {show(spec)}")
        for line in e.get("pricing") or []:
            variant = f" at {line['variant']}" if line.get("variant") else ""
            print(f"    price: US${line['cost_usd']:g} per {line['unit']} of {line['billable']}{variant}")


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    g = sub.add_parser("generate")
    g.add_argument("book")
    g.add_argument("name", help="what the image is for, e.g. righty-tighty/trick")
    g.add_argument("--prompt-file", required=True)
    g.add_argument("--ref", action="append", default=[])
    g.add_argument("--model", default=DEFAULT_MODEL)
    g.add_argument("--resolution", default="1K")
    g.add_argument("--aspect", default="1:1")
    g.add_argument("--quality", default=None)
    g.add_argument("--count", type=int, default=1)
    g.set_defaults(fn=cmd_generate)
    pg = sub.add_parser("page")
    pg.add_argument("book")
    pg.add_argument("target")
    pg.add_argument("--model", default=None)
    pg.add_argument("--resolution", default="1K")
    pg.add_argument("--count", type=int, default=1)
    pg.set_defaults(fn=cmd_page)
    cp = sub.add_parser("compare")
    cp.add_argument("book")
    cp.add_argument("target", help="a page target as for `page`, or with --prompt-file a name for the output folder")
    cp.add_argument("--prompt-file", default=None, help="send this text as the whole prompt, in place of a page's")
    cp.add_argument("--ref", action="append", default=[], help="a reference image; with a page target, added after the page's own")
    cp.add_argument("--models", nargs="+", default=None, help="default: " + " ".join(COMPARE_MODELS))
    cp.add_argument("--seed", type=int, default=None, help="default: one drawn at random and shared by every model that takes a seed")
    cp.add_argument("--resolution", default="1K")
    cp.add_argument("--aspect", default="1:1")
    cp.add_argument("--quality", default=None)
    cp.set_defaults(fn=cmd_compare)
    fz = sub.add_parser("finalize")
    fz.add_argument("book")
    fz.add_argument("target")
    fz.add_argument("draft")
    fz.add_argument("--model", default=None)
    fz.add_argument("--resolution", default="4K")
    fz.set_defaults(fn=cmd_finalize)
    m = sub.add_parser("promote")
    m.add_argument("book")
    m.add_argument("candidate")
    m.add_argument("master", help="path inside the book folder")
    m.add_argument("--size", type=int, default=None, help="square size in px; default is art.master_px in book.yaml")
    m.add_argument("--keep-paper", action="store_true", help="do not correct the paper tone")
    m.add_argument("--shrink", type=float, default=None, help="make the picture this percent of its size, standing on the bottom edge")
    m.add_argument("--fade-top", type=float, default=None, help="fade the picture into blank paper above this percent of the height")
    m.add_argument("--mirror", action="store_true", help="flip the picture left to right")
    m.set_defaults(fn=cmd_promote)
    cl = sub.add_parser("clear")
    cl.add_argument("book")
    cl.add_argument("target")
    cl.add_argument("image", nargs="+")
    cl.set_defaults(fn=cmd_clear)
    pp = sub.add_parser("paper")
    pp.add_argument("book")
    pp.add_argument("master", help="a master inside the book folder whose top is empty paper")
    pp.add_argument("--fraction", type=float, default=0.3, help="how much of the top is empty")
    pp.set_defaults(fn=cmd_paper)
    s = sub.add_parser("spend")
    s.add_argument("book")
    s.set_defaults(fn=cmd_spend)
    md = sub.add_parser("model")
    md.add_argument("model", nargs="?", default=DEFAULT_MODEL)
    md.set_defaults(fn=cmd_model)
    a = p.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
