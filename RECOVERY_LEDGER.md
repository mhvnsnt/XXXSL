# RECOVERY LEDGER — XXXSL lost sources (132 .glb set) — recovery run 2026-12-06/07

Recovered files live in `~/workspace/xxxsl-recovery/sources/<folder>/`. Every file below was
byte-verified: size recorded and first 4 bytes checked as the glTF binary magic (`glTF`),
plus a JSON-chunk inspection (skins / animations / meshes / morph targets / approx. triangles).

## Headline counts

- **112 .glb files on disk** in the recovery folder, all magic-verified.
- Against the builder's lost set (36 in Ledger §A + 97 claimed in §B = 133, vs the docs' own
  headline of 132 — the builder's docs disagree with themselves by one):
  - **§A: 36 / 36 items recovered.**
  - **§B: 70 item-files recovered**, plus the KayKit source characters for the 9 split pieces,
    plus 2 probable Bannon bodies from box-storage.
  - **Item-level total: ~117 of ~132 accounted for.** Still missing: Megami-default ×5,
    Vinish athletes ×4 (of 5), 3DAssets towel ×1, Bannon extra bodies ×4 (of 6).
- **Universal FULL_PACKAGE finding: morph targets = 0 in every single recovered .glb.**
  No recovered file carries shape keys/morphs. Per MORPH_STANDARD ("shape keys, morphs, rigs
  are PULLED from the models' own source files") and FULL_PACKAGE_RULE, the morph/dial layer
  is recorded as **MISSING for all items** — it lived in the .blend/source packages, which are
  not part of this .glb set. Not silently skipped: it is the single biggest open gap in this set.

## Criteria gate used for every verdict (repo rules, read live from mhvnsnt/XXXSL main)

- **MORPH_STANDARD.md** — full per-part dial set on every model, face-swappable, nude capability required.
- **SORTING_RULE.md** — league player only if she can go nude / bikini / clothing-swapped; stock fixed = fans/crowd/NPC/clothed team.
- **PERFECT_BASE_RULE.md** — must match source exactly: no glitched hair, missing textures, wrong parts.
- **FULL_PACKAGE_RULE.md** — not done until EVERY companion file is on disk (textures, physics, shape keys/morphs, rig, outfits, hair, poses, materials); missing items recorded as MISSING.
- **User's Sketchfab bar** — rigged, high quality, nude-capable with all default capabilities or better; no statues, no unrigged, no low quality.
- Verdicts: **PASS** = meets the gate for its role · **FLOOR** = acceptable minimum, named work still owed · **REJECT** = fails the gate for league use (SORTING_RULE fallback role noted where one exists).
  Bodies are judged as league models. Parts are judged as parts (swappable, rigged/socketable, quality); the morph-dial requirement applies to bodies, not to a helmet.

## 1. User storage repos — what was checked

### mhvnsnt/clouddog-storage
- Git tree (main): only 4 files — `AGENTS.md`, `HANDOFF.md`, `README.md`, `WORKING-METHOD.md`. No binaries in the tree.
- HANDOFF.md: bulk lives in Releases named `clouddog-YYYYMMDD` / `disk-offload-*`. The three releases it names
  (`disk-offload-20261119-loose-root-mp4s`, `disk-offload-20261119-your-files-additions`,
  `disk-offload-20261120-quezada-shugorei-douga`) are MP4/project offloads from Nov 2026.
- `list_releases` (100 releases, Oct–Nov 2026): no release is named for XXXSL, Vinish, Quaternius or any §A/§B source;
  all predate the Dec 6 builder run. Caveat: the connector's list_releases strips the assets array, so asset-level
  contents of all 100 were not enumerated — but nothing in names, HANDOFF or dates suggests XXXSL content.
- **Verdict: no §A/§B .glb found in clouddog-storage.**

### mhvnsnt/box-storage
- Git tree `ashlane/` is a DIFFERENT project's folder (Tripo3D BANNON / MAIME character .glbs + ~90 FBX animation clips,
  playtest MP4s) — it is NOT the XXXSL "AshLane set" of hair/gloves/footwear/masks/hoods/wristbands.
- BUT two files in `ashlane/drive-models/Models tripo3d/` match the ledger §B "Bannon extra whole bodies" names:
  `onyxcorsetandvamppaint.glb` and `onyxcholafacepaintans spiked bodysuit.glb` — downloaded, see §6 below (probable match, name-level only).
