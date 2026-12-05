# STATS SYSTEM — how the league's numbers work

Written 2026-12-03, boss's order: figure out the stats, based on how Street
League Football (SLF) does its stuff. Part 1 is what SLF does — from public
sources only (the study in SLF_STUDY.md). Part 1B is how the big real games
do stats, per sport (added 2026-12-04). Part 2 is OUR stat block, built
from our own assets: the 4 body types, the height scale, and the per-part
dials from MORPH_STANDARD.md. Part 3 is the 8 decisions — **DECIDED
2026-12-04** on the boss's direction: not invented, based on the actual
stat systems of the real games in Part 1B, fitted to our canon. Part 4 is
the street/arcade flavor study (Blitz / NFL Street / XFL) for stat NAMING
— the names themselves stay the boss's call. Part 5 is the
TRANSLATION LAYER (boss's design, 2026-12-04): the one core is the girl
herself, and every sport's stat set is derived from it. Part 6 is the
sources shelf: the boss's own Bannon 2K study files and the open-source
stat systems already on disk in from_repos/, and what we took from each.

Plain words all the way through.

---

## PART 1 — HOW SLF DOES IT

### What is KNOWN (from the game's own store pages, update notes, and reviews)

- **There are no dice rolls.** A catch only happens if the receiver's hands
  are where the ball is when it arrives. No catch button pulls the ball in.
  So "catching" in SLF is not a number — it is hand position + timing,
  done by the player.
- **Body size IS a stat.** The game's own words: "Bigger bodies hit harder,
  and lighter ones get away." A bigger body has more mass, and mass is what
  makes a hit land hard. A lighter body gets away because she is quicker
  and harder to pin down.
- **The build screen (the Locker) sets the body.** Body frame, head, hair,
  gear, cleats, colors, celebrations. Update 0.1.5 added **6 new body
  sliders** and full face changing. Turning the sliders changes the body,
  and changing the body changes the physics — more size = more mass =
  harder hits. The build screen and the physics are the same system.
- **Players already tune builds like stats.** The community talks about a
  "strength build" and a "Holy Build" — that means players slide the body
  bigger for hitting power, or smaller for speed, the same way players
  spread points in a fighting game. Nobody published the exact numbers —
  the tuning is done by feel, through the sliders.
- **Moves are physical, not animated tricks.** Wall runs, jukes, spins,
  stiff arms, hurdles, dives, hit-sticks — all come out of bodies and the
  ball really colliding. Physics runs at 60 Hz (60 steps a second).
- **The trick stick is the skill-move stick.** Right stick = skill moves.
  Update 0.2.0 (2 Dec 2026) added **Lift Slam and Suplex** on the trick
  stick — a tackle can turn into a grapple: pick the runner up and slam
  her down. These are level-ending finish moves.
- **Modes are built on REPS.** Route Battle 1v1: receiver vs defender,
  **8 reps**, the two swap jobs every 2 reps, **first to 5 wins**, tie goes
  to sudden-death jump balls. It is ranked online with a leaderboard, and
  vs CPU it has 4 difficulty levels. Tackle Alley: carry the ball down an
  alley through tacklers (1 tackler in the free tier, more in Premium).
  Endless: keep a run alive, **3 strikes and out**, can lock to one role
  (QB / receiver / RB / defender). 3v3 is the main team mode: four
  3-minute quarters, running clock. 5v5 is in beta, 7v7 in testing, 11v11
  is the goal. 500: the QB throws jump balls, every catch scores.
  Drills work the same way: do a rep, get scored, next rep.
- **Celebrations are part of the build.** Picked in the Locker like gear —
  style is part of the character, same shelf as the body sliders.

### What is NOT publicly known (we do NOT guess these)

- SLF has never published a stat sheet: no list of attributes with numbers,
  no slider ranges, no formula for how much mass a slider adds or how hit
  power is worked out.
- There is no public sign of RPG-style numbers (no public "Speed 82,
  Strength 90" cards). As far as anyone outside can see, SLF's "stats"
  live inside the body and the physics, not on a numbers screen.
- A career mode (Run the Streets — start as a kid, climb the ranks) is
  announced, but how growth/progression works in it is not public.
- Stamina/fatigue: not described in any public source found. Unknown.
- Catching numbers: none — catching is positional (see above), so there
  may be no "catch stat" in SLF at all.

**The lesson for us:** SLF proves the *body-first* way works — set the
body, the body sets the physics, the physics sets how she plays. Our
system copies that idea, then adds a numbers layer on top (Part 2),
because our league also needs basketball stats, team sheets, and a way to
compare girls on paper — things SLF never has to do.

---

## PART 1B — HOW THE REAL GAMES DO STATS (researched 2026-12-04, public sources)

### American football — Madden NFL + EA College Football
- **Range 0–99** for everything. Dozens of attributes (Madden tracks 44–54
  depending on edition) in families: Athleticism (Speed, Acceleration,
  Agility, Strength, Jumping, Stamina), Passing, Rushing, Receiving,
  Blocking, Defense, Coverage, Intangibles (Awareness, Injury, Toughness).
- **Overall (OVR) is a position-weighted average** of the attributes — a
  QB's OVR leans on throw power/accuracy, a corner's on coverage + speed.
  Same athlete, different OVR at different positions.
- **Size feeds the physics judge, not a stat of its own:** BOOM Tech
  judges tackles on weight, speed, momentum, angle, timing + ratings.
- **Stamina is real:** a STA attribute plus Wear & Tear — hits and snaps
  wear a player down inside a game and across a season; tired players
  fumble and drop more.
- **Ratings move in the open:** EA re-rates weekly in season; Franchise /
  Dynasty modes grow players with XP toward potential caps.

### Basketball — NBA 2K
- **Attributes 25–99** across 6 lines (Finishing, Shooting, Playmaking,
  Defense, Rebounding, Physicals). **The body sets the ceilings:** in the
  MyPLAYER Builder, position → height / weight / wingspan decide how high
  each attribute is ALLOWED to go (a 7-footer cannot cap elite
  speed-with-ball; a small guard cannot cap elite standing dunk). You
  build up to the cap, never past it.
- **Badges** (53 in 2K27) sit on top of attributes — perks that switch on
  when attribute + body thresholds are met.
- **OVR is a weighted price** of the attribute spread against archetype
  templates, non-linear at the top (94→95 costs far more than 60→61).
- **Growth:** attributes progress toward their body-set caps with play;
  "Cap Breakers" (max 5 per attribute, permanent) nudge a ceiling up but
  never past the body's hard max. Stamina starts at 85 and is EARNED up
  to 99 through gym workouts — training literally builds the stat.

### Soccer — EA FC (shape borrowed for our soccer lane)
- **34 attributes, 1–99**, in 6 card families: Pace, Shooting, Passing,
  Dribbling, Defending, Physical (Physical holds Jumping, Stamina,
  Strength, Aggression). The card shows the 6 family scores; the 34
  under-stats do the real work.
- **Overall is computed per position** from the attributes with a fixed
  position formula — the same player rates differently at CB vs ST — and
  every player also carries a **Potential** number (the growth ceiling).

### Fighting / wrestling — WWE 2K, our 3d-fighter, Ikemen / MUGEN
- **WWE 2K:** attributes on a 99-point scale in offense / defense /
  physical families (Arm/Leg Power, Grapple Offense, reversals, per-part
  Durability, Strength, Stamina, Agility, Movement Speed, Recovery,
  Special/Finisher meter rates). **Weight classes are a hard gameplay
  input** (Cruiserweight ≤220 lb → Super Heavyweight 281+): Strength
  decides who you can LIFT; lighter classes trade power for speed and
  agility. OVR weights always-on attributes (Durability) above
  situational ones (chain wrestling).
- **Our pulled 3d-fighter** does NOT use 0–99: fighters carry raw numbers
  — max_health ~980–1100 (Brutus, the Power archetype, at 1100), walk /
  dash speeds in m/s, per-move damage and frame data, an archetype label.
  Health scales WITH size: the big grappler template holds the biggest
  pool.
- **Ikemen GO / MUGEN convention:** Life as raw points (1000 = standard),
  Attack/Defence as multipliers around 100% — the same "raw pool +
  percentage" shape as 3d-fighter.

**The patterns every big game agrees on:** (1) a ~0–99 attribute scale;
(2) the BODY sets ceilings and feeds the physics — nobody lets a build
outrun its body; (3) Overall is a position-weighted rollup, never a plain
average; (4) stamina/fatigue is a real system everywhere except SLF's
public materials; (5) growth runs toward a body-set potential cap, never
unlimited; (6) ratings changes ship as visible updates, not silent edits.

---

## PART 2 — OUR STAT BLOCK

### The idea in one line

**Dials in → stats out.** Every girl already gets her body set with the
per-part dials (MORPH_STANDARD.md). Those same dial settings are what her
stats are worked out from — exactly like SLF, where the body sliders are
the stats. Change the body, the stats change. No separate point-buying.

### What feeds the stats (the inputs)

1. **Body type** — one of our 4 (from TYPES_ROSTER.md):
   - **Slim** — light, fast, easy to knock down
   - **Athletic-Buff** — muscle build, strong AND mobile
   - **Curvy-Thick** — heavy hips/butt/bust, strong base, mid speed
   - **Heavy-Fat** — the most mass, hardest to move, slowest
2. **Height scale** — petite 0.85–0.92, normal 1.0, tall 1.05–1.12,
   amazon 1.15–1.30 (Menyoo scale, from TYPES_ROSTER.md).
3. **The per-part dials** (each part has size / mass / shape / depth /
   width dials): butt, breasts, hips, torso (upper/mid/lower incl.
   belly), waist, thighs + calves, shoulders, neck, arms, face.
   The parts that matter most for stats: thighs + butt (leg power),
   shoulders + arms (upper-body power), torso + belly (core mass),
   hips + waist (balance and turning), total size dials (mass).

### The stat template (every girl gets one of these filled in)

All stats 0–100 (**DECIDED — Part 3, decision 1**). 50 = average league
girl. These are WORKED OUT from her body, not picked by hand — the rules
under the table say how.

**Core stats (both sports)**
| Stat | What it means in plain words |
|---|---|
| Mass | How heavy she hits and how hard she is to move or knock down |
| Power | Hit strength — tackles, stiff arms, shoves |
| Speed | Top running speed |
| Agility | Turning, jukes, spins, getting away |
| Catch / Hands | How well she takes a ball in — reach, grip, holding on through a hit |
| Tackle | Bringing a runner down — wrap-ups and hit-sticks |
| Grapple | The fighting stat — Lift Slam / Suplex-style finishers, holding a girl up, slam damage |
| Stamina | How long she can go before she slows down |

**Basketball set**
| Stat | What it means |
|---|---|
| Shot | Shooting — jump shots, layups, free throws |
| Handles | Dribbling — keeping the ball, crossovers, running the plays (the point-guard stat) |
| Defense | Guarding — staying in front, steals, blocks |
| Rebound | Winning the ball off the rim — size, reach, and jumping position |

**Football set**
| Stat | What it means |
|---|---|
| Throw | QB arm — distance and accuracy |
| Route | Running pass routes — getting open, sharp cuts |
| Block | Blocking — holding a defender off her teammate |
| Break-tackle | Staying up through a hit — shrugging off tackles while carrying |

### The derivation rules (how the numbers are worked out)

- **Mass** = body type base (Slim 30 / Athletic-Buff 55 / Curvy-Thick 65 /
  Heavy-Fat 85) + height bonus (scale above 1.0 adds, below takes away)
  + the big size dials (belly, hips, butt, thighs turned up = more mass).
- **Power** = Mass, plus a muscle bonus: Athletic-Buff girls and big
  shoulders/arms/thighs dials push Power ABOVE Mass. A fat-heavy girl hits
  hard because she is heavy; a buff girl hits hard because she is heavy
  AND strong.
- **Speed** goes DOWN as Mass goes up, and UP for Slim girls and long-leg
  (tall) builds. Heavy-Fat is the slowest, no exceptions — that is the
  SLF rule: bigger hits harder, lighter gets away.
- **Agility** = Speed's partner: small waist + low mass = high Agility.
  Petite girls (scale 0.85–0.92) get an Agility bonus — low centre, slips
  tackles, exactly like the petite slot in TYPES_ROSTER.md.
- **Catch / Hands** = reach (height + arm length) + a steadiness bonus
  from Mass (a bigger girl holds on through contact). Tall girls win
  jump balls — that is the SLF "500" lesson.
- **Tackle** = Power + Mass, with a small Agility share (she still has to
  GET to the runner). Best tacklers are Athletic-Buff.
- **Grapple** = Power + arm/shoulder dials. To lift a girl you must be
  stronger than her Mass is heavy: if her Grapple beats the runner's
  Mass, the Lift Slam / Suplex works; if not, it turns into a drag-down
  tackle instead. (Our rule, built on SLF's finishers.)
- **Stamina** = the fitness dial: Slim and Athletic-Buff run high,
  Heavy-Fat runs low. Big girls tire — that is the balance that stops
  "all amazons" from being the only build.
- **Shot** is a SKILL stat — the one stat NOT set by the body. It comes
  from her role/archetype (actresses/captains and guards shoot, centers
  don't) and can be trained. Same for **Throw** and **Handles** — skill
  stats, set by role first, body second (big hands help Handles a little,
  a strong arm helps Throw).
- **Defense** = Agility + reach. **Rebound** = Mass + height (boxing out
  is a mass game). **Route** = Speed + Agility. **Block** = Mass + Power.
  **Break-tackle** = Mass + Power + a balance share from hips/waist
  dials (wide hips = hard to tip over).

### Worked example 1 — Rosa Delgado (MP Female, team captain)

Athletic build, normal height (scale 1.0), all-round dials, guard/QB
skill set. The balanced captain — no weakness, no monster stat.

| Core | | Basketball | | Football | |
|---|---|---|---|---|---|
| Mass | 55 | Shot | 80 | Throw | 84 |
| Power | 58 | Handles | 88 | Route | 82 |
| Speed | 78 | Defense | 74 | Block | 50 |
| Agility | 80 | Rebound | 55 | Break-tackle | 62 |
| Catch/Hands | 82 | | | | |
| Tackle | 60 | | | | |
| Grapple | 56 | | | | |
| Stamina | 85 | | | | |

Reads as: she runs the team in both sports (Handles 88, Throw 84), catches
clean, and will not be the one laying the big hit.

### Worked example 2 — Brenda "Brick" Mason (Bodybuilder)

Athletic-Buff at the top of the dial range — muscle dials (shoulders,
arms, thighs) near max, normal-tall height. The wall.

| Core | | Basketball | | Football | |
|---|---|---|---|---|---|
| Mass | 82 | Shot | 55 | Throw | 55 |
| Power | 95 | Handles | 50 | Route | 45 |
| Speed | 62 | Defense | 90 | Block | 95 |
| Agility | 55 | Rebound | 92 | Break-tackle | 90 |
| Catch/Hands | 60 | | | | |
| Tackle | 96 | | | | |
| Grapple | 94 | | | | |
| Stamina | 80 | | | | |

Reads as: Power (95) sits ABOVE her Mass (82) — that gap is the muscle
bonus. She is the slam threat (Grapple 94: she can lift almost anyone),
the best blocker and rebounder, and nobody runs through her. Slow hands,
slow feet — that is the price, same as SLF's strength build.

### Worked example 3 — Karlach (HellHounds leader, QB / point guard)

Tall amazon scale (~1.15), Athletic-Buff demon build — big AND skilled,
because she leads in the same spot in every sport: football QB,
basketball point guard.

| Core | | Basketball | | Football | |
|---|---|---|---|---|---|
| Mass | 88 | Shot | 72 | Throw | 92 |
| Power | 92 | Handles | 85 | Route | 60 |
| Speed | 70 | Defense | 82 | Block | 80 |
| Agility | 65 | Rebound | 85 | Break-tackle | 85 |
| Catch/Hands | 80 | | | | |
| Tackle | 90 | | | | |
| Grapple | 88 | | | | |
| Stamina | 88 | | | | |

Reads as: a giant who can also run the plays — Throw 92 is a skill stat
(leader role), but her Mass 88 means when a play breaks down she is her
own blocker (Break-tackle 85), and on defense she tackles like a lineman
playing quarterback. Her cost: Agility 65 — a true petite guard can
still juke her, which keeps the small girls in the game.

---

## PART 3 — THE 8 DECISIONS (DECIDED 2026-12-04)

Decided on the boss's direction: base them on the actual stat systems of
the real games (Part 1B), fitted to our canon — not invented. Each
decision names the choice, the games it follows, and why it fits us.

1. **Stat range — 0–100, 50 = league average, 90+ = elite.**
   *Follows: Madden / College Football, NBA 2K, EA FC, WWE 2K — all of
   them rate attributes on a 0–99-style scale; ours keeps 0–100 because
   every league line already written uses it and the 50-anchor makes a
   girl readable at a glance.* Canon fit: the existing template, worked
   examples, and all 36 Match 1 lines stand unchanged.

2. **Size weight — STRONG.** Body size is the biggest single input to the
   physical stats (Mass, Power, Tackle, Grapple, Block, Rebound) and it
   sets their CEILINGS — but skill stats and the Speed/Agility trade-off
   can still upset a bigger girl.
   *Follows: NBA 2K (the body sets attribute caps — the single most
   copied idea in this whole system), WWE 2K (weight classes + Strength
   gates who you can lift — our Grapple-vs-Mass slam rule is the same
   shape), Madden (weight feeds the BOOM Tech judge alongside ratings
   and timing), SLF (body-first) — but NOT SLF's all-in version: our
   league needs small girls to have a real path, and every big game
   leaves one.*

3. **Display — the full stat card shows.** Menus, team pick, and tryouts
   show her complete card: the 8 core stats, the sport set for the sport
   being picked, and a per-sport **Overall** computed the Madden/FC way —
   a POSITION-WEIGHTED rollup of core + sport stats (a QB's Overall
   leans on Throw, a center's on Rebound/Block), never a plain average.
   In-match, the HUD shows only Overall + the stamina bar.
   *Follows: Madden + EA FC (position-weighted Overall), NBA 2K (the
   builder shows everything — numbers ARE the build-a-girl game, which
   is our Locker).* Canon fit: our girls are built in a Locker-style
   flow, so hidden numbers would hide the game. SLF hides them; we are
   not SLF.

4. **Growth — YES, bounded by the body.** Every girl has a **Potential**
   ceiling per stat, set by her body + archetype (the 2K/FC pattern).
   Her current lines are her CURRENT ratings. Skill stats grow with
   match play and drills (decision 6) toward the ceiling; physical core
   stats only move when her BODY changes (decision 5). Cap-breaker
   equivalent: standout season performances can raise ONE ceiling by a
   small step (max +3, once per season per girl) — the 2K Cap Breaker,
   kept rare.
   *Follows: NBA 2K (progress to body-set caps + Cap Breakers), EA FC
   (Potential), Madden Franchise / CFB Dynasty (XP growth).* Canon fit:
   the body stays the one true source — growth fills the body out, it
   never outruns it.

5. **Re-tune policy — free in the Locker, locked in a series.** A girl's
   dials can be re-tuned any time in the Locker and her derived stats
   re-work out instantly (that is the SLF Locker fun, and 2K's builder
   works the same way). For league/season play, her build LOCKS when a
   match series starts and unlocks when it ends. Balance changes to the
   derivation rules ship as named, dated tuning updates between match
   days — never silently, never mid-series.
   *Follows: SLF (Locker re-tuning), NBA 2K (rebuild = a new build),
   Madden (weekly ratings updates land between weeks, in the open),
   WWE 2K (edited superstars exist, rated play uses the official
   numbers — our lock rule is the same idea).*

6. **Skill-move source — role first, drills grow it.** Shot / Throw /
   Handles (and the other skill stats) START from her role/archetype,
   exactly as the worked examples do, and GROW through drills and reps —
   the reps modes double as training (SLF's drills structure; 2K's gym
   workouts literally earning Stamina is the same idea: training builds
   stats). Never random.
   *Follows: SLF (drills/reps), NBA 2K (workouts + progression),
   Madden (position archetypes set the skill shape).* Canon fit: a
   captain is a captain because her role says so — then she earns the
   rest on the practice field.

7. **Stamina — ON, Madden-style Wear & Tear.** Each girl has a fatigue
   pool sized by her Stamina stat. Sprints, hit-sticks, and slams drain
   it; jogging and standing recover a little; between reps/quarters she
   gets a chunk back; between matches it refills fully. Under 40% pool,
   Speed/Agility/Power scale down (to −15% at empty) — tired girls get
   caught, drop catches, and lose slams they would win fresh. Wear
   carries across a match DAY (back-to-back matches stack), not across
   days; no permanent injury system in v1.
   *Follows: Madden (STA + Wear & Tear — tired players fumble/drop
   more), NBA 2K (Stamina as an earned attribute), EA FC (Stamina in
   Physical), WWE 2K (stamina bar gates high-energy moves).* Canon fit:
   it is the balance that keeps "all amazons" from being the only build —
   big girls hit hardest and tire fastest, which was already written
   into the Stamina derivation rule.

8. **Shared core — CONFIRMED: one core, every sport.** The 8 core stats
   are the same athlete in basketball, football, soccer, and fighting;
   each sport adds its own skill set on top (basketball 4, football 4,
   soccer set when that lane builds, fighting uses the core directly).
   *Follows: Madden/2K/FC all keep ONE physical base per athlete under
   per-position weighting; WWE 2K's physical family is the same body in
   every match type.* Canon fit: our girls are multi-sport by design —
   Karlach is the HellHounds' QB AND point guard; two separate bodies
   per girl would break the league's whole idea. **Fighting bridge:**
   when a girl enters the 3d-fighter module, her core converts to that
   game's raw numbers — health pool = 850 + Mass × 2.5 (so a Mass-98
   giant lands at ~1095, next to Brutus's 1100; Laura at Mass 58 lands
   at ~995, matching her shipped 1000) — the Ikemen/MUGEN raw-pool
   convention, fed by our 0–100 core.

**Effect on existing numbers: NONE.** The decisions ratify the system
the Match 1 lines were already generated under (0–100, size STRONG, one
core, role-first skills, stamina on). Rosa Delgado, Brenda "Brick"
Mason, and Karlach keep their worked-example lines verbatim, and all 36
Match 1 stat lines stand as the girls' CURRENT ratings. What the
decisions ADD is new machinery around them (Overall rollups, Potential
ceilings, fatigue pools, growth) — derived/display values, not rewrites.

---

## PART 4 — STREET / ARCADE FLAVOR: STAT NAMING (boss rules on this)

Studied 2026-12-04 from public sources, design-study only, same as SLF.
This part changes NO numbers — it is about what the stats and systems
are CALLED. The boss ruled line by line: the first renames are
**BOSS-DECIDED (2026-12-04)** in the ruling sheet below, with his
display-format rule (flavor name is the main display, shown as
"Flavor / PlainMeaning"); the remaining proposals were then ADOPTED
AS-IS by the boss the same day ("I'm liking your suggestion names") —
second ruling below. Every name in this part is now DECIDED.

### What the flavor games actually do

- **Blitz: The League (Midway)** — attitude as a system. Big plays charge
  a **Clash meter**; spend Clash on slow-motion control (offense) or
  **dirty hits** (defense). Injuries get an **X-ray camera** cutaway,
  and an injured player can be **"juiced"** back in fast at the cost of
  stamina and re-injury risk. Training programs grow stats;
  "supplements" grow them faster and riskier. Presentation words:
  dirty, juice, clash, X-ray.
- **NFL Street (EA)** — **Style Points**: flashy moves (jukes, spins,
  taunts, trick passes) are a SCORE, not decoration. Style fills the
  **Gamebreaker** meter; trigger it and your side is near-unstoppable
  for a drive. Games are 7-on-7 iron-man to a points target.
- **XFL (2001)** — presentation-first football: the **opening scramble**
  (two players race for a loose ball instead of a coin toss), **no fair
  catch**, no kicked extra points (run a play from the 2), the
  championship is the **Million Dollar Game**, and players could wear
  NICKNAMES on their jersey backs — Rod Smart's "He Hate Me" is the
  famous one. The lesson: names on the back are part of the show.

### STAT NAMES — BOSS-DECIDED (first renames ruled 2026-12-04)

**DISPLAY FORMAT RULE (boss, 2026-12-04):** our flavor name is the
MAIN / DEFAULT display everywhere a stat is shown, and it is always
shown as **"Flavor / PlainMeaning"** — e.g. **THICCness / Mass** — so
the flavor leads and the plain meaning rides right behind it and nobody
is confused. This supersedes the earlier recommendation (basic on the
card, flavor on the presentation layer): the boss took flavor as the
main display, with the plain name kept as the explainer after the
slash.

**DECIDED — official now (boss, 2026-12-04)**
| Plain name | Official display | Note |
|---|---|---|
| Mass | **THICCness / Mass** | boss's rename |
| Power | **Truck / Power** | boss's rename — this takes "Truck" away from Break-tackle (see below) |
| Speed | **Run / Speed** | boss's rename |
| Grapple | **Catch / Grapple** | boss's rename |
| Strike (fighting layer) | **Pitch / Strike** | boss's rename |
| Stamina | **Stamina / Stamina** | boss kept it — unchanged on both sides of the slash |

**DECIDED — adopted as-is (boss's second ruling, 2026-12-04)**
The boss approved the proposed names unchanged ("I'm liking your
suggestion names"). These are official on the same terms as the table
above — flavor first, plain meaning after the slash:

| Plain name | Official display | Where the name comes from |
|---|---|---|
| Agility | **Shake / Agility** | NFL Street juke culture — shake a defender off |
| Catch / Hands | **Mitts / Catch-Hands** | street term for sure hands |
| Tackle | **Wreck / Tackle** | Blitz dirty-hit culture — she wrecks runners |
| Shot | **Splash / Shot** | streetball — a clean swish |
| Handles | **Ankles / Handles** | streetball — handles that break ankles |
| Defense | **Clamps / Defense** | streetball — she's got the clamps on |
| Rebound | **Boards / Rebound** | streetball — she eats the boards |
| Throw | **Cannon / Throw** | arcade football — the arm is a cannon |
| Route | **Separation / Route** | what a route is FOR, in scout talk |
| Block | **Wall / Block** | she IS the wall |
| Break-tackle | **Bulldoze / Break-tackle** | replacement for Truck (which the boss moved to Power) — she runs clean over the hit |
| Big-play meter | **UNLEASHED** | fills on highlights, cashes in for a boost — our Gamebreaker-style meter |

**Overall** and **Potential** stay as plain wrapper terms (boss's
call, 2026-12-04) — they are the two numbers that wrap the card, not
stats on it, so they keep their plain names on both sides.

**System / presentation names (not yet ruled)**
| Current thing | Flavor alternative | Source |
|---|---|---|
| Style/flash meter (if built) | **Gamebreaker** meter, filled by **Style Points** | NFL Street, word for word |
| Meter name (Blitz-style) | **Clash** meter | Blitz: The League |
| Big-hit replay cutaway | **The X-Ray** | Blitz's injury X-ray camera |
| Jersey back name | girl's **nickname on the plate** | XFL nameplates ("He Hate Me") — our signature registry already gives every girl a nickname |
| Match opener (Route Battle) | **The Scramble** | XFL's opening scramble — two girls, one ball, no coin toss |

Names only — this ruling changes NO stat numbers.

---

## PART 5 — THE TRANSLATION LAYER (boss's design, decided 2026-12-04)

**One girl, one body, every sport reads it its own way.** The 8 core
stats ARE the girl — her body, worked out from her dials (Part 2). They
do not change between sports. Each sport's stat set is DERIVED from the
core: the sport takes the same body and asks its own questions of it.
A girl who is THICC and strong is THICC and strong on the court, on
the field, on the pitch, and in the ring — what changes is which parts
of that body the sport pays for. This is the same shape as Bannon's
moveset bridge (one deep data layer underneath, a curated view folded
down per context — Part 6) and the same shape as the big games'
position weighting (Part 1B): one athlete, many readings.

Display follows the Part 4 rule everywhere: **Flavor / PlainMeaning**.

### Core → Basketball (derived set already in Part 2, mapped here)

| Derived stat | Reads from the core |
|---|---|
| Splash / Shot | SKILL (role first) — the one line the body does not set |
| Ankles / Handles | SKILL (role first) + Shake / Agility (big hands help a little) |
| Clamps / Defense | Shake / Agility + reach (height) |
| Boards / Rebound | THICCness / Mass + height (boxing out is a mass game) |

### Core → Football

| Derived stat | Reads from the core |
|---|---|
| Cannon / Throw | SKILL (role first) + Truck / Power (a strong arm throws far) |
| Separation / Route | Run / Speed + Shake / Agility |
| Wall / Block | THICCness / Mass + Truck / Power |
| Bulldoze / Break-tackle | THICCness / Mass + Truck / Power + balance (hips/waist dials) |

### Core → Soccer

Soccer has no hands game and no tackling-through — it pays for feet,
engine, and positioning. Its derived set (EA FC's six families, read
off our core):

| Derived stat | Reads from the core |
|---|---|
| Pace | Run / Speed + Shake / Agility |
| Finish | Truck / Power + SKILL (role first) |
| Passing | SKILL (role first) + Shake / Agility (vision and touch) |
| Dribbling | Shake / Agility + SKILL (the Handles idea, at her feet) |
| Defending | Wreck / Tackle + Shake / Agility |
| Physical | THICCness / Mass + Truck / Power + Stamina |

### Core → Fighting (incl. the health bridge, decided in Part 3)

Fighting reads the core most directly — most derived lines ARE core
lines wearing ring clothes — and converts to 3d-fighter's raw numbers
at the door:

| Derived line | Reads from the core |
|---|---|
| Health pool (raw points) | 850 + THICCness / Mass × 2.5 (Part 3, decision 8 — Laura at Mass 58 → ~995, matching her shipped 1000; a Mass-98 giant → ~1095, next to Brutus's 1100) |
| Pitch / Strike | Truck / Power + Shake / Agility (how hard AND how clean she hits) |
| Catch / Grapple | the core Grapple line, direct — and the lift gate still applies: her Catch must beat the other girl's THICCness / Mass or the slam degrades to a drag-down |
| Throw damage (raw) | scales off Truck / Power (3d-fighter's Brutus throws for 160 at the top of its scale) |
| Walk / dash speed | Run / Speed + Shake / Agility |
| Weight (knockback resistance) | THICCness / Mass as the multiplier (3d-fighter's weight 1.3 on its biggest body is the shape) |
| Per-part durability (head / body / legs) | THICCness / Mass + Stamina — the WWE 2K / Bannon-study pattern (Part 6): parts wear separately, and a worn part slows her (their injury speed-modifier idea, in our numbers) |
| Move slots | situational, from the Bannon 2K study (Part 6): standing / ground / corner / rope families + opponent states — the same girl's moveset, read by situation |

**What this layer buys us:** sign a girl once and she is rated in
every sport the day she arrives; re-tune her body in the Locker and
every sport's card re-derives instantly; a crossover event (a
basketball girl stepping into the ring) needs no new numbers at all.

---

## PART 6 — SOURCES SHELF: THE BANNON 2K STUDY + OPEN-SOURCE STAT SYSTEMS

### 6A — The boss's Bannon 2K study (read 2026-12-04, read-only)

The boss's own Bannon repo (mhvnsnt/Bannon) carries a handmade,
community-style study system modeled on WWE 2K25/2K26 — the "2k
files." Read for STRUCTURE only; everything below is facts and ideas,
folded into our system in our own words and numbers. Files studied:

- **src/data/moveset2k.ts** — the moveset editor's brain, modeled on
  2K's Create-a-Moveset: 17 situational categories (STANDING / GROUND
  / CORNER / ROPE / IRISH WHIP / APRON / SIGNATURES / FINISHER /
  DIVING / SPRINGBOARD / HOLDS / MATCH TYPE / OTHER ATTACKS /
  PRE-MATCH, plus Bannon's own COMBOS / PAYBACKS / TAUNTS rows), a
  curated 109-slot view per wrestler, signature + finisher meters
  (5 slots each, plus one Super Finisher), and 19 defined Paybacks
  (2 per wrestler — comeback abilities with triggers and effects).
- **src/data/moveset2k26.ts** — the full data layer under it: 673
  wrestlers × 358 raw slots, folded DOWN to the 109-slot curated view
  by a slot map (deriveCuratedMoveset). Per-move records carry a
  **StaminaCost**, and the fight layer computes injury-based speed
  modifiers (a hurt wrestler moves slower).
- **src/data/caw2k26.ts** — the Create-A-Superstar study: 54 part
  categories, **12 body-morph regions rated 0–100** (Neck, Shoulders,
  Chest, Stomach, Back, Buttocks, Arms, Arms_Upper, Arms_Lower, Legs,
  Legs_Upper, Legs_Lower), body-type definitions and default
  archetypes/personas — a dial system parallel to our own
  MORPH_STANDARD dials.
- **src/data/schemas.ts** — the shared vocabulary: an opponent-state
  list (Standing, GroundedFaceUp, GroundedFaceDown, Dazed,
  DazedInRopes, StunnedInCorner, TreeOfWoe, OnTopRope, OnApron,
  SeatedMidRope…) that every move slot keys off.

**Honest gap:** no per-wrestler attribute-ratings / Overall table was
found in Bannon's 2K files — they are creation + moveset systems, not
a ratings sheet (checked src/data: caw2k26.ts, moveset2k.ts,
moveset2k26.ts, schemas.ts, plus the src/modules and src/engine
listings). Our ratings core stays our own, built on Part 1B's public
patterns. Where Bannon's files came from is stated in their own
headers (decoded from the boss's copies of the games, community-study
style) — we take their structure, never their text or data wholesale.

**What we folded in (ours now):**
1. **Situational move slots + opponent states** → the fighting
   derived layer's move format (Part 5): a girl's moves are stored by
   situation and the opponent's state, not as one flat list.
2. **Per-move stamina costs** → the mechanism under Part 3 decision 7:
   Wear & Tear drains are priced per move class (slams cost the most,
   hit-sticks next, sprints steady), not one flat drain.
3. **Signature / finisher meter structure + Paybacks** → our
   presentation layer: the UNLEASHED meter cashes into signature
   moves; each girl also carries ONE comeback ability (our Payback —
   name and effect ours, gated like theirs: trigger + ready state).
4. **The 12-region morph list** → a cross-check on our dial set: it
   splits arms and legs into upper/lower and adds Back — recorded as
   a dial-refinement candidate for MORPH_STANDARD.md (no numbers
   change here).
5. **Curated-view folding (358 raw → 109 curated)** → the same
   architecture as Part 5's translation layer, validated by a working
   system: keep ONE deep layer per girl, fold per-context views down
   from it — never maintain parallel stat sheets.

### 6B — Open-source stat systems already on disk (from_repos/)

| System | How it does stats | What we took / will take |
|---|---|---|
| **3d-fighter** (MIT code) | Raw numbers, no 0–99: max_health 980–1100, weight as a knockback multiplier (Brutus 1.3), throw_damage raw (160), walk/dash speeds in m/s, plus 0–1 power_rating / speed_rating dials and an archetype label (Power, etc.) per fighter | The fighting bridge itself (Part 3 decision 8 + Part 5): our core converts INTO this shape. Its archetype labels are the template for our reference fighters |
| **Ikemen GO / MUGEN** (MIT) | Life as raw points (1000 standard); Attack / Defence as % multipliers around 100%; everything else lives in per-move data | The raw-pool + percentage convention behind the health bridge — pools scale, percentages judge |
| **junior-hockey-sim** (MIT) | 1–100 core ratings (shooting / passing / skating / defense / physical) + development traits: Potential (starting OVR + 5–20, hard-capped 89; rare "gem" prospects 92–99), work ethic (growth speed), consistency (per-game variance), morale; effective rating = rating adjusted by consistency + morale each game | A cross-check for our Potential (decision 4): its +5–20-over-OVR formula is the candidate shape for setting ceilings. Consistency + morale are recorded as season-mode trait candidates — NOT in v1 numbers |
| **GameplayFootball** (Unlicense) | No stat card: players are physical bodies + a per-player "mental image" AI that decides from the game state; league/database layer holds persistent team/player records | The AI lesson for our CPU girls: decisions read a mental image, not dice. Its league/db layer is the season-data pattern (with junior-hockey-sim) |
| **Google Research Football** (Apache-2.0) | Same engine family as GameplayFootball, wrapped for AI training: players/scenarios defined as data, a fixed observation/action spec for what an agent sees and can do | The scenario format: drills and set-piece situations as data files — our drills modes (decision 6) follow this shape |
| **SLOPArena** (MIT) | Fighters as data packages: character.json carries gameplay (move slots, knockback), package.json carries identity/license. Damage-percent knockback — the more damage you carry, the farther you fly; grabs are engine primitives | The per-girl data-package split (gameplay file vs identity file) mirrors our roster/stat split. Percent-knockback is a recorded candidate for a ring-out party mode, not a league rule |
| **ice-riot** (MIT) | Hockey with a fight system on one shared skeleton: an **anger meter** fills until a drop-the-gloves fight triggers; punches / jabs / grabs / uppercuts / blocks as the fight moveset | The anger-meter fight trigger — the pattern for fights breaking out inside contact-sport modes (a foul too many, a hit too big, and the gloves come off) |

**The shelf's verdict:** every open system on disk agrees with the
shape we already decided — one body of numbers per athlete, read
differently per mode, with raw pools at the fighting end and 1–100
ratings at the league end. Nothing on the shelf replaces our core;
each one donated a mechanism, listed above.


---

*Sources for Part 1: SLF_STUDY.md (App Store / Google Play / Steam /
itch.io pages, the dev's update notes and TikToks, review coverage — all
public, read 2026-12-03). Part 1B sources: EA's Madden ratings coverage
and feature pages, NBA 2K's own MyPLAYER Builder / Courtside Reports
(nba.2k.com), EA FC player-data pages, WWE 2K attribute guides and the
Visual Concepts ratings interview (Bleacher Report), MUGEN/Ikemen
conventions, and our own pulled 3d-fighter's data files — all public or
already in this project, read 2026-12-04. Part 4 sources: Wikipedia +
GameSpot on Blitz: The League, SPORTS_GAMES_STUDY.md's NFL Street
section, XFL 2001 retrospectives — public, read 2026-12-04. Parts 2–3
are our own system and decisions, built from TYPES_ROSTER.md and
MORPH_STANDARD.md. Part 5 sources: the boss's translation-layer
design (2026-12-04) over Parts 1B–3. Part 6 sources: the boss's own
Bannon repo (mhvnsnt/Bannon, read-only via the GitHub connector,
2026-12-04 — src/data/caw2k26.ts, moveset2k.ts, moveset2k26.ts,
schemas.ts; structure and ideas only) and the from_repos/ pulls
already in this project (3d-fighter data/characters/*.tres, Ikemen
GO, junior-hockey-sim src/com/juniorhockeysim/domain/Player.java,
GameplayFootball + Google Research Football CODE_NOTES, SLOPArena
CODE_NOTES, ice-riot CODE_NOTES — read 2026-12-04). Nothing here uses any game's code, files, or
unpublished internals — where a game's way is not public, this doc says
so instead of guessing.*
