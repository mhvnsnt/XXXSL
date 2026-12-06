# XXXSL parts-assets hunt — Marquis's own repos (Dec 6, 2026)

**Scope:** reusable clothing / gear / accessory assets for XXXSL kits (all 13 teams).
Searched via the connected GitHub account (mhvnsnt) — repo listings + file reads.
Every path below was actually seen in a listing or read. Nothing is claimed from memory.

**Label corrections (Marquis, Dec 6, 2026):**
1. The WWE files are labeled **"2k26"**, NOT "2j26" — "2j26" was a typo in the original brief.
2. The files are labeled **"WWE 2k26" OR "WWE 2k"** — searched for `2k26`, `WWE 2k26`, `WWE 2k`, `WWE`, `2k`, plus `Def Jam` and `Tekken`.

**Headline finding — read this first:** the files labeled **"2k26" are NOT Marquis-made meshes**.
`mhvnsnt/WWE-2k-repo` is the commercial WWE 2K26/2K25 game itself: FitGirl repack bins
(`fg-01/02/03.bin`, 61.9 + 27.9 + 25.6 GB), extracted 2K26 `.cak` archives, the
`WWE2K26_x64.exe` split into 25 MB parts, and the CAK toolchain (AuroraForge).
Same content is mirrored in `mhvnsnt/Bannon` under `2k26-raw/` (same `extracted/2k26` +
`extracted/fg04` layout, verified). **Commercial game rip — NOT usable as kit parts.**
The only "2k26" files that are Marquis's own work are the *indexes/catalogs* built
around the commercial files (CAW catalogs, CAS-screen JSONs, retarget scripts) and
one retarget (`assets/retargeted-2k26rig/cain_elias_2k26rig.glb` split parts — original
Cain Elias mesh retargeted ONTO the commercial 2K26 rig; mixed provenance, see Bannon).

**What IS usable (owner-made / CC0):** the AshLane part set (hair, gloves, boots,
masks, hoods, wristbands, rigged chains — in both `western-heart` and `Bannon`),
Cape Jones attire-2 pieces (15 owner-built pieces in one `.blend`), Bannon's original
character GLBs with baked attire variants (136 GLBs), Tripo-generated BANNON / MAIME /
Onyx / Cody models, CC0 Quaternius hair, and XXXSL's own kit *textures* — which are
documented with SHA-256 checksums but **are NOT in the repo** (only READMEs; see XXXSL).

