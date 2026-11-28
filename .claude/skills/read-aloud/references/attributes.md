# What a reading records

A reading records three things: seven marks at every stop, an event for each thing that happens, and eight marks for the whole book. The reader fills in `scores.csv`, `events.csv`, and `book.csv`. `tally.py` checks them and prints the tables.

Read this file in full before the first stop.

## Contents

- [The rule for every mark](#the-rule-for-every-mark)
- [The seven marks at a stop](#the-seven-marks-at-a-stop)
- [Mood, talk, and the note](#mood-talk-and-the-note)
- [Events](#events)
- [The eight marks for the whole book](#the-eight-marks-for-the-whole-book)
- [Other kinds of reader](#other-kinds-of-reader)

## The rule for every mark

Write what happened first. Then find the line below that describes it, and give that mark.

A mark is not an opinion of the page. It is a label for a behaviour that is written in the transcript. If the transcript does not say what the listener did, there is nothing to mark, and the entry is not finished.

- 3 is an ordinary page on an ordinary night. Most stops of most books are a 3 or a 4.
- 5 is rare. It needs a behaviour that nobody in the room could miss.
- 2 and 1 need a note in `scores.csv` that says what was seen, and nearly always an event.
- `na` is for a mark that cannot apply: `says` at a stop with no words, `picture` at a stop with no picture, `turn` at the last stop.
- Give each mark by itself. A stop can hold the listener completely and still be a stumble for the reader.

## The seven marks at a stop

Three are the listener's, three are about the page as the two of them use it, and one is the reader's own.

### attention: is the listener with the book?

| Mark | What was seen |
|---|---|
| 5 | Leans in, touches or points at the page, goes still and wide-eyed, or protests when the page starts to turn |
| 4 | Eyes on the page for the whole stop, with a reaction or two |
| 3 | With the book, and passive or briefly away: a glance at the room, a fidget. Comes back without being asked. |
| 2 | Away for a good part of the stop: looks around, talks about something else, plays with something. The reader has to bring them back. |
| 1 | Gone: gets down, asks to stop or for another book, or cries |

At bedtime a listener who grows still and heavy-eyed is not drifting away. Mark whether they are still with the story, and give the mood as sleepy.

### follows: does the listener know what is happening?

Who is here, what they are doing, and why, from the words and the picture together, at the listener's age.

| Mark | What was seen |
|---|---|
| 5 | Could tell it back, and gets something that is not said outright: the joke, the feeling, the thing only the picture shows |
| 4 | Could tell back who did what |
| 3 | Has the gist. One word or one point passes them by, and nothing later depends on it. |
| 2 | Gets wrong something the book needs them to get right, or asks what is going on, and the reader has to explain from outside the book |
| 1 | Lost. The stop is noise to them. |

The evidence is something the listener says or does: a question, a guess, a finger on the right or the wrong thing. A silent listener is marked from what a child of that age can follow, and the note says so.

### feels: how strong is the listener's reaction?

Whichever feeling suits the page: a laugh, a gasp, a worry for a character, a quiet closeness. The mood column says which.

| Mark | What was seen |
|---|---|
| 5 | A reaction nobody could miss: laughs aloud, gasps, says "no!", hides their face, hugs the reader, says the line back |
| 4 | A clear reaction: a smile, a giggle, a worried look, a remark about how someone in the book feels |
| 3 | Mild interest. Content. |
| 2 | Flat. Nothing shows. Waiting for the next page. |
| 1 | The wrong feeling for the page: frightened where the page means to be funny, laughing where it means to be sad, or upset and still upset at the next stop |

### says: how do the words go in the mouth?

The reader has not seen the sentence before. They cannot know that it ends in a question, or who is speaking, until the words tell them.

| Mark | What was heard |
|---|---|
| 5 | It reads itself: the rhythm carries, the breaths fall at the ends of lines, the voice finds the tone without thought. A pleasure to say. |
| 4 | Read cleanly at first sight |
| 3 | Readable, with one small catch: a line that breaks inside a phrase, a speaker named after a long speech, two sounds that knock together. The reader gets through without going back. |
| 2 | A stumble: the reader starts a sentence again, stresses the wrong word, does not know how to say a word, runs out of breath, or learns too late who was speaking |
| 1 | The reader changes or skips the words because they cannot be said as printed, or cannot be read: too small, too faint, lost in the picture |

### picture: do the words and the picture work together?

| Mark | What was seen |
|---|---|
| 5 | The picture shows what the words say and something more that rewards looking: a thing to find, a second small story. The listener finds it. |
| 4 | The picture shows what the words say. The listener can point to each thing that is named. |
| 3 | The picture goes with the words and adds nothing, or one thing that is named is hard to find |
| 2 | Something the words name or count is missing from the picture or is different in it: a number, a colour, a side, who holds what. Or the picture needs explaining. |
| 1 | The picture says the opposite of the words, or shows something that baffles or disturbs. The reader has to explain it away. |

Before giving a 2 or a 1 for a count, a colour, or a side, open the closer image of the page and count again. Name each hand and each side from the figure's own body, not from the side of the picture.

### turn: how strong is the pull to the next stop?

At the moment the reading of this stop ends.

| Mark | What was seen |
|---|---|
| 5 | The listener reaches for the page, says "turn it", or asks what happens. A question is hanging. |
| 4 | Both want to go on. The page turns straight after the last word. |
| 3 | The page turns as a matter of course |
| 2 | Nothing pulls. This would be a natural place to stop, and one of them thinks of stopping. |
| 1 | One of them stops here: closes the book, or asks to |

A listener who wants to stay on a page because there is more to look at is not a low mark. That is `attention` 5, and the turn is marked from what happens once they have finished looking.

### reader: how is the reader's own time?

The person reading is a reader of the book as well. Whether they will pick it up again decides how often the book is read.

| Mark | What was seen |
|---|---|
| 5 | Enjoying it for themselves: smiles, wants to see what comes, would pick this book unasked |
| 4 | Pleasant. Glad to be reading it. |
| 3 | Neutral. Doing the job. |
| 2 | A wince: bored, preached at, talked down to, embarrassed by a line, or put on the spot by a question the book raised and does not help with |
| 1 | Does not want to read this page aloud: skips it, changes it, or decides against the book |

## Mood, talk, and the note

| Column | What goes in it |
|---|---|
| `mood` | The listener's feeling at this stop, in a word or two: curious, giggly, worried, bored, sleepy, cross. Always filled in. |
| `talk_seconds` | The time at this stop beyond saying the words: looking, pointing, questions and answers, the reader's own remarks, an interruption. A whole number, 0 for none. A look around a busy picture is 5 to 15 seconds. A question and its answer is about 10. |
| `note` | What was seen, in a few words, for any mark of 2 or under. Useful for any mark. |
| `section` | Filled in by the pack as cover, front, body, or back. The reader may rename the body's stops into the parts they felt the book had, such as arrival, trouble, home, and leaves cover, front, and back as they are. The tally groups by this column. |
| `read_seconds` | Filled in by the pack for every word said aloud. The reader changes it only where a stop was read silently or in part. |

## Events

An event is one thing that happened at one stop: a stumble, a question, a laugh. Add a row to `events.csv` for each. A stop can have several, or none.

| Column | What goes in it |
|---|---|
| `stop` | The stop's number |
| `page` | The page it happened on, or `cover` |
| `who` | `listener`, `reader`, or `both` |
| `kind` | One word from the two lists below |
| `severity` | 1 to 4, for a problem. Empty for a good moment. |
| `likelihood` | Of ten sittings like this one, in how many would it happen? `most` is seven or more, `some` is three to six, `few` is one or two. For a problem. |
| `persists` | `yes` if it happens at every reading, `no` if only at the first. For a problem. |
| `basis` | What the prediction rests on: `page`, `age`, `persona`, or `guess` |
| `what` | What happened, in a sentence |
| `evidence` | The words quoted, or the thing in the picture named, so that someone can find it |
| `fix` | The smallest change that would remove a problem, starting with its kind: `words:`, `type:`, `picture:`, `order:`, or `none:` with the reason to leave it |

### Problems

| Kind | When |
|---|---|
| `stumble` | The reader trips on the words: a re-start, a wrong stress, no breath left, an unknown way to say a word |
| `unknown-word` | The listener meets a word they do not know, and the page does not show what it means |
| `confusion` | The listener gets something wrong, or does not know what is going on |
| `mismatch` | The words and the picture disagree on this page: a count, a colour, a side, a thing named and not shown |
| `continuity` | Something differs from an earlier page with no reason: clothes, an object, the look of a room or a face |
| `hard-question` | The listener asks something the reader cannot answer from the book, or would rather not answer tonight |
| `drift` | The listener's attention goes |
| `upset` | The listener is frightened or sad beyond what the page means |
| `flat` | Nothing happens for anybody: a page nobody would miss |
| `too-long` | Too many words for the time the picture holds the listener, or the sitting has run past the time they have |
| `legibility` | The reader cannot read the words easily: size, colour, a picture behind them, the fold of the book |
| `awkward` | The reader is uncomfortable: preached at, embarrassed, put on the spot, at odds with what the page says |
| `other-problem` | Anything else. Say what in `what`. |

### Severity

| | What it costs |
|---|---|
| 1 | Noticed, and it costs nothing. The reading goes on unbroken. |
| 2 | It costs a moment: a sentence read twice, an explanation, a look away. The stop recovers. |
| 3 | It spoils the stop. The page's point is lost, or the listener is away until the next stop, or the reader is annoyed. |
| 4 | It ends or sours the sitting. The book is closed, the listener is upset, or the reader decides not to read it again. A fact or a piece of safety advice that an adult would object to is a 4. |

Severity is the cost when it happens. How often it happens goes in `likelihood`, and whether it wears off goes in `persists`. Keep the three apart: a problem that is small and happens at every reading of every copy can matter more than a large one that needs an unusual child.

### What a prediction rests on

| Basis | Meaning | Example |
|---|---|---|
| `page` | Anyone can check it by looking at the page | The line says four and the picture shows three |
| `age` | Children of this age generally do this. Name the line of [listeners-by-age.md](listeners-by-age.md) it comes from. | A child of three does not follow "the next day" |
| `persona` | It follows from this persona's draw. Another listener might not. | A tired child gives up on a long page |
| `guess` | None of the above | "She might find the shadow frightening" |

A report leads with what rests on the page. A guess is still worth writing down. It is listed last, and it is the first thing a real reading should test.

### Good moments

A good moment has no severity. It is recorded so that a later change does not remove it by accident.

| Kind | When |
|---|---|
| `laugh` | The listener or the reader laughs |
| `join-in` | The listener says a line with the reader, or finishes it |
| `point` | The listener finds something in the picture and shows it |
| `surprise` | A page turn pays off: a gasp, a "look!" |
| `tender` | A quiet close moment: the listener leans in, the reader's voice drops |
| `question` | A good question: the listener wants to know more about the book's world |
| `again` | The listener asks for a page, or the book, again |
| `other-good` | Anything else. Say what in `what`. |

## The eight marks for the whole book

Given once, after the last stop and after the look ahead to a fifth reading. Each needs a note in `book.csv` that says what it rests on.

| Mark | The question | 5 | 3 | 1 |
|---|---|---|---|---|
| `cover` | Would this persona pick the book up, and did the inside keep what the cover promised? | Picked up gladly, and the inside gave more than was promised | Would read it if handed it. The promise was kept. | Would pass it by, or the inside is a different book |
| `opening` | By the end of the second stop of the body, does the listener want to know more? | Asks what happens | Listens on | Wants another book |
| `length` | Does the sitting fit the time they have and the listener's stamina? | Ends while both still want more | Fits | Had to stop early, or was over before it had begun |
| `ending` | Does the last stop close what the book opened, and how does the listener leave it? | A sigh, a smile, a line said back, a moment of quiet | It stops in a fair place | It just stops, or leaves the listener unsettled |
| `again` | Would the listener ask for it tomorrow, and would the reader say yes without a sigh? | Both | One of them | Neither |
| `rereads` | At the fifth reading, is there still something to find, and are the words still good to say? | Better than the first time | Holds up | Worn out: the reader dreads a line, the listener has stopped looking |
| `talk` | Does it leave them something to talk about or to do afterwards? | The listener brings it up the next day | A remark or two at the time | Nothing |
| `keeps` | Would the reader buy it, keep it, give it, or tell someone about it? | Tells a friend unasked | Keeps it on the shelf | Gives it away |

## Other kinds of reader

The marks keep their names. Who they are about changes.

| Reader | What changes |
|---|---|
| An adult reading to a group | `attention`, `follows`, and `feels` are marked for the group as a whole, with the note saying how many were lost. `picture` also asks whether the page can be read from the back row. An interruption by one child is an event. |
| A child reading alone | The child is both reader and listener. `says` becomes whether they can read the words: 5 reads it smoothly, 3 sounds out one or two words and goes on, 1 gives up on the page. `reader` is `na`. Count the words they cannot read as `unknown-word` events. |
| An adult looking the book over to decide whether to buy it | There is one sitting of a minute or two: the front cover, the back cover, three or four stops opened at random. Only those stops are marked. `cover` and `keeps` carry the result. |
| Any persona, at a later reading | Say which reading it is in the persona. `says` is marked for words the reader now knows. `turn` is marked for wanting the next page with the surprise gone. |