- Releases (75): incl. `box-2026-10-14-folder-ashlane` (one 480,972,800 B tar part, Oct 2026, pre-dates the Dec run, not downloaded)
  and `vf5-model-library-v1` (a different game's library, out of scope). No XXXSL-source release found.

### mhvnsnt/XXXSL itself (the surprise)
- The repo tree at `in-game-assets/sources/` already contains **69 of the lost .glb files** (22,205,292 B) in 20 folders,
  each with its SOURCES.md. They were recovered from there via the GitHub connector (base64 blob for files ≤1 MB;
  raw download URL for the 4 files >1 MB). Sizes match the repo listing byte-for-byte.
## 2. FOUND IN USER STORAGE — mhvnsnt/XXXSL repo tree (`in-game-assets/sources/`)

### AshLane set — 35/35 (hair 4, gloves 8, footwear 8, masks 7, hoods 2, wristbands 6)

| File | Bytes | Magic | Inspection | Verdict | Reason |
|---|---|---|---|---|---|
| `ashlane-footwear/sneaker_high_L.glb` | 53,636 | ✓ | skins=1, anims=0, meshes=1, morphs=0, tris≈1,762 | **PASS** | Skinned (1 skin per file), separate L/R files, purpose-built swappable parts — exactly what the slot system needs. Morphs n/a for parts. Textures embedded in each .glb. |
| `ashlane-footwear/sneaker_high_R.glb` | 53,604 | ✓ | skins=1, anims=0, meshes=1, morphs=0, tris≈1,762 | **PASS** | Skinned (1 skin per file), separate L/R files, purpose-built swappable parts — exactly what the slot system needs. Morphs n/a for parts. Textures embedded in each .glb. |
| `ashlane-footwear/sneaker_low_L.glb` | 50,612 | ✓ | skins=1, anims=0, meshes=1, morphs=0, tris≈1,654 | **PASS** | Skinned (1 skin per file), separate L/R files, purpose-built swappable parts — exactly what the slot system needs. Morphs n/a for parts. Textures embedded in each .glb. |
| `ashlane-footwear/sneaker_low_R.glb` | 50,580 | ✓ | skins=1, anims=0, meshes=1, morphs=0, tris≈1,654 | **PASS** | Skinned (1 skin per file), separate L/R files, purpose-built swappable parts — exactly what the slot system needs. Morphs n/a for parts. Textures embedded in each .glb. |
| `ashlane-footwear/theory_boot_L.glb` | 27,556 | ✓ | skins=1, anims=0, meshes=1, morphs=0, tris≈830 | **PASS** | Skinned (1 skin per file), separate L/R files, purpose-built swappable parts — exactly what the slot system needs. Morphs n/a for parts. Textures embedded in each .glb. |
| `ashlane-footwear/theory_boot_R.glb` | 27,524 | ✓ | skins=1, anims=0, meshes=1, morphs=0, tris≈830 | **PASS** | Skinned (1 skin per file), separate L/R files, purpose-built swappable parts — exactly what the slot system needs. Morphs n/a for parts. Textures embedded in each .glb. |
| `ashlane-footwear/wrestling_boot_L.glb` | 44,044 | ✓ | skins=1, anims=0, meshes=1, morphs=0, tris≈1,438 | **PASS** | Skinned (1 skin per file), separate L/R files, purpose-built swappable parts — exactly what the slot system needs. Morphs n/a for parts. Textures embedded in each .glb. |
| `ashlane-footwear/wrestling_boot_R.glb` | 44,016 | ✓ | skins=1, anims=0, meshes=1, morphs=0, tris≈1,438 | **PASS** | Skinned (1 skin per file), separate L/R files, purpose-built swappable parts — exactly what the slot system needs. Morphs n/a for parts. Textures embedded in each .glb. |
| `ashlane-gloves/boxing_L.glb` | 14,964 | ✓ | skins=1, anims=0, meshes=1, morphs=0, tris≈444 | **PASS** | Skinned (1 skin per file), separate L/R files, purpose-built swappable parts — exactly what the slot system needs. Morphs n/a for parts. Textures embedded in each .glb. |
| `ashlane-gloves/boxing_R.glb` | 14,968 | ✓ | skins=1, anims=0, meshes=1, morphs=0, tris≈444 | **PASS** | Skinned (1 skin per file), separate L/R files, purpose-built swappable parts — exactly what the slot system needs. Morphs n/a for parts. Textures embedded in each .glb. |
| `ashlane-gloves/mma_L.glb` | 24,816 | ✓ | skins=1, anims=0, meshes=1, morphs=0, tris≈770 | **PASS** | Skinned (1 skin per file), separate L/R files, purpose-built swappable parts — exactly what the slot system needs. Morphs n/a for parts. Textures embedded in each .glb. |
| `ashlane-gloves/mma_R.glb` | 24,816 | ✓ | skins=1, anims=0, meshes=1, morphs=0, tris≈770 | **PASS** | Skinned (1 skin per file), separate L/R files, purpose-built swappable parts — exactly what the slot system needs. Morphs n/a for parts. Textures embedded in each .glb. |
| `ashlane-gloves/opera_theory_L.glb` | 40,056 | ✓ | skins=1, anims=0, meshes=1, morphs=0, tris≈1,284 | **PASS** | Skinned (1 skin per file), separate L/R files, purpose-built swappable parts — exactly what the slot system needs. Morphs n/a for parts. Textures embedded in each .glb. |
| `ashlane-gloves/opera_theory_R.glb` | 40,088 | ✓ | skins=1, anims=0, meshes=1, morphs=0, tris≈1,284 | **PASS** | Skinned (1 skin per file), separate L/R files, purpose-built swappable parts — exactly what the slot system needs. Morphs n/a for parts. Textures embedded in each .glb. |
| `ashlane-gloves/street_L.glb` | 23,712 | ✓ | skins=1, anims=0, meshes=1, morphs=0, tris≈730 | **PASS** | Skinned (1 skin per file), separate L/R files, purpose-built swappable parts — exactly what the slot system needs. Morphs n/a for parts. Textures embedded in each .glb. |
| `ashlane-gloves/street_R.glb` | 23,712 | ✓ | skins=1, anims=0, meshes=1, morphs=0, tris≈730 | **PASS** | Skinned (1 skin per file), separate L/R files, purpose-built swappable parts — exactly what the slot system needs. Morphs n/a for parts. Textures embedded in each .glb. |
| `ashlane-hair/hair_echo_long_green.glb` | 179,964 | ✓ | skins=1, anims=0, meshes=1, morphs=0, tris≈2,906 | **PASS** | Skinned (1 skin per file), separate L/R files, purpose-built swappable parts — exactly what the slot system needs. Morphs n/a for parts. Textures embedded in each .glb. |
| `ashlane-hair/hair_hollow_long_black.glb` | 179,984 | ✓ | skins=1, anims=0, meshes=1, morphs=0, tris≈2,906 | **PASS** | Skinned (1 skin per file), separate L/R files, purpose-built swappable parts — exactly what the slot system needs. Morphs n/a for parts. Textures embedded in each .glb. |
| `ashlane-hair/hair_static_blond_beard.glb` | 218,480 | ✓ | skins=1, anims=0, meshes=2, morphs=0, tris≈3,940 | **PASS** | Skinned (1 skin per file), separate L/R files, purpose-built swappable parts — exactly what the slot system needs. Morphs n/a for parts. Textures embedded in each .glb. |
| `ashlane-hair/hair_theory_locs_pinned.glb` | 67,768 | ✓ | skins=1, anims=0, meshes=15, morphs=0, tris≈540 | **PASS** | Skinned (1 skin per file), separate L/R files, purpose-built swappable parts — exactly what the slot system needs. Morphs n/a for parts. Textures embedded in each .glb. |
| `ashlane-hoods/hood_purple_robe.glb` | 406,232 | ✓ | skins=1, anims=0, meshes=3, morphs=0, tris≈3,674 | **PASS** | Skinned (1 skin per file), separate L/R files, purpose-built swappable parts — exactly what the slot system needs. Morphs n/a for parts. Textures embedded in each .glb. |
| `ashlane-hoods/hood_purple_robe_dark.glb` | 406,260 | ✓ | skins=1, anims=0, meshes=3, morphs=0, tris≈3,674 | **PASS** | Skinned (1 skin per file), separate L/R files, purpose-built swappable parts — exactly what the slot system needs. Morphs n/a for parts. Textures embedded in each .glb. |
| `ashlane-masks/mask_bandana_black.glb` | 113,956 | ✓ | skins=1, anims=0, meshes=4, morphs=0, tris≈948 | **PASS** | Skinned (1 skin per file), separate L/R files, purpose-built swappable parts — exactly what the slot system needs. Morphs n/a for parts. Textures embedded in each .glb. |
| `ashlane-masks/mask_bandana_camo.glb` | 146,140 | ✓ | skins=1, anims=0, meshes=4, morphs=0, tris≈948 | **PASS** | Skinned (1 skin per file), separate L/R files, purpose-built swappable parts — exactly what the slot system needs. Morphs n/a for parts. Textures embedded in each .glb. |
| `ashlane-masks/mask_bandana_red.glb` | 113,952 | ✓ | skins=1, anims=0, meshes=4, morphs=0, tris≈948 | **PASS** | Skinned (1 skin per file), separate L/R files, purpose-built swappable parts — exactly what the slot system needs. Morphs n/a for parts. Textures embedded in each .glb. |
| `ashlane-masks/mask_hollow_superdragon.glb` | 691,864 | ✓ | skins=1, anims=0, meshes=26, morphs=0, tris≈6,350 | **PASS** | Skinned (1 skin per file), separate L/R files, purpose-built swappable parts — exactly what the slot system needs. Morphs n/a for parts. Textures embedded in each .glb. |
| `ashlane-masks/mask_luchador_azul.glb` | 569,740 | ✓ | skins=1, anims=0, meshes=5, morphs=0, tris≈5,336 | **PASS** | Skinned (1 skin per file), separate L/R files, purpose-built swappable parts — exactly what the slot system needs. Morphs n/a for parts. Textures embedded in each .glb. |
| `ashlane-masks/mask_luchador_crimson.glb` | 569,760 | ✓ | skins=1, anims=0, meshes=5, morphs=0, tris≈5,336 | **PASS** | Skinned (1 skin per file), separate L/R files, purpose-built swappable parts — exactly what the slot system needs. Morphs n/a for parts. Textures embedded in each .glb. |
| `ashlane-masks/mask_luchador_sombra.glb` | 571,964 | ✓ | skins=1, anims=0, meshes=6, morphs=0, tris≈5,348 | **PASS** | Skinned (1 skin per file), separate L/R files, purpose-built swappable parts — exactly what the slot system needs. Morphs n/a for parts. Textures embedded in each .glb. |
| `ashlane-wristbands/pad_L.glb` | 9,084 | ✓ | skins=1, anims=0, meshes=1, morphs=0, tris≈252 | **PASS** | Skinned (1 skin per file), separate L/R files, purpose-built swappable parts — exactly what the slot system needs. Morphs n/a for parts. Textures embedded in each .glb. |
| `ashlane-wristbands/pad_R.glb` | 9,100 | ✓ | skins=1, anims=0, meshes=1, morphs=0, tris≈252 | **PASS** | Skinned (1 skin per file), separate L/R files, purpose-built swappable parts — exactly what the slot system needs. Morphs n/a for parts. Textures embedded in each .glb. |
| `ashlane-wristbands/sweatband_L.glb` | 4,200 | ✓ | skins=1, anims=0, meshes=1, morphs=0, tris≈80 | **PASS** | Skinned (1 skin per file), separate L/R files, purpose-built swappable parts — exactly what the slot system needs. Morphs n/a for parts. Textures embedded in each .glb. |
| `ashlane-wristbands/sweatband_R.glb` | 4,216 | ✓ | skins=1, anims=0, meshes=1, morphs=0, tris≈80 | **PASS** | Skinned (1 skin per file), separate L/R files, purpose-built swappable parts — exactly what the slot system needs. Morphs n/a for parts. Textures embedded in each .glb. |
| `ashlane-wristbands/wrap_L.glb` | 19,636 | ✓ | skins=1, anims=0, meshes=1, morphs=0, tris≈576 | **PASS** | Skinned (1 skin per file), separate L/R files, purpose-built swappable parts — exactly what the slot system needs. Morphs n/a for parts. Textures embedded in each .glb. |
| `ashlane-wristbands/wrap_R.glb` | 19,652 | ✓ | skins=1, anims=0, meshes=1, morphs=0, tris≈576 | **PASS** | Skinned (1 skin per file), separate L/R files, purpose-built swappable parts — exactly what the slot system needs. Morphs n/a for parts. Textures embedded in each .glb. |

### Bannon rigged chains — 4/4 (+ 3 facepaint PNGs also in the repo folder, not .glb, not counted)

| File | Bytes | Magic | Inspection | Verdict | Reason |
|---|---|---|---|---|---|
| `bannon-chains/chain_bannon_piece_rigged.glb` | 764,384 | ✓ | skins=1, anims=0, meshes=11, morphs=0, tris≈5,921 | **PASS** | Rigged as named (1 skin each), multi-mesh, swappable accessory parts. |
| `bannon-chains/chain_diamond_ice_rigged.glb` | 428,536 | ✓ | skins=1, anims=0, meshes=4, morphs=0, tris≈3,469 | **PASS** | Rigged as named (1 skin each), multi-mesh, swappable accessory parts. |
| `bannon-chains/chain_gold_ashlane_rigged.glb` | 286,652 | ✓ | skins=1, anims=0, meshes=4, morphs=0, tris≈2,545 | **PASS** | Rigged as named (1 skin each), multi-mesh, swappable accessory parts. |
| `bannon-chains/chain_wizard_gang_rigged.glb` | 431,532 | ✓ | skins=1, anims=0, meshes=4, morphs=0, tris≈3,529 | **PASS** | Rigged as named (1 skin each), multi-mesh, swappable accessory parts. |

### Mint — 2/2

| File | Bytes | Magic | Inspection | Verdict | Reason |
|---|---|---|---|---|---|
| `mint/knee-brace-support.glb` | 1,313,132 | ✓ | skins=0, anims=0, meshes=1, morphs=0, tris≈18,590 | **FLOOR** | Unskinned static single meshes (skins=0) at high tri counts (brace ≈18.6k, socks ≈19.9k for a pair of socks). Real geometry, but NOT plug-swappable as shipped: both need skinning/weight transfer at the fit pass, and the socks are the pair whose 1.90 m original scale caused the v2 'white tubes' problem — fit by calf/ankle landmarks, never uniform scale. |
| `mint/pair-of-socks.glb` | 3,964,564 | ✓ | skins=0, anims=0, meshes=1, morphs=0, tris≈19,900 | **FLOOR** | Unskinned static single meshes (skins=0) at high tri counts (brace ≈18.6k, socks ≈19.9k for a pair of socks). Real geometry, but NOT plug-swappable as shipped: both need skinning/weight transfer at the fit pass, and the socks are the pair whose 1.90 m original scale caused the v2 'white tubes' problem — fit by calf/ankle landmarks, never uniform scale. |

### Vinish pieces inside bannon-westernheart/vinish — 3/3

| File | Bytes | Magic | Inspection | Verdict | Reason |
|---|---|---|---|---|---|
| `vinish-bannon-set/football-cleat.glb` | 233,812 | ✓ | skins=0, anims=0, meshes=1, morphs=0, tris≈6,996 | **PASS** | Rigid gear, socket-attachable, ≈7.0k tris. |
| File | Bytes | Magic | Inspection | Verdict | Reason |
|---|---|---|---|---|---|
| `vinish-bannon-set/football-shoulder-pads.glb` | 347,536 | ✓ | skins=0, anims=0, meshes=1, morphs=0, tris≈12,648 | **PASS** | Rigid gear, socket-attachable, ≈12.6k tris. |
| File | Bytes | Magic | Inspection | Verdict | Reason |
|---|---|---|---|---|---|
| `vinish-bannon-set/sports-jersey.glb` | 1,521,892 | ✓ | skins=0, anims=0, meshes=1, morphs=0, tris≈44,864 | **FLOOR** | Garment shipped UNSKINNED (skins=0, 1 fused mesh, ≈44.8k tris): cannot follow a body until weights are transferred. Quality is there; the rig layer is MISSING. |

### Vinish shorts / harness / football helmet — 4/4

| File | Bytes | Magic | Inspection | Verdict | Reason |
|---|---|---|---|---|---|
| `vinish-athletic-shorts/athletic-shorts.glb` | 860,580 | ✓ | skins=0, anims=0, meshes=1, morphs=0, tris≈23,828 | **FLOOR** | Garments shipped unskinned (skins=0, 1 mesh each, ≈24k/≈29k tris): need weight transfer + landmark fit before use. |
| `vinish-athletic-shorts/denim-shorts.glb` | 1,144,224 | ✓ | skins=0, anims=0, meshes=1, morphs=0, tris≈28,559 | **FLOOR** | Garments shipped unskinned (skins=0, 1 mesh each, ≈24k/≈29k tris): need weight transfer + landmark fit before use. |
| File | Bytes | Magic | Inspection | Verdict | Reason |
|---|---|---|---|---|---|
| `vinish-fall-arrest-harness/fall-arrest-harness.glb` | 241,792 | ✓ | skins=0, anims=0, meshes=1, morphs=0, tris≈6,680 | **FLOOR** | Unskinned; this copy is the builder's stripped version (≈6,680 tris — matches FIXES.md's post-strip count, mannequin/stand removed). Leg-loop gap defect was still open in FIXES.md. |
| File | Bytes | Magic | Inspection | Verdict | Reason |
|---|---|---|---|---|---|
| `vinish-football-helmet/football-helmet.glb` | 1,027,024 | ✓ | skins=0, anims=0, meshes=3, morphs=0, tris≈35,492 | **PASS** | Rigid gear (3 meshes, ≈35.5k tris), socket-attachable to the head bone. Note: this is the helmet that read oversized in the v2 kit — a fitting failure, not a file defect. |

