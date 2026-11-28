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

## What a style holds, and what a book keeps

```
styles/<name>/
  style.yaml     description, model, paper_color, paper, references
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

A book may override the style's settings in its `book.yaml`: `art.model`, `art.paper` (a path inside the book), and `colors.paper`.

## Changing a style

A change reaches every book that uses the style: its words at the next drawing, its paper and paper colour at the next build. Before changing one:

- Build every book that uses it and look at the previews.
- If a finished book must not change, give it an override in its `book.yaml`, or copy the style to a new name and change the copy.
- Do not regenerate `paper.jpg` in place. `python3 -m factory.art paper` writes a sheet to a book's own `art/paper.jpg`.

## Adding a style

1. Copy an existing folder to `styles/<new-name>/`.
2. Rewrite `style.txt`: the technique, the surface, what the pictures must not look like, and the rules every picture keeps (no text, five fingers). Keep a `{subject}` line. Leave out characters and palette: they belong to the book.
3. Set the model and the paper colour in `style.yaml`. Make a paper sheet from a first master with `python3 -m factory.art paper`, then move it into the style folder.
4. Add a row to the table above.
