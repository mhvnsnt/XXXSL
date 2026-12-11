# Anatomy + injury system — contact sports (Dec 11, 2026)

Jay's words, Dec 11 15:46 CST: in contact-sports and combat games bones and
joints get overextended and broken, muscles get torn. Full anatomy study,
games that already do this big, how they show it and make it work, research
and data, get it applied here — especially XXXSL, Bannon, Western Heart,
the three 3D bases. Builds on MOVEMENT-FIX-TOP10-2026-12-11.md including
the Euphoria addendum (soft limits, three zones, Jay's eyes final).
Patterns rebuilt in our own code only — never copied code, files, or assets.

Plain rule for the whole system: **an injury is a state the body is in,
shown on the body, that changes what she can do** — not a number going
down while she moves the same.

---

## 1. Anatomy map — what breaks, how, what it looks like
[per joint / muscle group: range of motion, injury types, visible signs]

Words first: **sprain** = ligament injury (bone-to-bone strap stretched/
torn). **Strain** = muscle/tendon injury (pulled/torn muscle). **Contusion**
= bruise from a direct blow, bleeding into tissue. **Dislocation** = joint
completely out of place, limb locked in abnormal position. **Subluxation**
= partial slip that pops back. Grades for sprains/strains: **Grade I**
stretched, stable; **Grade II** partial tear, some instability/swelling;
**Grade III** complete tear, joint unstable / muscle fully torn.

| Body part [anatomy] | Normal range [ROM] | How it gets hurt in contact [mechanism] | What it looks like [visible signs] |
|---|---|---|---|
| Knee — ACL/MCL/PCL/LCL ligaments, meniscus cartilage | Flex 0–135°, hyperextend 5–10° natural | Sideways tackle to outside of knee (MCL/ACL), front hit bending knee backward (hyperextension), planted foot + twist/pivot/cut, awkward landing. ~70–75% of ACL tears are non-contact pivot/landing; women in contact sports tear ACL far more often than men | Pop, knee gives way, swelling fast, can't bear weight straight, limp favouring other leg, knee buckles on cut |
| Ankle — lateral ligaments, high ankle (tibia–fibula) | Plantarflex ~40–50°, dorsiflex ~15–20°, inversion/eversion small | Rolled ankle landing on foot, tackle trapping foot, cut on planted foot; high ankle = foot twisted outward under load | Limp, favouring, swelling outside ankle, shortened stride, can't push off |
| Hip / groin — adductors, hip flexors | Flex 0–120°, extend 0–30°, abduct ~45° | Split-leg tackle, sudden direction change, overstretch reaching | Hand to groin, shortened stride, can't open legs wide, slower first step |
| Hamstring / quad / calf — muscle bellies | Knee+hip combined stretch | Sprinting pull (hamstring), direct blow = contusion/"dead leg" (quad), push-off tear (calf/Achilles) | Grab back of thigh, hop/limp, bruise hours later, loss of top speed; Achilles pop = can't push off at all |
| Shoulder — ball-and-socket, labrum, rotator cuff, AC joint | Flex/abduct to 180°, extend 40–60°; most mobile, least stable joint — most dislocated major joint | Fall on outstretched arm, arm wrenched back in tackle/grapple, blow on top of shoulder = AC separation (different injury, collar-bone ligaments) | Arm hangs guarded, other hand holds it, shoulder shape squared-off when dislocated, can't raise arm, favouring side |
| Elbow — hinge, UCL ligament | Flex 0–140/150°, hyperextend 5–15° some people | Armbar/hyperextension, fall on straight arm, valgus stress | Guarding, won't straighten fully, shaking arm out, grip weak |
| Wrist / fingers | Flex/extend ~70–80° | Fall bracing, ball jam, grapple wrench | Shaking hand, guarding, weak grip — ball handling drops |
| Ribs / torso — intercostals, obliques, core | Trunk flex/rotate shared across spine segments | Direct blow, spear tackle, landing on ball/opponent | Hand to ribs, shallow breathing, hunched posture, slower rotation — throws/shots weaker |
| Neck / spine — cervical, lumbar segments | Neck rotate 60–80°/side; lumbar flex ~60° total | Whiplash tackle, head-first contact, spine compressed/arched past range | Head held stiff, hands to neck/back, posture broken, get-up slow — treat as serious state, stoppage candidate |
| Head / face — nose, brow, eye, jaw | — | Strikes, head contact, falls | Cut/bruise/swelling at exact spot, vision penalty swollen eye, breathing penalty broken nose, stunned/rocked states |

Fracture types to name correctly [fracture classification]: closed (skin
intact) vs open; displaced (ends shifted, visible deformity) vs
non-displaced; comminuted (shattered); stress fracture (overuse). In game
terms: fracture = broken state, limb not usable, deformity/guarding shown,
match consequence — never silent.

Healing truth that shapes design: Grade I ~1–3 weeks, Grade II ~4–6+ weeks,
Grade III/dislocation 8–12+ weeks or surgery in real life. In a match we
compress time, but the *ladder* stays: hurt can recover a little, torn does
not heal mid-match, broken ends her night.

## 2. How the big games do it — named examples
[game injury systems breakdown]

- **WWE 2K (limb targeting + body damage):** head/torso/arms/legs each
  tracked; HUD body diagram turns yellow→orange→red; limbs can be
  *injured* past a threshold; submission on a damaged part taps faster.
  Older 2K limb-targeting: from facelock/ground, pick lower body/head/
  arms to wear down for armbar/figure-four. Lesson: **targeting a part is
  a strategy**, and the body diagram teaches it at a glance. Weakness:
  selling (limp/grab) is thinner than the numbers.
- **EA UFC 5/6 (Real Impact / authentic damage):** three health pools —
  head, body, legs — different recovery: head fastest, body slower and
  drains stamina, **leg damage doesn't recover** and compounds into limp/
  mobility loss. Cuts/bruising/swelling accumulate at exact locations
  (64,000+ facial combinations claimed); swollen eye = vision penalty
  that side, broken nose = breathing/stamina penalty, doctor checks and
  stoppages, deep submissions leave permanent arm/leg/heart penalties.
  Lesson: **damage shown on the body, each zone changes different
  abilities, some damage never comes back mid-fight.**
- **Backbreaker (Euphoria tackles):** no canned tackle animations —
  contact solved procedurally, bodies twist at painful angles, ankle
  grabs escaped, gang tackles real. But it shipped **without injuries**
  on purpose: team waited until they could "properly represent injuries"
  rather than fake it with dice rolls. Lesson: **procedural contact +
  honest injury states, or don't claim injuries.** Our soft-limit/break
  model is exactly the missing half they named.
- **Madden NFL 26+ (Wear and Tear):** every hit tracked, accumulates
  across games/season; workload consequences, partial recovery between
  games, injury return as a *range* of weeks narrowing over time,
  Questionable/Doubtful/Out. Lesson for league/season layer: **hits add
  up across matches**, rest matters, recovery is a window not a date.
- **GTA IV/V + Red Dead Redemption 2 (Euphoria reactions):** injured
  characters grip wounded areas, limp, stumble, brace, grab, fight to
  stay up; reactions vary by hit location/force/state. Lesson:
  **reaction behaviours sell injury more than any meter.**
- **Mortal Kombat X-ray (show-it extreme):** internal view, bones/organs
  breaking in slow motion — anatomy as feedback. Famous flaw: fighter
  gets up unchanged after spine breaks; broken bones mean nothing.
  Lesson: **showing inside is powerful presentation, but if state
  doesn't change after, belief dies.** We borrow the showing (replay/
  injury moment), never the meaninglessness.
