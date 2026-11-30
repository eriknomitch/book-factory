# 0018. A cover with pictures from inside, for Helpful Little Tricks

- Status: Superseded by [0040](0040-a-cover-on-a-band-of-colour.md)
- Date: 2026-11-22
- Decided by: the owner, who approved an agent's plan. Supersedes [0014](0014-cover-for-helpful-little-tricks.md).

## Context

The cover built under ADR 0014 showed the child with a cookie jar under the word "Tricks". Nothing on the front said what kind of tricks. The owner's original cover had done so, with a rainbow, a shoe, a jacket, a calendar, and planets around the child. The back cover named no saying a buyer would recognise. The [review](../../books/helpful-little-tricks/reviews/2026-11-22-top-down/review.md) gives the reasoning. The owner chose the age line ([answers](../../books/helpful-little-tricks/reviews/2026-11-22-top-down/review.md#the-owners-answers)).

## Decision

The front keeps the title page's type and the child with the jar, and gains five small pictures cut from the lesson pages around the child. The back leads with three sayings, says how the book is used, states "Ages 4 to 8", and shows six small pictures.

| Part | What is on it |
|---|---|
| Front | Title, catchphrase with "30" in its badge, room for the author. The child with the jar. Around the child: the rainbow, an elephant in underpants, planets, a camel, and a tied shoe. |
| Spine | Empty, as before |
| Back | "Tricky things made easy." Three sayings in red. Two short paragraphs. "Ages 4 to 8". Six pictures in two rows, above the barcode area. |
| Ebook cover | The front panel alone |

Everything is set in `cover` in the book's `book.yaml`. The front carries no age.

## Alternatives considered

| Alternative | Why not |
|---|---|
| A new cover painting with the objects in it | It would cost image credit, and the cut pictures already match the inside exactly |
| Names under the small pictures, as on the owner's cover | Five more pieces of type on the front. The pictures are recognisable without them. |
| "Ages 3+" on the front, as on the owner's cover | Thirteen of the thirty tricks are for ages 6 to 8. The owner chose "Ages 4 to 8" on the back. |

## Consequences

- The cover pictures are crops of masters. If one of those masters is redrawn, its crop must be looked at again.
- The build still checks that the front type area is clear, that nothing sits in the barcode area, and the cover's size, fonts, and resolution.
- The back cover text is an agent's. The owner may want other words.

## Verification

Built on 2026-11-22 for both printers and the ebook. The cover checks pass. The Lulu cover was rendered and looked at. No printer's previewer has seen it.
