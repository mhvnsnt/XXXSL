# Eirie dial sweep showcase — 2026-12-17

Godot 4.7.2 in-engine (llvmpipe/OpenGL3, 700x1050), model
`~/workspace/genesis-wiring-dec17/out/creator_pilot_eirie_genesis_packs_compact.glb`.
Script: `godot-proof/shoot_showcase.gd` (+ minimal `godot-proof/project.godot`,
so no siren_league_game autoload errors). Run:
`xvfb-run -a ~/workspace/tools/godot/Godot_v4.7.2-stable_linux.x86_64 --display-driver x11 --rendering-driver opengl3 --resolution 700x1050 --path godot-proof -s res://shoot_showcase.gd`
Logs: `proof/godot_showcase.log`, `proof/godot_showcase_resume.log`
(first run hit its 900 s timeout at sweep frame 55 under CPU contention;
`-- resume` finished hair pink/white + frames 56–71, exit 0).

## Approved base on EVERY shot
- `tpl_body_eirie=1`, `tpl_face_nanami=1`; all pack dials explicitly reset to 0
  unless listed.
- RED HAIR FIXED: hair mesh `CreatorPilot_Hair_Toulouse`, materials `Hair-1` +
  `Base-1` (scalp cap), blonde strand texture untinted in the old proof loader.
  Creator method applied: albedo tint `[0.95,0.32,0.16]` (toulouse_red from
  `siren_league_game/league/data/player_creator.json` swaps). Reads clear red
  in every shot. Blue iris: `Irises-1` tint `[0.35,0.62,1.0]` (creator blue);
  visible blue at full size (fitness_100_front.png), small at sheet size.
- Camera front/side 3.4 m, fov 40 (hair shots 3.15 m, still full body).

## Dial shots (front+side each, 28 files)
Dial ids: FIT=`Fitness base body morph-0xa615922`,
BOOBS=`Fitness Fake Boobs Morph`, BUTTS=`Fitness Fake Butts Morph`,
GB=`Ginzyu Body-0xaa96ac9`, GH=`Ginzyu Head-0xaa96a82`,
SB=`Samantha Body Morph-0xa9a7b45`, SH=`Samantha Head Morph-0xa9a7b45`.

| Files | Dials |
|---|---|
| fitness_000_front/side.png | FIT=BOOBS=BUTTS=0 (approved base) |
| fitness_025_front/side.png | FIT=BOOBS=BUTTS=0.25 |
| fitness_050_front/side.png | FIT=BOOBS=BUTTS=0.5 |
| fitness_075_front/side.png | FIT=BOOBS=BUTTS=0.75 |
| fitness_100_front/side.png | FIT=BOOBS=BUTTS=1 |
| ginzyu_050_front/side.png | GB=GH=0.5 |
| ginzyu_100_front/side.png | GB=GH=1 |
| samantha_050_front/side.png | SB=SH=0.5 |
| samantha_100_front/side.png | SB=SH=1 |
| fake_boobs_alone_100_front/side.png | BOOBS=1 only |
| fake_butts_alone_100_front/side.png | BUTTS=1 only |
| combo_fitness50_ginzyu50_front/side.png | FIT=BOOBS=BUTTS=0.5, GB=GH=0.5 |
| combo_fitness50_fakeboobs100_front/side.png | FIT=0.5, BOOBS=1, BUTTS=0.5 |
| combo_fitness100_samantha50_front/side.png | FIT=BOOBS=BUTTS=1, SB=SH=0.5 |

## Video
- `proof/fitness_sweep_0_1_0.mp4` — Fitness pack (FIT+BOOBS+BUTTS together)
  0→1→0, cosine-eased, 72 frames front, 24 fps, 3.0 s, 700x1050 h264,
  237,082 B, sha256 e0d473b23233bac3fd571eaf9fa029d9ef8be63a6657cdce3178cb6a209cb67b.
  ffprobe verified (72 frames); frames extracted at 0/0.75/1.5/2.25/2.9 s
  (`proof/video_check_*.png`, `sheet_video_check.jpg`) eye-checked:
  base → growing → peak at 1.5 s → shrinking → near base. Source frames
  `proof/video_frames/fitness_sweep_000..071.png`.