### Vinish jewelry ×9 and smartwatches ×4 — 13/13

| File | Bytes | Magic | Inspection | Verdict | Reason |
|---|---|---|---|---|---|
| `vinish-jewelry/diamond-solitaire-ring.glb` | 139,812 | ✓ | skins=0, anims=0, meshes=1, morphs=0, tris≈6,552 | **FLOOR** | Static rigid accessories: fine as socket attachments, but tri counts are wildly heavy for their size (tennis bracelet ≈40.5k tris, pearl necklace ≈28.6k). Acceptable minimum; decimation owed before they go near a match build. |
| `vinish-jewelry/diamond-tennis-bracelet.glb` | 865,552 | ✓ | skins=0, anims=0, meshes=1, morphs=0, tris≈40,468 | **FLOOR** | Static rigid accessories: fine as socket attachments, but tri counts are wildly heavy for their size (tennis bracelet ≈40.5k tris, pearl necklace ≈28.6k). Acceptable minimum; decimation owed before they go near a match build. |
| `vinish-jewelry/gold-hoop-earrings.glb` | 82,752 | ✓ | skins=0, anims=0, meshes=1, morphs=0, tris≈4,448 | **FLOOR** | Static rigid accessories: fine as socket attachments, but tri counts are wildly heavy for their size (tennis bracelet ≈40.5k tris, pearl necklace ≈28.6k). Acceptable minimum; decimation owed before they go near a match build. |
| `vinish-jewelry/onyx-signet-ring.glb` | 125,148 | ✓ | skins=0, anims=0, meshes=1, morphs=0, tris≈5,928 | **FLOOR** | Static rigid accessories: fine as socket attachments, but tri counts are wildly heavy for their size (tennis bracelet ≈40.5k tris, pearl necklace ≈28.6k). Acceptable minimum; decimation owed before they go near a match build. |
| `vinish-jewelry/pearl-drop-earrings.glb` | 72,204 | ✓ | skins=0, anims=0, meshes=1, morphs=0, tris≈3,364 | **FLOOR** | Static rigid accessories: fine as socket attachments, but tri counts are wildly heavy for their size (tennis bracelet ≈40.5k tris, pearl necklace ≈28.6k). Acceptable minimum; decimation owed before they go near a match build. |
| `vinish-jewelry/pearl-necklace.glb` | 527,724 | ✓ | skins=0, anims=0, meshes=1, morphs=0, tris≈28,594 | **FLOOR** | Static rigid accessories: fine as socket attachments, but tri counts are wildly heavy for their size (tennis bracelet ≈40.5k tris, pearl necklace ≈28.6k). Acceptable minimum; decimation owed before they go near a match build. |
| `vinish-jewelry/sapphire-halo-ring.glb` | 240,792 | ✓ | skins=0, anims=0, meshes=1, morphs=0, tris≈8,960 | **FLOOR** | Static rigid accessories: fine as socket attachments, but tri counts are wildly heavy for their size (tennis bracelet ≈40.5k tris, pearl necklace ≈28.6k). Acceptable minimum; decimation owed before they go near a match build. |
| `vinish-jewelry/silver-charm-bracelet.glb` | 358,116 | ✓ | skins=0, anims=0, meshes=1, morphs=0, tris≈14,509 | **FLOOR** | Static rigid accessories: fine as socket attachments, but tri counts are wildly heavy for their size (tennis bracelet ≈40.5k tris, pearl necklace ≈28.6k). Acceptable minimum; decimation owed before they go near a match build. |
| `vinish-jewelry/wedding-bands.glb` | 174,940 | ✓ | skins=0, anims=0, meshes=1, morphs=0, tris≈9,600 | **FLOOR** | Static rigid accessories: fine as socket attachments, but tri counts are wildly heavy for their size (tennis bracelet ≈40.5k tris, pearl necklace ≈28.6k). Acceptable minimum; decimation owed before they go near a match build. |
| `vinish-smartwatch/round-smartwatch.glb` | 594,776 | ✓ | skins=0, anims=0, meshes=4, morphs=0, tris≈9,894 | **FLOOR** | Static rigid accessories: fine as socket attachments, but tri counts are wildly heavy for their size (tennis bracelet ≈40.5k tris, pearl necklace ≈28.6k). Acceptable minimum; decimation owed before they go near a match build. |
| `vinish-smartwatch/rugged-outdoor-smartwatch.glb` | 548,964 | ✓ | skins=0, anims=0, meshes=6, morphs=0, tris≈11,756 | **FLOOR** | Static rigid accessories: fine as socket attachments, but tri counts are wildly heavy for their size (tennis bracelet ≈40.5k tris, pearl necklace ≈28.6k). Acceptable minimum; decimation owed before they go near a match build. |
| `vinish-smartwatch/smart-ring.glb` | 268,468 | ✓ | skins=0, anims=0, meshes=1, morphs=0, tris≈5,008 | **FLOOR** | Static rigid accessories: fine as socket attachments, but tri counts are wildly heavy for their size (tennis bracelet ≈40.5k tris, pearl necklace ≈28.6k). Acceptable minimum; decimation owed before they go near a match build. |
| `vinish-smartwatch/square-smartwatch.glb` | 479,948 | ✓ | skins=0, anims=0, meshes=3, morphs=0, tris≈9,347 | **FLOOR** | Static rigid accessories: fine as socket attachments, but tri counts are wildly heavy for their size (tennis bracelet ≈40.5k tris, pearl necklace ≈28.6k). Acceptable minimum; decimation owed before they go near a match build. |

