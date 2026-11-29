# Art styles

A style is a way of painting that more than one book can use. Each folder here is one style. A book names its style in `book.yaml`:

```yaml
art:
  style: watercolor-pencil
```

The decision is [ADR 0028](../docs/adrs/0028-art-styles-shared-across-books.md).

## The styles

| Style | Look | Used by |
|---|---|---|
| [watercolor-pencil](watercolor-pencil/style.txt) | Soft watercolor washes with warm brown colored-pencil outlines, on cream paper with a visible grain | [Helpful Little Tricks](../books/helpful-little-tricks/README.md), [Erik Mooves In](../books/erik-mooves-in/README.md) |
| [cut-paper-collage](cut-paper-collage/style.txt) | Hand-painted paper, cut or torn, glued flat on white board. No outlines. | No book yet |
| [gouache](gouache/style.txt) | Opaque, matte paint in flat shapes on warm off-white paper. No outlines. | [Three Knocks](../books/three-knocks/README.md) |
| [block-print](block-print/style.txt) | A relief print in a few flat inks on off-white paper, slightly out of register, with details carved out | No book yet |
| [technical-drawing](technical-drawing/style.txt) | A crisp technical illustration, like a brick set's building instructions crossed with a robot engineer's drawing: ruled edges, one even navy outline, flat colours, on a flat pale grey-white sheet | [Brick Bot Puzzles](../books/brick-bot-puzzles/README.md) |

The three painted and printed styles after the first were added on 2026-11-28 ([ADR 0029](../docs/adrs/0029-three-more-art-styles.md), [research](../docs/research/2026-11-28-illustration-styles.md)). Each has a sample picture in its `references/` folder. They were tried on two pictures each. `gouache` has since been used for every picture of one book, on 2026-11-29; the other two have been used on no book.

`technical-drawing` was added the same day, at the owner's request for a technological, robotic look ([ADR 0034](../docs/adrs/0034-a-technical-drawing-art-style.md)). It is the one style that is not a hand-made look: its sheet is flat, with no grain. It has been used for every picture of one book.

## What a style holds, and what a book keeps

```
styles/<name>/
  style.yaml     description, paper_color, paper, detail, references
  style.txt      the painting technique and the rules every picture keeps;
                 {subject} marks where the book's subject.txt goes
  paper.jpg      the blank paper sheet behind text-only pages (Git LFS)
  references/    optional images that show the style alone

books/<book>/art/
  subject.txt    the book's palette, characters and places, in words
  layout.txt     the composition rule that keeps the book's text area empty
  references/    the book's character sheets
  spend.csv      the book's image spend
```

The prompt for a page is the style's `style.txt` with the book's `subject.txt` put in place of `{subject}`, then the page's own prompt, then the book's `layout.txt`. The references sent are the book's `art.references`, then the style's.

`detail` in `style.yaml` is what a 4K render is asked to add to a draft, in the style's own terms, such as "finer brushstrokes".

A book may override the style's settings in its `book.yaml`: `art.paper` (a path inside the book) and `colors.paper`.

## The image models

A style does not name a model. The models are in [image-models.yaml](../image-models.yaml) at the root, for every style and book ([ADR 0031](../docs/adrs/0031-image-models-in-one-file.md)):

| Key | Used by | Now |
|---|---|---|
| `quality-model` | `finalize`, which paints what is printed | `google/gemini-nano-banana-2.1` |
| `draft-model` | `page`, which paints drafts | `meta/muse-image` |
| `compare-models` | `compare` and `bench`, without `--models` | eleven models |

A style that needs another model sets `model` (for the quality model) or `draft_model` in its `style.yaml`. A book sets `art.model` or `art.draft_model` in its `book.yaml`. The book's wins, then the style's, then the file. None does today.

## Changing a style

A change reaches every book that uses the style: its words at the next drawing, its paper and paper colour at the next build. Before changing one:

- Build every book that uses it and look at the previews.
- If a finished book must not change, give it an override in its `book.yaml`, or copy the style to a new name and change the copy.
- Do not regenerate `paper.jpg` in place. `python3 -m factory.art paper` writes a sheet to a book's own `art/paper.jpg`.

## Adding a style

1. Copy an existing folder to `styles/<new-name>/`.
2. Rewrite `style.txt`: the technique, the surface, what the pictures must not look like, and the rules every picture keeps (no text, five fingers). Keep a `{subject}` line. Leave out characters and palette: they belong to the book.
3. Set the paper colour and `detail` in `style.yaml`. Make a paper sheet from a first master with `python3 -m factory.art paper`, then move it into the style folder.
4. If no book's character sheet shows the style, put one picture in the style, with no book's characters in it, in `references/` and list it in `style.yaml`.
5. Add a row to the table above.

A book in a new style needs its own `art/layout.txt`: the paper it names ("cream paper", "white board") must be the style's.
