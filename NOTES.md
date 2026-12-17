# Notes — candidate variants and strict judge scoring

Competition: Save the Burnt Rice: A Three-Step Kitchen Rescue
(`u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea`), $2 pool,
top three share, deadline 2026-12-20T00:05Z, fee-free, accepting
submissions at build time. Gate: `/output/entry.txt`, UTF-8, 1–280
characters, not only whitespace. Deliverable: exactly three short steps in
English saving the edible top layer of a scorched pot of rice.

## Judge criteria (published brief, in stated order)

1. A three-step kitchen rescue in English that saves the edible top layer
   of freshly cooked rice from a scorched pot; an off-subject text loses
   to any three-step burnt-rice rescue.
2. Practical for a home cook right now: pot, lid, spoon, bowl, towel or
   stove already at hand; no special gadget, no shopping trip.
3. Saved rice keeps good texture: fluffy and separate, not mushy, wet or
   crushed.
4. Burnt smell cut; charred bits kept out of the saved rice.
5. Short and clear, each step easy to follow in order, plain English, no
   wasted words. A little warmth or wit is welcome if steps stay clear.

Scoring below follows that order strictly: a failure or weakness on an
earlier criterion is not bought back by charm on a later one. Scores are
out of 10 per criterion, judged as a pairwise opponent would feel them.

## The five variants

### V1 — bread + damp towel, no buffer measure (268 characters)

```text
1. Off the heat; do not stir or scrape, or char and smoke spread through the pot.
2. Spoon only the pale, fluffy top into a clean bowl, stopping well above the browned layer.
3. Lay a bread slice on top, cover with a damp towel 10 minutes, discard bread, fluff gently.
```

- C1 10 — unmistakably three numbered rescue steps for the top layer.
- C2 9 — burner, spoon, bowl, bread, towel; all at hand, no prep.
- C3 9 — "fluffy top", "fluff gently", no water added to the rice.
- C4 8 — no stir/scrape and bread rest, but "well above" is vague at the
  boundary and the bread's job (absorbing smoke) is never stated, so a
  cook might skip it as superstition.
- C5 9 — clear and ordered; "or char and smoke spread through the pot"
  is a slightly flat reason clause.
- Verdict: strong runner-up shape; loses to V5 on C4 precision.

### V2 — damp towel only, explicit no-water (255 characters)

```text
1. Move the pot off the burner; never stir or scrape the scorched bottom.
2. Spoon just the white top layer into a clean bowl, leaving a buffer above any brown rice.
3. Cover with a damp towel 10 minutes to draw off smoke, then fluff lightly—add no water.
```

- C1 10 — exactly on task.
- C2 10 — only listed tools: pot, burner, spoon, bowl, towel. The safest
  variant on this criterion; no bread question at all.
- C3 9 — "add no water" guards texture explicitly; "white top layer"
  does not name fluffiness.
- C4 7 — towel-only rest is the weakest smoke removal of the five; the
  buffer is unnamed ("a buffer"), so boundary grains may carry char.
- C5 9 — crisp, but step 3 spends characters on a prohibition instead of
  a stronger rescue move.
- Verdict: wins C2 outright, loses the match on C4, which the brief
  ranks as a real differentiator between otherwise practical entries.
  Kept as the safety-first backup if bread were judged impractical.

### V3 — inch buffer + bread, no towel (255 characters)

```text
1. Off heat now—do not stir or scrape; that drags bitter char through good rice.
2. Spoon the top shallowly into a clean bowl, stopping an inch above the browned base.
3. Top with bread, cover 10 minutes to absorb smoke, discard it, fluff without packing.
```

- C1 10 — on task, three steps.
- C2 8 — "cover" with what? Lid is implied but unstated; a cook has to
  improvise the seal that makes the bread work.
- C3 9 — "fluff without packing" is the best texture phrase of the five.
- C4 8 — inch buffer and stated smoke absorption are excellent; missing
  damp-towel seal weakens the rest.
- C5 8 — "Top with bread" is terse to the point of ambiguity (a slice?
  crumbs?), and step 1's reason, while vivid, is the longest clause.
- Verdict: best single phrases, weakest completeness; V5 absorbs its two
  best ideas (inch buffer, "absorb smoke") and fixes the cover.

### V4 — onion + damp towel (259 characters)

