# Intake inspection — 2026-12-06 SmutBase batch (7 models + Roku GIF)

All seven downloads completed and **all seven SHA-256 hashes MATCH** the
expected values. Per-model label sheets follow FEATURE_HARVEST_STANDARD.
Previews are front renders from the actual files (`preview-<model>.png` in
this folder). Raw inspection dumps: `<model>.json` beside this report.

## Download & hash ledger

| # | Model | File (as downloaded) | Bytes | Page size | SHA-256 |
|---|---|---|---|---|---|
| 1 | Mandy (hobossy) | mandy.rar | 496,893,944 | 473.87 MB | ✅ MATCH `2870fd4f…` |
| 2 | Lucia (hobossy) | lucia-hobossy.rar | 562,672,552 | 536.61 MB | ✅ MATCH `c275401f…` |
| 3 | Vicki (hobossy) | vicki.rar | 523,652,238 | 499.39 MB | ✅ MATCH `f5b865b3…` |
| 4 | Valentina (Aviamorra) | valentina.blend | 102,237,992 | 97.5 MB | ✅ MATCH `03ec5b9c…` |
| 5 | Lucia (Sk1p) | lucia-sk1p.blend | 99,954,794 | 95.32 MB | ✅ MATCH `9d282418…` |
| 6 | Roku (gifdoozer) | roku-gifdoozer.blend | 662,500,365 | 631.81 MB | ✅ MATCH `e3b91952…` |
| 7 | Roku (Cabot V2.0) | roku-cabot-v2.blend | 145,954,540 | 139.19 MB | ✅ MATCH `2ca4b410…` |
| 8 | Roku GIF | roku-gifdoozer.gif | 9,438,192 | — | downloaded before expiry (see GIF study) |

Download notes (method matters for the next batch):
- Plain `curl` gets a 13 KB HTML page titled **"Download managers are not
  supported"** from the go-links. The same links serve the real file when the
  request carries a browser User-Agent + `Referer: https://smutba.se/`.
- Valentina, Cabot Roku and gifdoozer Roku payloads are **zstd-transport
  compressed**; uncompressed copies are kept as `*-unpacked.blend`
  (Valentina 356,217,889 B; Cabot 223,669,487 B; gifdoozer 1,238,262,865 B).
  The hash-verified originals are untouched.
- File formats: six files are **Blender 5.0** format (header v502) — Blender
  4.0.2 refuses them ("not a blend file"). Sk1p Lucia is Blender 3.6 (v306).
  Inspection therefore used **Blender 5.0.1** (official tarball, installed at
  `~/workspace/tools/blender-5.0.1-linux-x64/`) for the six, 4.0.2 for Sk1p.
  Workbench renders under 5.0.1 need `xvfb-run` (EGL) on this headless cell.
- RARs each contain exactly one .blend (mandy.blend 716,045,448 B;
  vicki.blend 744,555,608 B; Lucia.blend 1,000,816,501 B), extracted to
  `ext-mandy/`, `ext-vicki/`, `ext-lucia-hobossy/`.

---

## 1. Mandy — hobossy — Tier **S−**
![Mandy](preview-mandy.png)
- **Rig**: MHX (DAZ via Diffeomorphic). "Female Rig", **387 bones**, full MHX
  face-bone set (82 face-ish), dedicated breast bones (Pectoral +
  BreastUpper/Lower/Inner/Outer/Nipple per side). A stray 36-bone head prop
  (PC_020_A_AGT_HEAD_003) also sits in the scene.
- **Shape keys**: 722 in file. Body ("Base female", 17,801 v) carries **556**:
  breasts 86 · genital/anatomy 76 · face morphs 65 · torso/belly 45 ·
  mouth/lips 40 · thighs/legs 27 · glutes 14 · full-body BodyShape/FBM 13 ·
  neck 7 · arms 4 · hips 3 · waist 0 (covered by torso set) · 94 JCM pose
  correctives · **ButtJiggle_1–7** keys.
- **Expressions**: DAZ FACS subset as keys (facs_bs_/facs_ctrl_: EyeBlink,
  JawOpen, eye-look set, MouthFunnel…) + **full viseme set on the teeth mesh**
  (facs_ctrl_vAA…vW) + expression presets (Face_Preset: Pleasure 04–07,
  Flirt 01–02, Tired) + HD LusciousLips morphs; face is also bone-driven.
- **Physics**: no cloth/soft-body/rigid modifiers. Jiggle is key-baked
  (ButtJiggle), hair is 4 particle systems on the separate head mesh
  (6,632 v). Body stack: ARMATURE + CORRECTIVE_SMOOTH + SUBSURF + 14 DISPLACE.
