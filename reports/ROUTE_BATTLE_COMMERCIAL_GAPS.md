# XXXSL — Route Battle: Our Gaps to 100% + Commercial-Standard Gap Study

Date: 2026-12-09 · Lane: ROUTE_BATTLE_COMMERCIAL_GAPS
Base document: `ROUTE_BATTLE_COMPLETION_REPORT.md` §7 (2026-12-07), reconciled against 2026-12-09 state.
Board state carried in: Route Battle 100% **as a feature** (closeout lane, 2026-12-09), Stats 100%.
What this study adds: (1) what is still genuinely open under the Route Battle name, and
(2) how the mode stacks up, feature by feature, against the commercial games it will be judged
next to — NFL Street, Madden (The Yard), and EA College Football — and what closes each gap fastest.

---

## Part 1 — Our own gaps to 100%, reconciled to today (2026-12-09)

The 2026-12-07 report's §7 is partly stale. Corrections first, then what is genuinely open.

### Closed since §7 was written — do not re-list as gaps

| §7 item (Dec 7) | State today (Dec 9) |
|---|---|
| Season LOCKED — HellHounds 17/18, one girl short | **CLEARED.** Lilith (Vana3D) signed today as HellHounds #18 (user: "Yes to her"). Roster gate now reads 18/18; the season format is open. |
| UAL2_Standard.glb missing everywhere | **LANDED** on origin/main (commit `11dc30a`, binaries-pieces slug `ual2-standard-glb`, SHA-256 verified by reassembly) and copied into the project. Moveset re-run: **52 → 51 failures**; the cleared check is the UAL2 shelf loading all 43 clips in-engine. |
| Stats growth had no live caller (mid-pass seam) | **PROVEN.** Closeout lane wired the per-girl performance ledger into the live match loop: `stats_live_loop_test` **23 PASS / 0 FAIL** (7 live duels grew Karlach inside ceilings; on-disk XP matches memory; team ratings match a hand recomputation). Board: Stats 100%, Route Battle 100% as a feature. |

### Genuinely still open

1. **One real body, and she is untextured.** Lucia (Sk1p) is the only real body in battle;
   every other slot is a team-coloured disc stand-in with a name label. Lucia herself renders
   untextured — her Sk1p texture pack was never pulled (intake record).
   - Fill (bodies): copy the fixed girls' GLBs (Katarin, Midna, Marisa, Laura — clean in-engine
     after the DAZ-shader fix — plus the fix-lane queue behind them) into the project and extend
     the body cycle in `team_battle.gd` past Lucia, per girl, with the preservation check the
     models lane already runs.
   - Fill (textures): fetch job — re-pull the Sk1p Lucia texture pack from her original
     Sketchfab source and land it like the other model sets.
2. **The highlight is the wrong shape.** The active girl currently stands on a **solid disc**.
   Standing user rule: the player highlight is a **glowing outline ring**, not a solid disc.
   - Fill: swap the disc mesh/material for a ring (torus/ring geometry, emissive outline) in
     the battle scene; keep team colour. Small build, user-visible every rep.
