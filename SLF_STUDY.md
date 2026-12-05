# STREET LEAGUE FOOTBALL (SLF) — SYSTEMS STUDY

**What this is:** a design-template study of the game in the user's screenshots
(Street League Football, by Hues House — a solo developer), written from PUBLIC
sources only: the App Store / Google Play / Steam / itch.io pages, the dev's own
update notes, and review coverage (read 2026-12-03). **No game files were
downloaded, extracted, decrypted, or ripped** — SLF is a closed commercial game
and stays study-only. What we take from it is *how it is designed*, never its
code or assets.

**Update (2026-12-03):** the implementation-grade mechanics teardown now
lives in **SLF_MECHANICS_FULL.md** — locomotion, tackle system, trick stick,
full Route Battle rules, builds, physics feel and presentation, every claim
tagged DOCUMENTED / OBSERVED / UNKNOWN, plus an implementation map onto our
FiveM pack. It supersedes this study wherever the two differ (notably the
Route Battle OT rule: sudden-death jump balls, draw after 5). Everything
verified here still stands.

**The game in one line:** arcade American football on small walled street
fields where *nothing is canned* — every catch, tackle, juke and dive comes out
of rigid-body physics: players' bodies and the ball actually collide.

Platforms: iOS + Android (free download, launched Oct–Nov 2026), PC via itch.io
($5.99, includes a future Steam key), Steam Early Access "coming soon"
(fully playable build described: 1v1, Endless, 3v3, Kickoff Return, 500,
5v5 in beta). Cross-play PC ↔ mobile via Epic Online Services. Engine: **not
officially stated in any public source found** — do not assume one. Physics
runs at 60 Hz (App Store update notes).

---

## 1. Core systems

### Physics-first play (the whole game)
- Catches are positional: a catch happens only if your hands are where the
  ball is when it arrives — no dice roll, no catch button magnet.
- Mass matters: "Bigger bodies hit harder, and lighter ones get away."
  Body size is a gameplay stat, not just a look.
- Moves are physical: wall runs (fields have walls you can run along and
  bounce passes off), jukes, spins, stiff arms, hurdles, dives, hit-sticks.
- Known cost of the approach (from reviews): occasional ragdoll pile-ups,
  limb tangles and awkward camera angles in crowded plays; online physics
  desync spikes. Physics chaos is the fun AND the bug list.

### The trick stick + grapples (the fighting layer)
- The dev's own TikTok (in the user's screenshots) calls the right-stick move
  system the **"trick stick"** — contextual skill moves on the stick.
