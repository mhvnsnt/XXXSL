# Eirie Kimotahla — per-model log

- **Status:** DOWNLOADED + VERIFIED — render BLOCKED on the Genesis 8 Female Starter Essentials base content (not on disk; DAZ 3D sign-in blocked on a rejected saved password — Jay has the secure card to correct it). Import script ready, Diffeomorphic enabled, gate-tested. No render, no GLB, no default verdict yet.
- **Audit verdict:** not audited (not in the first-21 / league-bar audit set). She is a RenderHub Genesis 8 Female character, not a SmutBase model.

## Source

- **Product:** "Eirie Kimotahla for Genesis 8 Female" by GrimmSpring, RenderHub
- **Order:** #430601, Extended Use License, $6.00, placed 2026-12-08 20:41 CST, Visa ending 7441. Do NOT buy again.
- **Download:** RenderHub My Downloads, downloaded 2026-12-10 01:33 UTC (browser task, device browser, signed in as Fmmgmars). Download verified by the parent.
- **File:** `eirie_kimotahla_for_genesis_8_female.zip`, 51,443,640 B
- **SHA-256:** `c1252a250be3a5fc39f7de108f7e050ef04480a15cb9738e1ecf65a863ea007c` — re-verified by this lane on the staged copy, MATCH.
- **Original browser file:** `~/workspace/browser_downloads/node-session-d1fdcca2-d138-4240-9a22-90c9bf540a59/browser-download-20261210T013355.536154796Z-3-eirie_20kimotahla_20for_20genesis_208_20female.zip` (kept, untouched)
- **Staged:** `~/workspace/xxxsl-work/landing-staging/renderhub/eirie-kimotahla/` — zip (copy) + extracted `My Library/` + merged content root `daz-content/` (her package copied in; G8F base to be added when downloaded).

## What the package contains (verified by listing + reading the files)

- **Character preset:** `Eirie Kimotahla.duf` (Genesis 8 Female root node, full G8F rig incl. face rig, eyes, pectorals; label "Eirie Kimotahla G8F"). Dials 6 modifiers: Eirie Kimotahla Body Morph + Head Morph, PHMEyelashesLengthUpper/Lower + Curl (base morphs), SkinBinding.
- **Morphs (2):** `Eirie Kimotahla Body Morph.dsf` — 16,556 deltas (full G8F mesh, vertex_count 16,556), value 0–1, auto_follow; `Eirie Kimotahla Head Morph.dsf` — 6,106 deltas (head region), value 0–1, auto_follow. Both ZBrush-group morphs.
- **Skin preset:** `Eirie Kimotahla Skin.duf`, 16 materials: Torso, Face, Lips, Teeth, Ears, Legs, EyeSocket, Mouth, Arms, Pupils, EyeMoisture, Fingernails, Cornea, Irises, Sclera, Toenails.
- **Skin diffuse maps (her own):** `Eirie_Kimotahla_face_10.png` 4096×4096, `Eirie_Kimotahla_torso_05.png` 4096×4096, `Eirie_Kimotahla_arms.png` 4096×4096, `Eirie_Kimotahla_legs.png` 4096×4096, `Eirie_Kimotahla_eyes.png` 2048×2048.
- **Eye maps:** `Eirie_eyes_Iris.jpg` + `_bump`, `Eirie_eyes_Sclera.jpg` + `_bump`.
- **Mouth maps:** `EirieMouthMapD.jpg` (diffuse) + `EirieMouthMapB.jpg` (bump).
- **Bump/specular maps:** fall back to the G8F base maps (`G8FBase*MapB_1002/1001/1003/1004`, `G8FBase*MapS_*`, `G8FBaseEyes01_1007`, `G8FBaseEyesB_1007`) — those come WITH the Starter Essentials, NOT in this package.
- **Poses (3):** `Eirie Kimotahla Pose 01/02/03.duf` (preset_pose), duplicated under `People/.../Poses/Grimmspring/` and `People/.../Characters/Grimmspring/`; preview PNGs included. Instructions note poses 01 + 02 are standing poses.
- **Clothing: NONE. Hair: NONE. Geometry: NONE.** This package is a morph + skin for Genesis 8 Female only. The base figure, its geometry, UV set (Base Female), and eyelash morphs all come from the Starter Essentials.
- **Instructions.txt:** requires Daz Studio 4.10+ and Genesis 8 Female Starter Essentials (via DAZ Install Manager). Warns: "due to the characters overweight features some basic genesis female 8 poses will not work and overlapping or clipping will appear" — she is a heavier-set character. Pose-limit popups: select TURN OFF LIMITS.

