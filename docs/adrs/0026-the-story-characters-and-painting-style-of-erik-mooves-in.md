# 0026. The story, the characters, and the painting style of Erik Mooves In

- Status: Accepted
- Date: 2026-11-24
- Decided by: the owner, who approved an agent's drafts

## Context

The owner gave a [brief](../../books/erik-mooves-in/README.md#the-brief) for a story of about 32 pages and asked to approve three things before any artwork: the manuscript, a character sheet, and a change to the factory. An agent wrote [manuscript.md](../../books/erik-mooves-in/manuscript.md) and [characters.md](../../books/erik-mooves-in/characters.md). The change to the factory is [ADR 0024](0024-a-story-spread-as-a-second-unit-of-content.md).

What was checked about the Gujarati words, the customs, and the cow is in the book's [research note](../../books/erik-mooves-in/research/2026-11-24-gujarati-words-and-customs.md).

## Decision

On 2026-11-24 the owner approved the manuscript and the character sheet as drafted ("Approve everything").

- The book is 32 pages: a title page, "This book belongs to", an opening page, fourteen spreads, and a page of words for the adult.
- The text is draft 1 of the manuscript: 342 words, with the word "adopted" once, the four Gujarati words dal, rotli, ben, and bhai set like any other word, and Erik silent until page 27.
- The five characters, their sizes, their one outfit for the day and one for the night, and the house are as the character sheet describes them. Moomis is a small Gir cow.
- The painting style is that of [Helpful Little Tricks](../../books/helpful-little-tricks/README.md): watercolor washes and warm brown pencil on cream paper. Each picture reaches the left, right, and bottom edges of its page and fades into bare paper at the top, where the words are set. The house is painted in warm colours and Erik's dusty blue is the one cool colour in it.

The source of the text is `story/<slug>/spread.yaml`. The manuscript file is the reading copy that was approved.

## Alternatives considered

The choices inside the story, and the other way for each, are in the table at the end of the manuscript. The owner read that table and changed none of them.

| Alternative | Why not |
|---|---|
| Twelve spreads, one for each beat of the brief | The page turn between "a very large face" and "It was Moomis" is the book's first joke, and the shoes and "our cow" each end something |
| No page 32 | An adult who does not speak Gujarati has to say the words aloud |
| A new painting style for this book | Two books in one style look like one publisher's, and the style is already known to hold with this image model |

## Consequences

- Artwork can begin. The character sheets are painted first and become the references for every page.
- A change to the text after this is a change to an approved manuscript. It is listed in the book's `progress.md` when it is made.
- Five characters have to look the same on thirty pictures. The first book had one child. Whether this holds is not known until pages are drafted.
- The owner said a reader who speaks Gujarati would be found ("Ok"). Until that reader has seen it, the words on page 32 are an agent's.

## Verification

Run on 2026-11-24: all 32 pages were built with blank paper for the pictures, and every line of the approved text fits its page ([ADR 0024](0024-a-story-spread-as-a-second-unit-of-content.md)). Not run: a read-aloud with a child.
