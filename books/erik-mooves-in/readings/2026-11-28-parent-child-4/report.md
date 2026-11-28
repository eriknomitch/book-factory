# A reading of Erik Mooves In: a parent and a tired child of four, at the kitchen table

Read: 2026-11-28. This is a prediction. An agent played the reader and the listener described below. Nobody has read the book to a child for this report. Its results are predicted problems, to be checked by a person, and the last sections say how.

Status: filed, waiting for the owner. Nothing in the book was changed. No real reading has been set against it.

The sitting itself is in [transcript.md](transcript.md). The persona is in [persona.md](persona.md). The marks are in [scores.csv](scores.csv), [events.csv](events.csv), and [book.csv](book.csv).

This is also the first run of the [read-aloud skill](../../../../.claude/skills/read-aloud/SKILL.md) from start to finish, made while the skill was written ([ADR 0033](../../../../docs/adrs/0033-a-simulated-reading-by-a-persona.md)). What the run showed about the skill is at the end.

## The short version

The story took 8 minutes 20 seconds of the ten the two of them had, about half of it reading and half of it talk. The child was tired and had asked for another book. The reading predicts that the cow wins such a child over by page 8 and holds them to the end, with one sag in the two quiet spreads of pages 24 to 27. It predicts that what the child takes away is a cow called Moomis who has wellies, and nothing about a new family. The adult takes away the rest.

The three predicted problems most worth acting on:

1. **The adult has to guess how to say four words, and learns the answers after the story is over** (pages 7, 12, 19, and 32). "Hiral", "dal", "rotli", and "bhai" are met cold. Page 32 gives three of them, and comes last. "Hiral" is not on it. The same page tells the adult that page 3 was the place to stop and talk, eight minutes after page 3 was read.
2. **"Where's the sock?"** (page 21). The line about a rotli shaped like a sock gets the smile it was written for, and then the child looks for the sock. Nothing on the page is shaped like one. The reading predicts "That's not a sock" at every later reading.
3. **The page the book turns on is taken for hide and seek** (pages 22 and 23). The child is pleased to find Erik's hair behind the cow and asks why he is hiding. The boy's face is not shown, the cow is smiling, and the words say he has no word for it. The adult likes reading the page and has to supply its meaning.

The three good moments most worth protecting:

1. **Page 8, the face round the corner.** "The cow! There's the cow," before the first line was finished. It is the strongest stop, and it works because the cover and the title page made the child wait for her.
2. **Page 29, four red boots.** The adult laughed out loud. Asked who has four feet, the child said "Moomis has got wellies", and asked for that page again on another day.
3. **Pages 17 and 27, the lines to do with the body.** The adult breathed with "in, and out, and in", and the child went still. The child said "clink, clink" back.

## Who read, and how

| | |
|---|---|
| The request | None for this book. The owner asked for the skill on 2026-11-28 and gave "parent reading to child age <AGE>" as the example. This trial takes that example with the age set to 4, the middle of the book's "Ages 3 to 5". |
| The reader | A parent. Ordinary tonight, with one eye on the clock. Stops to point at the pictures and name things. Reads aloud easily, at about 120 words a minute. Has not looked inside the book. |
| The listener | Four. Wriggly and talkative by temperament, and tired tonight. Wanted another book and said so. Read to a few times a week. Points at things and names them, and joins in with any line that comes twice. |
| The sitting | At the kitchen table, with ten minutes to fill before something else. Someone else is in the room and not always quiet. A first reading. |
| From the request, and from the draw | From the request: a parent, and a child of four. Everything else was drawn with `cast.py`, seed 2818263819, and kept as it fell. |
| The book as read | Commit `59a1cd8`. The build passed 259 checks with none failing. 19 stops: the front cover, 32 pages, the back cover. |
| Was the reader cold? | Nearly. It was a fresh agent given only the pack and the persona, and it opened nothing else. Two leaks, both reported by the reader: the repository's `AGENTS.md` had told it the page count and that the book waits on a Gujarati reader, and the pack's one script file showed it the words of later stops before their pictures. It saw no manuscript, picture brief, or alt text. |
| How many readings | One |
| Changed by the stage manager | Two things, and no mark. The child leaving at page 32 was logged at severity 4, because the reader's brief said to. It is now 1: the story was over and nothing was lost. The reading times of stops 17 and 18 were 50 and 38 seconds, for every word said aloud. They are now 25 and 20, which is what the transcript gives for a page read silently. |

## The sitting in numbers

| Section | Stops | Words | Reading aloud | Talk and looking | In all |
|---|---|---|---|---|---|
| cover | 2 | 80 | 0:27 | 0:52 | 1:19 |
| front | 1 | 5 | 0:07 | 0:08 | 0:15 |
| arrival | 3 | 59 | 0:42 | 0:58 | 1:40 |
| the cow | 2 | 27 | 0:28 | 0:28 | 0:56 |
| first day | 3 | 74 | 0:43 | 0:54 | 1:37 |
| settling | 2 | 54 | 0:30 | 0:31 | 1:01 |
| the afternoon | 2 | 53 | 0:29 | 0:33 | 1:02 |
| home | 3 | 79 | 0:44 | 0:46 | 1:30 |
| back | 1 | 100 | 0:25 | 0:05 | 0:30 |
| **All** | 19 | 531 | 4:35 | 5:15 | 9:50 |

The first sitting is stops 0 to 17: 8 minutes 20 seconds to the end of the story, and 8 minutes 50 with the adult's silent read of page 32. They had ten. The back cover was looked at on another day, for a minute. The cover row above adds the two covers together.

## The sitting, told

**The covers and the way in (stops 0 to 2).** "I wanted the digger one," before a word was read. Then a finger on the cow's nose. On the title page: "Her ears are on the floor." On page 3, a boy in a car and no cow: "Where's the cow?" The line about other houses went by in five seconds.

**Arrival (stops 3 and 4).** The adult stopped at "adopted" and explained it in their own words. The child asked "Is that his house?" and put a finger on the red boots: "Wellies." The adult guessed at how to say "Hiral", rattled off a run of hellos, and got a small laugh and one hello back.

**The cow (stops 5 and 6).** The child had found her before the adult finished the line. "She's hiding." Then "Moomis", said back, and to "as if every house had one": "We haven't got a cow." The adult laughed at that line alone.

