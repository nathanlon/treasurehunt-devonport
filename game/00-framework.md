# Devonport Treasure Hunt — Game Framework

Companion game for the WildDad Devonport walking audio adventure.
Sat 01 Aug 2026, 2:00 PM. 15 stops.

## The crew

| Player | Age | Role tier | What they can handle |
|---|---|---|---|
| Liam O'Hanlon | 15 | **Keymaster** | Ciphers, maths, compass bearings, the piece that unlocks everything else |
| Jasmine O'Hanlon | 12 | **Codebreaker** | Riddles, anagrams, substitution codes |
| Eliya Desai | 9 | **Scout** | Word clues, counting, observation of real details |
| Samaria Rose Appleby | 8 | **Scout** | Word clues, counting, spotting things |
| Tobi Taylor | ~7 | **Spotter** | Single words, simple letters, matching |
| Josh Desai | 6 | **Spotter** | Pictures, colours, counting to ten — no reading needed |
| Galileo Storey | 6 | **Spotter** | Pictures, colours, counting to ten — no reading needed |
| Arjun Desai | 2 | **Treasure Keeper** | Ceremonial. Hands over a picture token, carries the loot bag, gets the first lolly |

**Dads:** Anand Desai · Ja Storey · John Appleby · Jordan Taylor · Nathan O'Hanlon (organiser)

## Core mechanic — the same shape every stop

At each stop, after the audio tells the story:

1. **Every kid holds one fragment.** Eight slips, tiered to age. Alone each is useless.
2. **Every dad holds one piece too.** The dad pieces are the *assembly rule* — the order, the
   decoder, the direction, the count. Kids physically cannot solve it without going to the dads,
   and dads cannot solve it without the kids.
3. **Combine → a hiding-place phrase**, e.g. `UNDER THE THIRD BENCH FROM THE LAMP`.
4. **Arjun's moment:** he hands his picture token to whoever cracks it — that's the "go" signal.
5. **Treasure:** one zip-lock bag of lollies, hidden at the agreed spot. Nathan plants it.

The mechanic stays constant so the kids learn the rhythm fast. The *flavour* changes every
stop to match the history — semaphore at the Flagstaff, sea-shanty rhythm at the Yacht Club,
lava-flow maths at the volcano stop, and so on.

## ⚠ If Arjun doesn't come

**Arjun's attendance is unconfirmed.** Every puzzle is built on exactly **8 kid pieces**, so his
absence would leave a hole in all six. **Nathan's ruling: somebody just holds two pieces.** That's
the fix — no re-cutting, no re-encoding, no words change.

**Who takes the spare — pick on the day, any of these work:**

- **Nathan.** The tidiest, because he's already paired with Arjun at most stops (he's the Kestrel
  at stop 9, he holds 1880 at stop 12, he walks the 40-pace mark at stop 17). He ends up holding
  both ends of things that already belong together.
- **Josh or Galileo.** Fine if they're up for it — Arjun's piece is always the smallest one, so
  it's a light second job. Watch that it doesn't slow them down; if a 6-year-old is juggling two
  cards and losing track, pass it to a dad and move on.
- **Whoever's flagging.** By stop 12 or 15 someone will have gone quiet. Handing them the extra
  piece is a decent way to pull them back in.

**The one thing not to do** is drop a word. Every answer phrase is exactly 8 units long and losing
one breaks the sentence.

