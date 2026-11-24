# Fonts

| File | Weight | Used for |
|---|---|---|
| `Fredoka-SemiBold.ttf` | 600 | The title and the headlines of text pages |
| `Fredoka-Regular.ttf` | 400 | The story, body text, and small text |

Fredoka is licensed under the SIL Open Font License 1.1 ([OFL.txt](OFL.txt)), which permits embedding in PDF and EPUB. The typeface was chosen for the first book in [ADR 0009](../../../docs/adrs/0009-fredoka-typeface-for-helpful-little-tricks.md), and this book follows it ([ADR 0025](../../../docs/adrs/0025-erik-mooves-in-in-the-format-of-helpful-little-tricks.md)).

Both files are copies of the first book's. They are static instances cut from the variable font `Fredoka[wdth,wght].ttf` in the [google/fonts repository](https://github.com/google/fonts/tree/main/ofl/fredoka) on 2026-11-22, at width 100, with fontTools (`fontTools.varLib.instancer`). The OS/2 embedding field of both is 0, which means installable embedding with no restrictions.
