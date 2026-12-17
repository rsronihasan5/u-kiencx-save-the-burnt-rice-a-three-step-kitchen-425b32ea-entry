# Save the Burnt Rice: A Three-Step Kitchen Rescue

A make.fun micro-text entry: exactly three short steps, in English, to save
the edible top layer of a freshly cooked pot of rice whose bottom has
scorched. The program is `main.py` (Python standard library only); it writes
one deterministic text to `/output/entry.txt`.

- Competition: `u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea`
- Competition page: https://make.fun/c/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea
- Gate: `/output/entry.txt` is UTF-8 text of 1 to 280 characters, not only
  whitespace.
- This entry: 279 characters, three numbered steps, no trailing newline.

## The entry

```text
1. Off the burner at once; do not stir or scrape—smoke and char stay in the pot.
2. Spoon only the fluffy top into a clean bowl, stopping an inch above the brown layer.
3. Lay a bread slice on top, cover with a damp towel 10 minutes to absorb smoke, discard bread, fluff lightly.
```

## Why each step is worded this way

### Step 1 — stop the damage, spread nothing

"Off the burner at once" is the first move because a scorched pot left on
the heat keeps cooking: the browned layer thickens, more smoke rises into
the good rice above it, and the edible layer shrinks by the minute. Moving
the pot is free, instant, and needs no tool.

"Do not stir or scrape" is the single most important prohibition in burnt-
rice rescue. The instinct to stir mixes the bitter, blackened bottom
through the clean top; scraping the pot base lifts charred grains and
releases the strongest burnt flavour into rice that was still fine. The
clause after the dash gives the reason in kitchen language — "smoke and
char stay in the pot" — so a panicking cook understands *why* hands off,
not just the rule. A reason is what makes a home cook actually obey step 1
instead of "just checking" the bottom with a spoon.

### Step 2 — take only the top, with a safety buffer

"Spoon only the fluffy top into a clean bowl" does three jobs at once.
*Spoon* (not pour, not tip) keeps control: pouring drags the bottom layer
with it. *Only the fluffy top* names the part worth saving and, by calling
it fluffy, sets the texture standard the rest of the rescue must protect.
*Clean bowl* matters because the original pot is the source of the smell;
rice left sitting in it keeps absorbing smoke from the scorched base even
off the heat, and a bowl that held anything else would add a second
flavour problem.

"Stopping an inch above the brown layer" is the concrete, followable
version of "leave the burnt part behind". Vague advice ("take the good
rice") fails at the boundary, where pale-gold grains look edible but taste
of smoke. A named buffer — about an inch of rice sacrificed above the
browned layer — trades a spoonful of rice for a bowl with no charred bits
and far less burnt taste. It also tells the cook when to stop, which is
the moment most rescues go wrong: one greedy extra spoonful can ruin the
whole bowl.

### Step 3 — pull the smell out, then protect the texture

Even clean-looking top rice carries smoke. "Lay a bread slice on top,
cover with a damp towel 10 minutes to absorb smoke" is the classic
home-kitchen deodorising rest: the bread slice is a sacrificial absorber
sitting directly on the rice, and the damp towel seals in gentle steam so
the smoke compounds migrate out of the grains instead of settling back.
Ten minutes is long enough to work and short enough that the rice is still
warm and its texture unchanged — no extra water is added to the rice
itself, so nothing turns mushy or wet.

"Discard bread" closes the loop explicitly; the slice has done its job and
now holds the smell, so it must not be served or stirred in. "Fluff
lightly" is the texture finish: a gentle lift separates grains that
settled during the rest without crushing them, packing them down, or
breaking them into paste. It is deliberately *lightly* — vigorous stirring
at this stage would undo the careful handling of steps 1 and 2.

## How the entry maps to the judge's criteria, in order

The published judge brief weighs, most important first:

1. **It is a three-step kitchen rescue in English that saves the edible top
   layer.** Three numbered steps, plain English, aimed exactly at the top
   layer of a scorched pot — nothing else is in the text.
2. **Practical right now, with what is at hand.** Burner, spoon, bowl,
   bread slice, towel. No gadget, no shopping trip, no ingredient that
   needs preparing. Every verb is something a home cook can do in the next
   ten seconds.
3. **Texture stays good: fluffy and separate, not mushy, wet, or crushed.**
   No water is added to the rice; the damp towel steams from above rather
   than soaking. "Fluffy top" and "fluff lightly" bookend the rescue with
   the texture goal, and nothing packs or mashes the grains.
4. **Burnt smell cut, charred bits kept out.** No stirring or scraping
   (char never enters), an inch of buffer above the brown layer (bitter
   grains never enter), a clean bowl (smoke source left behind), and the
   bread-and-damp-towel rest (smoke absorbed out).
5. **Short, clear, easy to follow in order, no wasted words.** 279 of 280
   characters, each step one sentence, each clause carrying a technique
   or its reason. The one touch of warmth — "smoke and char stay in the
   pot" — is also the instruction's justification, so it earns its place.

## Technique notes and rejected alternatives

- **Onion instead of bread:** a halved or sliced onion laid on top also
  absorbs smoke and is a well-known variant. It was kept as a candidate
  (see `NOTES.md`) but lost: it needs cutting, it can leave an onion note
  in plain rice, and "bread slice" is the more familiar, zero-prep move.
- **Damp towel alone:** simpler, and the towel is unambiguously at hand,
  but without the bread the smoke absorption is weaker and the step reads
  as merely "wait". The combination is the stronger rescue.
- **Adding water or re-steaming on the stove:** risks mushy, wet rice and
  a second scorch; rejected on the texture criterion.
- **Rinsing the saved rice:** washes off smoke but destroys texture and
  temperature; rejected.
- **Serving immediately after transfer:** fastest, but the smoke stays in
  the grains; the ten-minute rest is what separates a rescue from a
  relocation.
- **Tasting or digging to check the bottom:** any spoon into the base
  spreads char; the entry forbids the whole family of moves with "do not
  stir or scrape".

## Running it

```sh
python3 main.py            # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py   # local testing override
```

The program validates the entry before writing — 1–280 characters, exactly
three numbered steps in order, no trailing newline, and every load-bearing
technique phrase present — and exits nonzero instead of writing a bad file.
It never removes the output directory; it creates it if needed and
overwrites only `entry.txt`. Output is byte-identical on every run.

## Files

- `main.py` — the entry program (stdlib only, deterministic).
- `README.md` — this file: the entry, its reasoning, and the criteria map.
- `NOTES.md` — the five candidate variants, strict scoring against the
  judge's criteria in order, and why the chosen text won.
- `LICENSE` — MIT.
