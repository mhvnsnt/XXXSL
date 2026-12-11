# Karlach — re-export log

- **Status:** SOURCE IN HAND — inspection queued. Fetch DONE 2026-12-09 ~13:20 CST (fetch agent e08642c7, Lane B/C, no sign-in/payment). No export until inspection names the Minthara objects to delete.
- **Audit verdict (2026-12-09):** FAIL as-shipped — only 4/55 textured; arms/legs/eyes flat; **Minthara's armor mixed into the file** (21 attire groups). Bare base OK, rig OK (19 + 180 joints in GLB). Shipped GLB `karlach.glb`, 501,533,384 B (biggest file), 33 meshes, 22,708 morph targets raw / **6,687 comparable (6687)** / 821 unique names, 1 image (verify_glb.py counter — corrected 2026-12-10, GLB-19 lane: the 22,708 is the per-primitive sum; the comparable total is 6,687, the unique-name count is 821 vs source 822, missing `Basic`).
- **GLB documentation (2026-12-10, GLB-19 lane — read from the file, pure Python):** 501,533,384 B, SHA-256 `5e4d86899015bbd8776d4a6ea747cf55060cd30ae5511e5311f3c5dbdfcbabbd` (matches EXPORT-REPORT 2026-12-08, so source counts there are "from record (SHA matched)"). Meshes 33: body `geometry-2` 821 morphs; Karlach outfit meshes (Barbarian Top 411, Pants 311, Camp Top 256/Pants 311, Bra 267, Panties 228, Underwear Top 271/Bottom 229, Vest 421, Boots 112, Gloves 69, Barbarian Arms 89/Boots 111/Gloves 70, Camp Sandals 82, Metal Parts 210, Scalp 121); **Minthara meshes present: `Minthara Armor` 544, `Minthara Alt Vest` 378, `Minthara Alt Pants` 316, `Minthara Pants` 310, `Minthara Boots` 106, `Minthara Shoes` 82, `Minthara Bracers` 74, `Minthara Left/Right Shoulder-3`** + Minthara-named materials. Materials 55, **4/55 with a baseColor texture**; **1 image: a 1×1 px 177-byte placeholder named `Image`.** Skins 2 (`Karlach` 180 + `Karlach Hair` 19 = 199 distinct joints). Animations 0. Bare base: YES geometrically — body mesh + materials `GENS---torso_Vag`, `GENS---torso.anus` (flat) + nodes `Genitals`, `Anus`; skin untextured in this GLB. Hair mesh `Karlach Hair` + `Karlarch Scalp` + horns, hair shaders flat; eyes `Irises-3`/`Sclera-3`/`Pupils-3` flat; eyelashes textured (1 of the 4 textured materials). Greataxe prop `Karlach Greataxe-1` present.

## Source

- **Archive:** `Karlach_model.rar`, 921,167,247 B, KenjjooNSFW, original name `Karlach_G8F_V5.4b_New_Wetness_wTextures(NEWEST).rar` (SmutBase Batch D manifest)
- **Blend inside:** `karlach.blend`, 184,286,030 B
- **SHA-256 (expected, blend):** `6f8bdc0851c3c5ff77bab5579b65725680bf022e448daf56bdfe18631fa395b7` (per `first21/karlach/MANIFEST.json`, 10 parts)
- **Status on disk:** IN HAND since 2026-12-09 ~13:20 CST. Fetched by subagent e08642c7 via SmutBase Lane B/C (Anubis PoW, mirror → signed CDN, no sign-in, no payment). Project: https://smutba.se/project/31e26928-ca0a-4eb7-a671-a0cccf125171/ ("BG3 - Karlach", KenjjooNSFW). Downloaded 18:43–19:13 UTC at ~493 KB/s. Full report: `refetch/reexport/work/FETCH-LUCIA-KARLACH-REPORT.md`. Wrong-project trap avoided: project 37081 is a different Karlach (ver 1.2, .7z) — not used.
- **Staged:** `refetch/reexport/work/Karlach_model.rar` (921,167,247 B, SHA `7739adbc87aa7e7a2a0998cc69dea7610e2c1aaec95a3f01247c111f4871cc06` — re-verified by this lane, MATCH), `refetch/reexport/work/karlach.blend` (184,286,030 B, SHA `6f8bdc0851c3c5ff77bab5579b65725680bf022e448daf56bdfe18631fa395b7` — re-verified by this lane, MATCH), `refetch/reexport/work/karlach-extracted/` (original blend name `Karlach G8F V4 FINAL - Updated Skin.blend` + `textures/` — 210 files, 799,765,673 B). RAR extracted with system libarchive.so.13 via a venv at `work/.venv-unrar/` (no unrar/7z binary on this VM; rarlab.com policy-blocked). RAR kept until export verified.
- **Source counts (previous lane, from the blend when it existed):** 6,715 shape keys, 496 bones, 222 images, 61 meshes. Exported GLB: 33 meshes, 199 joints, 22,708 morphs raw / 6,687 comparable (corrected 2026-12-10, GLB-19 lane), 1 image.