**What is NOT usable (commercial rips — named plainly):** everything from WWE 2K26 /
2K25 / 2K22 / 2K19 (FitGirl bins, `.cak`, `.pac`, per-superstar dirs), WWF No Mercy
(AKI/THQ, N64 2000), WWE WrestleMania XIX (Yuke's/THQ, GameCube 2003), Tekken 7
(Bandai Namco — incl. `SK_CH_*` skeletal-mesh GLBs), Def Jam: Fight for NY (EA —
ISO is a GitHub Release only, no meshes in any repo), DOA4 (Koei Tecmo), SoulCalibur
movesets are data, not meshes.

**Repo census:** 175 repos under `mhvnsnt` (verified: search page 1 = 100 + page 2 = 75,
175 unique). No 429 / rate-limit errors hit. Limits: GitHub directory listings cap at
1,000 entries (hit on `no-mercy/models/unlabeled/`); files over ~1 MB cannot be
displayed by the file tool (`western-heart/customization/PARTS-REGISTRY.json`,
1,139,136 bytes — counts below come from its audited companion doc instead).
A blobless `git clone` of western-heart / cape-jones / God-Molecule-Show-Studio stalled
(~30 min, killed); all trees below come from API directory walks instead, so full
recursive trees for those three were NOT obtained — only targeted directory listings.

**Code-search results (content search only — does NOT index filenames or binaries):**
- `2k26 user:mhvnsnt` → 0 hits. `extension:fbx` / `extension:glb` → 0 hits (binaries unindexed).
- `WWE 2k user:mhvnsnt` → 15 hits, all in `mhvnsnt/physics-playground-pwa` docs.
- `WWE user:mhvnsnt` → 59 hits, almost all in `physics-playground-pwa` docs.
- `Tekken user:mhvnsnt` → 119 hits (100 shown), almost all in `physics-playground-pwa` docs.
- `Def Jam user:mhvnsnt` → 38 hits, almost all in `physics-playground-pwa` docs.

---

## 1. mhvnsnt/WWE-2k-repo (PRIVATE) — commercial WWE 2K26/2K25 archive. NOT usable.

| Path | Format / size | Part | Usable? |
|---|---|---|---|
| `2k26-raw/extracted/2k26/bakedfile02.cak` | .cak, 5,298,173 B | Extracted commercial 2K26 archive | NO — commercial rip |
| `2k26-raw/extracted/2k26/bakedfile50.cak` | .cak, 6,408 B | Extracted commercial 2K26 archive | NO — commercial rip |
| `2k26-raw/extracted/2k26/caks-bf02-bf50-manifest.tsv` | .tsv, 467 B | Manifest for the two .caks | NO (index of rip) |
| `2k26-raw/extracted/fg04/WWE2K26_x64.exe.part000` … `.part028` | .exe parts, 25,000,000 B each (last 8,933,592 B) | The commercial game's exe, split | NO — commercial rip |
| `2k26-raw/extracted/fg04/DenuvOwO_SRC_V4.rar` | .rar, 10,997,938 B | Denuvo-related source archive | NO — commercial rip |
| `2k26-raw/extracted/fg04/MANIFEST.fg04.tsv` | .tsv, 3,985 B | Manifest | NO |
| `2k26-raw/downloads/2k26fg/WWE 2K26 [FitGirl HV Repack]/fg-01.bin` (+ fg-02, fg-03) | .bin, 61.9 / 27.9 / 25.6 GB, split into 626 + 282 + 259 × 99 MB pieces | FitGirl repack of commercial WWE 2K26 | NO — commercial rip |
| `2k26-raw/tools/` (1,527 files) incl. AuroraForge tarball | tools | CAK toolchain for the commercial game | NO (tooling for rip) |
| `2k26-raw/INVENTORY.md`, `MANIFEST.tsv`, `PIECES.sha256`, `reassemble.py` / `.sh`, `SPARSE_CHECKOUT.md` | docs/scripts | Archive inventory + reassembly | Index only |
| `assets/reference/wwe2k26/` | dir | Reference dir (contents not enumerated) | Unknown |
| `assets/2k19-packs` | — | 2K19 `.pac` sources, 2.05 GB, 1,181 files — **open PR #1, NOT merged** | NO — commercial rip |
| `tools/2k22-cak/`, `tools/auroraforge-nt100-2.2.25/`, `tools/cakeview/`, `tools/vcmodel/`, `tools/animit/`, `tools/backporter/`, `tools/portit/`, `tools/stringdb-cryptor/` | dirs + `tools/HANDOFF-2K26-TOOLING.md` | CAK tooling | NO (tooling) |
| `docs/lane-records/`, `docs/mdickie-180-dll/`, `docs/mdickie-181-dump/` | dirs | Lane records / MDickie dumps | Docs |

Provenance (repo's own words, `README.md`): "Mars's WWE 2K26 / 2K25 raw source files — the
complete FitGirl repack bins, the extracted 2K26 subsets, the CAK toolchain, and the torrent
files — kept in the repo in ≤100 MB pieces… This repo is ~119 GB." `HANDOFF.md` (2026-11-22):
"a source-material repo — it holds the real files that the game repos tear down… Every file
traceable to the real game." Feeds Bannon's 2K26 integration (PR #347: "Toxin on the real 2K26
rig, 158 inverted skeletons repaired") and Western Heart movesets.

## 2. mhvnsnt/wwe-wrestler-models (PRIVATE) — No Mercy + WrestleMania XIX rips. NOT usable.

README's own words: "Wrestler 3D models reverse-engineered from two classic wrestling games…
These models are study/teardown material… They remain the property of their respective
copyright holders." Sources: WWF No Mercy (N64, 2000, AKI/THQ) and WWE WrestleMania XIX
(GameCube, 2003, Yuke's/THQ). **Commercial rips — NOT usable as kit parts**, but the
inventory below is exact, since the "attire parts" claim needs correcting (see manifest note).

| Path | Format / size | Part | Usable? |
|---|---|---|---|
| `wmxix/wrestlers/000/` … (dirs `000`–`110` seen; README: 126 wrestler OBJs, 78 populated slots of 111) e.g. `wmxix/wrestlers/000/000_0.obj` | .obj, 19,859 B (sample) | Full wrestler mesh, YOBJ-extracted, 70-bone skeleton decoded separately | NO — WMXIX rip |
| `wmxix/EXTRACTION-MANIFEST.txt` | .txt, 11,583 B | Extraction notes | Index only |
| `no-mercy/models/attire_parts/model_12BA.obj` + `.vc` | .obj 2,134 B + vertex-color sidecar | **The ONLY file in attire_parts/** (README says "1 attire mesh") | NO — No Mercy rip |
| `no-mercy/models/body_parts/model_10F6.obj` … (220 CAW body parts; samples `model_10F6`–`model_1109`, ~1–2 KB each) + `.vc` sidecars | .obj + .vc | CAW body parts | NO — No Mercy rip |
| `no-mercy/models/face/model_13E8.obj` … (48 face/hair meshes; samples `model_13E8`–`model_140B`, ~2 KB each) + `.vc` | .obj + .vc | Face / hair meshes | NO — No Mercy rip |
| `no-mercy/models/unlabeled/model_001C.obj` … (listing capped at 1,000 entries; README: 2,431 meshes) + `.vc` | .obj ~1.7 KB each + .vc | See manifest note below | NO — No Mercy rip |
| `no-mercy/models/manifest.json` | .json, 769,672 B | Maps 3,570 models to file ID + label | Index only |
| `tools/wmxix/`, `tools/no-mercy/` | dirs | YOBJ / AKI extraction tools | Tooling |
| `tools/partposer/creation-suite.html`, `partposer.html`, `README.md` | .html | Part-posing tool UI | Tooling |
| `tools/tripo-pull/tripo-pull.py`, `README.md` | .py | Tripo model pull script | Tooling |

**Manifest correction (verified by reading `no-mercy/models/manifest.json`, 3,570 entries):**
2,421 of 3,570 models are UNLABELED, and the labeled ones are mostly arena / backstage /
stage / crowd geometry (`[Arena]`, `[Backstage]`, `[Stage]`, `[Weapon]`, `[Lobby]`).
Attire-keyword hits across all labels: belt 11 (all "(belt over shoulder)"), bra 7,
shirt 7, short 14, pad 3. The README's "2,431 wrestler attire meshes (belts, gear,
clothing pieces)" is **not supported by the manifest labels** — do not count the
unlabeled pile as attire parts. The meshes are also tiny (sample: 34 verts / 32 faces).

## 3. mhvnsnt/Bannon (PRIVATE) — biggest usable pool: originals + AshLane parts + 2K26 mirror

### 3a. Original character GLBs — USABLE (whole-body models with baked attire variants)

`assets/models/` — 136 `.glb` files (161 entries total). Attire variants are baked into
full-body exports, not separated parts. `_repaired` = repaired duplicate of the same variant.

| Path pattern | Format | Part / variant | Usable? |
|---|---|---|---|
| `assets/models/BANNON.glb`, `BANNON_muscular[_rig28\|_rigready\|_skinned].glb`, `BANNON_repaired.glb`, `BANNON_rigged.glb` (4,203,544 B) | .glb | Bannon, incl. rigged / rig-ready / skinned | YES — original |
| `assets/models/BRUTUS[.glb\|_repaired.glb]`, `AARON_RUBEN.glb`, `ATLAS_VANCE_rigged.glb` | .glb | Brutus / Aaron Ruben / Atlas Vance | YES — original |
| `assets/models/CAIN_ELIAS_gear\|_ring\|_godwithin\|_snakeskin[.glb\|_repaired.glb]` | .glb | Cain Elias gear / ring / godwithin / snakeskin attires | YES — original |
| `assets/models/CODY_gear[_rig28\|_rigready\|_skinned(_fixed)].glb`, `CODY_sober\|_stressed[.glb\|_repaired.glb]` | .glb | Cody wrestling gear / sober / stressed | YES — original |
| `assets/models/ONYX_corset\|_straightjacket\|_street[.glb\|_repaired\|_rig28\|_rigready\|_skinned.glb]` | .glb | Onyx corset / straightjacket / street outfits | YES — original |
| `assets/models/TRIPLE_XXX_suit\|_tights\|_trunks[.glb\|_repaired.glb]` | .glb | Triple XXX suit / tights / trunks | YES — original |
| `assets/models/WRECK_PATTERSON_attire2\|_attire3\|_godwithin[.glb\|_repaired.glb]` | .glb | Wreck Patterson attires 2 / 3 / godwithin | YES — original |
| `assets/models/JAGER_coat\|_beard[.glb\|_repaired.glb]`, `PABLO_blackreign\|_goldenbull[.glb\|_repaired.glb]`, `MASTER_SENSEI_rose[.glb\|_repaired.glb]`, `CIPHER_feral[_v2]\|_minion[.glb]`, `EDWIN_KENNEDY_unchained[_v2\|_rig28].glb`, `TITAN_white[_v2].glb`, `STATIC_alt.glb`, `MAIME_tattered.glb`, `STICKUP_HQ.glb` (83,837,680 B), `SOMBRA_NEGRA.glb` (21,181,932 B), `TARZANIAN_DEVIL_dec[_rig28\|_skinned].glb` | .glb | More original fighters / attire variants | YES — original |
| `assets/models/wrestler_base.glb`, `wrestler_base_rig28.glb`, `xbot.glb`, `GOLEM_rigged.glb`, `KAGE_rigged.glb`, `MORTUS_rigged.glb`, `O_GODD_DAMME_rigged.glb`, `PERK_SPANGLED_rigged.glb`, `RONIN_rigged.glb`, `STONE_CORE_rigged.glb`, `WILDEBEEST_rigged.glb`, `ZEPHYR_rigged.glb` | .glb | Base / rigged bodies | YES — original |
| `assets/models/ATTIRE_ORDER_RULE.md` | .md, 12,288 B | Attire ordering rule doc | Doc |
| `assets/models/2k19/`, `2k20/`, `2k22/`, `2k23/`, `2k24/`, `2k25/`, `2k26/` (per-superstar dirs, e.g. `2k26/aj_styles/`, `2k26/alexa_bliss_2019/`, `2k26/air_jordan/`) | dirs | Per-WWE-superstar 2K model dirs | NO — commercial 2K rips |

### 3b. Tripo 3D models — USABLE except the named WWE 2K22 / PS2 rips

`models/Models tripo3d/` — 37 files. Tripo-generated originals are usable; the WWE ones are rips.

| Path | Format / size | Part | Usable? |
|---|---|---|---|
| `models/Models tripo3d/BANNON_alt_rigready (1).glb` (3,341,060 B), `BANNON_masked_rigready.glb`, `BANNON_v1_clean.glb`, `BANNON_v1_rigready.glb`, `BANNON_v2_split.glb`, `BANNON_v3_split.glb` | .glb | Bannon Tripo variants (rig-ready / split) | YES — Tripo original |
| `models/Models tripo3d/MAIME_v1_clean\|_v1_rigready\|_v2_rigready\|_v2_split\|_v3_rigready\|_v3_split\|_v4_rigready\|_v4_split.glb` | .glb | Maime Tripo variants | YES — Tripo original |
| `models/Models tripo3d/cody sober.glb` (61,274,952 B), `codystressedamdcoked.glb`, `codywrestlinggear1.glb` (61,229,252 B) | .glb | Cody sober / stressed / wrestling gear | YES — Tripo original |
| `models/Models tripo3d/onyxcholafacepaintans spiked bodysuit.glb`, `onyxcorsetandvamppaint.glb`, `onyxstraightjacketskirt.glb` (64,732,348 B), `onyxstreetgear.glb` (61,531,888 B) | .glb | Onyx spiked bodysuit / corset + vamp paint / straightjacket skirt / street gear | YES — Tripo original |
| `models/Models tripo3d/crash_dummy.glb`, `mma_octagon.glb`, `mma_octagon (1).glb`, `330f70aa-1686-4807-85b9-2138fd29f7bc.glb`, `cfa62ce5-4acd-4f1a-b04b-0a2d892fa2d1.glb` | .glb | Crash dummy / octagon / UUID-named Tripo models | YES — Tripo original |
| `models/Models tripo3d/BANNON_alt_rigready.glb` | .glb, **0 bytes** | Empty placeholder file | NO — empty |
| `models/Models tripo3d/wwe-rhea_ripley_2k22.glb` (19,290,360 B), `wwe_brock_lesnar_2k22.glb`, `wwe_damian_priest_2k22.glb` (24,722,844 B), `wwe_goldberg_2k22.glb`, `wwe_michael_cole_2k22.glb`, `wwe_zombie__referee_2k22.glb`, `wwe2k22_announcer_desk.glb`, `wwe_wrestling_ring.glb`, `john_cena_svr_2006_-_ps2.glb` (464,812 B) | .glb | WWE 2K22 / SvR 2006 character + ring/desk rips | NO — commercial rips |

### 3c. Customizer parts (AshLane mirror) — USABLE

`assets/customizer/` mirrors the Western Heart AshLane set exactly (same files/sizes).
See §4 for attach bones / provenance. Full list:

| Path | Format | Part |
|---|---|---|
| `assets/customizer/chains/chain_bannon_piece_rigged.glb`, `chain_diamond_ice_rigged.glb`, `chain_gold_ashlane_rigged.glb`, `chain_wizard_gang_rigged.glb`, `manifest.json` | .glb (286–764 KB) | Rigged neck chains / jewelry |
| `assets/customizer/facepaint/base-soft.png`, `brow-slash.png`, `cracks.png`, `dots.png`, `eye-band.png`, `eye-sockets.png`, `grin.png`, `jaw-shade.png`, `skull-nose.png`, `stitches.png`, `stripes.png`, `teardrop.png` | .png | Face-paint textures |
| `assets/customizer/footwear/sneaker_high_L|R.glb`, `sneaker_low_L|R.glb`, `theory_boot_L|R.glb`, `wrestling_boot_L|R.glb`, `manifest.json` | .glb | Sneakers / boots (incl. wrestling boots) |
| `assets/customizer/gloves/boxing_L|R.glb`, `mma_L|R.glb`, `opera_theory_L|R.glb`, `street_L|R.glb`, `manifest.json` | .glb | Boxing / MMA / opera / street gloves |
| `assets/customizer/hair/hair_echo_long_green.glb`, `hair_hollow_long_black.glb`, `hair_static_blond_beard.glb`, `hair_theory_locs_beads.glb`, `hair_theory_locs_pinned.glb`, `manifest.json` | .glb | Hair (long green/black, blond+beard, locs) |
| `assets/customizer/hoods/hood_purple_robe.glb`, `hood_purple_robe_dark.glb`, `manifest.json` | .glb | Hoods |
| `assets/customizer/masks/mask_bandana_black|camo|red.glb`, `mask_hollow_superdragon.glb`, `mask_luchador_azul|crimson|sombra.glb`, `manifest.json` | .glb | Bandanas / luchador masks / superdragon mask |
| `assets/customizer/wristbands/pad_L|R.glb`, `sweatband_L|R.glb`, `wrap_L|R.glb`, `manifest.json` | .glb | Wrist pads / sweatbands / wraps |

### 3d. Bannon — other (attire systems, 2K26 mirror, ring, catalogs)

| Path | Format | What | Usable? |
|---|---|---|---|
| `2k26-raw/extracted/2k26/`, `2k26-raw/extracted/fg04/` | dirs | Same layout as WWE-2k-repo §1 (verified same two subdirs) | NO — commercial rip |
| `assets/retargeted-2k26rig/cain_elias_2k26rig.glb.part00` … `.part24` (seen; 2,097,152 B each) | split .glb parts | Cain Elias retargeted onto the commercial 2K26 rig | MIXED — own mesh, commercial rig |
| `assets/ring/bannon_ring.glb` (817,952 B), `bannon_mat_fire.png`, `bannon_mat_logo.png` | .glb + .png | Bannon wrestling ring + mat textures | YES — original |
| `assets/characters/<fighter>/` (awa_pop, bruno, buffalo_bill, cain_elias, cody_callahan, pantera, …) + `CHARACTER_IMPORT_LOG.md` | dirs | Per-fighter character dirs | Check per fighter |
| `assets/creation/caw-templates-2k26.json`, `wwe2k26-caw-catalog.json`, `wwe2k26-cas-screens.json`, `wwe2k26-body-morphs.json`, `2k19-cnct-slots.json`, `nm-2k19-caw-parts.json`, `nm-caw-categories.json`, `nm-default-costumes.json`, `nomercy-mesh-pool-index.json`, `wmxix-caw-catalog.tsv`, `wmxix-caw-index.json`, `bannon-creation-parts-other-games.json`, `casbodyadjustments_rows.json`, `morph-taxonomy.json` + `beards/`, `face-paint/`, `morphs/`, `thumbs/`, `western-heart/` | .json/.tsv | CAW / creation-suite catalogs + indexes (2K26 / 2K19 / No Mercy / WMXIX sourced) | Catalogs only (indexes of commercial parts) |
| `bannon-cas-parts/bannon-cas-parts.js` (+ test) | .js | CAS parts code | Code |
| `bannon-cas-swap/bannon-cas-swap.js`, `BANNON_CAS_SWAP.md` | .js/.md | CAS swap system | Code |
| `bannon-caw-infinite/bannon-caw-infinite.js` (+ .md) | .js | CAW-infinite system | Code |
| `customization/parts/no-mercy/faces/` | dir | No Mercy faces mirror | NO — rip |
| `BlenderGoodies/CharaterAndRig.blend` (4,321,956 B), `rig_tools_3.67.12.zip`, `COPYING.txt`, `LICENSE.md` | .blend/.zip | Character + rig blend + rig tools | Check license before use |
| `assets/2k19-packs/entrance-orig.zip.part00` … (25,000,000 B each) | split .zip | 2K19 entrance pack | NO — commercial rip |
| `assets/mdickie_extracted/*_catalog.json` | .json | MDickie extraction catalogs | Catalogs only |
| `animation_bridge/bannon-retarget-bridge.ts`, `retarget.ts`, `SOURCE_REGISTRY.json` | .ts/.json | Retarget bridge (code) | Code |

---

## 4. mhvnsnt/western-heart (PUBLIC) — AshLane parts (USABLE) + huge parts catalogs + Tekken 7 teardown (NOT usable)

### 4a. AshLane parts — USABLE, owner-made (the single best reusable kit-part pool)

Provenance (`customization/parts/ashlane/README.md`): "Owner's own assemblies. Hair parts
derived from Quaternius CC0 packs (recolored); chains/masks/boots are owner-made."
Mined 2026-10-22 from the owner's `AshLane-prototype` (`public/models/`). Same files are
mirrored in Bannon `assets/customizer/` (§3c). Attach bones/sockets are in each
`manifest.json`; hair attaches to `mixamorig:Head` scale 1.0; chains are skinned to
Neck/Spine2 and ship ~8× oversize (consumer rebinds + bakes the manifest `scale`).

| Path | Format / size | Part / slot | Rig / attach |
|---|---|---|---|
| `customization/parts/ashlane/hair/hair_echo_long_green.glb` (179,964 B) | .glb | Hair, long green | `mixamorig:Head`, scale 1.0 |
| `customization/parts/ashlane/hair/hair_hollow_long_black.glb` (179,984 B) | .glb | Hair, long black | `mixamorig:Head` |
| `customization/parts/ashlane/hair/hair_static_blond_beard.glb` (218,480 B) | .glb | Blond hair + beard | `mixamorig:Head` |
| `customization/parts/ashlane/hair/hair_theory_locs_beads.glb` (1,309,136 B) | .glb | Locs with beads | `mixamorig:Head` |
| `customization/parts/ashlane/hair/hair_theory_locs_pinned.glb` (67,768 B) | .glb | Pinned locs | `mixamorig:Head` |
| `customization/parts/ashlane/gloves/boxing_L.glb` + `boxing_R.glb` (14,964 / 14,968 B) | .glb | Boxing gloves L/R | Hand bones |
| `customization/parts/ashlane/gloves/mma_L.glb` + `mma_R.glb` (24,816 B each) | .glb | MMA gloves L/R | Hand bones |
| `customization/parts/ashlane/gloves/opera_theory_L.glb` + `opera_theory_R.glb` (40,056 / 40,088 B) | .glb | Opera/theory gloves L/R | Hand bones |
| `customization/parts/ashlane/gloves/street_L.glb` (+ `street_R.glb`) (23,712 B) | .glb | Street gloves L/R | Hand bones |
| `customization/parts/ashlane/footwear/sneaker_high_L|R.glb` (53,636 / 53,604 B) | .glb | High sneakers | Shoe / foot bone |
| `customization/parts/ashlane/footwear/sneaker_low_L|R.glb` (50,612 / 50,580 B) | .glb | Low sneakers | Shoe / foot bone |
| `customization/parts/ashlane/footwear/theory_boot_L|R.glb` (27,556 / 27,524 B) | .glb | Theory boots | Shoe / foot bone |
| `customization/parts/ashlane/footwear/wrestling_boot_L.glb` (+ `wrestling_boot_R.glb`) (44,044 B) | .glb | **Wrestling boots** | Shoe / foot bone |
| `customization/parts/ashlane/masks/mask_bandana_black\|camo\|red.glb` (113,956 / 146,140 / 113,952 B) | .glb | Bandana masks ×3 | Head |
| `customization/parts/ashlane/masks/mask_hollow_superdragon.glb` (691,864 B) | .glb | Superdragon mask | Head |
| `customization/parts/ashlane/masks/mask_luchador_azul\|crimson\|sombra.glb` (569,740 / 569,760 / 571,964 B) | .glb | Luchador masks ×3 | Head |
| `customization/parts/ashlane/hoods/hood_purple_robe.glb`, `hood_purple_robe_dark.glb` (406,232 / 406,260 B) | .glb | Purple robe hoods ×2 | Head |
| `customization/parts/ashlane/wristbands/pad_L|R.glb` (9,084 / 9,100 B) | .glb | Wrist pads | Wrist / forearm |
| `customization/parts/ashlane/wristbands/sweatband_L|R.glb` (4,200 / 4,216 B) | .glb | Sweatbands | Wrist / forearm |
| `customization/parts/ashlane/wristbands/wrap_L|R.glb` (19,636 / 19,652 B) | .glb | Wrist wraps | Wrist / forearm |
| `customization/parts/ashlane/accessories/chain_bannon_piece_rigged.glb` (764,384 B) | .glb | Rigged chain — Bannon piece | Neck/Spine2 (skinned) |
| `customization/parts/ashlane/accessories/chain_diamond_ice_rigged.glb` (428,536 B) | .glb | Rigged chain — diamond ice | Neck/Spine2 (skinned) |
| `customization/parts/ashlane/accessories/chain_gold_ashlane_rigged.glb` (286,652 B) | .glb | Rigged chain — gold AshLane | Neck/Spine2 (skinned) |
| `customization/parts/ashlane/accessories/chain_wizard_gang_rigged.glb` (431,532 B) | .glb | Rigged chain — wizard gang | Neck/Spine2 (skinned) |
| `customization/parts/ashlane/*/manifest.json` + `hair/FIT_NOTES.md`, `masks/FIT_NOTES.md`, `hoods/FIT_NOTES.md` | .json/.md | Per-slot attach specs + fit notes | Docs |
| `customization/parts/accessories/chains/chain_bannon_piece.glb` + `_rigged.glb`, `chain_diamond_ice.glb` + `_rigged.glb`, `chain_gold_ashlane.glb` + `_rigged.glb`, `cassian_gold.png`, `MANIFEST.json` | .glb + .png | Unrigged + rigged chain copies + texture | Neck chains / jewelry |
| `customization/parts/headwear/frog-hat/frog-hat.glb` (177,332 B) | .glb | Frog hat | Headwear |
| `customization/parts/masks/bannon-mask/model.glb` (59,445,008 B) | .glb | Bannon mask (very large) | Mask |
| `customization/parts/superhero/batgirl/batgirl-domino-mask.glb` (111,304 B), `batgirl-gauntlets.glb` (16,600 B) | .glb | Batgirl domino mask + gauntlets (fan-made style; `superhero/spaceghost/`, `superhero/spidergirl/` dirs exist but contents not verified) | Mask / gauntlets |
| `customization/parts/hair/cc0/` + `customization/parts/hair/quaternius/` (same 8 glTFs in each): `Eyebrows_Female.gltf`, `Eyebrows_Regular.gltf`, `Hair_Beard.gltf`, `Hair_Buns.gltf`, `Hair_Buzzed.gltf`, `Hair_BuzzedFemale.gltf`, `Hair_Long.gltf`, `Hair_SimpleParted.gltf` (+ `.bin` sidecars) | .gltf + .bin | CC0 hair / eyebrows (Quaternius) | YES — CC0 |
| `assets/characters/quaternius/` — same 8 hair/eyebrow `.glb` files + `QUATERNIUS_LICENSE_CC0.txt` + `QUATERNIUS_MANIFEST.md` | .glb | CC0 hair / eyebrows, GLB form | YES — CC0 |
| `customization/parts/ashlane/README.md` | .md | Provenance + slot/attach table (quoted above) | Doc |

**Gap note — what AshLane does NOT cover:** no helmets, no shoulder pads, no jerseys,
no belts/harnesses/garters, no jewelry beyond the 4 chains, no boots beyond the 4
footwear styles. The XXXSL gear gap (helmets / pads / gloves / boots as league gear)
is only partly closed: gloves ✓ (boxing/MMA), wrestling boots ✓ (one style), everything
else still missing.

### 4b. Parts catalogs / attire system (indexes + specs — the system design, mostly name-only rows)

Audited counts (`customization/PARTS-STATUS-2026-11-02.md`, 2026-11-02 — supersedes older
4,523 / 7,920 brief figures): suite catalog
`customization/creation-suite-ui/data/parts-catalog.json` = **7,424 entries**; create-fighter
index `customization/create-fighter/data/PARTS-INDEX.json` = **7,960 entries**. But most rows
are **pending = name-only, no geometry**: hair 332 entries (only 17 with a `.glb`);
clothing 2,345 (755 with a `.glb`, mostly textures; upper body 1,174/1,175 pending,
lower body 330/330 pending, shoes 50/50 pending, gloves 48/48 pending);
accessories 2,891 (976 with a `.glb`, "almost entirely pending Def Jam POINTS-topology
conversions, not usable meshes"); tattoos 0 entries; scars 0; eyes 16 (only 3 real meshes);
glasses/eyewear 0; Def Jam conversion pass owed: 2,624 entries, 100% pending.
**Do not cite 7,424 / 7,960 as usable parts — they are catalog rows, not meshes.**

| Path | Format / size | What |
|---|---|---|
| `customization/PARTS-REGISTRY.json` | .json, 1,139,136 B | Master parts registry (too large for the file tool to display; counts above come from PARTS-STATUS) |
| `customization/PARTS-CLOTHING-SYSTEM-SPEC.md` (29,042 B), `PARTS-STATUS-2026-11-02.md`, `CUSTOMIZATION-FILES-INDEX.json` (152,634 B), `CUSTOMIZATION-JSON-SCHEMA.md`, `SYSTEMS-WIRING.md`, `UNIFIED-UI-SPEC.md`, `CREATION-SUITE-ORDER-2026-11-01.md`, `DEFJAM-CAW-WIRING.md`, `HAIR-WIRING-STATUS-2026-11-08.md` | .md/.json | Attire/creation-suite system specs (WWE layer system + Tekken slot system hybrid; per-item delete/hide/swap/recolor/material/reposition/layer ops) |
| `customization/parts/PARTS-INDEX.json` (812,809 B) | .json | Parts index |
| `customization/parts/wmxix/CATALOG.json` (879,695 B), `PARTS-INDEX.jsonl` (561,245 B) + subdirs `accessories/`, `gears/`, `gloves/`, `hair/`, `lower_body/`, `upper_body/`, `shoes/`, `faces/`, `textures/`, `colors/` (each split `man/` / `woman/`) | .json + dirs | WMXIX parts catalog/index (leaf file contents NOT verified in this hunt — catalog only as far as verified) |
| `customization/parts/no-mercy/CATALOG.json` (423,627 B), `manifest.json` (769,672 B), `conversion-report.json`, `WORKLOG.md` + `glb/attire_parts|body_parts|face|weapon/` dirs | .json + dirs | No Mercy converted-GLB dirs (contents not enumerated; source is the AKI rip) |
| `customization/parts/defjam/CATALOG.json` (1,141,534 B), `PARTS-INDEX.json` (884,429 B) | .json | Def Jam parts catalog/index — POINTS topology, no meshes (per PARTS-STATUS) |
| `customization/parts/tekken7/CATALOG.json` (86,707 B), `README.md`, `T7-CUSTOMIZATION-PARTS-SURVEY-2026-10-21.md` + `face_hair/`, `full_head/`, `hair/` (31 per-character dirs: `arb-har-1p`, `asa-har-1p`, `ask-har-1p`, `bob-har-1p`, …) | .json/.md + dirs | Tekken 7 customization catalog (commercial source) |
| `customization/parts/tekken/MANIFEST.json`, `PARTS-INDEX.json`, `tekken6-item-catalog.json`, `tekken6-item-names.json` (824,939 B), `tekken7-slot-catalog.json`, `ttt2-slot-catalog.json`, `TEKKEN6-ITEM-TABLE-SEARCH-2026-10-20.md` | .json/.md | Tekken 6 / 7 / TTT2 item tables + slot catalogs (indexes, not meshes) |
| `customization/parts/doa/DOA-WARDROBE-SYSTEM.md`, `GAP.md`, `manifest.json` (207 B) | .md/.json | **DOA parts: manifest says "No part files extracted yet", `parts: []`** |
| `customization/parts-converted/CATALOG.json` (1,110,433 B), `convert-log.jsonl`, `wmxix-conversion-report.json`, `contact-sheet-nm.png`, `contact-sheet-wmxix-textures.png` + `defjam/`, `no-mercy/`, `wmxix-textures/` dirs | .json/.png | Conversion logs/reports for the commercial rips |
| `customization/region-sources.json`, `build_parts_index.py`, `build_roster_attires.py`, `build_suite_catalog.py`, `build_suite_parts_index.py`, `extract_caw_parts.py` | .json/.py | Index builders / extractors |
| `customization/parts/eyes/`, `parts/baek-eyes/`, `parts/jin-eyes/`, `parts/lili-eyes/`, `parts/pantera-eyes/`, `parts/zafina-eyes/`, `parts/megami-*/`, `parts/mariposa-*/`, `parts/silvertongue-default/`, `parts/kaykit-adventurers/`, `parts/dxmmii-patchwork/`, `parts/base/`, `parts/tekken5/`, `parts/tekken6/` | dirs | Eye / default-outfit / KayKit part dirs (contents not enumerated) |
| `customization/body-morphs/`, `collision/`, `decal-library/`, `eye-library/`, `face-morphs/`, `face-measure/`, `reskin-library/`, `templates/`, `tweak-kits/`, `wwe2k-caw/` | dirs | Morph / decal / eye / template libraries |

**DOA4 fullbody GLBs — UNVERIFIED location:** PARTS-STATUS claims "DOA4 fullbody
(272/272 real GLBs)", but `customization/parts/doa/` holds zero part files and I did not
enumerate 272 GLBs anywhere. What I did verify: `teardown/dead-or-alive-4/models/`
contains `chrone-pkg00-assembled-v1.glb` (1,794,028 B) + `bass-armstrong/`, `triangulated/`,
`vertex-buffers/` dirs, plus teardown docs (`GLB-REPAIR-2026-10-20.md`,
`MODELS-ANIMATIONS.md`, `PHASE3/4` findings). DOA4 is a commercial game (Koei Tecmo) —
even if the 272 GLBs exist, they are rips, NOT usable.

### 4c. Tekken 7 parity work + roster attires + move data (commercial source — docs/data, not reusable meshes)

| Path | Format | What |
|---|---|---|
| `teardown/tekken7/T7-BASES-REPORT-2026-11-09.md`, `T7-STEAM-EXTRACTION.md`, `TEKKEN7-ROSTER-COVERAGE.md`, `TEKKEN7-ROSTER-MAPPING.md`, `extraction-manifest.json` (472,225 B), `facepaint-reference.json`, `tekken-model-catalog.md`, `tekken-missing4-catalog.md`, `tekken-model-pull-all.md` | .md/.json | Tekken 7 teardown: roster coverage/mapping, extraction manifest, face-paint ref |
| `teardown/tekken7/asuka-kazama/MANIFEST.json` + `face/` `hair/` `lower/` `upper/`; e.g. `teardown/tekken7/asuka-kazama/upper/SK_CH_ask_bdu_1p.glb` (1,642,812 B), `SK_CH_ask_bdu_1p_A.glb`, `SK_CH_ask_bdu_1p_B.glb` | .glb | **Tekken 7 skeletal-mesh GLBs (commercial Bandai Namco rip)** — NOT usable |
| `teardown/tekken7/<eddy-gordo\|josie-rizal\|julia-chang\|king\|lili-rochefort\|ling-xiaoyu\|negan\|steve-fox>/`, `models/king-variants/` (+ `KING-VARIANTS-INDEX.md`, `archive-org/` `deviantart/` `open3dlab/` `rigmodels/` `sfmlab/` `tekken6-psp/`), `motion/`, `rigging-reference/`, `arenas/`, `ui/`, `tools/`, `_shared/` | dirs | Per-character Tekken 7 teardown dirs (commercial) |
| `teardown/TEKKEN-TEARDOWN-SPEC.md` (118,665 B), `TEARDOWN-PART-A-TEKKEN-MODES.md`, `TEARDOWN-PART-E-WIREABLE-INVENTORY.md` (80,324 B), `TEKKEN-CUSTOMIZATION-EXTRACTION-REPORT.md`, `TEARDOWN-COVERAGE-MATRIX.md`, `TEARDOWN-STATUS.md` | .md | Tekken teardown specs / coverage |
| `teardown/wwe-2k/`, `teardown/wwe2k19/`, `teardown/wwe2k20/`, `teardown/wwe2k22/`, `teardown/tekken7-steam/`, `teardown/tekken8/`, `teardown/tekken3|5|6/`, `teardown/wwf-no-mercy/`, `teardown/wwe-wrestlemania-xix/`, `teardown/dead-or-alive-4|6/`, `teardown/def-jam-fight-for-ny/`, `teardown/aki-n64/` + ~20 more game dirs | dirs | Per-game teardown dirs (docs + extracted commercial data) |
| `roster/bf-bannon/attires/attire1/model-rigged.glb` (4,203,544 B) | .glb | Per-fighter attire GLB (mirrors Bannon's `BANNON_rigged.glb` size) — original |
| `roster/` — 30+ `bf-*` fighter dirs (`bf-bannon`, `bf-cody`, `bf-maime`, `bf-onyx`, …) + Tekken-based names (`armor-king`, `baek`, `blanka`, `bruno`, …) + `ROSTER-GAPS-2026-10-19.md`, `TRIPO-REGISTRY.md` (51,438 B) | dirs/.md | Roster / Tripo registry |
| `moveset-library/movesets/MOVE-DATABASE.json`, `MOVE-SLOTS.json`, `WMXIX-MOVES.json` (273,757 B), `mat-kings-move-database.json` (2,328,042 B), `pantera-moveset.json`, `rock-moves-wmxix.json`, `scii-01-mitsurugi.json` … `scii-15-raphael.json` (SoulCalibur II movesets) | .json | Move data (WMXIX / Mat Kings / SoulCalibur II) — data, not meshes |
| `assets/anim/t3/` | dir | Tekken 3 anims dir |
| `assets/characters/zui-stage/` | dir | Zui stage characters (not enumerated) |
| `assets/poses/`, `assets/free-pull-1/` | dirs | Poses / free-pull assets (not enumerated) |

Memory context (for the parity note): Marquis decided Dec 5, 2026 to use the Tekken 7
paired-throw range 1.45m, and directed ALL characters be checked for the move data and
animations they are supposed to have, with missing moves/animations added — not just
Pantera, not just the 35 fighters with new Tekken 7 data. The teardown + moveset-library
material above is the working stock for that job; it is commercial-source teardown, not
reusable kit geometry.

---

## 5. mhvnsnt/XXXSL (PRIVATE) — the league repo: catalogs + kit specs, but the kit/mesh files are NOT in the repo

Attire system (`ATTIRE_SYSTEM.md`, boss's design 2026-12-04): three independent systems —
(1) ATTIRE (per-sport uniform / bikini / nude), (2) ACCESSORIES (jewelry, wristbands,
belts, glasses, hair pieces — each on/off independently, with any attire incl. nude),
(3) SPORTS GEAR (helmet, shoulder pads, gloves, boots, guards — each on/off independently,
with any attire). Pieces come from the girls' own source files first; per-sport
uniforms/bikinis are built per team from the kit system. Default is nude except
Carolina Clothed's (clothed default).

| Path | Format / size | What | Usable? |
|---|---|---|---|
| `wardrobe/wardrobe_catalog.json` | .json, 269,489 B | One record per girl: 202 girls, **446 attires**, 61 nude bodies in package; 54 multi-attire / 132 single / 16 zero-attire | Catalog (references source packages, not meshes) |
| `wardrobe/WARDROBE_CATALOG.md` (26,983 B), `WARDROBE_PROGRAM.md`, `build_wardrobe_catalog.py`, `render_attires.py`, `make_sheet.py`, `bulk_sheets.py`, `batch1_renders.sh` | .md/.py/.sh | Wardrobe program + catalog builders | Code/docs |
| `wardrobe/no_nude_review/INDEX.md` (10,561 B) + `work/` | .md | No-nude review index | Doc |
| `models_source_library/SOURCE_LIBRARY.md` (22,694 B) + `models_source_library/manifests/<slug>.json` (~200 per-girl manifests, e.g. `aerith.json` 22,729 B, `lara.json` 51,634 B, `nina.json` 33,716 B, `reina.json` 24,100 B) | .md/.json | Full-source accounting per girl. Counts 2026-12-04: 197 manifest entries / 198 owned girls; **READY 72 / PARTIAL 124 / NO-SOURCE 1**; 94 GTA-format girls PARTIAL (`.ydd`/`.yft` need the Windows-only Sollumz reader) | Manifests only — the actual source archives live in gitignored `downloads/` + working copies in `renders/gallery_work/<girl>/`, NOT in the repo |
| `builds/kits/KIT_README.md` + `builds/kits/<ateam_home\|hellhounds_home\|mythics_home\|carolina_home\|cutters_home\|goths_home\|salem_home\|jersey_home\|overwatch_home\|doa_home\|residentevil_home\|fighting_home>/` — **each folder contains ONLY its `KIT_README.md`** (verified for `ateam_home/` in both `builds/kits/` and `builds/GAME_DISK/addons/kits/`) | .md only | 12 teams' HOME basketball kit + bikini base textures — **produced + verified per the README, with SHA-256 checksums listed, but the `.ytd` / `.ydd` files themselves are NOT in the repo listing** | Textures exist per docs (checksums in KIT_README.md) but NOT retrievable from the repo — do not count as in-repo assets |
| `builds/siren_league_game/models/` — 16 per-girl export manifests (`baker.json`, `bayonetta.json`, `cammy.json`, `tifa.json`, …) + `.glb.import` sidecars (e.g. `baker.glb.import`, `bayonetta.glb.import`, `cammy.glb.import`) + texture `.import` sidecars (e.g. `bayonetta_Bayonetta3DefaultBodyAO.png.import`, `bayonetta_shoes_dif.png.import`, `bayonetta_jewels_dif.png.import`) | .json/.import | Godot game exports: 15–36 Match 1 girls exported as GLBs (Bayonetta 264.8 MB / 203 bones, Laura 5.5 MB, Marisa 181.3 MB, Tifa 81 MB, Cammy 167.1 MB, … per `MODEL_NOTES.md`) — **but NO `.glb` files are in the repo listing, only `.import` sidecars + manifests** | Exports exist on disk somewhere, NOT in the repo |
| `builds/siren_league_game/` — `project.godot`, `FIGHT_COMPARISON.md`, `LOCKER.md`, `MOVESET_SYSTEM.md`, `SYSTEMS_INTEGRATION.md`, `WIRING_MAP.md`, `assets/`, `game/`, `league/`, `models/`, `anim_shelf/`, `scenes/`, `addons/`, `backend/`, `modules/`, `tests/`, `screenshots/` | Godot project | Siren League Godot game | Game project |
| `builds/fivem_league_v1/resources/[league]/league_contact|league_core|league_routebattle|league_venue|rosa_ped/` + `INSTALL.md`, `server.cfg` | dirs | FiveM league resources (incl. Rosa Delgado's ped pack) | Pack layout |
| `builds/gta_batch_1/listings/*.txt` (e.g. `Basketball_Jersey_Pack_1.1.rar.txt`, `Cheerleader_Outfit_Jazlyn13.zip.txt`, `Cheerleader_ViperCouture.rar.txt`, `Gymnastic_MP_Female_Aurora.rar.txt`, `KDA_ALL_OUT_Peds.rar.txt`, `Ig_Janet_Physics_Nivinha.7z.txt`) | .txt | Inventories of the source clothing packs (jersey master, cheerleader, gymnastic, KDA peds…) — the packs themselves are in gitignored `downloads/` | Inventories only |
| `builds/gta_batch_1/physics_donors/bikerchic_v1.0/BikerChic/`, `physics_donors/bikerchic_v1.1/`, `physics_donors/janet/` (`YEDs/`, `menyooStuff/`, `Her animation and link/`, `Ped InstalationPlace.txt`) | dirs | **Cloth-physics donor packs** (BikerChic, Janet/Ig Janet Physics) — the named route for real cloth physics | Donor packs (verify contents per dir) |
| `builds/gta_batch_1/PACK_README.md` (18,205 B) | .md | GTA batch 1 pack readme | Doc |
| `builds/venue_assets/kenney_city-kit-roads/` — listing shows ONLY `License.txt` + `Overview.html` | .txt/.html | Kenney City Kit Roads (CC0) — `ASSET_GAPS.md` says "95 GLB models, wired into the Godot project", but **no .glb files appear in this repo dir listing** | CC0 venue kit — GLBs not verified in repo |
| `builds/venue_assets/README.md`, `builds/GAME_DISK/` (`START_HERE.md`, `addons/kits/`, `server-data/`, `server-linux/`, `server/`), `builds/rosa_ped/`, `builds/league_skeleton/`, `builds/route_battle_3d/`, `builds/longtail_league/`, `builds/codewalker_inventory/`, `builds/gameplayfootball/`, `builds/processing_sweep/` | dirs/.md | Game disk / venue / league skeleton builds | Layout/docs |
| `ASSET_GAPS.md` (8,051 B), `UNIFORM_WARDROBE.md`, `UNIFORMS_FULL.md` (refs), `ALL_MODELS_PHYSICS_RIGGING.md`, `TEAMS.md`, `TEAMS_FULL_ROSTERS.md`, `TEAM_IDENTITY.md` | .md | Specs + gap audit (see gap table below) | Docs |
| `logos/` — `ALPHA_LOG.md` + `media-generation-*.json` sidecars only (e.g. `media-generation-logo-hellhounds-skeleton-1796333119.json`) | .json/.md | Logo generation receipts — **no logo image files in the repo listing** | Receipts only |
| `faces/` — `media-generation-*.json` sidecars only | .json | Face generation receipts | Receipts only |
| `fonts/` | dir | Fonts dir (contents not enumerated) | Unknown |
| `concept_art/`, `matches/`, `mascot_candidates/`, `source_chunks/`, `physics-playground/` | dirs | Concept art / matches / mascot candidates / source chunks | Not enumerated |

**XXXSL gap table (`ASSET_GAPS.md`, 2026-12-03 — the honest hole this hunt was meant to close):**
helmets (incl. clear-visor LFL-style) ❌ MISSING — no helmet/visor model or texture on disk;
shoulder pads (incl. HellHounds spiked pads) ❌ MISSING as models; gloves (incl.
studded-knuckle) ❌ MISSING; boots/cleats ❌ MISSING as league assets (stock in-game
footwear only). Football-cut sets: 72 designs spec-only — no football-cut jersey master
texture exists (only a basketball-cut master). Carolina full-coverage one-piece swim set:
MISSING — no mesh in any owned pack. Wrestling ring model: ❌ none on disk. Kit textures
that DO exist (per docs, not in repo): 12/12 teams HOME basketball sets + 11/12 bikini
bases, recolored from the owned Basketball Jersey Pack 1.1 white master + MP Female
Bikini Pack gray floral master, 2048×2048 DXT5/DXT1 `.ytd` re-encodes, mesh `.ydd` files
byte-identical copies of the pack meshes (jersey mesh SHA-256 `0b337db7…`, bikini mesh
`836b54d9…`).

## 6. mhvnsnt/cape-jones (PUBLIC) — owner-built attire pieces + rigs. USABLE pieces.

| Path | Format / size | Part | Usable? |
|---|---|---|---|
| `3d-assets/attire2-pieces/cj_attire2_pieces.blend` (1,097,536 B) | .blend | **15 owner-built pieces** in collection `CJ_Attire2_Pieces`: `CJ_A2_DominoMask` (Batgirl-style eye band + 2 gold eye rims), `CJ_A2_Cowl` (earless cowl shell, open face), `CJ_A2_Cape` (single-sheet shoulder-hung panel), `CJ_A2_Gauntlet_L/R` (flared forearm gauntlets), `CJ_A2_Boot_L/R` (shin + foot), `CJ_A2_Belt` + 4× `CJ_A2_Pouch_*` (utility belt), `CJ_A2_Emblem` (blank diamond shield) — unfitted blanks at approximate CJ head scale, placeholder colors | YES — owner-made geometry (procedural, built by `build_attire2_pieces.py`) |
| `3d-assets/attire2-pieces/build_attire2_pieces.py`, `proof_attire2.py`, `proof/attire2_pieces_proof.png`, `README.md`, `PULL-LOG.md` | .py/.png/.md | Builder + proof turnaround + pull log (license honesty: Kenney/KayKit/Quaternius checked, no superhero pack found; Mixamo/thingiverse/Sketchfab excluded; "3D Cape Ghost" models explicitly forbidden by owner canon) | Docs/tooling |
| `3d-assets/cape-jones-rig/cape_jones_rigged.blend` (95,744,707 B), `cape_jones_rigged_w5r.blend` (91,846,774 B), `cape_jones_rigged_w5r_clean.blend`, `cape_jones_rigged_w5r_idle.blend`, `cape_jones_rigged_w5r_idle_armsdown.blend`, `cape_jones_rigged_w5r_idle_cape_STEP1.blend` (~96–97 MB each) + `RIG-DOCS.md`, `SITTING-POSE-LIBRARY.md`, `cape_build_sheet.py`, deform/weight scripts, `proofs/` | .blend | Full Cape Jones character rigs (V2 rig, W5R variants) | Rig reference (whole character, not kit parts) |
| `3d-assets/face-rig/` | dir | Face rig incl. white eye cards (sit behind the domino mask's eye slots) | YES — eye cards |
| `3d-assets/living_room.blend` (92,000,015 B) + `living_room_layout.json` | .blend | Living-room set | Set, not kit |
| `3d-assets/tripo-sitting-model/`, `3d-assets/sitting-physics/`, `3d-assets/animation/`, `3d-assets/blaster-vfx/`, `3d-assets/living-room/` | dirs | Sitting model / physics / animation / VFX | Misc |
| `cape-jones-rig/`, `rig/`, `characters/`, `anims/`, `fight/`, `stages/`, `game/`, `production/` + ~60 dated `*-20261101` work dirs | dirs | Rig / characters / anims / production | Work dirs |

## 7. mhvnsnt/dream-girl (PRIVATE) — show rigs only. No kit parts.

| Path | Format / size | What | Usable? |
|---|---|---|---|
| `rig/DG_PUPPET_TEMPLATE.blend` (112,999 B), `rig/DG_TEST_PUPPET.blend` (164,031 B), `rig/build_puppet_template.py`, `rig/gumball-structure.json`, `rig/CHECKPOINT.md`, `rig/render_proof.py` | .blend/.py/.json | Dream Girl puppet rig template + test puppet | Rig (show), not kit parts |
| `models/MANIFEST`, `models/REASSEMBLE.sh`, `models/wai-nsfw-illustrious-sdxl/` | dir | SD image-model split (illustrious SDXL) — image generation model, not clothing | NO — image model |
| `characters/janae-3d/` | dir | Janae 3D character dir (contents not enumerated) | Unknown |
| `cast-refs/`, `designs/`, `episodes/`, `show/`, `production/`, `demo/`, `videos/`, `music/` | dirs | Show production material | Show only |

## 8. mhvnsnt/God-Molecule-Show-Studio (PUBLIC) + mhvnsnt/God-molecule-production-stage (PRIVATE) — no kit parts

| Repo / Path | Format / size | What | Usable? |
|---|---|---|---|
| God-Molecule-Show-Studio `.trippedd_assets/mars_proxy.glb` (332,124 B) | .glb | Mars proxy model (God Molecule character) | Character proxy, not kit parts |
| God-Molecule-Show-Studio `.trippedd_assets/mars_source_1RKxHGkgoKe0hZf7a2kObqzKpgqKfkrhl.blend` (860,756 B) + `_proxy.blend` (1,993,560 B) + `_proxy.glb` + render .png/.mp4 files | .blend/.glb/.png/.mp4 | Mars Tripo source + proxy + renders | Character source, not kit parts |
| God-Molecule-Show-Studio `ai-body-replace/` (`README.md`, `KAGGLE-SETUP.md`, `cape_jones_viggle_kaggle.ipynb`, `gen_notebook.py`, `viggle_workflow_api.json`) | notebooks | Viggle/Kaggle body-replace workflow | Tooling, no assets |
| God-Molecule-Show-Studio `src/`, `tools/`, `docs/`, `artifacts/`, `config/`, `infra/`, `ops/`, `production_conversations/` | dirs | Show studio code/docs | — |
| God-molecule-production-stage (18 root entries: `AGENTS.md`, `ANIMATION-REFERENCE.md`, `HANDOFF.md`, `server.ts`, `src/`, `tools/`, `docs/`, `infra/`) | — | Production-stage server/app; no asset dirs found | No kit parts |

## 9. Other repos checked (commercial rips / docs hubs — NOT usable as kit parts)

| Repo | What was actually seen | Verdict |
|---|---|---|
| `mhvnsnt/def-jam-fight-for-ny` (PUBLIC) | Tree holds NO game files: `AGENTS.md`, `HANDOFF.md`, `WORKING-METHOD.md`, `lane-logs/` only (206 KB). PS2 ISO is GitHub Release `defjam-ps2-iso-v1` only. WH holds `teardown/def-jam-fight-for-ny/` + `customization/DEFJAM-CAW-WIRING.md` + `customization/parts/defjam/CATALOG.json` (1,141,534 B) / `PARTS-INDEX.json` (884,429 B) — but PARTS-STATUS: 2,624 Def Jam entries, 100% pending POINTS-topology conversions, no meshes. | NO usable meshes. Commercial game (EA). |
| `mhvnsnt/Tekken3Recompiled-private` (PRIVATE) | Decompilation project: `psxrecomp/`, `src/`, `native/`, `mods/`, `tools/`, `CMakeLists.txt`, `Outfit-Slots.md`, `MODDING.md`, `game.toml`, `LICENSE`, `THIRD_PARTY_NOTICES.md`. Code, no clothing meshes verified. | Code only. |
| `mhvnsnt/teardown-tekken7` (PRIVATE) | 6 files, all docs: `AGENTS.md`, `HANDOFF.md`, `README.md`, `TEARDOWN.md`, `TRANSFER-MAP.md`, `WIRING-PLAN.md`. | Docs only. |
| `mhvnsnt/physics-playground-pwa` (PRIVATE) | Docs hub + web app: `LANDING-MANIFEST.md` (77,220 B), `AGENTS.md`, `HANDOFF.md`, `content/movesets/` (`taxonomy.json`, `megami-clips.json`), `content/props-data.js`, `lab/*`, `local/*`, `docs/*` (audits, mocap-library, game-pulls `SOURCES.md`). This is where nearly all the "WWE" / "Tekken" / "Def Jam" code-search hits live — mentions in docs, not files. | Docs only. |
| `mhvnsnt/wrestling-game` (PRIVATE) | `models/wwe-wrestlemania-xix/wrestler-000.obj` (26,090 B), `wrestler-000-verts.obj`, `wrestler-000-views.png`; `models/wwf-no-mercy/<kevin_nash\|kurt_angle\|rhino\|rob_van_dam\|scot_hall\|shawn_michaels\|stephanie_mcmahon\|steve_austin\|the_rock\|triple_h>/`; `moves/wrestling/`; `teardown/def-jam-fight-for-ny|wrestlemania-xix|wwe-2k|wwe-2k19-animation-packs|wwf-no-mercy/`; `DEF-JAM-PULL-PLAN.md`. | NO — commercial rips. |
| `mhvnsnt/Brutal-Fist` (PRIVATE) | `attachments/` = PNG screenshots only (no meshes); `animation_bridge/` (code); `artifacts/`, `docs/`, `Research/`; `.gitmodules` pointers (`BannonSource`, `SchwarzerblitzEngine`, 0-byte). No clothing meshes at root. | No kit parts at root. |
| `mhvnsnt/wrestlemania-xix-mod` (PUBLIC), `mhvnsnt/ragdoll-wrestler` (PUBLIC), `mhvnsnt/chimera-roms` (PRIVATE) | Existence confirmed via repo census; contents NOT enumerated in this hunt (not in the 7 named repos). | Not checked. |
| `mhvnsnt/Wrestli6game-3`, `mhvnsnt/Brutal-Fist` (brutalfist* variants), `mhvnsnt/chimera-rom-nomercy` (PRIVATE, WWF No Mercy N64 ROM for Chimera Emulator Hub) | Existence confirmed via census; contents not enumerated. `chimera-rom-nomercy` is a ROM repo — commercial game data. | Not checked / ROM = commercial. |

---

## 10. Consolidated verdict for XXXSL kits

**Usable now (verified in-repo, owner-made / CC0):**
1. **AshLane set** — western-heart `customization/parts/ashlane/` (mirrored at Bannon
   `assets/customizer/`): 5 hair, 8 gloves (boxing/MMA/opera/street), 8 footwear
   (sneakers high/low, theory boots, **wrestling boots**), 7 masks (bandanas/luchador/
   superdragon), 2 hoods, 6 wristbands, 4 rigged chains. Attach bones documented.
   **Closest thing to league gear in any repo — but no helmets, no shoulder pads,
   no jerseys, no belts/harnesses/garters.**
2. **Cape Jones attire-2 pieces** — `cape-jones/3d-assets/attire2-pieces/cj_attire2_pieces.blend`:
   domino mask, cowl, cape, gauntlets, boots, utility belt + pouches, emblem (15 pieces,
   owner-built, unfitted blanks).
3. **Bannon originals** — `Bannon/assets/models/` (136 GLBs, incl. ~30 distinct baked
   attire variants: gear/ring/snakeskin/corset/street/suit/tights/trunks/attire2/attire3)
   + `models/Models tripo3d/` (28 Tripo originals incl. Onyx outfits + Cody wrestling
   gear). Whole-body models — parts must be separated before they are kit pieces.
4. **CC0 hair** — Quaternius 8 glTF hair/eyebrow styles (western-heart
   `customization/parts/hair/cc0|quaternius/` and `assets/characters/quaternius/`).
5. **Face paint** — Bannon `assets/customizer/facepaint/` (12 PNGs).
6. **Ring** — Bannon `assets/ring/bannon_ring.glb` + mat PNGs (venue, not kit).
7. **XXXSL kit textures (NOT in repo)** — 12 teams' HOME jersey + bikini `.ytd`
   recolors exist per `builds/kits/KIT_README.md` checksums but no `.ytd`/`.ydd`
   file appears in any repo listing; the mesh `.ydd` files are byte-identical copies
   of the owned Basketball Jersey Pack / MP Female Bikini Pack meshes. Retrieve from
   the game disk / `downloads/`, not from GitHub.
8. **Cloth-physics donors** — XXXSL `builds/gta_batch_1/physics_donors/` (BikerChic
   v1.0/v1.1, Janet) — the named route for real cloth physics; contents per-dir
   not fully enumerated.

**Still MISSING (nothing in any searched repo closes these):** helmets (incl. clear-visor
LFL-style), shoulder pads (incl. HellHounds spiked pads), gloves as *league* gear beyond
the AshLane boxing/MMA set, league boots/cleats beyond one wrestling-boot style,
football-cut jersey master texture, Carolina full-coverage one-piece swim mesh,
belts / harnesses / garters / leg straps / arm straps / jewelry beyond the 4 chains
(Marquis's Dec 6 accessories scope — no such parts were found as separate meshes anywhere),
wrestling-ring model, per-girl jersey names/numbers (blocked on stats decisions).

**Do NOT use (commercial rips — named plainly):** WWE 2K26/2K25 FitGirl bins + `.cak`
extracts + `WWE2K26_x64.exe` parts (WWE-2k-repo, Bannon `2k26-raw/`); WWE 2K22
superstar GLBs + SvR 2006 Cena (Bannon `models/Models tripo3d/`); per-superstar
`Bannon/assets/models/2k26/` dirs; 2K19 `.pac` packs (WWE-2k-repo PR #1, Bannon
`assets/2k19-packs/`); WWF No Mercy meshes (wwe-wrestler-models, wrestling-game);
WrestleMania XIX OBJs (wwe-wrestler-models, wrestling-game); Tekken 7 `SK_CH_*` GLBs
+ per-character teardown dirs (western-heart); Def Jam ISO (Release only) + Def Jam
POINTS catalogs; DOA4 GLBs (western-heart teardown); SoulCalibur movesets are data.

**Open / unverified items for follow-up:**
- The 272 DOA4 fullbody GLBs claimed in PARTS-STATUS were not located (only
  `teardown/dead-or-alive-4/models/chrone-pkg00-assembled-v1.glb` + subdirs verified).
- WMXIX parts leaf dirs (`customization/parts/wmxix/gears/man/`, `gloves/woman/`,
  `upper_body/…`) and `customization/parts/no-mercy/glb/*/` contents not enumerated.
- `wwe-wrestler-models` `wmxix/wrestlers/` dirs beyond `000` not individually listed
  (README says 126 OBJs; dirs `000`–`110` seen).
- `WWE-2k-repo/assets/reference/wwe2k26/` contents not enumerated.
- `wrestlemania-xix-mod`, `ragdoll-wrestler`, `chimera-roms`, `Wrestli6game-3`,
  Brutal-Fist variants, and the other ~150 mhvnsnt repos were not searched (outside the
  7 named repos + the WWE/Tekken/Def Jam leads).
- `XXXSL/builds/venue_assets/kenney_city-kit-roads/` shows only License + Overview in
  the repo listing despite ASSET_GAPS claiming 95 GLBs wired into Godot — verify where
  those GLBs actually live.
- `XXXSL/fonts/` contents not enumerated.
