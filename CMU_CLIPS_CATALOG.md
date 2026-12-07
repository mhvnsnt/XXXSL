# CMU Clips Catalog — all 2,514 (XXXSL mocap shelf, step 1: locate + label)

Built Dec 6, 2026. Read-only job — nothing pushed, merged, or retargeted.
Source of truth for the shelf: `DOWNLOAD_MANIFEST.md` (repo) + the CMU Graphics Lab
Motion Capture Database website (mocap.cs.cmu.edu). Labels are CMU's own
subject themes unless marked "catalog group" (my grouping of CMU's themes).

## 1. What the shelf is

- **The file:** `CMU_allasfamc.zip` — the CMU Graphics Lab Motion Capture
  Database official all-in-one zip (mocap.cs.cmu.edu/allasfamc.zip).
- **Size:** 1,083,549,385 bytes (exact CMU server Content-Length, per manifest).
- **SHA-256 (per manifest):** `4b0fc3a7ba3cbb2aa23948b4cefe7efa45edf864b2b5e00713659a4f2144a591`
- **Contents per manifest:** 2,740 zip entries = **2,514 .amc motion files**
  + 112 .asf skeleton files.
- **Licence (per walk-v2 RELABEL.md, already on file):** free for all uses,
  may not be resold as motion data directly; attribution mocap.cs.cmu.edu /
  NSF EIA-0196217 on publication. Private non-commercial use here.
- **Format:** `.amc` = the motion (joint angles per frame); `.asf` = the
  skeleton that motion belongs to. One .asf per subject; each .amc needs its
  subject's .asf to play. Clips are 60 or 120 fps (per CMU file index).
- **File naming (verified from files already converted on this machine):**
  `{subject:02d}_{trial:02d}.amc` — e.g. `07_01.amc`, `105_30.amc`,
  `137_38.amc`. Subject folders inside the zip hold that subject's trials.

## 2. Where the shelf lives — and the honest count problem

- **Per the repo docs, the zip lives at `downloads/tools/CMU_allasfamc.zip`
  on the machine where the Dec 4 audit ran (the game-disk / home machine).**
  The manifest also says the 4 loose CMU .asf files (subjects 06/13/86/124)
  are inside that zip.
- **It is NOT on this machine (this VM).** Checked Dec 6: zero `.amc` files,
  zero `.asf` files, no `CMU_allasfamc.zip`, no `downloads/` directory
  anywhere under /home/hatch. Direct download from this VM fails — shell
  curl to mocap.cs.cmu.edu gets no connection (http 000); only the browser
  crawl proxy reaches the CMU site, and it cannot fetch a 1 GB binary.
- **COUNT FLAG — do not skip this:** the CMU website's own Subjects table
  lists **2,435 trials across 109 subjects** (summed Dec 6 from
  mocap.cs.cmu.edu/subjects.php). The manifest claims **2,514 .amc files**.
  Gap: **79 clips unaccounted for.** Also the manifest's own arithmetic
  does not close: 2,514 + 112 = 2,626, not 2,740 — the 114 difference is
  consistent with ~114 folder entries inside the zip, i.e. the zip likely
  holds subjects the website does not list (109 listed vs ~114 in the zip).
  **The 79-clip gap can only be closed by listing the real zip.**
  Until then the catalog below labels the 2,435 website-listed clips and
  carries 79 as UNACCOUNTED. Do not claim 2,514 labelled until the zip
  listing is in hand.

## 3. What is already converted on this machine (4 clips, NOT 2,514)

Only four CMU clips exist on this VM, all BVH conversions from the Nov 3
walk project (`~/workspace/walk-v2-2026-11-03/`):

| File on disk | CMU source | Label / status (per RELABEL.md) |
|---|---|---|
| `137_38.bvh` | Subject 137 trial 38 | "Sexy Lady Walk" — PRIMARY walk, in use |
| `137_24.bvh` | Subject 137 trial 24 | "Graceful Lady Walk" — alternate |
| `105_30.bvh` | Subject 105 trial 30 | "SexyWalk" — alternate |
| `137_37.bvh` | Subject 137 trial 37 | Subject 137 stylized — converted, no label on file |
| (07_01 — no file) | Subject 7 trial 1 | Walk — RELABELLED CLUMSY_WALK / EXTREMELY_CLUMSY_WALK by Jay Nov 3. NOT a good preset, NOT counted as a normal walk. Same verdict for Adri, Jessy, Kiriko versions. |

Everything else in the shelf: **0 of 2,514 converted or retargeted** (matches
the Dec 4 audit). The Quaternius Universal Animation Library (46 clips, CC0)
is a DIFFERENT, smaller shelf — its zip lives in the repo as
`source_chunks/asset_packs/Universal_Animation_Library_Standard.zip.parts`
(23 parts) and is what plays on the girls today. Do not confuse the 46 UAL
clips with the 2,514 CMU clips.

## 4. Conversion path (audit claim — verified status)

- Audit (`GAME_STATUS_AND_PHASES.md` §5): `.amc/.asf → BVH via the vid2anim
  tooling, already test-proven` → retarget onto the shared bone names →
  signature finishers per girl → paired-clip pass → `.ycd` exports for FiveM.
- **Verification:** "vid2anim" appears NOWHERE else — no vid2anim binary,
  doc, or script found in the repo (code search returns nothing) or on this
  machine (grep of walk-v2, video-mocap, mocap-motion-validation: nothing).
  The name is asserted only by the audit line itself. **Unverified as a
  named tool.**
- What IS proven: CMU → BVH conversion itself works — the four walk-v2
  `.bvh` files above (Nov 3) are CMU clips converted to BVH and used on
  Adri/Jessy/Kiriko. Which converter made them is not recorded on disk.
- **Before the 100% fit-out:** pin down the actual converter (vid2anim or
  whatever made the Nov 3 BVHs), run it once end-to-end on a fresh subject,
  and record the exact command. Do not start 2,514 conversions on an
  unverified tool name.

## 5. Subject table — every clip labelled by its CMU subject theme

File pattern per subject: `SS_01.amc` … `SS_NN.amc` (SS = subject, NN = trial).
"Group" is a catalog grouping of CMU's own theme words, not a CMU label.
Trials = CMU website count for that subject.

| Subject | CMU theme (CMU's words) | Trials | Files | Group |
|---|---|---|---|---|
| 1 | climb, swing, hang on playground equipment | 14 | 01_01–01_14.amc | playground |
| 2 | various expressions and human behaviors | 10 | 02_01–02_10.amc | everyday |
| 3 | walk on uneven terrain | 4 | 03_01–03_04.amc | locomotion |
| 5 | modern dance | 20 | 05_01–05_20.amc | dance |
| 6 | dribble, shoot basketball | 15 | 06_01–06_15.amc | sport |
| 7 | walk | 12 | 07_01–07_12.amc | locomotion |
| 8 | walk | 11 | 08_01–08_11.amc | locomotion |
| 9 | run | 12 | 09_01–09_12.amc | locomotion |
| 10 | kick soccer ball | 6 | 10_01–10_06.amc | sport |
| 11 | kick soccer ball | 1 | 11_01.amc | sport |
| 12 | tai chi, walk | 4 | 12_01–12_04.amc | everyday |
| 13 | various everyday behaviors | 42 | 13_01–13_42.amc | everyday |
| 14 | various everyday behaviors | 37 | 14_01–14_37.amc | everyday |
| 15 | various everyday behaviors, dance moves | 14 | 15_01–15_14.amc | everyday |
| 16 | run, jump, walk | 58 | 16_01–16_58.amc | locomotion |
| 17 | different walking styles | 10 | 17_01–17_10.amc | locomotion |
| 18 | human interaction and communication (2 subjects – A) | 15 | 18_01–18_15.amc | interaction (2-person) |
| 19 | human interaction and communication (2 subjects – B) | 15 | 19_01–19_15.amc | interaction (2-person) |
| 20 | human interaction – at play, formations (2 subjects – A) | 13 | 20_01–20_13.amc | interaction (2-person) |
| 21 | human interaction – at play, formations (2 subjects – B) | 13 | 21_01–21_13.amc | interaction (2-person) |
| 22 | human interaction (2 subjects – A) | 25 | 22_01–22_25.amc | interaction (2-person) |
| 23 | human interaction (2 subjects – B) | 25 | 23_01–23_25.amc | interaction (2-person) |
| 24 | nursery rhymes | 1 | 24_01.amc | performance |
| 25 | nursery rhymes | 1 | 25_01.amc | performance |
| 26 | nursery rhymes, basketball, bending | 11 | 26_01–26_11.amc | performance |
| 27 | recreation, nursery rhymes | 11 | 27_01–27_11.amc | performance |
| 28 | recreation, nursery rhymes, animal behaviors (pantomime) | 19 | 28_01–28_19.amc | performance |
| 29 | recreation, nursery rhymes, animal behaviors (pantomime) | 25 | 29_01–29_25.amc | performance |
| 30 | recreation, nursery rhymes, animal behaviors (pantomime) | 23 | 30_01–30_23.amc | performance |
| 31 | recreation, nursery rhymes, animal behaviors (pantomime) | 21 | 31_01–31_21.amc | performance |
| 32 | recreation, nursery rhymes, animal behaviors (pantomime) | 22 | 32_01–32_22.amc | performance |
| 33 | throw and catch football (2 subjects – A) | 2 | 33_01–33_02.amc | sport (2-person) |
| 34 | throw and catch football (2 subjects – B) | 2 | 34_01–34_02.amc | sport (2-person) |
| 35 | walk, run | 34 | 35_01–35_34.amc | locomotion |
| 36 | walk on uneven terrain | 37 | 36_01–36_37.amc | locomotion |
| 37 | walk | 1 | 37_01.amc | locomotion |
| 38 | walk, run | 4 | 38_01–38_04.amc | locomotion |
| 39 | climb, swing, hang on playground equipment | 14 | 39_01–39_14.amc | playground |
| 40 | navigate from corner to corner, interact with stepstool | 11 | 40_01–40_11.amc | everyday |
| 41 | navigate from corner to corner, interact with stepstool | 10 | 41_01–41_10.amc | everyday |
| 42 | stretch | 1 | 42_01.amc | everyday |
| 43 | swing on playground equipment | 3 | 43_01–43_03.amc | playground |
| 45 | walk | 1 | 45_01.amc | locomotion |
| 46 | walk | 1 | 46_01.amc | locomotion |
| 47 | walk | 1 | 47_01.amc | locomotion |
| 49 | modern dance, gymnastics | 22 | 49_01–49_22.amc | dance |
| 54 | animal behaviors (pantomime – human subject) | 27 | 54_01–54_27.amc | performance |
| 55 | animal behaviors (pantomime – human subject) | 28 | 55_01–55_28.amc | performance |
| 56 | vignettes – locomotion, upper-body motions (focus: motion transitions) | 8 | 56_01–56_08.amc | everyday |
| 60 | salsa | 15 | 60_01–60_15.amc | dance |
| 61 | salsa | 15 | 61_01–61_15.amc | dance |
| 62 | construction work, random motions | 25 | 62_01–62_25.amc | everyday |
| 63 | golf | 1 | 63_01.amc | sport |
| 64 | golf | 30 | 64_01–64_30.amc | sport |
| 69 | walking | 75 | 69_01–69_75.amc | locomotion |
| 70 | suitcase | 13 | 70_01–70_13.amc | everyday |
| 74 | kicks and walking on slopes | 20 | 74_01–74_20.amc | fight/action |
| 75 | jumps; hopscotch; sits | 20 | 75_01–75_20.amc | acrobatics |
| 76 | avoidance | 11 | 76_01–76_11.amc | everyday |
| 77 | careful actions | 34 | 77_01–77_34.amc | everyday |
| 78 | walking | 35 | 78_01–78_35.amc | locomotion |
| 79 | actor everyday activities | 96 | 79_01–79_96.amc | everyday |
| 80 | assorted motions | 73 | 80_01–80_73.amc | everyday |
| 81 | pushing a box; jumping off a ledge; walks | 18 | 81_01–81_18.amc | everyday |
| 82 | jumping; pushing; emotional walks | 18 | 82_01–82_18.amc | everyday |
| 83 | steps | 68 | 83_01–83_68.amc | locomotion |
| 85 | jumps; flips; breakdance | 15 | 85_01–85_15.amc | acrobatics |
| 86 | sports and various activities | 15 | 86_01–86_15.amc | sport |
| 87 | acrobatics | 5 | 87_01–87_05.amc | acrobatics |
| 88 | acrobatics | 11 | 88_01–88_11.amc | acrobatics |
| 89 | acrobatics | 6 | 89_01–89_06.amc | acrobatics |
| 90 | cartwheels; acrobatics; dances | 36 | 90_01–90_36.amc | acrobatics |
| 91 | walks and turns | 62 | 91_01–91_62.amc | locomotion |
| 93 | Charleston Dance | 8 | 93_01–93_08.amc | dance |
| 94 | indian dance | 16 | 94_01–94_16.amc | dance |
| 102 | Basketball | 33 | 102_01–102_33.amc | sport |
| 103 | Charelston Dancing | 8 | 103_01–103_08.amc | dance |
| 104 | motion | 57 | 104_01–104_57.amc | everyday |
| 105 | motion | 62 | 105_01–105_62.amc | everyday |
| 106 | Female General Subject | 34 | 106_01–106_34.amc | everyday |
| 107 | Walking with obstacles 1 | 14 | 107_01–107_14.amc | locomotion |
| 108 | Walking with obstacles 2 | 28 | 108_01–108_28.amc | locomotion |
| 111 | Pregnant Woman | 41 | 111_01–111_41.amc | everyday |
| 113 | Post pregnant woman | 29 | 113_01–113_29.amc | everyday |
| 114 | Pregnant Woman | 16 | 114_01–114_16.amc | everyday |
| 115 | Bending over | 10 | 115_01–115_10.amc | everyday |
| 118 | Jumping | 32 | 118_01–118_32.amc | acrobatics |
| 120 | Various Style Walks | 22 | 120_01–120_22.amc | locomotion |
| 122 | Varying Height and Length Steps | 68 | 122_01–122_68.amc | locomotion |
| 123 | Carry Suitcase with Varying Weights | 13 | 123_01–123_13.amc | everyday |
| 124 | Sports Related Motions | 13 | 124_01–124_13.amc | sport |
| 125 | Swimming | 7 | 125_01–125_07.amc | sport |
| 126 | Swimming 2 | 14 | 126_01–126_14.amc | sport |
| 127 | Action Adventure Obstacles, running, jumping, ducking, rolling | 38 | 127_01–127_38.amc | fight/action |
| 128 | Action Adventure Motions running, ducking, rolling, stopping | 11 | 128_01–128_11.amc | fight/action |
| 131 | Michael Jackson Styled Motions | 14 | 131_01–131_14.amc | dance |
| 132 | Varying Weird Walks | 56 | 132_01–132_56.amc | locomotion |
| 133 | Baby Styled Walk | 26 | 133_01–133_26.amc | locomotion |
| 134 | Skateboard Motions | 15 | 134_01–134_15.amc | sport |
| 135 | Martial Arts Walks | 11 | 135_01–135_11.amc | fight/action |
| 136 | Weird Walks | 33 | 136_01–136_33.amc | locomotion |
| 137 | Stylized Motions | 42 | 137_01–137_42.amc | locomotion |
| 138 | Marching, Walking and Talking | 55 | 138_01–138_55.amc | locomotion |
| 139 | Action Walks, sneaking, wounded, looking around | 34 | 139_01–139_34.amc | fight/action |
| 140 | Getting Up From Ground | 9 | 140_01–140_09.amc | everyday |
| 141 | General Subject Capture | 34 | 141_01–141_34.amc | everyday |
| 142 | Stylized Walks | 22 | 142_01–142_22.amc | locomotion |
| 143 | General Subject Capture | 42 | 143_01–143_42.amc | everyday |
| 144 | punching female | 34 | 144_01–144_34.amc | fight/action |

**Totals (website): 109 subjects, 2,435 trials. Manifest claim: 2,514 .amc. Gap: 79 (see §2).**
Subject numbers with NO trials on the website (no rows): 4, 44, 48, 50–53, 57–59,
65–68, 71–73, 84, 92, 95–101, 109, 110, 112, 116, 117, 119, 121, 129, 130.

## 6. Per-trial descriptions — CMU's own words (fetched subjects only)

Descriptions below are verbatim from mocap.cs.cmu.edu file indexes, fetched
Dec 6, 2026. All 120 fps unless noted. Subjects NOT listed here have
subject-theme labels only (§5) — their trial descriptions were not fetched
in this pass; fetch per subject from
`http://mocap.cs.cmu.edu/search.php?subjectnumber=N` when that subject's
turn comes. "Not fetched" marks trials the fetched excerpts did not show —
not missing clips.

### Subject 18 — human interaction, subject A (15 trials)
1 walk, shake hands · 2 walk, shake hands · 3 A pulls B; B resists ·
4 A pulls B; B resists · 5 A pulls B by the elbow; B resists ·
6 A pulls B by the elbow; B resists · 7 navigate busy sidewalk; A leads
the way, takes B by the arm · 8 conversation – explain with hand gestures ·
9 conversation – explain with hand gestures, walk ·
10 quarrel – angry hand gestures · 11 quarrel – angry hand gestures ·
12 friends meet, hang out; A sits, B joins A · 13 run, scramble for last
seat · 14 run, scramble for last seat · 15 chicken dance.

### Subject 19 — human interaction, subject B (15 trials)
Same 15 descriptions as subject 18, performed by subject B.

### Subject 20 — human interaction at play, subject A (13 trials)
1 chicken dance · 2 link arms, walk · 3 link arms, walk ·
4 synchronized walk · 5 synchronized walk · 6 soldiers march ·
7 soldiers march · 8 zombie march · 9 nursery rhyme – ring around the
rosey · 10 360-degree two-person whip · 11 high-five, walk ·
12 low-five, walk · 13 blind man's bluff (blindfold tag).

### Subject 21 — human interaction at play, subject B (13 trials)
Same 13 descriptions as subject 20, performed by subject B.

### Subject 22 — human interaction, subject A (25 trials)
1 B sits; A pulls up B · 2 A sits; B pulls up A · 3 A sits, holds face in
hands; B kneels, comforts A · 4 B comforts A, puts one hand on A's shoulder ·
5 A comforts B, puts both hands on B's shoulders · 6 B comforts A, puts both
hands on A's shoulders · 7 A comforts B, puts one hand on B's shoulder ·
8 hold hands, swing arms, walk · 9 A gives B a shoulder rub; B sits,
A stands · 10 A shelters B, a younger child, from harm · 11 B shelters A,
a younger child, from harm · 12 A stumbles into B · 13 A passes soda to B;
both drink · 14 alternating squats · 15 alternating jumping jacks ·
16 synchronized jumping jacks · 17 rush up, arm wrestle · 18 A stares down B,
leans with hands on high stool · 19 B stares down A, leans with hands on
high stool · 20 violence – A picks up high stool, threatens to strike B ·
21 conversation – B pounds high stool, points at A · 22 walk; B catches keys
thrown by A · 23 walk; A catches keys thrown by B · 24 walk; B catches
wallet thrown by A · 25 walk; A catches wallet thrown by B.

### Subject 23 — human interaction, subject B (25 trials)
Same 25 descriptions as subject 22, performed by subject B.

### Subject 77 — careful actions (34 trials, 60 fps) — PARTIAL
1 looking around · 2 standing · 3 ready stance · 4 Looking around ·
5 look around with flashlight · 6 searching ground · 7 poking ground ·
8 investigating thing on ground with two hands · 9 duck to avoid flying
object · 10 careful run · 11 careful run · 12 careful run in circle ·
13 careful run in figure eight · 14 careful creeping · 15 careful creeping ·
16 laying down, getting up, careful ready pose · 17 laying down, getting up,
careful ready pose · 18 laying down on back, getting up, careful ready pose ·
19 limping, hurt right leg · 20 limping, hurt right leg · 21 stretching ·
22–24 not fetched · 25 careful walk and search · 26 careful walk and search ·
27 careful walk and search · 28 careful walk · 29 creeping walk ·
30 creeping walk · 31 silent walk · 32 creeping walk · 33 creeping with limp ·
34 creep and pause, repeat.

### Subject 105 — motion (62 trials, 120 fps) — PARTIAL
1 WalkDigital8 · 2 WalkStraight · 3 Walk8 · 4 Digital8 · 5 mummyWalk ·
6 MotorCyclePose · 7–39 not fetched · 40 JumpForward · 41 JumpForward ·
42–45 not fetched · 46 Jump Turn · 47–51 not fetched · 52 SmallJumpTurn ·
53 180 · 54 180 · 55 180 · 56 90 · 57 WalkForward · 58 270 ·
59 360 smallStumble · 60 360 · 61 360 · 62 walkFigure8.
Known: trial 30 = "SexyWalk" (already converted on this machine, §3).

### Subject 111 — Pregnant Woman (41 trials, 120 fps) — PARTIAL
1 Walk backwards · 2 Bow · 3 Crawling · 4 Curtsey · 5 Dance ·
6 Get up from floor · 7–10 not fetched · 11 get up from chair · 12 Lay down ·
13 March · 14 Mope · 15 Motorcycle · 16–21 not fetched ·
22 Range of motion · 23 Run · 24 Run · 25 Shrug · 26–30 not fetched ·
31 Stepping up / stepping down · 32 Stretch and yawn · 33 Throwing ·
34 Walk · 35 Walk · 36 Walk and carry · 37 Wave · 38 Yoga · 39 Yoga ·
40 Yoga · 41 Yoga.

### Subject 143 — General Subject Capture (42 trials, 120 fps) — PARTIAL
1 Run · 2 Run to Stop · 3 Start to Run · 4 Run Figure 8 ·
5 Jumping Distances · 6 Jumping Heights · 7 Jumping Sideways ·
8–9 not fetched · 10 Walk And Pick up Tool Box · 11–19 not fetched ·
20 Catch And Throw · 21 Range Of Motion · 22 Catch And Throw Football ·
23 Punching · 24–30 not fetched · 31 Hopscotch · 32 Walk · 33 Peek A Boo ·
34 Chicken Dance · 35 Macarena Dance · 36 Airplane ·
37 Climb Up And Down Ladder · 38 Walk Digital 8 · 39 Walk Backwards ·
40 Walk Sideways · 41 Sneak · 42 Run.

## 7. League-use shortlists (from CMU themes — what to fit FIRST)

These are the subjects that matter most to XXXSL, by the game's own needs.
Counts are website trial counts.

- **Basketball:** 6 dribble/shoot (15), 102 Basketball (33), 26 basketball+bending (11). 59 clips.
- **Football throw/catch + paired:** 33/34 throw and catch football, 2-person (2+2). The paired-throw source for celebrations and synced plays.
- **Soccer:** 10/11 kick soccer ball (6+1). 7 clips.
- **Golf:** 63/64 (1+30). 31 clips.
- **Swimming:** 125 (7), 126 (14). 21 clips.
- **Fight / martial arts / action:** 144 punching female (34), 135 Martial Arts Walks (11), 127/128 action adventure (38+11), 139 action walks/sneaking/wounded (34), 74 kicks (20). 148 clips.
- **Tackles / contact / grapple-adjacent:** 22/23 interaction incl. pulls, resists, arm wrestle, stool threat (25+25), 18/19 pulls and resists (15+15), 20/21 two-person whip (13+13). 106 clips. (No true suplex/throw pair exists in CMU — the paired throw clips the audit wants are a separate wh-mocap-viewer job, not CMU.)
- **Dance / celebration:** 5 modern dance (20), 49 dance/gymnastics (22), 60/61 salsa (15+15), 93/103 Charleston (8+8), 94 indian dance (16), 131 Michael Jackson (14), 85 breakdance (15). 133 clips.
- **Acrobatics / jumps:** 85, 87, 88, 89, 90, 118 Jumping (32), 75 jumps/hopscotch (20). 143 clips.
- **Walks (the walk library):** 7, 8, 17, 35, 36, 38, 69 (75), 78, 83 (68), 91 (62), 107, 108, 120, 122 (68), 132 (56), 136, 137 (42), 138 (55), 142 — plus 137_38 "Sexy Lady Walk" already in use. ~700 clips. Note Jay's Nov 3 verdict: 07_01 is CLUMSY_WALK, never a normal walk.
- **Two-person / paired (for celebrations, synced slams):** subjects 18–23 (106 trials) + 33/34 (4 trials). 110 clips. Each needs BOTH subjects' files (A + B) to play together.
- **Skip / low value for the league:** 24–32 nursery rhymes + animal pantomime (24–32, 54, 55), 111/113/114 pregnant/post-pregnant (86), 133 baby walk (26), 111–115 odd sessions. Still labelled, still counted — the boss ordered ALL of them — but fit them last.

## 8. Blockers to 100% (animations)

1. **Zip not on this machine.** `downloads/tools/CMU_allasfamc.zip` lives on
   the audit machine's disk. This VM has 59 GB free, so it would fit — but
   there is no download route from here (shell cannot reach
   mocap.cs.cmu.edu; browser tool cannot fetch a 1 GB binary). Get the zip
   onto this machine from the audit machine, or re-download it where the
   network allows. Until then, zero clips can be converted here.
2. **79-clip count gap (§2).** List the real zip before claiming 2,514.
3. **Converter unverified (§4).** Pin down the real .amc→BVH tool and prove
   one fresh conversion end-to-end before batching.
4. **Per-trial descriptions incomplete.** Only subjects 18–23 are fully
   described here; 77/105/111/143 partial; the other ~100 subjects have
   theme labels only. Fetch each subject's file index when its turn comes.
5. **KayKit (audit order).** The audit lists "KayKit lands → CMU conversion
   pipeline" — KayKit is a separate itch.io $0 claim, still blocked. Record
   it as the audit's stated order; the conversion itself does not need KayKit.
6. **Retarget target.** Conversion is step one; fitting means retargeting
   onto the shared 22-bone names the 15 exported girls use — and the 21
   missing Match 1 slots + 183 library girls still have no game model to
   retarget onto. The fit-out can only finish as fast as the model exports.

## 9. Scorecard

| Step | Status |
|---|---|
| Shelf located (docs + manifest) | DONE — `downloads/tools/CMU_allasfamc.zip`, audit machine |
| Shelf on this machine | NOT — 0 .amc / 0 .asf found locally |
| Clips labelled (subject theme) | 2,435 of 2,514 claimed (109 subjects) |
| Clips unaccounted | 79 — needs real zip listing |
| Per-trial descriptions fetched | 7 subjects (18–23 full; 77, 105, 111, 143 partial) |
| Clips converted to BVH | 4 of 2,514 (walk-v2, Nov 3) |
| Clips retargeted onto league girls | 0 of 2,514 |
| Converter verified | NO — "vid2anim" named only in the audit line |
