# STREET LEAGUE FOOTBALL — FULL MECHANICS TEARDOWN

**What this is:** an implementation-grade spec of how Street League Football
(Hues House LLC, solo dev) actually plays — locomotion, tackles, the trick
stick, Route Battle rules, builds, physics feel, presentation — written from
PUBLIC sources only: the official App Store / Google Play / Steam / itch.io
listings and their patch notes, the independent field guide at
streetleaguefootball.online, review/guide coverage, and frame observation of
publicly posted gameplay (including the boss's own TikTok screenshots of the
game, shared 2026-12-03). **No game files were downloaded, extracted,
decrypted, or decompiled.** Mechanics, rules, inputs and outcomes are design
facts, and design facts are what we implement — in our own code, in our own
words. This document extends SLF_STUDY.md (2026-12-03); everything verified
there still stands, and this doc supersedes it wherever the two differ.

**How to read the tags.** Every claim carries one:
- **DOCUMENTED** — stated in a named public source (official listing, patch
  notes, dev post, or a guide/review describing the shipped game).
- **OBSERVED** — seen in gameplay footage / the boss's screenshots. Real,
  but nobody official has put numbers on it.
- **UNKNOWN** — not publicly knowable from any source found. Never guessed.
  The full UNKNOWN list is collected again at the end.

Version spine used below (all DOCUMENTED, store patch notes): **0.1.2**
(14 Nov 2026), **0.1.3** (18 Nov 2026), **0.1.5** (25 Nov 2026), **0.2.0**
(2 Dec 2026).

---

## 1. LOCOMOTION

**The model.** Movement is physics-driven, not animation-canned: players are
rigid bodies whose runs, cuts and falls come out of the physics step
(DOCUMENTED — Steam/itch.io: "Movement that's actually physical"; physics
runs at 60 Hz, DOCUMENTED — 0.1.5 notes).

- **Move set (DOCUMENTED — itch.io feature list + store descriptions):**
  run, **wall run** (run up/along the field's walls), **juke**, **spin**,
  **stiff arm**, **hurdle**, **dive**, **hit-stick** (defense). The dev's own
  example of the ceiling: "dive 12 feet off a wall to catch a pass before
  backflip-bicycle kicking someone after the play" (DOCUMENTED — itch.io
  dev text). Wall runs change routes — a receiver can run a route *up the
  wall* (DOCUMENTED — field guide: "A wall run changes your route").
- **Cuts have a balance cost.** Players can lose their footing making plays:
  0.1.5's lot update lists "Fewer falls: steadier cuts, flips and
  backpedals" as a fix — i.e. cuts, flips and backpedals all carry a fall
  risk that the dev tunes (DOCUMENTED — App Store 0.1.5 notes). Direction
  changes are momentum events, not free turns: a cut at full speed can put
  the runner on the ground with no defender involved.
- **Backpedal is a real locomotion state** for defenders (DOCUMENTED — same
  0.1.5 note names backpedals as a tuned movement mode).
- **Juke / spin / stiff arm behaviour (DOCUMENTED — cityparkgames guide +
  itch.io):** the juke is a sharp direction change to make the defender's
  committed angle wrong; the spin rotates the carrier through contact
  pressure; the stiff arm pushes an approaching tackler off to create
  separation. All three resolve through body contact, so any of them can
  fail if the bodies don't line up — there is no "press juke, defender
  falls" script.
- **Dive** is both an offensive tool (dive for a catch, dive for the line)
  and a defensive one (DOCUMENTED — move list applies game-wide; tutorial
  has separate ball-carrier and defender chapters teaching it).
- **Sprint / stamina:** no stamina system is advertised anywhere, and the
  iofreeonline review praises the game for having "no stamina bars"
  (DOCUMENTED — review). No public source describes a sprint button, a
  sprint meter, or fatigue. Whether a dedicated sprint input exists at all
  is **UNKNOWN** — the fan field guide states plainly: "There is no
  published complete key map" (DOCUMENTED — streetleaguefootball.online
  how-to-play). Speed differences between players come from builds (see §5),
  not from a sprint resource.
- **Speed/acceleration numbers:** no top speed, acceleration curve, or turn
  rate has ever been published. **UNKNOWN** (all of them). What footage
  shows: an upright sprint with long strides on routes, and defenders able
  to run step-for-step in chase position (OBSERVED — boss's screenshots:
  corner in trail position on a go route; a defender closing downfield in
  the "how to slam" clip).