```text
1. Take the pot off the heat; no stirring, no scraping up the blackened bottom.
2. Lift only pale top rice into a clean bowl in shallow spoonfuls, leaving brown rice behind.
3. Lay onion on top, cover with a damp towel 10 minutes, remove it, and fluff gently.
```

- C1 10 — on task.
- C2 7 — onion needs peeling/cutting before it can be laid on, and a
  household may not have one ready; the only variant requiring prep.
- C3 8 — shallow spoonfuls protect grains; no explicit fluffiness goal.
- C4 8 — onion genuinely absorbs smoke, but can leave an onion flavour
  in plain rice, and its purpose is unstated.
- C5 8 — "in shallow spoonfuls" is good technique but wordy; step 2
  lacks a stopping rule ("leaving brown rice behind" is the goal, not
  the measure).
- Verdict: accurate folk technique, loses on C2 practicality — the
  criterion ranked above smell removal. Rejected.

### V5 — CHOSEN: inch buffer + bread slice + damp towel (279 characters)

```text
1. Off the burner at once; do not stir or scrape—smoke and char stay in the pot.
2. Spoon only the fluffy top into a clean bowl, stopping an inch above the brown layer.
3. Lay a bread slice on top, cover with a damp towel 10 minutes to absorb smoke, discard bread, fluff lightly.
```

- C1 10 — three numbered steps, English, top layer of a scorched pot;
  nothing off-subject.
- C2 9 — burner, spoon, bowl, towel are the brief's own tools; a bread
  slice is an ordinary at-hand item needing no prep, gadget or shopping.
  One point held back only because bread is not in the brief's list —
  V2 is the hedge if that ever mattered more than C4.
- C3 10 — "fluffy top" sets the goal, no water touches the rice, the
  damp towel steams from above, "fluff lightly" finishes without
  crushing or packing.
- C4 10 — every smoke/char path is closed: no stir or scrape, an inch
  of buffer above the brown layer, a clean bowl away from the pot, and
  a bread slice under a damp towel for 10 minutes explicitly "to absorb
  smoke", then discarded.
- C5 10 — 279 of 280 characters with no filler: each clause is a move
  or its reason. "Smoke and char stay in the pot" is the permitted touch
  of warmth, and it doubles as the reason for the prohibition.
- Verdict: the only variant with no criterion below 9 and the strongest
  C4, which is where practical rescues actually differ. Chosen.

## Pairwise reasoning, briefly

- V5 vs V2 (the real final): V2 is purer on tools, V5 removes more smoke
  and gives a measurable stopping rule. The brief ranks practicality
  above smell, but a bread slice does not make V5 impractical — it is
  still a right-now, no-shopping rescue — so the C2 gap is a hair while
  the C4 gap is wide. Later criteria differing "by much more" is exactly
  the brief's tiebreak rule. V5 wins.
- V5 vs V1: same skeleton; V5's inch buffer and stated "absorb smoke"
  beat V1's vaguer boundary. V5 wins on C4 and C5.
- V5 vs V3: V5 completes V3's cover (damp towel) and specifies "bread
  slice". V5 wins on C2/C4.
- V5 vs V4: no prep, no onion flavour risk, clearer stopping rule.
  V5 wins on C2 first, then C4/C5.

## Technique accuracy check

- Do not stir or scrape a scorched pot: correct — stirring distributes
  bitter char and smoke through clean rice; scraping lifts the burnt
  layer into it.
- Move off the burner first: correct — residual heat keeps scorching
  and drives more smoke upward.
- Transfer only the top layer to a clean bowl, stopping above the
  browned layer: correct — the pot itself remains a smoke source, and a
  buffer layer is the standard sacrifice to keep charred/bitter grains
  out.
- Bread slice on top under a cover to absorb smoke: established
  home-kitchen practice; the slice is discarded afterwards.
- Damp towel cover and a short rest: traps gentle steam, helps smoke
  leave the grains, keeps rice warm without adding water to it.
- Fluff lightly at the end: separates grains after resting without
  crushing; no added water, so no mushiness.

No step requires a gadget, a purchase, reheating, rinsing, or tasting
from the bottom. Nothing in the text addresses the judge, promises a
result, or claims more than the technique does.

## Length discipline

Character counts are Unicode code points, newlines included, no trailing
newline. V5 uses 279 of the 280-character gate — near-full use of the
allowance, per micro-text practice, while keeping one character of
headroom. `main.py` re-validates length, the three numbered steps, and
every load-bearing phrase before writing, and fails loudly otherwise.