- **Fight Night (face damage):** bruises/cuts/swelling develop exactly
  where punches land, nose breaks, eyes swell shut — you read who's
  winning off the face. Lesson: **exact-location visual damage is the
  oldest, clearest feedback there is.**

## 3. Our build — per-limb state system
[damage states integrated with movement fixes 3/7/8]

### States per body part
Parts tracked: head, torso/ribs, L/R shoulder-arm, L/R elbow-forearm,
L/R hip-groin, L/R knee, L/R ankle, spine/neck. Each part:
**fresh → hurt [Grade I] → torn [Grade II–III] → broken/dislocated**.
Plus whole-body: stamina/fatigue, stun/rocked, winded (body shots).

- **Fresh:** full motors, full range, soft zone spring normal.
- **Hurt:** pain state — grab/favour animations, small speed/strength
  penalty on that limb, soft-limit spring stiffens earlier (guarding),
  can recover toward fresh with time/rest between plays.
- **Torn:** partial/complete tear — limp or guard permanent for match,
  limb strength/speed cut hard, joint instability: soft zone wider and
  weaker (knee gives way on cut, shoulder slips), no mid-match healing.
- **Broken/dislocated:** limb unusable, deformity/guarding shown, hard
  cap behaviour changes (dislocated shoulder arm hangs; broken leg no
  weight), injury timeout / substitution / tap / stoppage triggers.

