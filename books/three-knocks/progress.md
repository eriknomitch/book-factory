# Progress: Three Knocks

The working log for this book. Newest entry first. An agent starting a session reads this file before anything else.

## Where it stands

Last updated: 2026-11-29.

| | |
|---|---|
| Stage | Complete in draft. All 36 pages and the covers are built. An agent has reviewed every picture, and nobody else has. No child has read the story or tried a puzzle. |
| Pages | 36: title page, "This book belongs to", how the book works, five chapters of six pages each, a page to write the five words on, notes for the adult, and the answers upside down |
| Story | About 950 words in five chapters. Its last words are DRAGON, FLAME, TICKLE, MOTHER and FRIEND. |
| Puzzles | 29, of ten kinds. The build works each answer out again from the puzzle's data and checks that each chapter's letters spell its word. |
| Build | Runs. 475 checks pass, with no warnings. Two fail, and that is the correct result: the author name and the copyright line are empty. |
| Files built | Interior PDF and cover PDF for Lulu hardcover and for KDP paperback, a fixed-layout EPUB, and a square ebook cover image |
| Image spend | US$3.32 of an agent's guard of US$5, in 49 requests. The owner set no budget. The OpenRouter account had US$2.40 of credit left when the book was built. |
| Reference | [The cast](art/references/cast.jpg) |
| Previews | [previews/](previews/contact-sheet.jpg) |

![All spreads](previews/contact-sheet.jpg)

![Cover for the Lulu hardcover](previews/cover-lulu-hardcover.jpg)

The book is not publishable. Two checks fail, no printer, store, or reader has seen it, and the owner has not looked through it.

## Next

1. The owner looks through the previews and says what to change. A picture costs about US$0.13 to render again, and a draft US$0.01. The account has credit for about fifteen renders.
2. The owner gives the author name and the copyright line, or says to use those of the other books. Then the build passes every check.
3. Try the book on a reader. The `read-aloud` skill gives a prediction. A child of six to nine with a pencil gives the answer: which puzzles stop them, and whether the last words surprise.
4. Review the book from the top down with the `review-book` skill. Each page was reviewed as it was made, and the book as a whole was not.
5. Upload the interior and cover PDFs to each printer's previewer and read what it reports. Order a printed proof, and write in it with a pencil: the paper has to take one.
6. Open the EPUB in Kindle Previewer and Apple Books. The puzzle pages are laid out as tables and the answers are turned type, and neither has been seen in a reader. An ebook cannot be written in, which the stores' listings should say.
7. Re-check the printer and store figures against the pages linked from the [research notes](../../docs/research/README.md) before submitting.

## Waiting on the owner

| Item | Why it is needed |
|---|---|
| The author name, the copyright line, any further legal text, and a dedication if wanted | Only the owner can give them. `owner` in [book.yaml](book.yaml) is empty, and two checks fail until the first two are set. A line about the AI-made illustrations belongs here ([ADR 0015](../../docs/adrs/0015-declare-ai-generated-artwork.md)). |
| A look at every spread and the cover | The pictures were chosen and reviewed by the agent that made them |
| Every word of the book | All of it was written by an agent: the story, the puzzles, page 3, pages 34 to 36, and the back cover |
| A child of six to nine reading the book and solving the puzzles | Whether the puzzles are too easy, too hard, or unclear, and whether the words surprise, is an agent's guess |
| The age line on the back cover | It says "Ages 6 to 9". An agent chose it. |
| Whether the title and the series name stay | "Three Knocks" and "A Last Word Mystery" are working names. One search was made ([research note](research/2026-11-29-the-idea-and-its-readers.md)). Trademarks were not looked up. |
| A budget, if more pictures are wanted | The guard is US$5 and US$3.32 is spent. The account's credit, US$2.40, is the nearer limit. |
| ISBNs, prices, and cover finish | As for the other books |
| The declarations of AI-generated artwork | Made by the owner when uploading. [ADR 0015](../../docs/adrs/0015-declare-ai-generated-artwork.md) says what to answer. |
| Uploading, the printed proof, and the decision that the book is finished | Only the owner can do these |

Known faults an agent chose to leave. Each is a reason to render a page again if the owner wants it gone.

| Page | What |
|---|---|
| 1 and the cover | The night sky ends in a straight soft edge under the title. The render painted sky to the top of the sheet, and the master was faded there. |
| 5 | The same straight soft edge at the top of the picture, for the same reason |
| 6 | The picture is small, 67 percent of the page's width: a door is tall, and the text needs the top of the page |
| 7 | The words say Nell opened the door "just a crack". The picture shows it half open. |
| 23 | Flicker sits on the windowsill, and the words do not say so |
| 25 | The words say Flicker pressed his nose to the glass. The picture is the view from outside. |
| 29 | The two dragons fly towards the reader, and the words say they flew away. The big one is not much bigger than the small one. |
| 30 | The words name Grandpa, and the picture shows Nell alone |
| Chapter 4 | MOTHER is easier to guess than the other four words |
| The ten puzzle pages | They are type on plain paper, with no picture ([open decision 4](open-decisions.md)) |
| Several | Nell's cheeks have red dots on some pages and plain rosy patches on others. The kitchen's wall, window and stairs differ from page to page. |

