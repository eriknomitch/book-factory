# 0040. A cover on a band of colour, with its pictures named

- Status: Accepted
- Date: 2026-11-29
- Decided by: an agent, under [0006](0006-agents-decide-under-delegation.md). Supersedes [0018](0018-cover-with-pictures-from-inside-for-helpful-little-tricks.md), which the owner had approved. The owner gave "full freedom to make any changes" on 2026-11-29, and can reverse this.

## Context

A shopper meets a book as a cover about an inch across, in a row of others, on a white page ([selling a picture book](../research/2026-11-29-selling-a-picture-book.md), B1). The cover of ADR 0018 is cream paper with small pictures around a child. Nobody had looked at it that way.

It was tested on 2026-11-29. Fourteen fresh agents each played one shopper: a grandparent, a parent, a teacher, an aunt, a librarian. Each saw one cover alone at the size of a search result, then several designs in a row, then the same designs at the size of a product page. The orders were shuffled, and nobody was told which design was the present one. The method, every ranking, and what each shopper said are in the [review's data](../../books/helpful-little-tricks/reviews/2026-11-29-will-it-sell/data.md).

What the two rounds showed:

| Finding | Count |
|---|---|
| The cover of ADR 0018 was the first choice to buy | 1 of 8 in the first round, 1 of 6 in the second |
| A shopper could not say what kind of "tricks" a cover without words on its pictures meant | 14 of 14. Magic tricks, pranks, and a story about a boy and a cookie jar were all named. |
| The eye went first to a cover with a field of colour | 14 of 14 |
| A cover that named the sayings under its pictures was the first choice at the size of a product page | 12 of 14 |
| Shoppers who asked what age the book is for, in the first round, where no cover said | 7 of 8 |
| Shoppers who doubted that "Ages 4 to 8" fitted their own child, in the second round, where three covers said it | 6 of 6 |
| A cover whose words touched its pictures was called careless or unfinished | 8 of 8 in the first round. It was ranked last by 4. |
| An all-blue cover with the pictures in discs was called a workbook or an app | 5 of 6 in the second round |
| The chosen design was the first choice to buy | 5 of 6 in the second round |

## Decision

The cover of Helpful Little Tricks is a band of blue behind the title, over the book's own paper. On the paper, the child with the jar says "Righty tighty, lefty loosey!", and four small pictures each carry the saying they stand for. A red badge gives the ages.

| Part | What is on it |
|---|---|
| Band | Blue, across the back, the spine, and the front. Its lower edge curves down in the middle of each panel. |
| Front, on the band | The title in paper colour with "Tricks" in yellow, the catchphrase with "30" in its badge, the author, and the badge "Ages 4 to 8" |
| Front, on the paper | The child with the jar and a speech bubble. Four pictures with their sayings: ROY G. BIV, "Loop, swoop, and pull", "My Very Educated Mother…", "Never Eat Soggy Waffles". Two are for small children and two for bigger ones. |
| Back, on the band | "Tricky things made easy." and three sayings in yellow |
| Back, on the paper | Four pictures, the two paragraphs of ADR 0018, "Ages 4 to 8", and two more pictures beside the barcode area |
| Spine | The band's colour above, paper below, no type |
| Ebook cover | The front panel alone |

The four sayings on the front were chosen because a buyer already knows them. "Angry Elephants In Orange Underpants" and "D has one hump. B has two." were on the first round's covers, and each of its eight shoppers said of at least one that the cover does not say what it is for. Both are now on the back, as pictures.

These are features of the factory, set in `cover` in a book's `book.yaml`:

| Feature | What it is | What the build checks |
|---|---|---|
| `band` | A field of colour behind the title, with the colours of the type on it | The title, catchphrase, and author line are on it. The back panel's band text ends on it. |
| `front.title_top` and five more | The front panel's own type positions, in place of the title page's | Inside the safety margin |
| `caption` on a picture | One or two lines centred under it | No caption sits on a picture. Every caption is inside the safety margin. |
| `front.bubble` | Words in a speech bubble with a tail | The words fit it. It is clear of the pictures and inside the safety margin. |
| `front.badge` | A round mark with a few words | The words fit it. It is clear of the title and the pictures and inside the safety margin. |
| `back.lead` | Lines set on the band under the back's headline | They end on the band |
| `erase` on a picture | A box painted over with paper before the picture is cut, for a neighbour the crop cannot leave out | None. Look at the result. |

The title page inside the book is unchanged.

## Alternatives considered

| Alternative | Why not |
|---|---|
| Keep the cover of ADR 0018 | It was the first choice of 2 shoppers in 14, and none could say what its tricks were |
| All blue, with the pictures in paper-coloured discs | It won the glance in the second round (3 taps of 6, against 2). At full size 5 of 6 called it a workbook or an app, and one teacher distrusted it because the inside would not look like it. |
| A yellow field | Seven of eight eyes went to it first, and seven of eight called it cheap, "like a supermarket activity book" |
| The paper cover with the sayings added | It fades into a white page. It was last or next to last in the row for 5 of 6. |
| A new cover painting | The pictures are the book's own, so the cover promises what the inside is. It would also have cost image credit. |
| The sayings as captions with no speech bubble | The bubble is what told shoppers why the child holds a lid. Without it the child is "sneaking biscuits". |

## Consequences

- A cover picture is still a crop of a master. If that master is redrawn, look at the crop and its caption again.
- The band prints as a large area of one colour. A printed proof must be looked at for banding and for scuffs.
- The yellow on the blue and the paper colour on the blue were not measured for contrast by the build. The build's contrast check is for type on paper.
- Two shoppers in fourteen preferred the quiet cover of ADR 0018: an art teacher and a librarian. Both said that the machine-made look of the pictures would stop them, whichever cover is used.
- The other three books keep their covers. Each could be tested in the same way.

## Verification

The build passes every cover check for both printers and the ebook, on 2026-11-29. Both print covers and the ebook cover were rendered and looked at. The test was made on prototypes, and the built cover differs from the tested one in small ways: the age badge is larger, the captions are larger, and the compass is smaller. The built cover was not tested again. No person has judged either cover, and no printer's previewer has seen the file.
