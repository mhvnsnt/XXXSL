# LOCKER — XXXSL

The Locker is the home of the one character package (boss's order
2026-12-04): pick a girl and her ratings, her look, her saved outfits and
her BJJ gi rank all live on one screen, built on the Creation Suite's
screens — not a parallel system. Reached from the league hub ("LOCKER -
Attire / Re-tune / Package"); Esc returns to the hub.

## What it does

- **Attire tab — System 1 (ATTIRE_SYSTEM.md).** One button per outfit set
  her own files carry (Tifa has 15 sets, Master Raven 4, Thrud 5, Cammy 3;
  single-look girls have their one set) plus **Nude (attire off)**. Every
  attire piece also toggles on its own underneath. Sets she does not own
  (Bikini set, the planned Team sports kit layer) show as greyed
  "not in her files" rows — never faked.
- **Accessories tab — System 2.** Jewelry, hats, glasses, belts, masks,
  weapons, and her hairstyles. Multi-style girls (Tifa, Master Raven) get
  one-style-at-a-time enforcement; a style's own component meshes stay
  together. Standard slots she lacks (Glasses / Headwear / Jewelry) show
  as unavailable rows.
- **Gear tab — System 3.** Gloves/gauntlets, boots and footwear, shoulder
  pads/guards, harness — separate from accessories, each piece its own
  toggle, with any attire (helmet-with-no-uniform is legal; the Helmet
  slot itself shows unavailable for every girl today — no girl's file
  carries one).
- **Outfits tab.** A full outfit = one saved combination across all three
  systems. Name it, save it, apply it, delete it; she can hold as many as
  you save. Her *current* look auto-saves on every toggle, so leaving and
  re-entering shows her exactly as left. "Shipped Look" restores her
  as-exported defaults.
- **Stats tab — Locker re-tune (STATS_SYSTEM.md decision 5).** SpinBox
  editors (0–100) over her core line, shipped values shown beside each.
  Saving writes overrides to her locker profile only — the shipped
  package line never changes — and her derived sport lines re-derive
  instantly (the derivation is a 1:1 port of build_packages.py's
  `derived()`, half-even rounding included). When `series_lock` is on,
  the editors disable: builds lock while a match series runs.
- **Package tab.** Her whole package on one page: identity and positions,
  the live core line (re-tuned stats starred), derived lines per sport,
  moveset reference, morph summary, wardrobe counts, and her **BJJ gi
  rank** (belt, stripes, gi record — from the `bjj` block now carried in
  every character package, per BJJ_GI_SYSTEM.md; every girl starts White
  belt, belts are fought for). The gi itself is BJJ's uniform attire and
  shows as **not in her files** for every girl — gi play unlocks when a
  gi mesh exists. A button opens the same girl in the Creation Suite
  (morphs / teams / roster), and the Creation Suite returns the favour
  via the shared focus hand-off.

## Data

- `league/data/attire_map.json` — every wearable piece in every girl's own
  GLB, classified into the three systems, built by
  `league/locker/build_attire_map.py` from the GLBs' node lists
  (source-first: a piece exists only where her file carries the mesh;
  standard slots she lacks are recorded under `missing`). Selene's and
  Esau's files carry no clothing meshes, so their tabs honestly show
  body-only — nothing invented.
- `league/data/custom_locker.json` — the add-only locker state (per girl:
  stat overrides, current piece states, saved outfits; plus the
  series-lock flag), written only by LeagueData's locker functions.
  Shipped packages are never rewritten. Delete the file and every girl is
  back to her shipped state.
- `LeagueData.effective_core(slug)` is the live line every screen should
  read: shipped core + locker overrides.
- Piece matching at runtime is name-tolerant: the GLTF loader rewrites
  dotted node names (Laura's `L.Top` arrives as `L_Top`), so the Locker
  matches on exact name, trimmed name, mesh name, and a punctuation-free
  key. Unresolved wearable pieces are logged and shown disabled with a
  "[mesh not found in model]" tag — never silently dropped.

## Where the pieces came from (ready-made rule)

| Piece | Source |
|---|---|
| Screen frame, layout, title, footer | 3D Fighter character select, forked by `league/locker/fork_locker_scene.py` (same fork as the Creation Suite) |
| Portrait grid, preview stage, info panel, stat bars | 3D Fighter select, unchanged |
| Screen logic (grid/stage/info/load) | Creation Suite's `creation.gd`, adapted as `locker.gd` |
| Tab content (set buttons, piece checkboxes, outfit list, stat editors, package page) | Hand-built glue in `locker.gd`, styled to the source panel — no source screen covers per-girl attire layers |
| Derivation numbers | `league/creation/build_packages.py` `derived()`, ported 1:1 (STATS_SYSTEM.md Part 5) |

## Proof (boss's proof-on-screen standard)

`tests/locker_capture.tscn` drives the real screen on Laura Matsuda (all
three systems in her file) and verifies state in code at every step —
**15/15 checks PASS** (run 2026-12-04, exit 0):

- `screenshots/locker_01_default.png` — shipped look; Attire tab with her
  set buttons, piece checkboxes, and the unavailable Bikini/kit rows
- `screenshots/locker_02_attire_off.png` — Nude set applied: attire off,
  bracelet + shoes stay on (systems are independent)
- `screenshots/locker_03_pieces_off.png` — bracelet and shoes toggled off
  individually
- `screenshots/locker_04_outfit_saved.png` — full outfit "PROOF Ring
  Look" saved across all three systems
- `screenshots/locker_05_stats_retuned.png` — Power 68 → 85 saved; the
  shipped value (68) still shown beside it; info bar re-derived
- `screenshots/locker_06_reentered.png` — Locker closed and re-entered
  fresh: current look, saved outfit and Power 85 all still there; the
  shipped package line verified untouched (68)

The capture strips its PROOF data back out of `custom_locker.json`
afterwards (prior bytes restored verbatim), so shipped data stays clean.

## Known gaps (named, with routes)

1. **Portrait tiles show tint, not faces, on this VM** — the import cache
   lacks the portrait ctex files (same gap as the Creation Suite,
   CREATION_SUITE.md Part 4.2). Route: one editor import pass.
2. **Tab titles squeeze** — the source panel is 430 px wide; the six
   Locker tabs overflow into the tab bar's scroll arrows (Stats and
   Package sit behind them). Cosmetic; widening the fork's panel is a
   one-line change in `fork_locker_scene.py` when the boss wants it.
3. **No gi mesh exists for any girl yet**, so the BJJ gi attire is
   display-only (rank shows; the uniform itself is a planned layer, same
   shelf as the team sports kits in UNIFORMS_FULL.md).
4. **Fight scenes do not yet read locker state** — fights still dress
   girls as-exported. Route: FighterModel reads `LeagueData` locker
   current/outfits at spawn (the bridge job owns the fighter side).