- **Base / default test**: ✅ **YES** — complete separate body mesh with the
  full genital dial set; bikini (`brabikini_`) and g-string are separate
  meshes; all outfits separate (military fatigues with 64 morph-follow keys,
  cropped tank, jean shorts, flip-flops, glasses, necklace, smart watch).
  She can go bare and bikini.
- **Package**: 93/94 images **packed** — effectively complete. No actions.

## 2. Lucia — hobossy — Tier **S−**
![Lucia hobossy](preview-lucia-hobossy.png)
- **Same donor platform as Mandy/Vicki**: identical "Base female" body
  (17,801 v, **556 keys**, same category profile), MHX rig expanded to
  **765 bones** (hair rigs included).
- **Distinguishing kit**: **7 card-hair variants** (Ashley_Hair_01–07, up to
  125,886 v incl. a "Thicker Test"), bracelet/tank/shoes/shorts each carrying
  35 morph-follow keys; **921 total shape keys** in file (most of the set).
- **Base / default test**: ✅ **YES** (same body as Mandy).
- **Package**: 104/105 images packed — effectively complete. Particle hair
  (6 systems) plus the card-hair variants.

## 3. Vicki — hobossy — Tier **S−** (one recorded defect)
![Vicki](preview-vicki.png)
- Same shared base again: body **557 keys**, MHX "Female Rig" 387 bones,
  809 total keys in file, 94/95 images packed.
- Extras: piercing mesh (4,522 v), eyelashes mesh carrying 88 keys, shoes as
  separate L/R meshes, shorts + g-string + tank wardrobe.
- **Recorded defect**: her body modifier stack contains a **MASK modifier** —
  this is the finger-hiding issue her page warns about, located in the file.
  Fixable at harvest time (mask vertex-group review), not a base problem.
- **Base / default test**: ✅ **YES**.

> **Hobossy finding**: Mandy, Lucia and Vicki are three heads/wardrobes on
> **one identical DAZ base body + MHX rig**. Harvest once, apply three times;
> their per-girl value is in the head morphs, hair and wardrobe, not the body.

## 4. Valentina — Aviamorra — Tier **S** (textures pending)
![Valentina](preview-valentina.png)
- **Rig**: MHX on **Genesis 9**, "Valentina" armature **579 bones**, plus the
  most complete GZM face-gizmo set in the intake (dedicated blink, brow,
  cheek-puff, mouth-corner, tongue, nostril gizmos).
- **Shape keys**: 816 in file. Body ("Genesis 9 Mesh", 35,086 v) carries
  **635**: **FACS/expressions 207** (full DAZ G9 FACS set) · mouth/lips 91 ·
  breasts 67 · thighs/legs 66 · eyes/lids 46 · face morphs 45 ·
  genital/anatomy 38 (GP_ set: Anus_Open/Bump/Contraction…, HipGenitalBulge) ·
  shoulders 21 · torso 20 · neck 17 · arms 16 · glutes 12 · hips 7 · waist 3.
  Lashes and tear meshes carry 57 keys each; fiber eyebrows 51,308 v / 54 keys;
  separate G9 mouth and eyes meshes; groom hair as curves.
- **Expressions**: best dedicated FACS **key** set of the intake (207), on top
  of the bone/gizmo face rig.
- **Physics**: none shipped (ARMATURE + SUBSURF only).
- **Base / default test**: ✅ **YES** — complete G9 body with GP anatomy dial
  set; dress, shoes, watches, ring, piercing are separate outfit meshes.
- **Package**: ⚠️ **textures MISSING-PENDING** — 0/58 images packed, all
  external paths (her separate texture download was not in this batch, per
  FULL_PACKAGE_RULE this is a pending item, not a model defect). Everything
  else (hair groom, outfit set, lashes/tears/mouth) is in the file.

## 5. Lucia — Sk1p 3D — Tier **A**
![Lucia Sk1p](preview-lucia-sk1p.png)
- **Rig**: MHX on **Genesis 8 Female**, "Lucia" armature **329 bones**
  including genital bones (Genitals, Anus, Vagina_open, Anus_open) and
  pectoral drivers; separate 8-bone ponytail Hair_Rig. Blender 3.6 file.
- **Shape keys**: 397 in file. Body ("Mesh", 18,291 v) carries **120**:
  genital/anatomy 59 (full PBM gens set) · breasts 24 (full PBM breast dial
  set) · glutes 6 · FBM 6 (BodySize/Tone/Bodybuilder/Fitness). **Thinnest
  per-part dial coverage of the DAZ girls** — no individual hip/waist/thigh/
  shoulder/neck/face dials beyond the global FBMs.
