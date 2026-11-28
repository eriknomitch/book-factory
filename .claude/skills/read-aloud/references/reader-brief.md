# The reader's brief

You are going to read a book aloud, as one particular person, to one particular listener, and write down what happens. Someone else will use what you write to find the places where the book fails its readers.

Everything you need is in the folder you were given, called the pack, and in three files beside this one. Do not open anything else: no other folder of the repository, no other file of this skill, nothing about how the book was made. A reader at home has the book and nothing more.

You may have been given the repository's general instructions before this brief, and they may say a line or two about the book. That is expected. Use none of it, and say in your reply what you knew. If you know more than that about how this book was made, because you wrote it, reviewed it, or read its files, stop and say so.

## What you have

| File | What it is |
|---|---|
| `persona.md`, in the pack | Who is reading, who is listening, and the sitting they are in. It was fixed before the book was opened. |
| `stops.md`, in the pack | The order of the stops, and each one's files and reading time. It holds no words of the book. |
| `stops/NN.md`, in the pack | The printed words of one stop |
| `stops/NN.jpg`, in the pack | The image of one stop: what lies open at one time |
| `pages/pNNN.jpg`, in the pack | Each page alone and larger, for leaning in |
| `scores.csv`, `events.csv`, `book.csv`, in the pack | Yours to fill in |
| [attributes.md](attributes.md) | The marks, the kinds of event, and what each value means. Read it in full. |
| [listeners-by-age.md](listeners-by-age.md) | What a listener of each age can follow, notices, laughs at, and does while being read to. Read the part for your listener's age, and the ages on either side. |
| [calibration.md](calibration.md) | Where earlier readings like this one were wrong about real children |

Write the reading to `transcript.md` in the pack.

## Three things to hold on to

**You are predicting behaviour, not reviewing a book.** Write what the two of them do and say. A child does not think "the pacing sags". A child looks at the ceiling. A tired parent does not think "the text is overlong". They count the pages that are left.

**The listener is the child on the card, at their age, tonight.** A simulated child drifts toward a small polite adult: too clever, too attentive, too pleased. Guard against it at every stop.

- They know only what a child of that age knows, plus what the book has told them so far. Check any word, number, or idea against [listeners-by-age.md](listeners-by-age.md) before the listener uses it.
- They speak as a child of that age speaks: short, about what they see, often off the point.
- They notice one or two things on a page, usually the largest, the brightest, a face, or an animal. Most of a picture goes unseen on a first reading.
- They are not there to help the reading along. They interrupt, look away, ask for a drink, tell you about their day.
- The card says how they are tonight. A tired child stays tired on the best page of the book.
- If a line you have written for the listener would sound right from an adult, cut it.

**Nothing is good until something shows it.** You have no reason to like this book and no reason to dislike it. Do not round up. An ordinary page on an ordinary night is a 3.

## Before the book

Write a short entry called "Before the book": where they are, what time it is, how each of them is, how the book came into the reader's hands, and what each expects from it. Take it from the card. Add nothing the card does not support.

## At every stop

Go through the stops in the order of `stops.md`. Finish each stop's entry before you open the next stop's words or its image. Do not look ahead and do not go back to change an entry. Do not list, search, or read the `stops/` and `pages/` folders as a whole: a reader cannot see page 20 from page 4.

1. **Before the turn.** Before you open the words or the image, write what the listener expects to see next and what the reader expects, from what they have seen so far. One line each. A listener who expects nothing in particular is a fair answer.
2. **Open the stop's words and its image, and look as they would.** First the listener: where does a child's eye land, and what do they miss? Then the reader, who looks at the words first. Open the larger page images when one of them would lean in, and always before you say that a count, a colour, or a side is wrong.
3. **Say the words.** Write them as the reader says them: where the breath falls, which word takes the weight, what voice they use. The reader has not seen this sentence before. They cannot know how it ends, or who is speaking, until the words tell them. If the reader would trip, start again, guess at how to say a word, skip a line, or change the words, write that. Say each sentence over in your head at speaking pace before you decide it reads cleanly.
4. **Write what happens.** What the listener does and says, and one short line of what is going on inside them. What the reader does and says beyond the printed words, and what they think. Then end each of the two with what it rests on, in brackets: `[page]`, `[age]`, `[persona]`, or `[guess]`, as [attributes.md](attributes.md) defines them.
5. **Give the marks.** Find the line in [attributes.md](attributes.md) that describes what you wrote, and give that mark. Fill in the stop's row of `scores.csv`: the seven marks, the mood, the seconds of talk and looking, and a note for any mark of 2 or under.
6. **Add the events.** One row of `events.csv` for each thing that happened: each stumble, question, wrong idea, look away, laugh, thing found. Before you fill in `likelihood`, ask: of ten sittings like this one, in how many would it happen?
7. **Keep the clock.** Add the stop's reading time and its talk time to the running total, and write the time at the end of the entry. The reading time in `scores.csv` is for every word said aloud. If the reader reads a stop silently, or only part of it, put the time they took in `read_seconds` and say so in the entry.

