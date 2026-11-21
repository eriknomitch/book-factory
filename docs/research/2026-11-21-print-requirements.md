# Print requirements: KDP, IngramSpark, Lulu

Checked: 2026-11-21. Figures come from the official pages listed under Sources. Re-check them before submitting files.

## Summary

| | KDP | IngramSpark | Lulu |
|---|---|---|---|
| Square trims | 8.25 x 8.25, 8.5 x 8.5 (paperback only) | 8 x 8, 8.5 x 8.5 (perfect bound and case laminate) | 7.5 x 7.5, 8.5 x 8.5 |
| Landscape trims | 8.25 x 6 | 11 x 8.5 (premium color only, 400 pages maximum) | 9 x 7, 11 x 8.5, A4 landscape |
| Minimum pages | Paperback 24. Hardcover 75. | 18 | Paperback 32. Hardcover 24. |
| Interior bleed | 0.125 in on top, bottom, outside | 0.125 in on top, bottom, outside. None on the bind side. | 0.125 in on all four edges |
| 8.5 x 8.5 page size with bleed | 8.625 x 8.75 in | 8.625 x 8.75 in | 8.75 x 8.75 in |
| Safety margin | 0.375 in outside, top, bottom with bleed. Gutter 0.375 in up to 150 pages. | 0.5 in recommended on all sides | 0.5 in. Gutter 0.2 in minimum. |
| Interior color | Not specified | CMYK images. 240% total ink. No ICC profiles, no spot colors. | sRGB preferred. CMYK accepted. 270% total ink. |
| PDF standard | Not mentioned | PDF/X-1a:2001 or PDF/X-3:2002 | Not stated in the guide text read |
| PDF rules | Single pages, transparency flattened, no crop marks, no encryption, 650 MB maximum | Single pages, page count divisible by 2 | Single pages, transparency flattened, no trim or bleed marks, no password |
| Image resolution | 300 DPI minimum, 600 recommended maximum | 300 ppi | 300 ppi minimum, 600 maximum |
| Fonts | Embedded. Full embedding preferred over subsets. 7 pt minimum. | Embedded, or the file is rejected | Embedded |
| Spine text allowed | More than 79 pages | 48 pages and up | More than 80 pages |

Two consequences:

- The bleed geometry differs between Lulu and the other two, so each printer needs its own interior PDF.
- KDP has no square hardcover and a 75 page hardcover minimum, so a hardcover picture book means Lulu or IngramSpark.

## KDP

### Trim sizes and page counts

- Paperback trims: 5 x 8, 5.06 x 7.81, 5.25 x 8, 5.5 x 8.5, 6 x 9, 6.14 x 9.21, 6.69 x 9.61, 7 x 10, 7.44 x 9.69, 7.5 x 9.25, 8 x 10, 8.25 x 6, 8.25 x 8.25, 8.5 x 8.5, 8.5 x 11, 8.27 x 11.69.
- Hardcover trims: 5.5 x 8.5, 6 x 9, 6.14 x 9.21, 7 x 10, 8.25 x 11.
- Premium color paperback: 24 to 800 pages at 8.25 x 8.25, 24 to 590 pages at 8.5 x 8.5.
- Standard color paperback: 72 to 600 pages. Not available for hardcover.
- Premium color hardcover: 75 to 550 pages.
- Page count is rounded up to an even number.
- Ink and paper type cannot be changed after publication.

### Interior

- Bleed is optional, but if one page needs it the whole file must be set up with bleed.
- A file with bleed must be uploaded as a PDF.
- Page size with bleed: trim width + 0.125 in, trim height + 0.25 in.
- Premium color paper is 60 to 71 lb (88 to 105 GSM) white.

### Cover

- One PDF containing back cover, spine, and front cover as a single image.
- Bleed 0.125 in on top, bottom, and outside edges.
- Spine width for premium color paper: page count x 0.002347 in.
- CMYK recommended. Color profiles are removed before publishing. No spot colors.
- Images at 300 DPI minimum, flattened. Cover file 40 MB or less recommended.
- Barcode is optional. KDP adds one to the back cover if none is supplied.
- Cover stock is 80 lb (220 GSM) white, glossy or matte.

## IngramSpark

Source guide is dated 8.24.26 on its cover.

### Interior (color)

- PDF/X-1a:2001 or PDF/X-3:2002.
- All images CMYK. Color images under 72 ppi are rejected. 300 ppi is the stated resolution.
- Total CMYK value should not exceed 240%. No elements built in registration black.
- No spot colors or ICC profiles.
- Bleed 0.125 in on the three trim edges. Bleed on the bind edge causes incorrect positioning.
- Page count range in the trim size matrix: 18 to 900 pages perfect bound, 18 to 840 pages hardcover.
- Books larger than 6.14 x 9.252 in print in four-page signatures.
- Color paper: 70 lb (104 gsm) white for all color options. 50 lb (74 gsm) white for standard color only.
- Color tiers named on the trim sizes page: Standard Color, Premium Color, Ultra-Premium Color.

