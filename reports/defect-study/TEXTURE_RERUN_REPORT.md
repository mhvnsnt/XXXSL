# XXXSL texture re-run — Sk1p Lucia + Valentina

Closes the one open item of `FIX_REPORT.md` §7: the two texture packs that
were blocked on expired SmutBase signed links have landed, and both girls
were re-run through the finished fix pipeline with textures in place.
Both now render **textured in-engine** — the last two white models are gone.

Working files for this pass live in `defect-study/texture-rerun/`
(configs, logs, source renders, side-by-sides, this pass's backups).

## 0. Attribution correction — Valentina's maker is Aviamorra

**Valentina is by Aviamorra (site-verified), not hobossy.** Earlier session
summaries loosely grouped her with the hobossy three (Mandy / Lucia /
Vicki — one shared DAZ base body). She is a separate maker and a separate
base: Genesis 9 / MHX, 579 bones, 635 body keys, 207 FACS. Recorded here
and as a dated addendum in the intake notes
(`xxxsl-recovery/intake-2026-12-06/INTAKE_INSPECTION.md`, whose §4 header
already carried the correct maker). The fix-pass report already used the
correct attribution ("Valentina (Aviamorra)").

## 1. Packs — verified, placed, source renders

| Pack | Bytes | SHA-256 (recomputed on disk, matches) |
|---|---|---|
| `valentina-textures.zip` | 176,820,857 | `402009be090dd2a46848d621ceca95feaf998505cd85be354987282e1b78e421` |
| `lucia-sk1p-textures.zip` | 53,460,092 | `54a696a8061b4b5746930706706f73248bf16712ba9a6b35ad99e24b18694400` |

Placement (PERFECT_BASE_RULE — originals untouched, all work on copies in
`texture-rerun/work/<girl>/`): each zip's `textures/` folder was unzipped
beside a copy of the source blend, exactly where the blends' `//textures/`
paths point.

Image resolution probe (per blend, with the pack in place):

- **Lucia (Sk1p)** — 49 external images, **49/49 resolve**, 0 packed,
  0 missing.
- **Valentina** — 57 external images, 51 resolve directly; the 3 flagged
  "missing" with literal paths are UDIM-pattern images
  (`Base_Normal_Map.<UDIM>.jpg` etc.) whose shipped tiles load with data
  (verified 4096², `has_data=True`), and 3 are empty-path placeholders
  (`ph_albedo`/`ph_normal`/`Viewer Node` — the author's own unfilled
  Diffeomorphic placeholders, source state, left as authored).
  - One placement alias was needed in the working copy: the blend's
    TILED `Base_Roughness` expects `Base_Roughness.<UDIM>.jpg` tiles; the
    pack ships the tile as `Base_Roughness_02.jpg` (4096²). A copy named
    `Base_Roughness.1002.jpg` was placed beside it in the **working copy
    only** so tile 1002 (torso) loads. Tiles for other surfaces were not
    shipped by the maker; nothing was invented for them.

Source-side render proof (D0 state, study harness `render_source.py`):

- `texture-rerun/shots/lucia-sk1p-source-eevee.png` — fully textured
  (skin, face/makeup, nails). A Workbench-texture render is alongside it
  (`lucia-sk1p-source-textured.png`).
- `texture-rerun/shots/valentina-source-eevee.png` — fully textured
  (skin, face/makeup). Rendered on the 6 body meshes only: the 5 groom
  CURVES objects were excluded from this Blender render (Eevee groom
  evaluation OOM-kills this 6 GB cell — the same limit recorded at
  intake); the groom is in the export as cards, §3. Note her
  Workbench-texture-mode render (`valentina-source-textured.png`) shows
  black torso/legs — a Workbench single-image/UDIM display artifact, not
  a texture defect; the Eevee render is the authoritative source proof.
- Memory note: full-res Eevee source renders OOM-killed twice on this
  cell; the proof renders were made from `texture-rerun/renderwork/`
  copies whose textures are downscaled to ≤1024 px **for the render
  only**. All exports below used the full-res working copies.

## 2. Re-run through the fix pipeline

Same script (`defect-study/fix/fix_export.py`), same configs as the
completed pass (copies at `texture-rerun/cfg-<girl>-rerun.json`, only the
output paths differ): D0 by deletion with the same keep lists, sanitize
OFF for both (the study scoped sanitize to the hobossy three;
source-faithful materials), pilot export settings. Sources never saved.

- **Lucia (Sk1p)** — Blender 4.2.9 on `lucia-sk1p.blend`. Deleted 39
  objects (whole `Outfit` collection + `Hidden` GZM gizmos), same as the
  fix pass. Her hair is a real mesh, kept as-is (no conversion, per the
  study). Exported GLB 58,978,384 B (fix pass: 13.6 MB untextured).
- **Valentina** — Blender 5.0.1 on the unpacked blend (same file the fix
  pass used). Deleted 117 objects (whole `Valentina Outfit` + `Hidden`
  GZM collections). Groom curves → cards under their original names with
  the fix-pass strides/widths: 1,499 + 1,039 + 1,038 + 695 + 46 = 4,317
  cards — identical counts to the fix pass. One additional step was
  required, §3. Exported GLB 300,838,384 B (fix pass: 181 MB).

## 3. Valentina skin materials — the Dirt defect and the twin fix

Attempt 1 (straight re-run) embedded 13 images and verified structurally,
but in-engine she rendered **grey mottled marble**: the exporter had
bound, for all four `Valentina Skin - *` materials,
`baseColorTexture = Dirt`, `normalTexture = Wet Skin Height`,
`metallicRoughnessTexture = Wet Skin`.

Root cause: the author's skin shaders are layered overlay networks (true
skin maps mixed with Dirt / Wet Skin / Veins / MicroSkin detail through
group nodes). Blender evaluates the full tree correctly (see the Eevee
source render), but glTF carries one image per slot and the exporter's
node-tracing latched onto the overlay images — the same failure class as
the Hair-BSDF white-hair defect (FIX_REPORT §6.1).