**Momentum rule of thumb (the design takeaway):** every locomotion verb
*spends* momentum or *risks* balance — cuts can drop you, dives commit you,
wall runs trade ground position for height/angle. Nothing is a free
animation. That is the feel our build has to copy.

---

## 2. TACKLE SYSTEM

- **Contact is the tackle.** There is no tackle "success roll": a defender
  brings a runner down by colliding with enough force, in the right place,
  at the right time (DOCUMENTED — Steam: "Catches, hits, jukes and dives
  come out of bodies and the ball actually colliding"). A poorly positioned
  defender lets the carrier escape (DOCUMENTED — cityparkgames guide:
  "A well-timed tackle can interrupt an opponent's run, while a poorly
  positioned defender may allow the ball carrier to escape").
- **Hit force is a real, displayed quantity.** 0.1.2 added a **hit force
  meter** (DOCUMENTED — App Store 0.1.2 notes): the game measures the force
  of a hit and shows it. Force is therefore a first-class value in their
  design, driven by mass × closing speed — the same two inputs the dev
  names in the mass rule: "Bigger bodies hit harder, and lighter ones get
  away" (DOCUMENTED — itch.io).
- **Hit-stick.** A committed, full-force defensive hit is a named move
  (DOCUMENTED — itch.io move list). It is the defense's high-risk/high-force
  option next to the ordinary wrap-up collision. Exact input: **UNKNOWN**
  (no published key map).
- **Broken tackles / trucking.** A runner can run *through* a hit and keep
  going — "truck the tackler and keep going" is a headline play in the
  store copy (DOCUMENTED — App Store). The deciding factors publicly
  named: body mass (build), and the force/angle of the contact. A runner
  with momentum and mass beats a glancing hit; a square, full-force hit
  stops her. The exact force threshold is **UNKNOWN**.
- **Dive tackle.** Dives are in the shared move list and the tutorial's
  defender chapter teaches defensive movement; a diving defender is the
  long-range, fully-committed option (DOCUMENTED that dives exist on
  defense; the dive's exact range/reach is **UNKNOWN** — no number is
  published anywhere).
- **Grapple tackles** — a tackle can become a lift/slam instead of a
  knockdown; that whole layer is the trick stick, §3.
- **Gang / assist tackles.** In 1v1 there is only one defender, so the
  question only applies to 3v3/5v5. No public source describes an assist
  or gang-tackle mechanic, a second-defender bonus, or pile-on rules.
  **UNKNOWN** — what footage of team modes shows is multiple bodies
  converging and the physics sorting it out, which is consistent with
  "no special gang system, just more bodies."
- **Late hits.** Contact after the play is physically possible — the dev
  jokes about bicycle-kicking someone "after the play" (DOCUMENTED —
  itch.io). Whether a formal late-hit *window* (a grace period where a hit
  still counts / is penalised) exists is **UNKNOWN**; no patch note or
  guide mentions a late-hit rule or penalty. Pass interference, by
  contrast, IS a called foul in 1v1 — and was deliberately softened:
  "Fair calls: no more bang-bang pass interference flags" (DOCUMENTED —
  0.1.3 notes). So: contact on a receiver before the ball arrives can be
  flagged; the exact contact threshold is **UNKNOWN**.

---

## 3. TRICK STICK

**What it is (DOCUMENTED):** the right-stick contextual skill-move system.
The dev's own TikTok caption — in the boss's screenshots — introduces the
0.2.0 grapples as "Lift Slams, new on the trick stick in the next update."
The stick's moves are *contextual*: the same input family produces
different moves depending on whether you carry the ball, defend, where the
opponent is, and how the bodies meet.

**Move list — what is publicly confirmed to exist:**

| Move | Side | Status |
|---|---|---|
| Juke | Carrier | DOCUMENTED (itch.io move list) |
| Spin | Carrier | DOCUMENTED (itch.io) |
| Stiff arm | Carrier | DOCUMENTED (itch.io) |
| Hurdle | Carrier | DOCUMENTED (itch.io) |
| Dive | Both | DOCUMENTED (itch.io) |
| Wall run | Both | DOCUMENTED (itch.io) |
| Hit-stick | Defense | DOCUMENTED (itch.io) |
| **Lift Slam** | Defense (grapple) | DOCUMENTED (0.2.0 notes + dev TikTok) |
| **Suplex** | Defense (grapple) | DOCUMENTED (0.2.0 notes) |
| "Finishes" / level-ending moves | — | DOCUMENTED as a class (0.2.0: "new level-ending moves", "bands, finishes, hats and hairstyles") — individual finish list beyond Lift Slam/Suplex is **UNKNOWN** |

**The grapples, as far as public evidence goes:**
- **Lift Slam (OBSERVED — boss's screenshot of the dev's TikTok):** the
  defender closes behind/beside the runner, wraps both arms around her
  waist/hips, lifts her fully off the ground, and drives her down. The
  frame shows the runner's feet clear of the turf, held at the defender's
  hip height, mid-lift. It starts from a *wrapped-up* tackle position —
  the grapple grows out of a tackle that has already made solid contact,
  it is not a teleport-grab from range.
- **Suplex (DOCUMENTED to exist, 0.2.0):** no public frame-by-frame or
  input description was found. Its start position, arc and landing are
  **UNKNOWN** beyond "a grapple finish in the same family as Lift Slam."
- **Level-ending:** 0.2.0 "introduces new level-ending moves" (DOCUMENTED
  — Google Play 0.2.0 summary): in the drill modes (Tackle Alley, Endless)
  a successful grapple finish ends the rep/level outright — the slam is
  not just a tackle with style, it is a terminal outcome.
- **Conditions:** publicly, a grapple needs the close, wrapped contact the
  screenshot shows. Distance/angle/speed windows, whether the runner can
  counter or escape mid-grapple, and whether builds gate who can lift
  whom (mass vs mass) are all **UNKNOWN** — no source publishes them. The
  only mass statement in print is the general one: bigger bodies hit
  harder, lighter ones get away.
- **Exact inputs:** **UNKNOWN.** No complete key map is published for any
  platform (DOCUMENTED absence — fan field guide). The game's own
  "Controls walkthrough" teaches every move in-game, one lesson at a time,
  but its contents are not transcribed anywhere public that we found.
- **Recovery frames / frame data:** **UNKNOWN.** No frame counts, startup/
  active/recovery numbers, or cancel windows exist in any public source.
  Anyone quoting SLF frame data is making it up.

---

## 4. ROUTE BATTLE — EXACT RULES

The mode our league_routebattle already mirrors; here is the verified full
rule set:

- **Format (DOCUMENTED — Steam, App Store, Google Play, itch.io, all in
  agreement):** receiver vs corner, **8 reps**, **roles swap every 2 reps**
  (so each player gets 4 reps on offense, 4 on defense — itch.io states
  "Eight reps, four on each side").
- **Win condition (DOCUMENTED — App Store 0.1.5 notes, verbatim):** "First
  to 5 wins. Tied? Sudden-death jump balls, draw after 5." So a tie after
  8 reps goes to sudden-death **jump-ball reps**; if 5 sudden-death reps
  still don't split them, the match is a **draw**. (This corrects the
  common shorthand "first to 5, OT golden rep": the OT is specifically
  jump balls, capped at 5, with a draw outcome SLF allows and most games
  don't.)
- **Scoring (DOCUMENTED — 0.1.3 notes):** "Score: points every rep" — every
  rep produces a point for one side or the other (catch = offense point,
  stop = defense point); there are no scoreless reps. First to 5 over 8
  reps is only arithmetically clean because of this.
- **The 7-yard catch rule (DOCUMENTED — 0.1.3 notes):** "a 7-yard catch
  rule ends short-route cheese" — a catch made too close to the line
  doesn't count; the route must actually go downfield (the publicly stated
  threshold is 7 yards). This is an anti-cheese rule aimed at instant
  short catches the corner can't contest.
- **Pass interference (DOCUMENTED — 0.1.3):** PI is called, but toned down
  ("no more bang-bang pass interference flags") — incidental contact
  plays on; only clear early contact is flagged.
- **The thrower:** Route Battle has exactly two player roles (WR, CB). The
  pass comes from the game (CPU QB) — in the sibling mode **500** the CPU
  QB is explicit (DOCUMENTED — SLF_STUDY), and in **Endless Duos** a
  second human throws (DOCUMENTED — Steam). For solo/online 1v1 Route
  Battle no QB role exists for either player (DOCUMENTED by the mode's
  own role list); throw timing/placement is the CPU's, tuned by the 0.1.2
  "Pro QB aiming" addition (DOCUMENTED — 0.1.2 notes).
- **The catch contest — how a rep is actually decided:**
  - **Catches are positional (DOCUMENTED — Steam, itch.io):** "A catch
    depends on where your hands are when the ball gets there, not on a
    dice roll." No catch button magnet, no catch radius stat — hands and
    ball must physically meet.
  - **Face-the-ball control (DOCUMENTED — 0.1.2 phone notes):** "Hold
    CONTROL while a pass is in the air to stay turned to the ball, then
    jump or dive. Tap CONTROL to let go." The receiver (and defender) can
    lock their facing to the incoming ball, then contest it with a jump or
    a dive. This is the core skill input of the catch contest.
  - **One-handed catches (DOCUMENTED — 0.1.2):** "The ARM button shows the
    one-hand glyph while the ball is in the air" — a dedicated one-hand
    catch attempt exists while the ball is in flight (going "up one-handed
    over a defender" is a headline play, App Store). One hand = more
    reach, presumably less security; the exact trade-off is **UNKNOWN**.
  - **Toe-tap sideline catches (DOCUMENTED — 0.1.2):** catches at the
    boundary can be kept in bounds with a toe-tap — the sideline is a
    skill surface, not a hard out.
  - **Jump balls (DOCUMENTED — mode list + OT rule):** contested high
    throws where both players go up; the whole 500 mode is built on them,
    and Route Battle's sudden death is decided by them.
  - **Diving catches (OBSERVED — boss's screenshot):** a receiver fully
    extended horizontally, ball secured in both hands, mid-dive — the
    dive extends the hands' reach at the cost of the body.
- **Field/route setup (OBSERVED — boss's screenshots):** reps run on the
  street field with orange cones marking the drill lane; the receiver
  starts at the line, the corner in press/trail position; the scoreboard
  shows the rep counter live ("REP 6 OF 8"). Route choice is free-form
  (no play-call screen in 1v1 — the receiver runs any route; CPU receivers
  "mix up their routes" on higher difficulties, DOCUMENTED — 0.1.2).
- **Difficulties & ranked (DOCUMENTED):** 4 CPU tiers — Rookie, Street
  (free), Legend, Insane (Premium); on Legend/Insane "CPUs learn how you
  play" (0.1.2). Rated online Route Battle has divisions **Iron → Hall of
  Fame** (DOCUMENTED — 0.1.2 + App Store).

---

## 5. BUILDS — THE LOCKER

- **What the Locker holds (DOCUMENTED — store listings):** body frame,
  head, hair, gear, cleats, colors, celebrations. 0.1.5 added **6 new body
  sliders** and **full face customization** ("NEW BUILDS. 6 new body
  sliders, full face customization, new hair"). 0.2.0 added a **helmet
  editor + 18 new facemasks**, bands, hats, hairstyles. 0.1.2 added helmet
  trim color and a color wheel. **Reputation** rank rewards unlock more
  gear/customization (DOCUMENTED — 0.2.0).
- **Sliders are physics (DOCUMENTED — itch.io, the single most important
  sentence in SLF's design):** "Bigger bodies hit harder, and lighter ones
  get away." Body size is mass; mass is hit power and tackle resistance.
  The build system and the physics system are one system — a "strength
  build" is literally a heavier body that wins collisions, trading away
  the lightness that escapes them.
- **The individual slider list** (names, count beyond the 6 added in 0.1.5,
  ranges, per-slider mass values): **UNKNOWN.** No public source names a
  single slider. The total slider count is also **UNKNOWN** (0.1.5 added 6
  *new* ones to an unlisted base set).
- **Named community builds (OBSERVED — boss's screenshots of TikTok):**
  the meta is real and public-facing: **"Best new strength build?"** (SLF
  clips, 2.9K likes) and the **"Holy Build"** ("This is my best build —
  Holy Build", Street baaller, 79.7K likes — the most-liked SLF build
  content in the screenshots). Both are slider recipes tuned around the
  mass/speed trade — the strength build maximises collision power; the
  Holy Build is presented as a best-of-both build. **The actual slider
  values in either build are UNKNOWN** — they live inside TikTok videos
  whose settings screens are not transcribed in any text source found.
- **How builds change outcomes (DOCUMENTED at the principle level,
  UNKNOWN at the number level):** more size → more mass → harder hits,
  harder to tackle; less size → quicker escape, weaker contact. No
  formula, curve, or per-slider weight has ever been published.

---

## 6. PHYSICS FEEL

- **Step rate (DOCUMENTED — 0.1.5):** physics at **60 Hz**, offline and
  online ("Physics at 60 Hz. Faster online and offline").
- **Nothing is canned (DOCUMENTED — every store page):** catches, hits,
  jukes, dives and trucks all emerge from body/ball collision. The cost,
  admitted in reviews, is occasional ragdoll pile-ups, limb tangles and
  awkward camera moments (DOCUMENTED — review coverage, carried from
  SLF_STUDY).
- **Ragdoll behaviour:** on big hits bodies go loose and physics-driven;
  piles form and untangle physically. There is no public description of a
  blend/active-ragdoll system, joint limits, or ragdoll duration —
  **UNKNOWN** internally; OBSERVED in footage: players crumple, roll, and
  recover to their feet without a canned get-up animation lockstep.
- **Get-up / down time:** after touchdowns and big hits in online games,
  the game **replays the play**, and the note tells you to "Skip to get
  your player back" (DOCUMENTED — 0.1.2) — i.e. a downed player stays
  down while the replay runs, and skipping the replay is what returns
  control. Exact get-up seconds: **UNKNOWN**. In live play, players who
  fall (cuts, flips, tackles that don't end the rep) get up and rejoin —
  the "fewer falls" tuning note implies falls are common enough to be a
  balance lever (DOCUMENTED — 0.1.5).
- **Player-player collision:** full body collision between all players at
  all times — that's the engine of everything above (DOCUMENTED). Teammate
  collision in team modes is on (bodies are bodies); no friendly-fire
  exemption is documented anywhere.
- **Ball physics:** the ball is a physics body. It can be **bounced off
  walls** into a teammate's hands (DOCUMENTED — Steam/itch.io: "bounce
  passes off" the walls). Throw arcs are set by the thrower's aim — "Pro
  QB aiming" was added as a tuned system in 0.1.2, including on touch
  (DOCUMENTED). **Catch radius: there isn't one** — the catch volume is
  the receiver's hands (DOCUMENTED, §4). Ball spin, wind, and drop/
  fumble rules: fumbles as a mechanic are never mentioned in any public
  source found — **UNKNOWN** (the ball coming loose in a physics pile is
  possible in footage, but no fumble rule is documented).

---

## 7. PRESENTATION

- **Fields (DOCUMENTED):** every field comes in **65 and 85 yards**
  (0.1.5). Named fields include the **Downtown Lot**, **Last Stop**
  (0.1.5), and a rooftop lot (0.1.2 fix note mentions lots on a rooftop).
  Fields are walled street lots, not stadiums — though 0.2.0 added
  **stadium fans** (DOCUMENTED).
- **Field look (OBSERVED — boss's screenshots):** full yard lines and hash
  marks on green turf; a painted end zone reading "FOOTBALL" in oversized
  block letters; orange training cones lining the drill area; chain-link
  fencing, brick city buildings (one signed "COLD STORAGE"), floodlights,
  and a big on-site video board. Night and dusk lighting variants appear
  in the community clips (rooftop field under a purple dusk sky).
- **The scoreboard (OBSERVED — boss's screenshots):** the lot's big screen
  shows the match state stadium-style: **YOU 2 — CPU 4**, **"REP 6 OF 8"**,
  a **"+ BALL"** possession marker, and a small inset picture of the field
  from above. In the second screenshot the board shows the score "2" with
  "REP 8" beneath it. The rep counter is always visible during Route
  Battle — the rep IS the clock in this mode.
- **HUD (DOCUMENTED + OBSERVED):** a **hit force meter** appears on hits
  (0.1.2). Name tags ride over the head or at the feet (0.1.2, a settings
  choice). On phones the HUD is the movable touch layout (buttons include
  CONTROL and ARM, per 0.1.2); iPad got its own sized HUD (0.1.5). During
  play the screen is otherwise clean — no stamina bar, no play-clock
  clutter in 1v1 (OBSERVED).
- **Camera (DOCUMENTED):** a broadcast-style following camera during play;
  a **Replay editor** (multi-angle, slow motion, trim, export) and a
  **Camera Studio** for tuning gameplay cameras moment by moment. Exact
  default camera height/angle/FOV: **UNKNOWN** (Camera Studio settings
  shared by players are not published as numbers).
- **Sound/presentation extras (DOCUMENTED):** the **Boombox** announcer
  with 1,000+ lines (0.2.0); music "beats that build every play" with
  separate menu/game volume (0.1.5); proximity voice chat — hold TALK near
  another player (0.1.5).

---

## 8. IMPLEMENTATION MAP — SLF mechanic → our build

Our stack: FiveM pack `builds/fivem_league_v1` — `league_routebattle`
(mode state machine + NUI HUD), `league_contact` (the tackle/grapple
resource: shared/contest.lua contest math, client measurement, server
resolution via ReportOutcome), `league_core` (roster data from roster.json),
STATS_SYSTEM.md (Mass/Grapple/Tackle formulas), MORPH_STANDARD.md (per-part
dials = our Locker).

| SLF mechanic | Our implementation | Status |
|---|---|---|
| Physics-first contact, nothing canned | GTA/FiveM native physics + ragdoll; league_contact measures real distance/closing speed/approach angle at the press and resolves server-side | BUILT (step 2) — feel tuning vs SLF is ongoing work |
| Mass = hit power ("bigger hit harder, lighter get away") | STATS_SYSTEM: Mass from body type + per-part dials; contest.lua: Grapple must beat runner Mass or the slam degrades to a drag-down; Tackle vs BreakTackle gates any stop at all | BUILT in math; per-girl stats await the boss's 8 stat decisions |
| Hit force meter | contest.lua already returns margins + crowdValue per outcome; surface a force number on the routebattle NUI HUD from the winning margin | NEEDS: small NUI addition |
| Hit-stick (committed big hit) | league_contact's timed press: PerfectRange 1.5 m = full bonus, GoodRange 2.2 m, MaxRange 3.0 m reach — timing quality is our hit-stick skill input | BUILT (as timing window; SLF's own input is UNKNOWN so ours is our design) |
| Broken tackle / trucking | contest outcome `broken`: runner wins the rep when Tackle margin fails; speed bonus capped so pace alone never beats stats | BUILT |
| Dive tackle | Client measures a diving defender's press the same way (distance at press); needs the dive input bound on the client during reps | PARTIAL — math ready, input binding is client work |
| Lift Slam | contest outcome `slam` when Grapple beats Mass with timing/speed help; plays the paired grapple (wh-mocap-viewer throw-pair data is our retarget source) | BUILT in math; paired-clip retarget is step 3 of the chain |
| Suplex | Second grapple finish selected by approach angle (behind = suplex family, front/side = lift slam family) — angle is already a contest input (WhiffAngle) | NEEDS: outcome split by angle band — small contest.lua change; SLF's own conditions are UNKNOWN so this is our design |
| Grapple escape/counter | contest `broken` covers the failed-grapple case (degrades to drag-down or break) | BUILT at rep level; mid-grapple mash-out NOT built (SLF: UNKNOWN if it exists) |
| Route Battle: 8 reps, swap every 2 | league_routebattle state machine: 8 reps, swap every 2, role-checked outcome reports | BUILT + smoke-tested |
| First to 5 | routebattle: first to 5 wins | BUILT |
| OT: sudden-death jump balls, draw after 5 | routebattle OT is currently "golden rep" (next score wins, no cap, no draw) | NEEDS CHANGE: OT reps become jump-ball reps (high throw, both contest), cap 5, then a declared draw — small server change |
| Points every rep | routebattle scores every rep to one side | BUILT |
| 7-yard catch rule | No equivalent yet — our reps end on catch/stop regardless of depth | NEEDS: minimum-depth check at the catch point in the rep resolution (needs catch-position data from the ball/catch step) |
| Pass interference (soft) | Not modelled; our contact is defender-vs-runner after the catch in v1 | DECISION: SLF flags only clear early contact; our equivalent (pre-catch contact fouls) waits on the ball/catch resource |
| Positional catches (hands, not dice) | Our catch step (chain step 3+) must use hand/ball proximity at arrival, GTA bone-position based — no catch stat roll | NEEDS: ball + catch resource (the known next build after contact) |
| CONTROL face-the-ball + jump/dive contest | Client input while a pass is in the air: hold to face the ball, jump/dive to contest | NEEDS: same ball resource; input design is ours (SLF's button names are touch-layout labels, not our bindings) |
| One-handed catch (ARM) | High-risk catch variant: more reach, lower security — a catch-attempt modifier in the catch resource | NEEDS: catch resource; numbers are our tuning (SLF's are UNKNOWN) |
| Toe-tap sideline catch | Venue-dependent: only matters on a bounded field with a marked sideline | LATER: with the venue build (league_venue is a skeleton today) |
| Locomotion: cuts risk falls, momentum matters | GTA native locomotion + our physics layer; fall risk on hard cuts is a tuning item for the physics donors (.yed work), not code we own yet | PARTIAL — native base; SLF's fall tuning is the benchmark, values are ours to tune |
| Wall runs / wall bounce passes | No walls in our current venue plan (rooftop MLO has edges, not play walls) | DECISION for the boss: SLF's identity includes wall play; adding a walled lot venue is a venue-build choice, not a contact-code change |
| Locker sliders = physics mass | MORPH_STANDARD per-part dials feed STATS_SYSTEM Mass/Power exactly as SLF's sliders feed mass | BUILT as data design; dials await stat decisions |
| Community build meta (strength / Holy Build) | Emerges from our stat system once sliders ship; nothing to code — but publish per-girl build sheets so players can theory-craft | LATER (presentation layer) |
| 60 Hz physics | FiveM/GTA physics is the host's; our contest sampling runs per-frame on the client with server validation | HOST PROPERTY — nothing to build |
| Get-up: replay plays, skip returns your player | Our version: ragdoll recovery time on the victim after a slam (contact client), no replay system | PARTIAL — ragdoll is in the slam design; a replay editor is a presentation extra, not built |
| Scoreboard: score + REP x OF 8 + possession | routebattle NUI HUD (html/hud.html) shows match state via SendNUIMessage | BUILT; matching SLF's big-screen-in-world look is a venue/presentation extra |
| Boombox announcer (1,000+ lines) | Piper TTS is on disk (pull-in wave 1); announcer lines are a content task, mapped to our Weazel News kit girls in SLF_STUDY | LATER — content, not mechanics |
| Ranked divisions Iron → Hall of Fame | Our rated ladder can copy the division names/structure as design (names are facts, not assets) | LATER — online layer |

---

## 9. THE UNKNOWN LIST (never guess these)

1. Every numeric locomotion value: top speeds, acceleration, turn rates,
   cut fall-risk percentages.
2. Whether a dedicated sprint input exists; the complete key/button map
   on every platform (officially unpublished).
3. Tackle force thresholds (what force stops vs trucks), dive-tackle
   range, hit-stick's exact input and risk profile.
4. Gang/assist tackle rules in team modes (may not exist as a system).
5. Any formal late-hit window or penalty.
6. Trick-stick directional inputs for every move, including Lift Slam and
   Suplex; grapple start conditions (distance/angle/speed windows);
   whether mass gates who can lift whom; whether a grapple can be
   countered or escaped mid-move; the full "finishes" list.
7. All frame data: startup/active/recovery for every move.
8. Locker slider names, count, ranges, and per-slider mass values; the
   slider recipes inside the community "strength build" and "Holy Build".
9. Ragdoll internals (blend model, joint limits, durations) and exact
   get-up times.
10. Fumble rules (existence unconfirmed in public sources).
11. Default camera numbers (height/angle/FOV).
12. PI contact threshold (what counts as "bang-bang" vs flagrant).

## Sources (public, read 2026-12-03/04)
Apple App Store listing + version notes 0.1.2 / 0.1.3 / 0.1.5 (via App
Store + AppsHunter + AppRank mirrors); Google Play 0.2.0 notes (via
AndroidPot); Steam store page (app 5610820); itch.io page
(streetleaguefootball.itch.io); streetleaguefootball.online (independent
field guide: modes + how-to-play pages); cityparkgames.com SLF guide;
football-games.io SLF page; iofreeonline walkthrough/review; Kotaku game
page; the dev's TikTok posts as captured in the boss's screenshots
(trick-stick/Lift Slam caption, strength build, Holy Build, Route Battle
scoreboard frames).