**The first day (stops 7 to 9).** The adult stopped before "rotli" and wondered if it was a misprint. The child read Erik's face: "He doesn't like it." During the slow line on page 15 something clattered in the room and the child turned right round. At bedtime the child went still, with a finger on the sleeping cow.

**Settling (stops 10 and 11).** The weakest stop was the lesson in "ben" and "bhai": the child slid down the chair and swung a foot, and the adult guessed at a third word. Then "A sock?" and a smile, and then the hunt for the sock.

**The afternoon (stops 12 and 13).** "He's hiding! I can see his hair." The adult said he was a bit sad, and thought: this is the page the book is for, and my child thinks it is hide and seek. Through the still spread that follows, the child yawned and put their head down on one arm.

**Home (stops 14 to 16).** The head came up for "clink, clink" and for the wellies. The adult heard that "More dal, please" is the first thing Erik says, saw why he had carried his shoes all through the book, and said the last line over quietly. The child said "Where's her wellies?" and then "Now the digger one."

**Page 32 and after.** The child was off the chair before the heading was finished. The adult read the page to themselves, learned how the words are said, and turned back to page 3.

## Stop by stop

Each stop's number opens its preview.

| Stop | Pages | Part | Clock | Hold | Attention | Follows | Feels | Says | Picture | Turn | Reader | Mood | What happened |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | cover-front | cover | 0:19 | ▮▮▮▯▯ | 3 | 3 | 3 | 3 | 4 | 3 | 4 | grudging | "I wanted the digger one." Then: "Cow." |
| [1](../../previews/spread-01.jpg) | 1 | front | 0:34 | ▮▮▮▮▯ | 4 | 3 | 3 | 4 | 3 | 3 | 3 | looking | "Her ears are on the floor." |
| [2](../../previews/spread-02.jpg) | 2-3 | arrival | 1:03 | ▮▮▮▯▯ | 3 | 3 | 3 | 4 | 3 | 3 | 3 | asking for the cow | "Where's the cow?" |
| [3](../../previews/spread-03.jpg) | 4-5 | arrival | 1:42 | ▮▮▮▮▯ | 4 | 2 | 3 | 4 | 4 | 3 | 3 | looking, quiet | The reader explains "adopted". "Wellies." |
| [4](../../previews/spread-04.jpg) | 6-7 | arrival | 2:14 | ▮▮▮▮▯ | 4 | 4 | 4 | 2 | 4 | 3 | 4 | woken up a little | The reader guesses at "Hiral". One "hello" back. |
| [5](../../previews/spread-05.jpg) | 8-9 | the cow | 2:38 | ▮▮▮▮▮ | 5 | 4 | 4 | 4 | 4 | 4 | 4 | pleased, pointing | "The cow! There's the cow." |
| [6](../../previews/spread-06.jpg) | 10-11 | the cow | 3:10 | ▮▮▮▮▯ | 4 | 4 | 4 | 4 | 4 | 4 | 4 | pleased | "Moomis." "We haven't got a cow." |
| [7](../../previews/spread-07.jpg) | 12-13 | first day | 3:44 | ▮▮▮▮▯ | 4 | 3 | 3 | 2 | 4 | 3 | 3 | watching, quieter | The reader stops at "rotli". "He doesn't like it." |
| [8](../../previews/spread-08.jpg) | 14-15 | first day | 4:18 | ▮▮▮▯▯ | 3 | 3 | 3 | 4 | 4 | 3 | 3 | tired, looked away once | Turns round at a clatter. "Why?" about the shoes. |
| [9](../../previews/spread-09.jpg) | 16-17 | first day | 4:47 | ▮▮▮▮▯ | 4 | 4 | 3 | 4 | 4 | 3 | 4 | still, sleepy | Goes still. "Is she in his bedroom?" |
| [10](../../previews/spread-10.jpg) | 18-19 | settling | 5:12 | ▮▮▮▯▯ | 3 | 2 | 2 | 2 | 4 | 3 | 3 | flat, fidgety | Slides down the chair. The reader guesses at "bhai". |
| [11](../../previews/spread-11.jpg) | 20-21 | settling | 5:48 | ▮▮▮▮▯ | 4 | 3 | 3 | 3 | 2 | 3 | 3 | woke up for the sock, then puzzled | "A sock?" Then: "Where's the sock?" |
| [12](../../previews/spread-12.jpg) | 22-23 | the afternoon | 6:22 | ▮▮▮▮▯ | 4 | 2 | 3 | 5 | 4 | 4 | 4 | pleased to find him, not sad | "He's hiding! I can see his hair." |
| [13](../../previews/spread-13.jpg) | 24-25 | the afternoon | 6:50 | ▮▮▮▯▯ | 3 | 3 | 3 | 4 | 4 | 3 | 4 | sleepy, head on arm | A yawn, and a head on one arm |
| [14](../../previews/spread-14.jpg) | 26-27 | home | 7:18 | ▮▮▮▯▯ | 3 | 3 | 3 | 3 | 5 | 3 | 4 | sleepy, lifted for the clink | "Clink, clink." |
| [15](../../previews/spread-15.jpg) | 28-29 | home | 7:49 | ▮▮▮▮▯ | 4 | 4 | 4 | 4 | 4 | 3 | 5 | woken, smiling | "Moomis has got wellies." |
| [16](../../previews/spread-16.jpg) | 30-31 | home | 8:20 | ▮▮▮▮▯ | 4 | 4 | 3 | 4 | 4 | 2 | 4 | content, done | "Where's her wellies?" "Now the digger one." |
| [17](../../previews/spread-17.jpg) | 32 | back | 8:50 | ▮▯▯▯▯ | 1 | na | na | na | na | 2 | 2 | gone for the other book | The child is gone. The reader: "now they tell me." |
| 18 | cover-back | cover | 1:00 | ▮▮▮▮▯ | 4 | 3 | 4 | 4 | 3 | na | 3 | glad to see the cow | Another day: "Can I see the wellies?" |

## Predicted problems, ranked

Twenty-six, none above severity 2. Twelve are at 2 and fourteen at 1. Fifteen rest on the page, five on the listener's age, two on the persona's draw, and four on a guess.

I opened pages 4, 5, 10 to 17, 20 to 23, and 28 to 32, and both covers, and looked for each thing the reader said was there. Every one was there.