Fix, using the pipeline's own precedent (hair glTF twins): in the working
copy, in memory only, each skin material's tree was rebuilt as a faithful
Principled twin carrying the author's actual per-surface maps (material
names and mesh slots unchanged; blend never saved). Driver:
`texture-rerun/twin_driver.py`. UV basis verified first: all skin
surfaces sample the render-active `Base Multi UDIM` layer, and the
author's plain images are single UDIM tiles under REPEAT wrap
(Head U∈[0,2], Body U∈[1,2] = tile 1002, Legs U∈[2,3] = tile 1003,
Arms U∈[3,4] = tile 1004) — the twins use exactly that.

| Material | Base color | Normal | Roughness |
|---|---|---|---|
| Valentina Skin - Legs | `Legs_Color` | `Legs_Normal` | scalar 0.5 |
| Valentina Skin - Arms | `Arms_Color` | `Arms_Normal` | scalar 0.5 |
| Valentina Skin - Body | `Body_Color` | `Base_Normal_Map` tile 1002 (plain load of the shipped tile file) | `Base_Roughness` tile 1002 (the §1 alias) |
| Valentina Skin - Head | `Base_Color_02` | `Base_Normal_Map_03` tile 1001 (plain load) | scalar 0.5 |

Known minor deviations, all forced by what the maker shipped: the
overlay detail layers (Dirt/Wet/Veins/MicroSkin) and SSS do not cross
glTF and are not in the twins (same as every other girl in the set);
Head-surface polys in the U∈[1,2] band wrap-sample the 1001 normal tile
(the maker shipped no 1002 tile for that map); Arms/Legs/Head roughness
is a 0.5 scalar because only the torso roughness tile was shipped.
Attempt 1's GLB is kept at `texture-rerun/out/valentina-attempt1-dirt.glb`
as the defect record.

Sk1p needed no equivalent step: her exported material bindings were
audited and are the author's correct maps throughout (Torso-C, Face-C,
Legs-C, Arms-C + matching bump maps), and her in-engine shot confirms it.

## 4. Verification (verify_glb.py + baseline diff vs the fix-pass GLBs)

