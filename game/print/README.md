# Print pack — Devonport Treasure Hunt

Six PDFs, A4 portrait, ready to print and cut. Regenerate any time with:

```
python3 game/build_pdfs.py
```

The `.html` files are the source — the PDFs are rendered from them by headless Chrome.

## What to print

| File | Pages | Contains |
|---|---|---|
| `stop-03-esplanade.pdf` | 2 | 8 coded guest scraps + 5 dad room keys |
| `stop-03-decoder.pdf` | 3 | A–Z "back 3" decoder, 4 pocket copies, plain alphabet strip — **hand out only after the Bell Boys have counted the floors** |
| `stop-04-flagstaff.pdf` | 3 | 8 signal flags + **the hidden paper** + 5 dad signal-book pages |
| `stop-09-yacht-club.pdf` | 2 | 8 ferry tickets (clock faces) + 5 dad boat cards |
| `stop-12-duders.pdf` | 3 | 8 fold-over year cards + 5 dad family-record cards |
| `stop-15-power-station.pdf` | 3 | 8 fold-over material cards + 5 dad engineer's-table cards |
| `stop-17-handicap.pdf` | 3 | 8 fold-over finishing-position cards + 5 dad steward cards |

**Stop 5** (Boer War Arch toll gate) has no printed material by design — it's the zero-prep stop.

## Printing notes

- **Print at 100% / "Actual size".** Do NOT use "fit to page" — it shrinks the cut lines and the
  fold cards stop lining up.
- **Colour is required** for `stop-04-flagstaff.pdf`. The whole puzzle is the flag colours.
  Everything else prints fine in black and white.
- **Print the flagstaff paper twice.** One to plant on the pole, one spare in your pocket. If it
  blows away or gets rained on, the stop 4 → stop 6 chain dies with it.
- Card stock if you have it, especially the flags. Otherwise laminate the flags — eight kids on a
  windy point will destroy paper.

## The fold-over cards (stops 12, 15, 17)

These are strips with a red dotted line down the middle. **Mountain-fold** — fold the strip so the
**printed side faces outward** and the two blank backs meet in the middle. A dab of glue stick
inside holds it.

Result: a card with the year/material/position on one face and the secret letter on the other.
Kids can't see their own letter until they're standing in position, which is the point.

## Cutting

Everything sits inside a grey dashed border. Cut on the dash. The dad cards are full width — a
guillotine or a steel rule and a knife is much faster than scissors for those.

## Optional touches, in order of payoff

1. **Scorch the edges of the flagstaff paper** over a candle. Two minutes, and it's the single
   most memorable prop of the day.
2. **Tea-stain the stop 3 scraps** and tear the edges. They're meant to be 120 years old.
3. Punch a hole in the dad room keys (stop 3) and hang them on string as luggage tags.
4. Punch a fake ticket-hole in the corner of the stop 9 ferry tickets.
5. Print SILVER, GOLD and COPPER (stop 15) on metallic paper if you happen to have any.

## A note on the signal flags

The eight flags are drawn from written descriptions of the international code flags, not traced
from reference images. They're correct enough that each is unmistakably distinct from the others,
which is all the puzzle needs — but if you want them exact, swap in real images and re-run the
generator. Zulu in particular (the four triangles) may have its colours arranged differently from
the real flag.