| # | Stop | Page | Who | Kind | Severity | Of ten sittings | Comes back | Rests on | What happened | Evidence | Checked on the page | Fix |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 11 | 21 | both | mismatch | 2 | most | yes | page | The child looks for the sock and asks where it is. The boy holds a torn, curved piece with a bite out of it, Pappa holds one much the same, and neither is plainly a sock or round as the moon. The reader guesses and points. | 'Pappa's came out round as the moon.' and 'Erik's came out shaped like a sock.' against the two torn pieces in their hands on page 21 | confirmed | picture: show the boy's bread whole and plainly sock-shaped, next to Pappa's whole round one |
| 2 | 4 | 7 | reader | stumble | 2 | most | no | page | The reader does not know how to say the sister's name, catches on it, guesses, and is unsure of it for the rest of the book. | 'Hiral said hello eleven times.' The name is the first word of the sentence | confirmed: page 32 gives no way to say it | words: tell the reader how to say 'Hiral' somewhere they will see it before they reach this page |
| 3 | 7 | 12 | reader | stumble | 2 | most | no | page | The reader stops before 'rotli', guesses 'ROT-lee', and wonders aloud whether it should be 'roti'. 'Dal' is guessed too. The word comes again on the facing page. | 'The dal was too spicy. / The warm rotli was not.' | confirmed | words: say how 'dal' and 'rotli' sound where the reader meets them first, or point to where the book explains them |
| 4 | 10 | 19 | reader | stumble | 2 | most | no | page | The reader stops at 'bhai', tries it two ways in their head, and settles on 'bye' without being sure. It is the third word in the book they have had to guess. | 'And bhai means brother. That's you.' | confirmed | words: say how 'bhai' sounds where it is first met, or tell the reader at the start that the words are explained at the back |
| 5 | 17 | 32 | reader | awkward | 2 | most | no | page | The reader finds out how to say 'dal', 'rotli', and 'bhai' after guessing all three aloud, two of them wrongly, and finds that 'Hiral' is not given at all. | 'Dal (say "dahl")', 'Rotli (say "ROHT-lee")', 'Bhai (say "bye")' on the last page | confirmed | order: put these words before the story, or a line at the front that says they are at the back; words: add how to say 'Hiral' |
| 6 | 17 | 32 | reader | awkward | 2 | most | no | page | The note to the grown-up names a line that was read eight minutes ago as the place to stop and talk, and takes it that the child has a story of their own to be told. The reader turns back to find the line. | 'That line is a place to stop, if you want one, and tell your child their own story.' | confirmed | order: put the note to the grown-up where it is read before page 3, such as on the name page |
| 7 | 3 | 4 | listener | unknown-word | 2 | most | no | age | 'Adopted' carries the whole reason the boy is here, and a child of four does not know it. The reader stops and explains it in their own words. | 'Then Mummy and Pappa adopted him,' with a picture of a closed door | the word is confirmed. The reaction cannot be checked on a page. | words: say what it means in the line itself, in words a child of four has, and keep 'adopted' beside them if it is wanted |
| 8 | 10 | 18 | listener | confusion | 2 | most | no | guess | The page's point is a lesson in two words of another language. The child hears a boy's name and 'bye', does not follow that one word can stand for another, and takes away only that the children are talking. The reader explains, and cannot say which language it is. | 'Ben. It means sister. That's me.' and 'And bhai means brother. That's you.' | cannot be checked on a page | words: let the page say whose words these are, such as 'a word in Gujarati', so the adult has something to tell the child |
| 9 | 12 | 23 | listener | hard-question | 2 | some | yes | age | Asks 'Why's he hiding?' The reader can only say that he is sad and misses something from before: the book says it has no word for it. | 'He did not have a word for it.' | cannot be checked on a page | none: leaving it open is the page's point, but so far the book has given the adult no help with the answer |
| 10 | 12 | 23 | listener | confusion | 2 | some | no | age | The child takes the hiding for a game and is pleased, on the page that means to be the sad one. No face of the boy is shown, and the cow is smiling out at the reader. | 'Erik missed something. / He did not have a word for it.' against a back view on page 22 and a smiling cow on page 23. Listeners by age: working out a feeling from events, when nobody says it, is among the hardest things | the picture is confirmed: a back view on page 22, and the cow smiles out of page 23. The reaction cannot be checked. | picture: give the cow a quiet face turned toward the boy, or let a little of the boy's face show |
| 11 | 8 | 15 | listener | drift | 2 | some | no | persona | A clatter in the room during the slow second line, and the child turns right round to look. They come back without being asked. | 'Moomis came along behind, / just as slowly as Erik.' | cannot be checked on a page | none: it is the room and not the page |
| 12 | 3 | 4 | reader | awkward | 2 | some | no | guess | The reader learns only here that this is an adoption story, has to find a way to explain it on the spot, and waits for a question about the boy's first mother. | 'adopted him' on the second page of the story; nothing on the front cover or the first pages names the subject | confirmed that only the back cover names the subject. The reaction cannot be checked. | order: tell the adult what the book is about before the story starts, where they will see it before reading aloud |
| 13 | 2 | 2 | reader | other-problem | 1 | most | yes | page | The first opening gives its left page to a line to write on. The reader says the words to nobody and makes a small joke of the empty line. | 'This book belongs to' above an empty rule, facing the first line of the story | confirmed | none: a name page is ordinary, and it stops costing anything once a name is written in |
| 14 | 17 | 32 | listener | drift | 1 | most | yes | page | The child gets down and goes for another book as the reader turns to a page of print with no picture. The story had ended one stop before and nothing of it was lost. | Page 32: a heading and four paragraphs, no picture | confirmed | none: this page is for the adult, and the story ends on page 31 |
| 15 | 7 | 12 | listener | unknown-word | 1 | most | no | page | The child does not know 'dal' or 'rotli'. The picture shows both foods and does not say which is which. The reader works it out from the steam and points. | A bowl of yellow soup on the plate and a steaming pile of flat breads in front of it | confirmed | none: the picture carries it once the adult points |
| 16 | 2 | 3 | listener | confusion | 1 | most | no | age | 'Before this house' and 'had lived' pass the child by: no house has been shown yet, and the sentence steps back in time. They take the page as a boy in a car. | 'Before this house, / Erik had lived in other houses.' Listeners by age: a step backward in time is the hard case below about five | the words are confirmed. The reaction cannot be checked. | words: tell it in forward order, such as 'Erik had lived in other houses. Now he was going to a new one.' |
| 17 | 8 | 15 | reader | awkward | 1 | some | yes | guess | The reader sees a small wooden shrine with a lamp on the wall, does not know what to call it, and leaves it out of the pointing. | The house-shaped wooden shelf with a lit lamp and orange flowers, left of the boy | confirmed: shown on page 15, and named nowhere, page 32 included | words: name it where the book explains its other words, so a reader who is asked has an answer |
| 18 | 9 | 16 | reader | stumble | 1 | some | no | page | The first line ends at 'a song', the reader's voice comes down as if the sentence were over, and it has to pick up again for 'he did not know'. | 'That night, Mummy sang a song / he did not know.' | confirmed | type: break the line after 'That night,' so that 'a song he did not know' is not split |
| 19 | 14 | 26 | reader | stumble | 1 | some | no | page | The first line stops at 'smelled', which sounds like the end of a sentence, and the reader has to pick up again. | 'At dinner, the house smelled / like warm rotli.' | confirmed | type: break after 'At dinner,' so that 'smelled like warm rotli' stays together |
| 20 | 15 | 29 | listener | other-problem | 1 | some | no | age | Without the adult's question the four boots are only wellies to the child. Neither page says whose they are or shows the cow near them. | 'four red boots' on page 29; the child said only 'Wellies' at page 5 and again here | confirmed that neither page shows the cow near the boots. The reaction cannot be checked. | none: it is a thing to find, and the adult's question finds it; a hoof or a tail at the edge of page 29 would do it for a child alone |
| 21 | 13 | 24 | listener | drift | 1 | some | no | persona | A yawn, and the child's head goes down on one arm on the table. They stay with the book. | A spread where nobody moves: 'She stayed a long time.' | cannot be checked on a page | none: the stillness is the page's point, and the child is tired |
| 22 | 0 | cover | reader | stumble | 1 | some | no | guess | Slows on the author's surname and guesses how to say it. | 'Erik Nomitch' under the title | cannot be checked on a page | none: an author's name is what it is, and many readers skip it |
| 23 | 6 | 10 | reader | continuity | 1 | few | yes | page | The same rug has broad stripes on the left page and thin ones on the right. Seen only on leaning in, and not by the child. | The striped rug under the cow on page 10 and under all three on page 11 | confirmed. Already listed in progress.md. | picture: paint the rug with one width of stripe on both pages |
| 24 | 7 | 13 | reader | mismatch | 1 | few | yes | page | The words say the cow got the first rotli. The pictures show one on the boy's plate on page 12, and on both plates and in the boy's hand on page 13 while Pappa hands the cow hers. | 'Moomis got the first rotli.' | confirmed | picture: keep the plates free of bread until the cow has hers, or show Pappa lifting the top one off the pile |
| 25 | 9 | 16 | reader | continuity | 1 | few | yes | page | Between the two pages the bed turns round, the rug changes from plain to patterned, and the bag moves from the foot of the bed to the head. | Page 16: pillow at the left, plain oval rug, bag at the foot. Page 17: pillow at the right, patterned round rug, bag by the pillow | confirmed. New: progress.md lists only the shoes. | picture: keep the bed, the rug, and the bag where they are from one page to the next |
| 26 | 16 | 30 | reader | continuity | 1 | few | yes | page | As on the first night, the bed turns round between the two pages and the rug changes. | Page 30: pillow and lamp at the right, plain round rug. Page 31: the boy's head at the left, patterned rug | confirmed. New. | picture: keep the bed and the rug the same on both pages, and the same as pages 16 and 17 |

