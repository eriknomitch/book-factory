# 0009. Fredoka typeface for Helpful Little Tricks

- Status: Accepted
- Date: 2026-11-22
- Decided by: an agent, under [0006](0006-agents-decide-under-delegation.md)
- Depends on: [0003](0003-text-free-master-artwork-with-live-text.md)

## Context

All text is set as live type, so the book needs a font whose license permits embedding in PDF and EPUB. The painted headlines in the original illustrations and on the cover are heavy, rounded, and friendly, in blue with one word in red.

## Decision

Helpful Little Tricks is set in Fredoka: SemiBold (600) for headlines and the title, Regular (400) for captions.

- Fredoka is licensed under the SIL Open Font License 1.1, which permits embedding. The font files and the license are in the book's [fonts folder](../../books/helpful-little-tricks/fonts/README.md).
- Headlines are 44 pt in blue `#1f55a5`, with accent words in red `#d8362b`. Captions are 17 pt in blue.
- The build checks contrast against the paper color: 4.5:1 for blue, which is used at small sizes, and 3:1 for red, which is used only in large type.

## Alternatives considered

| Alternative | Why not |
|---|---|
| Baloo 2 | Also open and rounded, but heavier and tighter, and less like the cover lettering |
| Nunito | Open and rounded, but reads as a text face. It lacks the playfulness of the painted headlines. |
| Patrick Hand | Handwritten look, but one weight only, and thin at caption size |
| Keep painted lettering | Ruled out by ADR 0003 |

## Consequences

- The hand-lettered look of the original headlines is replaced by a font, as ADR 0003 expected.
- The front cover image has its own painted lettering, which is close to Fredoka but not the same.
- Red must not be used for small text. Its contrast on the paper color is under 4.5:1.

## Verification

Run on 2026-11-22: `pdffonts` reports both weights embedded in the built PDFs, and EPUBCheck accepts the EPUB with both font files. Not run: a printed proof, and a reading test with a child.
