# Shortcuts for the book factory. `just` with no arguments lists the recipes.
# Most recipes take the book's folder name and default to the first book.
# For the others, set it in front: `just book=<folder> promote ...`.
# The commands they run are described in docs/producing-a-book.md.

book := "helpful-little-tricks"
py := "python3"

# List the recipes
default:
    @just --list --unsorted

# --- Building -------------------------------------------------------------

# Build PDFs, covers, EPUB and previews, and run all checks (exits 1 if a check fails)
build b=book *flags:
    {{py}} -m factory.build {{b}} {{flags}}

# Build without writing preview images
build-fast b=book:
    {{py}} -m factory.build {{b}} --no-previews

# Show the check report from the last build
checks b=book:
    cat build/{{b}}/checks.txt

# List the preview images the last build wrote
previews b=book:
    ls -1 books/{{b}}/previews

# --- Artwork (only through factory.art, ADR 0010) -------------------------

# Draft an illustration at 1K with the draft model, e.g. `just draft lessons/<slug>:trick 2`
draft target count="1" b=book:
    {{py}} -m factory.art page {{b}} {{target}} --count {{count}}

# One prompt on several image models, side by side, e.g. `just compare story/<slug>:left --seed 7`
compare target *flags:
    {{py}} -m factory.art compare {{book}} {{target}} {{flags}}

# A benchmark of image models or wording, e.g. `just bench models --dry-run`. Belongs to no book.
bench name *flags:
    {{py}} -m factory.art bench {{name}} {{flags}}

# A free image for no book, e.g. `just image fox --prompt "a fox in snow" --style gouache`. Saved in build/images/.
[positional-arguments]
image name *flags:
    {{py}} -m factory.art image "$@"

# Measure the text area of one or more drafts or renders
clear target +images:
    {{py}} -m factory.art clear {{book}} {{target}} {{images}}

# Re-render an approved draft at 4K with the quality model
finalize target draft b=book:
    {{py}} -m factory.art finalize {{b}} {{target}} {{draft}}

# Make a reviewed 4K image a master (extra flags: --shrink N, --fade-top N, --keep-paper)
promote candidate master *flags:
    {{py}} -m factory.art promote {{book}} {{candidate}} {{master}} {{flags}}

# Image spend so far against the budget in book.yaml
spend b=book:
    {{py}} -m factory.art spend {{b}}

# What an image model accepts and costs (the quality model if none given)
model *m:
    {{py}} -m factory.art model {{m}}

# --- Session setup --------------------------------------------------------

# Install the Python packages and pull the artwork from Git LFS
setup:
    pip install --quiet -r requirements.txt
    just lfs

# Pull artwork from Git LFS, clearing the setting a failed pull leaves behind
lfs:
    git lfs pull || { url=$(git remote get-url origin); git config --unset-all "lfs.${url%.git}.git/info/lfs.access"; git lfs pull; }

# Update the branches with `git up`, then pull the artwork from Git LFS
pull:
    git up
    just lfs

# Report which tools a session needs are present
doctor:
    #!/usr/bin/env bash
    ok=0
    for cmd in python3 java epubcheck git-lfs just; do
      if command -v "$cmd" >/dev/null; then echo "ok       $cmd"; else echo "MISSING  $cmd"; ok=1; fi
    done
    for mod in weasyprint fontTools jinja2 PIL yaml numpy requests; do
      if python3 -c "import $mod" 2>/dev/null; then echo "ok       python: $mod"; else echo "MISSING  python: $mod"; ok=1; fi
    done
    pointers=$(git lfs ls-files 2>/dev/null | grep -c ' - ' || true)
    if [ "$pointers" -gt 0 ]; then echo "MISSING  $pointers LFS files not pulled (run: just lfs)"; ok=1; else echo "ok       LFS artwork pulled"; fi
    exit $ok

# --- Documentation --------------------------------------------------------

# Check every relative link in every .md file
links:
    #!/usr/bin/env python3
    import re, sys
    from pathlib import Path
    bad = 0
    for md in sorted(Path(".").rglob("*.md")):
        if any(part in {"build", ".git", "node_modules"} for part in md.parts):
            continue
        if md.name == "template.md":  # placeholder links like NNNN-title.md
            continue
        text = re.sub(r"```.*?```", "", md.read_text(encoding="utf-8"), flags=re.S)
        for target in re.findall(r"\]\(([^)\s]+)\)", text):
            if re.match(r"^[a-z]+:", target) or target.startswith("#"):
                continue
            path = target.split("#", 1)[0]
            if path and not (md.parent / path).exists():
                print(f"{md}: broken link {target}")
                bad += 1
    print(f"{bad} broken link(s)" if bad else "All relative links resolve")
    sys.exit(1 if bad else 0)