## Hair colours (9 front, full body) — TINT method, honestly
Albedo tint multiplied over the blonde Toulouse strand texture (same method
as creator swaps; NOT separate hair textures). Files `hair_<name>_front.png`:
red_default [0.95,0.32,0.16] (creator value), black [0.12,0.11,0.13]
(creator), blonde [1,1,1] (untinted texture), brown [0.42,0.25,0.16]
(creator brunette), pink [1.55,0.62,0.98], blue [0.25,0.45,1.3],
purple [0.75,0.3,1.25], white_silver [1.05,1.22,1.55], green [0.3,1.15,0.45].
Eye-check: all read as named colours; pink is hot pink (close to red family,
not pastel — multiply over blonde can't pastel); white/silver is pale
silver-grey after retint (first attempt read pale blonde, reshot); green/blue/
purple are saturated dye looks; strand detail survives all tints.

## Skin — truth: BOTH routes exist and both shot
Mira/testing-grounds (Dec 10, commit d6a07f65) defined in
`siren_league_game/league/data/player_creator.json`:
1. **7 skin tones = albedo TINTS over authored maps** (`testing_grounds.skin_tones`),
   shot front at exact creator values, files `skin_tint_<nn>_<id>_front.png`:
   01_porcelain [1.08,1.05,1.02], 02_authored_fair [1,1,1],
   03_light_tan [0.92,0.78,0.66], 04_golden [0.82,0.62,0.45],
   05_amber_brown [0.68,0.46,0.32], 06_deep_brown [0.5,0.33,0.23],
   07_rich_deep [0.38,0.25,0.18]. Applied to Torso/Face/Lips/Legs/Arms/
   EyeSocket/Fingernails/Toenails (creator skin slot). LABEL: material tint
   preview, texture detail kept, NOT new skin textures.
2. **6 true skin TEXTURE sets** (`testing_grounds.skin_sets`): Eirie authored
   (embedded in GLB = base shots) + Arzu/Nanami/Anemi/Meena/Mukta zone maps
   (face/torso/legs/arms JPGs) held in `siren_league_game/models/` — all 20
   files verified present. Shot front swapping albedo textures per zone:
   `skin_texture_set_{arzu,nanami,anemi,meena,mukta}_front.png`.
   Note: creator code only records the skin-set pick; it does not yet apply
   the texture swap itself (no albedo_texture code in player_creator.gd) —
   this shoot applied it manually the same zone way.

## Eye-check defects (every image read; sheets + full-size spot checks)
Contact sheets: `sheet_fitness.jpg`, `sheet_ginzyu_samantha.jpg`,
`sheet_fake_combo.jpg`, `sheet_hair.jpg`, `sheet_skin_tint.jpg`,
`sheet_skin_texture_sets.jpg`, `sheet_video_check.jpg`,
`sheet_video_frames_sample.jpg`.
- Fitness sweep: smooth progressive growth bust+glutes+hips, no popping,
  no mesh explosion; at 1.0 breasts are near-spherical/high (pack look),
  upper arms bulge, hands rest against outer glutes in side view.
- Ginzyu 1.0: extreme glute shelf in side view, belly pushed out; head dial
  changes face only subtly under Nanami face + red hair (hard to tell 0.5 vs
  1.0 face at this distance).
- Samantha 1.0: bust+hips+glutes grow, face change subtle like Ginzyu.
- Fake Boobs alone: bust grows, rest of body stays base (glutes in side are
  base Eirie, not the morph). Fake Butts alone: hips/glutes widen, bust base.
- Combos stack cleanly, no clipping/explosion; fitness100+samantha50 is the
  most extreme silhouette, arms pressed to glutes.
- Skin tints: smooth range; deep tones go reddish-brown and face gets very
  dark with high eye contrast; lips/nails tint with skin (creator slot
  behaviour). Porcelain vs authored barely differ.
- Skin texture sets: all five read pale/fair on Eirie (none is a deep tone);
  face makeup/brow paint differs per set and sits over Eirie's retained
  normal/bump maps; Lips material takes the face map; slight neck/shoulder
  zone seams; nipple contrast varies (Arzu palest, Anemi darkest). Real
  texture detail (freckles/mottling) present, unlike tint route.
- General: upward gaze (source pose), A-pose, bare base body default,
  feet flat on ground plane line, no hair/face texture breakage, red hair +
  blue iris consistent across all 49 stills + video.

## File inventory (proof/)
49 still PNGs (28 dial + 9 hair + 7 skin tint + 5 skin texture set),
72 video frame PNGs in video_frames/, 5 video_check PNGs,
fitness_sweep_0_1_0.mp4, 8 contact-sheet JPGs, 2 godot logs. 34 MB total.
Not landed to any repo (parent lands). AC breast animation / implant
transfer untouched (other lane).
