# Lucia (sk1p) — re-export log

- **Status:** SOURCE IN HAND — inspection queued. Fetch DONE 2026-12-09 ~13:20 CST (fetch agent e08642c7, Lane B/C, no sign-in/payment). No export until inspection names the empty skin image datablocks to relink.
- **Status update (2026-12-09 ~22:00 CST, skin-fix lane):** PARKED on the RAM gate — guard.sh failed every poll across a full 30-min watcher horizon (available RAM 323–1,636 MB, never near 4,500). Diagnosis: total RSS of ALL visible processes is only ~0.6–1.9 GB; /tmp 296K, /dev/shm empty — the missing ~5 GB is held OUTSIDE this PID namespace (same as the showcase lane's note); nothing killable, nothing freeable from here. Sources re-verified this lane (blend SHA 9d282418… MATCH, 48 textures present). Scripts ready: `reexport/lucia_gate_watch.sh`, `reexport/lucia_inspect.py`, `reexport/lucia_relink.py` (new — relinks empty image datablocks by filename stem to the 48 textures in an export copy, saves it), `reexport/lucia_render.py` (new — front + 3/4, 1280×720, Workbench/STUDIO, transparent film for ffmpeg light-grey composite). Resume: re-run `lucia_gate_watch.sh` (it runs the inspect when the gate passes), then relink → render → LANE3 export as `lucia_sk1p.glb`. Kaggle queue still holds Lucia as Job 5 (inspect) as the alternate path.
- **Audit verdict (2026-12-09):** FAIL as-shipped — skin has NO textures (only hair/bra/panties textured). Shipped GLB `lucia_sk1p.glb`, 34,403,216 B, 11 meshes, 2,172 morph targets raw / **389 comparable** / 119 unique names, 1 image (verify_glb.py counter — corrected 2026-12-10, GLB-19 lane: the 2,172 is the per-primitive sum; the comparable total is 389, the unique-name count is 119 vs source 120, missing `Basic`).
- **GLB documentation (2026-12-10, GLB-19 lane — read from the file, pure Python):** 34,403,216 B, SHA-256 `c62f0557ab97fa4aa3b85ab3b5df2b42752d3d1bee2084a2fef65b7f9d5c23fb` (matches EXPORT-REPORT 2026-12-08, so source counts there are "from record (SHA matched)"). Meshes 11: body `geometry-2` 119 morphs, `CP_Lousia Underpants` 83, `CP_Lousia Cloth 01` 87, `CP_Lousia Cloth 02` 30, `CP_Lousia Bar` 30, `CP_Lousia Bandana-3` 29, shoes 5, earrings 6; hair mesh `CP_Lousia Hair` (0 morphs), eyelashes mesh. Materials 29, **5/29 with a baseColor texture** (hair `27_Hair02` / `7_HairBase`, eyelashes `7_Eyelashes_1_0_0.001-1`, +2); skin materials (`Torso-3`, `Face-3`, `Legs-3`, `Arms-3`, `Genitalia-1`, `Anus-2`, `Irises-3`) all flat. **1 image: a 1×1 px 177-byte placeholder named `Image`.** Skins 2 (`Lucia` 171 + `Hair_Rig` 9 = 180 distinct joints). Animations 0. Bare base: YES geometrically — body mesh + nodes `Genitals`, `Anus`, `Vagina_open`, `Anus_open`; skin untextured in this GLB. Hair mesh present, textured; eyes: `Irises-3` flat, `Lashes` mesh present.

## Source

- **Blend:** `lucia-sk1p.blend`, 99,954,794 B
- **SHA-256 (expected):** `9d282418678ab366f24ce6dc1d70173a29b0e288bf3241d76c8f04c61735645f` (per `first21/lucia-sk1p/manifest.json`, 5 pieces)
- **Status on disk:** IN HAND since 2026-12-09 ~13:20 CST. Fetched by subagent e08642c7 via SmutBase Lane B/C (Anubis PoW, mirror → signed CDN, no sign-in, no payment). Project: https://smutba.se/project/ef0edaac-3b6d-4ab8-b1ee-bb2da981b493/ ("Lucia - GTA 6", sk1p; found via site search `/?query=` — `/search?query=` now 404s). Full report: `refetch/reexport/work/FETCH-LUCIA-KARLACH-REPORT.md`. Wrong-project trap avoided: a second "Lucia - GTA 6" project (e77dec41) does not contain the target SHA — not used.
- **Staged:** `refetch/reexport/work/lucia-sk1p.blend` (99,954,794 B, SHA `9d282418678ab366f24ce6dc1d70173a29b0e288bf3241d76c8f04c61735645f` — re-verified by this lane, MATCH), `refetch/reexport/work/lucia-textures/textures/` (48 files, 99 MB, extracted from `Lucia-textures.zip` — 53,460,092 B, SHA `54a696a8061b4b5746930706706f73248bf16712ba9a6b35ad99e24b18694400`, MATCH; the zip itself was not retained after extraction, the extracted textures are the staged form). The fetch gets the whole pack (blend + textures folder), as required.
- **Source counts (previous lane, from the blend when it existed):** 397 shape keys, 337 bones, 50 images, 38 meshes. Exported GLB: 11 meshes, 180 joints, 2,172 morphs raw / 389 comparable (corrected 2026-12-10, GLB-19 lane), 1 image.

## Why the shipped file has no skin textures (root cause, from the export log)

The export log shows the skin texture images **"has no size and cannot be exported"** — `G8FBaseTorsoMapS_1002`, `Face-G`, `G8FBaseLegsMapS_1003`, `G8FBaseArmsMapS_1004`, `G8_1FEyelashesOAO` — image datablocks with no pixel data, "IMAGES_UNPACKED 0". The texture FILES were not alongside the blend at export time. So even with the blend, the skin texture files are missing too. **The fetch must get the whole source pack (blend + textures folder), not just the .blend.**

## What was fixed (source-side)

- Nothing yet — nothing to fix until the source is in hand. Fix will be: relink the skin images in an export copy of the blend, then LANE3 export.

## Export

- **Exporter:** Blender's own glTF 2.0 exporter (Khronos glTF-Blender-IO, ships inside Blender 5.2.0 LTS), LANE3 procedure — `refetch/reexport/lane3_export.py` (open the blend as-is, unmute every key, unhide everything, select all meshes + armatures, `export_morph=True`, `export_morph_normal=True`, `export_skins=True`, `export_def_bones=True`, `export_apply=False`)
- **Settings:** hard-coded in the driver. No flag exists to turn morphs or morph normals off.
- **Queue jobs:** `reexport-lucia-inspect` (queued; runs under guard.sh, RAM ≥ 4,500 MB). The inspection dumps every object/material/image and flags the empty skin datablocks. AFTER it, a prep step relinks those datablocks to the files in `lucia-textures/textures/` in an export copy, and only then does the export job get enqueued.
- **Target output:** `refetch/reexport/glb/lucia-sk1p.glb` + counts at `refetch/reexport/logs/lucia-sk1p_counts.json`
- **Status:** SOURCE IN HAND, inspection queued. RAM gate still the blocker (available RAM 2,206 MB at last check, needs ≥ 4,500 MB).

## Verification (to fill after export)

- [ ] Blend SHA matches `9d282418…`; texture folder present with the skin maps
- [ ] GLB read back with `export-lane/verify_glb.py`: per-mesh morph targets == source shape keys per mesh; joints == source bones; skin materials textured and countable
- [ ] Bright textured full-body front + 3/4 stills rendered (Blender 5.2.0, Workbench, light grey background) and LOOKED at — flat grey / no skin textures = FAILED, not fixed
- [ ] Bare-base verdict with evidence

## Note

`lucia_hobossy.glb` is sk1p's Lucia mislabeled — NEVER land under Hobossy's name. The real Hobossy Lucia is Patreon tier 2 (Jay's paid call, separate).

## Kaggle queue status (2026-12-09 ~16:30 CST)

- **Status:** QUEUED FOR KAGGLE — Job 5 (inspect, read-only). Sources uploading to Muse
  links now (upload_reexport.py, 4 waves; manifest
  `refetch/reexport/reexport-manifest.json` when done).
- **Notebook:** `refetch/reexport/kaggle_reexport_queue.ipynb` (built by
  `build_kaggle_reexport.py` after the upload finishes; 15 cells, tested).
- **Brief:** `refetch/reexport/KAGGLE-REEXPORT-BRIEF.md`.
- **After inspect:** relink skin images from `lucia-textures/` in an export copy, then
  export via `lane3_export.py` (second Kaggle pass). Expected morphs == 397.
