# SIGNATURE MOVES — Nicknames, Dances, Celebrations, Jumps, Spins

Built 2026-12-03, boss's order: every girl gets a nickname, a signature
touchdown dance, a signature basketball celebration, her own jump and
spin — and every signature runs through the physics layer in **3 dynamic
variations** so it never plays the same way twice.

## The animation shelf (what each move is built from — all owned)

| Code | Source |
|---|---|
| **R09** | Anderson Rohr Pack 09 — Basketball (23 clips: 6 dribbles, chest/behind-back passes, defense + blocks, layup, jump shot, 2 slam dunks, free throw) |
| **R05** | Anderson Rohr Pack 05 — Soccer (21 clips: kicks, juggling, throw-ins, **3 goal celebrations**, GK saves, defending, referee cards) |
| **R06** | Anderson Rohr Pack 06 — Fitness (22 clips: runs, jumping jacks, standing jump, lunges, squats, biceps pose, stretches) |
| **R04** | Anderson Rohr Pack 04 — Crowd Reactions (22 clips: clapping, fist-up cheering, swaying arms, pointing-and-cheering, selfies, head dancing) |
| **R03** | Anderson Rohr Pack 03 — Talking & Interacting (17 clips: conversation, point-and-walk, seated gesturing, sofa laugh, wave) |
| **CA** | CustomAnims add-on + GTA's own anim library (dances, taunts, gestures — the add-on is on disk, it is how custom anims load in game) |
| **CMU** | **BUILD** — retarget from the CMU mocap database (subjects 6/13/86/124 already pulled; the Diffeomorphic/CMU retarget path lives in the physics-playground repo) |

## The physics layer (why no two plays match)

Every signature below plays through the league physics layer: **Wiggle 2**
(wiggle_2_ultimate, in our physics-playground repo) on hair, chest, butt,
and loose cloth, plus the **Nivinha jiggle presets** (Low / Med / Hard —
pulled from the Janet + BikerChic donor files) on the body. The clip
gives the bones; the physics gives the follow-through, and follow-through
depends on how fast she was moving, which way she lands, and who is near
her. Each girl's block lists her 3 variations:

- **V1 — Loose:** ragdoll-lite finish. The last half-second hands over to
  physics: she settles with real momentum, hair and body keep swinging a
  beat after the clip ends.
- **V2 — Heavy:** jiggle preset kicked up one level (Med→Hard). Bigger
  overshoot on chest/butt/hair — the move reads larger and bouncier.
- **V3 — Contact:** if a teammate, opponent, or the floor/padding is in
  reach, a soft collision bounce plays off it — she bumps, rebounds, and
  recovers differently every time. Alone, she bounces off her own landing
  instead.

Nicknames are original, built from her look, team, and job — except
Rosa, Brick, and Karlach, who keep theirs.

---

# ATLANTA ALPHAS

**Rosa Delgado — "The Captain"** (PG / QB, captain)
- TD dance: the Captain's Salute-and-Spin — throws the ball to the ref, salutes the crowd, one full spin. [CA taunt + R06 spin-turn retarget]
- BB celebration: after a made shot — the play-caller point: points at the teammate who set the screen, then at the crowd. [R03 point-and-walk]
- Jump: captain's vertical — straight-up two-hand reach, R06 standing jump. · Spin: R09 behind-the-back dribble spin.
- Physics: V1 salute lands loose, hair swings over one shoulder / V2 salute pops with chest bounce on the spin stop / V3 spins off a teammate's shoulder bump into the salute.

**Summer Brooks — "Sunshine"** (SG / WR, Beach 01)
- TD dance: the Beach Shimmy — hips side to side, arms up like a wave. [CA dance]
- BB celebration: after a three — blows a kiss to the crowd, both hands. [R04 pointing-and-cheering base + CA kiss]
- Jump: beach-volleyball leap, one arm high. [R06 standing jump] · Spin: R09 crossover spin, low and quick.
- Physics: V1 lands soft, whole body ripples like water / V2 shimmy goes full bounce — hair flies / V3 bumps hips with the nearest teammate mid-shimmy, both laugh it off [R03 laugh layered].

**Coral Reyes — "The Reef"** (SF / RB, Beach 02)
- TD dance: the Ground-Pound — two fists down, then a chest pop. RB energy: she ran through people, the dance says so. [R06 squat-power base]
- BB celebration: after a layup — the reef flex: both arms curled, holds it two beats. [R06 biceps pose]
- Jump: power hop off two feet, knees up. [R06 standing jump, heavy variant] · Spin: R09 spin move off the dribble, shoulder-first.
- Physics: V1 pound shakes loose change — heavy settle, afro bounces / V2 ground-pound with Hard jiggle — the floor hit reads through her whole body / V3 shoulder-bumps the goalpost pad and rebounds into the flex.

**Ruby Hart — "Heartbreaker"** (PF / TE, Stripper 02)
- TD dance: the Pole Spin (stage-style, on the goalpost — clean version: a full spin around the post, leg kick out). [CMU BUILD — dance subject retarget]
- BB celebration: after a score — draws a heart in the air with both hands, then "breaks" it with a chop. [CA gesture build]
- Jump: split-leg stage jump. [CMU BUILD] · Spin: R09 spin + hair-whip finish.
- Physics: V1 spin bleeds speed slowly, hair wraps and releases / V2 kick-out lands with maximum bounce / V3 uses the goalpost as the contact — swings around it, physics decides how many turns.

**Brenda "Brick" Mason — "Brick"** (C / Line, Bodybuilder — keeps her name)
- TD dance: the Brick Wall — plants both feet, crosses arms, DOESN'T dance; the crowd dances around her. Then one slow double-biceps. [R06 biceps pose, held]
- BB celebration: after a block — the wall stare: shakes one finger "not here," slow. [CA taunt]
- Jump: the heaviest vertical on the team — low, loud landing. [R06 standing jump, mass-scaled] · Spin: she doesn't spin — her "spin" is a stiff-arm pivot, body as the door. [R05 defending base]
- Physics: V1 landing thuds — jiggle near zero (muscle is firm), dust-off stomp settles her / V2 even Brick bounces once on the flex — crowd goes louder / V3 contact variant: a teammate runs INTO her celebrating and bounces off; Brick doesn't move. The joke is physics-true (her Mass 82+).

**Tara Vale — "The Sub"** (bench / utility, Topless 01)
- TD dance: the Bench Eruption — she does it FROM the bench first (jumps up, towel wave), then on the field. [R04 fist-up cheering]
- BB celebration: towel-wave + both arms up, bench-warmer pride. [R04 swaying arms]
- Jump: eager two-foot bounce, hands high. [R06 jumping jacks base] · Spin: R09 quick guard spin.
- Physics: V1 towel keeps swinging after she stops / V2 bounce carries her a step forward / V3 bumps the bench row — the whole bench bounces in a wave down the line.

**Diamond Cole — "Ice"** (bench / Line-utility, Stripper 01)
- TD dance: the Diamond Cutter — hands make a diamond over her head, drops into a slow strut. [CA dance build]
- BB celebration: after a steal — brushes ice off both shoulders, cold stare. [CA gesture]
- Jump: high, straight, stuck landing — gymnast-clean. [R06 standing jump] · Spin: R09 spin with a head-flick finish.
- Physics: V1 landing is TOO clean — one tiny hair sway, that's all (her brand: control) / V2 strut gets loose hips — the ice melts a little / V3 shoulder-checks a teammate mid-strut and keeps strutting, unbothered.

**Lexi Lane — "Fast Lane"** (bench / WR, StripperLite)
- TD dance: the Victory Lap — she just keeps running: a full lap of the end zone, arms out like a plane. [R06 forward run loop]
- BB celebration: after a fast-break score — the plane arms, gliding back on defense. [R06 run + CA arms]
- Jump: long one-foot launch, sprinter style. [CMU BUILD — run/jump subject] · Spin: R09 spin at full speed, the fastest spin on the team.
- Physics: V1 lap ends in a skid-stop, hair streaming behind / V2 plane arms wobble with bounce at speed / V3 weaves through teammates — every near-miss is a real physics dodge, different path every play.

