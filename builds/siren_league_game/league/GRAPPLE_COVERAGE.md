# Grapple Graph — BJJGraph Coverage Report (2026-12-04)

Boss's go-ahead given 2026-12-04. BJJGraph (github.com/diogoseca/bjjgraph) is
PolyForm Noncommercial, so it was used as **reference only**: its catalog was
read as text to check our completeness. **No BJJGraph data, text, or success
rates were copied.** Every position, move name in the everyday sport sense,
and every success rate in our graph is our own.

## Before → after

| | Before | After |
|---|---|---|
| Positions | 11 | **14** |
| Transitions | 28 | **70** |
| Submission finishes | 3 | **21** |

Checked against: BJJGraph's full catalog — **133 positions, 1,011 transitions,
74 submissions**. Every one of the 133 positions is either covered by one of
our nodes or named below as a deliberate gap. The machine-readable version of
this map lives in the `coverage` section of `grapple_graph.json`.

## New positions (3)

- **Front headlock** — the choke hub (guillotine / anaconda / darce family).
  BJJGraph gives it its own position with a whole submission tree hanging off
  it; we were routing snap-downs straight to turtle and missing the hub.
- **North-south** — a real pin of its own (head-to-head, chest over the head),
  the standard checkpoint between side control and mount, with its own choke
  and kimura. We had no node for it.
- **Leg entanglement** — the whole leg-lock branch (ashi garami family:
  50-50, saddle, inside/outside ashi, leg knot). BJJGraph catalogs ~15
  positions and a full submission tree here; we had **zero** leg locks before.

## New submission finishes (3 → 21)

Added: guillotine (×2: headlock + guard), anaconda, armbar from guard,
omoplata, kimura (×3: half guard, side control, north-south trap), americana
(×2: mount, side control), arm triangle (×2: mount, side control),
north-south choke, rear triangle, heel hook, straight ankle lock, kneebar,
toe hold. Every major submission family in BJJGraph's 74-entry catalog now
has at least one finish in our graph except the named gaps below.

## Coverage of BJJGraph's 133 positions

- **98 covered** by one of our 14 nodes. Most are named variants folded into
  their parent node — e.g. all 20+ guard variants (butterfly, De La Riva,
  X-guard, clamp, K-guard…) fold into `guard_bottom`/`guard_top`; the whole
  ashi family folds into `leg_entanglement`; mount variants (S-mount,
  technical, high, 3-4…) fold into `mount`. The full name-by-name map is in
  `grapple_graph.json` under `coverage.positions`.
- **35 deliberate gaps**, in four named classes:
  - **gi_dependent (11)** — guards and chokes that need a gi or lapel to
    exist: Lapel Guard, Worm Guard, Squid Guard, Piranha Guard, Ringworm
    Guard, Demi Guard, Lasso Guard, Inverted Lasso Guard, Russian Leg Lasso,
    Collar Sleeve Guard, Spider Guard. Our league grapples no-gi; these come
    back only if a gi mode ever does.
  - **setup_state (18)** — positions that are a submission half-locked
    (rubber-guard tree: Mission Control, New York, Chill Dog, Carni,
    Crackhead Control, Invisible Collar, Meathook, Dead Orchard, Zombie;
    plus Armbar/Triangle/Omoplata/Gogoplata/Kimura-Trap/Twister/Vaporizer/
    Hindulotine control states). Our graph resolves a submission in one
    step, so the half-locked state is not a node. The finishes those setups
    lead to **are** modeled (triangle, armbar, omoplata, guillotine…).
  - **micro_position (3)** — Combat Base, Headquarters Position, Triangle
    Escape Position: passing platforms / in-between stances, not stable
    states a match sits in.
  - **not_modeled (3)** — real positions deliberately left out for now:
    **Crucifix** and **Mounted Crucifix** (an arm-trap pin family — first
    candidate for a future node) and **Buggy Choke** (an exotic bottom
    side-control choke; low value for our game).

## Submission gaps (named, from BJJGraph's 74)

Twister finish, calf slicer / banana split, baratoplata, gogoplata finish,
buggy choke, bicep slicer, estima lock (folded into the ankle-lock family
for now), and all gi/lapel chokes (baseball bat choke family — gi_dependent).

## Transitions

BJJGraph's 1,011 transitions are technique-level — every named variant of
every pass, sweep, and escape. Our graph covers **every family** with
representative moves (takedowns, passes, sweeps, escapes, advances, back
takes, finishes) and now routes into and out of all 14 nodes — verified:
no dangling edges, every position reachable from Standing. The deliberate
gap class here is **variant_detail**: the family is covered, the individual
named variants (91 passes, 106 sweeps, 109 escapes…) are not separate edges.

## What did not change

Our structure, our node ids, our resolution rule, and every pre-existing
position/transition are untouched. All 28 original transitions are still
there, word for word. All success rates — old and new — are our own
provisional numbers, tuned in play.
