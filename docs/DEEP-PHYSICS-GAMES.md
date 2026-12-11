# Deep physics games — what they do, what XXXSL takes (Dec 11, 2026)

Jay's words, Dec 11 16:52–16:54 CST: talk about street league football and
the physics, other physics football games, physics sports games with deep
physics — WWE kind of has the physics, fighting games, Skate, Grand Theft
Auto, Endorphin, "a whole bunch of shit." Plus boxing, combat, MMA games,
and Bloody Knuckles Street Boxing by name. Plain words first, proper term
after once. Patterns measured and rebuilt in our own code — never copied
code or files. Builds on MOVEMENT-FIX-TOP10 and ANATOMY-INJURY-SYSTEM.
Soft-body squish is the SquishyFX lane, running separate — this doc aligns
with it, does not duplicate it.

## The one idea under all of it

Two ways to move a body in a game:

1. **Canned animation** — a recording plays back. Same tackle, same fall,
   every time. Most sports games still work this way, with blending
   between recordings.
2. **Simulated body** — the body is real physics parts (bones with weight,
   joints with limits) and something drives it: muscles trying to hold a
   pose, balance, grab, protect. No two tackles ever match, because the
   hit itself makes the movement.

Jay's broken-puppet problem is what happens between the two: a recording
played on the wrong skeleton, or physics with no muscles — a limp doll.
Every game below that feels alive is some mix of: good recordings +
muscles holding the pose + physics deciding the contact.

## Endorphin and Euphoria — where the deep physics started

- **Endorphin** (NaturalMotion, 2003): a tool, not a game. You tell a
  character what to try — stay standing, grab the ledge, protect your
  head — and it works out the movement itself, simulating body, muscles
  and a simple nervous system. Animators used it to bake falls and stunts
  for films and games.
- **Euphoria** (2006 on): the same brain running live inside the game
  [Dynamic Motion Synthesis]. No canned fall animation. The character
  senses the push, stumbles, windmills arms, grabs for support, protects
  the head going down. Different every time.
- NaturalMotion got bought by Zynga in 2014 and stopped selling Euphoria
  to other studios around 2017. Rockstar kept using it. Nobody can buy it
  now — so the modern way is building the same behaviour from parts:
  active ragdoll (below). That is our road, and it is the industry road.

## The games, one by one

### Backbreaker (2010) — the physics football game
NaturalMotion's own football game, built to show Euphoria. Every tackle
and block is simulated live — "no two tackles are the same" was the whole
pitch, and reviewers agreed the contact felt lifelike in a way Madden and
Blitz never had. Gang tackles, catches while being hit, quarterbacks
throwing while going down — all emergent, none canned. Weaknesses: passing
game, shallow modes, and physics sometimes produced superhuman or silly
collisions. **XXXSL takes:** this is our tackle model — contact decided by
bodies and momentum, not by picking a tackle recording. Tackle Alley (one
runner vs waves of tacklers) is also a perfect XXXSL mini-mode shape.

### NFL Street / Blitz: The League — the street games Jay named
Arcade football: canned animations, magnetic tackles (the game pulls
bodies together to make the hit land), exaggerated everything. Blitz: The
League added slow-mo "clash/unleashed" hits and X-ray injury cutscenes —
broken collarbone, ruptured spleen shown in slow motion. Not deep physics,
but deep *feel*: late hits, dirty hits, celebrations, almost no crowd.
**XXXSL takes:** the street attitude, small/no crowd (Jay's parked-crowd
call matches), injury shown big — but our contact real, not magnetic.
Their X-ray injury moment ties straight into our anatomy/injury states.

### WWE 2K series — canned moves, physics landing
Wrestling is choreography, so moves are recordings — but where the body
lands is increasingly physics. WWE 2K26's headline change is ragdoll
physics: the invisible walls are gone, slam someone on a ladder, chair or
steel steps and the body actually reacts to the object, throws off ledges
tumble for real. Flaw players name: wrestlers get up too fast after
brutal falls — no injury consequence. **XXXSL takes:** moves can be
recordings (our 2,542-clip library), landings and weapon/prop contact must
be physics; and unlike 2K, our falls carry injury state — limp, grab it,
stay down.

### Skate (EA) — physics you feel in your thumb
Flick-It controls: the stick motion *is* the foot motion, the board is a
real physics object, tricks succeed or fail by board position and speed.
Bail and the skater ragdolls — Hall of Meat mode scored the crash itself:
distance, impact, injuries. Failure became the fun. **XXXSL takes:** input
that maps to the body (stick throws the tackle/punch direction), balls as
real physics objects like the board, and scoring the wreck — biggest hit,
worst landing — as its own showpiece.