| Stop | Arjun's piece | Natural second holder |
|---|---|---|
| 3 | the scrap `RI` (OF), room 5 | Nathan (he holds the Manager's Key) |
| 4 | the Bravo flag, position 6 | Ja — he already holds the Bravo entry in the signal book |
| 5 | nothing — toll gate, no pieces | — |
| 9 | the kestrel picture ticket, Kestrel seat 1 | Nathan — he *is* the Kestrel, so he boards himself |
| 12 | the 1880 card | Nathan — he already holds the 1880 event, so he takes both ends |
| 15 | the GOLD card, 3rd | Anand — he holds the GOLD entry |
| 17 | the 40-pace mark | nobody; just race with 7 |

Print the cards for 8 regardless. It costs nothing and Arjun may well turn up.

## Design rules

- **No kid is a passenger.** The 6-year-olds' fragments must be genuinely load-bearing —
  usually a colour, a count, or a picture that no one else can supply.
- **Big kids get real difficulty.** Liam and Jasmine should have to actually think, or they'll
  drift. Their pieces gate the final assembly.
- **Dads are not spectators.** A dad piece is required, every time.
- **Everything solvable in 5 minutes.** 15 stops is a long walk; the puzzle is a seasoning,
  not the meal.
- **Solution is always a place you can point at**, in sight of where you're standing.

## Practical notes for Nathan

- **Prep is done.** Print-ready PDFs are in `game/print/` — seven files, one per stop plus the
  stop 3 decoder. Regenerate with `python3 game/build_pdfs.py`. See `game/print/README.md`.
- **Hiding logistics:** plant each bag while the group is still finishing the previous stop, or
  take turns running ahead. **Exception:** the flagstaff bag (stop 17) must be hidden deep — the
  kids search that pole at stop 4 and will find it if it's anywhere obvious.
- **Four bags only**, per Nathan: Windsor Reserve tree (3) · Elizabeth House tree (4→6) ·
  power station pole (15, biggest) · flagstaff on the point (17, claimed last). Every other stop
  is clue-only. See `STASH-LOCATIONS.md`.

## Per-stop files

| # | Stop | Status | Puzzle | Answer | Treasure |
|---|---|---|---|---|---|
| 1 | Introduction to Devonport | — | | | |
| 2 | Devonport ferry service | — | | | |
| 3 | The Esplanade Hotel | **done** | Caesar cipher, shift 3 | `LOOK IN THE ROOTS OF THE BIGGEST TREE` | Big tree, Victoria Rd corner of Windsor Reserve, nearest Vondel |
| 4 | The Flagstaff | **done** | Signal flags + hoist order | `ELIZABETH` | *(claimed at stop 6)* |
| 5 | Boer War Memorial Arch | **done** | Toll gate — no props | — | none, it's a gate |
| 6 | Elizabeth House | **done** | Payoff for stop 4 | — | Up in the sea-side pōhutukawa, opposite No. 6 |
| 7 | Public execution site | **skipped** | — not for this age group | — | — |
| 8 | Volcanic eruptions | — | | | |
| 9 | Devonport Yacht Club | **done** | Telling the time, dads are ferries | `THE LAST PRIZE WAITS WHERE THE LIGHTS BEGAN` | **None** — clue only, points ahead to stop 15 |
| 10 | Calliope Sea Scout Hall | — | | | |
| 11 | Old Duder's Wharf | — | | | |
| 12 | Duder's Homestead | **done** | Human timeline, 1880–1970 | `LAMPPOST` | **None** — clue only, half of stop 15's answer |
| 13 | Holy Trinity Church | — | | | |
| 14 | Workers' cottages | — | | | |
| 15 | Devonport Power Station | **done** | Conductivity ranking | `THEFIRST` (+`LAMPPOST` from 12) | ★ Biggest bag — foot of the lit power pole, 47 Church St |
| 17 | Devonport the Island / Jockey Club | **done** | Handicap race at Mt Cambria | `FLAGPOLE` | ★ **Last bag** — flagstaff on the point, claimed at the very end |

## Threads running through the day

Deliberate callbacks, so the walk feels like one story rather than fifteen unrelated games:

- **1880** — Elizabeth House built (stop 6) and the Duders marry (stop 12). Same year, same
  street: one burns, one never changes for ninety years.
- **1910** — the Elizabeth House fire (stop 6) is a dated event in the stop 12 timeline.
- **Light** — the homestead hook at stop 12 says "no electricity, we'll see where that came from
  later today", which sets up stop 15.
- **Repeated letters** as self-checks — the two E's in ELIZABETH, the two P's in LAMPPOST.
- **Arjun gets the ceremonial piece at every stop** and always the first lolly.
- **The day is a loop.** The first clue comes down off the flagstaff on the point at stop 4; the
  last treasure of the day is buried at its foot, claimed when the walk returns there at the end.
- **Stop 7 (public execution site) is skipped** — not for this age group.
