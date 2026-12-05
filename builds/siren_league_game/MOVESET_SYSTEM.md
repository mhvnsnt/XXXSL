# MOVESET SYSTEM — one girl, one sheet, four layers

The boss's mix, as one system: **3D Fighter's standing game + our BJJ
ground game + wrestling's situational moves + per-move stamina costs**,
all living in a single per-girl file. No parallel sheets, no second
moveset to keep in sync — the same architecture the stats use (one deep
layer per girl, folded views per context).

**Files**

| Piece | Where |
|---|---|
| This design doc | `MOVESET_SYSTEM.md` (project root) |
| Per-girl sheet | `league/movesets/<girl>.moveset.json` — Laura is the first: `league/movesets/laura.moveset.json` |
| Layer 1+2 engine data | `modules/fighter3d/data/moves/<archetype-or-girl>/*.tres` (MoveData resources the fighter engine already eats) |
| Layer 3 data | `league/grapple_graph.json` (positions + transitions, ours) |
| Validation | `tests/moveset_test.gd` — checks a sheet against the real libraries and the real graph |

## The four layers

1. **Standing strikes (3D Fighter).** The engine's own moveset: normals,
   specials, air attacks, a meter super. Data, not code — a girl carries
   a template set (Laura carries the Jin kicker set today) plus her own
   additions. Clips come from the `fight/*` library and the UAL shelf
   (`ual1/*`, `ual2/*`).
2. **Grapple entries (the hinge).** Command grabs in the standing engine
   that are *also* named transitions in the grapple graph. Tie Up,
   Double-Leg, Lift Slam, Suplex: in a standing match they play as
   throws; in the grappling mode the same move lands both girls in the
   graph position it names, and layer 3 takes over. This is how the
   fighting game and the ground game are one system instead of two.
3. **Ground game (BJJ graph).** 11 positions + submission terminal, 28
   transitions (passes, sweeps, escapes, submissions), resolved on the
   league stats: passes Catch-vs-Catch, slams/takedowns Catch-vs-Mass
   (with the degrade-to-drag-down rule), escapes Shake-vs-Mass,
   scrambles Run+Shake. Structure follows the BJJGraph model; every
   position, rate and word is ours — no BJJGraph data or code is used.
4. **Wrestling situational slots (Bannon 2K study shape).** Categories
   keyed to the *opponent's state* — the study's core idea
   (`mhvnsnt/Bannon`, `src/data/moveset2k.ts`: 17 situational
   categories, signature/finisher meters, Paybacks, opponent-state
   vocabulary). We take the shape only: our category set, our move
   names, our numbers. STANDING and GROUND cross-reference layers 1–3;
   the layer's own slots are CORNER / ROPE / IRISH WHIP / APRON /
   DIVING / SPRINGBOARD / SIGNATURES / FINISHER / PAYBACKS / TAUNTS.

## Category map