### How damage gets in — cause required, like movement
No dice-roll injuries. Damage from measured events:
- **Contact impulse** [fix 7 capsules]: tackle/strike force at contact
  point, direction, part hit → contusion/hurt accumulation; huge
  impulse past break threshold → torn/broken event with reaction.
- **Joint overextension** [fix 3 soft limits]: angle past free range ×
  duration × load logged; deep soft-zone = sprain risk, hard-cap cross
  = tear/break state declared, never silent fold.
- **Submission/grapple torque:** sustained joint torque past range
  (armbar, figure-four, ankle lock) fills that part's damage; tap
  threshold drops as part state worsens (WWE lesson).
- **Fatigue/wear** [stamina + wear-and-tear]: tired muscles protect
  joints less — motor gains fade (fix 8), soft zone reached easier,
  injury chance on same hit rises late in match/season. Hits accumulate
  across matches in league mode; recovery partial, return window range.
- **Vulnerability:** mid-move/mid-air/planted-foot states take more
  (UFC lesson: exposed region, up to multiples) — cutting on planted
  leg is ACL-risk exactly like real anatomy.

### Reaction behaviours [fix 8 behaviour states, Euphoria pattern]
Grab injury, favour/limp gait (shortened stride hurt side, pelvis drop),
guard arm to body, shake hand/arm out, hop test weight, stay down,
roll holding part, slow get-up variant, refuse/avoid using limb (switch
ball hand, lead with good leg), brace with good side. Behaviour chosen
by part + state; whole body agrees — posture, face, breathing.

### Showing it [visual feedback]
- Exact-location bruising/swelling: decal/texture blend at hit spot,
  grows with state; swelling morph where model supports it (shape keys
  we already preserve — check per girl, never fake count).
- Posture change: hunch (ribs), guarded arm, limp gait, head held.
- Body diagram HUD: WWE-style part colours yellow/orange/red + state
  word (hurt/torn/broken) — small, never covering play (Dec 8 lesson).
- Commentary/UI lines naming part + state ("right knee — torn").
- Injury replay moment: slow-mo contact + optional internal/X-ray style
  cutaway as presentation only, our own art, state always changes after.
- Sound: pop/crack only on declared break events, crowd/ref reaction.

### Match consequences
Limp = slower, cut weaker on hurt leg; torn arm = weaker grapple/block/
ball security; winded = stamina recovery cut; stunned = balance motors
weak, easier knockdown; broken/dislocated = injury timeout, sub, tap
risk, doctor/ref stoppage option. Targeting a hurt part is legal
strategy and AI does it too. Season layer: wear accumulates, rest/
rotation matters, return windows.

## 4. Rollout — three bases, one system
1. **XXXSL:** Lucia pilot with movement fixes 3/7/8 — knee + ankle +
   shoulder parts first (tackle/basketball injuries), hurt→torn ladder,
   limp/grab behaviours, body diagram. Then batch girls inherit tables;
   football mode adds wear across games.
2. **Bannon:** wrestling/combat emphasis — submission torque, limb
   targeting, tap thresholds, break states fit grappling; WWE women
   test set.
