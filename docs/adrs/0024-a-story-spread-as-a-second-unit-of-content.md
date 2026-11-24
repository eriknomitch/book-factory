# 0024. A story spread as a second unit of content

- Status: Accepted
- Date: 2026-11-24 (proposed and accepted)
- Decided by: an agent, under [0006](0006-agents-decide-under-delegation.md). The owner asked for a proposal, read it, and answered "You choose".

## Context

The build knows one unit of content: a lesson, with a "trick" page and a "benefit" page ([ADR 0002](0002-html-css-source-with-one-folder-per-lesson.md)). A lesson page has a headline of at most two lines in large bold type, a caption or a "Your turn" line, and a number in a badge. The checks count lessons against the subtitle and against the chart.

The second book, [Erik Mooves In](../../books/erik-mooves-in/README.md), is one continuous story. A page of it has a few lines of running text and a full-page picture. It has no headline, caption, number, or chart. Its text is written to be read aloud, so where a line ends is the author's choice. The owner asked for the smallest change that supports it without breaking the first book.

Everything else a story needs is already there: one text-free master per page with live type on top ([ADR 0003](0003-text-free-master-artwork-with-live-text.md)), the PDF per printer, the EPUB, the previews, and the art tool.

## Decision

Add one page kind, `story`, and one unit of content, the story spread. Nothing about lessons changes.

A spread is a folder, `books/<book>/story/<slug>/`, with a `spread.yaml` and a master for each page:

```yaml
title: The first dinner        # for people; not printed
left:
  text: |
    At dinner, everything smelled new.
    The dal was too spicy.
    The warm rotli was not.
  alt: ...                     # what the picture shows
  art: left.jpg                # the default
  prompt: |
    ...
right:
  text: |
    Moomis got the first rotli.
    She always did.
  ...
```

- `pages` in `book.yaml` lists it as `- story: <slug>`, as a lesson is listed as `- lesson: <slug>`.
- The text is set line by line as written, in the place a lesson page has its headline: from `layout.headline_top`, between the `layout.side_margin`s, centred, in the regular weight. `*word*` takes the accent colour, as elsewhere.
- Three new entries in a story book's `layout` give the size: `story_pt`, `story_leading`, and `story_lines`, the most lines a page may carry.
- A spread with only a `right` page, or only a `left` page, is a single page. A story can open on a right-hand page of its own and end on a left-hand one.
- A page may have no `text`. A page may set `kern: false`, `labels`, and `clear_top`, as a lesson page may.
- The art tool takes `story/<slug>:left` and `story/<slug>:right` wherever it takes `lessons/<slug>:trick`.

The build checks, for each story page:

| Check | Limit |
|---|---|
| Side | A `left` page is a left-hand page and a `right` page a right-hand one, so a spread is one opening |
| Lines | No more than `story_lines` |
| Each line | Fits between the side margins at `story_pt` |
| Text area of the master | No more than 1% painted, measured down to the last line of that page's text |
| Type size | `story_pt` is counted in the printer's smallest type size |
| Master, alt text | As for every page with a picture |

The change is 66 lines in five files: `factory/book.py`, `factory/checks.py`, `factory/art.py`, and the two templates.

## Alternatives considered

| Alternative | Why not |
|---|---|
| No change: write each story page as a `text` page under `matter/`, with its own `body_pt` and `body_top` | It works today. But 29 story pages would sit in the folder for front and back matter, their lines would be broken by the renderer and not by the author, nothing would check that a spread is one opening, and the story's type size would be set 29 times. |
| Write a spread as a lesson, with the story text as the headline | A headline is at most two lines of 44 pt bold. The lesson count, the number badge, and the "Your turn" check would have to be switched off for the book. |
| One picture across both pages, cut in two by the build | It is how many picture books are painted. It needs a master twice as wide as it is high, which the art tool, the size check, and the text area check do not handle, and the Lulu hardcover has bleed at the bind edge where the KDP paperback has none. It can be added later as a spread whose two pages name halves of one image. |
| A unit of one page, not of one spread | The owner counts words by the spread, and a story is planned by the page turn. With single pages nothing says which two pages face each other. |
| A separate stylesheet and template for story books | Two layouts to keep alike. The story page is four lines in the page template. |
| Its own position for story text: `story_top`, `story_margin` | The text area check reads the headline's position. A second position is a second place to measure. A story book sets `headline_top` to where it wants its text. |
| A check on the number of words in a spread | The limit is one book's rule. It was counted by hand for the manuscript. |

## Consequences

- A story is written as it is read: one folder per spread, in order, with the lines broken where the author breaks them.
- The first book is not touched. Its stylesheet gets the story rule only if a book sets `story_pt`, so its output is the same to the byte.
- The words of a story page sit at the top of the page, like a headline. A page that wants its text at the bottom, or over a dark picture, needs a further change.
- Every picture still stops below its page's text. Four lines of 26 pt leave the top 2.4 in of an 8.5 in page bare.
- Two facing pages are two pictures. A scene that runs across the gutter has to be painted as two that match.
- A story book's `book.yaml` still carries `caption_pt`, `caption_top`, `caption_margin`, and `number`, which it does not use. The stylesheet styles lesson pages for every book and reads them.
- `factory/book.py` now knows two units of content. A third kind of book would add a third, and at that point the units should share one loader.
- ADR 0002's words "one folder per lesson" now cover one of two units.
- The runbook's loop is written for lessons. It gains a short section on story spreads. The review skill's `art_room.py` reads lessons and has not been tried on a story.

## Verification

Run on 2026-11-24, on the branch that carries the proposal.

- Helpful Little Tricks was built before and after the change. Both builds pass 853 checks with no warnings and no failures. The two check reports are identical. The files inside the two EPUBs are identical except for the build time in `package.opf`. The text of both interior PDFs is identical, and all 66 pages of the Lulu interior render to the same pixels at 50 ppi.
- Erik Mooves In was built in a copy outside the repository, with the first book's blank paper in place of each of its 29 pictures: 32 pages, each spread on one opening, 239 checks pass and none fail, and EPUBCheck reports no errors or warnings.
- Each new check was made to fail: a line of 662 pt, a page of five lines, a story whose opening page was removed so that every left page fell on the right, and a brown rectangle painted into a text area.
- `python3 -m factory.art clear` measured a story page by its target, `story/03-a-large-face:left`.

Run later on 2026-11-24, after the owner approved the manuscript: four story pages were drafted at 1K with `python3 -m factory.art page erik-mooves-in story/<slug>:<part>`, and each draft's text area was measured with `clear`. Run the same day, once the account had credit: all 29 story pages were rendered at 4K and promoted, and the book was built in the repository with its real masters. 32 pages, 259 checks pass with its cover, and none fail.
