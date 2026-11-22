# Cover

Last updated: 2026-11-22.

This file describes the cover as built and keeps the proposal that came before it.

## As built

The cover design was decided in [ADR 0018](../../docs/adrs/0018-cover-with-pictures-from-inside-for-helpful-little-tricks.md), after the [top-down review](reviews/2026-11-22-top-down/review.md), and is made by the build from `cover` in [book.yaml](book.yaml). It replaced the design of [ADR 0014](../../docs/adrs/0014-cover-for-helpful-little-tricks.md).

![Cover for the Lulu hardcover](previews/cover-lulu-hardcover.jpg)

| Part | What is on it |
|---|---|
| Front | The title, the catchphrase with "30" in a yellow badge, and room for the author, set as on the title page. Below them, the child holding up the jar lid, from the "Righty tighty" lesson. Around the child, five small pictures cut from the lesson pages: the rainbow, an elephant in underpants, planets, a camel, and a tied shoe. |
| Spine | Empty. 66 pages is below both printers' minimum for spine text. |
| Back | "Tricky things made easy.", three sayings in red, two short paragraphs for the adult buying the book, "Ages 4 to 8", and six small pictures from inside in two rows. The barcode area is left clear. |
| Ebook cover | The front panel alone, square, 2560 px |

Still the owner's: the author name, the ISBN and barcode, the price, and the finish ([open decision 7](open-decisions.md#7-isbns-prices-and-cover-finish)). The owner chose "Ages 4 to 8" for the back on 2026-11-22.

The rest of this file is the earlier proposal. The cover follows it in part: lesson objects surround the child, as proposed, but they are cut from the pages and no new cover painting was generated.

## Catchphrase

**30 Tricks That Stick for Life!**

The number commits the first edition to 30 lessons. Eight are listed in the [README](README.md).

Whether the phrase is already used by another book or product was not checked.

Proposed descriptor line for the adult buying the book: "Rhymes and sayings for remembering tricky things."

## Earlier proposal

### Assumptions

- Trim is 8.5 x 8.5 in square, the one square size offered by all three printers ([ADR 0008](../../docs/adrs/0008-square-8-5-inch-trim-for-helpful-little-tricks.md)).
- The art contains no lettering and the title is set as type on top of it. This follows [ADR 0003](../../docs/adrs/0003-text-free-master-artwork-with-live-text.md).
- The cover uses the child from the four existing images in [images/](images/): tousled brown hair, rosy cheeks, blue and cream striped shirt.

### The existing cover image

Checked 2026-11-22. The owner's cover is in [images/cover/](images/cover/): `cover.jpg`, a mockup, and the Photoshop source `cover.psd` (Git LFS).

- `cover.jpg` is 2048 x 2560 px, portrait, ratio 4:5. That is not the square trim, and not the 1:1.6 ratio KDP calls ideal for an ebook cover ([ebook requirements](../../docs/research/2026-11-21-ebook-requirements.md)).
- The title, the catchphrase, an "Ages 3+" badge, and four lesson labels are painted into the image. The PSD has no separate text layers for them: it holds a 2141 px square generated image extended downward with Generative Fill.
- The jar holds toy building bricks, where the interior and the prompt below have cookies.
- It differs from the layout proposed below in each of these ways. The print cover follows neither in full: see "As built".

### Proposed layout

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

#### Why the hero is the jar lid

- A child facing the reader shows their palm, so the "L" made by their left hand reads backwards to the reader. The interior art draws the hands from the child's own viewpoint, which a cover portrait cannot do.
- The prompt asks for no arrows and no twisting motion, because a lid drawn turning the wrong way would contradict the "Righty tighty" lesson.

### Image generator prompt, not used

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

### Checks proposed for a generated cover image

- Hands: five fingers on each hand.
- Rainbow: red is outermost and the colors run in ROY G. BIV order, because the book teaches that order.
- Calendar: the page is blank, with no garbled numerals.
- Resolution: [ADR 0003](../../docs/adrs/0003-text-free-master-artwork-with-live-text.md) gives the master size for this trim.
- Ebook: the Kindle cover is portrait, not square, so it needs a separate crop or composition. Sizes are in the [ebook requirements](../../docs/research/2026-11-21-ebook-requirements.md).
