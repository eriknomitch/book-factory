# 0013. One fixed-layout EPUB for Apple Books, Kindle, Google Play Books, and Kobo

- Status: Accepted
- Date: 2026-11-22
- Decided by: an agent, under [0006](0006-agents-decide-under-delegation.md)

## Context

Which ebook stores the first edition is prepared for was open ([open decision 5](../../books/helpful-little-tricks/open-decisions.md)). The build makes one fixed-layout EPUB 3 with live text ([ADR 0005](0005-fixed-layout-epub3-packaged-by-script.md)).

- Apple Books, Kindle, Google Play Books, and Kobo each state that they take a fixed-layout EPUB 3 ([ebook requirements](../research/2026-11-21-ebook-requirements.md), [store additions](../research/2026-11-22-covers-costs-and-store-rules.md)).
- Kindle requires an `original-resolution` entry in the package file and a cover uploaded apart from the ebook. Apple also takes the cover as a separate file.
- Draft2Digital and IngramSpark do not say whether they accept fixed layout, and both restrict generated content.

## Decision

The same EPUB file is prepared for Apple Books, Kindle, Google Play Books, and Kobo. Draft2Digital and IngramSpark are not used for the ebook.

- The package file carries `original-resolution` and `book-type` for Kindle, next to the entries Apple needs.
- The EPUB names a cover image and has no cover page of its own, because Kindle asks for none.
- The build writes a separate square cover image of 2560 px for upload.

## Alternatives considered

| Alternative | Why not |
|---|---|
| No ebook for the first edition | The file is already built and checked. Leaving it out saves nothing. |
| A store-specific file for each store | The four stores accept the same file. One file is one thing to check. |
| An aggregator | Fixed-layout acceptance could not be confirmed for either one read |
| A Kindle Create file | It needs the text painted into the image, which Apple rejects |

## Consequences

- One EPUB sold unchanged in several stores uses a single ISBN. Kindle needs none.
- Kindle's text pop-ups are not built. The headline type is larger than the size at which Kindle asks for them. This was not checked in Kindle Previewer.
- Each store has its own form for declaring generated artwork ([ADR 0015](0015-declare-ai-generated-artwork.md)).

## Verification

EPUBCheck reports no errors and no warnings on the built file. Not yet run: Kindle Previewer, Apple Books, Google Play Books, and Kobo have not opened it.