### Taken out

Nothing. No prediction that rested on the page turned out not to be on the page.

## Good moments to protect

| Stop | Page | Who | Kind | What happened | Evidence | Rests on |
|---|---|---|---|---|---|---|
| 0 | cover | listener | point | Says 'Cow' and puts a finger on the cow's nose. | The cow's face, lower left of the cover | age |
| 0 | cover | reader | laugh | Smiles at the title and lows the 'Moo'. The child hears a moo, not a joke. | 'Mooves', with 'Moo' set in red | page |
| 1 | 1 | listener | point | Says 'Her ears are on the floor' and looks for the whole stop. | The cow lying flat, front on, with both ears spread on the floor | page |
| 2 | 3 | listener | question | Asks 'Where's the cow?' on the first page of the story. | The cover and the title page show the cow; page 3 shows a boy in a car | page |
| 3 | 4 | listener | question | Asks 'Is that his house?' at the closed door. | The boy seen from behind at the front door, bag in hand | age |
| 3 | 5 | listener | point | Puts a finger on the red boots and says 'Wellies'. The reader names every pair along the line. | Four red boots in the row of shoes on the step | page |
| 4 | 7 | listener | laugh | A small laugh when the reader rattles off a run of hellos after the line. | 'Hiral said hello eleven times.' beside the girl jumping with both arms up | guess |
| 4 | 7 | listener | join-in | Says one 'hello' back. | 'said hello eleven times' | persona |
| 5 | 8 | listener | surprise | Says 'The cow! There's the cow' before the reader has finished the first line. | Half of the cow's face at the edge of the wall, one ear hanging; the child asked for the cow at stop 2 | page |
| 5 | 8 | listener | point | Says 'She's hiding'. | The cow looking round the corner of the wall | page |
| 6 | 10 | listener | join-in | Says 'Moomis' back with a small smile. | 'It was Moomis.' under the whole cow | age |
| 6 | 11 | reader | laugh | Laughs at the dry line. The child takes it as said and answers 'We haven't got a cow.' | 'as if every house had one.' | page |
| 6 | 11 | listener | question | Says 'She's eating his bag', and the reader looks closer and says she is sniffing it. | The cow's muzzle at the handle of the blue bag, beside the boy's hand | page |
| 7 | 12 | listener | point | Says 'He doesn't like it' at the boy's face. | The boy's screwed-up face over his plate | age |
| 7 | 13 | listener | point | Says 'She's at the table'. | The cow's head at the edge of the dinner table, with Pappa holding a bread out to her | page |
| 7 | 12 | reader | other-good | The reader finds the bangles on the hand that passes the white bowl and says 'There's Mummy'. | A hand with green and gold bangles coming in from the left with a bowl | page |
| 8 | 15 | listener | question | Asks 'Why?' when the reader points out that the boy is still carrying his shoes. | The boy walking with his green shoes in his hand and his bag on his back | page |
| 9 | 17 | both | tender | The reader breathes with the line and the voice stays low. The child goes still, with a finger on the sleeping cow. | 'She breathed in, and out, and in.' over the cow curled on the rug by the bed | page |
| 9 | 17 | listener | question | Asks 'Is she in his bedroom?' | The cow asleep on the rug beside the boy's bed | age |
| 10 | 19 | listener | point | Says 'Her ears are up'. | The cow between the two children with both ears lifted and small movement lines beside them | page |
| 11 | 21 | listener | laugh | Sits up and smiles at 'sock', and says 'A sock?' | 'Erik's came out shaped like a sock.' | age |
| 11 | 21 | listener | point | Says 'She wants some' at the cow. | The cow's face at the bottom right, looking up at the bread | page |
| 12 | 23 | listener | point | Finds the boy: 'He's hiding! I can see his hair.' The reader shows the socks at the other end. | The tuft of yellow hair over the cow's back and two grey socks beyond her tail | page |
| 12 | 22 | reader | tender | The reader slows and drops their voice for the two lines on the left. | 'One afternoon, Erik missed something. / He did not have a word for it.' | page |
| 13 | 24 | listener | point | Says 'There's his hair' again, with less push. | The same tuft of hair behind the cow, above Mummy's head | page |
| 13 | 25 | reader | other-good | The reader sees that the boy has come out and is leaning on Mummy, which no line says, and shows the child. | Page 25: the boy sitting in front of the cow against Mummy's side | page |
| 13 | 25 | reader | tender | The reader remembers the clinking from the hall and says 'No clink, clink' under their breath. | 'Her bangles were quiet.' | page |
| 14 | 27 | listener | join-in | Lifts their head and says 'Clink, clink' after the reader. | 'Clink, clink, went Mummy's bangles.', which came first on page 6 | persona |
| 14 | 27 | listener | point | Says 'She's got bread in her mouth' with a finger on the cow. | The cow at the right end of the table, eyes shut, a whole bread in her mouth | page |
| 14 | 27 | reader | other-good | The reader hears that 'More dal, please' is the first thing the boy says in the book. | '"More dal, please," said Erik.' after 'Erik did not say anything.' on page 7 | page |
| 15 | 29 | reader | laugh | The reader laughs out loud on working out that the four red boots are the cow's. | 'and four red boots.' over four red boots at the end of the line of shoes, first seen on page 5 | page |
| 15 | 29 | listener | other-good | Asked who has four feet, the child waits, says 'Moomis', smiles, and lifts their head: 'Moomis has got wellies.' | Four red boots at the right of the line of shoes | age |
| 15 | 29 | reader | other-good | The reader sees why the boy has carried his shoes through the whole book, and says so: 'He knew where they go.' | 'He put them in the line,' with two hands setting green shoes between the yellow pair and the red boots | page |
| 16 | 31 | listener | question | Looks at the cow's hooves and asks 'Where's her wellies?' | The cow asleep on the rug with bare hooves, one stop after the four red boots | age |
| 16 | 31 | reader | tender | The reader hears the sister's line come back in the boy's mouth, says it softly, and stops after it. | '"Our cow," he said.' after '"She's our cow," said Hiral' on page 11 | page |
| 16 | 30 | listener | point | Says 'He's singing'. | The boy sitting up in bed with his mouth open, facing Mummy | page |
| 17 | 32 | reader | other-good | The reader learns why the cow gets the first rotli, and what language the words are, and says 'Oh' to both. | 'In many Hindu homes the first one is kept for a cow.' and 'many Gujarati children' | page |
| 18 | cover | listener | point | Puts a finger on the cow and says 'Moomis! She's hiding', a day or more after the reading. | The cow's face looking round a wall, lower left of the back cover | age |
| 18 | cover | listener | again | Asks 'Can I see the wellies?' and the reader turns to page 29 and holds it open. | Four red boots in the row of shoes on the back cover | guess |
| 18 | cover | both | other-good | The reader reads out that Erik is four, and the child says 'I'm four'. The story itself never gives his age. | 'Erik is four.' on the back cover | page |

