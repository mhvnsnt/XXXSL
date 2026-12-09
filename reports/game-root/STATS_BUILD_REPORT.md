# XXXSL STATS SYSTEM BUILD — report (2026-12-07)

Built the full stats backlog from STATS_SYSTEM.md + LOCKER.md in the
Godot project at `siren_league_game/` (Godot 4.7.2). All six items are
built, tested headless, and the Locker is screenshotted in-engine.

## Per-item status

### 1. Stat lines for the full roster — DONE
- New canonical data file: `league/data/stat_lines.json` — a full card
  for **all 103 named roster girls** (43 GAP rows carry no lines, by
  design): the 8-stat core, the basketball set, the football set, a
  Potential ceiling per stat, a position-weighted Overall per sport,
  plus her body type / height scale / the evidence for both.
- The **36 Match 1 lines are preserved verbatim** — taken from
  `matches/match_001/STAT_LINES.md` (vendored into the project at
  `league/stats/match_001_lines.json`), never regenerated. The
  generator refuses to write anything if a Match 1 girl's contact
  subset disagrees with stats.json.
- The other **67 girls are generated** by `league/stats/gen_stat_lines.py`
  implementing Part 2's derivation rules (body type + height scale +
  dial proxies in; Mass/Power/Speed/Agility/Catch/Tackle/Grapple/
  Stamina out; sport lines role-first per decision 6). Body evidence
  per girl, in priority order: a named override for franchise girls
  whose builds the roster notes describe (Sheeva capped at the 1.30
  amazon band top, Urbosa 1.19, Zarya max-muscle, Honoka BBL, …), else
  the GTA stock ped named in her notes/name mapped through
  TYPES_ROSTER.md (all 20 Carolina girls resolve this way). **Zero
  position-prior fallbacks were needed** — every generated girl has
  body evidence on file, listed per girl in the docs copy.
- Deterministic: every jitter draw is seeded by SHA-256 of the girl's
  name; re-running the generator reproduces the outputs byte-for-byte
  (verified) and is idempotent.
- FiveM/docs consistency: `league/data/stats.json` was **extended in
  place** in its existing format (the 7-stat FiveM league_contact
  mirror) from 36 to all 103 girls — the original 36 entries verified
  value-identical after the write. Docs copy:
  `league/data/STAT_LINES_GENERATED.md` (every girl's line in the
  STAT_LINES.md table format + body evidence). The FiveM pack's
  match_001.json already held the 36 in full; new girls' FiveM contact
  lines are exactly their stats.json entries.
- Side effect worth knowing: **Cammy now has a stat line** — her
  character package shipped with an EMPTY core ("none on file"); the
  generated line fills it everywhere the package core is read.

### 2. Core wired into Godot math — DONE
- `league/stats/league_stats.gd` (class LeagueStats) is now the one
  stat library: stat lists, the Part 4 flavor display names, the
  position-weight tables, Overall, and the Part 5 translation layer
  (fighting bridge incl. health pool 850 + Mass×2.5; soccer families).
- LeagueData loads stat_lines.json and serves `stat_line()`,
  `effective_stat_line()` (shipped + growth + Locker overlays,
  Overalls recomputed), `contact_line()` / `contact_stats()` (the
  effective 8-stat core per girl). `girl_stats()` now returns the
  full 8-stat core instead of the 7-stat subset.
- team_battle.gd feeds TeamMatch `LeagueData.contact_stats()`;
  TeamMatch's LEAGUE_AVERAGE fallback gained Catch 60 / Stamina 70.