### 3DAssets stadium kit — 8/8 (CC0, 3dassets.dev; the +1 towel is NOT in the repo — see §7)

| File | Bytes | Magic | Inspection | Verdict | Reason |
|---|---|---|---|---|---|
| `3dassets-cleats/american-football-stadium-kit-cleat-pair-bc704c39.glb` | 60,116 | ✓ | skins=0, anims=0, meshes=3, morphs=0, tris≈0 | **FLOOR** | CC0 and functional, but low-poly static props (page-stated: helmet 648 tris, cleats 1,200 tris; several files use KHR_mesh_quantization). Below the user's quality bar for hero gear — acceptable minimum as placeholders/rigid props, not as final kit. |
| `3dassets-hockey-gloves/ice-hockey-arena-and-locker-room-hockey-gloves-fad8a99c.glb` | 77,384 | ✓ | skins=0, anims=0, meshes=3, morphs=0, tris≈1,920 | **FLOOR** | CC0 and functional, but low-poly static props (page-stated: helmet 648 tris, cleats 1,200 tris; several files use KHR_mesh_quantization). Below the user's quality bar for hero gear — acceptable minimum as placeholders/rigid props, not as final kit. |
| `3dassets-knee-elbow-pads/skate-park-and-street-sports-knee-and-elbow-pad-set-c9198881.glb` | 28,740 | ✓ | skins=0, anims=0, meshes=3, morphs=0, tris≈0 | **FLOOR** | CC0 and functional, but low-poly static props (page-stated: helmet 648 tris, cleats 1,200 tris; several files use KHR_mesh_quantization). Below the user's quality bar for hero gear — acceptable minimum as placeholders/rigid props, not as final kit. |
| `3dassets-mouthguard/american-football-stadium-kit-mouthguard-182ce637.glb` | 11,588 | ✓ | skins=0, anims=0, meshes=2, morphs=0, tris≈0 | **FLOOR** | CC0 and functional, but low-poly static props (page-stated: helmet 648 tris, cleats 1,200 tris; several files use KHR_mesh_quantization). Below the user's quality bar for hero gear — acceptable minimum as placeholders/rigid props, not as final kit. |
| `3dassets-receiver-gloves/american-football-stadium-kit-receiver-gloves-6fdd5a07.glb` | 8,732 | ✓ | skins=0, anims=0, meshes=2, morphs=0, tris≈0 | **FLOOR** | CC0 and functional, but low-poly static props (page-stated: helmet 648 tris, cleats 1,200 tris; several files use KHR_mesh_quantization). Below the user's quality bar for hero gear — acceptable minimum as placeholders/rigid props, not as final kit. |
| `3dassets-shin-guards/ice-hockey-arena-and-locker-room-shin-guards-0fd9a962.glb` | 48,604 | ✓ | skins=0, anims=0, meshes=3, morphs=0, tris≈1,184 | **FLOOR** | CC0 and functional, but low-poly static props (page-stated: helmet 648 tris, cleats 1,200 tris; several files use KHR_mesh_quantization). Below the user's quality bar for hero gear — acceptable minimum as placeholders/rigid props, not as final kit. |
| `3dassets-shoulder-pads/american-football-stadium-kit-shoulder-pads-077313c6.glb` | 31,732 | ✓ | skins=0, anims=0, meshes=2, morphs=0, tris≈0 | **FLOOR** | CC0 and functional, but low-poly static props (page-stated: helmet 648 tris, cleats 1,200 tris; several files use KHR_mesh_quantization). Below the user's quality bar for hero gear — acceptable minimum as placeholders/rigid props, not as final kit. |
| `3dassets-stadium-helmet/american-football-stadium-kit-helmet-9a499427.glb` | 32,884 | ✓ | skins=0, anims=0, meshes=2, morphs=0, tris≈0 | **FLOOR** | CC0 and functional, but low-poly static props (page-stated: helmet 648 tris, cleats 1,200 tris; several files use KHR_mesh_quantization). Below the user's quality bar for hero gear — acceptable minimum as placeholders/rigid props, not as final kit. |
## 3. FOUND IN USER STORAGE — glanderness/BeefTV (the ledger's "BeefTV mirror")

Located via GitHub code search: `web/public/canvas/models/quaternius-standard-female.LICENSE.md` in glanderness/BeefTV
states the .glb was converted from the free Quaternius Universal Base Characters [Standard] package (CC0).
Both files' sizes match the lost-set ledger **byte-for-byte** (female 1,012,184 B; male 740,952 B) — these are the builder's exact files.