Good moments: 40. 13 point, 7 other-good, 6 question, 5 laugh, 4 tender, 3 join-in, 1 surprise, 1 again.

Two proposed changes could put one of these at risk. A new picture for page 23 must keep the tuft of hair and the socks, which the child found with delight. A new picture for page 21 must keep the cow looking up from the corner.

## The marks

| Mark | Mean | Lowest | Stops at 2 or under |
|---|---|---|---|
| attention | 3.6 | 1 | 17 |
| follows | 3.2 | 2 | 3, 10, 12 |
| feels | 3.2 | 2 | 10 |
| says | 3.6 | 2 | 4, 7, 10 |
| picture | 3.8 | 2 | 11 |
| turn | 3.1 | 2 | 16, 17 |
| reader | 3.5 | 2 | 17 |

The page as the two of them use it does better than the listener does: `picture` is the highest mean and `turn` the lowest. Nothing pulls hard from one page to the next. The story moves by days, not by questions.

By part of the book. The reader named the parts.

| Section | Stops | Attention | Follows | Feels | Says | Picture | Turn | Reader |
|---|---|---|---|---|---|---|---|---|
| cover | 2 | 3.5 | 3.0 | 3.5 | 3.5 | 3.5 | 3.0 | 3.5 |
| front | 1 | 4.0 | 3.0 | 3.0 | 4.0 | 3.0 | 3.0 | 3.0 |
| arrival | 3 | 3.7 | 3.0 | 3.3 | 3.3 | 3.7 | 3.0 | 3.3 |
| the cow | 2 | 4.5 | 4.0 | 4.0 | 4.0 | 4.0 | 4.0 | 4.0 |
| first day | 3 | 3.7 | 3.3 | 3.0 | 3.3 | 4.0 | 3.0 | 3.3 |
| settling | 2 | 3.5 | 2.5 | 2.5 | 2.5 | 3.0 | 3.0 | 3.0 |
| the afternoon | 2 | 3.5 | 2.5 | 3.0 | 4.5 | 4.0 | 3.5 | 4.0 |
| home | 3 | 3.7 | 3.7 | 3.3 | 3.7 | 4.3 | 2.7 | 4.3 |
| back | 1 | 1.0 | - | - | - | - | 2.0 | 2.0 |

