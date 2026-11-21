# Asset audit

Checked: 2026-11-21. Method: `sips` metadata for all four files; two files opened and viewed.

## Files

All four files are in `books/helpful-little-tricks/images/`.

| File | Pixels | Color | Alpha | Format | Viewed |
|---|---|---|---|---|---|
| `right-tight-left-loose.png` | 1199 x 1312 | RGB | No | PNG | Yes |
| `right-tight-left-loose-benefits.png` | 1199 x 1312 | RGB | No | PNG | Yes |
| `left-from-right.png` | 1199 x 1312 | RGB | No | PNG | No |
| `left-from-right--benefits.png` | 1199 x 1312 | RGB | No | PNG | No |

Each file is between 2.3 MB and 2.5 MB. The embedded resolution tag is 72 dpi.

## Observations

From the two files viewed:

- Each lesson has two pages: a "trick" page (the mnemonic and a diagram) and a "benefits" page (a child using the trick).
- The headline text is painted into the image. It is not a separate layer.
- The background is a cream paper texture that runs to the edge of the image. There is no extra background beyond the visible composition.

## What this means

| Issue | Fact | Consequence |
|---|---|---|
| Resolution | 1199 px wide. An 8.5 x 8.5 in page with bleed needs about 2588 x 2625 px at 300 DPI. | The current files would print at about 139 ppi on that page. KDP and Lulu ask for 300. |
| Aspect ratio | 1199 / 1312 = 0.914. | No standard trim size has this ratio. Square trims need the art extended or recomposed. |
| Bleed | No background beyond the composition. | Printers trim 0.125 in off the bleed edges. The art needs spare background on every edge. |
| Baked-in text | Headline is part of the pixels. | Apple Books rejects books with text embedded in images. Text also cannot be corrected, restyled, or translated without redoing the art. |

See [ADR 0003](../../../docs/adrs/0003-text-free-master-artwork-with-live-text.md) for the proposed response.

## Not verified

- The two `left-from-right` files were not opened. Their layout is assumed to match the two that were.
- How the images were made, and whether a higher-resolution or layered source exists, is not known. This is the first item in [open decisions](../open-decisions.md).
