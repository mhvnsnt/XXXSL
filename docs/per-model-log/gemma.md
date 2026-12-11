# Gemma (Monster Hunter Wilds) — per-model log

## Status: SOURCES IN HAND, NO GLB — v3 export blocked on RAM, /var/gemma-work/ wiped (Dec 9–10, 2026)
- **No GLB exists anywhere right now. Not in the game, not staged for the repo.**
- The verified v2 GLB (`gemma.glb`, 181,579,052 B, 896/896 morphs) lived only at `/var/gemma-work/` — that directory was wiped a second time (~02:37 UTC Dec 9) and **does not exist at all as of Dec 10 ~04:30 UTC** (checked: `ls: cannot access '/var/gemma-work/'`). This is the third loss of that directory (first wipe Dec 8 ~20:20 UTC). `/var` is ephemeral — never trust it as the only copy again.
- What survives, in `~/workspace/xxxsl-work/refetch/patreon-gemma/`: the source RAR (SHA-verified), all scripts, both verified reports (`WIREUP_REPORT.md`, `INVENTORY.md`), and `baked-backup/` (13 files: baked eye/hair maps + 2K skin). A re-export is a re-extract + fix_pass2 + quiet-window export, not a re-bake.
- **Next step:** run `export_pass.py` on the re-made export copy in a quiet window (available RAM ≥ 4,500 MB, no other Blender running — use `robust-stack/scripts/guard.sh`; waits must use ≤35-min horizons, backgrounded execs get reaped around ~48 min), verify the GLB (896/896 morphs, 25 meshes, 263 joints, eye + hair materials with textures), render bare + clothed + face MP4, then the bare-default verdict.

## Source (verified)
- **Post:** "Gemma v1.0" by **Akuma4120** (Akuma 悪魔), Patreon free post Dec 30, 2024 — https://www.patreon.com/Akuma4120/posts/gemma-v1-0-118927626 — free, no payment, no sign-in needed (public post).
- **Licence: no licence text was retrieved from the post; do not assume a CC licence.** Model used as-is. The post describes the textures as original game textures.
- **Archive:** `Gemma_v1.0.rar`, 372,716,687 B, SHA-256 `989f252f0ac87b86b0a604d603a6b1b92843997099cdc2631e3a2388892e3c93` (RAR v5, verified; local copy in `~/workspace/xxxsl-work/refetch/patreon-gemma/`).
- **Blend inside the rar (only file):** `Gemma v1.0.blend`, 956,971,954 B, SHA-256 `01f6dfba91a3d5082ed7b5c2a594ac8d5183a24b75c0b1e8e63385aa50ba8a72` (re-verified after the second wipe).
- Built on Blender 4.2. Genesis 9 (G9), MHX Rig, original game textures.

## Shape keys / rig / contents (inspected from the file, counted in Blender)
- **Total shape keys, all meshes: 896, 0 muted.** Total verts (inspected meshes): 202,850.
- **Armature "Genesis 9": 695 bones** (263 deform joints in the exported GLB). Second armature "ch01_505_0000 Armature.002" (stays in the source only).
- **Body "Genesis 9 Mesh":** 34,750 verts, **713 shape keys**, 0 muted, material "Gemma UDIMs", modifiers ARMATURE + SUBSURF (8 meshes carry SUBSURF), 158 vertex groups.
- **Face:** Eyes 2,120v 0 keys; Eyelashes 2,028v 54 keys; Mouth 5,079v 1 key; Tear 280v 54 keys; Eyebrows Card Style 06 6,944v 70 keys. Blink keys exist: `facs_bs_EyeBlinkLeft/Right`. No breath key. Jaw/smile FACS keys exist.
- **Outfit:** Jacket 16,363v 1 key; Inner 2,185v 1 key; Corset 5,229v 0 keys; Pants 7,870v 2 keys; Boots 3,302v; Belts 5,886v; Harness 2,937v; Neck Goggle 4,707v; Head Goggle 4,710v (hidden as shipped); Necklace 517v; ch04 arm piece 6,256v.
- **Hair (8 meshes, all 0 keys):** Group_5 (6,812v), Group_4_Sub_1 pony braid (16,574v), Group_4_Sub_0 (3,289v), Group_3_Sub_2 acce (1,008v), Group_3_Sub_1 pony braid (34,263v), Group_2_Sub_0 acce (520v), Group_1_Sub_0 (14,917v). White/silver — the file's own albedo measures mean RGB ~191,190,186.
- **Props (separate GLB when exported):** Hammer 468v, Book 1,116v, Teddy 3,881v, Tools 3,141v.
- **Not in the game GLB (source .blend only):** the two strand-hair variants "Golden Growler G9 Pro - G Style 03" (7,485v) and "GP Style 03" (3,030v) — hidden as shipped, alternate hair styles; a hair-variant GLB can be made if Jay wants them. The second rig stays in the source only.
- **Materials: 21. Images: 60 (packed)** — Gemma_D/R/NM/B/SSS UDIM 1001, G9GP maps, G9/G8 eyes, ch04/ch01 Monster Hunter original textures, Tattoo_1001, SkinMicro, WaterDroplets, Tree-009, etc. Node groups: 34 (DAZ/Diffeomorphic-style: Rigid Cycles Skin, Tekken Hair Shader, UDIM Mix, etc.).
- **Actions (2), both poses only** — "Genesis 9Action" frames 2–3, 384 fcurves; "ch01_505_0000 ArmatureAction" frame 4–4, 15 fcurves. **No idle/walk animation in the file.**
- ~100 GZM_* face-control widget objects. Driver warnings on load reference missing `GP_Tentacle_*` and `GP_Clitzilla_*` key_blocks (invalid drivers, harmless).
- **Collections (10):** Props, Lights2, Lights1, Hidden, Hair, Gemmamats, "Gemma v1.0", Clothes2, Clothes1, Cam.