The cow's two stops are the only part where every mark is 4 or over. "Settling" has the lowest marks for `feels` and `says`, and both of its stops carry a predicted problem.

Every stop with a mark of 2 or under:

| Stop | Pages | Marks at 2 or under | What was seen |
|---|---|---|---|
| 3 | 4-5 | follows 2 | follows 2: the reader had to say what 'adopted' means, from outside the book. The child asked only 'Is that his house?' |
| 4 | 6-7 | says 2 | says 2: the reader does not know how to say 'Hiral' and guesses. |
| 7 | 12-13 | says 2 | says 2: the reader does not know how to say 'rotli', stops before it, and wonders if it is a misprint for 'roti'. 'Dal' is a guess as well. |
| 10 | 18-19 | follows 2, feels 2, says 2 | follows 2: silent, and marked from age: the lesson in two words passed the child by and the reader explained it. feels 2: slid down in the chair, swung a foot. says 2: the reader does not know how to say 'bhai'. |
| 11 | 20-21 | picture 2 | picture 2: the child asked 'Where's the sock?' and nothing on page 21 is sock-shaped; the boy's piece and Pappa's look alike. |
| 12 | 22-23 | follows 2 | follows 2: took the hiding for a game and asked why; the reader had to say he was sad. says 5: every line ended on a breath and the reader's voice dropped without thinking. |
| 16 | 30-31 | turn 2 | turn 2: the story is over. The reader says 'The end' and the child asks for the other book. |
| 17 | 32 | attention 1, turn 2, reader 2 | attention 1: got down from the chair at a page with no picture, with the story over. reader 2: 'now they tell me' - how to say the words, and where to stop, came after the story. turn 2: the reader turns on alone. Not read aloud, so says, follows, and feels do not apply. |

A sag: attention is 3 or under for 2 stops in a row, stops 13 to 14 (pages 24 to 27).

People remember a sitting mostly by its strongest moment and by how it ended.

| | Stop | Pages | Feels | Listener's three marks, mean | Mood |
|---|---|---|---|---|---|
| The peak | 5 | 8-9 | 4 | 4.3 | pleased, pointing |
| The last stop of the body | 16 | 30-31 | 3 | 3.7 | content, done |
| All of the body | | | 3.2 | 3.4 | |

The peak is early, at page 8. The ending is a 4 for the adult and a 3 for the child, who left content and unmoved.

The whole book:

| Mark | | Value | What it rests on |
|---|---|---|---|
| cover | ▮▮▮▯▯ | 3 | The parent chose it and smiled at 'Mooves'; the child said 'I wanted the digger one' and then put a finger on the cow. The cover promises a boy and a cow and a joke. The cow does not come until page 8, and the child asked 'Where's the cow?' on page 3. The front cover does not say the book is about adoption: the back does, and this reader had not turned it over. |
| opening | ▮▮▮▯▯ | 3 | By the end of the second stop of the story (pages 4 and 5) the child was listening on: 'Is that his house?' and 'Wellies'. No question about what happens next. The first thing asked for was the cow, not the boy. The reader had to explain 'adopted' in their own words. |
| length | ▮▮▮▯▯ | 3 | The story ended at 8:20 of the ten minutes they had, with 230 seconds of reading and 270 of talk. It fits. The child's head was down on one arm from stop 13 and came up for the clink and the wellies. Neither wanted more at the end: the child asked for the other book. |
| ending | ▮▮▮▮▯ | 4 | Pages 28 to 31 close what was opened: the shoes go in the line, the song is known, and 'Our cow' answers the sister's line on page 11. The reader laughed aloud at the four red boots and said the last line over softly. The child left content and unmoved: 'Where's her wellies?' and 'Now the digger one.' Not a 5: the quiet at the end was the reader's alone. |
| again | ▮▮▮▯▯ | 3 | One of them. The reader would say yes without a sigh: eight minutes, three lines they like saying, and they know the words now. The child would not ask for the book unprompted. On another day, seeing the back cover, they asked for one page: 'Can I see the wellies?' Rests on a guess. |
| rereads | ▮▮▮▮▯ | 4 | Predicted, not seen. More to join in with than at the first reading: the hellos, the four rooms, the breathing, 'clink, clink', 'our cow'. More to find: the milk on the boy's lip, the lamp on the wall, the bangled hand, the shoes carried from page 7 to page 29. The reader says the words rightly from the second reading. Against it: 'That's not a sock' at every reading, pages 18 and 19 stay flat, and the lamp is asked about with no name to give. |
| talk | ▮▮▮▯▯ | 3 | Remarks at the time: 'We haven't got a cow', 'Why's he hiding?', 'Moomis has got wellies'. The next day the child remembers the cow, her wellies, and the hiding, and nothing about a new family. The talk the last page hopes for, about where a child lived before, did not happen: its line went by in five seconds, and this child had asked for the cow. |
| keeps | ▮▮▮▯▯ | 3 | Kept on the shelf, front cover out. The parent would tell another adult it is 'a sweet one' and to read the last page first. They would think of it as a present for a family that is adopting, and would not bring it up unasked. |

## The fifth reading, and the next day

All of this is a prediction about a prediction. None of it can be checked on a page.

- **What grows.** More to join in with: the hellos, the four rooms shouted, the breathing, "clink, clink", "our cow". More to find: the milk on Erik's lip, the lamp on the wall, the hand with the bangles. The adult says the words rightly from the second reading.
- **What does not wear out.** "The cow!" on page 8, and "Moomis's wellies!" on page 29.
- **What wears.** "That's not a sock," at every reading. Pages 18 and 19 stay flat. The child asks "What's that?" about the shrine every time, and the adult still has no name for it.
- **What changes.** "He's hiding" becomes "He's hiding 'cause he's sad," said as a fact, because that is what they were told. Around the third reading the question comes: "Why did he have other houses?"
- **The next day.** The child: "There's a cow called Moomis. She's got wellies. And the boy hided behind her." The adult, to another adult: "It's a sweet one. A little boy is adopted into an Indian family who keep a cow in the house. Mine only wanted the cow. Read the last page before you start: it tells you how to say the words."