3. **Western Heart:** same tables, Unreal Physics Asset equivalents;
   Pantera first; combat injury reactions, canon unchanged.
Physique Lab: no injury system (life/motion only). Dream Girl hand-drawn,
out of scope.

## 5. Free tools / data, licence, cost
- Godot + Jolt (MIT, free): capsules, hinge/ball constraints, soft limit
  springs — already our stack. Unreal free tier equivalents.
- Anatomy/ROM data: Physiopedia + open textbooks (CC-licensed pages —
  check per page), Harvard/Emory patient pages for mechanisms/grades
  (facts, not copied text/art).
- Reference library: real sports injury footage stills studied as
  pattern (tackle mechanisms, limp/grab) + Jay-approved proofs; no
  commercial assets/code copied. Euphoria/MK/WWE/UFC systems studied,
  rebuilt in our code.
- Nothing paid without Jay. No medical claims — game system informed by
  anatomy, tuned for believable play.

## 6. Proof standard
Moving video MP4 attached in chat per state: tackle → knee hurt → limp/
grab → targeted again → torn → gives way; armbar → guard → tap threat;
side-by-side reference audit (cause visible, direction right, reaction
present, duration/state declared, numbers logged: impulse, peak angle,
state change). Agent audit = "ready for Jay," never "fixed." **Jay's
eyes final authority** — if it doesn't look hurt right, it isn't done.

## Sources
- WWE 2K22 body limb damage HUD/injured limbs/tap: https://www.thesmackdownhotel.com/news/wwe2k22/wwe-2k22-hud-guide-health-bar-special-finisher-meters
- WWE 2K limb targeting: https://twinfinite.net/guides/how-to-target-limbs-wwe-2k24/ and https://gamerant.com/wwe-2k25-how-target-body-parts-head-legs-arms-back/
- UFC body/leg damage, recovery, stamina: https://www.ea.com/games/ufc/ufc-6/ufc-6-tips-and-tricks-hub/ufc-6-how-body-damage-works and https://www.ea.com/games/ufc/ufc-6/ufc-6-tips-and-tricks-hub/ufc-6-how-head-body-and-leg-targeting-works
- UFC 5 damage pools, penalties, doctor stoppage: https://ufc5guide.wiki/guides/damage-system/
- UFC 5 authentic damage visuals: https://www.playstation.com/en-us/games/ea-sports-ufc-5/
- Backbreaker Euphoria tackles, no canned collisions: https://www.gamespot.com/articles/gc-2008-backbreaker-hands-on/1100-6196671/ and https://www.destructoid.com/preview-backbreaker/
- Backbreaker deliberately no injuries until representable: https://praiseindy.com/114151/backbreaker-could-be-the-new-football-game-of-the-year/
- Madden Wear and Tear: https://www.ea.com/games/madden-nfl/madden-nfl-26/news/madden-26-gridiron-notes-franchise-deep-dive
- RDR2/GTA Euphoria injured reactions: https://www.rdr2.org/wiki/euphoria-engine/
- Mortal Kombat X-ray internal view + meaninglessness flaw: https://www.gamesxtreme.com/article/4177/mortal-kombat-x-review and https://whatculture.com/gaming/mortal-kombat-x-trailer-6-things-need-know
- Fight Night exact-location facial damage: https://www.gamespot.com/articles/fight-night-2004-designer-diary-2/1100-6090915/
- ACL mechanism/grades: https://www.harvardhealth.org/pain/acl-anterior-cruciate-ligament-injuries-a-to-z and https://www.emoryhealthcare.org/conditions/orthopedics/acl-tear.html
- Sprain/strain/dislocation definitions, grades, sites: https://pressbooks.bccampus.ca/pathophysiology/chapter/joint-injuries-dislocations-sprains-strains-bursitis-and-tendonitis/ and https://eliexplains.org/subjects/med-surg/musculoskeletal-system/soft-tissue-injuries
- Movement plan + Euphoria addendum: MOVEMENT-FIX-TOP10-2026-12-11.md
