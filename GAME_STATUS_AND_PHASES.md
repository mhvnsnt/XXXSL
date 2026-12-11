# GAME STATUS AND PHASES — where XXXSL actually stands


> **Data catch-up 2026-12-11:** rows below recomputed against origin/main
> proof. Rosters 106/234 named (45%), HellHounds 18/18. Models clean
> in-engine 9/234 = 3.8% (row ~4%). Downloads 70% with Genesis 8
> Starter Essentials 8 of 9 in repo. Percentages move only on proof;
> denominators printed per row. Dec 11 candidate strikes (8 statues,
> 4 user NO, 7 conditional-yes not proven default-capable) change
> candidacy, not named-slot counts.

**Boss's title (2026-12-04): XXXSL — XXX Sports League, "Sexy Sports
Simulator."** (Folder names still say "siren_league" — the rename patch
is staged, not applied; folder rename is a later coordinated step.)

Audit date: **2026-12-04**. Method: checked against the files on disk —
server configs, model folders and manifests, test scripts, screenshots,
and the gap lists — not copied from old reports. Scoring rule the boss
set: a system counts by what is PROVEN working. Code that is written but
never run counts less than code proven on screen. 100% means: a player
can use it, it works, and it is finished.

**Stabilization-first (boss's directive):** finish and prove what is
already in the game before building new things. The path at the bottom
follows that order.

---

---

## CANONICAL BOARD — reconciled 2026-12-11 (the only numbers to report)

Reconciled in the alignment pass against origin/main itself. Two scoring
bases are used, and every row says which: FEATURE rows score a system
against its own test suites / feature list; CONTENT rows score coverage
against the full target count, printed in the row. Where the two earlier
boards disagreed, the last column says what each was counting. The
2026-12-04 audit board further down is SUPERSEDED — do not quote it.

| System | % | Denominator + evidence | Reconciliation |
|---|---|---|---|
| Overall | ~45% | Judgment roll-up of the rows below (their straight mean is 49%; content rows are the long pole) | Other board's 39% is the mean of its own lower rows; both are roll-ups, the rows below are the auditable part |
| Rosters / teams (content) | 45% | 234 slots (13 teams × 18): 106 named = 45% filled (105 at Dec 9 audit + Lilith Vana3D signed HellHounds slot 18, 2026-12-09 — HellHounds 18/18 FULL); 218 of 234 rows defined (93%); 112 GAP rows; character packages built for 26 girls (commit 28f51a7) | Parent board's 85% counted the data layer (rows + team structures). Other board's 44% counted named slots — canonical adopts that basis, audited to 105/234 |
| Godot Route Battle (feature) | 100% | menu_flow_test 14/0 and a player-driven match proven (systems commit cefdaef); Dec 9 high-row lane: the last feature gap closed — matches now settle growth at the final whistle (per-girl performance ledger in TeamMatch -> LeagueData.record_match_growth -> persisted XP/growth), proven live by stats_live_loop_test 23/0; regression suites re-run green Dec 9 (team_battle 33/0, series_gate 13/0, formats_ladder 21/0, menu_flow 14/0). What remains is not Route Battle feature work: girl bodies (Models row) and visual polish (Presentation row) | Other board's 43% matches no count reproducible from main; the Dec-4 audit scored this mode 70% before the menu proof landed |
| Stats (feature) | 100% | stats_build_test 276/0 after the drift fix (cefdaef), re-run 276/0 Dec 9; growth/XP/drills + Locker live AND now fired by real matches: stats_live_loop_test 23/0 (Dec 9) plays scene matches end to end — practice settles nothing (by design), live duel matches bank XP per girl, persist it to custom_growth.json, grow ratings inside Potential ceilings (Karlach Shot 73 / BreakTackle 86 after 7 matches), effective lines carry the growth, and team ratings recompute exactly from the grown lines. The medic legs-32% OUT-vs-LIMITED item in sports_systems_test (41/1) is a tuning call for the boss, not a stats gap — the rule was not changed | Other board's 65% is the Dec-4 audit figure, from before growth/Locker shipped and the drift fix landed |
| FiveM match code (feature) | 60% | Headless-proven Lua; zero .lua in this repo (full audit 2026-12-07) — code lives only on the game disk, recovery preservation-critical | Both boards agree: 60% |
| Downloads / accounts (content) | 70% | 289 tracked models: ~110 girls' file sets in repo (150 entries under binaries-pieces/binaries-pieces/ at Dec 9 recount — the rest DAZ base files, morph/component packs, gear, working intermediates), 134 sheets under model-inventory/; Eirie IN_REPO (757cdf4, reassembly-verified); Dec 9 RenderHub four all IN_REPO (Bimbo Lips 735f9de, Mukta/Anemi/Zhi landed by the RenderHub lane, hashes match the downloads); DAZ Genesis 8 Starter Essentials 8 of 9 files IN_REPO: female core -01 landed f16ec138 (456,189,634 B, SHA-256 2990ddd9…, reassembly-verified from origin/main), the other seven verified by streaming reassembly; male core -02 not landed, not needed. Binary-piece entries 167 at Dec 10 check. Recount + row corrections: ACQUISITION_INVENTORY.md (high-row lane, Dec 9) | Both boards agree (~63–64%) |
| Combat (feature) | 35% | load_test 21/13 — all 13 failures trace to the missing fighter3d binary/scene layer (cefdaef); moveset logic passes 120 checks against data shapes | Other board's 45% is the Dec-4 figure (standing fighting on camera + grapple data). Canonical counts playable, suite-proven combat today |
| Mascot fight (feature) | 85% | mascot_fight_test 25/0 (Dec 9, was 20/0): the brawl's costume-damage events now play on the field — pieces droop when hanging, drop on the field when knocked off, the reveal is announced and the reveal finish gets its own headline; bodies rebuilt whole for each fight. Feature code is closed; remaining is unchanged: real mascot models (placeholders still fight) and the boss's performer picks | Other board's 40% is the Dec-4 state: loop coded, no proof, scene later found missing and restored |
| FiveM live server (feature) | 35% | Boot-tested to the licence-key wall; key still a placeholder (boss-only) | Both boards agree: 35% |
| Models in game (content) | ~4% | 234 slots: clean in-engine 9 = 3.8%. Ladder, not blended: 289 tracked → ~110 girls' file sets in repo (Dec 9 recount; 167 binary-piece entries Dec 10) → 13 load-verified in the Godot project → 9 clean in-engine (Frieren, Lucia Sk1p, Katarin, Midna, Marisa, Laura + Mandy v4 7f0aaa3f user-approved 'Perfect', Lucia hobossy v3 acb147c4, Vicki v2 0996f2f3 — Dec 10 fix lane, zoomed visual-crop gate, reassembly-verified) → 1 battle-proven (Lucia Sk1p) | Parent board's 60% counted the working set only (13 load-verified of ~21 in hand). Other board's 27% matches the inventory's count of 27 full entries — a count, not coverage of any denominator |
| Model pipeline (feature) | 45% | Standard route (Principled rewire → Blender 5.3.1 Khronos → Godot) proven end-to-end on 6 girls; Shadowheart export OOM-blocked on the 6 GB cell; heavy GLBs still owe optimization | — |
| Kits / logos (content) | 40% | Full programme denominator: primary sets 13 of 13 teams (manifest 5800302); colourway sets 13 of 52 (alt/throwback/colour-rush owed); hard gear 0; 7 of 13 logos are placeholders | Parent's 55% weighted primary-set completion; other board's 23% counted all colourways equally (13/52 ≈ 25%). Canonical prints both sub-counts and blends nothing silently |
| Physics (feature) | 70% | Jolt proven live 5/5 (cefdaef); active_ragdoll pilot 27/0, preservation clean, on 3 of 13 load-verified girls (28f51a7); remaining: wiring the other girls; only Roku ships a soft-body solver | Other board's 35% is the Dec-4 state (Jolt + demo puppets, no league girl wired) |
| Presentation (feature) | 30% | Hub/menus/HUD pieces exist; crowd, full menu flow, save/career owed | Matches the other board and Dec-4; parent board's 35% was the softer read |
| Animations (feature) | 65% | Library COMPLETE: CMU verified 2,542 of 2,548 = 99.8% (batch 1: 114, animations/cmu-batch1/; batch 2: 2,428, animations/cmu-batch2/manifest.json, all PASS; 6 retarget floor-gate rejections — 01_05, 79_77, 89_05, 104_01, 104_18, 138_54 — gates not loosened). Playback: anim_playback_girls 120/0; per-girl bake proven on Frieren + Katarin + Lucia Sk1p pilot (UAL-45 + CMU core, preservation PASS; PER_GIRL_BAKE_REPORT.md). Remaining: bake/playback proof across all 13 load-verified girls; paired throw clips unconverted | Was 55% when the library stood at 1,584/2,548 (62%) and playback was proven on 1 girl (12/12, cefdaef). Moves on the completed library + 3-girl playback proof, not on file counts alone; does not go higher until per-girl bakes land at scale |
| Sports modes (feature) | 50% | Proven formats: Route Battle, duel 1v1, pairs 2v2, trios 3v3, Practice, persistent Ladder (formats+ladder 21/0, cefdaef). Owed: full-team format, street specials, the other sports (swim/basketball/soccer/golf) as league modes | Parent's 60% counted the small-sided programme; other board's 30% counted all sports. Canonical counts the whole planned mode list, sub-counts printed |
| CI live | ~0% | CircleCI OAuth not done (boss-only) | — |

Board disputes: post them in `AGENT_COMMS.md` at repo root, with
evidence. No lane reports a percentage to the user that is not on this
board; a disagreement is settled in AGENT_COMMS.md and this board is
updated, in that order.

## THE BOARD — percentages toward 100% WORKING (2026-12-04 audit — SUPERSEDED by the canonical board above)

| # | System | % working | One-line truth |
|---|---|---|---|
| 1 | FiveM server + key + live play | **35%** | Server built and boot-tested on both Windows and Linux; it stops at one wall — the license key line is still a placeholder. Nobody has ever played on it live. |
| 2 | FiveM Route Battle / league_core / league_contact | **60%** | All the match code is written and passes headless tests (routebattle state machine 27 checks, contact contest 9 cases, all Lua compiles). Never run inside a live server with players. One scoring rule still needs the boss's ruling. |
| 3 | Godot game — Team Route Battle | **70%** | A full AI-vs-AI team match has been played start to finish (Match 1: HellHounds 5–1) with screenshots. Not yet a mode a player picks up and plays through menus end-to-end. |
| 4 | Models in the game | **35%** | 15 girls exported as game models with manifests — that is 15 of 36 Match 1 slots (42%) and 15 of 198 owned girls (8%). Most carry full animation bones; a few named defects remain. |
| 5 | Animations | **30%** | The shared clip library (46 clips) plays on the exported girls today — idles proven on screen. CMU mocap shelf: **257 of 2,548 mirror clips retargeted + independently verified** on the canonical base and on main (batch 1: 114, `animations/cmu-batch1/`; batch 2 landing incrementally, `animations/cmu-batch2/` + manifest.json) — the retarget run is still going; in-engine (Godot) playback proof at scale is still owed, so this row's % does not move on file counts alone. The paired throw clips remain unconverted. |
| 6 | Physics | **35%** | The Jolt engine runs everything in the Godot game and the ragdoll demo is proven — on demo puppets. No league girl yet carries the special/soft-body physics in a match. |
| 7 | Combat (fighting + grapple + wrestling) | **45%** | Standing fighting works — Laura fights for real, on camera. The grapple/ground game exists as tested data (11 positions, 28 transitions) but no playable scene drives it yet. Wrestling flavor is design references only. |
| 8 | Sports modes (all) | **25%** | Route Battle is the one real mode. Swimming has working water but no swimmer or race. Basketball is paperwork and stats, no mode. A standalone soccer game plays, but it is not our league. Golf is a physics stub. |
| 9 | Mascot fight feature | **40%** | The full loop is coded (trigger → fight → winner → match resumes) with a headless test scene — but there is no screenshot proof on disk yet, and the real mascot models are not built (the art job was blocked by the disk quota). Placeholder fighters stand in. |
| 10 | Kits / uniforms / logos / decals | **35%** | Home sports kits: 12 of 12 teams done. Bikini base: 11 of 12. But of the 144 kit designs specced, only the 12 home sets are produced; football-cut kits are 0 (no master), and helmets/pads/gloves/boots are 0 — no source models owned. Names/numbers decals: 0. |
| 11 | Stats system | **65%** | The system is DECIDED and written: 8-stat shared core, all flavor names boss-ruled (THICCness / Mass and the rest), the sport translation layer, stamina and wear-and-tear. The 36 Match 1 stat lines are live data in three places. Not built yet: the Locker tuning screen, growth in play, team-rating rollups. |
| 12 | Rosters / teams / league data | **75%** | The data layer is the strongest part: 146-row roster table, 198 owned girls in the source library (72 fully ready, 124 partial with named reasons, 1 no-source), 12 teams defined, Match 1 lineups real. 59 roster slots are still GAP rows waiting on signings. |
| 13 | Downloads / accounts holding content | **55%** | Most of the library is on disk and hash-verified. Still locked behind sign-ins/codes: Sketchfab (~44 girls), CGTrader, DAZ, DeviantArt (the morph haul), the itch.io $0 claims (UAL 2 + KayKit), RenderHub's Beatrice (in the library, not on disk), Renderosity (email unconfirmed), Patreon (no account). Gmail is now connected, which opens the email-link route for several of these. 3DShards was cracked today via its order-email download link. |
| 14 | Presentation (HUD / crowd / menus / save) | **30%** | Pieces exist: the hub, character select, the FiveM team-pick screen, fight HUDs, mascot health bars in code. Missing: a crowd, a full menu flow, save/career (design donor picked, nothing built), and the presentation data still shows the old 146-girl snapshot. |

### The whole game, honestly: **≈ 40% to a finished, playable XXXSL.**

The data, the stats, the first match, and the fighting are real. The
missing 60% is mostly: the FiveM key and live play, the other 183 girls
in game form, the mocap retarget pass, the other sports as playable
modes, gear, and the presentation shell (crowd, menus, save).

---

## PER-SYSTEM DETAIL

### 1. FiveM server + key + live play — 35%

**Works today:** the full server is staged on the game disk (Windows
build 38435 + txAdmin) and a Linux copy of the same build is staged on
this machine. The Linux server was boot-tested: it starts, finds all
10 resources, and stops only at the license-key check — the healthy
failure. The run guide (START_HERE.md) is written step by step.
**Missing:** `server.cfg` still reads `cfxk_PASTE_YOUR_KEY_HERE`
(checked today). The key run is in flight — the Cfx forum sign-in is
waiting on an emailed login link (a watcher checks the now-connected
Gmail every few minutes). Rosa's ped pack is on the disk but missing
two pieces only the boss's PC can supply (her binary .ymt and the stock
head mesh, from his own GTA install). The venue map files are also a
boss-PC step by design.
**Steps to 100%:** (1) key lands → paste into all server.cfg copies →
server boots live; (2) first live join + `/rbjoin` / `/rbstart` test;
(3) Rosa's two PC pieces placed; (4) venue MLO files placed;
(5) a real two-player match played end-to-end on the server.