## Why the shipped file is broken (root cause)

- Only 1 image survived into the GLB despite 222 image datablocks in the source — the texture files were not resolved at export time (same class of failure as Lucia: image datablocks with no pixel data on disk).
- Minthara's armor was merged into the same file (21 attire groups) — a source-cleanup failure, not an exporter failure.

## What was fixed (source-side)

- Nothing yet — nothing to fix until the source is in hand. Fix will be: extract the RAR, open the blend, **delete Minthara's objects in an export copy** (Karlach-only), verify/relink the full textures in that copy, then LANE3 export. The source blend itself is never modified.

## Export

- **Exporter:** Blender's own glTF 2.0 exporter (Khronos glTF-Blender-IO, ships inside Blender 5.2.0 LTS), LANE3 procedure — `refetch/reexport/lane3_export.py` (open the export copy as-is, unmute every key, unhide everything, select all meshes + armatures, `export_morph=True`, `export_morph_normal=True`, `export_skins=True`, `export_def_bones=True`, `export_apply=False`)
- **Settings:** hard-coded in the driver. No flag exists to turn morphs or morph normals off.
- **Queue jobs:** `reexport-karlach-inspect` (queued; runs under guard.sh, RAM ≥ 4,500 MB). The inspection dumps every object/material/image and flags Minthara-suspect names. AFTER it, a prep step deletes exactly those objects in an export copy, and only then does the export job get enqueued.
- **Target output:** `refetch/reexport/glb/karlach.glb` + counts at `refetch/reexport/logs/karlach_counts.json`
- **Status:** SOURCE IN HAND, inspection queued. RAM gate still the blocker (available RAM 2,206 MB at last check, needs ≥ 4,500 MB).

## Verification (to fill after export)

- [ ] Blend SHA matches `6f8bdc08…`; RAR kept at `refetch/reexport/work/Karlach_model.rar` until export verified
- [ ] Export copy has Minthara's objects deleted — GLB contains Karlach only (attire groups checked)
- [ ] GLB read back with `export-lane/verify_glb.py`: per-mesh morph targets == source shape keys per mesh; joints == source bones; textured materials present and countable (target: all skin/arm/leg/eye materials textured, not 4/55)
- [ ] Bright textured full-body front + 3/4 stills rendered (Blender 5.2.0, Workbench, light grey background) and LOOKED at — flat grey / flat arms-legs-eyes = FAILED, not fixed
- [ ] Bare-base verdict with evidence

## Kaggle queue status (2026-12-09 ~16:30 CST)

- **Status:** QUEUED FOR KAGGLE — Job 4 (inspect, read-only). Sources uploading to Muse
  links now (upload_reexport.py, 4 waves; manifest
  `refetch/reexport/reexport-manifest.json` when done).
- **Notebook:** `refetch/reexport/kaggle_reexport_queue.ipynb` (built by
  `build_kaggle_reexport.py` after the upload finishes; 15 cells, tested).
- **Brief:** `refetch/reexport/KAGGLE-REEXPORT-BRIEF.md`.
- **After inspect:** delete Minthara's objects in an export copy, then export via
  `lane3_export.py` (second Kaggle pass). Expected morphs == 6,715.