---

# THE HELLHOUNDS (demon team)

**Karlach — "Mama K"** (PG / QB, leader — keeps her name)
- TD dance: the Infernal Stomp — stomps a circle, horns up, roars at the sky; fire in her chest glows with the stomp beat. [R06 power squat base + CA roar]
- BB celebration: after an assist — the general's point: two fingers, "you, there, GO," then a fist pump. [R03 point-and-walk + R04 fist-up]
- Jump: amazon leap — huge two-foot vertical, one fist up. [R06 standing jump, scale 1.15] · Spin: R09 spin with a tail-sweep (her tail is a physics bone — it leads the spin).
- Physics: V1 stomp lands loose — tail and hair settle last, embers shake off / V2 stomp with Hard jiggle — the whole front line feels it / V3 shoulder-bumps a lineman on the way — she keeps stomping, he staggers (Mass 88 wins).

**Mileena — "The Maw"** (SG / Line-edge, Tarkatan teeth)
- TD dance: the Fang Flash — pulls her veil down, shows the teeth, snaps it back, hisses a little dance. [CA dance build — the veil is cloth physics]
- BB celebration: after a steal — the bite mime: chomps the air twice toward the girl she robbed. [CA taunt]
- Jump: feral crouch-leap, claws out. [CMU BUILD — animal-move subject] · Spin: R09 spin, low like a hunting cat.
- Physics: V1 veil keeps fluttering after the flash / V2 hiss lands with chest bounce — teeth out longer / V3 spins off an opponent's hip-check — comes out of it already biting air.

**Malevola — "Mal"** (SF / WR, red demon — OWNED)
- TD dance: the Horn Shake — grabs her own horns, shakes her head side to side, then a hip pop. [CA dance]
- BB celebration: after a score — blows a little flame-kiss (hand out, palm up, like holding fire). [CA gesture]
- Jump: demon hop with a wing-flap arm sweep. [R06 standing jump] · Spin: R09 spin, skirt/hair flare out.
- Physics: V1 horns wobble a half-beat after the shake stops / V2 hip pop with Hard preset — maximum demon bounce / V3 flame-kiss hand bumps a teammate's — the "flame" passes, both do it.

**Lilith, Diablo 4 v2.0 (Vana3D) — "The Queen"** (PF / TE)
- TD dance: the Throne Sit — mimes sitting on an invisible throne mid-end-zone, crosses her legs, waves like royalty. [R03 seated gesturing base]
- BB celebration: after a score — the royal wave, slow, bored, devastating. [R03 wave]
- Jump: slow majestic rise, wings spread wide on the way up. [CMU BUILD] · Spin: R09 spin at walking pace — a queen doesn't hurry.
- Physics: V1 wings settle feather by feather after landing / V2 throne-sit bounces once on the "cushion" / V3 a teammate "kneels" into her path — she steps over them without breaking the wave.

**Lilith REWORK (Plague of Humanity) — "The Mother"** (C / Line, horned winged queen)
- TD dance: the Wing Span — spreads both wings full wide, slow turn so everyone sees, folds them with a SNAP. [CMU BUILD — wing rig is hers, from her own file]
- BB celebration: after a block — one wing sweeps out and "brushes" the shot away again. Slow clap from one hand. [CA]
- Jump: the biggest jump on the team — wings beat once mid-air. [CMU BUILD] · Spin: R09 spin, wings half-open — she takes up the whole lane.
- Physics: V1 wing fold snap ripples through her whole body / V2 landing wing-beat blows dust — chest and hair bounce hard / V3 wing tip clips a defender — she spins off it, wing folds over her like a shield.

**Millie — "Shortstack"** (bench / RB, imp demon)
- TD dance: the Imp Bounce — just bounces. Everywhere. Off the ground, off the goalpost, off a teammate. [R06 jumping jacks, sped up]
- BB celebration: after a score — climbs the nearest tall teammate like a tree, sits on their shoulder, fist up. [CMU BUILD — climb]
- Jump: spring-loaded imp hop, knees to chest. [R06 standing jump, petite scale] · Spin: R09 spin so fast she blurs — imp speed.
- Physics: V1 bounce never quite stops — she's still jiggling at the huddle / V2 every bounce gains height (imp chaos) / V3 the whole dance IS contact: each bounce off a body goes a random direction.

**Succubus 4K (BRANDON-KRANAWAY) — "Suki"** (bench / WR)
- TD dance: the Heart-Tail — her tail draws a heart in the air, then she blows a kiss that the tail "catches." [CA dance build — tail is a wiggle bone]
- BB celebration: after a three — hip sway + wink + tail curls into a heart over her head. [CA]
- Jump: floating hop — hangs a half-second too long (succubus hover, wing micro-flap). [CMU BUILD] · Spin: R09 spin, tail spirals around her.
- Physics: V1 tail keeps drawing shapes after she stops / V2 kiss-blow with full bounce — wings flutter / V3 tail wraps a teammate's arm mid-spin and unspools her out of it.

**Day of the Dead Baker — "La Catrina"** (bench, skull face paint — OWNED)
- TD dance: the Skeleton Shimmy — loose-limbed bone-rattle dance, every joint wiggles like a skeleton puppet. [CA dance + full-body Wiggle 2 at high looseness — this dance is WHY the physics layer exists]
- BB celebration: after a score — mimes sprinkling sugar skulls, tosses "flower petals" (hands up, fingers flutter down). [R03 gesturing]
- Jump: marionette jump — limbs trail like strings pulled her up. [CMU BUILD] · Spin: R09 spin with ragdoll-lite arms the whole way.
- Physics: V1 the shimmy never fully stops — bones keep rattling into the next play / V2 looseness maxed — she nearly falls apart, catches herself / V3 bumps a teammate — the rattle passes INTO them for a beat (shared physics impulse).

**Cerberus (Helltaker) — "Cerbie"** (bench)
- TD dance: the Triple Threat — three head-turns (left, center, right — for her three-dog energy), then a group-hug tackle of the nearest teammate. [R04 pointing-and-cheering ×3]
- BB celebration: after a score — demands a hug from two teammates at once, arms wide. [R03 gesture]
- Jump: puppy pounce, both feet, front paws up. [R06 standing jump] · Spin: R09 spin chasing her own "tail" one full turn — dog joke, lands dizzy once in a while (physics decides).
- Physics: V1 dizzy wobble after the spin — real balance physics / V2 hug lands with a bounce that lifts the teammate's feet / V3 pounce bounces off the padding back into play.

**Lucifer (Helltaker) — "Luci"** (bench, demon CEO)
- TD dance: the CEO Strut — walks the end zone like a boardroom, adjusts an invisible tie, one finger-gun at the crowd. [R03 point-and-walk, slow]
- BB celebration: after a score — checks an invisible watch. "Took you long enough." Turns away. [CA taunt]
- Jump: barely jumps — a small, dignified hop; the insult is the point. [R06 standing jump at 30% height] · Spin: one slow heel-turn, boardroom style.
- Physics: V1 even her tiny hop gets a hair-settle — perfection takes a beat / V2 finger-gun recoils with a bounce she pretends not to notice / V3 struts THROUGH a celebrating teammate — shoulder contact, neither breaks stride.

