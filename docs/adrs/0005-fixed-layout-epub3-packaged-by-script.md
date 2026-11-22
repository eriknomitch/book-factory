# 0005. Fixed-layout EPUB 3 packaged by script

- Status: Accepted
- Date: 2026-11-21 (proposed), 2026-11-22 (accepted by the repository owner)
- Depends on: [0002](0002-html-css-source-with-one-folder-per-lesson.md), [0003](0003-text-free-master-artwork-with-live-text.md)

## Context

Store requirements ([ebook requirements](../research/2026-11-21-ebook-requirements.md)):

- Apple Books accepts EPUB 3 only, requires live HTML text, and caps images at 5.6 million pixels.
- KDP accepts EPUB and recommends EPUB with text pop-ups for picture books.
- Google Play Books accepts fixed-layout EPUB 3 with images up to 3200 px on a side.
- IngramSpark's ebook channel caps images at 3.2 million pixels.
- EPUB Accessibility 1.1 requires a text alternative for every page image and three accessibility metadata fields.

None of the general EPUB tools checked (pandoc, EbookLib, epub-gen, Sigil, calibre) documents a fixed-layout option ([tooling comparison](../research/2026-11-21-tooling-comparison.md)).

## Decision

Generate a fixed-layout EPUB 3 with a short build script, from the same templates and lesson data as the print PDF.

- One XHTML document per book page, each with a viewport meta tag matching the page size.
- Package metadata declares `rendition:layout` as `pre-paginated`.
- Page images are downscaled sRGB copies of the masters, sized under the strictest limit among the stores chosen.
- Text is live HTML positioned over the image, with the font embedded.
- Every page image has alt text taken from the lesson data.
- Package metadata includes `accessMode`, `accessibilityFeature`, and `accessibilityHazard`.
- The build runs EPUBCheck and fails if it reports errors.

Store-specific additions, such as Kindle text pop-ups and Apple's `ibooks:specified-fonts`, are added when those stores are chosen.

## Alternatives considered

| Alternative | Why not |
|---|---|
| Kindle Create with imported PDF or images | Requires text baked into the image, which Apple rejects, and produces a Kindle-only file |
| Vivliostyle `-f epub` | Produces EPUB 3, but fixed-layout output is not documented |
| Apple Pages fixed-layout export | A second, manual source to keep in sync with the print layout |
| An EPUB made of page images only | Cannot carry alt text, per DAISY guidance, and Apple rejects text in images |

## Consequences

- The project owns a small amount of EPUB packaging code.
- Print and ebook share lesson data, so a new lesson appears in both.
- Text positioning must be checked in each store's reader, because rendering differs between them.
- Alt text becomes a required field for every page.

## Verification

Partly run on 2026-11-22 ([build environment note](../research/2026-11-22-build-environment.md)).

1. Run, and now part of every build: EPUBCheck 5.3.0 reports no errors.
2. Not run: the file opens correctly in Apple Books and in Kindle Previewer, with text selectable and in the right position.
3. Not run: each chosen store accepts the upload.
