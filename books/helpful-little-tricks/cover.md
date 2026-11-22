# Front cover

Last updated: 2026-11-22.

This file covers the front cover only. The back cover, spine, finish, ISBN, and barcode are still pending under [open decision 7](open-decisions.md#7-cover-and-isbn).

## Status

| Item | Status |
|---|---|
| Catchphrase | Decided 2026-11-21 |
| Lesson count of 30 | Decided 2026-11-21. Recorded under [open decision 4](open-decisions.md#4-page-count-and-contents) |
| Descriptor line | Proposed |
| Layout | Proposed |
| Image generator prompt | Proposed. No image has been generated from it |
| Front cover image | The owner made one separately. See "The existing cover image" below |

## Catchphrase

**30 Tricks That Stick for Life!**

The number commits the first edition to 30 lessons. Eight are listed in the [README](README.md).

Whether the phrase is already used by another book or product was not checked.

Proposed descriptor line for the adult buying the book: "Rhymes and sayings for remembering tricky things."

## Assumptions

- Trim is 8.5 x 8.5 in square, the one square size offered by all three printers ([ADR 0008](../../docs/adrs/0008-square-8-5-inch-trim-for-helpful-little-tricks.md)).
- The art contains no lettering and the title is set as type on top of it. This follows [ADR 0003](../../docs/adrs/0003-text-free-master-artwork-with-live-text.md).
- The cover uses the child from the four existing images in [images/](images/): tousled brown hair, rosy cheeks, blue and cream striped shirt.

## The existing cover image

Checked 2026-11-22. The owner's cover is in [images/cover/](images/cover/): `cover.jpg`, a mockup, and the Photoshop source `cover.psd` (Git LFS).

- `cover.jpg` is 2048 x 2560 px, portrait, ratio 4:5. That is not the square trim, and not the 1:1.6 ratio KDP calls ideal for an ebook cover ([ebook requirements](../../docs/research/2026-11-21-ebook-requirements.md)).
- The title, the catchphrase, an "Ages 3+" badge, and four lesson labels are painted into the image. The PSD has no separate text layers for them: it holds a 2141 px square generated image extended downward with Generative Fill.
- The jar holds toy building bricks, where the interior and the prompt below have cookies.
- It differs from the layout proposed below in each of these ways. Which one the print cover follows is part of [open decision 7](open-decisions.md#7-cover-and-isbn).

## Layout

```
┌──────────────────────────────────────────┐  8.75 x 8.75 in with bleed
│ ┌──────────────────────────────────────┐ │  (0.125 in trimmed per edge)
│ │            H e l p f u l             │ │
│ │       L i t t l e   T r i c k s      │ │  title: top 35%, two lines,
│ │                                      │ │  blue with "Tricks" in red
│ │   (30)  Tricks That Stick for Life!  │ │  catchphrase: "30" in a yellow
│ │                                      │ │  circle, the rest in red
│ │  rainbow                   planets   │ │
│ │           ┌────────────┐             │ │
│ │           │ child with │             │ │  art: lower 60%
│ │  shoe     │ jar, lid   │  jacket     │ │
│ │           │ held up    │             │ │
│ │           └────────────┘  calendar   │ │
│ │  Rhymes and sayings for remembering  │ │  descriptor + author: bottom
│ │  tricky things       Author Name     │ │  band, small, blue
│ └──────────────────────────────────────┘ │  inner box = 0.5 in safety
└──────────────────────────────────────────┘
```

- Title: centered on plain cream, in a heavy rounded typeface in the blue of the existing headlines, with "Tricks" in red. The typeface is Fredoka ([ADR 0009](../../docs/adrs/0009-fredoka-typeface-for-helpful-little-tricks.md)).
- Catchphrase: "30" is set large inside a yellow circle drawn like the jar lid. The circle is added with the type and is not painted into the art.
- Hero: the child is centered and faces the reader, with the open cookie jar in one arm and the yellow lid held up in the other hand.
- Lesson objects: rainbow, planets, a tied shoe, a winter jacket, and a calendar page surround the child.
- Safety margin: type and faces stay 0.5 in inside the trim. Bleed and safety figures are in the [print requirements](../../docs/research/2026-11-21-print-requirements.md).

### Why the hero is the jar lid

- A child facing the reader shows their palm, so the "L" made by their left hand reads backwards to the reader. The interior art draws the hands from the child's own viewpoint, which a cover portrait cannot do.
- The prompt asks for no arrows and no twisting motion, because a lid drawn turning the wrong way would contradict the first lesson.

## Image generator prompt

```
Square 1:1 children's picture book cover illustration, soft watercolor with
warm brown colored-pencil outlines, on cream watercolor paper with visible
paper texture. Gentle, friendly, hand-painted look. Palette: primary blue,
warm red, sunny yellow, leaf green, cookie tan, on a cream background.

Center of the lower half: a cheerful young child, about five years old, with
tousled brown hair, round rosy cheeks, small dark eyes, and a wide open
smile, wearing a blue and cream striped long-sleeve shirt, shown from the
waist up and facing the viewer. One arm hugs a clear glass jar full of
chocolate chip cookies. The other hand holds the jar's bright yellow ridged
lid up high, with three short yellow sparkle lines beside it.

Arranged loosely around the child, smaller and lighter, like stickers on the
page: a small rainbow with red on the outer edge through violet on the inner
edge; a few little planets, one with rings; a red sneaker with white laces
tied in a neat bow; a puffy blue winter jacket; a small blank wall calendar
page. Each has a soft watercolor shadow beneath it.

The top 40 percent of the image is empty cream paper with nothing in it,
reserved for a title. The cream paper background continues to all four edges
with no border, frame, or vignette. Keep the child and all objects inside the
central 85 percent of the image.

No text, no letters, no numbers, no arrows, no logos, no signature.
```

## Checks on the generated image

- Hands: five fingers on each hand.
- Rainbow: red is outermost and the colors run in ROY G. BIV order, because the book teaches that order.
- Calendar: the page is blank, with no garbled numerals.
- Resolution: [ADR 0003](../../docs/adrs/0003-text-free-master-artwork-with-live-text.md) gives the master size for this trim. Which generator will be used, and its output size, are not known.
- Ebook: the Kindle cover is portrait, not square, so it needs a separate crop or composition. Sizes are in the [ebook requirements](../../docs/research/2026-11-21-ebook-requirements.md).
