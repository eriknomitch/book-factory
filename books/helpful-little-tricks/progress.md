# Progress: Helpful Little Tricks

The working log for this book. Newest entry first. An agent starting a session reads this file before anything else.

## Where it stands

Last updated: 2026-11-29.

| | |
|---|---|
| Stage | Complete in draft, reviewed from the top down twice, and reviewed a third time on 2026-11-29 for whether it will sell. It has a new cover, a store listing, and a plan for putting it on sale. The owner's steps remain, and the owner's words. |
| Pages | 66: title page, "This book belongs to", a note for grown-ups, 60 lesson pages, a chart of the thirty tricks on two pages, and notes for grown-ups |
| Build | Runs. 899 checks pass, with no warnings, and none fail. |
| Files built | Interior PDF and cover PDF for Lulu hardcover and for KDP paperback, a fixed-layout EPUB, a square ebook cover image, and the store listing with six pictures for the product page |
| Image spend | US$13.96 of a US$60 budget, in 172 requests. The OpenRouter account had US$1.83 of credit left on 2026-11-29. |
| Review | A top-down [review and plan](reviews/2026-11-22-top-down/review.md) was written on 2026-11-22. The owner approved the plan the same day, and all four stages were carried out. Its [outcome](reviews/2026-11-22-top-down/outcome.md) says what changed, what did not, and what is open. A [second-pass review](reviews/2026-11-22-second-pass/review.md) followed the same day, after the lessons were re-ordered. Its [outcome](reviews/2026-11-22-second-pass/outcome.md) is filed with it. A [will-it-sell review](reviews/2026-11-29-will-it-sell/review.md) of 2026-11-29 looked at the book as a shopper meets it, and its [outcome](reviews/2026-11-29-will-it-sell/outcome.md) says what changed. |
| Reading | A [mock reading](readings/2026-11-29-parent-child-6/report.md) of 2026-11-29, as a parent reading to a child of six. It is a prediction by an agent. |
| Selling | [launch.md](launch.md): what stands between the built book and its first buyers, and whose each step is. [listing.yaml](listing.yaml) is the store listing. |
| Previews | [previews/](previews/contact-sheet.jpg) |

![All spreads](previews/contact-sheet.jpg)

![Cover for the Lulu hardcover](previews/cover-lulu-hardcover.jpg)

![The pictures for the product page](previews/listing-images.jpg)

The book is not publishable yet. Every check passes, but no printer, store, shopper, or reader has seen it. The cover was tested on simulated shoppers and the book was read by a simulated parent. Both are predictions.

## Next

The steps are set out in [launch.md](launch.md), with what is ready for each. In short:

1. The owner looks through the previews, above all the new cover and the four pictures painted on 2026-11-29 (pages 10, 27, 29, and 30), and says what to change.
2. The owner reads the book to a child. The [mock reading](readings/2026-11-29-parent-child-6/report.md) ends with twelve things to watch for.
3. The owner writes what only the owner can: the copyright page in [book.yaml](book.yaml), and the line about the pictures and the note about the author in [listing.yaml](listing.yaml).
4. Order a printed proof, and upload the interior and cover PDFs to each printer's previewer.
5. Confirm the store's limits in `factory/profiles.yaml` against the store's own pages, then enter the listing from `build/helpful-little-tricks/listing/listing.md`.
6. Open the EPUB in Kindle Previewer and Apple Books.
7. Re-check the printer and store figures against the pages linked from the [research notes](../../docs/research/README.md) before submitting.

## Waiting on the owner