| File | Bytes | Magic | Inspection | Verdict | Reason |
|---|---|---|---|---|---|
| `quaternius-base-characters/quaternius-standard-female.glb` | 1,012,184 | ✓ | skins=1, anims=0, meshes=3, morphs=0, tris≈15,060 | **FLOOR** | Canonical base: rigged (1 skin, 65-joint-class Quaternius rig, ≈15.1k tris), bare-body geometry = nude-capable at mesh level. BUT: 0 morph targets in file (MORPH_STANDARD dial layer MISSING from this .glb), the skin texture has the black bikini painted in (PERFECT_BASE defect — texture paint-out owed, CC0 allows it), and FULL_PACKAGE companions (full Standard zip: Regular/Teen bases, 20 hairstyles, texture set) are still MISSING — itch.io $0 flow, login/browser-gated, see §8. Acceptable minimum as THE base; not a full package. |
| File | Bytes | Magic | Inspection | Verdict | Reason |
|---|---|---|---|---|---|
| `quaternius-base-characters/quaternius-standard-male.glb` | 740,952 | ✓ | skins=1, anims=0, meshes=3, morphs=0, tris≈14,318 | **FLOOR** | Same as female: rigged, bare-body, 0 morphs in file; mascot/reference role. Companions MISSING as above. |

## 4. FOUND IN USER STORAGE (probable) — mhvnsnt/box-storage

| File | Bytes | Magic | Inspection | Verdict | Reason |
|---|---|---|---|---|---|
| `bannon-bodies-box-storage/onyxcorsetandvamppaint.glb` | 1,920,420 | ✓ | skins=0, anims=0, meshes=1, morphs=0, tris≈49,190 | **REJECT** | Name-level match only to ledger §B's 'ONYX' and 'ONYX corset' (from `ashlane/drive-models/Models tripo3d/` in box-storage, a different project's folder, Oct 2026). Inspection kills them as league bodies regardless: skins=0 — UNRIGGED static single meshes (≈48k tris). Statue bar fail: no rig, no morphs, no nude layer, outfit/paint fused. The spiked-bodysuit file is still useful as the separation source for the spiked pads the builder wanted to cut out of the ONYX corset. The other 4 of the 6 Bannon bodies (incl. Wreck Patterson attire 2/3) were NOT found — see §7. |
| `bannon-bodies-box-storage/onyxcholafacepaintans spiked bodysuit.glb` | 1,724,980 | ✓ | skins=0, anims=0, meshes=1, morphs=0, tris≈47,548 | **REJECT** | Name-level match only to ledger §B's 'ONYX' and 'ONYX corset' (from `ashlane/drive-models/Models tripo3d/` in box-storage, a different project's folder, Oct 2026). Inspection kills them as league bodies regardless: skins=0 — UNRIGGED static single meshes (≈48k tris). Statue bar fail: no rig, no morphs, no nude layer, outfit/paint fused. The spiked-bodysuit file is still useful as the separation source for the spiked pads the builder wanted to cut out of the ONYX corset. The other 4 of the 6 Bannon bodies (incl. Wreck Patterson attire 2/3) were NOT found — see §7. |

## 5. RE-DOWNLOADED from original public sources (no login, no payment)

### 1DesignTool (1designtool.com) — 2/2, sizes match the lost-set ledger byte-for-byte
Queen page (verified): https://1designtool.com/3d/models/queen → GLB https://assets.stoicsoft.com/1designtool/3d/models/queen/18f52be438/model.glb (6,128,888 B = ledger size).
Boxer page (verified): https://1designtool.com/3d/models/boxer → GLB https://assets.stoicsoft.com/1designtool/3d/models/boxer/582c80ca7d/model.glb (8,588,288 B = ledger size). Licence: 1DesignTool 3D library licence — free commercial use, no attribution, no re-selling the file on its own.

| File | Bytes | Magic | Inspection | Verdict | Reason |
|---|---|---|---|---|---|
| `onedesigntool-queen/queen.glb` | 6,128,888 | ✓ | skins=10, anims=0, meshes=10, morphs=0, tris≈113,510 | **REJECT** | Quality is genuinely high (113,510 tris, 65-bone Mixamo-compatible rig, 10 named parts) and PERFECT_BASE-clean — but the gown/crown/sceptre are fused into the skinned meshes, 0 morph targets, 0 animation clips in file, no nude/bikini layer. Fails MORPH_STANDARD + tryout rule. SORTING_RULE role: crowd/NPC or clothed-team, not a league player. |
| File | Bytes | Magic | Inspection | Verdict | Reason |
|---|---|---|---|---|---|
| `onedesigntool-boxer-petra/boxer.glb` | 8,588,288 | ✓ | skins=9, anims=0, meshes=9, morphs=0, tris≈115,912 | **REJECT** | Same pattern (115,912 tris, 65-bone rig, 9-10 named parts): high quality, fully fused sports outfit, 0 morphs, no nude layer. Fails tryouts as shipped; NPC/clothed role per SORTING_RULE. (Registry already counts Petra as OWNED — this is her working copy, as the ledger says.) |

