# 0008. Square 8.5 inch trim for Helpful Little Tricks

- Status: Accepted
- Date: 2026-11-22
- Decided by: an agent, under [0006](0006-agents-decide-under-delegation.md)

## Context

The trim size sets the artwork dimensions and the page templates, so it has to be fixed before artwork is made. The printer is not chosen yet. The trim sizes each printer offers are in the [print requirements](../research/2026-11-21-print-requirements.md).

## Decision

Helpful Little Tricks is 8.5 x 8.5 in.

- It is the one square size offered by KDP, IngramSpark, and Lulu, so this decision does not narrow the printer choice.
- Masters are square, 2700 x 2700 px, which is 8.75 in (trim plus 0.125 in bleed on every edge) at 308 ppi.
- Type and faces stay 0.5 in inside the trim, the largest safety margin among the three printers.

## Alternatives considered

| Alternative | Why not |
|---|---|
| 8.25 x 8.25 in | KDP only |
| 8 x 8 in | IngramSpark only |
| 7.5 x 7.5 in | Lulu only |
| A landscape size | Landscape sizes differ between printers, and the existing artwork and cover are composed upright or square |

## Consequences

- One set of masters serves all three printers.
- KDP has no square hardcover. A hardcover edition means Lulu or IngramSpark.
- The existing cover image is portrait, 4:5. A square print cover needs a new composition. The portrait image suits an ebook cover.

## Verification

Run on 2026-11-22: the build produces an 8.75 x 8.75 in PDF for the Lulu profile and an 8.625 x 8.75 in PDF for the KDP profile, and checks both sizes. Not run: a printer's previewer.