| Item | Why it is needed |
|---|---|
| A full copyright notice and any legal text | Page 2 prints "2027" and nothing else of the owner's. The owner chose on 2026-11-22 to leave it for now. A line about the AI-made illustrations belongs here ([ADR 0015](../../docs/adrs/0015-declare-ai-generated-artwork.md)). Its wording is the owner's. |
| Dedication | Optional. Printed on page 2 if given. |
| A look at every spread | The lessons, their wording, the "Your turn" lines, and the pictures were chosen and reviewed by an agent |
| Whether to print the names of the bodies whose advice the notes follow | The plan said the notes would name them. They are not printed. They are listed in the [fact check](research/2026-11-22-notes-for-grown-ups.md). |
| A look at the new cover | Chosen by a blind test on fourteen simulated shoppers ([ADR 0040](../../docs/adrs/0040-a-cover-on-a-band-of-colour.md)). It replaces the cover the owner approved on 2026-11-22. The owner can have the old one back: it is one commit before the change. |
| The back cover text | An agent's, of 2026-11-22: three sayings, how the book is used, and "Ages 4 to 8". The three sayings now stand on the blue band. The owner may want other words. |
| The line about the pictures, and a note about the author | Two empty slots in [listing.yaml](listing.yaml). Seven of fourteen simulated shoppers said the pictures looked machine-made or asked who drew them, and nine asked who the author is. |
| The price and the store categories | [listing.yaml](listing.yaml) holds an agent's recommendations with their reasons: US$12.99 for the paperback, and three categories to look for. |
| Whether to pay an illustrator for the cover | One hand-painted picture by a named person, on the front, is the change most likely to matter that an agent could not make |
| Thirteen pictures with a smaller fault | Listed in the [picture audit](reviews/2026-11-29-will-it-sell/data.md#the-picture-audit). Each costs about US$0.15 to paint again. The account's credit, US$1.83, pays for about ten. |
| The four "Your turn" lines that need a lid, a coat, a shadow, or a lace | In the mock reading each was put off, because the thing was not on the sofa. An empty-handed version could be added to each. |
| The notes for grown-ups on the last page | Written by an agent from the [fact check](research/2026-11-22-notes-for-grown-ups.md). They give safety advice, so the owner should read them. |
| ISBNs and prices | One ISBN for each printed format sold beyond the printer's own shop, and one for the EPUB if a store needs it. Costs are in [covers, costs, and store rules](../../docs/research/2026-11-22-covers-costs-and-store-rules.md). |
| Cover finish, glossy or matte | Chosen when uploading |
| Whether "30 Tricks That Stick for Life!" is already in use | Not checked |
| A read-aloud with a child | Three agent reviews and one [mock reading](readings/2026-11-29-parent-child-6/report.md) have been made and no person has read the book. The opening order and the size of the words on the pictures are judgments nobody has tested. |
| The declarations of AI-generated artwork | Made by the owner when uploading. [ADR 0015](../../docs/adrs/0015-declare-ai-generated-artwork.md) says what to answer. |
| Uploading, the printed proof, and the decision that the book is finished | Only the owner can do these |

## Decisions

Made by an agent under [ADR 0006](../../docs/adrs/0006-agents-decide-under-delegation.md), unless the row says the owner approved it. The owner can reverse any of them.

| Date | Decision | Record |
|---|---|---|
| 2026-11-22 | All artwork is regenerated with an image model, text-free, with the originals as style references | [ADR 0007](../../docs/adrs/0007-generated-artwork-through-an-image-api.md) |
| 2026-11-22 | Trim is 8.5 x 8.5 in | [ADR 0008](../../docs/adrs/0008-square-8-5-inch-trim-for-helpful-little-tricks.md) |
| 2026-11-22 | Type is Fredoka, blue with red accents | [ADR 0009](../../docs/adrs/0009-fredoka-typeface-for-helpful-little-tricks.md) |
| 2026-11-22 | The 22 lessons added to the owner's eight, their order, and 64 pages. Replaced by ADR 0016. | [ADR 0011](../../docs/adrs/0011-thirty-lessons-and-64-pages-for-helpful-little-tricks.md) |
| 2026-11-22 | Lulu hardcover and KDP paperback. No IngramSpark for the first edition. | [ADR 0012](../../docs/adrs/0012-lulu-hardcover-and-kdp-paperback-for-helpful-little-tricks.md) |
| 2026-11-22 | One EPUB for Apple Books, Kindle, Google Play Books, and Kobo | [ADR 0013](../../docs/adrs/0013-one-fixed-layout-epub-for-four-stores.md) |
| 2026-11-22 | The cover: the title page's type over the child with the jar, a back with three pictures from inside, an empty spine | [ADR 0014](../../docs/adrs/0014-cover-for-helpful-little-tricks.md) |
| 2026-11-22 | The artwork is declared as AI-generated wherever a store asks | [ADR 0015](../../docs/adrs/0015-declare-ai-generated-artwork.md) |
| 2026-11-22 | Approved by the owner: "Eat a rainbow" replaces "Port means left", the elephants lose "Very", a new order in seven groups, a chart of all thirty tricks as the ending, a page of notes for grown-ups, and 66 pages | [ADR 0016](../../docs/adrs/0016-thirty-lessons-in-a-new-order-and-66-pages-for-helpful-little-tricks.md) |
| 2026-11-22 | Approved by the owner: where a trick lives in letters, the build sets them on the picture | [ADR 0017](../../docs/adrs/0017-words-on-pictures-are-set-as-live-type.md) |
| 2026-11-22 | Approved by the owner: the front cover gains small pictures from inside, the back names three sayings and says "Ages 4 to 8" | [ADR 0018](../../docs/adrs/0018-cover-with-pictures-from-inside-for-helpful-little-tricks.md) |
| 2026-11-22 | Approved by the owner: each lesson has its number in a badge, and its right-hand page has a "Your turn" line | [ADR 0019](../../docs/adrs/0019-numbered-lessons-and-a-line-for-the-child.md) |
| 2026-11-22 | Asked for by the owner: the lessons run from the easiest and most needed to the most advanced. An agent placed each lesson. | [ADR 0021](../../docs/adrs/0021-lessons-ordered-from-easiest-to-most-advanced-for-helpful-little-tricks.md) |
| 2026-11-22 | Chosen by the owner: "Righty tighty" opens the book, then "My left hand makes an L", then the nine everyday habits with no two of one subject side by side | [ADR 0022](../../docs/adrs/0022-a-famous-saying-opens-helpful-little-tricks.md) |
| 2026-11-22 | Approved by the owner: the build warns about a word on a picture smaller than a size the book sets. This book sets 14 pt. | [ADR 0023](../../docs/adrs/0023-a-lower-size-limit-for-words-on-pictures.md) |
| 2026-11-29 | This is the book the factory puts on sale first | [ADR 0039](../../docs/adrs/0039-helpful-little-tricks-is-the-book-to-sell-first.md) |
| 2026-11-29 | A new cover: a blue band behind the title, the paper below, a speech bubble, four named sayings, and an age badge. Replaces the cover of ADR 0018, which the owner had approved. | [ADR 0040](../../docs/adrs/0040-a-cover-on-a-band-of-colour.md) |
| 2026-11-29 | A store listing kept with the book and checked by the build | [ADR 0041](../../docs/adrs/0041-a-listing-kit-for-each-book.md) |
| 2026-11-28 | The painting technique, the paper sheet and colour, and the image model moved to the shared style `styles/watercolor-pencil`, which Erik Mooves In uses too. The book keeps its palette and the child in `art/subject.txt`. The built book did not change. | [ADR 0028](../../docs/adrs/0028-art-styles-shared-across-books.md) |

Smaller choices, not worth an ADR each:

| Choice | Reason |
|---|---|
| The child wears the blue and cream striped shirt on every page | It is on the cover and on the jar pages. The red sweater on the original left-hand pages is dropped so the child is recognizable. |
| Pages that depend on left and right show the child from behind | A child facing the reader shows their left hand on the reader's right. This applies to the left hand, the table setting, and the boat. |
| Trick pages carry a caption under the headline | The headline is the saying. The caption tells the adult reading aloud how to do it. |
| The trick page is the left page and the benefit page the right | A lesson reads as one spread |
| "I can open jars and close them tight!" has "tight!" in red. "My left makes an L." became "My left hand makes an L." | The accent word carries the point of each page. "Hand" was added because the sentence is read aloud to a child. |
| Hands are drawn as fists, in mittens, behind the back, or holding something where the page allows | A hand with the wrong number of fingers is the most common fault in generated art |
| A friend, a parent, and a firefighter appear | Sharing, crossing a road, being found, and fire safety each need a second person |
| "Stop, look, listen" became "Stop. Look. Listen. Think." | The UK and Australian road safety wording has four words |
| The shoelace caption begins with the starting knot | "Loop, swoop, and pull" covers the bow only |
| The tag caption reads "If there is a tag" | Not every garment has one |
| Page 2 has a "This book belongs to" line | The page is otherwise nearly empty until the owner's lines exist |
| The closing page used the title page's picture again. Since ADR 0016 the ending is the chart, and that page is gone. | The child who waved hello waved goodbye. It also saved an image request. |
| The lesson number sits at the bottom outside corner of the left page | The top of every page is full of type, and long headlines fill the line |
| The compass letters are paper-coloured, on the blue ring | Nothing else on that picture has room for them, and it looks like a real compass |
| The months are short forms, red above the knuckles and blue under the dips | Twelve names in three inches. The colours match the yellow knuckles and blue dips only by position, so the caption says which is which. |
| "D" and "B" are set large and turned a quarter turn above the camels | The trick is the letter lying on its back |
| The chart's names are short forms of the sayings | A cell holds two lines of about fifteen letters |
| Six right-hand pictures were made 5% to 9% smaller | The "Your turn" line needs clear paper under the headline |
| The plate for "Eat a rainbow" has no grapes, and the notes tell adults to cut small round fruit and raw vegetables for children under four | The CDC and the American Academy of Pediatrics list both as choking risks |
| American spelling | The owner's choice, 2026-11-22 |
| "10 > 2" is set above the alligator | The page is about the sign, and the piles hold ten apples and two |
| "ceiling" and "ground" sit on paper-coloured patches on the cave's rim | Paper-coloured letters on the tan rock could not be read |
| Kerning is off on the ROY G. BIV and planets pages | The typeface pulls a capital V into the letter or space before it |
| The sayings made of first letters have no full stop | Three of the four had none |
| The title page child was made 15% smaller | The author line did not fit above the child's hair |
| The lesson number on the alligator page sits beside the top of the pile | In the corner it hid one of the ten apples |
| The months and the compass letters are 16 pt | They were 12 and 13 pt, and the trick on those two pages is in those words |
| The cover uses the jar picture from "Righty tighty", not a new painting | It is the hero cover.md proposed, and it was already reviewed |
| The cuffs trick is drawn as two steps with no figure | A child half way into a jacket came out with three sleeves. Two fists and one sleeve can be counted. |
| The buttoned cardigan on page 27 has a round neck, and the one laid flat on page 26 a V | On a V the top button sat off the row, under "My buttons all line up straight!" |
| The front cover names four sayings a buyer knows, and the elephants and the camels moved to the back | In the cover test, "Angry Elephants In Orange Underpants" and "D has one hump. B has two." left shoppers asking what they were for |

## Log

### 2026-11-29: a review of whether the book will sell

The owner asked for "a bestselling book", with full freedom. An agent chose this book ([ADR 0039](../../docs/adrs/0039-helpful-little-tricks-is-the-book-to-sell-first.md)) and reviewed it as a shopper meets it. The [review](reviews/2026-11-29-will-it-sell/review.md), its [data](reviews/2026-11-29-will-it-sell/data.md), and its [outcome](reviews/2026-11-29-will-it-sell/outcome.md) are filed.

Tests, all by fresh agents, all predictions:

- A blind test of cover designs on fourteen simulated shoppers, in two rounds. The cover as it stood was the first choice to buy for 2 of 14, and none could say what its "tricks" were. The new design was the first choice for 5 of 6 in the second round.
- An audit of all 61 masters at full size. 36 were clean. Two faults were of the kind a reviewer would post, and both are gone.
- One [mock reading](readings/2026-11-29-parent-child-6/report.md), as a parent reading to a child of six. Eight of its twelve proposals were carried out.

Done:

- A new cover ([ADR 0040](../../docs/adrs/0040-a-cover-on-a-band-of-colour.md)), and the cover features it needs in the factory, with 27 checks.
- A store listing, [listing.yaml](listing.yaml), checked by the build, with six pictures for the product page ([ADR 0041](../../docs/adrs/0041-a-listing-kit-for-each-book.md)).
- [launch.md](launch.md): the steps to the first buyers, and whose each is.
- Four pictures painted again: the cuffs trick (page 10), the buttoned cardigan (page 27), the child in the storm (page 29), and the short shadow (page 30).
- Six lines of words changed, on pages 3, 6, 28, 35, and 66. The note for lesson 13 has a [fact check](research/2026-11-29-thunder-indoors.md).
- The build passes 899 checks, with no warnings, and fails none.

Caught and fixed:

| Fault | Fix |
|---|---|
| The first cover prototype with words on it set them by eye, and four touched their pictures. Every shopper who saw it called it careless. | The build measures each caption with the font file and fails if it touches a picture |
| The compass picture on the cover brought the rim of the waffle plate with it | A cover picture can name a box to paint over with paper |
| Naming the safety tricks on page 3 made the page overflow | The build caught it. Two sentences were shortened. |
| The chart's picture for lesson 4 was cut from empty paper after the picture changed | The crop was set again, and looked at |
| A small picture on the back cover cut off two children's heads | The crop was moved |

Known and left as it is:

| Page | What |
|---|---|
| 26 and 27 | The cardigan has a V neck laid flat and a round neck when buttoned |
| 30 | A hanging hand shows three fingers and a thumb. So do hands on pages 7, 20, and 21. Each is about half an inch high. |
| 10 | The lesson number sits on the pale wash under the sleeve |
| 38 | The laces are not crossed first, as the caption says |
| 41 | The octopus in the open book has seven arms, and the book's pictures are upside down to the reader |
| 46 and 47 | The clock's short hand is about four fifths as long as the long one |
| 12, 15, 17, 36, 56, 57 | Smaller faults, listed in the [picture audit](reviews/2026-11-29-will-it-sell/data.md#the-picture-audit) |

Image requests:

| | Requests | Cost |
|---|---|---|
| 1K drafts, with the draft model | 8 | US$0.08 |
| 4K renders | 4 | US$0.50 |
| Total for this entry | 12 | US$0.58 |

The ledger total is US$13.96. OpenRouter reported US$28.17 used of US$30.00 bought, across all four books and the benchmarks, which leaves US$1.83.

Not done, and not checked:

- No shopper, reader, child, printer, or store has seen the book. The cover test and the reading are predictions by agents.
- The built cover differs in small ways from the prototype that was tested, and was not tested again.
- How the blue band prints.
- Every limit the listing is checked against was seen in a search summary or recalled. None was read on the store's page.
- The four new pictures were looked at by the agent that made them.
- The shadow's draft failed the text-area measure and was rendered anyway, against the runbook. The render was made smaller when promoted, and passes.

### 2026-11-28: the painting style moved to a shared style

The book's `art/style.txt`, `art/paper.jpg`, paper colour and image model moved to [styles/watercolor-pencil](../../styles/README.md), which both books now name as `art.style` ([ADR 0028](../../docs/adrs/0028-art-styles-shared-across-books.md)). The palette and the child are in `art/subject.txt`. The book was built before and after: every page and cover looks the same and every check passes. A page drawn again from now on gets slightly different words: "Not glossy, not 3D, not digital." and "Every hand has five fingers." are added. No image was requested.

### 2026-11-22: second-pass review, stages 2 to 4

No picture was changed and no image was requested.

- The owner chose a different opening from the one the review proposed: a famous saying first. "Righty tighty" is now lesson 1, "My left hand makes an L" lesson 2, and the nine everyday habits lessons 3 to 11 ([ADR 0022](../../docs/adrs/0022-a-famous-saying-opens-helpful-little-tricks.md)). Lessons 12 to 30 did not move. The numbers in the notes on the last page follow.
- Page 3 has a new last paragraph that sends the adult to the notes on the last page before teaching the safety tricks.
- The build warns about a word on a picture under a size the book sets ([ADR 0023](../../docs/adrs/0023-a-lower-size-limit-for-words-on-pictures.md)). It gave 17 warnings at 14 pt. The compass letters and the twelve months are now 16 pt and "my friend" on the card is 14 pt. No warning is left.
- Two "Your turn" lines now have the child use the trick: the compass points, and the S's in "dessert".
- The lesson number on the alligator page hid one of the ten apples. A page can now set `number_bottom` to lift its number, and that page does.
- The book's `README.md` lists the lessons in the present order.
- The build passes 853 checks, with no warnings, and fails none. The alligator page was opened from the EPUB in a browser.
- The review's [outcome](reviews/2026-11-22-second-pass/outcome.md) says what changed, what did not, and what is open.

Not done, and not checked:

- Nobody but an agent has read the changed pages, and no child has been read the book.
- Whether the larger labels read well on paper.
- Page 2 still prints "2027" as the owner's only line.

### 2026-11-22: second-pass review, stage 1

No page was changed and no image was requested.

- At the owner's request the book was reviewed again from the top down, after the lessons were re-ordered. The artwork was already pulled, and the build passed 797 checks and failed none.
- Read all 34 spreads and the cover in order, and the first review and its outcome.
- Wrote the [second-pass review and plan](reviews/2026-11-22-second-pass/review.md), with its [data](reviews/2026-11-22-second-pass/data.md). It found no fault of the size the first review found. Its plan: a new order inside the first nine lessons so that three hygiene spreads do not open the book, a sentence on page 3 that points to the notes, and a lower size limit for words on pictures. No artwork.
- It asks the owner two questions: the order of the first nine, and the text of page 2, where the copyright line is "2027" alone.
- Waiting for the owner to approve the plan before stage 2.

### 2026-11-22: lessons re-ordered from easiest to most advanced

No picture was changed and no image was requested.

- At the owner's request, the thirty lessons were put in a new order, from everyday habits to facts from school ([ADR 0021](../../docs/adrs/0021-lessons-ordered-from-easiest-to-most-advanced-for-helpful-little-tricks.md)). Hand washing is now number 1 and the planets are still number 30.
- The numbers in the notes on page 66 were changed to match. The note on page 3 now says the tricks start easy and grow harder.
- The build passes 797 checks and fails none. The owner's author name and copyright line are now in `book.yaml`.
- The place of each lesson is an agent's judgment. The owner should look at the order in the [contact sheet](previews/contact-sheet.jpg).

### 2026-11-22: the review process kept as a skill

No page was changed and no image was requested.

- At the owner's request, the process of the top-down review was written as a skill, [.claude/skills/review-book/](../../.claude/skills/review-book/SKILL.md), for any book in `books/` ([ADR 0020](../../docs/adrs/0020-books-are-reviewed-top-down-in-four-stages.md)). It holds the four stages, templates for the four review documents, and seven scripts. It holds nothing about this book.
- Each script was run against this book and ran without error.
- The skill has not been used on a second book, and has not been run from start to finish by an agent that did not write it.

### 2026-11-22: top-down review, stages 3 and 4

Stage 3, the parts. Each lesson was asked whether a parent can teach it from the page, whether the picture carries the trick, and whether the right-hand page is worth its space.

- Set "10 > 2" above the alligator, "ceiling" and "ground" on the cave, and "my friend" on the card.
- Redrew the buttoned cardigan with five buttons, to match the facing page. It passed on the first draft.
- Reworded four lines: the cuffs caption, "Clean hands! Now I can eat!", the "friend" caption, and the stop, drop, and roll turn line.
- Left 23 lessons as they were after stage 2.

Stage 4, the small details.

- Kerning: the typeface pulled the I of "BIV" into the V, and closed the space in "My Very" and ", Venus". A page can now set `kern: false`. Every pair of letters in the printed text was then checked against the kerning tables of both weights. No other pair loses a letter or a space.
- The planets headline is 42 pt, because without kerning its first line filled the page at 44. The headline check now measures a line the way it is printed.
- Punctuation: no full stop after "Never Eat Soggy Waffles", and a comma in "Knife, spoon, and right".
- Alt text: American words in five places, and the knuckles described as they are painted.
- Counts on facing pages were compared: buttons, clock times, strawberries on the cake, brownie halves, rainbow bands, and cutlery.
- Opened four EPUB pages in a browser: labels, turned letters, and stars show as in print.
- Wrote the review's [outcome](reviews/2026-11-22-top-down/outcome.md).

Known and left as it is:

| Page | What |
|---|---|
| Smell the flower | The cupcake on the right page is still a muffin with a candle |
| Angry elephants, right page | The picture book in the picture shows six things, not five: an orange as well |
| Start with the bottom button, right page | The top button sits on the slope of the collar, a little left of the other four |
| The compass | The letter S is 0.52 in from the bottom trim, just inside the margin |

Image requests:

| | Requests | Cost |
|---|---|---|
| 1K draft | 1 | US$0.06 |
| 4K render | 1 | US$0.12 |
| Total for this entry | 2 | US$0.18 |

The ledger total is US$12.46. OpenRouter reported US$13.37 used of US$15.00 bought, which leaves US$1.63.

Not done, and not checked:

- No printer's previewer, no store, no reader, and nobody but the agent has seen the changed pages.
- The EPUB in Apple Books and Kindle Previewer.
- Whether "Tricks That Stick for Life" is in use elsewhere.

### 2026-11-22: top-down review, stage 2, the top-level changes

Done, as the owner approved:

- Replaced "Port means left" with "Eat a rainbow": fact check, text, two drafts, two 4K renders, two masters. Both pages passed on the first draft.
- Dropped "Very" from the angry elephants.
- Reordered the lessons into seven groups ([ADR 0016](../../docs/adrs/0016-thirty-lessons-in-a-new-order-and-66-pages-for-helpful-little-tricks.md)).
- Numbered every lesson and wrote a "Your turn" line for every right-hand page ([ADR 0019](../../docs/adrs/0019-numbered-lessons-and-a-line-for-the-child.md)).
- Set words on thirteen pictures ([ADR 0017](../../docs/adrs/0017-words-on-pictures-are-set-as-live-type.md)): tight and loose, loop swoop pull, fork knife spoon, dessert and desert, hour and minutes, the twelve months, stop drop roll, N E S W, R O Y G B I V, D and B, the eight planet initials, morning and night, and "because".
- Replaced the closing page with a chart of all thirty tricks across two pages, with a star to color for each, and added a page of notes for grown-ups with its own [fact check](research/2026-11-22-notes-for-grown-ups.md).
- Rewrote the note for grown-ups on page 3.
- Rebuilt the covers ([ADR 0018](../../docs/adrs/0018-cover-with-pictures-from-inside-for-helpful-little-tricks.md)).
- Extended the build: lesson numbers, the "turn" line, labels, chart pages made from crops of the masters, per-page body settings for text pages, small pictures on the front cover, a small line on the back cover, and checks for each of these.
- Read all 34 spreads again in order. The book is better as a whole: it counts its tricks, the pictures carry their letters, each spread gives the child a turn, no stretch is all one kind, and it has an ending.

Caught and fixed:

| Fault | Fix |
|---|---|
| The stars on the chart printed solid black | The PDF renderer ignores page CSS inside an inline SVG. The star's colours are now attributes of the shape. |
| The "Your turn" line touched the hair or the picture on seven right-hand pages | Six masters were made 5% to 9% smaller, and the new "Eat a rainbow" page was promoted at 93% |
| The letter S on the compass ring fell outside the safety margin | The four letters sit toward the inner edge of the ring, at 13 pt |
| A back cover paragraph with a colon in it was read as a YAML mapping | Quoted |
| The first note on the short shadow said more than its sources | Rewritten to what the EPA page says |

Seen and left for stage 3 or 4:

| Page | What |
|---|---|
| ROY G. BIV | In the headline and on the chart the letters "IV" run together. Fixed in stage 4. |
| The alligator | No numbers and no sign yet. Added in stage 3. |
| Stalactites | No "c" and "g" on the picture yet. Added in stage 3. |
| "Clean hands are ready to eat!" | Reads as if the hands are eaten. Reworded in stage 3. |
| The paper with a star, the cardigan's buttons, the firefighter page | As listed in the review |

Image requests:

| | Requests | Cost |
|---|---|---|
| 1K drafts | 2 | US$0.10 |
| 4K renders | 2 | US$0.25 |
| Total for this entry | 4 | US$0.35 |

The ledger total is US$12.28. OpenRouter reported US$13.19 used of US$15.00 bought, which leaves US$1.81.

Not done, and not checked:

- Stages 3 and 4 of the review.
- No printer's previewer, no store, no reader, and nobody but the agent has seen the new pages.
- The EPUB was checked by EPUBCheck only. The chart's stars are inline SVG, which has not been opened in Apple Books or Kindle Previewer.

### 2026-11-22: top-down review, stage 1

No page was changed and no image was requested.

- The masters were pointer files again when the session started. `git lfs pull` fetched them. The setup script's Git LFS step has now failed in two sessions.
- Built the book: 601 checks passed and 2 failed, as before.
- Read all 33 spreads in order, the owner's original pages and cover, and listings of comparable books.
- Wrote the [review and plan](reviews/2026-11-22-top-down/review.md). Its main findings: nothing counts the thirty tricks, the pictures of about a dozen tricks lack the letters the trick depends on, the right-hand pages give the child nothing to do, the book has no ending, and the cover no longer shows what kind of tricks these are.
- The plan needs about US$0.50 of artwork, and holds about US$1.00 for stage 3. The OpenRouter account had US$2.16 of credit.
- Waiting for the owner to approve the plan before stage 2.
- At the owner's request the review was moved to a dated folder, [reviews/2026-11-22-top-down/](reviews/README.md), with the owner's [prompt](reviews/2026-11-22-top-down/prompt.md) word for word and the [data](reviews/2026-11-22-top-down/data.md) the review rests on: the pages as read, where the artwork begins on each page, and the searches.

### 2026-11-22: lessons 3 to 30, front and back matter, covers

Done:

- Chose the other 22 lessons and checked all of them against sources before drawing ([fact check](research/2026-11-22-lesson-tricks.md)).
- Wrote the text and art prompts for 28 lessons, and produced their 56 masters at 2700 x 2700 px.
- Added a "This book belongs to" page, a note for grown-ups, and a closing page.
- Built print covers for both printers and a square ebook cover.
- Extended the build: text pages, two-line captions, a headline size for one long saying, covers, a cover image and Kindle entries in the EPUB, and checks for the owner's text, the lesson count, and the covers.
- Extended the art tool: `clear` measures a draft's text area before the 4K render, and `promote` can fade the top of a picture into paper or make a picture smaller.
- Researched cover sizes, printing cost, the stores' rules on AI-generated content, and ISBNs ([covers, costs, and store rules](../../docs/research/2026-11-22-covers-costs-and-store-rules.md)), and recorded ADRs 0011 to 0015.

Caught in review and fixed:

| Fault | Fix |
|---|---|
| Hold your cuffs, trick: the child filled the page and the hair reached the headline. A second draft put a blue rag in the fist. | Third draft asks for a small full figure with the sleeve end pinched in the fist |
| Scrub for twenty seconds, trick: hair in the headline area | Redrafted with a smaller child |
| Knuckles, trick: yellow dots sat on the back of the hand, below the knuckles | Redrafted with the knuckle bumps painted yellow and the dips blue |
| Short shadow, trick: the shadow stood up beside the child like a second figure | Redrafted with the shadow lying flat on the ground |
| Hug a tree, both pages: the 4K render grew the trunk up into the headline, though the drafts had stopped it short | The trunk is faded into the paper when the master is promoted |
| The author line would have sat on the child's hair on the title page and the cover | Found by building once with a made-up name. The title page child and the cover picture were made smaller, and the build now keeps that room clear. |
| Twelve requests sent at once were refused when the credit ran low | Sent three at a time. A refused request costs nothing. |

Known and left as it is:

| Page | What |
|---|---|
| Start with the bottom button | The cardigan has five buttons on the left page and four on the right. Redrawn with five on 2026-11-22. |
| Short hand, hour, trick | The clock's rim comes within 0.2 in of the bottom trim |
| Port means left, trick | The boat is meant to be seen from behind. Nothing in the picture proves it, apart from the facing page. The lesson was removed on 2026-11-22. |
| Stalactites, trick | More than five spikes hang from the ceiling. The prompt asked for five. |
| Smell the flower | The cupcake on the right page is a muffin with a candle |
| Stalactites and the planets, benefit | The picture starts close under the headline |

Image requests for the 56 new pages:

| | Requests | Cost |
|---|---|---|
| 1K drafts | 63 | US$3.19 |
| 4K renders | 57 | US$7.11 |
| Total for this entry | 120 | US$10.30 |

- 50 of the 56 pages were approved on their first draft.
- A finished page cost US$0.18 on average.
- The ledger total is US$11.93. OpenRouter reported US$12.16 used of US$15.00 bought. The difference of US$0.23 was there before this entry.

Not done, and not checked:

- No printer's previewer and no store has seen these files.
- The EPUB was checked by EPUBCheck and in headless Chromium only, not in Apple Books or Kindle Previewer.
- Nothing has been printed. Color and sharpness on paper are unknown.
- No child or parent has read the pages.
- Nobody but the agent has reviewed the artwork.
- A cover for Lulu's Global Distribution, which needs Lulu's own template and a barcode.
- CMYK output for IngramSpark.

### 2026-11-22: tooling after the pilot

No pages were added and no image was requested.

- The masters were pointer files when this session started: the setup script's Git LFS step had failed. They were pulled by hand and the build gave the same result as the pilot, 52 checks passed and 2 failed for page count. The setup script was changed. A fresh session has not yet confirmed it ([re-check note](../../docs/research/2026-11-22-cloud-session-recheck.md)).
- `factory.art` now asks OpenRouter what a model accepts before it sends a request, and `python3 -m factory.art model` prints it.
- The owner decided that artwork is requested only through `factory.art`, and that the OpenRouter plugin is used for lookups ([ADR 0010](../../docs/adrs/0010-artwork-requests-only-through-the-art-tool.md)).
- The account showed US$15.00 of credit bought and US$1.86 used.

### 2026-11-22: setup and two-lesson pilot

Done:

- Accepted ADRs 0002 to 0005 on the owner's word, and recorded the delegation as ADR 0006.
- Verified the toolchain in the cloud container and saved it in the environment's setup script ([build environment note](../../docs/research/2026-11-22-build-environment.md)).
- Compared image models through OpenRouter and chose Gemini Nano Banana 2.1 ([image generation note](../../docs/research/2026-11-22-image-generation-apis.md)).
- Made a character sheet from the cover and two original pages. It is sent with every request.
- Wrote the build: `factory/build.py`, `factory/art.py`, `factory/checks.py`, and one page template for print and ebook.
- Produced five masters at 2700 x 2700 px: the title page, and the trick and benefit pages for "Righty tighty, lefty loosey" and "My left hand makes an L".
- Built an interior PDF for Lulu hardcover and for KDP paperback, and a fixed-layout EPUB that passes EPUBCheck with no errors or warnings.

Caught in review and fixed:

| Fault | Fix |
|---|---|
| First jar diagram drafts put the lids in the headline area | Prompt now asks for the top 40% empty and the diagram in the lower 58% |
| First left-hand trick draft drew pointing fists, with the two hands showing different sides | Prompt now gives the original hands image as a pose reference and asks for open hands seen from the back |
| A left-hand trick draft had a hand with four digits | Rejected. The other draft was used. |
| First left-hand benefit drafts raised an arm that could be read as the right arm | Child is now drawn from directly behind, with the left arm raised on the left of the image |
| The original left-hand benefit page drew the L backwards as the reader sees it | The page was redrawn from behind |
| Text did not appear in the first build | The image was painted over it. Fixed in the template. |
| Captions were too small at 17 pt | Now 21 pt, and shortened to fit one line |
| Paper tone differed slightly from page to page | Every master is corrected to one paper color when promoted |

Image requests per page:

| Page | 1K drafts | 4K renders | Cost |
|---|---|---|---|
| Character sheet (three models compared, at 2K) | 3 | | US$0.28 |
| Title page | 1 | 1 | US$0.17 |
| Righty tighty: trick | 4 | 1 | US$0.33 |
| Righty tighty: benefit | 2 | 1 | US$0.22 |
| Left hand: trick | 3 | 1 | US$0.30 |
| Left hand: benefit | 4 | 1 | US$0.34 |

Not done, and not checked:

- No printer's previewer and no store has seen these files.
- The EPUB was checked by EPUBCheck and in headless Chromium only, not in Apple Books or Kindle Previewer.
- Nothing has been printed. Color and sharpness on paper are unknown.
- No child or parent has read the pages.