**Lucia (Sk1p)** — mesh set == D0 keep list (4 meshes: body, 2 eyelash,
hair); body morphs **119** == fix-pass sheet; skins Lucia **329** +
Hair_Rig 9 (the 9th joint is the exporter's armature-root joint — see
below); **embedded images 0 → 20** (full face/torso/arms/legs color +
bump sets, eye, hair color+normal, eyelashes).

**Valentina** — mesh set == D0 keep list (11 meshes incl. converted
groom cards); morphs Body **634**, Eyes 1, Eyelashes 56, Mouth 8,
Tear 56, Eyebrows 53 — the bring-up keyed multiset [1,1,8,53,56,56,634]
reproduced exactly; skin **579 joints** == baseline; no neutral_bone on
the main skin; **embedded images 1 → 18**, skin bindings per the §3
table.

Baseline-parity lines (NOT new defects — byte-identical findings on the
fix-pass GLBs, re-verified side by side in this pass): the verify
script's hard FAIL lines for these two girls are exactly the documented
source-faithful items the study put outside sanitize scope — wet-eye
transmission (`EyeMoisture`/`Cornea`/`Tear`), DAZ specular factors
(Sk1p skin 1.49, Teeth 1.87; Valentina Fingernails 2.0, Mouth/Teeth
1.4), and for Sk1p the Hair_Rig root joint literally named
`neutral_bone` (the hair armature's own root, present in the original
bring-up GLB and the fix-pass GLB alike). Everything else passes.

## 5. Replacement + in-engine re-capture

New GLBs replaced the fix-pass exports in `xxxsl-game/exports/` and the
project models in `siren_league_game/models/`:

| Girl | GLB SHA-256 | Bytes |
|---|---|---|
| lucia_sk1p | `8bf4b39bd6648eea78a7d63748358a575ca76dacba7dbbab1539f7bf941701cd` | 58,978,384 |
| valentina | `42e35532831872c1c4c62d44e117bfab557c3c3b19990564ebb9c74aefee0016` | 300,838,384 |

Backups: the first pass's pre-fix backups are untouched in
`defect-study/fix/pre-fix-backup/`; this pass additionally snapshotted
the fix-pass GLBs it replaced (plus the Dirt-attempt Valentina and the
old battle screenshots) under `texture-rerun/pre-rerun-backup/`.

Godot 4.7.2 headless import rc=0 (one import run was interrupted by a
runtime restart mid-Valentina; the incremental re-run completed it —
final `.scn` regenerated and verified by the captures below). Showcase
re-captured with the bring-up harness (`shoot_showcase.gd`, Xvfb +
Compatibility): `siren_league_game/showcase_shots/{lucia_sk1p,
valentina}.png` — **both girls textured in-engine** (skin, face, hair;
Valentina's groom-card ponytail mass present).

New side-by-sides (source D0 Eevee vs new in-engine):
`texture-rerun/sidebyside-lucia-sk1p.png`,
`texture-rerun/sidebyside-valentina.png`.

## 6. Battle appearance — Lucia

Confirmed in code: `league/team_battle/team_battle.gd` carries
`LUCIA_BODY_PATH := "res://models/lucia_sk1p.glb"` — the file replaced in
§5 is the file the battle loads. A fresh AI-vs-AI demo capture
(`tests/team_battle_capture.tscn`, seed 20261203) was run after the
replacement: `texture-rerun/battle-lucia-textured-midmatch.png` (also at
`siren_league_game/screenshots/team_battle_rep.png`) shows rep 5 of 8
mid-run — the Lucia-bodied runner ("Summer Brooks") is **textured**
(skin, dark ponytail) where the pre-texture build showed the same body
white.

## 7. Status

FIX_REPORT §7's last open item is **closed**: all five intake girls now
have D0 exports with real embedded textures, verified in the showcase
and, for Lucia, in an actual battle scene. Remaining known items are the
pre-existing ones from the bring-up/fix passes (GLB size optimization
pass still owed — Valentina is now 301 MB with textures; the §3 minor
deviations above).
