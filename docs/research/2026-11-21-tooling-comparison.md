# Tooling comparison: design apps and code libraries

Checked: 2026-11-21. Capabilities come from the vendor pages listed under Sources. Versions are the latest shown on those pages on that date.

## Summary

| Tool | Type | Print PDF | Fixed-layout EPUB | Adding a lesson | Cost |
|---|---|---|---|---|---|
| Affinity | Design app | Bleed and crop marks. Data merge. | EPUB export listed. Fixed or reflowable not stated. | Duplicate pages by hand | Free with a Canva account |
| Adobe InDesign | Design app | Not verified | Not verified | Duplicate pages or data merge | US$22.99/mo, annual plan billed monthly |
| Apple Pages | Design app | No bleed, crop mark, PDF/X, or CMYK options | Yes | Manual | Free |
| Canva | Design app | Not verified | Not verified | Manual | Not checked |
| WeasyPrint 70.0 | Code: HTML/CSS to PDF | Bleed and marks. Fonts embedded. Original images kept. PDF/X variants offered but "not guaranteed to be valid." | No | Add a data file and art | Free |
| Vivliostyle CLI 11.5.0 | Code: HTML/CSS or Markdown to PDF and EPUB | Bleed and crop marks. RGB to CMYK conversion. PDF/X labelling that does not convert content. | EPUB 3. Fixed or reflowable not stated. | Same | Free |
| Typst 0.15.1 | Code: own markup to PDF | Bleed with TrimBox. No PDF/X. | No. HTML export is experimental. | Same | Free |
| Prince 17 | Code: HTML/CSS to PDF | PDF/X-1a, X-3, X-4. Converts colors to an ICC output intent. Bleed and marks. | No | Same | US$495 desktop. Free non-commercial version adds a logo to page 1. |
| Paged.js | Code: HTML/CSS in a browser | Bleed and marks. No PDF/X or CMYK found. | No | Same | Free. Latest tag v0.4.3, July 2023. |
| Ghostscript | Code: PDF post-processor | Converts RGB PDF to CMYK. PDF/X-1 and X-3. | No | Not applicable | Free |

## Design apps

### Affinity (by Canva)

- "Affinity is free for individuals." A Canva account is required. Canva premium is needed only for the AI tools.
- Runs on Mac (Apple silicon and Intel), Windows, and iPad.
- Exports "PDF (with bleed/crop marks), SVG, JPEG, PNG, TIFF, and EPUB."
- Has data merge. Imports IDML. Does not export INDD or IDML.

### Adobe InDesign

- US$22.99/mo on the annual plan billed monthly, as shown on 2026-11-21. A seven-day trial is offered.
- Has a Data Merge panel and a Preflight panel that detects missing fonts and low-resolution images.

### Apple Pages

- EPUB export offers "Fixed layout" or "Reflowable." Page layout documents can use only fixed layout.
- EPUB export has an "Embed fonts" option for TrueType and OpenType fonts.
- PDF export offers image quality and accessibility options only.

## Code libraries for print PDF

### WeasyPrint 70.0 (released 2026-09-08)

- Supports the CSS `size`, `bleed`, and `marks` page properties.
- `--pdf-variant` values include `pdf/x-1a`, `pdf/x-3`, `pdf/x-4`, `pdf/x-5g`, the PDF/A family, and `pdf/ua-1`. The documentation says output is not guaranteed to be valid.
- Supports `device-cmyk()` colors and `@color-profile`. `--output-intent` sets the output color space. No RGB to CMYK conversion of images is described.
- Fonts are embedded and subset by default. `--full-fonts` embeds them unmodified.
- Images are kept as originals by default. `--dpi` sets a maximum embedded resolution.
- CMYK, PDF/X, and color profile support arrived in version 67.0 (2025-12-02).

### Vivliostyle CLI 11.5.0

- `--crop-marks`, `--bleed` (default 3 mm), `--crop-offset`.
- `--preflight press-ready` produces PDF/X-1a, needs Docker, and is deprecated in 11.5.0. The underlying press-ready tool was last released in August 2020 and supports only the Japan Color 2001 Coated profile.
- `pdfPostprocess.pdfx` labels output as PDF/X-4 or PDF/X-1a:2003 with an ICC output intent. It does not convert content to satisfy the standard.
- `--cmyk` converts `device-cmyk()` colors. RGB to CMYK conversion of content is available with a user ICC profile. The documentation warns that automatic conversion may not give the intended ink distribution.
- `-f epub` generates EPUB 3.

### Typst 0.15.1 (2026-07-17)

- `page()` has a `bleed` parameter. A non-zero bleed defines a TrimBox in the PDF.
- `--pdf-standard` accepts PDF 1.4 to 2.0, the PDF/A family, and PDF/UA-1. PDF/X is not listed.
- `cmyk()` is device CMYK. It is not supported with PDF/A output.