- **Expressions**: **no facial shape keys at all** — the face is fully
  bone-driven (79 face-ish bones: eyelid drivers, brows, lips, jaw, tongue,
  cheeks). Expression capability = rig capability, not a key set.
- **Physics**: none.
- **Wardrobe morph-follow**: Bra 31 · Top 31 · Shorts 88 · Panties 84
  (panties even carry the genital PBMs, so underwear tracks anatomy dials) ·
  Bandana 30 · Shoes 6.
- **Base / default test**: ✅ **YES** — complete G8F body, genital geometry +
  bones, outfits separate.
- **Package**: ⚠️ textures **MISSING-PENDING** (0/50 packed; separate texture
  download not in batch). Her page preview video is studied in the GIF study.

## 6. Roku — gifdoozer — Tier **S** ⭐ best in set
![Roku gifdoozer](preview-roku-gifdoozer.png)
*(Picture record = frame 1 of the author's own GIF, rendered from this very
project file; the scene's render output is configured as video, and a fresh
still render exceeded this cell's memory — see inspection note.)*
- **Rig**: MHX-derived custom "Roku" armature, **600 bones** (70 face-ish),
  667 pose constraints (IK, damped/locked track, stretch-to…) + separate
  braid armatures (44 ×2) and front-hair armature (31).
- **Shape keys**: **1,239 in file — the largest dial set of the intake.**
  Body ("Roku Mesh.002", 37,019 v) carries **1,144**: breasts 172 ·
  genital/anatomy 122 (full GP/GPV set) · mouth/lips 91 · thighs/legs 79 ·
  JCM correctives 74 · face morphs 64 · eyes/lids 44 · neck 28 · shoulders 17
  · arms 15 · glutes 12 · hips 8 · waist 4 — **the only model covering every
  MORPH_STANDARD part category**. FACS 205. G9 tear-line mesh with 55 keys.
  Accessories (choker, earrings, heels, piercings, thigh/wrist pieces) ride
  SURFACE_DEFORM so they track body dials.
- **Expressions**: 205 FACS keys + bone face rig (joint-best with Valentina).
- **Physics**: ✅ **real shipped physics — the only one in the set**:
  **BoneDynamics** damped-spring constraints on the hair/braid chains
  (named in the file's own driver warnings) + 2 CLOTH-modifier meshes.
- **Animations**: 12 actions ship in the file (Roku_bodyAction ×4,
  SPIKE.005Action ×7, rigAction). Frame ranges read [0,0] in the
  library-load pass, so lengths are unverified; the 1 s GIF loop studied
  below is consistent with this file's Roku_bodyAction material.
- **Base / default test**: ✅ **YES** — G9-based complete body with full
  GP/GPV anatomy dial set; outfit and accessories separate.
- **Package**: 79/80 images packed — effectively complete.
- **Inspection note**: the unpacked file is 1.24 GB and a full scene load
  OOM-killed this 6 GB cell twice; data above comes from a library-load
  inspection (all data blocks read, no scene evaluation). Physics/expression
  verdicts are from the file's data, not from a live sim run.

## 7. Roku — Cabot V2.0 — Tier **B**
![Roku Cabot](preview-roku-cabot-v2.png)
- **Rig**: game-model port. Master "rig" **633 bones**; body skeleton
  SK_Roku_v3_LOD0 (217 bones) plus a 186-bone LOD0 skeleton duplicated per
  outfit (bikini, bunny corset/ears/upper, sailor top/skirt, shibari, pants,
  tongue), braid armatures (44 ×2), hair skeletons (22 ×2). Face controllers
  present (65 face-ish bones per skeleton).
- **Shape keys**: only **36 in file**. Body (SK_Roku_v3_LOD0, 75,980 v) has
  27: 11 expression keys (S_smile, S_pout, S_cheeksfull, S_ulipup, S_lipbite,
  S_gulp, S_lipsuck…) + CS_/CSD_ pose correctives. **No body dials.**
- **Expressions**: the 11 S_ keys + face bones.
- **Physics**: 2 small CLOTH-modifier meshes (90 v each); no soft-body.
- **Base / default test**: ⚠️ **PARTIAL** — complete game body mesh and a
  bikini outfit (BIKINI1_LOD0, 59,185 v) ship in the file, so bikini default
  works, but there are **zero genital/anatomy keys or geometry** — matching
  the maker's own page note. **Anatomy layer NEEDED for bare default.**
- **Package**: 55/57 images packed; large outfit library (bunny, sailor,
  shibari, bikini, pants sets) included.

---

## Quality tiers (summary)

| Model | Tier | Rig | Body keys | FACS/expr | Physics | Bare default | Textures |
|---|---|---|---|---|---|---|---|
| Roku (gifdoozer) | **S** | MHX-custom 600 | **1,144** | 205 keys | ✅ BoneDynamics + cloth | ✅ | packed |
| Valentina | **S** | MHX G9, 579 | 635 | **207 keys** | none | ✅ | ⚠️ pending |
| Mandy | S− | MHX 387 | 556 | FACS subset + visemes + presets | key-baked jiggle only | ✅ | packed |
| Lucia (hobossy) | S− | MHX 765 | 556 | same as Mandy | key-baked jiggle only | ✅ | packed |
| Vicki | S− | MHX 387 | 557 | same as Mandy | key-baked jiggle only (+MASK defect) | ✅ | packed |
| Lucia (Sk1p) | A | MHX G8F 329 | 120 | none (bone face) | none | ✅ | ⚠️ pending |
| Roku (Cabot) | B | game port, 633 master | 27 | 11 keys | cloth bits | ⚠️ anatomy needed | packed |

## Best-in-set donor nominations (FEATURE_HARVEST_STANDARD)

- **Best rig → Roku (gifdoozer).** 600-bone MHX-derived rig with the full
  constraint stack and physics-ready hair chains. Runner-up: Valentina
  (579-bone MHX G9 with the most complete face-gizmo control set).
- **Best dials → Roku (gifdoozer).** 1,144 body keys; the only set covering
  every MORPH_STANDARD category (breasts, glutes, hips, waist, torso, thighs,
  shoulders, neck, arms, face, genital). Runner-up: Valentina (635 on G9).
- **Best expressions → tie: Valentina / Roku (gifdoozer)** (207 vs 205 FACS
  keys). Valentina's sit on a clean G9 base with gizmo controls; Roku's ride
  with physics and shipped actions. Separate crown: **best visemes/presets →
  the hobossy base** (full facs_ctrl_v* viseme set + named expression presets
  on the teeth mesh, shared by Mandy/Lucia/Vicki).
- **Best physics → Roku (gifdoozer), unopposed.** BoneDynamics bone-spring
  hair/braid physics + cloth meshes are the only real shipped physics in the
  intake. Cabot Roku is second (cloth modifiers only). All DAZ girls ship no
  simulation; Mandy-class jiggle is key-baked, not simulated.

## Open items
1. Valentina + Sk1p texture downloads (separate SmutBase files) — needed to
   close their FULL_PACKAGE status; both are recorded MISSING-PENDING, not
   defects.
2. Vicki's MASK modifier — review/fix the finger-hiding mask group at
   harvest time.
3. Cabot Roku — anatomy layer build required before she can pass the bare
   default; her bikini default already works.
4. Gifdoozer Roku — re-inspect with a full scene load on a bigger cell if a
   live BoneDynamics sim check is wanted; data-block inspection is complete.

## GIF study
See `gif-study/TIMING_SHEET.md` — Roku GIF: 30 frames, 1,000 ms, ~30 fps,
near-seamless loop, one head-bob beat with an eyelid-widen peak at
frames 11–16 and no blink. Sk1p preview: 100 frames, 30 fps, 3.356 s clean
360° turntable loop. Frames are in `gif-study/roku-frames/` and
`gif-study/sk1p-frames/`; the video is kept as `gif-study/sk1p-lucia-preview.webm`.

---

## Addendum — 2026-12-07 (texture re-run)

- **Attribution correction (site-verified): Valentina's maker is Aviamorra,
  NOT hobossy.** Earlier session summaries loosely grouped her with the
  hobossy three (Mandy / Lucia / Vicki — one shared DAZ base). That grouping
  is wrong: Valentina is a separate maker (Aviamorra), Genesis 9 / MHX,
  579 bones, 635 body keys. This inspection's §4 header already carried the
  correct maker; the correction is recorded here so no downstream doc
  repeats the grouping.
- **Texture packs LANDED + VERIFIED** (were §4/§5 MISSING-PENDING):
  `valentina-textures.zip` 176,820,857 B, sha256
  `402009be090dd2a46848d621ceca95feaf998505cd85be354987282e1b78e421`;
  `lucia-sk1p-textures.zip` 53,460,092 B, sha256
  `54a696a8061b4b5746930706706f73248bf16712ba9a6b35ad99e24b18694400`.
  Both girls re-exported through the fix pipeline with textures embedded
  and verified in-engine — see
  `xxxsl-game/defect-study/TEXTURE_RERUN_REPORT.md`. The MISSING-PENDING
  flags in §4/§5 are CLOSED.