### Grand Theft Auto IV/V — Euphoria in the wild
RAGE engine + Euphoria. Pedestrians knocked off balance stumble and grab
objects or other people; falling characters protect their heads, reach to
break the fall, grab injured parts. GTA IV felt heavy; GTA V traded some
weight for responsiveness. **XXXSL takes:** balance and self-preservation
behaviours — stumble steps before the fall, arms out, grab a teammate or
the goalpost, protect head. This is also the interactive-crowd spec when
Jay unparks the crowd: crowd bodies that stumble, scatter, get tackled.

### Bloody Knuckles Street Boxing (2024, indie) — the one Jay remembered
Real game, verified: Steam Early Access since June 2, 2024, one developer
(Luvseatshawty), $14.99, urban street venues, no ring. Physics-based:
total-control footwork with pivots, 30+ punch animations with
user-controlled target tracking, pressure-sensitive controls that turn
the boxer into a "digital puppet," organic physics clinch, ragdoll
knockouts. Mixed reviews (51% of 209) — raw, hard, no hand-holding.
**XXXSL takes:** punch placement by aim, not by button — where the fist
lands is where it lands; clinch as physics bodies tangled, not a canned
tie-up; street venues over arenas.

### Games like Bloody Knuckles — active-ragdoll boxing/combat indies
- **Heavy Hands** (itch.io, early access): fighters are active ragdolls —
  muscles hold the guard and throw punches, a shot lands at the exact
  point it hits. Built in **Godot**, bodies from **MakeHuman/MPFB** — our
  exact stack and template source. Styles: peek-a-boo, Philly shell.
- **Undercard Physics Boxing** (itch.io, free in browser): every fighter
  an active ragdoll, punch counts only if the glove collides, power from
  speed and weight behind it. Build-your-fighter, bare-knuckle pit mode.
- **Half Sword** (2026 early access): medieval combat, no attack
  animations at all — mouse moves the weapon, mass and momentum do the
  rest, armour genuinely absorbs. Brutal, clumsy, emergent. Proof that
  pure physics combat sells, and a warning: pure physics alone reads
  floppy without strong muscle control.
- **Exanima / Gang Beasts**: the active-ragdoll brawler family — bodies
  driven by motors toward poses, comedy and chaos from contact.
**XXXSL takes:** active ragdoll is the proven indie road to Euphoria-feel
without Euphoria. Heavy Hands proves it in Godot with MPFB bodies.

### Fight Night / Undisputed — boxing sims
Fight Night Champion: physics-based punching, body deformation, damage
shown on the body. Undisputed (Steel City, Unreal 5 + Chaos physics):
60+ punches, footwork and stamina sim, damage per body part, guard that
wears down, swelling and cuts that can stop a fight. Mostly recordings +
physics contact. **XXXSL takes:** per-body-part damage and visible wear —
our injury states shown on the girl, guard/stamina economy for combat.

### EA Sports UFC — momentum strikes, ragdoll KOs
Real Player Motion: 3,000+ animations, strikes powered by positioning,
stance and momentum; knockouts go ragdoll. Players complain KOs fall
straight back too often and bodies fold boneless — direction of the hit
must decide direction of the fall. **XXXSL takes:** hit direction and
momentum decide fall direction, every time; breathing/idle life even when
down.

### Tekken / Def Jam — fighting games
Tekken: precise canned animation, juggles are physics-flavoured timing,
not simulation — feel comes from frame data and impact effects. Def Jam:
grappling, environment slams, crowd weapons — street-fight theatre.
**XXXSL takes:** Tekken's impact feel (hit-stop, camera, sound) on top of
real contact; Def Jam's environment-as-weapon, which WWE 2K26's ragdoll
now does with physics.

### FIFA/FC, NBA 2K, NHL — the big sports sims
Motion matching and learned animation: FIFA's HyperMotion trained on
8.7 million frames of full-team capture to generate transitions live;
NBA 2K similar momentum locomotion. No physics simulated — the system
picks/generates the next pose. Looks smooth, still clips through contact.
**XXXSL takes:** motion matching over our 2,542 clips for locomotion
smoothness later; never as a substitute for contact physics.