| 2K-study category | Our layer / slot | Laura |
|---|---|---|
| STANDING | Layer 1 + 2 | 17 strikes + 4 wired grapple entries |
| GROUND | Layer 3 | 22 graph moves (both sides) |
| HOLDS | Layers 2 + 3 (submissions, clinch) | Triangle, Armbar, RNC, Tie Up |
| DIVING | Layer 4 slot | Diving Strike **wired** (fight/dive_kick); Top-Rope Dive clip-needed |
| ROPE | Layer 4 slot | Rebound Lariat **wired** (fight/lariat); rope-run context mode-needed |
| IRISH WHIP | Layer 4 slot | Mode-needed (throw clip pair on disk) |
| CORNER | Layer 4 slot | Clip-needed (wall-splat is the standing engine's nearest context) |
| APRON / SPRINGBOARD | Layer 4 slots | Kept in the format, empty, spec'd |
| SIGNATURES (5 slots) | Cross-refs into layers 1–2 | 2 filled (Spinning Back Kick, Lift Slam) |
| FINISHER + Super Finisher | Engine super + layer 3 submission | Hurricane Kicks wired; Matsuda Lock = Armbar clip (G-13) |
| PAYBACKS (1 per girl) | Data-defined ability | Second Wind (trigger + effect defined; engine hook is a TODO, not claimed) |
| TAUNTS | Her shipped intro/victory clips | On disk in laura.tres |

## Stamina — Wear & Tear pricing

Every entry in a sheet carries `stamina_cost` + `cost_class`. The pool
is the girl's Stamina × 10 (STATS_SYSTEM.md Part 3, decision 7); under
40% pool her Speed/Agility/Power scale to −15%. Prices follow the
Bannon-study fold-in (Part 6): **slams cost the most, heavy strikes
next, lights cheap** — the study's per-move StaminaCost mechanism with
our numbers:

| Class | Cost | Class | Cost |
|---|---|---|---|
| light_strike | 1 | clinch_entry | 3 |
| medium_strike | 2 | takedown | 6 |
| heavy_strike | 3 | **slam** | **8** |
| special_motion / signature | 4 | ground_pass / ground_sweep | 4 |
| air_attack | 3 | ground_transition | 3 |
| diving | 5 | escape | 3 |
| finisher_super | 6 | submission_attempt | 6 |

## Clip honesty — the status words

A sheet may only name a clip that exists. Every entry says which:

- **on_disk** — the clip is in a shipped library today (validator-proven).
- **proxy** — a real on-disk clip stands in and is named as a proxy
  (e.g. Technical Stand-Up ← `ual2/LayToIdle`, a get-up clip).
- **sheet_only** — graph data with no standing-engine input (by design).
- **mode_needed** — the clip exists; the *context* doesn't (ropes, apron).
- **data_defined** — an ability defined in data; engine hook still owed.
- **clip_needed** — no clip exists. The slot carries a `clip_needed_id`
  into the gaps list below, with an exact spec. Nothing is faked.

## Laura's filled sheet (summary)

Full data: `league/movesets/laura.moveset.json` (58 entries).
Core line: THICCness/Mass 58, Truck/Power 68, Run/Speed 79,
Shake/Agility 76, Catch/Grapple 65, Wreck/Tackle 65, Break-tackle 71.
Fighting bridge: health 850 + 58×2.5 = 995 → shipped 1000; throw
damage 150; weight 0.97.

- **Layer 1 — 17 strikes**, all on_disk, all playable today (Jin
  template adopted as her base; her grappler identity comes from
  layers 2–4).
- **Layer 2 — 6 entries.** NEW MoveData written for Laura
  (`data/moves/laura/`): **Tie Up** (6HP, →clinch), **Double-Leg
  Takedown** (236P, →guard_top), **Lift Slam** (63214P, 140 dmg, lift
  gate), **Suplex** (214P, 130 dmg) — all command grabs on the engine's
  throw clip pair. Body-Lock Takedown + Snap Down are sheet-only
  (clinch/ground contexts).
- **Layer 3 — 22 ground moves** = every grapple_graph transition she
  can be either side of. 2 carry proxy clips; 20 are clip_needed.
- **Layer 4 — 13 slots.** NEW and wired: **Diving Strike** (j.2K,
  fight/dive_kick — the same clip Mira's Lawin Drop carries) and
  **Rebound Lariat** (623P, fight/lariat). Signatures/Finisher/
  Taunts cross-reference real moves. Payback **Second Wind**
  data-defined. Top-Rope Dive, Corner Rush, Apron, Springboard
  clip-needed with specs; Irish Whip mode-needed.

## Clip gaps — exact specs

**What "a clip" means here:** a paired two-person clip set (attacker +
defender tracks, in sync), UAL skeleton (22 core bone names), root at
mat height, delivered through the one retarget route everything uses
(ANIMATION_MAPPING.md): CMU AMC → BVH via vid2anim → retarget to UAL
names; or conversion of an existing on-disk source. The CMU
all-subjects archive is on disk (`downloads/tools/CMU_allasfamc.zip`,
2,741 .amc + ASF set) — its subjects are numbered, not named, so the
first step of every G-spec is a subject-index search for
grappling/wrestling content; no subject number is claimed here because
none has been verified yet.

| ID | Move (graph transition) | Spec |
|---|---|---|
| G-01 | Knee-Cut Pass (guard_top→half_guard) | Pair, 1.2–1.8 s: top girl slices knee across the bottom girl's thigh, settles half guard; bottom girl reacts (hip turn). One-shot, mat height. |
| G-02 | Torreando Pass (guard_top→side_control) | Pair, 1.2–1.8 s: top girl grips both legs, throws them aside, circles to side control. One-shot. |
| G-03 | Scissor Sweep (guard_top→guard_bottom, defender) | Pair, 1.5–2.0 s: bottom girl scissor-sweeps; top girl posts, falls, lands in bottom girl's (now top) guard. Ends with roles swapped. |
| G-04 | Technical Stand-Up — true version (guard_bottom→standing) | Single + optional pair, 1.0–1.5 s: seated guard → posted hand → stand in base. Replaces the LayToIdle proxy. |
| G-05 | Triangle Choke (guard_bottom→submission) | Pair, 2.0–3.0 s with a hold loop in the middle: legs lock the triangle, defender arm trapped, tap/struggle end beat. Looped hold segment ≥1 s. |
| G-06 | Crossface Pass (half_guard→side_control) | Pair, 1.2–1.8 s: crossface + underhook, flatten, free the leg into side control. |
| G-07 | Underhook Sweep (half_guard→guard_top, defender) | Pair, 1.5–2.0 s: bottom girl gets the underhook, comes up on top into guard. Roles swap. |
| G-08 | Mount Transition (side_control→mount) | Pair, 1.2–1.6 s: side control → knee slide across the belly → seated mount. |
| G-09 | Knee Ride (side_control→knee_on_belly) | Pair, 1.0–1.4 s: knee up onto the belly, other foot posted, hands fighting grips. |
| G-10 | Bridge and Roll — true version (side_control→scramble) | Pair, 1.2–1.6 s: bridge into the top girl, roll through, both girls loose in scramble. Replaces the Roll proxy. |
| G-11 | Step-Over Mount (knee_on_belly→mount) | Pair, 1.0–1.4 s: step the posted leg over into full mount. |
| G-12 | Chair Sit to Back (knee_on_belly→back_control) | Pair, 1.5–2.0 s: sit back, drag the defender around, hooks in. |
| G-13 | Armbar (mount→submission) — **also the Super Finisher "Matsuda Lock"** | Pair, 2.0–3.0 s with hold loop: mount → swing leg over the head → arm extended, tap end beat. One clip fills two slots. |
| G-14 | Upa Escape (mount→guard_bottom, defender) | Pair, 1.2–1.6 s: trap arm+leg, bridge and roll into the top girl's guard. |
| G-15 | Rear Naked Choke (back_control→submission) | Pair, 2.0–3.0 s with hold loop: seatbelt → choke arm under the chin → tap end beat. |
| G-16 | Back Escape (back_control→scramble, defender) | Pair, 1.5–2.0 s: fall to the strong side, clear the hooks, scramble out. |
| G-17 | Seatbelt + Hooks (turtle_top→back_control) | Pair, 1.5–2.0 s: chest-to-back on a turtled defender, seatbelt grip, both hooks in. |
| G-18 | Breakdown to Side (turtle_top→side_control) | Pair, 1.2–1.8 s: flatten the turtle out, settle side control. |
| G-19 | Win the Scramble (scramble→standing) | Pair, 1.0–1.5 s: both loose → one girl wins the underhook race and stands in control. |
| G-20 | Scramble to Top (scramble→guard_top) | Pair, 1.0–1.5 s: both loose → one girl lands on top in guard. |
| G-21 | Guard Pull (standing→guard_bottom, defender) | Pair, 1.0–1.5 s: grip, sit and pull the attacker into guard in one motion. |
| G-22 | Whizzer Counter (clinch→scramble, defender) | Pair, 1.0–1.5 s: overhook whizzer, hip check, both girls spill loose. |
| W-02 | Top-Rope Dive (DIVING, vs GroundedFaceUp) | Single (attacker) + downed-defender reaction: climb-and-leap arc from ~2.5 m elevation onto a supine opponent, 1.5–2.0 s incl. landing. ALSO mode-needed: a roped-ring stage with a climbable corner. |
| W-03 | Corner Rush (CORNER, vs StunnedInCorner) | Pair, 1.0–1.5 s: running shoulder/clothesline into a cornered opponent + her slump reaction. Mode note: needs the cornered state in the wrestling mode. |
| W-04 | Apron Slot | Pair, 1.2–1.8 s: one girl on the apron, one in the ring, a strike/grapple exchange across the ropes. Mode note: no apron exists on any current stage. |
| W-05 | Springboard Slot | Single + reaction: rope-spring leap attack, 1.2–1.6 s. Candidate build (not a clip): sequence on-disk UAL2 NinjaJump_Start into fight/dive_kick inside the wrestling mode. |

**CONVERT (not a gap):** the Suplex already has a true paired clip
pair on disk as data — `from_repos/wh-mocap-viewer/clips/
t3-2plus4-suplex-thrower.json` + `t3-2plus4-suplex-victim.json` (the
boss's own repo). It needs format conversion into the UAL/Godot path;
until then Laura's Suplex plays the engine's throw clip and the sheet
says so.

## Named TODOs (not claimed as done)

1. **Payback engine hook** — Second Wind is data-defined. Wiring =
   a once-per-match trigger in FightManager (health crossing 30% →
   fatigue refund + dash buff). Small, but not written yet.
2. **Fatigue drain in the engine** — stamina costs are priced in the
   sheet; the standing engine does not drain a fatigue pool yet (its
   meter is the UNLEASHED/super meter). The grappling mode is where
   the pool lands first.
3. **Stamina stat line** — stats.json's 7-stat lines predate the
   Stamina decision; no girl has a Stamina number yet. Pool rule is
   set (Stamina × 10) and costs are priced, so the day the line lands
   every sheet prices itself.
4. **Ground-mode scene** — layer 3 is data + graph today; the playable
   grappling scene that walks the graph is its own build (the FiveM
   league_contact resource already implements the slam/drag-down split
   the graph's degrade rule describes).

## Presentation — where the sheet shows up on screen

Per the boss's standing rule, **no hand-built moveset screen**: when
the moveset needs a face, it rides on the screens the pulled games
already ship — 3D Fighter's own character select / menus first (its
select screen already lists fighters and their data), mixed with the
league hub. A girl's sheet is *data for those screens*, not a new
screen of its own. Hand-building is reserved for anything no source
covers, and there is nothing in this system that needs it yet.

## Giving the next girl a sheet

1. Copy the format; pick her strike template by archetype (the 8 stock
   templates in `data/moves/`).
2. Write her grapple entries as MoveData under `data/moves/<girl>/`
   (command_grab + fight/throw is the wired pattern) and add them to
   her fighter entry.
3. Layer 3 is shared — she inherits the graph; weight her sheet by
   listing her money moves first (her Signatures).
4. Fill layer 4 slots from her real clips only; spec the rest.
5. Run `tests/moveset_test.gd` (adapted per girl) before calling it
   done — the validator is the difference between a sheet and a claim.
