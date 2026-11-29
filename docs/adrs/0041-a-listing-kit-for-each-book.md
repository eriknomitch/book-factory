# 0041. A store listing kept with each book, and checked by the build

- Status: Accepted
- Date: 2026-11-29
- Decided by: an agent, under [0006](0006-agents-decide-under-delegation.md)

## Context

A book on a store's page is a cover, a title, a description, seven keywords, three categories, a price, and some pictures of the inside ([selling a picture book](../research/2026-11-29-selling-a-picture-book.md), A1 to A6). The factory built the first of these and none of the rest. They would have been written in the store's setup page on the day of upload, by hand, unchecked, and kept nowhere.

The shoppers of the [cover test](../../books/helpful-little-tricks/reviews/2026-11-29-will-it-sell/data.md) said what a listing must answer before they pay: what is inside, what age it suits, what a page looks like, how big the book is, and who made it.

## Decision

A book may have a `listing.yaml` beside its `book.yaml`. The build reads it, checks it against the store's limits, and writes the listing out ready to paste, with pictures for the product page cut from the built pages.

| In `listing.yaml` | What it is | Whose |
|---|---|---|
| `description` | The store's description, in the HTML the store takes | An agent writes it. Every claim must be one the book keeps. |
| `keywords` | Up to seven phrases a buyer might type | An agent's |
| `age`, `grade`, `series` | As the setup page asks | An agent's, from the cover |
| `categories.recommended` | Up to three | A recommendation. The owner decides. |
| `price.formats` | A price for each format, with the reason | A recommendation. The owner decides. |
| `ai_line`, `author_bio` | A line on how the pictures were made, and who the author is | The owner's words. Empty until the owner writes them. |
| `images` | Pictures made by the build: one page, two facing pages, or a headline beside pages | An agent's |
| `aplus` | The rows under the description: which module, which pictures, which words | An agent's |

The title and the subtitle are not in the file. They come from `book.yaml`, because the store wants them to match the cover (A4).

What the build writes, in `build/<book>/listing/`: `listing.md` with every field in the order the setup page asks for it, `description.html`, and one JPEG for each entry of `images`. A sheet of those pictures goes to the book's `previews/` as `listing-images.jpg`.

What the build checks:

| Check | Limit |
|---|---|
| Title and subtitle | Together within the store's field |
| Description | Within the store's length, counting its tags. Only tags the store accepts, and each one closed. |
| Keywords | No more than the store takes, each within its field, and none that repeats the title |
| Categories | No more than the store takes |
| Claims | None of the words a store forbids a listing to use about itself, such as "bestselling" |
| The book as described | A page count, a size, or an age range in the listing is the book's own |
| Pictures | Each is under the store's file size, and every picture a module names is made |

The limits are in `stores` in `factory/profiles.yaml`.

## Alternatives considered

| Alternative | Why not |
|---|---|
| A Markdown file of suggested text | Nothing would check it. A description that says "64 pages" after the book grew to 66 is the kind of fault a build exists to catch. |
| Write the listing at upload | It is the first thing a buyer reads after the cover, and it would be the only words of the book nobody reviewed |
| Put the price and the categories in as decided | They are the owner's ([AGENTS.md](../../AGENTS.md)). A recommendation with its reason is the most an agent may write. |
| Make the pictures by hand | They are crops of pages the build already renders, and they change when the pages change |

## Consequences

- A listing can be reviewed like a page: read, changed, and built again.
- Every limit in `factory/profiles.yaml` under `stores` rests on a search summary or on an agent's memory. None was read on the store's own page. They must be confirmed before a listing is entered, and the profile says so.
- A book without `listing.yaml` builds as before.
- Only Amazon's limits are in the profile. Another store needs its own entry.
- The build does not know whether a description is true. It checks the three facts it can count.

## Verification

Helpful Little Tricks has a listing. On 2026-11-29 the build passed its 19 listing checks, and wrote `listing.md`, `description.html`, and six pictures, which were looked at. Nothing was entered in any store. The store's setup page has not been seen, so the order of the fields in `listing.md` is from memory.
