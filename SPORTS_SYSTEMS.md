# SPORTS SYSTEMS — the league layer around every sport (ledger, 2026-12-04)

Boss's order: for EVERY sport, the full surrounding systems — ranks,
stats, scoring, standings, fields/venues, announcers, coaches, medics,
mascots, cutscenes — pulled ready-made first, wired, proven. **Crowds
are parked by the boss's word: arenas may be empty; nothing here spends
effort on audiences.**

Everything below lives in the Godot project at
`builds/siren_league_game/league/systems/` unless noted. Formats live in
`sports_systems.json`; engines are small GDScript classes any mode can
call. **No second stats system exists**: ratings always derive from the
one decided core (STATS_SYSTEM.md / `league/data/stats.json`).

## What was wired this pass

| System | File(s) | What it does |
|---|---|---|
| Per-sport config | `league/systems/sports_systems.json` | Scoring, rank/ladder, venue spec, season format, records kept — for football, basketball, soccer, swimming, fighting, boxing, BJJ, wrestling, mascot fights, golf, skate |
| Season / standings / records / ladders | `league/systems/season.gd` (`LeagueSeason`) | Round-robin schedule, results, standings with per-sport points + tiebreaks, per-girl records book, fight-family title ladders, playoff bracket seeding |
| Medic (Wear & Tear) | `league/systems/medic.gd` (`LeagueMedic`) | STATS_SYSTEM decision 7 as code: fatigue pool, per-move-class drain prices, under-40% scaling, per-part durability, between-match recovery, new-day refill, and THE medic check — CLEARED / LIMITED / OUT (one match; no permanent injuries in v1) |
| Coach function | `league/systems/coach.gd` (`LeagueCoach`) | Play-calling that bends with score/clock/morale, substitutions driven by medic state, per-sport timeouts, morale drift. Systems only — a sideline figure, when shown, is an existing roster model; **no male models were fetched (boss's rule)** |
| Announcer | `league/systems/announcer.gd` + `announcer_lines.json` (`LeagueAnnouncer`) | Event-driven callouts (intro, big play, KO, goal, submission, substitution, medic-out, rank-up, result) for all 9 league sports; captions via signal (scenes show them with their own presentation — no hand-built screens); voice via Piper TTS when present, caption-only otherwise |
| Cutscenes | `league/systems/cutscene.gd` + `cutscenes.json` (`LeagueCutscene`) | Sequencer for intro face-off, KO beat, victory celebration, rank-up/belt moment — assembled ONLY from clips verified on the UAL shelf (Idle_Loop, Dance_Loop, Hit_Head, Death01, Sitting_Idle_Loop, Interact); stand-in clips are marked `stand_in` in the data, never passed off as purpose-made |
| Facade | `league/systems/league_systems.gd` (`LeagueSystems`) | One door: config lookups + factories for the engines above |
| Mascot costume layer | `league/mascot_fight/costume_damage.gd` + patched `mascot_brawl.gd`; registry extended | See the mascot section below |
| Tests | `tests/sports_systems_test.gd` | Headless logic test: season math, medic prices/clearance, coach calls/subs/timeouts, line-bank + preset integrity, costume stages/reveal/KO-not-gated |

## Announcer voice — proof and one honest wrinkle

Piper (MIT) is the voice. The C++ release binary's bundled espeak data
**crashes in this environment** ("Phonemes must be one codepoint") —
proven on two builds' worth of attempts. The Python `piper-tts`
package (same Piper, matched data) **works**: it synthesized the proof
line *"Welcome to the ring! Laura Matsuda against Karlach — let's go!"*
to a clean 5.1 s WAV (`league/systems/announcer_proof.wav`, 22 050 Hz).
`LeagueAnnouncer` calls a `piper` command in `~/workspace/tools/piper/`
(the land script installs the Python package + voice there) and falls
back to captions alone when it's absent.

## Mascots — costume destruction (boss's ruling, 2026-12-04)

A mascot is a **costume with a girl underneath** — a separate performer
cast, never league girls. The brawl now carries a destruction layer
(`MascotCostumeDamage`, wired into `MascotBrawl.tick`):

- **Staged damage per piece**, tracked like Wear & Tear parts: every hit
  works on the outfit — head / body / accessory pieces move
  INTACT → LOOSE → HANGING → OFF, with events the scene plays (the named
  piece mesh hides/detaches). Signature (heavy) swings find the head —
  that's how helmets come off.
- **Costume integrity %** (head 30 / body 50 / accessories 20) is the
  HUD number, the costume's fatigue pool.
- **Two win paths, both always live:** (1) straight KO on HP — the
  original rule, never gated on costume state; (2) **reveal finish** —
  knock the head and body pieces off to reveal the performer, then
  finish her (revealed performers take ×1.5 finish pressure; 200 ends
  it, `win_by = "reveal"`). Stripping is an option, never a requirement;
  the 45 s decision still reads HP.
- **Performer slots:** every mascot entry carries
  `costume.performer = {status: "PLACEHOLDER — boss picks the
  performer", model: ""}`. The reveal uses the team's confirmed
  performer model once the boss picks her; until then the slot stays a
  named placeholder and the reveal event carries the placeholder data.
- **Registry:** `modules/fighter3d/data/mascot_roster.json` now holds a
  `mascot_slots` entry for **all 16 named teams/squads** (the original
  12 + Cleveland Cutters, New York Nightshades, Las Vegas Vixens,
  Chicago Bimbos, The Moonblades). Decided: Pumpkin Head (Mythics),
  Bones (HellHounds) — both with full costume piece specs; Jersey
  Cheerleaders' pink devil is a decided concept, model not built. The
  other 13 slots are marked **BOSS DECIDES**. Announcer bank gained a
  `mascot_in` callout for the run-in.

## Per sport — HAVE / WIRED NOW / STILL MISSING

- **Football (American).** HAVE: Route Battle team mode + league_contact
  (plays, contact, stat feed). WIRED: full scoring table (TD 6/FG 3/
  safety 2/PAT), division standings + power rankings, 120 × 53.3 yd
  venue spec, coach + medic + announcer banks. MISSING: the full-game
  mode itself (other lane), names/numbers decals, gear models (known
  gaps, ASSET_GAPS.md).
- **Basketball.** HAVE: data only (roster/stats translation). WIRED:
  FIBA court spec (28 × 15 m), scoring, standings, stat-leader ladders,
  coach timeouts (6), announcer bank. MISSING: the playable mode itself
  (build lane, unchanged from the status board).
- **Soccer.** HAVE: GameplayFootball plays (Unlicense); GRF (Apache-2.0)
  as the rules/scenario reference. WIRED: 105 × 68 m pitch spec, table
  points (3/1/0) + GD tiebreaks, Golden Boot/Glove ladders. MISSING:
  our league teams playing inside it (integration lane).
- **Swimming.** HAVE: Bounded Buoyancy wired + proven (4/4 physics
  checks, modules/swimming). WIRED: long-course pool spec (50 × 25 m,
  8 lanes), meet points, qualifying-tier ranks (Club → Sectional →
  National → Elite cuts), records board, record-swim announcer +
  rank-up cutscene flow. MISSING: strokes/race mode on top of the
  buoyancy (build lane).
- **Fighting.** HAVE: 3D Fighter fully integrated + the retarget
  bridge. WIRED: title ladder (champion + contenders by wins/finishes/
  damage), fight-card season records, KO announcer calls, intro
  face-off + KO + victory cutscene presets on its own ring/HUD.
  MISSING: nothing structural in this layer.
- **Boxing.** HAVE: Haymaker integrated. WIRED: its own title ladder
  (separate belt from fighting), KO calls, records. MISSING: nothing
  structural in this layer.
- **BJJ.** HAVE: grapple graph upgraded (14 positions / 70 transitions
  / 21 finishes, BJJGraph-checked) + belts decided (BJJ_GI_SYSTEM.md).
  WIRED: IBJJF-shape points in config, gi/no-gi records split, mat
  venue spec, submission callouts. MISSING: gi-only techniques unlock
  when the gi attire ships (attire lane); the ground-game clips
  (CLIP-NEEDED list in the moveset work).
- **Wrestling.** HAVE: boss's Wrestli6game-3 data model + ragdoll lab +
  Bannon 2K study folded into STATS_SYSTEM Part 6. WIRED: pro scoring
  (pin/submission/count-out), title ladder, amateur points table
  recorded (folkstyle shape). MISSING: amateur wrestling has NO open
  base anywhere (SPORTS_SYSTEMS_PULL.md) — it stays the one true
  hand-build lane, on Jolt + the grapple graph.
- **Mascot fights.** HAVE: the full loop as built (one trigger per
  team per match, brawl, +3 crowd pop, +12% next-rep momentum).
  WIRED: costume destruction + reveal finish + all-team slots (above).
  MISSING: official mascot models (primitive builds stand in, recorded
  in the registry), 13 mascot decisions + all performer picks (boss).
- **Golf / skate (extras).** openfairway and the Breakbones build carry
  their own scoring; config rows recorded so the league layer can see
  them. Exhibition only until the boss promotes them.

## Provenance (what came from where)

| Piece | Source | License / terms |
|---|---|---|
| Season/playoff structure | junior-hockey-sim (boss's shelf) — pattern donor, no code ported (Java → our GDScript) | MIT |
| Soccer rules/pitch reference | GameplayFootball; Google Research Football | Unlicense; Apache-2.0 |
| Water under swimming | Bounded Buoyancy (already wired) | MIT |
| Fight presentation flow | 3d-fighter + haymaker (already integrated) | MIT / CC BY 4.0 family |
| Voice | Piper TTS + en_US-amy-medium voice (rhasspy) | MIT; voice per piper-voices terms |
| Grapple completeness check | BJJGraph (reference only — data never copied) | PolyForm Noncommercial |
| Wrestling design study | boss's own repos (Wrestli6game-3, ragdoll-wrestler, Bannon study files) | boss's own |
| Commercial games (EA/2K/WWE) | system DESIGNS studied from public sources only (already in STATS_SYSTEM.md) | no code/files, ever |

## Honest state of proof

- Voice pipeline: PROVEN on this machine (the WAV above).
- Logic: `tests/sports_systems_test.gd` covers the engines end to end;
  its headless run is queued for a quiet RAM window (the box was running
  two Blenders + two Godots for sibling jobs during this pass) — it is
  NOT yet a passed run, and nothing here claims it is.
- In-match proof (announcer lines firing inside a live bout, a medic
  OUT changing a lineup, a costume reveal on screen) lands with the
  modes' own proof passes; the systems are built to be called, and the
  test asserts the calls behave.