3. **fighter3d authored layer still missing (adjacent module, feeds Combat, not Route Battle's
   own loop).** `fight_anims.res` does not exist anywhere reachable, and the Jin + Laura move
   data (`.tres`) is absent — the remaining 51 moveset failures (1× fight library loads 0 clips,
   24× fight/* clip-on-disk, 26× move-data-exists).
   - Fill: fetch job — the game-disk grab list (`reports/GAME_DISK_GRAB_LIST.md`) names the
     exact paths; the module's origin copy is the other source. Not a stopping point: UAL2 was
     recovered the same way today.
4. **Bodies-dependent remainder is booked under other rows, on purpose.** Girl bodies in
   matches = Models-in-game row (3%); visual polish = Presentation row (30%). Route Battle
   the feature is closed; these are the two rows that make it *look* finished.

---

## Part 2 — Commercial-standard gap study

Method: each feature is marked **HAVE** (built + test-proven), **PARTIAL** (a working piece
exists but not the commercial shape), or **MISSING**. "Fill" names the build or the fetch.
Nothing here copies a commercial game's code or assets; this is a feature checklist, the same
harvest standard as `FEATURE_HARVEST_STANDARD.md`.

### 2A — vs NFL Street (the closest cousin: small-sided, style-first, playground rules)

| Feature | State | Fill |
|---|---|---|
| Playground pick draft — both captains draft from one combined pool, schoolyard style | **MISSING** (teams are fixed rosters) | Build: a draft front-end on the existing team-pick menu reusing LeagueData rosters; drafted line-ups feed the same TeamMatch. Pure code, no assets. |
| Style points for flashy plays | **PARTIAL** — the per-girl performance ledger already counts reps/scores/breaks/stops/catches/crowd per match | Build: price style events into the ledger (behind-the-back, juke chains) and show a style score on the HUD/final panel. |
| Gamebreaker meter — fill it with style, spend it on a near-unstoppable play | **MISSING** | Build: meter fed by the style score; spend = one rep with boosted break/score odds, announced on the panel. Rides the existing rep engine. |
| Tour ladder across venues — travel stop to stop, beat the home team, move on | **PARTIAL** — series (best-of-3) + formats ladder (Duel/Pairs/Trios/full) exist and are test-proven | Build: chain the existing series into a venue tour using the 13 team identities; each stop = a series at that team's ground. |
| Earnable gear and players — win to unlock kit and new girls | **PARTIAL** — Locker components/parts catalogue (338 parts) exists, but nothing is *earned* through Route Battle | Build: tour wins pay out parts-catalogue unlocks and GAP-roster signing offers. Wiring, not new content. |
| Quick game / pick-up game with mixed teams | **PARTIAL** — PLAY and WATCH exist; mixed-team pick-up does not | Same draft build as row 1, quick variant. |

### 2B — vs Madden (The Yard small-sided format + franchise presentation)

| Feature | State | Fill |
|---|---|---|
| Small-sided format (The Yard 6v6, backyard rules) | **HAVE** in spirit — Route Battle is small-sided route football; Duel/Pairs/Trios/full ladder proven | — |
| Play-calling — pick the route/play each rep, not just watch the rotation | **PARTIAL** — the engine already rotates route values {full, 8, 5} under the hood; the player never chooses | Build: expose a 3-play call card before each rep (the rotation values become the playbook); defence picks a counter. Biggest gameplay-feel win per hour of work in this study. |
| Depth charts + substitutions | **MISSING** in-match (18-girl rosters sit still once picked) | Build: bench order per team + a sub action between reps, reading LeagueData lines. |
| Fatigue / injury wear across a match and a series | **PARTIAL** — LeagueMedic rest/recovery math exists (sports_systems 41/1; the 1 fail is the user's open medic ruling: legs at 32% → OUT vs LIMITED, **not changed, his call**) | Build once he rules: carry fatigue inside a series so match 3 line-ups differ from match 1. |
| Practice / drills that buff | **PARTIAL** — practice mode exists and settles nothing by design | Build: drill reps that bank a small, capped session buff; keep the no-XP-in-practice rule. |
| Broadcast presentation — scorebug | **PARTIAL** — HUD carries series score + rep log; no persistent broadcast scorebug | Build: scorebug strip (teams, score, rep, series) styled on the kits/logos identity. |
| Replays | **MISSING** | Build: re-run the scoring rep's recorded transforms/clip on the same bodies after a score (the engine already drives reps from data, so a replay is a re-play, not a video). |
| Halftime | **MISSING** | Build: mid-match panel — ledger leaders, style score, growth so far; cheap once the scorebug exists. |
| Commentary | **MISSING** | Build (text-first): call lines generated from the rep log events; voice is a later fetch/production job, not a blocker for the text version. |
| Progression between matches | **HAVE** — growth/XP settles live and persists (23/0 proof, Part 1) | — |

### 2C — vs EA College Football (Dynasty / Road to Glory / pageantry)

| Feature | State | Fill |
|---|---|---|
| Recruiting meta feeding the roster (Dynasty) | **PARTIAL** — the league has a real signing system (picture packs, D0 checks, verdicts) but it lives outside the game as paperwork | Build (long): an in-game signing board where GAP slots are filled from the candidate pool between series. The data (roster.csv/json, 106/234 named) already exists. |
| Road to Glory — one girl's career path | **MISSING** | Build (long): single-player ladder following one signed girl through the formats ladder; reuses tour + growth. Post-100% expansion candidate, named not scheduled. |
| Momentum / composure swings | **MISSING** | Build: a momentum value moved by scores/breaks/stops (ledger already emits the events), tilting rep odds and crowd. |
| Home-field advantage | **MISSING** | Build: small home bonus + venue identity per team ground; pairs with the tour ladder (2A). |
| Rivalry games + trophies | **MISSING** (team identities/kits exist; no rivalry flags) | Build: flag rivalry pairs in LeagueData, trophy line on the final panel, tour stops marked as rivalry weeks. |
| Standings / polls / playoff bracket | **PARTIAL** — series + season gate exist (gate now OPEN at 18/18); no season table or bracket | Build: season standings table fed by series results + a 4-team playoff bracket on top of the series engine. Unblocked today by the HellHounds signing. |
| Awards races (player of the week / season) | **MISSING** | Build: the ledger already produces per-girl lines every match — an awards table is arithmetic + a menu page. |
| Mascot + tradition presentation | **PARTIAL** — Mascot mode exists as its own fight system (feature code closed; real mascot models still owed under the Mascot row) | Build: mascots on the Route Battle sideline for rivalry/tour stops once mascot models land; no code dependency between the two. |

### 2D — Fetch jobs named (sources, not stopping points)

| Needed to study/fetch | Source |
|---|---|
| WWE 2K26 extraction (celebration/moveset/fitting reference the user has ordered studied) | Sits on the **Oracle machine** (other crew's render box, GPU-limit check in progress today). This machine does not hold it. |
| Madden / EA College Football material | **Not on this machine.** Source: the user's own game copies via the game-disk grab-list route (`reports/GAME_DISK_GRAB_LIST.md`); feature behaviour above is documented from the games' public design, which is enough to build our own versions — files are only needed if the user wants a closer study. |
| `fight_anims.res` + Jin/Laura move data | Game-disk grab list exact paths; fighter3d module origin copy (Part 1, item 3). |
| Sk1p Lucia texture pack | Her original Sketchfab listing; re-pull and land as a model set (Part 1, item 1). |

---

## Ranked — the 10 that move Route Battle to a commercial-standard feel fastest

1. **Real bodies past Lucia + the glowing ring.** Copy the fixed girls in, extend the body
   cycle, swap the solid disc for the glowing outline ring (user rule). Nothing else reads as
   "finished game" until the field is full of girls instead of discs.
2. **Lucia's textures.** One fetch (Sk1p pack) turns the one real body from white to finished.
3. **Play-calling.** Put the existing route rotation in the player's hands as a 3-play card.
   The single biggest gameplay-feel jump; the engine already computes the plays.
4. **Broadcast basics.** Persistent scorebug + halftime panel off the ledger we already keep.
5. **Replay of the scoring rep.** The engine drives reps from data, so replays are a re-play —
   cheap, and instantly reads as a real sports game.
6. **Style points + Gamebreaker meter (NFL Street).** The ledger already counts everything
   style is made of; pricing it and adding the spend-a-meter is a small build with a big
   identity payoff — this is the mode's signature.
7. **Playground pick draft (NFL Street).** A draft front-end on existing rosters/menus; the
   mode Street is remembered for, and it shows off all 13 teams' girls at once.
8. **Season layer (College Football).** Standings + rivalry flags + a playoff bracket on the
   series engine — unblocked today by HellHounds reaching 18/18.
9. **Depth chart, substitutions, fatigue wear.** Needs the user's medic ruling (legs 32%:
   OUT vs LIMITED) to finish; the math and the tests are already waiting on it.
10. **Tour ladder with earnable gear and players.** Chain the series into venues, pay wins out
    in parts-catalogue unlocks — ties Route Battle into the Locker the way Street's tour tied
    into its unlocks. Momentum/home-field and text commentary ride along inside this build.

*Board note: none of this re-opens the Route Battle feature row (100%, closeout lane). Items 1–2
live on the Models/Presentation rows; 3–10 are the commercial-standard layer above the finished
feature, ranked for the post-100% expansion the user has sequenced after the repo hits 100%.*