- Update 0.2.0 (2 Dec 2026) added **Lift Slam and Suplex grapples** ("Lift
  Slams, new on the trick stick in the next update"), level-ending finish
  moves, a helmet editor + 18 new facemasks, and a "Boombox" announcer with
  1,000+ lines.
- So a tackle can become a *grapple*: pick the runner up and slam her. This
  is the closest any shipping football game gets to our tackles + fighting.

### Player build system (the Locker)
- "Build your baller": body frame, head, hair, gear, cleats, colors,
  celebrations. Update 0.1.5 added **6 new body sliders** and full face
  customization.
- Community meta already exists around builds ("Best new strength build?",
  "Holy Build" — both in the user's screenshots): players tune body sliders
  for strength vs. speed, exactly like a fighting-game stat spread.
- Body sliders change physics (mass → hit power), so the build system and
  the physics system are the same system.

### Modes
- **Route Battle 1v1** — receiver vs corner, **8 reps**, roles swap every 2
  reps; first to 5 wins, sudden-death jump balls on a tie. Rated/ranked
  online with a leaderboard; also CPU (4 difficulties) and local 2-controller.
  **The screenshots' "REP 6 OF 8" is this mode's rep counter.**
- **Tackle Alley** — carry the ball down a long city alley through a lane of
  tacklers, or play the defender and put the runner down. Free tier = 1
  tackler; Premium adds more.
- **Endless** — keep a run going vs escalating CPU; three strikes and out.
  Play offense, defense, or a single role (receiver / defender / RB / QB).
  Global leaderboards. **Endless Duos** = 2-player online, one throws, one catches.
- **3 ON 3** — the main team mode: kickoffs, offense + defense, four
  3-minute quarters, running clock. **5 ON 5 in beta, 7 ON 7 in testing,
  11 ON 11 the stated goal.**
- **500** — CPU QB throws jump balls; everyone contests; every catch scores.
- **Kickoff Return** — 3-tap kick (start / power / contact), you aim it.
- **Online Lots** — up to 6 players on one shared street field ("like
  showing up at the park"): run 1v1 lines, start a 3v3, play Ball Hog /
  King of the Alley, or set up **Custom Reps**; private lots by join code;
  CPU fills empty 3v3 seats.
- **Run the Streets** — career mode announced (start as a kid, climb the
  neighborhood ranks, choices shape your player).

### Practice / drills (the "reps" structure)
- **Tutorial:** 5 chapters — ball carrier, defender, receiver, quarterback,
  then a final Tackle Alley test. Re-enterable any time, per chapter.
- **Controls walkthrough:** every move, one lesson at a time.
- **Drills:** Routes + QB, Quarterback, Free Run, Tackle Alley, Kickoff
  Return. The rep-based drill loop (do a rep, get scored, next rep) is the
  game's teaching AND its ranked core (Route Battle is literally reps).

### Camera, replay, controls
- **Replay editor:** rewatch any play from new angles in slow motion, trim,
  export clips straight from the game.
- **Camera Studio:** tune the gameplay cameras moment by moment and share
  the settings with the dev.
- Controls: built for a controller (Xbox/PlayStation/Switch button icons);
  keyboard + mouse work. Mobile: landscape touch controls with a layout
  editor to move every button; controllers supported.
- Presentation: big stadium-style scoreboard on the street field (the
  screenshots show YOU 2 – CPU 4, "REP 6 OF 8"), announcer lines (Boombox).

### Monetization
- Free download with real content: tutorial, 1-tackler Tackle Alley, QB
  practice, Route Battle vs Rookie/Street CPU, replay editor, 3 Endless
  runs + 2 games of 3v3 per day, unlimited rated 1v1 online.
- **One Premium purchase** (about $4–6 depending on platform; itch build
  $5.99) unlocks unlimited Endless + 3v3, the rest of practice and online,
  more Tackle Alley defenders, Legend + Insane CPU. No ads/gacha reported.
- Community friction point (reviews): daily play limits and some online
  features behind the paywall.

---

## 2. What maps onto OUR league (women's football, tackles + fighting)

| SLF system | Our league version |
|---|---|
| Physics-first tackles, mass = hit power | Core of our football: our 4 body types (Slim / Athletic-Buff / Curvy-Thick / Heavy-Fat) become real physics stats — Brick hits harder, a petite slips tackles. Our per-part morph standard (MORPH_STANDARD.md) feeds the same body-slider idea SLF's Locker proves players love. |
| Trick stick + Lift Slam / Suplex grapples | Our fighting layer: tackles that become grapples and slams. This is the design proof that "football + wrestling moves" works as one control scheme — the exact fantasy of the league (and of Bannon). |
| Route Battle reps (8 reps, swap every 2) | 1v1 tryout/duel mode: receiver vs defender over reps — a perfect showcase format for individual girls and for settling roster spots. Also the cheapest mode to build first (2 players, one field). |
| Tackle Alley | A drills mode for our runners vs a lane of defenders — doubles as the physics stress-test for tackle tuning. |
| Endless (3 strikes, role-locked runs) | Arcade ladder for single-player: play one girl/role (QB Karlach, a runner, a defender) against escalating CPU. |
| Locker body sliders + face customization | Validates our whole build: per-part dials, face-swap, swappable parts. SLF shows players *want* build-crafting in a physics football game and will theory-craft "strength builds." |
| Small walled street fields, 65/85 yd | Our football doesn't need a stadium sim: small fields, walls in play, 3v3 → 5v5 → 7v7 growth path. Matches our current roster reality (football is 7v7 + 1 sub until more A girls). |
| Replay editor + Camera Studio | Cutscene/highlight tools: our clothed-cutscene outfits (e.g. Mai's selectable attires) and showcase renders want exactly this — slow-mo multi-angle replays of big hits. |
| Free tier + one Premium unlock | Monetization template if the league ever ships: generous free core, one unlock, no gacha. |
| Boombox announcer (1,000+ lines) | Our announcer role (Weazel News kit girls) gets a job description: rep-by-rep commentary lines. |

**What SLF does NOT give us:** women's roster/characters, basketball, a
nude/bikini layer system, modding of any kind (closed game, no mod support
stated), and any code or assets. It is the *feel* benchmark and the mode
blueprint — nothing more. Our girls, physics (special/jiggle), mocap and
morph systems plug into a base we control (see BASE_GAME_RESEARCH.md).

**Design warnings from SLF's own reception:** (1) pure physics tackling
sometimes reads as clumsy — budget tuning time for tackle feel; (2) online
physics desync is real — single-player/local first; (3) players asked for a
simpler hit-stick option alongside the trick stick — offer both skill and
simple tackle inputs.

Sources (public, read 2026-12-03): Apple App Store listing + update notes;
Google Play via AppBrain/AndroidPot; Steam store page (app 5610820, Early
Access description + mode list); itch.io page (streetleaguefootball.itch.io);
iofreeonline walkthrough; the dev's TikTok posts shown in the user's
screenshots ("Lift Slams, new on the trick stick in the next update").