### Cover

- One PDF, separate from the interior, built on the template from the cover template generator.
- Paperback bleed 0.125 in on all four sides. Case laminate needs a 0.625 in wrap.
- Type safety 0.25 in minimum.
- CMYK images. Images under 200 ppi may be rejected. RGB files are converted to CMYK before printing.
- Barcode is mandatory, 100% black on a white box. One is placed if not supplied.
- Bindings: perfect bound, case laminate, jacketed case laminate, digital cloth. Gloss or matte lamination.

## Lulu

### Trim sizes and page counts

- Sizes read from the guide: Executive 7 x 10, Crown Quarto 7.44 x 9.68, Small Square 7.5 x 7.5, A4, Square 8.5 x 8.5, US Letter 8.5 x 11, Small Landscape 9 x 7, US Letter Landscape 11 x 8.5, A4 Landscape. The guide lists smaller sizes that were not transcribed.
- Paperback: 32 interior pages minimum (products page gives 32 to 800).
- Hardcover: 24 interior pages minimum.
- Bindings: perfect bound paperback, hardcover casewrap, hardcover linen wrap, coil bound, saddle stitch.

### Interior

- Bleed 0.125 in (3.175 mm) on all files. An 8.5 x 8.5 in book needs 8.75 x 8.75 in pages.
- Safety margin 0.5 in. Gutter margin 0.2 in minimum. Books under 60 pages do not normally need added gutter.
- Printer color profiles: sRGB IEC61966-2.1 for RGB, Coated GRACoL 2006 for CMYK.
- Use sRGB for RGB documents. If the file is already CMYK, keep it CMYK.
- Total area coverage should never exceed 270%.
- Premium Color on 80# coated white paper is the option described for full-bleed, heavy coverage pages.

### Cover

- One-piece PDF: back cover, spine, front cover.
- Bleed 0.125 in. Safety margin 0.5 in in the guide. The API article says 0.25 in, and 0.75 in for hardcover casewrap.
- Lulu provides a cover template with exact spine dimensions after the interior is uploaded.
- Barcode area is optional for books not intended for retail distribution.
- Cover finish glossy or matte. Covers always print in Premium Color.

## Not verified

- IngramSpark: which trim sizes are available in premium color. The matrix shows this with cell shading, which text extraction did not capture. 8 x 8 and 8.5 x 8.5 both appear in the color bleed chart.
- IngramSpark: the help article "Manufacturing and File Setup Tips" returned HTTP 403.
- KDP: interior color space (RGB or CMYK) is not stated on the pages read. Hardcover interior margins and the hardcover spine formula were not found.
- Lulu: saddle stitch and coil page limits, PDF version or PDF/X standard, and the spine width formula were not transcribed. The products page renders its size list by script.
- Printing cost was not researched for any printer.
- Offset printers and board book printers were not researched.

## Sources

- KDP: [Set Trim Size, Bleed, and Margins](https://kdp.amazon.com/en_US/help/topic/GVBQ3CMEQW3W2VL6)
- KDP: [Print Options](https://kdp.amazon.com/en_US/help/topic/G201834180)
- KDP: [Paperback Submission Guidelines](https://kdp.amazon.com/en_US/help/topic/G201857950)
- KDP: [Create a Paperback Cover](https://kdp.amazon.com/en_US/help/topic/G201953020)
- KDP: [Create a Hardcover Cover](https://kdp.amazon.com/en_US/help/topic/GDTKFJPNQCBTMRV6)
- IngramSpark: [File Creation Guide](https://www.ingramspark.com/hubfs/downloads/file-creation-guide.pdf)
- IngramSpark: [Trim sizes](https://www.ingramspark.com/plan-your-book/print/trim-sizes)
- IngramSpark: [File Requirements for Print Books (2017 blog post)](https://www.ingramspark.com/blog/file-requirements-for-print-books)
- Lulu: [Book Creation Guide](https://assets.lulu.com/media/guides/en/lulu-book-creation-guide.pdf)
- Lulu: [Interior Formatting: The Basics](https://help.lulu.com/en/support/solutions/articles/64000255590)
- Lulu: [PDF Creation Settings](https://help.api.lulu.com/en/support/solutions/articles/64000254609-pdf-creation-settings)
- Lulu: [Products](https://www.lulu.com/products)