### Rocket League — ball physics done right
Ball and cars fully simulated at 120 ticks a second in Bullet physics,
simple shapes (car = box, ball = sphere), same result every time.
**XXXSL takes:** balls wiring — simple collision shapes, fixed fast
physics step, spin and bounce tuned per ball. Our Jolt at a steady step
is the same idea.

### BeamNG / Trials — soft-body reference
BeamNG simulates vehicle bodies as node-and-beam soft structures that
crumple at the impact point. **XXXSL takes:** the principle only — deform
where hit — which is the SquishyFX lane's job on bodies.

## How they do it, plain

- **Active ragdoll:** physics bones + motors ("muscles") pulling each bone
  toward the animation pose. Strong muscles = holds pose, shrugs off
  shoves. Weak muscles = staggers. Off = limp doll. Tuning muscle
  strength per body part and per moment is the whole art — and it is
  exactly Jay's three joint zones: free, soft resistance, hard cap only
  in break/injury state.
- **Balance:** the body knows where its weight is over its feet; push it
  past the edge and it takes stumble steps, windmills, grabs — Euphoria's
  signature, rebuildable as behaviours on active ragdoll.
- **Tackle impulse:** tackler's mass × speed delivered at the contact
  point; runner's muscles fight it, feet plant or slip by friction,
  second tackler adds force — gang tackle emerges, nobody scripts it.
- **Foot planting:** feet stick where they land (IK), body moves at the
  clip's true speed — movement-fix items 2 and 5.
- **Momentum/weight:** acceleration takes time, big bodies turn slower,
  hits carry through. Weight is numbers: mass per girl, per body part.
- **Injury reaction:** state on the body — grab it, limp, favour it, stay
  down — anatomy doc. Silent fold always reads broken (Jay).

## What replaced Euphoria (today's standard)

1. **Custom active ragdoll** in Unreal (Chaos + physics animation),
   Unity (PuppetMaster-style), and now Godot — free MIT addons exist:
   godot-active-ragdoll (muscles, hit reactions, stumbling, protective
   falls, get-up from where the body lies, Jolt-ready) and Drop-In
   Ragdoll (go_limp/get_up, joint limits measured from rest pose).
2. **Motion matching / learned motion** for locomotion smoothness
   (Ubisoft, FIFA HyperMotion, Unreal Pose Search).
3. **ML deformers** for flesh/cloth (Unreal ML Deformer) — cosmetic,
   doesn't feed gameplay physics yet.
4. WWE 2K26-style **ragdoll-on-landing** layered over canned moves.

## For XXXSL — system by system, in order

Have today: Jolt physics proven; ragdoll pilot on 3 girls; spring bones
(breast/butt/belly) on Eirie checkpoint; Lucia movement fixes 1–6;
2,542-clip library; 4 balls converted, wiring running; soft-body lane
(SquishyFX family) running; anatomy/injury states designed; crowd parked
by Jay with interactive spec written.

Take next, existing free parts first, proof moving each step:
1. **Active ragdoll on the pilot girls** — pull godot-active-ragdoll
   (MIT, Jolt) in, muscles tuned per girl, hit reactions + stumble +
   protective fall + get-up. Proof: Lucia shoved/tackled, stumbles,
   falls protecting herself, gets up from where she lies. MP4.
2. **Physics tackle** — mass × speed impulse at contact point, runner
   muscles fight, gang tackle by adding bodies. Proof: Backbreaker-style
   tackle, no two alike, ball loose by physics.
3. **Balance behaviours** — stumble steps, grab teammate/post, arms
   windmill. Proof: push test at three strengths.
4. **Balls finished to Rocket League standard** — simple shapes, fixed
   step, spin/bounce per ball (wiring lane running).
5. **Injury states on the body** — anatomy doc wired to tackle outcomes:
   limp, grab, favour, stay down; Blitz-style big injury moment.
6. **Punch/strike contact by aim** — Bloody Knuckles/Heavy Hands model
   for combat: fist lands where it lands, power from speed + weight.
7. **Soft-body squish** — SquishyFX lane output on contact (tackles,
   clinch, ball hits, crowd later).
8. **Interactive crowd** — only when Jay unparks it: GTA-style stumble/
   scatter/grab bodies, tackleable, ball-hittable.
9. **Motion matching** over the clip library for locomotion polish,
   after contact physics is right.

Board rows this moves when proven: physics code 70%, physics on girls 1%,
movement proven 23%, balls 0%, combat code 35%, gear fitted 0% (contact),
crowd 0% parked by Jay.
