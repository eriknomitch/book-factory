#!/usr/bin/env python3
"""Check every relative link in every Markdown file of the repository.

    python3 .claude/skills/review-book/scripts/check_links.py

Run it after adding, moving, or renaming a file. A link inside a fenced code block is skipped,
and so is the placeholder link in the ADR template.
"""
import re
import sys

from _common import REPO


def main() -> None:
    broken = 0
    for f in sorted(REPO.rglob("*.md")):
        if any(part in (".git", "build", "node_modules") for part in f.parts) or f.name == "template.md":
            continue
        text = re.sub(r"```.*?```", "", f.read_text(), flags=re.S)
        for m in re.finditer(r"\]\(([^)#\s]+)(#[^)]*)?\)", text):
            target = m.group(1)
            if re.match(r"[a-z]+:", target):
                continue
            if not (f.parent / target).resolve().exists():
                print(f"BROKEN  {f.relative_to(REPO)}: {target}")
                broken += 1
    print(f"{broken} broken relative link(s)")
    sys.exit(1 if broken else 0)


if __name__ == "__main__":
    main()