## Export history

### v1 (Dec 8, 2026 — DEFECTIVE, files lost)
- `gemma.glb` 146,698,264 B; `gemma-props.glb` 29,315,864 B. Verified at the time: 13 meshes, 896/896 morphs, 263 skin joints, 0 zero-weight verts.
- Defects on render: NO hair (8 hair meshes missing — exporter only keeps a mesh when its armature modifier points at an exported armature; hair was skinned to the unexported ch01 rig); skin renders BLACK (body material "Gemma UDIMs" has no Principled BSDF; UDIM tile filepaths point at a folder never in the rar); Belts/Harness/Neck Goggle/Head Goggle missing (bone-parented, no working skin). Eyes rendered white.
- Deviation: `export_morph_normal=False` — `True` OOM-killed this VM twice.
- Files lost in the Dec 8 ~20:20 UTC `/var` wipe.

### v2 (Dec 8, 2026 — FINAL, verified — GLB now LOST in the second /var wipe)
- `gemma.glb` **181,579,052 B**; `gemma-props.glb` 29,316,012 B.
- Verified (pygltflib): **25 meshes, 289 nodes, 1 skin, 33 images, 21 materials, 0 animations; 896 unique morphs (896/896 source keys); 263 skin joints.** Props GLB: 4 meshes, 0 morphs, no skin.
- Fixes (export copy only, original `.blend` untouched): 12 pieces re-rigged to the main Genesis 9 rig (8 hair → head, Belts/Harness → pelvis, Neck Goggle → neck, Head Goggle → head); body material replaced with clean Principled using 2K-downscaled UDIM diffuse + roughness (4K UDIM × 5 tiles OOMs this VM), tattoo pre-composited per tile (only tile 1004 has real tattoo art; 1001–1003 are opaque black placeholders, so those use plain diffuse); hair materials replaced with Principled using the file's own `ch01_505_0000_alba.tga`. Normal map dropped (NM UDIM has 4 tiles vs diffuse 5 — exporter segfaults on the 5th material's normal texture). `export_morph_normal=False` deviation kept.
- **Default-look proof (watched):** `renders/gemma-default-front.png`, `renders/gemma-default-34.png` (Cycles, bright, plain background), `renders/gemma-idle.mp4` (2 s, 640×360 H.264 — blink on her own `facs_bs_EyeBlinkLeft/Right` keys + breathing + ~5° head turn; frames 1/16/24/39 checked individually). Render files were in `/var/gemma-work/renders/` — **lost in the wipe**; the proof was watched before delivery but the files are gone.
- **Attires rendered (v2, files lost with /var):** full kit (Head Goggle ON — could suit HellHounds / Cutters); light kit (Jacket OFF, Head Goggle OFF — tattoo visible on her left arm; could suit Florida Fighters / Beach Queens). Both are visibility combinations of her own real pieces only. **Gemma has no team assignment — signings are Jay's pick.**
- Landing plan (never executed): `gemma.glb` → split into 20 MiB pieces + manifest in `binaries-pieces/gemma-glb/`; `gemma-props.glb` → direct commit as `builds/siren_league_game/models/gemma_props.glb` (29 MB). Blocked on ~420 MB home headroom (100–256 MB available at the time) + a fresh confirmation on the landing-clone execution-risk flag.

