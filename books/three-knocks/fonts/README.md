# Fonts

| File | Weight | Used for |
|---|---|---|
| `Andika-Bold.ttf` | 700 | The title, chapter titles, headlines, puzzle numbers, and the letters a puzzle sets large |
| `Andika-Regular.ttf` | 400 | The story, the words of the puzzles, body text, and small text |

Andika is published by SIL International under the SIL Open Font License 1.1 ([OFL.txt](OFL.txt)), which permits embedding in PDF and EPUB. It was chosen for this book in [ADR 0037](../../../docs/adrs/0037-three-knocks-a-story-whose-chapters-end-one-word-short.md): it was drawn for people who are learning to read, and its letters are hard to mistake for one another.

Both files are the static fonts from the [google/fonts repository](https://github.com/google/fonts/tree/main/ofl/andika), downloaded unchanged on 2026-11-29.

The stylesheet asks for weight 600 for bold type, and the bold file is registered under that weight, as for the other books.

The pairs of letters that Fredoka's kerning pulls together (a capital V after an I or a space) were not looked for in this typeface. No line of this book has one.