### Prince 17

- Profiles: PDF/X-1a:2001, PDF/X-1a:2003, PDF/X-3:2002, PDF/X-3:2003, PDF/X-4, PDF/X-4p, and the PDF/A and PDF/UA families.
- PDF/X requires an output intent, set with a user-supplied ICC profile. Prince converts colors to the output intent automatically for PDF/X-1a. Other profiles need `--convert-colors`.
- Of the tools checked, Prince is the only one whose documentation describes producing converted PDF/X-1a directly from HTML/CSS.

### Ghostscript

- `-sColorConversionStrategy=CMYK` converts an RGB PDF to CMYK.
- The documentation says PDF/X-1 and PDF/X-3 are supported. A separate line mentions version 4. The two statements conflict.

## Code libraries for EPUB

None of the general EPUB tools checked documents a fixed-layout option.

| Tool | Version | EPUB 3 | Fixed layout |
|---|---|---|---|
| pandoc | 3.14 (2026-11-10) | Yes | No option found |
| EbookLib (Python) | 0.21 | Yes | No section found. AGPL-3.0. |
| epub-gen (Node) | Not shown | Yes | No option |
| Sigil (editor) | 2.8.6 | Yes | By hand-editing the package file |
| calibre | 9.19.0 | Yes | Not mentioned in the conversion manual |

A fixed-layout EPUB is a zip archive containing a package file, a navigation document, and one XHTML page per book page. A short script can write these directly.

## Which printers need which capability

| Printer | Needs CMYK conversion | Needs PDF/X | Plain RGB PDF with bleed is enough |
|---|---|---|---|
| KDP | No (not specified for interior) | No | Yes |
| Lulu | No (sRGB preferred) | Not stated | Yes |
| IngramSpark | Yes | Yes | No |

The free HTML/CSS tools cover KDP and Lulu. IngramSpark needs a conversion step: Prince, Ghostscript, or a design app export.

## Not verified

- Affinity: PDF/X presets, CMYK and ICC handling, facing pages, and whether EPUB export is fixed layout. The help centre pages for these topics could not be found by fetch.
- InDesign: the help pages for fixed-layout EPUB export and PDF export returned HTTP 403.
- Canva: all three help pages returned HTTP 403.
- Kindle Create product page returned HTTP 503.
- Vivliostyle and EPUBCheck release dates show day and month without a year in the fetched text.
- Paged.js maintenance status since the July 2023 tag.
- No tool was installed or run. Capabilities are as documented, not as tested.

## Sources

- Affinity: [Home](https://www.affinity.studio/), [Page layout](https://www.affinity.studio/page-layout-software)
- Adobe: [InDesign](https://www.adobe.com/products/indesign.html), [InDesign features](https://www.adobe.com/products/indesign/features.html)
- Apple: [Pages export](https://support.apple.com/guide/pages/export-to-word-pdf-or-another-file-format-tance1161f26/mac), [Pages book intro](https://support.apple.com/guide/pages/intro-to-creating-a-book-tan843057764/mac)
- WeasyPrint: [API reference](https://doc.courtbouillon.org/weasyprint/stable/api_reference.html), [Common use cases](https://doc.courtbouillon.org/weasyprint/stable/common_use_cases.html), [Changelog](https://doc.courtbouillon.org/weasyprint/stable/changelog.html)
- Vivliostyle: [CLI repository](https://github.com/vivliostyle/vivliostyle-cli), [Special output settings](https://github.com/vivliostyle/vivliostyle-cli/blob/main/docs/special-output-settings.md), [press-ready](https://github.com/vibranthq/press-ready)
- Typst: [PDF](https://typst.app/docs/reference/pdf/), [page](https://typst.app/docs/reference/layout/page/), [color](https://typst.app/docs/reference/visualize/color/), [HTML](https://typst.app/docs/reference/html/), [Changelog 0.15.1](https://typst.app/docs/changelog/0.15.1/)
- Prince: [Output](https://www.princexml.com/doc/prince-output/), [Graphics](https://www.princexml.com/doc/graphics/), [Paged media](https://www.princexml.com/doc/paged/), [Purchase](https://www.princexml.com/purchase/), [License FAQ](https://www.princexml.com/purchase/license_faq/)
- Paged.js: [Documentation](https://pagedjs.org/en/documentation/), [Tags](https://github.com/pagedjs/pagedjs/tags)
- Ghostscript: [Vector devices](https://ghostscript.readthedocs.io/en/latest/VectorDevices.html)
- pandoc: [EPUB](https://pandoc.org/epub.html), [Releases](https://pandoc.org/releases.html)
- [EbookLib](https://github.com/aerkalov/ebooklib), [epub-gen](https://github.com/cyrilis/epub-gen), [Sigil](https://sigil-ebook.com/), [calibre conversion manual](https://manual.calibre-ebook.com/conversion.html)
