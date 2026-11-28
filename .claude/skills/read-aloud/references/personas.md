# Personas

A persona is who reads, who listens, and the sitting they are in. It is written on a card before the book is opened, and the reader plays that card and nothing else.

Fact numbers in brackets point at the two research notes: a number alone is in [Reading aloud to children](../../../../docs/research/2026-11-28-reading-aloud-to-children.md), and a number after "methods" is in [Simulated readers](../../../../docs/research/2026-11-28-simulated-readers.md).

## Contents

- [Where each line of a card comes from](#where-each-line-of-a-card-comes-from)
- [Rules for a card](#rules-for-a-card)
- [The lines, and what the draw leans on](#the-lines-and-what-the-draw-leans-on)
- [Kinds of reader](#kinds-of-reader)
- [Requests, and the card each one gives](#requests-and-the-card-each-one-gives)

## Where each line of a card comes from

| Source | When | Worth |
|---|---|---|
| The owner, describing a real person | "My daughter is four, hates sitting still, and loves cows" | The most. A persona built from a real person predicts better than one built from a label (methods 11d, 11e, 14a). Use their words. |
| The request | "A parent reading to a child of four at bedtime" | It is what was asked for. It fixes those lines. |
| The draw | Every line the two above leave open | It keeps the reader from choosing a listener who suits the book. It is not knowledge about any child. |

Say on the card which source each line has. The report repeats it.

## Rules for a card

- **Keep only what changes a prediction.** A listener's favourite colour changes nothing. Every extra detail also makes the persona stand for fewer real people (methods 5b, 5f).
- **No draw is re-drawn.** A tired child who wanted another book is a fair test of a bedtime book.
- **Do not cast by label.** Give the persona no nationality, class, religion, or culture unless the request does. When the request does, write what the person knows and does ("has cooked dal all her life", "has never heard the word rotli"), not the label. A simulated person who is given an identity label comes out as a caricature of it, closer to what outsiders think of the group than to its members (methods 12h, 12i).
- **No names are needed.** Call them the reader and the listener. If the owner names a real child, the name stays out of every file: write "the owner's daughter".
- **The persona does not know the book.** Unless the request says it is a later reading, the reader has not looked inside and the listener has never seen it.
- **The card says nothing about the book.** It goes into the pack.

## The lines, and what the draw leans on

`cast.py` holds the tables. The weights are an agent's estimates, set on 2026-11-28. This table says what each leans on. Change a weight in the script when a source gives reason to, and say so here.

| Line | What it changes in the reading | Values, with their weights | Leans on |
|---|---|---|---|
| Reader, tonight | Patience with a long page, and whether the reader's own mark starts at 3 or at 4 | Rested 20, ordinary 40, tired 25, in a hurry or distracted 15 | Lack of time is the barrier parents name most (12.8). The shares are a guess. |
| How they read | How much talk there is beyond the text, and the pace | Straight through 45, points and names 25, does voices 20, asks questions and waits 10 | Untrained parents mostly read without drawing the child in (11.6). About three parents in four make sound effects (12.5). The shares are a guess. |
| Reading aloud | Whether a long sentence or an unusual word shows | Easily 70, carefully 20, in a second language 10 | Nothing that was checked |
| Pace | The reading time in the pack | 130 words a minute straight through, 120 with pointing or questions, 110 with voices | Measured: 105 to 135 words a minute on a full page (10.4). No published norm exists (10.1). |
| Listener's temperament | How much shows, and how soon attention goes | Easy 40, slow to warm up 15, intense 10, mixed 35. A mixed listener gets two traits. | The shares usually given for the Thomas and Chess study of temperament. Not checked against a source on 2026-11-28. |
| Listener, tonight | Stamina for the sitting | Fresh 20, ordinary 45, tired 25, overtired or wound up 10 | Most reading is at bedtime (12.3), when children are tired. The shares are a guess. |
| The book's subject | The starting interest | Loves it 25, no special feeling 45, would have picked another 20, wary of it 10 | At home the child usually chooses the book (6.4), so a book the adult chose is the harder case. The shares are a guess. |
| Books at home | Whether the listener knows how a book goes | Most days 50, a few times a week 35, seldom 15 | About half of children under five in the United States are read to five days a week or more (12.1, 12.2) |
| While being read to | Which events are likely | Two of: points and names, asks why, turns pages early, says nothing, joins in, counts things, hunts for one small thing, guesses what comes next | Each is described for some age (6.1 to 6.6). Which child does which is a guess. |
| When and where | The time they have, the light, the mood | Bedtime 55, daytime 30, in passing 15 | Nearly all parents who read aloud do it as a routine, and most routines are bedtime or a nap. Most also read on the spur of the moment. (12.3) |
| Around them | Interruptions | Nobody else 35, someone else in the room 50, one interruption half way 15 | Two parents in three say someone else is usually present (12.4) |
| Time they have | The `length` mark | Set by hand from when and where | About 10 minutes a book at home for children of two and three, from 1 to 24 (1.6) |

The listener's age is never drawn. It comes from the request, or from the age range the book gives itself.

## Kinds of reader

The procedure is the same for each. What changes is in the last three columns.

| Kind | The request sounds like | The pack | The persona | The marks |
|---|---|---|---|---|
| An adult and a child | "A parent reading to their child of four" | As it is | The card as `cast.py` prints it | As [attributes.md](attributes.md) defines them |
| An adult and a group | "A teacher reading to twenty children of five", "library story time" | As it is. The reader also looks at each stop's image small, as from the back row. | The listener is the group: its size, its age range, the time of day, and two or three children drawn with `cast.py --panel 3` who stand for the eager, the wriggly, and the quiet. Nobody can touch the page. The adult holds the book to one side and reads it sideways. | The listener's marks are for the group, with a note of how many were lost. `picture` also asks whether the page reads from the back. |
| A child reading alone | "A child of six reading it by herself" | As it is | One person. Add their school year and how they read: sounding out, or reading in phrases. The words they can read are fewer than the words they understand by ear. | `says` is whether they can read the words. `reader` is `na`. Each word they cannot read is an `unknown-word` event. |
| An adult choosing a book | "A grandparent in a bookshop", "someone scrolling a store page" | Front cover, back cover, and three or four stops the stage manager picks at random with a seed. For a store page, the front cover at thumbnail size first. | One person, with whom they are buying for and how long they will give it: a minute or two. | Only the stops opened are marked. `cover` and `keeps` carry the result. |
| A later reading | "The tenth night", "a child who knows it by heart" | As it is | Say which reading it is. The reader may open the whole pack first: by then they know the book. | `says` for words the reader knows. `turn` for wanting the next page with the surprise gone. `rereads` is the reading itself. |
| A reader with a difference | "A parent whose first language is not English", "a grandparent with poor eyesight", "a child who cannot sit" | As it is. For eyesight, the reader also looks at each stop's image small. | Put the difference on the card as what the person can and cannot do, not as a label | `legibility` and `stumble` events carry the result |

A book that is read a little at a time, such as a book of short lessons, is read in sittings. The persona decides how many units one sitting holds. The transcript marks where each sitting ends, and the clock starts again.

## Requests, and the card each one gives

| The request | Fixed by the request | Left to the draw |
|---|---|---|
| "Read it as a parent to a four-year-old" | A parent. The listener is four. A first reading. | Everything else |
| "Bedtime, tired dad, a three-year-old who will not sit still" | A father, tired, at bedtime. The listener is three and wriggly. | How he reads, the listener's interest in the book, books at home, what is around them |
| "My daughter: four, shy with new things, asks why about everything" | Marked "from the owner": four, slow to warm up, asks why | The reader, the sitting, tonight's state |
| "A kindergarten teacher at circle time" | A teacher, a group of about twenty children of five, daytime, 15 to 20 minutes for the session (14.5) | The three children who stand for the group |
| "How does it read aloud?" with no persona | Nothing. Take a parent and the middle of the book's own age range, and say so in the report. | Everything else |