### Vinish (vinish.dev, CC BY 4.0, no login) — girls and remaining parts
Category pages verified on vinish.dev (e.g. https://vinish.dev/free-3d-models/wizards-and-witches); the site states files are hosted on its own file server
(models.vinish.dev / vinish-models.pages.dev). File URLs below are the per-model .glb on that host under the verified category path, each downloaded and magic/JSON-verified, with the model's own embedded `asset.copyright` credit line intact (PERFECT_BASE: matches source as published).

#### Vinish girls — 10/10 (§A) + Gymnast (§B athletes 1/5)

| File | Bytes | Magic | Inspection | Verdict | Reason |
|---|---|---|---|---|---|
| `vinish-wizards-and-witches/sea-witch.glb` | 1,332,520 | ✓ | skins=1, anims=3, meshes=1, morphs=0, tris≈20,136 | **REJECT** | All ten share one profile: rigged (1 skin, 17-bone Vinish rig) with 3 clips (Idle/Walk/Run), ≈17k-22k tris, but ONE fused mesh — robe/armour is the body, 0 morph targets, no nude or bikini layer, no swappable parts. Fails MORPH_STANDARD (no dials, no face-swap) and the tryout rule (no nude/bikini/swap). SORTING_RULE role: crowd/NPC/clothed team. They are exactly as published at source (PERFECT_BASE ✓) — the failure is the league gate, not file integrity. |
| `vinish-wizards-and-witches/frost-mage.glb` | 1,298,752 | ✓ | skins=1, anims=3, meshes=1, morphs=0, tris≈19,076 | **REJECT** | All ten share one profile: rigged (1 skin, 17-bone Vinish rig) with 3 clips (Idle/Walk/Run), ≈17k-22k tris, but ONE fused mesh — robe/armour is the body, 0 morph targets, no nude or bikini layer, no swappable parts. Fails MORPH_STANDARD (no dials, no face-swap) and the tryout rule (no nude/bikini/swap). SORTING_RULE role: crowd/NPC/clothed team. They are exactly as published at source (PERFECT_BASE ✓) — the failure is the league gate, not file integrity. |
| `vinish-wizards-and-witches/crystal-seer.glb` | 1,285,092 | ✓ | skins=1, anims=3, meshes=1, morphs=0, tris≈18,880 | **REJECT** | All ten share one profile: rigged (1 skin, 17-bone Vinish rig) with 3 clips (Idle/Walk/Run), ≈17k-22k tris, but ONE fused mesh — robe/armour is the body, 0 morph targets, no nude or bikini layer, no swappable parts. Fails MORPH_STANDARD (no dials, no face-swap) and the tryout rule (no nude/bikini/swap). SORTING_RULE role: crowd/NPC/clothed team. They are exactly as published at source (PERFECT_BASE ✓) — the failure is the league gate, not file integrity. |
| `vinish-wizards-and-witches/hedge-witch.glb` | 1,638,908 | ✓ | skins=1, anims=3, meshes=1, morphs=0, tris≈19,696 | **REJECT** | All ten share one profile: rigged (1 skin, 17-bone Vinish rig) with 3 clips (Idle/Walk/Run), ≈17k-22k tris, but ONE fused mesh — robe/armour is the body, 0 morph targets, no nude or bikini layer, no swappable parts. Fails MORPH_STANDARD (no dials, no face-swap) and the tryout rule (no nude/bikini/swap). SORTING_RULE role: crowd/NPC/clothed team. They are exactly as published at source (PERFECT_BASE ✓) — the failure is the league gate, not file integrity. |
| `vinish-wizards-and-witches/potion-witch.glb` | 1,625,580 | ✓ | skins=1, anims=3, meshes=1, morphs=0, tris≈20,476 | **REJECT** | All ten share one profile: rigged (1 skin, 17-bone Vinish rig) with 3 clips (Idle/Walk/Run), ≈17k-22k tris, but ONE fused mesh — robe/armour is the body, 0 morph targets, no nude or bikini layer, no swappable parts. Fails MORPH_STANDARD (no dials, no face-swap) and the tryout rule (no nude/bikini/swap). SORTING_RULE role: crowd/NPC/clothed team. They are exactly as published at source (PERFECT_BASE ✓) — the failure is the league gate, not file integrity. |
| `vinish-wizards-and-witches/swamp-witch.glb` | 2,085,132 | ✓ | skins=1, anims=3, meshes=1, morphs=0, tris≈22,404 | **REJECT** | All ten share one profile: rigged (1 skin, 17-bone Vinish rig) with 3 clips (Idle/Walk/Run), ≈17k-22k tris, but ONE fused mesh — robe/armour is the body, 0 morph targets, no nude or bikini layer, no swappable parts. Fails MORPH_STANDARD (no dials, no face-swap) and the tryout rule (no nude/bikini/swap). SORTING_RULE role: crowd/NPC/clothed team. They are exactly as published at source (PERFECT_BASE ✓) — the failure is the league gate, not file integrity. |
| `vinish-wizards-and-witches/wizard-apprentice.glb` | 1,261,928 | ✓ | skins=1, anims=3, meshes=1, morphs=0, tris≈17,144 | **REJECT** | All ten share one profile: rigged (1 skin, 17-bone Vinish rig) with 3 clips (Idle/Walk/Run), ≈17k-22k tris, but ONE fused mesh — robe/armour is the body, 0 morph targets, no nude or bikini layer, no swappable parts. Fails MORPH_STANDARD (no dials, no face-swap) and the tryout rule (no nude/bikini/swap). SORTING_RULE role: crowd/NPC/clothed team. They are exactly as published at source (PERFECT_BASE ✓) — the failure is the league gate, not file integrity. |
| `vinish-vampires-and-werewolves/vampire-countess.glb` | 1,323,580 | ✓ | skins=1, anims=3, meshes=1, morphs=0, tris≈18,816 | **REJECT** | All ten share one profile: rigged (1 skin, 17-bone Vinish rig) with 3 clips (Idle/Walk/Run), ≈17k-22k tris, but ONE fused mesh — robe/armour is the body, 0 morph targets, no nude or bikini layer, no swappable parts. Fails MORPH_STANDARD (no dials, no face-swap) and the tryout rule (no nude/bikini/swap). SORTING_RULE role: crowd/NPC/clothed team. They are exactly as published at source (PERFECT_BASE ✓) — the failure is the league gate, not file integrity. |
| `vinish-vampires-and-werewolves/vampire-maiden.glb` | 1,139,492 | ✓ | skins=1, anims=3, meshes=1, morphs=0, tris≈17,688 | **REJECT** | All ten share one profile: rigged (1 skin, 17-bone Vinish rig) with 3 clips (Idle/Walk/Run), ≈17k-22k tris, but ONE fused mesh — robe/armour is the body, 0 morph targets, no nude or bikini layer, no swappable parts. Fails MORPH_STANDARD (no dials, no face-swap) and the tryout rule (no nude/bikini/swap). SORTING_RULE role: crowd/NPC/clothed team. They are exactly as published at source (PERFECT_BASE ✓) — the failure is the league gate, not file integrity. |
| `vinish-roman-and-greek-warriors/amazon-warrior.glb` | 1,847,600 | ✓ | skins=1, anims=3, meshes=1, morphs=0, tris≈21,368 | **REJECT** | All ten share one profile: rigged (1 skin, 17-bone Vinish rig) with 3 clips (Idle/Walk/Run), ≈17k-22k tris, but ONE fused mesh — robe/armour is the body, 0 morph targets, no nude or bikini layer, no swappable parts. Fails MORPH_STANDARD (no dials, no face-swap) and the tryout rule (no nude/bikini/swap). SORTING_RULE role: crowd/NPC/clothed team. They are exactly as published at source (PERFECT_BASE ✓) — the failure is the league gate, not file integrity. |
| File | Bytes | Magic | Inspection | Verdict | Reason |
|---|---|---|---|---|---|
| `vinish-athletes/gymnast.glb` | 686,280 | ✓ | skins=1, anims=3, meshes=1, morphs=0, tris≈13,096 | **REJECT** | The Stars-kit base body: rigged (1 skin, 3 clips, 13,096 tris — matches the builder's stated tri count), but the leotard is fused into the single mesh, 0 morphs, no nude layer as shipped. As a fitting mannequin she worked; as a league model she fails tryouts. The other 4 of the builder's 'athletes (5)' are not named anywhere in the repo docs — NOT FOUND, see §7. |

#### Vinish boots ×12 — 12/12 (§A)
Source pack page: https://vinish.dev/free-3d-models/boots-and-heels (12 models, names match the ledger's 12 boot types one-for-one).

| File | Bytes | Magic | Inspection | Verdict | Reason |
|---|---|---|---|---|---|
| `vinish-boots-and-heels/block-heel-sandal.glb` | 614,972 | ✓ | skins=0, anims=0, meshes=2, morphs=0, tris≈23,360 | **FLOOR** | Static unskinned pairs (2 meshes = L/R) at very high tri counts (≈23k-104k per pair — combat boot ≈104k tris is more than most bodies). Real, well-made geometry, but as shipped they are rigid props: need skinning to the foot/shin bones and heavy decimation before match use. |
| `vinish-boots-and-heels/chelsea-boot.glb` | 2,805,636 | ✓ | skins=0, anims=0, meshes=2, morphs=0, tris≈63,001 | **FLOOR** | Static unskinned pairs (2 meshes = L/R) at very high tri counts (≈23k-104k per pair — combat boot ≈104k tris is more than most bodies). Real, well-made geometry, but as shipped they are rigid props: need skinning to the foot/shin bones and heavy decimation before match use. |
| `vinish-boots-and-heels/combat-boot.glb` | 3,582,544 | ✓ | skins=0, anims=0, meshes=2, morphs=0, tris≈103,887 | **FLOOR** | Static unskinned pairs (2 meshes = L/R) at very high tri counts (≈23k-104k per pair — combat boot ≈104k tris is more than most bodies). Real, well-made geometry, but as shipped they are rigid props: need skinning to the foot/shin bones and heavy decimation before match use. |
| `vinish-boots-and-heels/heeled-ankle-boot.glb` | 1,583,932 | ✓ | skins=0, anims=0, meshes=2, morphs=0, tris≈41,064 | **FLOOR** | Static unskinned pairs (2 meshes = L/R) at very high tri counts (≈23k-104k per pair — combat boot ≈104k tris is more than most bodies). Real, well-made geometry, but as shipped they are rigid props: need skinning to the foot/shin bones and heavy decimation before match use. |
| `vinish-boots-and-heels/hiking-boot.glb` | 3,225,624 | ✓ | skins=0, anims=0, meshes=2, morphs=0, tris≈89,716 | **FLOOR** | Static unskinned pairs (2 meshes = L/R) at very high tri counts (≈23k-104k per pair — combat boot ≈104k tris is more than most bodies). Real, well-made geometry, but as shipped they are rigid props: need skinning to the foot/shin bones and heavy decimation before match use. |
| `vinish-boots-and-heels/kitten-heel-slingback.glb` | 1,556,344 | ✓ | skins=0, anims=0, meshes=2, morphs=0, tris≈40,298 | **FLOOR** | Static unskinned pairs (2 meshes = L/R) at very high tri counts (≈23k-104k per pair — combat boot ≈104k tris is more than most bodies). Real, well-made geometry, but as shipped they are rigid props: need skinning to the foot/shin bones and heavy decimation before match use. |
| `vinish-boots-and-heels/knee-high-boot.glb` | 2,457,960 | ✓ | skins=0, anims=0, meshes=2, morphs=0, tris≈67,416 | **FLOOR** | Static unskinned pairs (2 meshes = L/R) at very high tri counts (≈23k-104k per pair — combat boot ≈104k tris is more than most bodies). Real, well-made geometry, but as shipped they are rigid props: need skinning to the foot/shin bones and heavy decimation before match use. |
| `vinish-boots-and-heels/platform-heels.glb` | 1,361,660 | ✓ | skins=0, anims=0, meshes=2, morphs=0, tris≈37,618 | **FLOOR** | Static unskinned pairs (2 meshes = L/R) at very high tri counts (≈23k-104k per pair — combat boot ≈104k tris is more than most bodies). Real, well-made geometry, but as shipped they are rigid props: need skinning to the foot/shin bones and heavy decimation before match use. |
| `vinish-boots-and-heels/rain-boot.glb` | 1,840,368 | ✓ | skins=0, anims=0, meshes=2, morphs=0, tris≈74,442 | **FLOOR** | Static unskinned pairs (2 meshes = L/R) at very high tri counts (≈23k-104k per pair — combat boot ≈104k tris is more than most bodies). Real, well-made geometry, but as shipped they are rigid props: need skinning to the foot/shin bones and heavy decimation before match use. |
| `vinish-boots-and-heels/stiletto-pump.glb` | 1,578,964 | ✓ | skins=0, anims=0, meshes=2, morphs=0, tris≈41,104 | **FLOOR** | Static unskinned pairs (2 meshes = L/R) at very high tri counts (≈23k-104k per pair — combat boot ≈104k tris is more than most bodies). Real, well-made geometry, but as shipped they are rigid props: need skinning to the foot/shin bones and heavy decimation before match use. |
| `vinish-boots-and-heels/wedge-espadrille.glb` | 2,360,436 | ✓ | skins=0, anims=0, meshes=2, morphs=0, tris≈57,978 | **FLOOR** | Static unskinned pairs (2 meshes = L/R) at very high tri counts (≈23k-104k per pair — combat boot ≈104k tris is more than most bodies). Real, well-made geometry, but as shipped they are rigid props: need skinning to the foot/shin bones and heavy decimation before match use. |
| `vinish-boots-and-heels/western-boot.glb` | 3,463,832 | ✓ | skins=0, anims=0, meshes=2, morphs=0, tris≈91,198 | **FLOOR** | Static unskinned pairs (2 meshes = L/R) at very high tri counts (≈23k-104k per pair — combat boot ≈104k tris is more than most bodies). Real, well-made geometry, but as shipped they are rigid props: need skinning to the foot/shin bones and heavy decimation before match use. |

#### Vinish gloves ×4, scarves ×2, belts ×2, ties ×2 — 10/10 (§A)
Source pack: vinish.dev 'gloves-scarves-and-belts' — its contents match the ledger's counts exactly (4 glove items incl. mittens, 2 scarves, 2 belts, 2 ties). Identification is by pack+count; the builder's docs never named the individual files.

| File | Bytes | Magic | Inspection | Verdict | Reason |
|---|---|---|---|---|---|
| `vinish-gloves-scarves-and-belts/braided-stretch-belt.glb` | 91,364 | ✓ | skins=0, anims=0, meshes=1, morphs=0, tris≈3,472 | **FLOOR** | Static unskinned accessories. Belts are the ledger's known gap parts (rolled/flat — 'unroll + fit' still owed); gloves are unskinned hand-wear (need hand-bone weights); scarves/ties are socket-attachable. Acceptable minimum, fit work owed on all. |
| `vinish-gloves-scarves-and-belts/fingerless-wool-gloves.glb` | 117,580 | ✓ | skins=0, anims=0, meshes=1, morphs=0, tris≈3,588 | **FLOOR** | Static unskinned accessories. Belts are the ledger's known gap parts (rolled/flat — 'unroll + fit' still owed); gloves are unskinned hand-wear (need hand-bone weights); scarves/ties are socket-attachable. Acceptable minimum, fit work owed on all. |
| `vinish-gloves-scarves-and-belts/folded-plaid-wool-scarf.glb` | 187,248 | ✓ | skins=0, anims=0, meshes=1, morphs=0, tris≈7,920 | **FLOOR** | Static unskinned accessories. Belts are the ledger's known gap parts (rolled/flat — 'unroll + fit' still owed); gloves are unskinned hand-wear (need hand-bone weights); scarves/ties are socket-attachable. Acceptable minimum, fit work owed on all. |
| `vinish-gloves-scarves-and-belts/knitted-mittens-on-a-cord.glb` | 154,400 | ✓ | skins=0, anims=0, meshes=1, morphs=0, tris≈4,987 | **FLOOR** | Static unskinned accessories. Belts are the ledger's known gap parts (rolled/flat — 'unroll + fit' still owed); gloves are unskinned hand-wear (need hand-bone weights); scarves/ties are socket-attachable. Acceptable minimum, fit work owed on all. |
| `vinish-gloves-scarves-and-belts/leather-work-gloves.glb` | 139,420 | ✓ | skins=0, anims=0, meshes=1, morphs=0, tris≈6,398 | **FLOOR** | Static unskinned accessories. Belts are the ledger's known gap parts (rolled/flat — 'unroll + fit' still owed); gloves are unskinned hand-wear (need hand-bone weights); scarves/ties are socket-attachable. Acceptable minimum, fit work owed on all. |
| `vinish-gloves-scarves-and-belts/padded-ski-gloves.glb` | 398,588 | ✓ | skins=0, anims=0, meshes=1, morphs=0, tris≈7,862 | **FLOOR** | Static unskinned accessories. Belts are the ledger's known gap parts (rolled/flat — 'unroll + fit' still owed); gloves are unskinned hand-wear (need hand-bone weights); scarves/ties are socket-attachable. Acceptable minimum, fit work owed on all. |
| `vinish-gloves-scarves-and-belts/rolled-leather-belt.glb` | 297,468 | ✓ | skins=0, anims=0, meshes=1, morphs=0, tris≈13,488 | **FLOOR** | Static unskinned accessories. Belts are the ledger's known gap parts (rolled/flat — 'unroll + fit' still owed); gloves are unskinned hand-wear (need hand-bone weights); scarves/ties are socket-attachable. Acceptable minimum, fit work owed on all. |
| `vinish-gloves-scarves-and-belts/silk-bow-tie.glb` | 77,788 | ✓ | skins=0, anims=0, meshes=1, morphs=0, tris≈2,772 | **FLOOR** | Static unskinned accessories. Belts are the ledger's known gap parts (rolled/flat — 'unroll + fit' still owed); gloves are unskinned hand-wear (need hand-bone weights); scarves/ties are socket-attachable. Acceptable minimum, fit work owed on all. |
| `vinish-gloves-scarves-and-belts/striped-knit-scarf.glb` | 289,912 | ✓ | skins=0, anims=0, meshes=1, morphs=0, tris≈8,216 | **FLOOR** | Static unskinned accessories. Belts are the ledger's known gap parts (rolled/flat — 'unroll + fit' still owed); gloves are unskinned hand-wear (need hand-bone weights); scarves/ties are socket-attachable. Acceptable minimum, fit work owed on all. |
| `vinish-gloves-scarves-and-belts/striped-necktie.glb` | 68,228 | ✓ | skins=0, anims=0, meshes=1, morphs=0, tris≈1,630 | **FLOOR** | Static unskinned accessories. Belts are the ledger's known gap parts (rolled/flat — 'unroll + fit' still owed); gloves are unskinned hand-wear (need hand-bone weights); scarves/ties are socket-attachable. Acceptable minimum, fit work owed on all. |

### KayKit (KayKit-Game-Assets on GitHub, CC0) — source characters for the 9 split pieces
Repo (verified): https://github.com/KayKit-Game-Assets/KayKit-Character-Pack-Adventures-1.0 — `addons/kaykit_character_pack_adventures/Characters/gltf/`.
The builder's 9 KayKit items (knight helmet, 4 tops, 4 bottoms, cape) were SPLITS cut out of these whole-character files; the split files themselves were never published anywhere. The 4 source characters are recovered; the splits must be re-cut from them (a Blender job, not a download).

| File | Bytes | Magic | Inspection | Verdict | Reason |
|---|---|---|---|---|---|
| `kaykit-character-pack-adventures/Knight.glb` | 3,659,532 | ✓ | skins=1, anims=76, meshes=15, morphs=0, tris≈6,952 | **REJECT** | As league bodies: rigged (1 skin) with 76 animation clips and 12-15 separate piece meshes — but stylised low-poly (≈5.7k-7.0k tris), outfits fused to theme, 0 morphs, no nude layer. Fails the user's quality bar and tryouts. As RECOVERY SOURCES for the 9 pieces: PASS — this is where the pieces live. (Rogue_Hooded.glb also exists in the same folder, not downloaded — variant, not one of the lost 9's sources as far as the docs show.) |
| `kaykit-character-pack-adventures/Barbarian.glb` | 3,613,268 | ✓ | skins=1, anims=76, meshes=13, morphs=0, tris≈6,543 | **REJECT** | As league bodies: rigged (1 skin) with 76 animation clips and 12-15 separate piece meshes — but stylised low-poly (≈5.7k-7.0k tris), outfits fused to theme, 0 morphs, no nude layer. Fails the user's quality bar and tryouts. As RECOVERY SOURCES for the 9 pieces: PASS — this is where the pieces live. (Rogue_Hooded.glb also exists in the same folder, not downloaded — variant, not one of the lost 9's sources as far as the docs show.) |
| `kaykit-character-pack-adventures/Mage.glb` | 3,589,240 | ✓ | skins=1, anims=76, meshes=12, morphs=0, tris≈5,683 | **REJECT** | As league bodies: rigged (1 skin) with 76 animation clips and 12-15 separate piece meshes — but stylised low-poly (≈5.7k-7.0k tris), outfits fused to theme, 0 morphs, no nude layer. Fails the user's quality bar and tryouts. As RECOVERY SOURCES for the 9 pieces: PASS — this is where the pieces live. (Rogue_Hooded.glb also exists in the same folder, not downloaded — variant, not one of the lost 9's sources as far as the docs show.) |
| `kaykit-character-pack-adventures/Rogue.glb` | 3,616,284 | ✓ | skins=1, anims=76, meshes=12, morphs=0, tris≈6,377 | **REJECT** | As league bodies: rigged (1 skin) with 76 animation clips and 12-15 separate piece meshes — but stylised low-poly (≈5.7k-7.0k tris), outfits fused to theme, 0 morphs, no nude layer. Fails the user's quality bar and tryouts. As RECOVERY SOURCES for the 9 pieces: PASS — this is where the pieces live. (Rogue_Hooded.glb also exists in the same folder, not downloaded — variant, not one of the lost 9's sources as far as the docs show.) |
## 6. Companion-file gaps (FULL_PACKAGE_RULE — recorded, not skipped)

