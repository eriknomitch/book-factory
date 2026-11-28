# 0028. Art styles shared across books

- Status: Accepted
- Date: 2026-11-28
- Decided by: an agent, under [0006](0006-agents-decide-under-delegation.md), at the owner's request

## Context

The owner asked whether art styles should be defined outside the books.

Until now each book carried its painting style in its own folder: `art/style.txt` (the words sent with every image request), `art/paper.jpg` (the blank paper sheet behind text-only pages), and in `book.yaml` the paper colour and the image model. The second book, Erik Mooves In, was painted in the first book's style on purpose ([ADR 0026](0026-the-story-characters-and-painting-style-of-erik-mooves-in.md)), so it got there by copying:

- The two `paper.jpg` files were the same file, byte for byte.
- `colors.paper` and `art.model` were the same value in both `book.yaml` files.
- The two `style.txt` files opened with the same paragraph on technique, worded slightly differently, and ended with the same rule against text. Between them sat what really differs: each book's palette and its characters.

A third book in the same look would copy them again, and a fix to one copy (such as "Every hand has five fingers", which only the second book had) would not reach the others.

This is a factory decision. The placement rule in [AGENTS.md](../../AGENTS.md) puts anything that is true for a second book in the factory.

## Decision

Art styles live in a library at the root of the repository, `styles/<name>/`, and a book names the one it uses in `book.yaml` as `art.style`. Both books use the first style, `watercolor-pencil`.

A style holds what books painted the same way share:

| File | Holds |
|---|---|
| `style.yaml` | A description, the image model, the paper colour, the paper image, and optional style-only reference images |
| `style.txt` | The painting technique and the rules every picture keeps. `{subject}` marks where the book's own words go. |
| `paper.jpg` | The blank paper sheet (Git LFS) |

A book keeps what is its own:

| File | Holds |
|---|---|
| `art/subject.txt` | The palette, the characters, and the places, in words. It replaces the book's `art/style.txt`. |
| `art/layout.txt` | The composition rule. It belongs to the book's page design, not to the painting style, and the two books' rules differ. |
| `art.references` | The character sheets and other references |
| `art.budget_usd`, `art/spend.csv` | Money is counted per book |

The prompt for a page is the style's `style.txt` with the book's `subject.txt` in place of `{subject}`, then the page's own prompt, then the book's `layout.txt`. The references sent are the book's, then the style's.

A book may still override the style: `art.model`, `art.paper` and `colors.paper` in its `book.yaml` win over the style's values. `factory.art paper` writes a new sheet to the book's own `art/paper.jpg` and never into a shared style, because other books use it.

`factory/style.py` reads a book's `book.yaml` and fills in its style's settings. The build and the art tool both read a book's settings through it.

### What the move changed

The built books did not change. Both books were built before and after the move, and all four interior PDFs render the same on every page, with the same content and image streams. Only the internal image names, which WeasyPrint derives from an image's path, and the cross-reference offsets that follow from them, differ. The cover PDFs, the ebook covers, the EPUB pages, and every preview image are byte for byte the same. The EPUB package differs only in its build time, as it does on every build. All checks pass: 853 for Helpful Little Tricks and 259 for Erik Mooves In.

The words sent for a future drawing did change, on purpose, because one shared paragraph replaced two near copies. Every page of a book changed in the same way:

| Book | Words added to every request |
|---|---|
| Helpful Little Tricks | "painting" in "the painting style of the reference images"; "Not glossy, not 3D, not digital."; "Every hand has five fingers." |
| Erik Mooves In | "under objects" in "soft watercolor shadows under objects" |

The palette now starts a paragraph of its own instead of ending the technique paragraph. No masters were drawn again. Both books are finished, so this matters only for a page drawn again later. The model, the references, and the composition rules sent are unchanged for every page.

## Alternatives considered

| Alternative | Why not |
|---|---|
| Keep styles in the books and copy them for a new book | The copies had already started to drift apart, and a fix to one does not reach the others |
| Two styles, one for each book, so that not one word of a prompt changes | It would be a library of two copies of the same style. The words that differed were near copies, not two looks. |
| Put the palette and the characters in the style too | They are what makes each book its own. Two books in one style have different children and colours. |
| Put the composition rule (`layout.txt`) in the style | It follows from where the type sits on the page, which is the book's design. The two books' rules differ: one keeps room for a two-line headline, the other for four lines of story. |
| Let the book's `art.references` replace the style's instead of adding to them | A style's own references show its technique and should go with every request. Neither style has any yet. |

## Consequences

- A new book in an existing look sets `art.style`, writes `art/subject.txt` and `art/layout.txt`, and needs no paper sheet of its own.
- A new look is a new folder in `styles/`, described in [styles/README.md](../../styles/README.md).
- A change to a style's words or paper reaches every book that uses it, at its next drawing or build. A book that must not change should override the setting in its `book.yaml`, or move to a copy of the style under a new name.
- `book.yaml` no longer carries `colors.paper`, `art.model` or `art.paper` unless the book overrides the style.

## Verification

Run on 2026-11-28, before and after the move:

- `python3 -m factory.build helpful-little-tricks` and `python3 -m factory.build erik-mooves-in` pass every check. The outputs were compared as described above.
- The prompt and the references of every page target, for drafts and for 4K renders, were assembled without sending them (184 in all) and compared. The references and the model are the same for all 184. The words differ only as listed above.