## Decisions

Made by an agent under [ADR 0006](../../docs/adrs/0006-agents-decide-under-delegation.md). The idea of the book is the owner's. The owner can reverse any of the rest.

| Date | Decision | Record |
|---|---|---|
| 2026-11-29 | The story, its five last words, the reader's age, the format, the style and the typeface | [ADR 0037](../../docs/adrs/0037-three-knocks-a-story-whose-chapters-end-one-word-short.md) |
| 2026-11-29 | A spread of letter puzzles as a third unit of content, with a check that works every answer out again. Chapter titles, a word left out of a line, and text ranged left for story pages. | [ADR 0038](../../docs/adrs/0038-a-spread-of-letter-puzzles-as-a-third-unit-of-content.md) |

Smaller choices, not worth an ADR each.

| Choice | Reason |
|---|---|
| The girl is Nell, the dragon is Flicker, and the grandfather has no name | Short names a child of six can read. Flicker is named only in chapter 4, after his flame is back. |
| The first words of chapters 2 to 5 are the last word of the chapter before | "A dragon!" The child learns at once whether the word was right. |
| Chapter 5 ends as chapter 1 does: three knocks, the bolt, the door, "And there on the step" | The same sentence ends with a stranger the first time and a friend the second |
| The other guesses are in the text | Parrot, lizard and turtle are Nell's own guesses. Tooth and voice are Grandpa's and Nell's. The pepper, the soup and the fingers all happen at once. |
| The first three puzzles of a chapter never give the first letter of its word | With the boxes mixed, the word's first letter comes from one of the last three puzzles |
| Chapter 1's puzzles are the plainest | A shared letter, an odd one out, a gap in the alphabet. The lamp code first counts to seven. |
| No box beside each puzzle | The child would write each letter twice. The boxes of the word carry the puzzle numbers. |
| The lamp code is at the foot of every left-hand puzzle page | The same place each time, whichever page the counting puzzle is on |
| A puzzle about a fish became a gap in the alphabet | "I have fins, and I swim in the sea" is also a shark. The build checks the letter of a clue, not the clue. |
| A page with the five words to write out, in place of a last picture | The five words, read in order, tell the story again. It is the one thing in the book the child makes. |
| The answers are printed upside down on the last page | The last chapter has no next chapter to confirm its word |
| The dragon is not on the cover or the title page | DRAGON is the first word the reader has to find |
| The cover uses the title page's picture | One picture fewer to pay for, as in the other books |
| One character sheet, at 1K | Three figures in a row. It held Nell, Grandpa and the dragon through twenty pictures. The mother dragon is described in words only. |
| The budget is a guard of US$5 | The owner set none, and the account had US$5.73 of credit |

## Log

### 2026-11-29: the book, from the brief to a first build

The owner asked for a book in chapters, each ending in a word that the reader spells from the one-letter answers of small puzzles, with suspense about the word, and left the story, the age and the style to the agent.

- **Research.** Four web searches: puzzle story books in print, early chapter books, letter riddles, and the title. The [note](research/2026-11-29-the-idea-and-its-readers.md) lists what was found and what was not verified.
- **Factory.** A third unit of content, and three additions to the story spread ([ADR 0038](../../docs/adrs/0038-a-spread-of-letter-puzzles-as-a-third-unit-of-content.md)). The solver was tried on eleven good puzzles and ten bad ones. The three other books were built after the change: 853, 259 and 268 checks pass, as before, and Brick Bot Puzzles fails its two owner checks, as before.
- **Words.** The story was written to fit the page: at most eight lines of 17 pt to a page, six on a page that opens a chapter. It has 939 words.
- **Pictures.** 21 masters and a character sheet. 23 drafts and 24 renders were made. Two drafts were not used: a door that stood too high, and a last doorway that showed an empty step where the words say somebody sits. Three renders were not used: one painted the picture twice, one above the other, and two painted sky or wall to the top of the sheet.
- **The draft model ignores the empty top** in this style as well. Every story master was promoted with `--shrink`, between 67 and 90 percent, with the percentage worked out from where each picture starts and where its page's text ends.
- **Two renders grew upward a second time**: the title page and page 5. Both were promoted with `--shrink` and `--fade-top`, after their paper tone was corrected from their corners, because the tool reads the paper tone from the top of the image and theirs was painted.
- **What went wrong and how it was caught.** The first run of drafts stopped at once: the spread titles had a colon in them, which YAML reads as a key. The box numbers of the last word were all printed in one place, because their style shared a class name with the small print. A back-cover picture stood in Lulu's barcode area, and the build said so.
- **Build.** 475 checks pass. Two fail, for the author name and the copyright line.
- **Not done.** No review of the whole book, no mock reading, no reading by a child. The EPUB was checked by EPUBCheck and not opened in a reader.