| Gap | Applies to | Status |
|---|---|---|
| Morph targets / shape keys (0 in file) | ALL 112 recovered .glb | **MISSING** — dial layer must come from source packages (.blend / morph packs) per MORPH_STANDARD 'SOURCE FIRST'; not in this .glb set |
| Full Quaternius Standard zip (Regular/Teen bases, 20 hairstyles, texture set) | Quaternius bases | **MISSING** — itch.io $0 flow (login/browser), see §8 |
| Quaternius skin texture paint-out (bikini painted into texture) | Quaternius female | **MISSING** (fix owed, CC0 permits the edit) |
| Physics files (breast/butt/thigh, cloth, hair) | All bodies | **MISSING** — no physics companion in any recovered .glb; physics is a Godot-side build step, was never part of these files |
| KayKit split pieces (helmet, 4 tops, 4 bottoms, cape) as separate files | KayKit 9 | **MISSING as files** — sources recovered (§5), re-split job owed |
| Bannon facepaint PNGs ×3 | Bannon set | Present in XXXSL repo folder (`bannon/facepaint/`), not copied into recovery (not .glb; available on demand) |
| Cape Jones attire-2 .blend | §B (not a .glb, outside the 132 count) | Not pursued — .blend, source is the user's own project files, not a public download |

## 7. NOT FOUND in this pass