**Beelzebub (Helltaker) — "Bee"** (bench, fly demon)
- TD dance: the Fly Buzz — fast little wing-buzz shakes, zips side to side in short bursts. [CA dance build, wing bones]
- BB celebration: after a score — narrates it: grand hand gestures like telling an epic story. [R03 seated gesturing, standing]
- Jump: buzz-hop — three tiny jumps in a row, never touching down long. [R06 jumping jacks cut] · Spin: R09 spin with wing-buzz blur.
- Physics: V1 buzz keeps going in her wings after her feet stop / V2 bursts get bouncier — she drifts off-line / V3 zips between teammates — every pass is a near-collision the physics steers.

**Hsien-Ko — "The Sleeves"** (bench, undead clawed monster woman)
- TD dance: the Sleeve Wave — her huge sleeves hide her hands; she waves both sleeves in big circles, then CLAWS pop out at the end. [CA dance build]
- BB celebration: after a block — claws out, ten little slashes in the air, sleeves drop back over them. [CA]
- Jump: floaty undead hop — she's a jiangshi, the hop is stiff-legged, arms straight out front (the classic pose). [CMU BUILD] · Spin: R09 spin, sleeves spiral like ribbons.
- Physics: V1 sleeves keep circling a full turn after she lands / V2 claw pop with Hard jiggle — sleeves snap like flags / V3 sleeve catches a teammate's arm mid-spin — they untangle laughing.

---

# SLEEPY HOLLOW MYTHICS (fantasy / alien team)

**Assumi (Mustard) — "Sumi"** (PG / QB — OWNED)
- TD dance: the QB Bow — takes a little court bow, then finger-guns both receivers who ran the route. [R03 point-and-walk]
- BB celebration: after an assist — spins the ball on one finger, taps it to the scorer. [CA prop gesture]
- Jump: neat two-foot guard jump. [R06 standing jump] · Spin: R09 behind-the-back spin, her best move.
- Physics: V1 bow lands loose, ponytail swings over / V2 finger-guns recoil with bounce / V3 ball-spin hand bumps the scorer's — the ball wobbles, she saves it one-handed.