## Default / bare-base

- **Verdict: UNTESTED — no verdict from the file list alone.** The verdict comes from the render.
- What the files do establish: the package is morph + skin only, so the rendered body IS the Genesis 8 Female base figure with her morphs and skin — there is no clothing mesh in the package to hide anything. If the import renders, the bare body should be visible by construction; the render is what proves it (textured skin, eyes with irises, no missing pieces).
- **Hair is NOT in the package.** A render will show a bald head unless a hair asset is added. Product fact, not a defect to hide. Starter Essentials contents include Toulouse Hair (per the product page) — that is the first candidate; Jay decides. Do NOT invent hair.

## Render prep (done)

- **Blender:** 5.2.0 LTS at `~/workspace/blender/blender-5.2.0-linux-x64/blender` — version confirmed.
- **Diffeomorphic import_daz:** installed at `~/.config/blender/5.2/scripts/addons/import_daz`, version 5.3.0. ENABLED in Blender 5.2 userprefs 2026-12-10 and verified loading in a normal (non-factory) startup (`import_daz enabled: True`, `import OK`). Watch item: the addon is written for Blender 5.3.0 and prints a version warning on 5.2.0 — it registered cleanly, but the real test is the first import. If it misbehaves on import, the fallback is a 5.2-compatible Diffeomorphic release or Blender 5.3.
- **Merged DAZ content root:** `landing-staging/renderhub/eirie-kimotahla/daz-content/` — her `data/`, `People/`, `Runtime/` copied in (32 files). The G8F Starter Essentials `data/`, `People/`, `Runtime/` get copied over the same root when downloaded (no path collisions: hers live under `Grimmspring/`, base under `DAZ/`).
- **Import script:** `landing-staging/renderhub/eirie-kimotahla/import_eirie.py` — compiles clean; gate-tested in Blender (aborts with BLOCKED naming the missing `Genesis8Female.dsf` — verified 2026-12-10). Steps when run: assert base present → set Diffeomorphic content root → import character .duf → apply Skin .duf → apply Pose 01 → report meshes/shape keys/materials → render front + 3/4 stills (1280×720, Workbench/STUDIO, light grey) → export GLB with Blender's own exporter, LANE3 settings (`export_morph=True`, `export_morph_normal=True`, `export_skins=True`, `export_def_bones=True`, `export_apply=False`).

## Blocker — what is owed

1. **DAZ sign-in:** Jay has the secure card to correct the rejected saved password. No one else can do this step.
2. **Genesis 8 Female Starter Essentials (FREE, SKU 42071):** download from DAZ 3D once signed in — $0 checkout, do NOT check the $50 Interactive License or the $1.99 3D Printing License. Install/copy its `data/`, `People/`, `Runtime/` into `daz-content/`.
3. **Then:** run `import_eirie.py`, look at the stills, record the default verdict with evidence, verify the GLB by read-back (morph counts = source counts: 2 package morphs + any base morphs the import carries), stage GLB + log for the repo (no push — flag-blocked).

## Rules honored

- Nothing bought. No pirate/mirror source used or sought for the G8F base. No repo push (flag-blocked — stage only). Source zip untouched in `browser_downloads/`; staging copy used for all work.