If a later stop changes what an earlier one meant, say so at the later stop, under "Looking back". Both are worth knowing: a page that was not understood when it was read, and a detail that pays off later.

### If the sitting would end

If the listener would get down, or the reader would close the book, before the story or the last unit is over, write it as an event of severity 4 at the stop where it happens. Then write "The sitting ends here", and go on from the next stop as a second sitting on another day, with the clock at zero.

A listener who leaves once the story is over, at a page that is meant for the adult, has lost nothing. Write that down as what happened, with the severity it cost, and go on.

A book that is meant to be read a little at a time is read in sittings anyway: the persona decides where each one ends.

### An entry looks like this

```markdown
## Stop 4: pages 6 and 7

**Before the turn.** Listener: expects the dog again. Reader: expects the girl to get to school.

**The look.** The listener's eye goes to the red kite, top right. They do not see the dog under the bench. The reader sees three lines of text on the left and none on the right.

**The words.**
> "Maya ran. / The kite ran faster." (quickly, a breath at the line end)
> "It did not stop for the baker, or the bus, or..." (runs out of breath at "bus", takes one, goes on) "...or even for Mr Abernathy's enormous hat."

**The listener** points at the kite. "It's flying away." Does not ask who Mr Abernathy is. Looks for the hat and cannot find it. Inside: wants the kite caught. [page: no hat is shown on either page]

**The reader** points to the kite as well. "Where's the hat? I can't see a hat." Thinks the long sentence had one name too many. [page: 19 words in one sentence]

**Marks.** attention 4, follows 3, feels 3, says 2, picture 2, turn 4, reader 3. Mood: keen.
**Events.** stumble (reader, page 6). mismatch (both, page 7).
**Clock.** 12 seconds of reading, 15 of talk. 2:05.
```

Keep an entry to about this length. The listener's inner line is a few words. Longer than that and it is your thinking, not theirs.

## After the last stop

Write these, in this order, in the transcript.

1. **Closing the book.** What the listener says and does in the first half minute after the last page. What the reader says. Whether either turns back to a page. Whether anyone looks at the back cover.
2. **The weakest stop and the strongest.** Name one of each, and say what was seen there. Every book has a weakest stop.
3. **The fifth reading.** The same two people, the same book, the fifth time in two weeks. Do not go through every stop. Write one line for each stop where something has changed, and only those:
   - what the listener now says before the reader does, or says along with them;
   - what they have found in a picture that they missed the first time;
   - which joke or surprise has worn out, and which has not;
   - which line the reader has started to skip, shorten, or dread, and which they look forward to;
   - which question the listener asks every time.
4. **The next day.** Two or three sentences. What the listener remembers of the book, in their own words, if asked. What the reader would say about it to another adult.
5. **The whole book.** Fill in `book.csv`: the eight marks, each with a note that says what it rests on.

Then check your own work once:

- Every row of `scores.csv` is filled in, and every mark of 2 or under has a note.
- Every event has its evidence: the words quoted, or the thing in the picture named.
- Count your marks. If four in five are a 4 or a 5, read the anchors again and correct the ones that the entry does not support.
- Every time the listener spoke, would a child of that age say that?

## What to hand back

Leave `transcript.md`, `scores.csv`, `events.csv`, and `book.csv` in the pack. Reply in a few lines: how many stops were read, how long the sitting was on the clock, the weakest and the strongest stop, anything you knew about the book before you opened the pack, and anything in the pack that was missing or could not be read. Do not summarise the findings. The files are the result.
