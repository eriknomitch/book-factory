#!/usr/bin/env python3
"""Draw the parts of a persona that the request did not give, at random, and print a persona card.

    python3 .claude/skills/read-aloud/scripts/cast.py "a parent reading to their child of 4" --age 4 [--seed 7] [--panel 3]

A reader who is left to choose the listener chooses a good one: calm, curious, and fond of the book.
Real listeners are tired, or wriggly, or thinking about something else. So the request fixes what it
names, and a draw fixes the rest, before the book is opened.

The card it prints is a draft of persona.md. Keep every line the request settles and replace the
draw on that line. Keep every other draw as it fell, even one that makes the reading harder:
that is its purpose. --seed makes the draw repeatable: without it the seed is made from the
persona and today's date. --panel N draws N cards for N readings of the same book, and gives each
listener a different temperament.

What each line means, and where the weights come from, is in references/personas.md.
"""
import argparse
import datetime
import hashlib
import random

# (weight, value). The weights are an agent's estimates. What each leans on is in references/personas.md.
TEMPERAMENT = [
    (40, "easy: settles quickly, goes along with a new book, shows what they feel in a mild way"),
    (15, "slow to warm up: quiet and watchful with anything new, says little on a first reading, opens up on later ones"),
    (10, "intense: big reactions both ways, protests loudly, grabs the book, laughs loudly"),
    (35, "mixed"),
]
TRAITS = [   # a "mixed" listener gets two of these
    "wriggly: moves about while listening, and listens all the same for a while",
    "easily pulled away: a noise or a toy takes their eyes off the page",
    "sticks with one thing: wants to stay on a page until they have finished looking",
    "sensitive: notices small changes, dislikes loud or sad moments",
    "literal: takes the words as said, and corrects anything that does not match the picture",
    "talkative: tells their own story at any opening",
]
LISTENER_STATE = [
    (20, "fresh and keen"),
    (45, "ordinary"),
    (25, "tired: slower, quieter, less patience for a long page"),
    (10, "overtired or wound up: every wait is too long"),
]
INTEREST = [
    (25, "loves what is on the cover and talks about it often"),
    (45, "has no special feeling about what is on the cover"),
    (20, "would have picked another book, and said so"),
    (10, "is a little wary of what is on the cover"),
]
READ_TO = [
    (50, "read to most days: knows how a book goes, waits for the page turn"),
    (35, "read to a few times a week"),
    (15, "seldom read to: a book in a lap is not yet a habit"),
]
HABITS = [   # two of these
    "points at things in the picture and names them",
    "asks why, and asks again",
    "wants to turn the pages, and turns early",
    "listens without a word and shows little",
    "joins in with any line that comes twice",
    "counts whatever can be counted",
    "looks for the same small thing on every page",
    "says what will happen next, often wrongly",
]
READER_STATE = [
    (20, "rested and in no hurry"),
    (40, "ordinary: willing, with one eye on the clock"),
    (25, "tired: wants the book to read itself"),
    (15, "in a hurry or distracted: something is waiting after the book"),
]
READER_STYLE = [
    (45, "reads straight through, word for word, and answers what is asked"),
    (25, "stops to point at the pictures and name things"),
    (20, "does voices and plays it up"),
    (10, "asks the listener questions as they go, and waits for answers"),
]
READER_SKILL = [
    (70, "reads aloud easily"),
    (20, "reads aloud carefully: a long sentence or an unknown word shows"),
    (10, "reads aloud in a second language: sure of the story, less sure of unusual words"),
]
PLACE = [
    (55, "bedtime, in bed, low light, the last thing of the day"),
    (30, "daytime, on the sofa, with the room going on around them"),
    (15, "in passing: at the kitchen table, with ten minutes to fill before something else"),
]
AROUND = [
    (35, "nothing else is going on"),
    (50, "someone else is in the room, busy with something of their own, and not always quiet"),
    (15, "one interruption will come, about half way through: the reader is called away for a minute"),
]
PACE = {  # words a minute for reading_pack.py --wpm, by reading style
    "reads straight through": 130, "stops to point": 120, "does voices": 110, "asks the listener": 120,
}


def draw(rng: random.Random, table: list[tuple[int, str]]) -> str:
    return rng.choices([v for _, v in table], weights=[w for w, _ in table])[0]


def card(persona: str, age: str, rng: random.Random, temperament: str | None = None) -> str:
    temp = temperament or draw(rng, TEMPERAMENT)
    if temp == "mixed":
        temp = "mixed: " + "; ".join(t.split(":")[0] for t in rng.sample(TRAITS, 2))
    style = draw(rng, READER_STYLE)
    pace = next(v for k, v in PACE.items() if style.startswith(k))
    habits = rng.sample(HABITS, 2)
    return f"""# Persona: {persona}

Each line is a draw unless the request settles it. Replace a draw only with what the request says.

## The reader

| | |
|---|---|
| Who | (from the request) |
| Tonight | {draw(rng, READER_STATE)} |
| How they read | {style} |
| Reading aloud | {draw(rng, READER_SKILL)} |
| Pace | about {pace} words a minute before pauses and talk |
| Knows the book | no: a first reading, and the reader has not looked inside |

## The listener

| | |
|---|---|
| Age | {age or "(from the request)"} |
| Temperament | {temp} |
| Tonight | {draw(rng, LISTENER_STATE)} |
| The book's subject | {draw(rng, INTEREST)} |
| Books at home | {draw(rng, READ_TO)} |
| While being read to | {habits[0]}; {habits[1]} |

## The sitting

| | |
|---|---|
| When and where | {draw(rng, PLACE)} |
| Around them | {draw(rng, AROUND)} |
| Which reading | the first |
| Time they have | (set it from when and where: a bedtime book has about ten minutes) |
"""


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("persona", help='the persona as the request gave it, e.g. "a parent reading to their child of 4"')
    ap.add_argument("--age", default="", help="the listener's age, if the request gives one")
    ap.add_argument("--seed", type=int)
    ap.add_argument("--panel", type=int, default=1, help="draw this many cards, each with a different temperament")
    a = ap.parse_args()
    seed = a.seed
    if seed is None:
        key = f"{a.persona}|{a.age}|{datetime.date.today().isoformat()}"
        seed = int(hashlib.sha256(key.encode()).hexdigest()[:8], 16)
    rng = random.Random(seed)
    temperaments = [None]
    if a.panel > 1:
        pool = [v for _, v in TEMPERAMENT]
        rng.shuffle(pool)
        temperaments = [pool[i % len(pool)] for i in range(a.panel)]
    for i, t in enumerate(temperaments, 1):
        if a.panel > 1:
            print(f"<!-- reading {i} of {a.panel} -->\n")
        print(card(a.persona, a.age, rng, t))
    print(f"Seed: {seed}. The same persona, age, seed, and panel size give the same draw.")


if __name__ == "__main__":
    main()