| Item | What was tried |
|---|---|
| Megami-default ×5 (garter belt, stockings, pantie, choker, gauntlets) | Searched: XXXSL repo tree (no megami folder under sources/), GitHub code search `user:mhvnsnt megami` (403 hits, all text/docs — Megami is a character in mhvnsnt/physics-playground-pwa), `user:mhvnsnt garter extension:glb` (0), `repo:mhvnsnt/XXXSL megami` (0). MORPH_STANDARD.md confirms her GLBs exist in the user's orbit ('Megami's GLBs ship no shape keys') but neither ledger doc names a folder or URL for the clothing set. **NOT FOUND — needs the builder's source folder name or the western-heart/physics-playground repo path.** |
| Vinish athletes ×4 (of 5; Gymnast recovered) | The repo docs never name the other four. The vinish.dev 'athletes' pack contains footballer, boxer, cyclist, swimmer, sprinter, basketball-player, tennis-player, baseball-player, skier, weightlifter, rugby-player — all publicly downloadable, but picking 4 would be guessing. **NOT IDENTIFIED.** |
| 3DAssets towel ×1 | Not in the XXXSL repo (only the 8 kit folders were pushed). Checked the site's own pack manifests for American Football Stadium Kit (87 assets) and Ice Hockey Arena (49 assets) — no towel in either. Site search shows several towel assets (Stage Towel, folded towel, Striped Beach Towel, Towels and Swim Kit Bag) but nothing ties any of them to the builder's pick. **NOT IDENTIFIED.** |
| Bannon extra bodies ×4 of 6 (incl. Wreck Patterson attire 2/3 + 'decoded') | box-storage holds the 2 ONYX files (§4). No Wreck Patterson .glb in box-storage's ashlane tree, clouddog-storage, or the XXXSL repo. **NOT FOUND.** |

## 8. LOGIN-GATED (named, not attempted in this pass — per task scope)

| Item | Gate |
|---|---|
| Quaternius full Standard zip + Modular Outfits (Fantasy) | itch.io $0 purchase flow — needs a live browser session (builder's BLOCKED.md in XXXSL repo documents the CSRF failure of the curl route) |
| ~44 Sketchfab girls + ~25 Sketchfab cloth parts (Ledger §D/§F) | Sketchfab account login / API token — outside the §A/§B lost set, listed for completeness |
| GTA5-Mods (Rebecca ×2, Rumi), CGTrader (Fat Female Base Mesh), RigModels/DeviantArt (DOA girls), SmutBase/Open3DLab (Tekken fan ports), RenderHub queue (33) + DeviantArt list (15) | Each needs its own free-account live-browser session per SOURCES_BLOCKED_2026-12-06.md §§3-7,10 — outside the §A/§B lost set |

## 9. Verdict summary

- **PASS:** AshLane 35, Bannon chains 4, Vinish rigid gear in repo (football helmet, football cleat, shoulder pads) — 42 files that can go straight into the slot/fit pipeline.
- **FLOOR:** Quaternius bases 2, Mint 2, Vinish jersey 1 + shorts 2 + harness 1 + jewelry 9 + smartwatches 4 + boots 12 + gloves/scarves/belts/ties 10, 3DAssets 8 — 51 files usable after named fit/rig/texture work. (42 PASS + 51 FLOOR + 19 REJECT = 112.)
- **REJECT (league):** Vinish girls 10, Gymnast 1, Queen 1, Boxer/Petra 1, KayKit characters 4 (as bodies; PASS as piece sources), ONYX 2 — 19 files. Every one fails the same gate: fused outfit, 0 morphs, no nude/bikini/swap layer (ONYX also unrigged). Per SORTING_RULE they are crowd/NPC/clothed-team material, not league players — which is a statement about the files, not about whether they were worth recovering: several are named roster girls' only copies.
- **The gate's real headline:** not one recovered body passes MORPH_STANDARD as shipped, because the morph/dial layer is missing from the entire .glb set (§6). Getting bodies to PASS means recovering/building the dial layer from source packages — that, not more downloads, is the next job.