- **Jump balls now judge on the real Mitts / Catch-Hands stat**
  (Catch + Agility/2, same ±12 swing and ±8 dead-ball band) — this
  replaces the Agility+Power proxy the 7-stat line forced. It changes
  outcomes where Catch and the proxy disagreed (test-pinned: Menat
  93 beats Brick 88 under the real stat; the proxy had Brick ahead).
  The contest itself (league_contact's math) is untouched and all its
  exact-margin cases still pass.

### 3. Locker screen — DONE (scene rebuilt; full card live)
- **The Locker scene file did not exist in this project** (nor in the
  repo): `league/locker/locker.tscn` was never pushed, and its fork
  source (fighter3d's character_select.tscn) is also absent. I
  authored the scene to the exact node contract of the existing
  locker.gd + fork_locker_scene.py (same frame, roster grid, preview
  stage, info panel, the 6 tabs) — one deviation: the StatGrid sits
  in a scroll container, because the full card no longer fits the
  430 px panel unpinned. Also created the missing
  `tests/locker_capture.tscn` wrapper LOCKER.md documents.
- The Stats tab is now the **full stat card**: core spins labeled
  with flavor names (THICCness / Mass, Truck / Power, …), each spin
  **capped at her Potential ceiling** with "(shipped: X · ceiling: Y)"
  beside it; her basketball and football lines shown live with their
  ceilings (read-only — they grow by play, decision 6); her two
  Overalls with positions; the series-lock line; a "Grown by play"
  summary when she has growth. The Package tab gained OVERALL +
  POTENTIAL and GROWTH sections, and its core line now prints flavor
  names too.
- Save/load rides the existing project save system
  (LeagueData → custom_locker.json, add-only; shipped packages never
  rewritten — md5-verified below). `LeagueData.effective_core()` now
  starts from the stat line, so the Locker, hub bars and Creation all
  read the same core.
- Proof: `tests/stats_card_capture.tscn` under Xvfb (below).

### 4. Growth as play — DONE
- `league/systems/growth.gd` (class LeagueGrowth): XP bank per
  trainable stat (100 XP = +1, auto-applied), bounded by her
  Potential ceiling (+ cap-breaker steps); physical core stats refuse
  XP by rule (decision 4). Match XP table (score/stop/break/catch/rep)
  scaled by the medic's performance_scale at earning time. Eight
  drills as data (the GRF scenario shape), each priced through
  LeagueMedic: medic OUT refuses the session, LIMITED halves the
  learning, and the fatigue price is exerted either way. Cap breaker:
  a standout match (crowd ≥ 12 or 3+ scores) raises ONE ceiling +3 —
  her most-trained stat that is sitting at its ceiling — once per
  season per girl.
- LeagueData owns the state (`league/data/custom_growth.json`,
  add-only, same pattern as custom_locker.json), a shared LeagueMedic
  instance for the wear interaction, and the two entry points modes
  call: `record_match_growth(name, perf)` and `run_drill(name, id)`.
  Both persist with the project's save pattern. The Locker reads the
  same state for its card.

### 5. Team-rating rollups — DONE
- `LeagueData.team_ratings(team)`: mean position-weighted Overall of
  starters / bench / full squad per sport, computed live from the
  girls' EFFECTIVE lines (growth and re-tunes move the number).
- `league/data/team_ratings.json` is the shipped-lines snapshot of
  the same math (generator-written) for docs/FiveM readers.
- Shown on the team screen that exists: the Route Battle menu now
  carries a TEAM RATINGS line (both Match 1 teams' football Overall,
  starters + squad). The hub has no team screen; nothing else was
  invented.

### 6. Tests — DONE (one pre-existing failure found, not mine)
New: `tests/stats_build_test.tscn` — **265 checks, ALL PASS**:
completeness for all 103 named girls (and no lines for the 43 GAP
rows); Potential headroom bands; the 36 Match 1 lines verbatim
against the vendored extraction + stats.json subset equality; the
three worked examples hardcoded from the spec; **hand-computed
Overalls** (Rosa basketball 78.54→79, Karlach football 81.66→82,
Brick basketball 81.65→82 — arithmetic written out in the test);
**hand-computed rollup** (Atlanta basketball starters 373/5 = 74.6 →
75) plus live-vs-snapshot rollup equality for all 9 teams; growth
flood stopping AT every ceiling; physical XP refusal; cap breaker
+3 and once-only; medic OUT drill refusal; LeagueData end-to-end
growth landing on the effective line; jump-ball Catch math; flavor
names; the fighting-bridge health pool (1012 at Mass 65, half-even).

Regression suite (Godot 4.7.2, headless):
- team_battle_test: **failures=0** (all 9 exact-margin contest cases
  + seeded match unchanged).
- menu_flow_test: **14 PASS / 0 FAIL** — better than the known state
  (the old "Roster loading…" FAIL is gone; the label now reads
  "Roster loaded: 146 girls - 9 teams - 103 stat lines").
- series_gate_test: **failures=0**.
- sports_systems_test: **1 failure — PRE-EXISTING, not from this
  build**: "legs at 32% after rest -> medic OUT". medic.gd and the
  test are byte-identical to the repo copies and untouched since
  Dec 7 05:44; the shipped constants make it LIMITED, not OUT (legs
  100−80+12 = 32 vs OUT_PART_FLOOR 25; pool also recovers to 49%).
  The test's expectation and the medic's tuning disagree in the
  shipped code itself. I did not change decision-7 tuning to force
  it green — that call is the boss's (either OUT_PART_FLOOR rises to
  ~35, or the test's expectation becomes LIMITED).

Locker screenshots (Xvfb + Compatibility/OpenGL3, real Locker on
Laura Matsuda, capture harness ALL PASS — spin reads shipped 68,
ceiling 75 shown, re-tune to the ceiling saves and lands on the
effective line):
- `siren_league_game/screenshots/locker_stats_full_card.png` — the
  full stat card (Stats tab).
- `siren_league_game/screenshots/locker_stats_retuned.png` — after
  the ceiling-bound re-tune save.
- `siren_league_game/screenshots/locker_package_card.png` — Package
  tab with Overall + Potential + Growth.
Known limit, stated plainly: Laura's package GLB is not in this
project's models/ (only its .import stub — the same missing-binary
class as UAL2 and the texture packs), so the preview stage stands
empty and portrait tiles show placeholder tints, exactly the gaps
LOCKER.md already records for this VM. The full locker_capture proof
(attire pieces on the live model) still needs that GLB; the wrapper
scene now exists for the day it lands.

## Preservation proof
- character_packages.json md5 `7da4868e…` and roster.json md5
  `8260ad40…` — identical to the pre-build baseline.
- stats.json: extended, with the 36 original entries verified
  value-identical in Python after every generator run; its 7-stat
  subset also re-verified against STAT_LINES.md inside the headless
  test (36/36).
- Test harnesses restored custom_locker.json / custom_growth.json to
  their pre-test state (neither file exists in the data dir now, as
  before the build).

## Spec ambiguities I had to decide (named)
1. **Canonical full-line file**: the existing 36 had no single
   full-line data file (full lines lived in a markdown doc; stats.json
   held only the 7-stat contact subset). Decision: new
   `league/data/stat_lines.json` is canonical; stats.json stays the
   FiveM mirror and was extended, not reshaped.
2. **Potential for physical core stats**: decision 4 says growth
   never moves them, but a ceiling equal to today's value would have
   made the boss-ruled FREE Locker re-tune (decision 5) a
   downward-only knob. Decision: physical Potential = current +3..+10
   (body + archetype headroom, Part 6 shape); growth/drills still
   refuse physical XP, so the headroom is reachable only by a
   deliberate Locker build edit — the body-change surface. Trainable
   Potential = current +6..+20 with archetype-lead stats at the top.
3. **Overall weights**: the spec rules the method (position-weighted,
   Madden/FC way) but prints no table. Decision: the tables in
   LeagueStats.WEIGHTS / the generator (PG handles-heavy, C
   boards-heavy, Line block-heavy, …), mirrored 1:1 in Python and
   GDScript and cross-checked by the hand-computed test values.
   Bench/rotation girls ("Flex") use the normalized mean of the
   sport's position tables.
4. **Generated-line calibration**: Match 1's original generator
   inputs (per-girl dial vectors) don't exist for the 36, so the
   Part 2 formulas are spec-faithful and body-shaped but do not
   reproduce Match 1 extremes (e.g. Menat's Tackle 17) — they don't
   need to: the 36 are preserved verbatim, and the 67 sit in the same
   numeric world (league means: Mass 52, Power 57, Speed 78, Tackle
   58, Stamina 82).
5. **XP economy numbers** (100 XP/point, the match-XP table, drill
   prices): the spec rules the shape, not the prices. Decision:
   flat 100 XP/point v1, documented in growth.gd; drills pay 18–30
   XP per session into their targets, so a focused stat climbs about
   a point per 3–4 sessions plus match play.
6. **Jump-ball formula**: Catch + Agility/2 replaces the proxy; the
   ±12 swing and the ±8 dead-ball band are unchanged from the
   shipped mode.
7. **Locker scope**: the Locker grid stays the 16 package girls
   (LOCKER.md's design); pseudo-packages for all 103 were NOT built.
   Every girl's full card is still served by the LeagueData API the
   Locker pattern uses, and the hub roster counts already reflect
   all 103 lines.
8. **Stamina is trainable** (in the growth set, via conditioning and
   match reps) — the 2K gym pattern the spec's own cross-check
   endorses; it is the one core stat in the trainable set.

## Files
New: `league/data/stat_lines.json`, `league/data/team_ratings.json`,
`league/data/STAT_LINES_GENERATED.md`, `league/stats/league_stats.gd`,
`league/stats/gen_stat_lines.py`, `league/stats/match_001_lines.json`,
`league/systems/growth.gd`, `league/locker/locker.tscn`,
`tests/stats_build_test.gd/.tscn`, `tests/stats_card_capture.gd/.tscn`,
`tests/locker_capture.tscn`, 3 screenshots under `screenshots/`.
Changed: `league/data/stats.json` (extended 36→103, originals
untouched), `league/league_data.gd`, `league/locker/locker.gd`,
`league/team_battle/team_match.gd`, `league/team_battle/team_battle.gd`.
Nothing was pushed to the GitHub repo from this session — the work
lives in the local project, ready for the parent lane to land.