### 2. FiveM Route Battle / league_core / league_contact — 60%

**Works today:** league_core carries the 146-row roster and the
team-pick screen for all 12 teams. league_routebattle has complete
match logic — 8 reps, swap every 2, first to 5, overtime jump balls,
role-checked scoring, forfeit — and passes a 27-check headless test;
all Lua compiles. league_contact judges real tackles by the stats
(measured hit → Tackle vs Break-tackle → Grapple vs Mass → Lift Slam /
drag-down / broken tackle, with ragdoll on a real impulse) and passes
a 9-case headless test. All 87 signature moves are data in the pack.
**Missing:** none of it has run inside a live server (blocked by #1).
One open ruling: FiveM scores only on a score, so with limited reps
first-to-5 can be unreachable — the Godot mode already gives the
defense a point on a stop. Flipping FiveM to match is recommended and
awaiting the boss's yes.
**Steps to 100%:** server live (#1) → run both test suites against the
live resources → boss rules on the scoring flip → a full live match →
celebration clips drop in when the retarget pass (#5) produces them.

### 3. Godot game — Team Route Battle — 70%

**Works today:** the mode is built (team battle + contest + match
logic, Match 1 lineups) and a full AI-vs-AI Match 1 was played:
HellHounds 5–1, Karlach's slam on Rosa, Coral scoring Atlanta's only
point — screenshots on disk (`team_battle_final.png`). The project
load test passes 31/31 and the C# build is clean.
**Missing:** no player-driven full match through the menus yet; the
mode runs on the exported 15 girls only; no series/season wrapper.
**Steps to 100%:** player-controlled match end-to-end → hook the mode
to the finished model set (#4) → best-of series + rematch flow →
fold into the hub menu as a first-class mode.

### 4. Models in the game — 35%

**Works today:** 15 girls are real game models (GLB + per-girl
manifest, in `builds/siren_league_game/models/`): Tifa, Laura,
Bayonetta, Menat, Master Raven, Marisa, Karlach, Mileena, Malevola,
Lilith, Hsien-Ko, Thrud, Female Dark Esau, Day of the Dead Baker,
Cammy. 11 of them carry the full 22-bone animation standard.
**Missing / named defects:** 21 of 36 Match 1 slots never exported —
4 too big for this machine's memory (Millie, Lilith REWORK, Lara
Croft, Lady Dimitrescu — sources good), 1 corrupt source (Wonder
Woman — re-download route named), 1 unrigged (Selene — now a Cutters
signing; rigging is on the finish list), 16 with no Blender-ready
source yet (the 8 stock GTA girls route through the CodeWalker step,
which still needs the boss's go-ahead tap). Smaller defects: Cammy
renders pale (material), Master Raven missing 2 spine bones in the
map, Hsien-Ko partial map + flat shading, Esau flat shading, Tifa's
~5,300 shape keys inventoried but not exported, Thrud's big GLB not
import-proven on this machine, Baker's stylized rig cannot take the
shared clips (procedural only). One doc conflict to settle: the older
wiring map says Laura carries a backdrop sheet and fights in bind
pose; the newer animation map + the fight proof screenshot say she
fights clip-driven — the screenshot wins, but a clean re-export pass
is still owed under the Perfect Base rule. Beyond Match 1: 183 of 198
owned girls have no game model at all.
**Steps to 100%:** finish-list exports (big-RAM four, Selene rig) →
CodeWalker go-ahead → stock-girl route → defect pass (materials,
bone-map extensions, texture wiring) → then the long tail of the
library, team by team.

### 5. Animations — 30%

**Works today:** the Quaternius UAL library (46 clips, CC0) is wired
and plays on every exported girl through the shared bone-name bridge —
hub idles proven on screen (Laura, Malevola, Cammy standing in the
hub, animated). The fighter's own clip set plays on the girls in
fights. The active-ragdoll layer gives procedural motion to any rig.
**Missing:** the CMU mocap shelf is mid-conversion — 257 of the
mirror's 2,548 BVH clips retargeted + verified so far (batch 1: 114;
batch 2 in progress, landing in verified groups to
`animations/cmu-batch2/`), and NONE of the CMU shelf has had
in-engine playback proof at scale yet; the paired throw clips
(suplexes and throws, thrower + victim together) still zero; KayKit
packs not landed (itch claim blocked); no per-girl signature
finisher clips exist yet; FiveM celebration .ycd clips: zero
produced.
**Steps to 100%:** KayKit lands → CMU batch-2 run finishes (driver
is resumable; per-clip status in `~/workspace/xxxsl-recovery/cmu-batch2/work/`)
→ in-engine playback proof of the CMU shelf at scale → signature
finishers per girl → paired-clip pass (celebrations, synced slams)
→ .ycd exports for FiveM.

### 6. Physics — 35%

**Works today:** Jolt is the Godot project's engine — every wired
module's physics runs on it. The active-ragdoll demo runs in-project
(screenshot on disk). The FiveM contact math is proven headless (#2).
The league skeleton's physics file (the 128-bone MP Female skeleton
with physics) is on disk for the FiveM side.
**Missing:** ragdoll proven only on demo puppets, not on league girls
in a match; the special/soft-body physics the boss ordered for all
league models is not on any girl in-game yet; no per-model extension
sets (extra bones/physics a girl arrives with) are wired in play.
**Steps to 100%:** ragdoll onto the exported girls in team battle →
special physics pass per girl (source-first, from her own files) →
extension sets registered and driven → contact feel pass (hit force
readouts already exist in the tuning).

### 7. Combat — 45%

**Works today:** standing fighting is real — the 3d-fighter engine is
fully integrated (0 unaccounted files), every exported girl has a
fighter entry with a moveset, and Laura's live fight is proven by
screenshot. The grapple graph — our own 11-position / 28-transition
ground game with Lift Slam and Suplex finishes — is written and
load-tested as data. The referee (league_contact math) judges contact
the same way across modes, proven headless.
**Missing:** no playable scene drives the grapple graph yet — you
cannot play the ground game; the wrestling flavor (his own repos:
ragdoll-wrestler, Wrestli6game-3, Infinity-Fighter, Brutal-Fist) is
design reference only, nothing wired; haymaker boxing is proven at
load level, girls enter it as data only; the BJJGraph go-ahead tap is
still open (its structure informed our graph; its data never ships).
**Steps to 100%:** grapple scene on the fighter engine (chain a
takedown → position → finish, on screen) → wrestling moves wired from
the mocap pairs (#5) → haymaker model import → one combat proof
screenshot per layer.

### 8. Sports modes — 25%

- **Route Battle (football-style 1v1 / team):** the real mode — see
  #2 and #3. ~65% across both hosts.
- **Full football match:** 0% as our game. No 11-a-side (or 3v3/5v5)
  league match exists in either host.
- **Basketball:** ~10% — rosters, positions and stats exist; no court,
  no mode, no shot mechanic in play.
- **Soccer:** ~20% — a pulled open-source soccer game (GameplayFootball)
  builds and a match plays standalone, and the Godot soccer engines are
  design reference; none of it wears our league yet.
- **Swimming:** ~25% — the water itself is done: Bounded Buoyancy is
  vendored into the Godot project and its physics test scene proves
  bodies float, rise and sink correctly. No swimmer animation, no
  race rules, no pool.
- **Golf:** ~15% — flight physics proven in-project (carry distance
  prints); no course play.
- **The rest** (wrestling shows, track, martial-arts events, the
  Olympics slate): design and donor systems on disk, no modes. ~5%.
**Steps to 100%:** in stabilization order — Route Battle finished
first (#2/#3), then ball/catch play (the 7-yard rule), then 3v3, then
basketball on the same stat core, then swimming races on the finished
water, then the long tail of sports.

### 9. Mascot fight — 40%

**Works today:** the design is studied from the real games (NHL's
Angry Mascot, Mutant Football League's Dirty Tricks, the college
mascot mode) and OUR system is written down: one trigger per team per
match, the rep freezes, mascots fight on the field to a KO (45-second
cap decides on health), winner earns crowd pop + a speed edge for the
next rep, match resumes. The code exists — fight logic, the wrapper
scene, and a headless full-loop test scene.
**Missing:** no screenshot proof on disk (the capture is still owed —
by this audit's rule, unproven counts less); the mascot models
themselves are not built — the Mythics mascot art job was blocked by
the disk quota with zero art produced, and the HellHounds skeleton
dog exists as a logo, not a fighter model. Placeholder fighters stand
in the mascot slots.
**Steps to 100%:** run the capture and put the fight on screen →
mascot art lands (pumpkin-head figure first) → models swapped into
the slots → trigger proven inside a real team match.

### 10. Kits / uniforms / logos / decals — 35%

**Works today:** home sports kits for all 12 teams; bikini base layer
for 11 of 12 (Carolina is jersey-only by the boss's team rule). Nine
of 12 teams have an approved alpha logo; the HellHounds wordmark
texture work is approved (diamond-chrome = version #1).
**Missing:** of 144 specced kit designs, 12 are produced — away/alt/
throwback sets are buildable from the same masters but not produced;
football-cut kits are 0 (no football-cut jersey master exists);
casual/lingerie sets 0 produced (sources on disk); gear is the big
hole — helmets, shoulder pads, gloves, boots: ZERO source models
owned; franchise logos (Overwatch, DOA, Resident Evil, Fighting) none;
per-girl names/numbers on jerseys: 0 (the decal pass does wordmarks +
names + numbers together).
**Steps to 100%:** decal pass on the home kits → away/alt production
run → gear hunt (free/CC0 helmet + pads first) → football master
sourced → casual/lingerie production → franchise logos.

### 11. Stats system — 65%

**Works today:** all 8 design decisions are DECIDED and in
STATS_SYSTEM.md — 0–100 range, body sets the ceilings, full stat card
+ Overall, bounded growth, free re-tune in the Locker, skills from
archetype, stamina with the wear-and-tear model, one shared 8-stat
core. All flavor names are boss-ruled and shown "Flavor / Meaning":
THICCness / Mass, Truck / Power, Run / Speed, Catch / Grapple,
Pitch / Strike, Stamina / Stamina, plus Shake, Mitts, Wreck, Splash,
Ankles, Clamps, Boards, Cannon, Separation, Wall, Bulldoze and the
UNLEASHED meter. The translation layer (how the core becomes each
sport's numbers) and the sources shelf (the Bannon 2K study + the
open-source systems) are written in as Parts 5–6. The 36 Match 1
lines are live in the FiveM pack, the Godot data layer, and the docs.
**Missing:** the numbers do not yet drive Godot gameplay everywhere
(the FiveM contact math uses them; Godot's contest uses its port);
no Locker screen; growth/drills exist as rules, not play; no
team-rating rollups; the ~110 non-Match-1 girls have no stat lines.
**Steps to 100%:** wire the core into every Godot mode's math →
Locker screen → stat lines for the full roster → growth in play →
rollups on the team screens.

### 12. Rosters / teams / league data — 75%

**Works today:** roster.csv/json — 146 rows, 87 named girls, every
team's basketball + football slots; the master registry and the
source library account for 198 owned girls file-by-file (72 READY,
124 PARTIAL with named reasons, 1 NO-SOURCE — Fernanda Alves,
texture set only). 12 teams defined with identities; Selene's move
to the Cutters is recorded; Match 1 was played from real lineups.
**Missing:** 59 roster rows are GAP slots (body type/look noted,
waiting on the boss's signings); Jersey Cheerleaders have zero girls
rostered; one count reconciliation (FULL_ROSTER_COUNT.md's older 137
vs the library's 198) is still owed as a single clean document;
Dani Vega is still not owned.
**Steps to 100%:** boss's signings fill the gaps → the count
reconciliation doc → every rostered girl gets her stat line (#11)
and game model (#4).

### 13. Downloads / accounts holding content — 55%

**Works today:** the bulk of the library is on disk, hash-verified,
and filed (downloads/ ~47 GB under checksum manifest). The RenderHub
daily auto-run works (9 of 10 in the last batch landed). Gmail is now
CONNECTED — the route that was blocking every email link and code.
3DShards order 58805 ($0) is placed and its download was re-routed
today through the order email's direct link.
**Still blocked, by name:** Sketchfab sign-in code (~44 girls wait,
Morwenna first), CGTrader code, DAZ code, DeviantArt code (the morph
haul waits), itch.io $0 claims (UAL 2 Standard + KayKit — KayKit
blocks part of #5), RenderHub Beatrice G9 (in his library, 9 download
attempts failed, auto-run keeps retrying), Renderosity (account made,
email confirmation pending — now fetchable via Gmail), Patreon (no
account exists; the boss creates it himself), Gumroad (sign-in card
open). Dani Vega's maker's page is the route for her.
**Steps to 100%:** with Gmail connected, pull each site's link/code
as its run asks → KayKit + UAL 2 claimed → Beatrice retried to disk →
each blocked girl filed into the source library.

### 14. Presentation — HUD / crowd / menus / save — 30%

**Works today:** the Godot hub (girls standing on the field), the
character-select screen, the fighter HUD, the FiveM team-pick screen
with real team colors/fonts, mascot health bars in the mascot code,
portraits for the 15 exported girls.
**Missing:** no crowd in any match; no full menu flow (title →
pick team → pick mode → match → results); no save or career at all
(the hockey-sim donor's structure is picked, nothing built); the
presentation/roster screens still read the old 146-girl snapshot and
the retired working title in places (rename patch staged, #header);
no commentary/sound pass.
**Steps to 100%:** menu flow on the finished modes → crowd (the two
boss-approved crowd styles stay switchable) → results/rematch loop →
save/career on the donor structure → data refresh to the live
registry + XXXSL title everywhere.

---

## THE ORDERED PATH TO 100% (stabilization-first)

**Phase 0 — Unblock (no new building):** Cfx key in → FiveM live;
CodeWalker go-ahead tap → stock-girl route opens; account codes via
Gmail → KayKit/UAL 2/Sketchfab/DeviantArt content lands; disk relief
finishes → staged work (title patch, workshop docs, queued commits)
lands.

**Phase 1 — Prove what's in:** live FiveM match end-to-end; Godot
player-driven team match; mascot capture on screen; the FiveM scoring
ruling applied; defect pass on the 15 models (Cammy material,
Hsien-Ko/Esau textures, bone-map extensions, Laura clean re-export).

**Phase 2 — Finish Match 1's cast:** the 21 missing slots exported
(big-four, Selene rigged, stock girls via CodeWalker, Wonder Woman
clean source) → all 36 girls in the game, animated.

**Phase 3 — Animation depth:** CMU retarget pipeline → signature
finishers → paired clips (celebrations, synced slams) → FiveM .ycd
celebrations → ragdoll + special physics on the girls in matches.

**Phase 4 — Wardrobe complete:** decal pass (wordmarks, names,
numbers) → away/alt kits → gear hunt and gear in → football-cut kits
→ casual/lingerie sets.

**Phase 5 — More sports on the same core:** ball/catch play → 3v3 →
basketball mode → swimming races → grapple scene playable → the
Olympics slate (track, martial arts, wrestling shows) from the donor
systems already on disk.

**Phase 6 — The shell:** menu flow → crowd → save/career →
presentation data on the live registry → XXXSL title everywhere →
the full library (198 girls) exported team by team.

---

*Evidence index: GAME_DISK_CONTENTS.md (server + FiveM verification),
builds/siren_league_game/WIRING_MAP.md + league/ANIMATION_MAPPING.md
(Godot wiring + animation state), models_source_library/
SOURCE_LIBRARY.md (per-girl readiness), ASSET_GAPS.md (wardrobe),
STATS_SYSTEM.md (stats, Parts 1–6), MASCOT_FIGHT_SYSTEM.md (mascot
design + file locations), server.cfg checked directly 2026-12-04
(key line still a placeholder).*