**FemHawke — "Hawke"** (SG / WR)
- TD dance: the Champion's Mark — draws her own war-paint stripe mime across her face, plants a fist. [CA gesture]
- BB celebration: after a score — sword-salute mime (she's a warrior; the salute is the brand). [CA]
- Jump: warrior leap, one knee up. [CMU BUILD] · Spin: R09 spin with a shoulder roll out.
- Physics: V1 salute arm settles with weight — she feels heavy, armored / V2 war-paint mime smears with a bounce / V3 spins off a defender's bump into the salute, no stumble.

**Huntress Lite (AHTu20) — "Huntress"** (SF / RB — OWNED)
- TD dance: the Trophy Lift — mimes lifting the ball like a hunt trophy over her head, roars small. [R06 squat-to-stand lift base]
- BB celebration: after a layup — the tracker crouch: touches the floor, "reads the trail," points the way back on defense. [R06 lunge base]
- Jump: stalking pounce — low, long, quiet landing. [CMU BUILD] · Spin: R09 spin hugging the ball like prey.
- Physics: V1 pounce lands silent — almost no jiggle (hunter's control) / V2 trophy lift bounces the ball in her grip / V3 crouch bumps a teammate's leg — she rolls out of it, still tracking.

**Female Draenei (Mustard) — "Draena"** (PF / TE — OWNED)
- TD dance: the Hooves Stomp — two heavy hoof stomps, tail sways, arms raised to the Light. [R06 power base + tail wiggle bone]
- BB celebration: after a score — the blessing: palm out over the scorer's head, gentle nod. [R03 gesture]
- Jump: tall alien leap, tail streams behind. [R06 standing jump, tall scale] · Spin: R09 spin — hooves make it deliberate, one clean turn.
- Physics: V1 tail settles last, slow and heavy / V2 stomps with Hard preset — ground-feel through the whole body / V3 blessing hand lands on a ducking teammate — becomes a head-pat, crowd loves it.

**Sheeva (MK9 Revised) — "Four Arms"** (C / Line, ~7'6" Shokan)
- TD dance: the Four-Arm Wave — all four arms roll in sequence, top pair then bottom pair, ending in a ground shake. [CMU BUILD — her rig has the extra arms; the wave is built on her own skeleton]
- BB celebration: after a block — catches the blocked ball with a lower hand while the top pair flexes. Four arms means she celebrates AND keeps the ball. [CMU BUILD]
- Jump: giant's jump — all four arms windmill once on the way up. [CMU BUILD] · Spin: R09 spin is a two-turn minimum — too much mass for one.
- Physics: V1 landing is an event — the floor bounce travels up four arms in sequence / V2 Hard preset — the wave ripples top-to-bottom like a stadium wave / V3 contact: TWO teammates can bump her at once, one per side — she catches both with the spare arms.

**Zero Gravity Alien — "Zee"** (bench, QUEUED — RenderHub queue)
- TD dance: the Zero-G Float — rises on her toes and "floats" in a slow circle, arms drifting like she's underwater in space. [CMU BUILD]
- BB celebration: after a score — the antenna wave: two fingers up like antennae, wiggles them, "signal received." [CA gesture]
- Jump: moon jump — up slow, hang, down slower. [CMU BUILD] · Spin: R09 spin in slow motion — she spins at half speed and it's somehow harder to guard.
- Physics: V1 float settle takes forever — gravity is a rumor / V2 antenna wiggle with full bounce / V3 floats INTO a teammate — contact in zero-G: both drift a step together.

**Urbosa — "The Tempest"** (bench / Line, ~6'9" Gerudo champion)
- TD dance: the Lightning Snap — snaps her fingers high, strikes a champion's pose, hair like a banner. [CA taunt-pose]
- BB celebration: after a score — the Urbosa nod: chin up, one hand on hip, the proudest nod in the league. [R03 gesture]
- Jump: champion's leap, scimitar-salute arm. [R06 standing jump, tall scale] · Spin: R09 spin with a full hair-whip — her hair is half her silhouette.
- Physics: V1 hair settles over a full second — it's a sail / V2 snap with Hard jiggle — the pose pops / V3 hair-whip catches a teammate's face mid-spin (soft contact) — she flips it back, unbothered.

**Gerudo Lady 1 — "Saffron"** (bench / WR)
- TD dance: the Desert Shimmy — Gerudo hip shimmy with a veil-arm sweep. [CA dance]
- BB celebration: after a catch-and-score — gold-flash: wrists cross, uncross, sparkle hands. [R04 swaying arms]
- Jump: dancer's leap, pointed toes. [CMU BUILD] · Spin: R09 spin, veil arms wide.
- Physics: V1 shimmy ripples loose and long / V2 veil sweep bounces with her / V3 spins veil-first into a teammate — the veil drapes them both for a beat.

**Gerudo Lady 2 — "Topaz"** (bench)
- TD dance: the Twin Shimmy — same family as Saffron's but mirrored, with a hip-check finish (the two Gerudo girls' dances are built to sync when they score together). [CA dance]
- BB celebration: after a score — blows sand off her palm toward the bench. [CA gesture]
- Jump: dancer's leap, scissor legs. [CMU BUILD] · Spin: R09 spin low, like a dust devil.
- Physics: V1 dust-devil spin keeps a half-turn of drift / V2 hip-check finish bounces twice / V3 the sync rule: if Saffron is near, physics bumps them hip-to-hip and the dances merge.

**Morrigan (Dragon Age) — "The Witch of the Wilds"** (bench)
- TD dance: the Shapeshift Tease — crouches like a beast, rises like a queen, hair flick — two characters in four seconds. [CMU BUILD]
- BB celebration: after a score — the swamp-smirk: touches two fingers to her lips, blows "pollen" at the defender. [CA gesture]
- Jump: beast-bound — crouch to leap, animal-style. [CMU BUILD] · Spin: R09 spin that starts animal-low and ends standing tall.
- Physics: V1 the rise finishes with a hair-settle like a cloak dropping / V2 beast crouch bounces predatory / V3 spins past a defender's reach — cloak-brush contact, gone.

...[truncated 15842 chars]
---

# CAROLINA CLOTHED'S (clothed team — stock girls, stock outfits)

Team note: their signatures are built to read IN their stock outfits —
no layer swaps, per the team rule. Business suits, runner gear, tennis
whites: the dances work with what each girl already wears.

**Business 02 — "The Boss"** (PG starter)
- TD dance: the Boardroom Strut — power-walks the end zone, phone-to-ear mime, hangs up on the crowd. [R03 point-and-walk]
- BB celebration: after an assist — the executive nod + finger-point "you're hired" at the scorer. [R03]
- Jump: pencil-skirt hop — small, neat, lands in heels like it's nothing. [R06 standing jump, small] · Spin: R09 spin in a business skirt — one tight turn, papers-in-hand energy.
- Physics: V1 skirt hem settles with office neatness / V2 the hang-up mime gets a bounce — even the Boss loosens up / V3 struts through a teammate — briefcases-and-shoulders contact, nobody stops.

**Runner — "Roadrunner"** (SG starter)
- TD dance: the Victory Jog — keeps jogging in place, checks her watch, fist pump without breaking stride. [R06 forward run loop]
- BB celebration: after a three — the sprinter's lean at an invisible finish line, then jogs back. [R06 run]
- Jump: hurdler's leap, lead leg straight. [CMU BUILD] · Spin: R09 spin at jog speed.
- Physics: V1 ponytail streams, settles in rhythm with her steps / V2 watch-check bounces — she's still moving / V3 jogs a circle AROUND a celebrating teammate — orbit contact, no collision, all flow.

**Fitness 01 — "Flex"** (SF starter)
- TD dance: the Flex-Off — front double-biceps, side chest, most-muscular, done like a posing routine. [R06 biceps pose sequence]
- BB celebration: after a score — one biceps kiss, then points at it. [R06 biceps pose]
- Jump: tuck jump, gym-clean. [R06 standing jump] · Spin: R09 spin into a lunge pose. [R06 lunges]
- Physics: V1 poses hold firm — muscle doesn't jiggle, the SHIRT does / V2 most-muscular with a bounce — the routine overshoots / V3 flexes INTO a teammate's flex — pose-off contact, crowd picks a winner.

**SouCent 03 — "Southside"** (PF starter)
- TD dance: the Southside Shuffle — neighborhood two-step, shoulders rolling, invites the crowd in. [CA dance]
- BB celebration: after a score — the block-party point: points at three sections of the crowd, one by one. [R04 pointing-and-cheering]
- Jump: two-step hop, landing in rhythm. [R06] · Spin: R09 spin with a shoulder roll.
- Physics: V1 shuffle keeps rolling a beat after the music in her head stops / V2 Hard-ish bounce — the shuffle gets big / V3 pulls a teammate INTO the two-step — contact starts a duet.

**FatBla 01 — "Big Bla"** (C starter)
- TD dance: the Big Girl Bounce — plants, bounces twice with everything she's got, arms up. The crowd's favorite center dance. [R06 squat-bounce base]
- BB celebration: after a rebound-and-score — the belly-first bump toward the defender, gentle, devastating. [CA]
- Jump: center's jump — not high, but the landing is a postcode change. [R06 standing jump, heavy] · Spin: R09 spin — slow, unstoppable, like a merry-go-round.
- Physics: V1 bounce settles in waves — longest settle time on the team / V2 Hard preset — the bounce is a main event / V3 the gentle bump is real physics: defenders give ground or get moved (Mass does the talking).

**Fitness 02 — "Second Rep"** (bench / Line starter)
- TD dance: the Rep Counter — does three squats counting on her fingers, because everything is a workout if you believe. [R06 squats]
- BB celebration: after a score — jumping jacks ×3, immediately, anywhere. [R06 jumping jacks]
- Jump: box-jump form, soft knees. [R06 standing jump] · Spin: R09 spin into a stretch — mid-celebration hamstring stretch. [R06 stretches]
- Physics: V1 squats settle rep by rep / V2 jacks bounce at tempo / V3 counts a teammate's celebration AS reps — touches their shoulder per rep, contact keeps count.

**Vinewood 01 — "Starlet"** (bench / WR starter)
- TD dance: the Red Carpet — struts, poses for invisible cameras, blows a kiss over her shoulder. [R03 point-and-walk, glam variant]
- BB celebration: after a score — the paparazzi pose: three quick poses, flash-flash-flash. [R04 selfies base]
- Jump: star jump — literally, arms and legs out like a star. [R06 jumping jacks, held] · Spin: R09 spin with a hair-flip for the cameras.
- Physics: V1 hair-flip settles in slow glamour / V2 poses pop with bounce — the cameras love it / V3 struts into a teammate — they pose TOGETHER, contact becomes a photo op.

**BevHills 01 — "Bougie"** (bench / WR starter)
- TD dance: the Shopping Bag Swing — mimes carrying four bags, struts, drops them all for a hair toss. [CA dance build]
- BB celebration: after a score — the valet point: tosses invisible keys, "keep the change." [R03 gesture]
- Jump: dainty hop, ankles together, shopping bags up. [R06, small] · Spin: R09 spin, one shopping-bag arm out like a ballerina with priorities.
- Physics: V1 bags keep swinging after the drop mime / V2 hair toss with full bounce / V3 swings a "bag" into a teammate's hands — they catch the mime and carry it off.

**SpyActress — "Double Agent"** (bench / football QB starter)
- TD dance: the Cover Blow — looks left, looks right, finger-to-lips "shh," then a sudden spin away. [CA build]
- BB celebration: after a score — talks into her wrist like a radio, nods at nothing, walks off. [R03 seated gesturing, standing]
- Jump: agent leap — sideways, silent landing. [CMU BUILD] · Spin: the fastest R09 spin on the Carolina team — spy exits.
- Physics: V1 even silent landings get one hair sway — she's not a ghost / V2 the shh gets a bounce — cover blown by physics, she re-covers / V3 spins out THROUGH two teammates — double contact dodge, gone before the huddle forms.

**Yoga — "Zen"** (bench / rotation)
- TD dance: the Sun Salutation — a slow yoga flow in the end zone while everyone else screams. The contrast IS the dance. [R06 stretches sequence]
- BB celebration: after a score — tree pose, hands at heart, one serene nod. [R06 stretch hold]
- Jump: she doesn't jump — she RISES into a standing split reach. [CMU BUILD] · Spin: the slowest spin in the league — a full tai-chi turn. [CMU BUILD]
- Physics: V1 the flow settles like water — longest, smoothest settle / V2 even Zen bounces once — enlightenment includes jiggle / V3 a teammate crashes into her flow — she absorbs it INTO the pose (contact becomes balance).

**Hipster 01 — "Vinyl"** (bench / rotation)
- TD dance: the Obscure Reference — a dance nobody recognizes, done ironically, which makes it cool. Finger-guns, but make it vintage. [CA dance build]
- BB celebration: after a score — mimes dropping a needle on a record; the "song" starts, she nods along. [CA gesture]
- Jump: ironic hop — barely leaves the ground, lands like she meant it. [R06, tiny] · Spin: R09 spin with a record-scratch stop (freeze mid-turn, DJ mime).
- Physics: V1 the freeze wobbles — physics doesn't do ironic / V2 hop gets an unironic bounce / V3 needle-drop hand lands on a teammate's head — becomes a DJ scratch on them.

**FatCult 01 — "Mama Cult"** (bench / Line starter)
- TD dance: the Commune Sway — arms wide, sways like leading a very chill ceremony, beckons everyone in. [R04 swaying arms]
- BB celebration: after a score — the group-hug call: opens her arms until two teammates accept. [R03 gesture]
- Jump: earth-mother hop — grounded, warm, lands soft. [R06, heavy-soft] · Spin: R09 spin, skirts-and-calm, a slow revolution.
- Physics: V1 sway continues into the huddle — she's still swaying at the play call / V2 Hard preset — the beckon bounces invitingly / V3 the hug call IS contact — physics decides who gets hugged first.

**Skater — "Kickflip"** (rotation / RB starter)
- TD dance: the Kickflip — mimes popping a board, "lands" it, rolls away on air. [CMU BUILD — skate subject]
- BB celebration: after a score — fingerboard on the scorer's shoulder: tiny ollie mime, huge grin. [CA gesture]
- Jump: ollie — knees yanked to chest, board or no board. [CMU BUILD] · Spin: R09 spin becomes a 360 shove-it — feet shuffle the full circle.
- Physics: V1 the "landing" rolls out — momentum carries her three steps / V2 ollie bounces on touchdown / V3 rolls THROUGH the huddle — contact slalom, never the same line twice.

**Tennis — "Ace"** (rotation / TE starter)
- TD dance: the Trophy Kiss — mimes the tennis trophy lift, kisses it, holds it for the cameras. [R06 lift base]
- BB celebration: after a score — the serve-toss fist pump: tosses an invisible ball, "serves" a fist pump. [CA]
- Jump: serve jump — up on toes, arm at full stretch. [R06 standing jump, tall] · Spin: R09 spin with a backhand follow-through finish.
- Physics: V1 trophy lift settles with whites-and-polish neatness / V2 fist pump bounces — game, set, bounce / V3 backhand finish brushes a teammate — becomes a doubles high-five.

**FatWhite 01 — "Big Whit"** (rotation / Line starter)
- TD dance: the Snowplow — arms out like a plow, shuffles forward clearing an invisible lane, then dusts her hands. [R06 squat-shuffle base]
- BB celebration: after a block — the plow stance: feet wide, "this lane is closed." [CA]
- Jump: line jump — up, out, down, done. [R06, heavy] · Spin: R09 spin — the plow turns, slowly, everything gives way.
- Physics: V1 shuffle settles in rolling waves / V2 dust-off with Hard bounce / V3 the plow is a contact machine — the spin moves whoever it touches, gently, inevitably.

**SouCent M 01 — "Mama South"** (rotation / Line starter)
- TD dance: the Cookout Slide — the electric-slide step every auntie knows, done with total authority. [CA dance — the slide]
- BB celebration: after a score — the plate pass: mimes handing a plate to the scorer, "eat, baby." [R03 gesture]
- Jump: slide-hop — up and one step over, mid-dance. [R06] · Spin: R09 spin that lands back in the slide, seamless.
- Physics: V1 the slide never fully stops — she's sliding into the next formation / V2 plate pass with a bounce — gravy stays ON, somehow / V3 pulls the nearest teammate into the slide — the line grows.

**GenHot 01 — "Genny"** (rotation / power-extra starter)
- TD dance: the Influencer — ring-light pose sequence: duck-face is banned, so it's power poses + a wink + the product-point (points at the ball like she's selling it). [R04 selfies base]
- BB celebration: after a score — the story post: frames the moment with her fingers, "captures" it, blows it a kiss. [CA gesture]
- Jump: photo jump — freezes at the top in a pose, somehow. [R06 standing jump, held] · Spin: R09 spin, hair arranged by the spin itself.
- Physics: V1 the frozen top-pose wobbles — physics refuses to freeze / V2 kiss-blow bounces — the story gets likes / V3 frames a TEAMMATE instead — contact: they pose, she "posts."

**EastSA 03 — "Eastside Liz"** (rotation / power-extra starter)
- TD dance: the Lowrider Bounce — hydraulics mime: crouch, pop, crouch, pop, like the car she arrived in. [R06 squat sequence, rhythmic]
- BB celebration: after a score — the Eastside point: two fingers up for the neighborhood, chin up. [R04 pointing-and-cheering]
- Jump: hydraulics hop — three bounces, each higher. [R06] · Spin: R09 spin with a lowrider lean — body angled like the car on three wheels.
- Physics: V1 the bounce rhythm fights the jiggle rhythm — two beats sync and unsync, never the same / V2 Hard preset — full hydraulic chaos / V3 leans INTO a teammate at the spin's low point — shared lean, both recover styling.

**Princess — "Her Highness"** (rotation / bench)
- TD dance: the Curtsy — a full royal curtsy in the end zone, then a pageant wave, both sides. [R03 wave + CA curtsy]
- BB celebration: after a score — accepts "flowers" from the crowd mime, cradles them, dabs a happy tear. [CA gesture]
- Jump: tiara hop — tiny, perfect, both feet together. [R06, small] · Spin: R09 spin like a music-box dancer — one slow, perfect turn.
- Physics: V1 the curtsy settles with trained grace — one hem sway / V2 pageant wave bounces — royalty, but make it sporty / V3 curtsies INTO a bowing teammate — contact becomes a royal receiving line.

**Golfer — "Birdie"** (rotation / bench)
- TD dance: the Hole-in-One — mimes the putt, watches it roll... drops! Fist pump, visor tip. [CA build]
- BB celebration: after a score — the golf clap: quiet little clap, for herself, very proper. [R04 clapping, small]
- Jump: the 18th-green leap — one fist-up jump, hat in hand. [R06 standing jump] · Spin: R09 spin with a driver follow-through finish.
- Physics: V1 the putt-watch lean settles slowly — suspense physics / V2 fist pump with a bounce — too loud for golf, perfect for here / V3 driver finish clips a teammate's cap — visor exchange, both tip and go.

---

# OVERWATCH SQUAD (franchise squad)

**Ana Amari — "Captain Ana"** (PG / QB, squad captain)
- TD dance: the Captain's Orders — points two receivers into place, then a crisp salute-shrug: job done. [R03 point-and-walk]
- BB celebration: after an assist — the sniper's calm: one finger up, "one" — counting her assists like targets. [CA gesture]
- Jump: veteran's hop — efficient, nothing wasted. [R06] · Spin: R09 spin with a healer's dart-check over her shoulder.
- Physics: V1 salute settles crisp — military neat / V2 even Ana gets a bounce on the count / V3 points THROUGH a teammate — they move where she points, contact becomes choreography.

**Widowmaker — "The Widow"** (SG / WR)
- TD dance: the Spider Pose — one leg up along the goalpost, slow head turn, ice cold. [CMU BUILD — contortion subject]
- BB celebration: after a three — the scope mime: one eye closed, finger-scope at the rim, "one shot." [CA]
- Jump: ballet leap — she was a dancer; the leap is art. [CMU BUILD] · Spin: R09 spin en pointe energy — ballerina turn with a sniper's stop.
- Physics: V1 the pose holds with inhuman stillness — one hair strand moves / V2 scope mime recoils soft / V3 leg-up pose uses a teammate AS the goalpost when the post is far — contact decides which.

**Pharah — "The Rocket"** (SF / Line, armoured)
- TD dance: the Rocket Jump — crouches, "launches" (jump), hovers a beat with jet arms, lands in a hero pose. [R06 standing jump + hover hold]
- BB celebration: after a block — the barrage point: points at the sky, "rain from above," smirks. [R04 pointing-and-cheering]
- Jump: the highest jump on the squad — armor and all. [R06 standing jump, big] · Spin: R09 spin with jet-turn arms.
- Physics: V1 landing is armor-heavy — small bounce, big settle / V2 hover wobbles — jets sputter with jiggle / V3 launches OFF a teammate's shoulder boost when one's near — contact decides the launch pad.

**Brigitte — "Brig"** (PF / TE)
- TD dance: the Shield Bash Bash — mimes a shield bash, then bashes the air twice more because it's fun. [R05 defending base]
- BB celebration: after a score — the armor pat: knocks her own chest twice, "still standing." [CA]
- Jump: shield-leap — up behind an invisible shield. [R06] · Spin: R09 spin with a mace-swing follow-through (mime).
- Physics: V1 bash lands with armor weight — straps and hair settle / V2 chest-knock bounces — the armor's padded, she feels nothing / V3 bashes INTO a teammate's shield-bash — double bash, both stagger one step, physics calls it a draw.

**Zarya — "The Bear"** (C / Line, biggest build on the squad)
- TD dance: the Weightlifter — mimes cleaning an enormous weight overhead, holds it, drops it, ROARS. [R06 squat-lift base]
- BB celebration: after a rebound — flexes one arm, kisses the bicep, points at the rim: "mine." [R06 biceps pose]
- Jump: strongwoman jump — the floor files a complaint. [R06, heavy] · Spin: R09 spin — a revolving door of muscle.
- Physics: V1 the "weight drop" shakes her settle for a full second / V2 Hard preset — the roar has visible physics / V3 the spin is a moving wall — contact moves everyone equally, which is to say, her way.

**Mercy — "Doc"** (bench / starter)
- TD dance: the Guardian Descent — arms spread like wings, slow-motion float down from a hop, staff-salute. [CMU BUILD — float]
- BB celebration: after a score — the check-up: mimes checking the scorer's pulse, gives a thumbs up. [R03 gesture]
- Jump: float hop — hangs, descends slow (her brand: gravity negotiates). [CMU BUILD] · Spin: R09 spin with a wing-sweep turn.
- Physics: V1 descent settles feather-soft / V2 thumbs-up with a gentle bounce — bedside manner, sporty edition / V3 floats INTO a hurt-feeling teammate — pulse check becomes real comfort contact.

**Symmetra — "The Architect"** (bench / starter)
- TD dance: the Geometry — builds invisible shapes in the air: triangle, square, perfect circle, steps through the circle. [CA gesture build]
- BB celebration: after an assist — the turret point: places three invisible turrets with three crisp points. [R03]
- Jump: precise hop — measured, symmetrical, lands on the exact spot. [R06] · Spin: R09 spin at a perfect 360 — she measured it.
- Physics: V1 even perfection settles — one strand out of place, she fixes it / V2 circle-step bounces — geometry with jiggle / V3 the circle "portal" — a teammate steps through it with her: contact makes it a duo move.

**Sojourn — "The Railgun"** (bench / RB starter)
- TD dance: the Slide — a full-speed slide across the end zone on her knees, arm cannon pointed back. [CMU BUILD — slide]
- BB celebration: after a fast-break — the overclock point: arm out, charges, "fires" a finger beam at the scoreboard. [CA]
- Jump: cyber-leg spring jump — too much bounce, on purpose. [R06 standing jump, springy] · Spin: R09 spin mid-slide — she spins WHILE sliding.
- Physics: V1 the slide's end is all physics — distance varies every time / V2 spring jump overshoots — she styles it out / V3 slide slaloms teammates' legs — contact map is different every play.

**Illari — "The Sun"** (bench / starter)
- TD dance: the Sunrise — rises from a crouch with arms opening like dawn, chin to the sky. [R06 squat-to-stand + CA arms]
- BB celebration: after a three — the solar flare: both hands burst open from her chest outward. [CA]
- Jump: dawn leap — slow up, glowing pause, down. [CMU BUILD] · Spin: R09 spin with a sun-ray arm finish.
- Physics: V1 the rise settles like light — gradual, warm / V2 flare bursts with bounce / V3 sunrise next to a teammate — her arms open around them: contact becomes an embrace shape.

**Junker Queen — "The Queen of Junkertown"** (bench / Line)
- TD dance: the Knife Throw — mimes throwing her knife, "pulls" it back by the magnet, catches it, grins at the crowd. [CA build]
- BB celebration: after a score — the axe mime: chops the air twice, rests the "axe" on her shoulder, dares anyone. [R05 defending base variant]
- Jump: punk leap — boots up, knees bent, loud. [R06] · Spin: R09 spin with a knife-hand sweep.
- Physics: V1 knife "return" wobbles her whole arm — magnet physics / V2 axe chops bounce her braids and belt / V3 pulls the knife back THROUGH a gap in teammates — the catch hand bumps the last one: contact tax.

**Sombra — "The Ghost"** (rotation / WR starter)
- TD dance: the Vanish — waves, "disappears" (drops into a crouch behind her own hands), pops up two steps left. Boop on the nearest nose. [CA build]
- BB celebration: after a steal — the hack: types on an invisible keyboard over the ball, "boop," walks off. [CA gesture]
- Jump: translocator hop — tosses an invisible beacon, "blinks" a step, catches herself. [CMU BUILD] · Spin: R09 spin that ends facing the WRONG way — on purpose. Probably.
- Physics: V1 the pop-up lands loose — she's laughing, it shows / V2 boop with a bounce — the booped nose's owner bounces too / V3 the vanish uses teammates as cover — contact decides where she reappears.

---

# DEAD OR ALIVE SQUAD (franchise squad)

**Ayane — "The Violet"** (PG / RB, fastest on the squad)
- TD dance: the Kunai Flicker — two strikes too fast to see, then stillness, like she never moved. [CMU BUILD — martial-arts subject]
- BB celebration: after a steal — she's already back on defense. The celebration is a single sharp nod mid-sprint. [R06 run]
- Jump: ninja flip-leap — full front flip, silent landing. [CMU BUILD] · Spin: R09 spin is a blur — three turns read as one.
- Physics: V1 silent landing — physics almost has nothing to do; one ribbon settles / V2 the flicker bounces her ponytail twice / V3 nod-sprint weaves the huddle — ghost contact, touches no one, passes everyone.

**Kasumi — "The Kunoichi"** (SG / QB, squad captain)
- TD dance: the Petal Fall — soft hand wave, petals mime, gentle spin — the kindest dance on a fighting team. [CA dance]
- BB celebration: after an assist — the captain's bow to the scorer, small and sincere. [R03 gesture]
- Jump: float-leaf leap — rises, drifts, lands like a petal. [CMU BUILD] · Spin: R09 spin, petals energy — slow start, soft stop.
- Physics: V1 petal physics: she settles in stages, like falling leaves / V2 bow with a bounce — grace plus sport / V3 spins a teammate INTO the petal fall — they land together, bow together.

**Mila — "The Bass"** (SF / WR, MMA heart)
- TD dance: the Ground-and-Pound (clean) — drops, two mime strikes to the turf, springs up with a grin. [R05 defending base]
- BB celebration: after a score — the MMA bow: gloves-up guard, little bounce, respect nod. [R06 bounce base]
- Jump: sprawl-to-jump — drops and explodes up. [CMU BUILD] · Spin: R09 spin with a guard-up finish.
- Physics: V1 turf strikes shake her settle out / V2 guard bounce is her idle — physics just amplifies it / V3 pounds the turf NEXT to a teammate — the bounce reaches them through the floor.

**Tina Armstrong — "The Superstar"** (PF / TE, wrestler power)
- TD dance: the Ring Entrance — climbs an invisible turnbuckle, arms wide, plays the crowd side to side, points at the sky. [R04 pointing-and-cheering]
- BB celebration: after a score — the wrestler flex + finger point at the next defender: "you're next." [R06 biceps pose]
- Jump: top-rope leap — big air, big landing, bigger noise. [R06 standing jump, big] · Spin: R09 spin into a lariat mime.
- Physics: V1 turnbuckle climb wobbles — ropes are physics too / V2 top-rope landing: the ring "shakes" through her body / V3 points at a defender — if she's close, the lariat spin brushes her: contact promo.

**Rachel — "The Hunter"** (C / Line, tallest on the squad)
- TD dance: the War Hammer Rest — mimes planting a huge hammer head-down, leans on it, surveys the field like a battlefield. [R05 defending base, heavy]
- BB celebration: after a block — the hammer mime again: one slow overhead swing at the memory of the shot. [CA]
- Jump: hunter's bound — long, low, weapon-ready. [CMU BUILD] · Spin: R09 spin, hammer arc — everyone gives it room.
- Physics: V1 hammer-plant thuds through her frame / V2 the lean settles — hammer "holds" her weight / V3 the arc's room is real: contact pushes the circle wider.

**Honoka — "The Sweetheart"** (bench / starter)
- TD dance: the Honoka Bounce — just happy bouncing with claps, pure joy, zero choreography and all heart. [R04 clapping + R06 bounce]
- BB celebration: after a score — clasps her hands, squeals (mime), bounces to the scorer for a double high-five. [R04]
- Jump: happy hop — both feet, arms up, every time like the first time. [R06] · Spin: R09 spin that ends in a clap.
- Physics: V1 she is the physics demo — everything bounces, happily / V2 Hard preset is her natural state; V2 = even more / V3 double high-five is contact — the bounce transfers, both girls hop once together.

**NiCo — "The Scientist"** (bench / starter)
- TD dance: the Data Check — mimes typing on a wrist device, nods at the results, one precise finger-snap. [CA gesture]
- BB celebration: after a score — calculates: counts on her fingers, arrives at "yes, that was optimal," tiny smile. [R03 gesture]
- Jump: measured hop — she computed the height first. [R06] · Spin: R09 spin at exactly 360.0 degrees — Symmetra would approve.
- Physics: V1 her settle is the shortest on the squad — efficiency / V2 snap recoils with an unplanned bounce — she logs it / V3 wrist-typing bumps a teammate — data says: contact, noted.

**Momiji — "The Shrine"** (bench / WR starter)
- TD dance: the Shrine Bow — a deep, graceful bow, then rises with hands pressed, serene. [R03 gesture]
- BB celebration: after a score — the archer's calm: mimes drawing a bow at the sky, releases, nods. [CA]
- Jump: shrine-maiden leap — sleeves and ribbons in the air. [CMU BUILD] · Spin: R09 spin, ribbons spiral.
- Physics: V1 ribbons settle last, in shrine order / V2 bow with a bounce — serenity, plus sports / V3 archer release "hits" a teammate — they clutch their chest, dramatically blessed.

**Christie (Mustard) — "The Serpent"** (bench / Line starter, assassin speed)
- TD dance: the Serpent Coil — body-roll wave from feet to head, ends coiled, still, dangerous. [CMU BUILD — dance subject]
- BB celebration: after a steal — the coil again, smaller: she was never where the ball-handler looked. [CA]
- Jump: strike leap — zero wind-up, all snap. [CMU BUILD] · Spin: R09 spin is a coil-turn — body leads, head last, snake-style.
- Physics: V1 the wave keeps one ripple after the stop / V2 coil with Hard jiggle — the wave doubles back / V3 coils AROUND a teammate's space — contact slalom, serpent edition.

---

# RESIDENT EVIL SQUAD (franchise squad)

**Ada Wong — "The Spy in Red"** (PG / QB)
- TD dance: the Grapple Exit — mimes firing a grapple gun at the sky, "zips" two steps up-line, lands in a runway pose. [CA build]
- BB celebration: after a score — the Ada smirk + slow sunglasses mime (puts on invisible shades, in a red dress, at a basketball game — the confidence is the point). [CA gesture]
- Jump: grapple leap — up at an angle, like the wire pulls her. [CMU BUILD] · Spin: R09 spin in a heel-turn — spy elegance.
- Physics: V1 the "zip" overshoots a step — wire physics / V2 shades mime with a bounce — cool, but human / V3 runway pose bumps a defender's shoulder on the way past — she never looks back.

**Jill Valentine — "The Master of Unlocking"** (SG / RB, squad captain)
- TD dance: the S.T.A.R.S. Salute — crisp salute, then the captain's call: points the team back into formation. [R03 point-and-walk]
- BB celebration: after a score — the lockpick mime: kneels, "unlocks" the moment, stands with the ball like a prize. [CA build]
- Jump: tactical leap — dive-roll energy, up and ready. [CMU BUILD] · Spin: R09 spin with a shoulder-check finish.
- Physics: V1 salute settles regulation-crisp / V2 lockpick kneel bounces once — knees forgive / V3 formation point is contact choreography: the team moves as she points.

**Claire Redfield — "The Survivor"** (SF / WR)
- TD dance: the Ponytail Whip — grabs her ponytail, whips it around, biker-jacket shrug, grin. [CA dance build]
- BB celebration: after a score — the jacket tug: pulls her jacket straight, chin up, "let's go." [CA gesture]
- Jump: biker hop — boots, attitude, air. [R06] · Spin: R09 spin with a ponytail helicopter finish.
- Physics: V1 ponytail settles in a full arc — it's a physics bone with star billing / V2 whip with Hard preset — the ponytail nearly takes off / V3 helicopter finish brushes the nearest face — contact comedy, every game.

**Ashley Graham — "The First Daughter"** (PF / starter-rotation)
- TD dance: the Rescue Wave — waves both arms high like signaling a helicopter, then realizes she scored and does a happy spin. [R04 swaying arms]
- BB celebration: after a score — clasps her hands, looks around like "did everyone see that?!", beams. [R04 pointing-and-cheering]
- Jump: startled hop — hands up, delighted. [R06] · Spin: R09 spin, happy and slightly dizzy.
- Physics: V1 the wave keeps going — arms settle last / V2 happy spin wobbles dizzy — real balance / V3 waves INTO a teammate — the wave becomes a hug mid-signal.

**Sheva Alomar — "The Partner"** (C / TE)
- TD dance: the Partner Check — fist-bumps the air twice (one for her, one for her partner), then the BSAA salute. [R04 fist-up]
- BB celebration: after an assist — the co-op lift mime: crouches, "boosts" the scorer up again in celebration. [R06 squat base]
- Jump: commando leap — clean, low, fast. [CMU BUILD] · Spin: R09 spin, tactical and tight.
- Physics: V1 salute settle, soldier-neat / V2 boost mime bounces — the scorer "lands" twice / V3 the air fist-bump finds a real fist when a teammate's close — contact completes the move.

---

# FIGHTING-GAME SQUAD (franchise squad)

**Reina — "The Lightning"** (PG / RB, Tekken)
- TD dance: the Lion Stance — drops into her fighting stance, two sharp palm strikes, smirks like a villain and means it as a compliment. [CMU BUILD — martial-arts subject]
- BB celebration: after a steal — the stance again, beckoning: "come get it back." [CA taunt]
- Jump: electric hop — crackling-fast little jumps in place. [R06, fast] · Spin: R09 spin is a wind-godfist whirl — one turn, all menace.
- Physics: V1 stance strikes snap her settle short / V2 beckon bounces with static energy / V3 whirl brushes a defender — contact sparks the taunt early.

**Cammy — "The Bee"** (SG / WR, Street Fighter)
- TD dance: the Delta Salute — military salute, spin, salute again facing the other side. Double formation. [CA build]
- BB celebration: after a score — the beret tip + braid flick. [CA gesture]
- Jump: cannon-spike leap — straight up, legs tucked like her famous kick. [CMU BUILD] · Spin: R09 spin IS the spiral arrow — horizontal, drilled, perfect.
- Physics: V1 braid settles in a spiral — it learned from her / V2 spike landing bounces once, soldier absorbs it / V3 spiral arrow passes a teammate — braid-brush contact at speed.

**Chun-Li — "The Strongest"** (SF / QB, squad captain)
- TD dance: the Lightning Legs (clean, iconic) — a flurry of fast kicks in place, ends in her famous pose, buns bouncing. [CMU BUILD — martial-arts subject; her kicks are THE clip this squad is built around]
- BB celebration: after an assist — the captain's gomen-nasai bow... no — the winner's pose: hands on hips, one leg out, chin up. [CA pose]
- Jump: wall-jump energy — up like she kicked off the air itself. [CMU BUILD] · Spin: the spinning bird (upside-down helicopter spin, her move, kept clean and athletic). [CMU BUILD]
- Physics: V1 kick flurry ripples settle leg by leg / V2 Hard preset — the pose pops, buns bounce (hair buns are physics bones, they swing like pendulums) / V3 bird-spin near a teammate — the arc clears them by physics, not by scripting: sometimes it's close, crowd gasps.

**Nina Williams — "The Widowmaker Bride"** (PF / TE, Tekken — no relation to the Overwatch Widow)
- TD dance: the Cold Waltz — three slow waltz steps alone, like dancing with a ghost, ends with a hair-adjust. Ice. [CMU BUILD — dance subject]
- BB celebration: after a score — the assassin's yawn. Covers her mouth, bored, deadly. [CA taunt]
- Jump: silent leap — no sound, no wasted motion. [CMU BUILD] · Spin: R09 spin like a figure skater who fights.
- Physics: V1 waltz settles in counts of three / V2 the yawn bounces — even ice melts a degree / V3 waltzes THROUGH the huddle — ghost contact, partners that aren't there.

**Sindel — "The Queen of Edenia"** (C / Line, Mortal Kombat)
- TD dance: the Banshee Float — rises on her toes, hair LIFTS around her like she's underwater, arms wide, royal scream mime (silent — the league has neighbors). [CMU BUILD — float]
- BB celebration: after a block — the hair toss of doom: her hair does the celebrating, she just stands there. [CA]
- Jump: levitation hop — she rises, hair rises MORE. [CMU BUILD] · Spin: R09 spin, hair forms a halo ring mid-turn.
- Physics: V1 hair settle is a whole weather event — it lands in stages / V2 Hard preset — the halo doubles in size / V3 halo brushes everyone nearby — contact: the whole huddle gets hair-touched, bows happen.

**Mai Shiranui — "The Fan"** (bench / WR starter, KOF)
- TD dance: the Fan Flourish — opens an invisible fan, waves it twice, hip pose, fan "snap" shut. (Her GTA ped's selectable outfits are in BUILD_NOTES_MAI.md — the dance works in all three.) [CA dance build]
- BB celebration: after a score — the fan wave at the crowd + a little hop of joy. [R04 swaying arms]
- Jump: butterfly hop — light, high, ribbon-streaming. [CMU BUILD] · Spin: R09 spin — her sash and ribbons make it a fireworks show.
- Physics: V1 ribbons settle in spirals — they take their time / V2 fan snap with Hard jiggle — the flourish flourishes / V3 sash wraps a teammate's wrist mid-spin — unspools into a duo twirl.

**Jade — "The Staff"** (bench / Line starter, Mortal Kombat)
- TD dance: the Staff Twirl — mimes twirling her staff overhead, plants it, leans on it like a queen's scepter. [CMU BUILD — staff subject]
- BB celebration: after a score — the Edenian nod: staff-plant, chin high, green and regal. [CA pose]
- Jump: pole-vault energy — plants the "staff," swings up and over. [CMU BUILD] · Spin: R09 spin with a staff-arc overhead.
- Physics: V1 twirl keeps a half-turn of momentum in her wrists / V2 plant bounces — the staff "rings" / V3 vault clears a teammate — contact decides the vault height.

**Tanya — "The Traitor Queen"** (bench / Line starter, Mortal Kombat)
- TD dance: the Pyre Dance — flame-hand mime: palms up, "fire" rises, she dances around her own fire. [CA dance build]
- BB celebration: after a score — the kobraton point: two fingers like fangs at the defender, hiss optional. [CA taunt]
- Jump: flame leap — up like fire licking. [CMU BUILD] · Spin: R09 spin, fire-circle arms.
- Physics: V1 flame hands keep "burning" — fingers flicker with jiggle / V2 Hard preset — the fire dance gets wild / V3 dances the circle AROUND a teammate — contact orbit, they become the pyre (they love it).

**Jacqui Briggs — "The Soldier"** (bench / starter, Mortal Kombat)
- TD dance: the Tech Check — taps both gauntlets, they "power up," she shadow-boxes three fast combos. [R05 defending base, fast]
- BB celebration: after a score — the gauntlet fist-bump with the scorer, sparks (mime). [R04 fist-up]
- Jump: booster hop — gauntlets "fire" her up an extra foot. [R06 standing jump, boosted] · Spin: R09 spin with a tech-dash finish.
- Physics: V1 combo settle is crisp — military timing / V2 power-up bounce — the gauntlets overshoot / V3 fist-bump is real contact: sparks are fake, the bump is physics.

**Julia Chang — "The Roots"** (bench / starter, Tekken)
- TD dance: the Tree Plant — mimes planting a seed, "waters" it, spreads her arms as it "grows" — the nature celebration. [R03 gesture build]
- BB celebration: after an assist — the reforest point: points at the floor, "we grow here," taps her heart. [R03]
- Jump: growing leap — crouch-small to tall-stretch, like a sprout in fast-forward. [R06 squat-to-stand + jump] · Spin: R09 spin with branch arms.
- Physics: V1 the "tree" sways after growing — wind physics / V2 water mime bounces the sprout early / V3 grows NEXT to a taller teammate — contact shade, she leans toward the "sun" (away from them).

**Cassie Cage — "The Sergeant"** (bench / starter, Mortal Kombat)
- TD dance: the Selfie Celly — holds the ball up, mimes a selfie WITH it, blows a gum-bubble (mime), salutes the "photo." [R04 selfies]
- BB celebration: after a score — the bubble-gum pop + finger guns, both barrels, at the crowd. [CA]
- Jump: spec-ops hop — clean, tactical, gum intact. [R06] · Spin: R09 spin with a selfie-stick arc (arm out the whole turn).
- Physics: V1 the "photo" pose wobbles — she re-frames / V2 finger guns recoil-bounce / V3 selfie arm finds a teammate in frame — contact: they pose, she "posts."

**Juri Han — "The Spider"** (bench, Street Fighter)
- TD dance: the Feng Shui Flicker — crouches spider-low, leg sweeps in a circle around her, rises laughing. [CMU BUILD — martial-arts subject]
- BB celebration: after a steal — the tongue-out taunt + leg-up stretch against the air, flexible and rude. [CA taunt]
- Jump: spider pounce — from a crouch, sideways, claws out. [CMU BUILD] · Spin: R09 spin is a leg-sweep turn — defenders step back on instinct.
- Physics: V1 sweep keeps sliding — floor friction is her toy / V2 stretch bounces — the rudeness has jiggle / V3 sweep circle is contact-zoned: anyone in it gets brushed, and she laughs harder.

---

## Coverage note

- **87 named girls, 87 blocks** — every named row in roster.csv. GAP
  slots get their signatures the day a girl fills them (the block is
  written from HER look, not the slot's).
- **Source honesty:** R09/R05/R06/R04/R03 clips and the CustomAnims
  add-on are on disk. Moves marked CMU are BUILD jobs — the CMU subjects
  are pulled, the retarget path (Diffeomorphic/CMU, in the
  physics-playground repo) is the tool; they are retargets, not
  downloads, and they are marked so nobody counts them as owned clips.
- **The physics promise:** a signature is a clip + a physics layer, not
  a canned animation. Wiggle 2 follow-through, Nivinha jiggle presets,
  and contact bounces mean the same dance lands different every game —
  that is the Street League Football lesson from STATS_SYSTEM.md
  applied to celebrations: moves are physical, not animated tricks.
- **Captains' marks:** Rosa, Karlach, Ana, Kasumi, Jill, and Chun-Li
  carry captain signatures that involve the team (points, formations,
  duo landings) — leadership is choreographed, not just titled.