## What the makers meant, and what arrived

What was meant is taken from the [manuscript](../../manuscript.md): its page plan, its table of what the pictures tell and the words do not, its table of things that come back changed, and the owner's brief in the book's [README](../../README.md).

| Where | What was meant | What happened in the reading | |
|---|---|---|---|
| Cover | The pun in the title | The adult lowed the "Moo" and smiled. The child heard a moo. | partly |
| Page 3 | One gentle line about before. Page 32 calls it the place to stop and tell a child their own story. | Five seconds, with the child asking for the cow. The adult learned what the line was for on page 32. | missed |
| Page 4 | The word "adopted" once, plainly | The adult stopped and explained it. The child let it go by. | partly |
| Page 5 | Four red boots in the line, before any cow is seen. The words say nothing. | The child pointed: "Wellies." The adult counted four and wondered who wears four. | arrived |
| Page 7 | Erik takes his shoes off and keeps hold of them | The child did not see it. The adult saw it, and said so at page 15. | partly |
| Pages 8 to 10 | The page turn is the joke: "a very large face." Turn. "It was Moomis." | The child knew the cow from the cover and shouted before the line was read. The strongest stop, as a cow found, not as a cow revealed. | partly |
| Page 11 | "as if every house had one": nobody is surprised | The adult laughed, alone. The child answered the plain statement. | partly |
| Page 12 | Mummy slides the yogurt toward him without a word | The adult found the hand with the bangles and said "There's Mummy." Neither knew what was in the bowl. | partly |
| Page 13 | The first rotli goes to the cow, a custom in many Hindu homes | Read as a joke. The adult learned the reason on page 32: "Oh." The picture shows bread on the plates already. | partly |
| Page 15 | Erik looks at a home shrine as he passes. It is not named. | The child did not look. The adult did not know what to call it and left it out. | missed |
| Page 16 | The bag zipped by the bed with the shoes on top, ready to go | The adult saw the shoes on the bag and drew nothing from it. | partly |
| Pages 17 and 31 | "Moomis lay down beside his bed" comes twice | The adult knew the line when it came back | arrived |
| Page 17 | "She breathed in, and out, and in." | The adult breathed with it. The child went still. | arrived |
| Pages 18 and 19 | Two Gujarati words, and "Moomis already knew both words" | The weakest stop. The adult guessed at "bhai". The child fidgeted and took away that the children were talking. | missed |
| Pages 20 and 21 | Round as the moon, and shaped like a sock | "A sock?" got its smile. The picture shows neither shape. | partly |
| Pages 22 and 23 | Erik misses something he has no word for, and hides | The child took it for a game and was pleased. The adult felt it, and read it well. | misread |
| Pages 24 and 25 | Mummy sits and says nothing. Her bangles are quiet. The light turns gold. Erik comes round. | The adult said "No clink, clink" and saw that Erik had come out. Nobody saw the light change. The child's head was on one arm. | partly |
| Pages 26 and 27 | He knows the smell now. His first words. The bangles answer. | The adult heard that these were his first words. The child said "clink, clink". | arrived |
| Page 28 | Through the bedroom door, the bag lies open and empty | Neither of them saw it | missed |
| Page 29 | The shoes go in the line, and the words name the four red boots at last | The adult laughed aloud and saw what the shoes had been for. The child needed one question, and then had the best joke in the book. | arrived |
| Pages 30 and 31 | He knows the song. "Our cow" answers page 11. No bag on the floor. | The adult heard the echo and said the line over. The child: "He's singing." Nobody saw that the bag was gone. | partly |
| Pages 7 to 27 | Erik does not speak until page 27 | The adult noticed it at page 27 | arrived |
| Page 32 | How to say the words, and a note for the adult | Read alone, after the story: "now they tell me." | partly |

Six arrived, twelve partly, four were missed, and one was misread. Almost everything that arrived, arrived for the adult. The reading predicts a book whose pictures and echoes work on the grown-up, and whose cow works on the child.

What worked and was not planned:

- "Where's the cow?" on page 3. The cover makes the child wait for her, and that wait is what pays off on page 8.
- "Her ears are on the floor," on the title page.
- The adult's run of hellos on page 7. The line cannot be shown in a picture, and it handed the adult something to perform.
- "Where's her wellies?" on page 31, one stop after the boots.
- "I'm four," when the adult read "Erik is four" off the back cover. The story never gives his age.

## What the sound check adds

- The two lines the reader tripped on, "sang a song / he did not know" and "the house smelled / like warm rotli", are not on the sound check's list. It looks for a line that ends on a small word, and "song" and "smelled" are not small words. The reader found what the script could not.
- The sound check lists seven places where an s meets an s, such as "Hiral's shoes" and "shoes stood". The reader read all seven straight through. Saying them, I agree: none is a stumble.
- It lists "eleven" on page 7 as a count the picture has to agree with. No picture can show eleven hellos, and no child of four can check it. The reader made the hellos aloud, which settled it.
- It lists "first" on page 13 and "four" and "red" on page 29. Page 29 agrees with its line. Page 13 does not, which is problem 24.

## What to change

Proposals. Nothing in the book was changed by this reading.

| # | Change | Kind | Answers problem | Puts at risk | Artwork cost |
|---|---|---|---|---|---|
| 1 | Tell the adult before the story that page 32 explains the words and has a note for them. One line of small print on page 2 would do it: the page is nearly empty. | words | 3, 4, 5, 6, 12 | Nothing | None |
| 2 | Add how to say "Hiral" to page 32 | words | 2 | Nothing. The pronunciation must come from the Gujarati reader the book already waits for. | None |
| 3 | Break the first sentence of page 16 after "That night," and of page 26 after "At dinner,". Each page still has three lines. | type | 18, 19 | Nothing | None |
| 4 | Paint page 21 again: Erik's rotli whole and plainly bent like a sock, beside Pappa's whole round one | picture | 1 | The cow looking up from the corner, which the child pointed at | About US$0.17, the price [progress.md](../../progress.md) gives for one picture |
| 5 | Leave the bed that turns round on pages 16 and 17 and on pages 30 and 31, and the bread on the plates on pages 12 and 13. They were added to the known faults in [progress.md](../../progress.md) when this report was filed. | none | 24, 25, 26 | Nothing | None, unless the owner wants them painted again: up to four pictures |

