# XXXSL All-Sports Animation Map — shared cores, sport layers (2026-12-11)

Jay's order (Dec 11 17:01 CST): everything mapped — all animations, all
attacks, football, soccer, swimming, all sports. Some share animations and
cores (running on a soccer field vs football field is similar; basketball is
different — dribble, guard, they move different). BJJ / MMA / pro wrestling /
amateur wrestling / boxing / Pride / Muay Thai are all different sports to
experience. Expand and fill animations in. Remapping, rigs, retargeting
perfect. Not from scratch — scratch only for innovative stuff found nowhere
else. Into the repo and wired into the game, not just pulled to a computer.

Counting rule (same as combat modes map): one family = one group of moves
sharing the same body setup. Have = clips/families in hand or in repo counted.
Owed = families the sport needs that we cannot yet play on a girl.

## 1. Shared locomotion core (build once, every sport rides it)

Families: idle/ready, walk, jog, run, sprint, backpedal, side shuffle,
turn/pivot, jump, land, fall, get up, get hit, celebrate, tired.
- Have: CMU library 2,542 clips in repo (99.8% of 2,548) incl. run subjects
  9 (12), 16 run/jump/walk (58), 35 walk/run (34), 38 (4), jumps 75/85/118
  (67), action run/duck/roll 127/128 (49). UAL1 46 clips playable in hand.
  Lucia movement pilot proven (global-space bone match, pelvis mapped, root
  motion, ground contact, soft joint limits, blending, 60 Hz physics).
- Owed: core proven on every clean girl (movement proven 3/13 checked
  loading today); sprint-with-ball variants; tired/late-game versions.
- Pipeline (the one perfect remap route, movement-fix method): hips height +
  rest pose first, bone map per rig family, global-space rotation transfer,
  root-motion + foot-contact cleanup, blending state machine, soft joint
  limits (free/soft/hard zones), Blender own glTF exporter morphs-on,
  read-back verify. Every sport layer below plugs into this, never a second
  pipeline.

## 2. Ball sports

### Football (league core sport)
Families (14): stance/snap, handoff, carry run, juke/dodge, spin, stiff-arm,
hurdle/jump, throw, catch, block, tackle (hit), tackled (fall), kick/punt,
celebration.
Have: CMU throw/catch football 33/34 (4, paired), shared run core, balls
wiring lane (football in game), field-motion lane proving run/tackle/jump/
dodge/spin carrying football in default attires.
Owed: carry/juke/spin/stiff-arm/tackle families as paired clips (paired row
0%); source games Madden/NCAA/Backbreaker/Blitz The League catalogued in
DEEP-PHYSICS-GAMES.md, extraction owed smallest-first.
Shared: run core with soccer. Specific: carry posture, contact/tackle.

### Basketball
Families (14): dribble (stationary/move/crossover), guard stance + slide,
shoot (set/jump/layup/dunk), pass, catch, rebound jump, block, steal reach,
screen, post-up, free throw, celebration.
Have: CMU dribble/shoot subject 6 (15), Basketball subject 102 (33),
nursery/basketball 26 (11). Ball wired by balls lane.
Owed: guard-slide, dunk, post-up families proven on girls; source NBA
2K/Live/Street motion-matching reference (polish, never contact substitute).
Shared: run/jump core. Specific: dribble hand-ball sync, low guard movement
— Jay's point, basketball moves different, own layer.

### Soccer
Families (12): dribble run, kick/pass, shoot, header, tackle slide, goalie
dive/catch, throw-in, corner kick, penalty, juggle, celebration, fall/foul.
Have: CMU kick soccer ball 10 (6) + 11 (1), shared run core, soccer ball
in hand (vintage brown, flaw named).
Owed: dribble-at-feet, header, goalie families; source FIFA/FC + FIFA
Street catalogued.
Shared: run core with football (closest pair). Specific: ball at feet,
kicking leg families.

### Swimming
Families (10): dive start, freestyle, backstroke, breaststroke, butterfly,
turn/flip, finish touch, tread water, climb out, poolside idle.
Have: CMU Swimming 125 (7) + Swimming 2 126 (14).
Owed: water physics/buoyancy wiring, stroke families proven on girls in
pool place (places to play 1/5, pool owed); source Olympic/swimming games.
Shared: almost none — water body setup is its own core. Specific: all.

### Track / athletics
Families (10): sprint start (blocks), sprint, hurdle, long jump, high jump,
relay handoff, shot put, javelin, discus, finish lean/celebration.
Have: CMU run/jump subjects above; track place owed.
Owed: blocks start, hurdle, throws families; source Olympic games.
Shared: sprint core with football/soccer. Specific: starts, hurdles, throws.

## 3. Combat modes (from MODES-MAP, Muay Thai added by Jay Dec 11)

Boxing 12 families · Fighter3D 16 · BJJ 18 · Amateur folkstyle 14 ·
Pro wrestling 20 · Olympic freestyle+Greco 15 · UFC MMA 22 · Pride 24 ·
Street 20 · **Muay Thai 16 (new)**: stance/bounce, teep, round kick,
knee (straight/clinch), elbow (horizontal/spinning), clinch neck wrestle,
check/block shin, sweep, catch-kick counter, Wai Kru entrance, get-hit,
knockdown/get-up, corner, win/lose.
Combat total: 177 family-slots if separate; shared base (idle, footwork,
get-hit, fall, get-up, clinch entries) makes real build smaller.
Have: UAL1 combat 4 clips, CMU fight/action 148 catalogued, Laura moveset
(17 strikes/6 grapple/22 ground/13 wrestling), BJJ graph 14/70/21,
move banks as lists (wrestling 4,409, Tekken 3 4,648, WMXIX 169, DOA 146,
VF 144). Owed: paired grapple/clinch clips (0%), Fight Night Champion
100% pull (headline, combat-gaps lane), UFC/Pride/BJJ pulls smallest-first,
Muay Thai source hunt (UFC/Fight Night libraries + Thai stadium games
catalogue owed).
Shared combat core: stance/footwork, striking contact by aim, clinch,
get-hit, fall/get-up, injury states on body. Specific per discipline:
rules, legal weapons, ground game depth, place (ring/cage/mat/street).

## 4. Shared vs specific, plain

Share: run/jog/sprint/turn/jump/fall/get-up/celebrate core across football,
soccer, basketball, track; stance/footwork/get-hit/fall core across combat.
Never share blindly: basketball dribble/guard, soccer ball-at-feet, football
carry/tackle, swimming strokes, BJJ ground, Pride grounded strikes, Muay
Thai clinch knees/elbows. Same core, sport layer on top — Jay's design.

## 5. Proof state + next pulls smallest first

Proof in hand: Lucia movement pilot MP4 (shared-core run method proven),
balls wiring + field-motion lanes proving football variants now — this lane
does not duplicate their scene. Owed proof: same girl, same core run, three
sport layers (football carry / soccer dribble / basketball dribble+guard)
side by side MP4 once field lane lands.
Next pulls: 1) GrappleMap (tiny) 2) fightnight.bms + tools 3) Def Jam /
Pride / Fight Night R3 disc spike 4) Fight Night Champion 5.36 GB 5) UFC.
Board rows move only on counted in-game proof.