### v3 — eyes + hair fix (Dec 8–9, 2026 — staged, NEVER EXPORTED)
- **Jay's correction (~18:55 CST Dec 8):** v2 renders showed eyes dark with no irises, hair flat white and untextured — broken, don't show that. Fix from the source, then prove the bare default.
- **Diagnosis (measured from source):** Eyes — 'Eye Left' is 3 Principled BSDFs mixed by a Mix Shader fed by DAZ LIE groups + "Iris Gradient" group; the exporter cannot follow it, so it wrote no base colour. Source eye maps (packed): `Genesis9_Eyes_Iris_09.png` (4096×2048, two brown/hazel iris discs), `Genesis9_Eyes_Sclera_01.jpg` (4096×4096, white veined eyeballs), `G9_Eyes_SLW.jpg` (mostly BLACK — NOT an eye colour map, never use as base colour). Hair — Tekken Hair Shader group network, no Principled BSDF; v2 used alba alone with no alpha (alba near-flat light grey, only 4.1% fully opaque pixels — thin strands, most of the card transparent).
- **Fix (export copy only):** DIFFUSE-COLOR bakes — eye map `gemma-eye-baked.png` (2048×2048, 1,798,079 B — two complete eyeballs, white veined sclera, hazel/brown irises, black pupils, viewed); hair maps `gemma-hair-baked.png` (210,836 B) + `gemma-hair-braid-baked.png` (646,505 B — re-baked after the first braid bake missed Group_3_Sub_1, whose material is `hair_pony_braid.001` not `.002`), warm wavy strands, viewed; alba's alpha attached as the strand mask (mean 0.169). `fix_pass2.py` wired them into Principled materials (eye both slots — moisture Glass layer dropped, eye emission dropped; hair per-mesh, blend CLIP, alpha_threshold 0.5) + 2K UDIM skin + same 12-piece re-rig; unmuted all shape keys (0 were muted); export copy `Gemma v1.0 EXPORT.blend` (969,763,926 B). Peak RSS 1,727.5 MB.
- **Baked maps + 2K skin backed up** in `patreon-gemma/baked-backup/` (13 files) — a third wipe costs only a re-extract + fix_pass2, not a re-bake.
- **Export BLOCKED on RAM:** plain LANE3 export (`export_pass.py`, `export_morph_normal=True` — NEVER flipped to False, per the Exporter Rule) OOM-killed TWICE at the body mesh `Genesis9-1` (713 shape keys, morph normals) while the showcase lane rendered concurrently. A 35-min watchdog (02:50–03:25 UTC Dec 9) never saw available RAM ≥ 4,500 MB with no render running. The first watchdog run (90-min deadline) was SIGTERM'd at ~48 min by the runtime.
- **Bare-default verdict: NOT YET KNOWN** — the fix is staged in the export copy and the baked maps are verified by eye, but the verdict needs the exported GLB + renders watched against the completeness checklist (eyes with irises + textured hair + every source piece verified in the render).

## What's fixed vs what's missing
- **Fixed (staged, in scripts + baked maps):** hair/eyes/skin material fixes, 12-piece re-rig, tattoo compositing, braid re-bake. All reproducible from `patreon-gemma/` scripts + `baked-backup/`.
- **Missing / owed:** the v3 GLB itself (RAM gate); GLB read-back verification (896/896 morphs); renders + bare-default verdict; repo landing (~420 MB headroom + execution-risk flag confirmation); a repo part fitted to Gemma (Vinish boot/part or Bannon chain — none fitted yet); team assignment (Jay's pick); hair swing (braid/ponytail rigid to head); body normal map (dropped, 4 NM tiles vs 5 diffuse — restore only if a 5th NM tile is ever made).
- **Incidents:** `/var/gemma-work/` wiped Dec 8 ~20:20 UTC and again ~02:37 UTC Dec 9 (who deleted it is not established); Blender 4.5.7 deleted by another lane during this job — all exports/renders ran under Blender 5.2.0; EEVEE cannot render on this VM (EGL_BAD_MATCH); full-`.blend` Cycles render OOMs — renders are Cycles from the exported GLB (peak ~3.0 GB).

## Repo status
- **Nothing in the repo.** No GLB, no pieces, no manifest. Landing blocked on disk headroom + execution-risk flag confirmation (see v2 above).
- Full verified records: `~/workspace/xxxsl-work/refetch/patreon-gemma/WIREUP_REPORT.md` and `INVENTORY.md` in this folder's parent (same directory as the source RAR).
