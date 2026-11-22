# Fonts

| File | Weight | Used for |
|---|---|---|
| `Fredoka-SemiBold.ttf` | 600 | Headlines and the title |
| `Fredoka-Regular.ttf` | 400 | Captions and small text |

Fredoka is licensed under the SIL Open Font License 1.1 ([OFL.txt](OFL.txt)), which permits embedding in PDF and EPUB. The typeface decision is [ADR 0009](../../../docs/adrs/0009-fredoka-typeface-for-helpful-little-tricks.md).

Both files are static instances cut from the variable font `Fredoka[wdth,wght].ttf` in the [google/fonts repository](https://github.com/google/fonts/tree/main/ofl/fredoka) on 2026-11-22, at width 100, with fontTools (`fontTools.varLib.instancer`). The OS/2 embedding field of both is 0, which means installable embedding with no restrictions.