Questions for the owner. Each touches something the owner's brief settled, so none is proposed as a change.

1. **Page 23.** The brief says the feelings are shown and nobody tells Erik how to feel. The reading predicts that a child of four reads this page as a game unless the adult says he is sad. Is that the intended division of work between the book and the adult? If not, the smallest change is a cow whose face is turned to the boy and is not smiling.
2. **Page 4.** The brief allows "adopted" once, plainly. The reading predicts that the adult explains it in their own words and the child lets it pass. Is the adult's explanation the plan?
3. **Page 3.** The brief asks for one gentle line. The reading predicts that it passes in five seconds, and that "Before this house" steps backward in time, which is hard under five. A forward version would be "Erik had lived in other houses. Now he was coming to a new one." Is the line to stay as it is?
4. **Pages 18 and 19.** The brief says the home is not explained to the reader. The reading predicts that the adult cannot say whose words "ben" and "bhai" are until page 32. Proposal 1 may be enough.
5. **Page 15.** The shrine is shown and named nowhere. The reading predicts a child who asks "What's that?" at every later reading. Should page 32 name it?

## What to watch for in a real reading

Each line is a prediction that a person can check in a minute, with the book and a child. The guesses come first: a real reading settles those.

| # | Page | Watch for | The reading predicts | Rests on |
|---|---|---|---|---|
| 1 | 18, 19 | What the child does while "ben" and "bhai" are read | Fidgets, says nothing about the words | guess |
| 2 | 4 | Whether the child asks what "adopted" means, or asks about Erik's first family | Neither, at a first reading. A question about other houses at about the third. | guess |
| 3 | 15 | Whether the child or the adult points at the shrine | Not at a first reading. "What's that?" later. | guess |
| 4 | 22, 23 | What the child says when Erik is behind the cow | "He's hiding!", pleased. Then "Why's he hiding?" | age |
| 5 | 21 | What the child does after "shaped like a sock" | Smiles, then looks for the sock and asks where it is | page |
| 6 | 7, 12, 19 | Whether the adult hesitates at "Hiral", "dal", "rotli", "bhai" | A stop or a guess at each, at a first reading | page |
| 7 | 32 | What the adult says on reaching the last page | Some form of "now they tell me", and a look back at page 3 | page |
| 8 | 8 | When the child spots the cow | Before the first line is finished | page |
| 9 | 29 | Whether the child works out whose boots they are | Only when asked who has four feet | age |
| 10 | 11 | What the child says to "as if every house had one" | Takes it as said. The adult laughs alone. | age |
| 11 | 16, 26 | Whether the adult's voice drops at the end of the first line | A small catch at "a song" and at "smelled" | page |
| 12 | 24 to 27 | Where a tired child's attention goes | Sags through the two still spreads, and comes back for "clink, clink" | persona |
| 13 | 3 | What the child says on the first page of the story | "Where's the cow?" | page |
| 14 | 17 | What the child does during "in, and out, and in" | Goes still. Breathes along by the fifth reading. | guess |
| 15 | After | What the child says the book is about, the next day | The cow and her wellies, and nothing about a new family | guess |
| 16 | After | Whether the child asks for the book again | Not unprompted. Asks for the wellies page on seeing the cover. | guess |

## How much this reading can tell

- **It predicts. It does not observe.** No child heard this book. Every line above about the child is what an agent expects of a tired child of four.
- **One reader.** A single evaluator finds about a third of what is there, by the figure in the [research note](../../../../docs/research/2026-11-28-simulated-readers.md) (3a). A panel of three would find more. None was run.
- **The child's side is the weakest.** Six of the twelve problems at severity 2 rest on the page, and every one of those involves the adult. The five that are the child's alone rest on the listener's age, on the draw, or on a guess.
- **The marks are not all high.** 62 of the 128 marks given are a 4 or a 5. The reader's own note says `attention` is the mark most likely to be too kind: it is 4 or over at twelve of nineteen stops, for a tired child who wanted another book.
- **The draw was unkind, and the book did well against it.** A tired child at a kitchen table with noise in the room is a harder case than a rested child in bed. A reading at bedtime might find the still spreads of pages 24 to 27 doing exactly what they should.
- **This parent knew nothing of the book.** A parent who had read the back cover first, or who knew Gujarati, would not have met the first problem at all. A family that is adopting would stop at page 3.
- **The reader was nearly cold, not cold.** See "Who read, and how". Neither leak told it what any page was meant to do.
- **No Gujarati speaker has checked anything here.** The reader's guesses at how the words sound are a parent's guesses, and are not evidence about the words.

## Not verified

- Every prediction about the child. None can be checked on a page.
- The four problems that rest on a guess: 8, 12, 17, and 22.
- Everything under "The fifth reading, and the next day".
- Pages 2, 3, 6 to 9, 18, 19, and 24 to 27 were not opened by me. The predictions that rest on those pages, such as the line to write on at page 2 and the name at page 7, were checked against the book's source files and not against the built page.
- Whether a line of small print fits on page 2 beside the owner's lines was not measured.
- The price of a picture is the figure in `progress.md` on 2026-11-24, not a new quote.

## What the run showed about the skill

This was the first reading made with the skill by an agent that did not write it. Four things were changed in the skill because of it, on the same day:

| What happened | What was changed |
|---|---|
| The pack held one file with the words of every stop, so the reader saw later words before later pictures | `reading_pack.py` now writes each stop's words to a file of its own, and the brief says not to open the next one early |
| The reader had been told to stop if it knew how the book was made, and had `AGENTS.md` in front of it | The brief now says that this is expected, and asks the reader to report what it knew |
| The brief made a child leaving at any point a severity 4, and the child left after the story was over | The brief now keeps severity 4 for a sitting that ends before the story does |
| The reader renamed the body's sections, and `tally.py` then took the back cover for the last stop of the body | `tally.py` now takes the body to be every stop that is not cover, front, or back |

The reader also found one thing the makers had already listed as a known fault, without having seen the list: the rug's stripes. And it found one they had not listed: the bed turns round between the two pages of both night spreads.
