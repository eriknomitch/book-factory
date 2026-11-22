# Build environment: what runs in a Claude Code cloud session

Checked: 2026-11-22. Method: commands run in a cloud session on the `book-factory` environment. Figures are what those commands printed.

Superseded in part by the [re-check of a fresh session](2026-11-22-cloud-session-recheck.md), for the OpenRouter key variable, the setup script, and Git LFS.

## Summary

Everything the pipeline needs runs in the cloud container. The only thing that had to be supplied from outside was an image API key.

| Need | Status | Detail |
|---|---|---|
| Render HTML/CSS to PDF | Works | WeasyPrint 70.0 installs with `pip` in 4 s and renders a 6 page, 2700 px image book in about 6 s |
| Validate EPUB | Works | EPUBCheck 5.3.0 downloads from its GitHub release and runs on the Java runtime in the image |
| Inspect PDFs | Present | `pdfinfo`, `pdffonts`, `pdfimages`, `pdftoppm` (poppler 24.02) |
| Image processing | Present | Pillow 12.3, NumPy 2.5, ImageMagick `convert` |
| View rendered pages | Works | `pdftoppm` for PDF pages. Headless Chromium with Playwright for EPUB pages. |
| Fonts | Works | Open-license fonts download from the google/fonts repository. fontTools cuts static weights from a variable font. |
| Git LFS | Works | `git lfs pull` fetched the 124 MB cover PSD |
| Generate images | Works with a key | No image model or key is built in. With an OpenRouter key saved on the environment, requests succeed. See the [image generation note](2026-11-22-image-generation-apis.md). |

## The container

- Linux, 4 CPU cores, 15 GB memory, about 60 GB free disk.
- Python 3.13, Node 22, Java, `uv`, `pip`, `pandoc`, `ffmpeg`, ImageMagick, Google Chrome for Testing 153.
- Not present: Ghostscript, Inkscape, `qpdf`, `exiftool`, LaTeX, Typst, Prince.
- The container is temporary. Work that is not committed and pushed is lost when it is reclaimed.

## The environment

Settings are stored on the `book-factory` cloud environment, not in the repository.

- Network access is unrestricted.
- A setup script runs when a container is built. Since 2026-11-22 it installs WeasyPrint 70.0, fontTools, and EPUBCheck 5.3.0 to `/opt/epubcheck` with an `epubcheck` command, and runs `git lfs pull`. It took 28 s when run by hand. It has not yet been seen to run in a fresh session.
- The OpenRouter key is saved as a network secret for `openrouter.ai`. The session's network proxy adds it to requests, so the key is never visible inside the container. Code sends a placeholder key.
- The environment also has an `OPENROUTER_API_KEY` variable, added by the owner. Variables reach new sessions only.

## WeasyPrint 70.0

Tested with the pilot of Helpful Little Tricks: 6 pages, each a 2700 x 2700 px JPEG with live type on top.

- Page size: a `@page` size of trim plus bleed gives a PDF of exactly that size. 8.75 x 8.75 in for Lulu, 8.625 x 8.75 in for KDP.
- Images are embedded as they are. `pdfimages -list` reports the 2700 px masters at 309 ppi and still JPEG-encoded.
- Fonts: `pdffonts` reports both Fredoka weights as embedded. With `full_fonts=True` it still reports them as subsets. ADR 0004 expected full embedding.
- Absolutely positioned elements paint in document order. Text placed before the image in the HTML was hidden until `z-index` was set.
- The `--pdf-variant` option lists `pdf/x-1a`, `pdf/x-3`, and `pdf/x-4`. These were not tested.
- A static font cut from a variable font with fontTools embeds without problems. Embedding the variable font directly was not tested.

## EPUBCheck 5.3.0

- The pilot EPUB (fixed layout, 6 pages, two embedded fonts, accessibility metadata, `ibooks:specified-fonts`, `page-spread-left` and `page-spread-right` on spine items) passes with 0 errors and 0 warnings under EPUB 3.3 rules.
- Each EPUB page rendered in headless Chromium at its 1700 x 1700 px viewport matches the same page in the PDF.

## Not verified

- No printer's previewer and no store's ingestion was tried. A PDF that passes these checks can still be rejected.
- The EPUB was not opened in Apple Books, Kindle Previewer, or Google Play Books.
- Color: the PDFs are untagged RGB. No conversion to CMYK was tried, so IngramSpark output is still untested.
- Whether the setup script succeeds in a fresh container.
- Session time limits for a run of many hours.

## Sources

- WeasyPrint: [documentation](https://doc.courtbouillon.org/weasyprint/stable/)
- EPUBCheck: [releases](https://github.com/w3c/epubcheck/releases)
- Fredoka: [google/fonts repository](https://github.com/google/fonts/tree/main/ofl/fredoka)
- Claude Code cloud sessions: [documentation](https://code.claude.com/docs/en/claude-code-on-the-web)
