# Ebook requirements: fixed-layout EPUB and the stores

Checked: 2026-11-21. Figures come from the official pages listed under Sources. Re-check them before submitting files.

A picture book is a fixed-layout ebook: each page keeps its design instead of reflowing.

## Summary

| Store | Format accepted | Image limits | Text |
|---|---|---|---|
| Apple Books | EPUB 3 only, fixed layout marked in the package file | JPEG or PNG, sRGB recommended, 5.6 million pixels maximum per image | Must be HTML. Books with text embedded in images are rejected. |
| Kindle (KDP) | EPUB, or KPF from Kindle Create | JPEG, 300 ppi recommended | EPUB with text pop-ups recommended for picture books. Kindle Create needs text already on the image. |
| Google Play Books | Fixed-layout EPUB 2 or 3. EPUB 3.3 preferred. | GIF, JPEG, PNG, SVG. 3200 px maximum width or height. | Not stated |
| IngramSpark ebook | EPUB 3.0 | 3.2 million pixels maximum per image | Not stated |
| Draft2Digital | EPUB, under 100 MB | Not stated | Not stated |

A print-size page image for an 8.5 x 8.5 in book is about 6.8 million pixels. That exceeds the Apple and IngramSpark limits, so the ebook needs its own downscaled images.

## EPUB 3.3

EPUB 3.3 is a W3C Recommendation.

- A fixed-layout book declares `<meta property="rendition:layout">pre-paginated</meta>` in the package metadata.
- A reading system renders exactly one page per spine item, so each book page is its own XHTML document.
- Each XHTML page declares its size in a viewport meta tag with width and height.
- `rendition:spread` accepts `none`, `landscape`, `both`, and `auto`. `rendition:orientation` accepts `landscape`, `portrait`, and `auto`.

## Accessibility (EPUB Accessibility 1.1)

EPUB Accessibility 1.1 is a W3C Recommendation dated 17 October 2024.

- Required metadata: `accessMode`, `accessibilityFeature`, `accessibilityHazard`.
- Recommended metadata: `accessibilitySummary`, `accessModeSufficient`.
- Conformance is WCAG 2.0 Level A at minimum. Level AA is strongly recommended.
- Every content document must conform, so every page image needs a text alternative.
- Spine order must match reading order.
- DAISY guidance: a book made only of images placed directly in the spine cannot provide alt text and cannot claim WCAG conformance. Wrap each image in an XHTML page instead.

## Apple Books (Asset Guide 5.3.1, February 2025)

- Guide 5.3 and later covers EPUB 3 only. Apple Books supports the EPUB 3.3 specification.
- Fixed layout requires `pre-paginated` in the `rendition:layout` meta tag, and the `rendition` prefix on the package element.
- `ibooks:specified-fonts` must be defined if the book embeds fonts.
- Interior images: JPEG or PNG. 5.6 million pixels maximum (height x width). Provide images at least 1.5 times the intended viewing size, up to the cap. sRGB recommended. JPEG quality 85 recommended.
- About 10 MB of unencoded image data per XHTML file is the recommended maximum.
- Cover art: at least 1400 px on the shorter side, RGB, JPEG or PNG. Do not upscale a small image to meet the minimum.
- Text: "All text must be created using HTML." Books with images that contain embedded text are rejected.
- Fixed-layout font size is set in pixels. The suggested size is about 3% of the viewport height.
- Text contrast: 4.5:1 minimum, 3:1 for large text.
- Alt text should say what the prose would say if the image were absent. Values such as "image" or "page 3" are not acceptable.

## Kindle (KDP)

- Accepted ebook formats: DOCX, KPF (from Kindle Create), EPUB, and others. MOBI is no longer accepted for fixed-layout ebooks as of March 2025.
- EPUB files must meet the Kindle Publishing Guidelines. Validate with Kindle Previewer.
- Text pop-ups: KDP recommends EPUB "if you want your text to be enlarged separately from your artwork." Pop-up text is set at 150% of the page font size. Text at least 4 mm tall on a 7 in device in children's content does not need magnification. Story text on the back cover requires pop-ups.
- `<meta name="original-resolution" content="WIDTHxHEIGHT"/>` is required and must match the aspect ratio of the content.
- `<meta name="book-type" content="children"/>` is optional.
- Full-page images should be at least 3840 x 2400 px for the 200% zoom case described on the fixed-layout page.
- Kindle Create converts imported PDF, PNG, or JPEG files into a kids' ebook. It has no text formatting features, so text must already be on the image.
- Cover image: 2560 px high x 1600 px wide is ideal. Minimum 1000 x 625. JPEG or TIFF, RGB, under 50 MB.

## Validation

EPUBCheck 5.4.0 is the current release. It applies EPUB 3.4 Candidate Recommendation rules. Version 5.3.0 targets EPUB 3.3. Google recommends running EPUBCheck. IngramSpark requires EPUB files to pass current validation.

## Conflict to resolve in the build

Apple requires live HTML text. Kindle Create requires text baked into the image. An EPUB with live text and Kindle text pop-ups satisfies both stores from one file, which is why the Kindle Create route is not proposed. See [ADR 0005](../adrs/0005-fixed-layout-epub3-packaged-by-script.md).

## Not verified

- Apple: the viewport meta requirement, permitted font formats, font obfuscation rules, and the 2 GB file size limit came from a summary of a long page and were not read word for word.
- Kindle: the Kindle Publishing Guidelines document was not read. Interior file size limits were not found.
- Kindle Kids' Book Creator: the KDP children's page still links it. Third-party posts say it is retired. No Amazon page read states either way.
- Kobo Writing Life: its requirements page returned HTTP 403.
- Draft2Digital: its FAQ does not mention fixed layout.
- EPUB 3.3: the fixed-layout section was read through a summary of a long page. The package metadata example was read word for word.

## Sources

- W3C: [EPUB 3.3](https://www.w3.org/TR/epub-33/)
- W3C: [EPUB Accessibility 1.1](https://www.w3.org/TR/epub-a11y-11/)
- W3C: [EPUBCheck releases](https://github.com/w3c/epubcheck/releases)
- DAISY: [Fixed layout images](https://kb.daisy.org/publishing/docs/fxl/img.html)
- DAISY: [Images in the spine](https://kb.daisy.org/publishing/docs/fxl/img-spine.html)
- Apple: [Books Asset Guide](https://help.apple.com/itc/booksassetguide/en.lproj/)
- Apple: [Interior image requirements](https://help.apple.com/itc/booksassetguide/en.lproj/itca71ad3c33.html)
- Apple: [Cover art requirements](https://help.apple.com/itc/booksassetguide/en.lproj/itc1bda991ba.html)
- Apple: [Fixed-layout images](https://help.apple.com/itc/booksassetguide/en.lproj/itc258e584c2.html)
- Apple: [Fixed-layout package metadata](https://help.apple.com/itc/booksassetguide/en.lproj/itc2cf4d26eb.html)
- KDP: [Supported eBook formats](https://kdp.amazon.com/en_US/help/topic/G200634390)
- KDP: [Fixed layout and text pop-ups](https://kdp.amazon.com/en_US/help/topic/GFFHCXVPHRZW8SJ5)
- KDP: [Comics and kids' ebooks with Kindle Create](https://kdp.amazon.com/en_US/help/topic/GJMRD9F78MS9F43R)
- KDP: [eBook cover image](https://kdp.amazon.com/en_US/help/topic/G200645690)
- KDP: [How to publish children's books](https://kdp.amazon.com/en_US/how-to-publish-childrens-books)
- Google: [Play Books EPUB guidelines](https://support.google.com/books/partner/answer/3316879)
- IngramSpark: [File Creation Guide, EBook section](https://www.ingramspark.com/hubfs/downloads/file-creation-guide.pdf)
- Draft2Digital: [FAQ](https://www.draft2digital.com/faq/)
