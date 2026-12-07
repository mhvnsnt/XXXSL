# FULL MODELS INVENTORY — XXXSL (mhvnsnt/XXXSL)

Date: Dec 6, 2026 (evening, CST). Repo read live at HEAD `e4bf4ba` (Dec 6, 2026 18:34 CST).
Rule for this file (Jay, Dec 6 ~18:50 CST): **already-made FULL models and assets only.**
Nothing in here is built, assembled, improvised, or substituted. Every item below is a
file that already exists somewhere, with where it lives and what it comes with.
If a file is not reachable from this VM, it says so and stops there.

How "reachable" is judged here:
- **IN REPO** = the file itself is in mhvnsnt/XXXSL on GitHub (readable from this VM).
- **OTHER REPO** = the file is in another mhvnsnt repo on GitHub (readable from this VM).
- **ON THIS VM** = the file is on this machine's disk right now.
- **PUBLIC RE-DOWNLOAD** = free public source with the exact URL on file; not downloaded here yet.
- **OTHER COMPUTER ONLY** = the file lives only on the builder's disk; this VM cannot reach it.
- **BLOCKED** = free file at a named source, but a sign-in / browser click is still owed.

Headline numbers from the files themselves (never guessed):
- **0** `.blend`, `.fbx`, `.obj`, `.usd`, or `.vrm` files anywhere in the XXXSL repo.
  Every source `.blend` lives on the other computer only.
- **70** `.glb` files in the XXXSL repo: 69 in `in-game-assets/sources/` + 1 Stars proof.
- **0** paths in the XXXSL repo tree contain `wwe`, `tekken`, `2k26`, or `2k25`.
- **16** exported full-model `.glb` files exist — all on the other computer only.
  The repo holds only their manifests + import receipts.
- **112** recovered `.glb` files in the Dec 6/07 recovery run — on the other computer
  only (`~/workspace/xxxsl-recovery/sources/`), except the 69 already in the repo.
- **0 morph targets in every single recovered .glb.** No shape keys in the whole
  recovery set. The morph/dial layer lives in the source packages, not in these files.
- **0 physics files** in any model file found. Physics is a Godot-side build step,
  never a companion file in these sets.

## 1. WWE 2K26 — what it actually is

There are NO usable WWE 2K26 part meshes anywhere. The files labelled "2k26" are
the commercial game itself, not parts. This is verified, not assumed
(`parts-assets-hunt-repos.md`, Dec 6, 2026 — searched all 175 mhvnsnt repos).

| What | Where | Usable? |
|---|---|---|
| WWE 2K26/2K25 game archive: FitGirl repack bins `fg-01/02/03.bin` (61.9 + 27.9 + 25.6 GB), extracted 2K26 `.cak` archives (`bakedfile02.cak` 5,298,173 B, `bakedfile50.cak` 6,408 B), `WWE2K26_x64.exe` split into 25 MB parts, CAK toolchain (AuroraForge) | `mhvnsnt/WWE-2k-repo` (PRIVATE) `2k26-raw/`, mirrored in `mhvnsnt/Bannon` under `2k26-raw/` (same `extracted/2k26` + `extracted/fg04` layout) | **NO — commercial game rip. Never pushed to XXXSL, never used as kit parts.** |
| 2K19 `.pac` packs | `mhvnsnt/WWE-2k-repo` PR #1; `mhvnsnt/Bannon` `assets/2k19-packs/` | **NO — commercial rip.** |
| 2K22 superstar GLBs + SvR 2006 Cena | `mhvnsnt/Bannon` `models/Models tripo3d/` and per-superstar `assets/models/2k26/` dirs | **NO — commercial rip.** |
| WWF No Mercy meshes, WrestleMania XIX OBJs | `mhvnsnt/wrestling-game` `models/wwf-no-mercy/`, `models/wwe-wrestlemania-xix/` (`wrestler-000.obj` 26,090 B) | **NO — commercial rip.** |
| Cain Elias retarget: original Cain Elias mesh retargeted ONTO the commercial 2K26 rig, split into 25 parts | `mhvnsnt/Bannon` `assets/retargeted-2k26rig/cain_elias_2k26rig.glb.part00` … `.part24` (2,097,152 B each) | **MIXED — own mesh, commercial rig. Not clean.** |
| Indexes/catalogs built around the commercial files (CAW catalogs, CAS-screen JSONs, retarget scripts) | `mhvnsnt/WWE-2k-repo` `assets/`, `docs/` | Indexes only — no meshes. |

## 2. Tekken — what it actually is

| What | Where | Usable? |
|---|---|---|
| Tekken 7 teardown: per-character dirs with `SK_CH_*` skeletal-mesh GLBs, e.g. `teardown/tekken7/asuka-kazama/upper/SK_CH_ask_bdu_1p.glb` (1,642,812 B — **verified to exist just now**), `SK_CH_ask_bdu_1p_A.glb`, `_B.glb`; `customization/parts/tekken7/CATALOG.json` (86,707 B) + `face_hair/` `full_head/` `hair/` (31 per-character dirs) | `mhvnsnt/western-heart` (PUBLIC) `teardown/tekken7/`, `customization/parts/tekken7/` | **NO — commercial Bandai Namco rip. Named plainly as not usable in the hunt doc.** Reachable from this VM (public repo) but not usable as kit parts. |
| Tekken 7 decompilation project (code, no cloth meshes) | `mhvnsnt/Tekken3Recompiled-private`, `mhvnsnt/teardown-tekken7` (6 docs files only) | Code/docs only. |
| Master Raven — the ONE Tekken-derived full model in the league | Source `.blend`: other computer, `renders/gallery_work/masterraven/Tekken 7 Master Raven Model/T7 Master Raven ARP rig.blend`. Exported `.glb`: other computer only (see §3). | Full model, but **OTHER COMPUTER ONLY**. |
| Tekken fan ports at source, not downloaded: Asuka Kazama, Xiaoyu, Lili, Anna Williams (Anna unconfirmed) | SmutBase / Open3DLab (Mokujinh) | **BLOCKED** — SmutBase account login or live-browser pass of Open3DLab's Anubis bot-check. |

## 3. The 16 exported full models — the league's real girls

All 16 exist as exported `.glb` files **on the other computer only**
(`builds/siren_league_game/models/<girl>.glb` on the builder's disk).
The repo holds only their manifests (`builds/siren_league_game/models/manifests/<girl>.json`)
and import receipts — **no .glb bytes**. NOT reachable from this VM.
Numbers below are from the manifests themselves (read live Dec 6, 2026).
"Shape keys carried" = shape keys that survived into the exported `.glb`.
"Physics" = not recorded in any manifest; the recovery ledger records physics files
as MISSING for all bodies (Godot-side build step, never a companion file).
"Animations in file" = not recorded in any manifest (the 46-clip UAL library plays
on exported girls in Godot; only Laura has a proven clip-driven fight + hub idle
on screenshot).

| Girl | .glb size | Bones (source → .glb) | Shape keys carried (source) | Meshes | Height | Source .blend (other computer) |
|---|---|---|---|---|---|---|
| Baker (Day of the Dead) | 307,780 B | 25 → 25 | 0 (0) | 10 | 1.634 m | `/home/hatch/workspace/.girlwork/baker_src.blend` |
| Bayonetta | 277,621,856 B | 352 → 203 | 421 (421) | 11 | 1.93 m | `…/gta6-sports-league-mod/renders/gallery_work/bayonetta/bayonetta 1.1 model.blend` |
| Cammy | 175,239,292 B | 698 → 276 | 354 (354) | 42 | 2.237 m | `…/gta6-sports-league-mod/downloads/Cammy_model.blend` |
| Female Dark Esau | 36,483,828 B | 91 → 92 | 226 (226) | 5 | 1.898 m | `/home/hatch/workspace/.girlwork/wired/esau_wired.blend` |
| Hsien-Ko | 60,378,892 B | 126 → 158 | 144 (144) | 19 | 1.42 m | `/home/hatch/workspace/.girlwork/wired/hsienko_wired.blend` |
| Karlach | 22,278,664 B | 180 → 180 | 0 (0) | 10 | 2.109 m | `…/gta6-sports-league-mod/downloads/karlach_rb.blend` |
| Laura Matsuda | 5,805,772 B | 200 → 200 | 0 (0) | 12 | 1.53 m | `/home/hatch/workspace/.girlwork/laura_rb.blend` |
| Lilith v2.0 | 19,967,868 B | 697 → 698 | 45 (45) | 16 | 5.99 m | `…/gta6-sports-league-mod/downloads/Lilith-V2_model.blend` |
| Malevola | 146,002,412 B | 731 → 197 | 615 (617) | 11 | 2.006 m | `…/gta6-sports-league-mod/downloads/Malevola_model.blend` |
| Marisa | 190,154,320 B | 877 → 615 | 1 (4) | 23 | 2.11 m | `…/gta6-sports-league-mod/renders/gallery_work/marisa/src/Marisa_model.blend` |
| Master Raven | 132,717,144 B | 595 → 277 | 3 (3) | 51 | 2.371 m | `…/gta6-sports-league-mod/renders/gallery_work/masterraven/Tekken 7 Master Raven Model/T7 Master Raven ARP rig.blend` |
| Menat | 207,507,424 B | 719 → 216 | 725 (725) | 18 | 2.026 m | `…/gta6-sports-league-mod/renders/gallery_work/menat/src/Menatsf5.blend` |
| Mileena | 106,365,128 B | 546 → 212 | 6 (78) | 15 | 1.902 m | `/home/hatch/workspace/.girlwork/extracts/mileena/MileenaMKX_v2.2.blend` |
| Selene | 28,068,684 B | 55 → 55 | 0 (0) | 55 | 1.702 m | `/home/hatch/workspace/.girlwork/wired/selene_rigged.blend` |
| Thrud | 313,208,796 B | 468 → 169 | 2,386 (2,386) | 14 | 1.875 m | `…/gta6-sports-league-mod/downloads/thrud_work.blend` |
| Tifa Lockhart | 84,981,988 B | 734 → 257 | **0 carried (1,784 in source)** | 63 | 1.926 m | `…/gta6-sports-league-mod/downloads/Tifa-FFVIIR-Mustard_tifa5_v1_11_0.blend` |

Notes from the manifests (stated, not guessed):
- **Tifa:** her ~5,300 shape keys were NOT exported (manifest note: "morphs NOT
  exported (GIRL_NO_MORPHS): source shape keys recorded in source inventory;
  GLB size limit on this VM"). Her exported file carries 0.
- **Mileena:** one mesh had 77 shape keys in source, 5 carried.
- **Malevola:** one texture file absent from source; **Lilith:** texture files
  absent from source (images recorded as not existing in source).
- **Master Raven:** 2 spine bones missing in the animation map (spine_02/03);
  hair pieces carry their own small armatures (Emo Bobbed Hair 8 bones,
  Wavy Ponytail 6 bones).
- **8 of the 16 are over 100 MB** (Bayonetta, Cammy, Malevola, Marisa,
  Master Raven, Menat, Mileena, Thrud) — they need Git LFS before they can
  go into the repo at all. The other 8 are under 100 MB.
- Core 22-bone coverage is recorded for 14 of the 16; Baker and Lilith have
  empty core-coverage lists in their manifests.

## 4. Owned models — the 184 (SmutBase originals and the rest)

**184 girls owned. Every file is in `downloads/` (and working copies under
`renders/` / `.girlwork/`) on the other computer. NOT in the repo, NOT on this VM.**
Per-girl maker + original model name is in `MASTER_REGISTRY.md`; per-girl exact
source file is in `STARTERS_SOURCE_REGISTER_DEC2026.md` (Part 2A) and
`PART2B_STARTERS_SOURCE_LEDGER_DEC2026.md` (Part 2B). Counts by registry section:

| Registry § | What | Count | Where the files are |
|---|---|---|---|
| §1 | SmutBase Blender originals (Mustard, Mokujinh, Vana3d, Darber, keyd10iori, Lacoux3D, etc.) | 50 | Other computer `downloads/` |
| §2 | More Blender originals (SmutBase/Open3DLab/SFMLab) + Gemma (Patreon free post → Drive) | 16 | Other computer `downloads/` |
| §3 | SFM girls (Hsien-Ko, Nani Pelekai, Female Dark Esau) | 3 | Other computer `downloads/` |
| §4 | DAZ girls (Yasmin, Victoria, Ayame, Chloe, Selene, Clemence, Donna, Emmy, Laura) + Girls morph pack | 9 + pack | Other computer `downloads/` |
| §5–§13 | GTA 5 stock / Nivinha / Sims 4 / candidate / Batch 6–8 / Ped Collection / Carolina stock peds | 8+16+4+4+9+11+6+25+12 rows | Other computer `downloads/` (stock game files + GTA5-Mods) |
| §14 | itch.io free batch (Low Poly Girl, Raven, Stylized Female, Huntress Lite) | 4 | Other computer `downloads/` |
| §15 | K/DA ALL OUT pack (Ahri, Akali, Evelynn, Kai'Sa, Seraphine) | 5 | Other computer `downloads/` |
| §16 | Unfiled (Tzarina Katarin, Selene/Underworld, Day of the Dead Baker) | 3 | Other computer `browser_downloads/` |
| §20 | Microsoft Rocketbox extras (Female_Adult_06, Female_Party_02 — MIT) | 2 | Other computer `downloads/` |
| §21 | 1DesignTool Boxer (→ Petra Kovacs) + Grab3D Mrs. Claus (→ Holly Kringle, CC0) | 2 | Other computer `downloads/` |
| IN FLIGHT | SmutBase Batch D (11) + Sketchfab/CGTrader run (~44, blocked on login) + MMD girls (16 entries) | 55 | At source / blocked (see §7–§8 of the source map) |
| QUEUED | RenderHub queue (33) + DeviantArt list (15) | 48 claimed / 49 counted | At source, blocked on sign-in |
| NOT OWNED | Dani Vega (RenderHub, Mr shub) | 1 | **No file exists anywhere.** |

Bone counts, shape keys, clothing, and physics for these 184 are NOT listed here
one by one — they live in the source `.blend` files on the other computer, and
the 16 in §3 are the only ones with export manifests in the repo. The one
exception already verified: **Jill Valentine's source** is SmutBase · Mustard
(+ RE5 ped), working copy `renders/gallery_work/jill/jill_re3rem_v13.blend`
(691,481,192 B) on the other computer — READY in Blender, not yet exported.

## 5. The repo's part library — 69 .glb files IN the repo

All under `in-game-assets/sources/` in mhvnsnt/XXXSL. **IN REPO — reachable from
this VM.** Every file below was byte-verified by the Dec 6/07 recovery run
(magic `glTF` + JSON-chunk inspection: skins / meshes / morphs / triangles).
**Morphs = 0 in every one.** Verdicts are the recovery ledger's own
(PASS = goes straight into the slot/fit pipeline; FLOOR = usable after named
fit/rig/texture work; REJECT = fails the league gate as a body).

### AshLane set — 35/35, all PASS (skinned, textures embedded, separate L/R files)

| Group | Files | Sizes | What the inspection says |
|---|---|---|---|
| Footwear (8) | `bannon-westernheart/ashlane/footwear/` sneaker_high L/R, sneaker_low L/R, theory_boot L/R, wrestling_boot L/R | 27,524–53,636 B | 1 skin each, 1 mesh, 0 morphs, ~830–1,762 tris |
| Gloves (8) | `bannon-westernheart/ashlane/gloves/` boxing L/R, mma L/R, opera_theory L/R, street L/R | 14,964–40,088 B | 1 skin each, 1 mesh, 0 morphs, ~444–1,284 tris |
| Hair (4) | `bannon-westernheart/ashlane/hair/` hair_echo_long_green, hair_hollow_long_black, hair_static_blond_beard, hair_theory_locs_pinned | 67,768–218,480 B | 1 skin each, 1–15 meshes, 0 morphs, ~540–3,940 tris |
| Masks (7) | `bannon-westernheart/ashlane/masks/` bandana black/camo/red, hollow_superdragon, luchador azul/crimson/sombra | 113,952–691,864 B | 1 skin each, 4–26 meshes, 0 morphs, ~948–6,350 tris |
| Hoods (2) | `bannon-westernheart/ashlane/hoods/` hood_purple_robe, hood_purple_robe_dark | 406,232–406,260 B | 1 skin each, 3 meshes, 0 morphs, ~3,674 tris |
| Wristbands (6) | `bannon-westernheart/ashlane/wristbands/` pad L/R, sweatband L/R, wrap L/R | 4,200–19,652 B | 1 skin each, 1 mesh, 0 morphs, ~80–576 tris |

### Bannon rigged chains — 4/4, all PASS

`bannon-westernheart/bannon/chains/` chain_bannon_piece_rigged (764,384 B, 11 meshes,
~5,921 tris), chain_diamond_ice_rigged (428,536 B, 4 meshes), chain_gold_ashlane_rigged
(286,652 B, 4 meshes), chain_wizard_gang_rigged (431,532 B, 4 meshes). 1 skin each,
0 morphs. (+ 3 facepaint PNGs in the repo folder, not .glb, not counted.)

### Mint — 2/2, FLOOR (unskinned, need skinning first)

`bannon-westernheart/mint/` knee-brace-support.glb (1,313,132 B, 0 skins, 1 mesh,
~18,590 tris), pair-of-socks.glb (3,964,564 B, 0 skins, 1 mesh, ~19,900 tris).
The socks are the pair whose 1.90 m original scale caused the "white tubes"
problem — fit by calf/ankle landmarks, never uniform scale.

### Vinish gear in the repo — 3 PASS (rigid), 4 FLOOR (unskinned garments)

| File | Size | Inspection | Verdict |
|---|---|---|---|
| `bannon-westernheart/vinish/football-cleat.glb` | 233,812 B | 0 skins, 1 mesh, ~6,996 tris | PASS (rigid gear, socket-attachable) |
| `bannon-westernheart/vinish/football-shoulder-pads.glb` | 347,536 B | 0 skins, 1 mesh, ~12,648 tris | PASS (rigid gear, socket-attachable) |
| `bannon-westernheart/vinish/sports-jersey.glb` | 1,521,892 B | 0 skins, 1 fused mesh, ~44,864 tris | FLOOR (garment needs weight transfer first) |
| `vinish-athletic-shorts/athletic-shorts.glb` | 860,580 B | 0 skins, 1 mesh, ~23,828 tris | FLOOR (needs weight transfer + landmark fit) |
| `vinish-athletic-shorts/denim-shorts.glb` | 1,144,224 B | 0 skins, 1 mesh, ~28,559 tris | FLOOR |
| `vinish-fall-arrest-harness/fall-arrest-harness.glb` | 241,792 B | 0 skins, 1 mesh, ~6,680 tris | FLOOR (builder's stripped version; leg-loop gap defect still open in FIXES.md) |
| `vinish-football-helmet/football-helmet.glb` | 1,027,024 B | 0 skins, 3 meshes, ~35,492 tris | PASS (rigid gear, socket-attachable to the head bone; read oversized in the v2 kit — a fitting failure, not a file defect) |

### Vinish jewelry ×9 + smartwatches ×4 — 13/13, all FLOOR

`vinish-jewelry/` diamond-solitaire-ring (139,812 B), diamond-tennis-bracelet
(865,552 B, ~40,468 tris), gold-hoop-earrings (82,752 B), onyx-signet-ring
(125,148 B), pearl-drop-earrings (72,204 B), pearl-necklace (527,724 B, ~28,594 tris),
sapphire-halo-ring (240,792 B), silver-charm-bracelet (358,116 B), wedding-bands
(174,940 B); `vinish-smartwatch/` round (594,776 B), rugged-outdoor (548,964 B),
smart-ring (268,468 B), square (479,948 B). All 0 skins, 0 morphs, static rigid
accessories — fine as socket attachments, but tri counts are far too heavy for
their size (decimation owed before match use).

### 3DAssets stadium kit — 8/8, all FLOOR (CC0, low-poly static props)

`3dassets-cleats/` cleat-pair (60,116 B, 3 meshes), `3dassets-hockey-gloves/`
(77,384 B, 3 meshes, ~1,920 tris), `3dassets-knee-elbow-pads/` (28,740 B, 3 meshes),
`3dassets-mouthguard/` (11,588 B, 2 meshes), `3dassets-receiver-gloves/` (8,732 B,
2 meshes), `3dassets-shin-guards/` (48,604 B, 3 meshes, ~1,184 tris),
`3dassets-shoulder-pads/` (31,732 B, 2 meshes), `3dassets-stadium-helmet/`
(32,884 B, 2 meshes). All 0 skins, 0 morphs. Page-stated: helmet 648 tris,
cleats 1,200 tris. Below the quality bar for hero gear — acceptable minimum
as rigid props, not as final kit. (The +1 towel is NOT in the repo — see §10.)

## 6. In-repo proofs, kits, and physics donors

| What | Where | Status |
|---|---|---|
| Stars kit proof .glb (1,935,244 B) — 8 real parts assembled, Godot 4.3 import exit 0 | `in-game-assets/godot-test/san-antonio-stars-kit-proof.glb` (IN REPO) | Figure is a grey/brown STAND-IN mannequin built from Blender primitives — NOT rigged, NOT Jill, NOT a finished kit. Known issues in its own README: gold badge reads as a blob, shorts hidden behind the torso, gloves/cleats flat pairs. Proves the pipeline only. |
| Stars proof renders (front / three-quarter / flat-lay) | `in-game-assets/san-antonio-stars/` (IN REPO) | Same mannequin, same limits. |
| Kit textures — 12 teams' HOME sets + 11 bikini bases | `builds/kits/` (IN REPO) | **READMEs/checksums only.** No `.ytd`/`.ydd` texture or mesh file is in the repo. The meshes are byte-identical copies of the owned Basketball Jersey Pack / MP Female Bikini Pack meshes — retrieve from the game disk / `downloads/`, not from GitHub. |
| Cloth-physics donors — BikerChic v1.0 / v1.1, Janet | `builds/gta_batch_1/physics_donors/` (IN REPO) | Folders present in the repo (BikerChic subdirs; Janet has YEDs / menyooStuff / `Ped InstalationPlace.txt`). File-level contents not enumerated in this pass. Named route for real cloth physics. |

## 7. Blocked part folders in the repo — file NOT in the repo, gate named

Each folder under `in-game-assets/sources/` holds only a `BLOCKED.md` (no .glb).
Exact source URL, author, licence, and tri count are in each file. Gates:

| Part | Source / licence | Tri count | Gate |
|---|---|---|---|
| Quaternius Universal Base Characters (female base + 20 hairstyles) | itch.io, CC0, 122 MB zip | not stated | **itch.io $0 flow in a live browser** (JS purchase-flow POST; curl gets CSRF "mismatched token"). No payment. |
| Quaternius Modular Outfits (Fantasy) — 62 parts | itch.io, CC0 | not stated | **itch.io $0 flow.** Free tier = Ranger + Peasant only; fantasy only, no sports kit. |
| Saidrax football helmet (alt) | Sketchfab, CC BY | 34,918 | **Sketchfab login / API token.** |
| danigamer bikini | Sketchfab, CC BY | 3,712 | **Sketchfab login / API token.** |
| Atraxium Top06 (crop top / jersey pattern) | Sketchfab, CC BY | 8,326 | **Sketchfab login / API token.** |
| Atraxium Necklace02 | Sketchfab, CC BY | 330,116 (decimate first) | **Sketchfab login / API token.** |
| Atraxium Choker02 | Sketchfab, CC BY | 41,264 | **Sketchfab login / API token.** |
| Atraxium Lingerie01 | Sketchfab, CC BY | 14,022 | **Sketchfab login / API token.** |
| Atraxium Celestial Leg Garter | Sketchfab, CC BY | not stated | **Sketchfab login / API token.** |
| Evan Schimming football cleats | Sketchfab, CC BY | 50,000 | **Sketchfab login / API token.** |
| oscarherry3d socks | Sketchfab, CC BY | 3,000 | **Sketchfab login / API token.** |
| Virtual Pandora sport bra | Sketchfab, CC BY | 10,436 | **Sketchfab login / API token.** |
| DeepDown harness set (5 leather portupeya) | Sketchfab, Standard licence (not CC) | 231,528 | **DO NOT USE** — `isDownloadable=false`, no CC licence. Reference only. |
| DeepDown leather hips belt | Sketchfab, Standard licence (not CC) | 58,764 | **DO NOT USE** — same. |
| AlphaGrade mouthguard | Sketchfab, no licence stated | 126,716 | **DO NOT USE** — `isDownloadable=false`, no licence. (CC0 mouthguard already pulled from 3DAssets instead.) |
| ownband wristband | Sketchfab, no licence stated | 14,336 | **DO NOT USE** — `isDownloadable=false`, no licence. (Wristbands already exist owner-made in AshLane.) |
| Punk bracelet | Sketchfab, Standard licence (not CC) | 4,540 | **DO NOT USE** — `isDownloadable=false`, no CC licence. |

The Sketchfab login is the single biggest gate in the whole project: the source
map counts ~44 in-flight girls + ~19 new CC candidates + ~26 CC cloth parts +
4 basketball venues ≈ **~90 girls/parts** behind that one login.

## 8. Recovery set — 112 .glb files, OTHER COMPUTER ONLY

Location: `~/workspace/xxxsl-recovery/sources/` on the other computer.
NOT in the repo, NOT on this VM (checked Dec 6 — no such folder here).
The 69 in §5 are the only part of this set that is in the repo.
Everything below is the recovery ledger's own inspection (Dec 6/07).

### Full bodies in the recovery set (all REJECT as league players — fused outfit, 0 morphs, no nude/bikini layer)

| File | Size | Inspection | Where else it can be got |
|---|---|---|---|
| Quaternius Standard Female | 1,012,184 B | 1 skin, 3 meshes, 0 morphs, ~15,060 tris, 65-joint-class rig; black bikini painted into the texture | Mirror verified in `glanderness/BeefTV` `web/public/canvas/models/quaternius-standard-female.glb` — **verified to exist just now** (same byte size). CC0. |
| Quaternius Standard Male | 740,952 B | 1 skin, 3 meshes, 0 morphs, ~14,318 tris | Same BeefTV mirror. CC0. |
| Vinish girls ×10 (sea-witch, frost-mage, crystal-seer, hedge-witch, potion-witch, swamp-witch, wizard-apprentice, vampire-countess, vampire-maiden, amazon-warrior) | 1,139,492–2,085,132 B | Each: 1 skin, 17-bone Vinish rig, 3 clips (Idle/Walk/Run), 1 fused mesh, 0 morphs, ~17k–22k tris | vinish.dev, CC BY 4.0, direct CDN — **PUBLIC RE-DOWNLOAD** (category pages verified). |
| Vinish Gymnast | 686,280 B | 1 skin, 3 clips, 1 fused mesh (leotard fused in), 0 morphs, 13,096 tris | vinish.dev, CC BY 4.0 — **PUBLIC RE-DOWNLOAD**. |
| 1DesignTool Queen | 6,128,888 B | 10 skins, 65-bone Mixamo rig, 10 meshes, 0 morphs, ~113,510 tris; gown/crown/sceptre fused in | 1designtool.com, free commercial use — **PUBLIC RE-DOWNLOAD** (exact URL on file in the ledger). |
| 1DesignTool Boxer (= Petra Kovacs) | 8,588,288 B | 9 skins, 65-bone rig, 9–10 meshes, 0 morphs, ~115,912 tris; outfit fused | 1designtool.com — **PUBLIC RE-DOWNLOAD**. |
| KayKit Knight / Barbarian / Mage / Rogue | 3,659,532 / 3,613,268 / 3,589,240 / 3,616,284 B | Each: 1 skin, **76 animation clips**, 12–15 separate piece meshes, 0 morphs, ~5,683–6,952 tris | Public GitHub `KayKit-Game-Assets/KayKit-Character-Pack-Adventures-1.0`, `addons/kaykit_character_pack_adventures/Characters/gltf/` — **PUBLIC RE-DOWNLOAD**. CC0. The 9 split pieces (knight helmet, 4 tops, 4 bottoms, cape) were never published as files — re-cut owed, not a download. |
| ONYX corset + vamp paint | 1,920,420 B | 0 skins, 1 mesh, 0 morphs, ~49,190 tris — UNRIGGED static mesh | `mhvnsnt/box-storage` `ashlane/drive-models/Models tripo3d/` — name-level match only. |
| ONYX chola facepaint + spiked bodysuit | 1,724,980 B | 0 skins, 1 mesh, 0 morphs, ~47,548 tris — UNRIGGED static mesh | Same box-storage folder. Useful only as the separation source for the spiked pads. |

### Parts in the recovery set (FLOOR — usable after named fit/rig work)

| Group | Files | Sizes | Inspection |
|---|---|---|---|
| Vinish boots ×12 (block-heel sandal, chelsea, combat, heeled ankle, hiking, kitten-heel slingback, knee-high, platform heels, rain, stiletto pump, wedge espadrille, western) | 12 | 614,972–3,582,544 B | Each: 2 meshes (L/R pair), 0 skins, 0 morphs, ~23k–104k tris. Combat boot ≈104k tris — heavier than most bodies. Need skinning + heavy decimation. |
| Vinish gloves/scarves/belts/ties ×10 (braided belt, fingerless gloves, plaid scarf, mittens, leather gloves, ski gloves, rolled belt, bow tie, knit scarf, necktie) | 10 | 68,228–398,588 B | Each: 1 mesh, 0 skins, 0 morphs. Belts are the known gap parts (rolled/flat — "unroll + fit" owed). |

## 9. Free bases ON THIS VM — verified by direct inspection just now

`~/workspace/xxxsl-work/free-bases/` — read the GLB JSON chunk of each file
this pass (magic, meshes, skins, animations, morphs). Nothing here is guessed.

| File | Size | What is in the file | Licence | Reachable |
|---|---|---|---|---|
| `amazon-warrior.glb` | 1,847,600 B | 1 mesh, 1 skin, 19 nodes, 3 animations (Idle/Walk/Run), **0 morphs**, 18 materials. Embedded credit: "Amazon Warrior" by vinish.dev, CC BY 4.0 | CC BY 4.0 | **ON THIS VM** |
| `female-athlete-rigged.glb` | 13,418,392 B | 1 mesh, 1 skin, 26 nodes, 2 animations (run/walk), **0 morphs**, 1 material | CC0 (Grab3D) | **ON THIS VM** |
| `female-athlete-light.glb` | 7,623,992 B | 1 mesh, **0 skins (unrigged)**, 1 node, 0 animations, **0 morphs** | CC0 (Grab3D) | **ON THIS VM** |

Also in that folder: `SanAntonioStars-Swash-2.ttf` (the Stars wordmark font, v2 —
v3, the version the font-pack doc says to use, is NOT in the repo) and
`wordmark-test.png`. **Vinish Gymnast is NOT on this VM** — no direct link on
file in the repo, never guessed; it IS in the recovery set (§8).

## 10. Full models in the OTHER repos (mhvnsnt) — reachable via GitHub, not in XXXSL

| What | Where | What it comes with (only what the docs state) |
|---|---|---|
| Bannon originals — 136 GLBs, incl. ~30 distinct baked-attire variants (gear / ring / snakeskin / corset / street / suit / tights / trunks / attire2 / attire3) | `mhvnsnt/Bannon` (PRIVATE) `assets/models/` | Whole-body models. Bone counts, shape keys, and physics are **not stated** in the hunt doc — file-level inspection not done in this pass. Parts must be separated before they are kit pieces. |
| `BANNON_rigged.glb` | `mhvnsnt/Bannon` `assets/models/BANNON_rigged.glb` | 4,203,544 B — **verified to exist just now**. Also `BANNON.glb`, `BANNON_muscular[_rig28\|_rigready\|_skinned].glb`, `BANNON_repaired.glb`. |
| Tripo originals — 28 (incl. Onyx outfits + Cody wrestling gear) | `mhvnsnt/Bannon` `models/Models tripo3d/` | Tripo-generated whole bodies. Counts not stated in the hunt doc. |
| Cain Elias gear / ring / godwithin / snakeskin attires | `mhvnsnt/Bannon` `assets/models/CAIN_ELIAS_gear\|_ring\|_godwithin\|_snakeskin[.glb\|_repaired.glb]` | Owner-made. Counts not stated. |
| AshLane parts mirror + rigged chains + facepaint (12 PNGs) | `mhvnsnt/Bannon` `assets/customizer/`; `mhvnsnt/western-heart` (PUBLIC) `customization/parts/ashlane/` | Same 35-part set as §5. Attach bones documented in the hunt doc. |
| CC0 hair — 8 glTF hair/eyebrow styles | `mhvnsnt/western-heart` `customization/parts/hair/cc0\|quaternius/` and `assets/characters/quaternius/` | Quaternius CC0 hair. |
| Cape Jones attire-2 pieces — 15 owner-built pieces (domino mask, cowl, cape, gauntlets, boots, utility belt + pouches, emblem) | `mhvnsnt/cape-jones` (PUBLIC) `3d-assets/attire2-pieces/cj_attire2_pieces.blend` | 1,097,536 B — **verified to exist just now**. One `.blend`, unfitted blanks. Bone/shape-key counts not stated. |
| Cape Jones rigged body | `mhvnsnt/cape-jones` `3d-assets/cape-jones-rig/cape_jones_rigged.blend` (95,744,707 B) + `_w5r` variants + `3d-assets/face-rig/` (white eye cards) | Full rigged body + face rig. Counts not stated. |
| Dream Girl puppet rigs | `mhvnsnt/dream-girl` (PRIVATE) `rig/DG_PUPPET_TEMPLATE.blend` (112,999 B), `rig/DG_TEST_PUPPET.blend` (164,031 B) | Show rigs only. No kit parts. |

## 11. NOT FOUND anywhere (named in the docs, no file located)

| Item | What was tried (per the recovery ledger / source map) |
|---|---|
| Megami-default ×5 (garter belt, stockings, pantie, choker, gauntlets) | Searched XXXSL tree, `user:mhvnsnt megami`, `extension:glb` — nothing. MORPH_STANDARD confirms her GLBs exist in the user's orbit, but no folder or URL names the clothing set. Needs the builder's source folder name or the western-heart / physics-playground repo path. |
| Vinish athletes ×4 of 5 (Gymnast found; other 4 unnamed in every repo doc) | vinish.dev athletes pack lists footballer, boxer, cyclist, swimmer, sprinter, basketball-player, tennis-player, baseball-player, skier, weightlifter, rugby-player — picking 4 would be guessing. NOT IDENTIFIED. |
| 3DAssets towel ×1 | Not in the repo; site pack manifests (American Football Stadium Kit 87 assets, Ice Hockey Arena 49 assets) list no towel. NOT IDENTIFIED. |
| Bannon extra bodies ×4 of 6 (incl. Wreck Patterson attire 2/3) | Not in box-storage's ashlane tree, clouddog-storage, or the XXXSL repo. NOT FOUND. |
| Dani Vega | No file exists anywhere (RenderHub paperwork unresolved). |
| Genesis 9 Base Feminine (DAZ Starter Essentials, $0 product) | Product page only; base figure NOT on disk. Needs DAZ free account + Install Manager. ($50/product Interactive Licence not bought — renders/reference only unless bought.) |
| MakeHuman | Not documented as a source anywhere in the repo. The "three bases" job never landed in GitHub. |
| Helmets (clear-visor LFL-style), shoulder pads (HellHounds spiked), league boots/cleats beyond one wrestling-boot style, football-cut jersey master texture, Carolina full-coverage one-piece swim mesh, belts/harnesses/garters/leg straps/arm straps/jewelry beyond the 4 chains, wrestling-ring model | Nothing in any searched repo closes these (hunt doc §10 "Still MISSING"). |

## 12. What is MISSING for a full model (the gap that stops everything)

Even the best full models in this inventory are not league-ready as shipped,
for the same few reasons — recorded here, not hidden:

1. **Morphs / shape keys — MISSING almost everywhere.** 0 morph targets in all
   112 recovered `.glb` files. 0 in all 69 in-repo part GLBs. 0 in all 3 free
   bases on this VM. Of the 16 exported girls, 11 carry shape keys
   (Thrud 2,386; Menat 725; Malevola 615; Bayonetta 421; Cammy 354; Esau 226;
   Hsien-Ko 144; Lilith 45; Mileena 6; Master Raven 3; Marisa 1) and 5 carry
   none (Baker, Karlach, Laura, Selene, and Tifa — who carries **0 of her
   1,784 source shape keys**). The dial layer lives in the
   source `.blend` / morph packs on the other computer.
2. **Physics — MISSING in every file.** No breast/butt/thigh, cloth, or hair
   physics companion exists in any recovered `.glb` or any manifest. Physics
   is a Godot-side build step; the named route is the BikerChic/Janet donors
   (§6), which are folders in the repo, not finished physics files.
3. **Quaternius full Standard zip** (6 bases, 20 hairstyles, textures, 122 MB)
   — itch.io $0 flow, live browser only.
4. **KayKit 9 split pieces** — sources recovered (public GitHub), splits never
   published; re-cut owed.
5. **Kit textures** (`.ytd`/`.ydd`) — READMEs/checksums in the repo only.
6. **The 16 exported `.glb` files + the 184 owned originals + the 47 GB
   downloads library** — all on the other computer only; the repo holds
   manifests, receipts, and proof renders, not the files.

Note on the Dec 4 audit's "25 downloaded GLB parts": that count is superseded.
The Dec 6/07 recovery ledger counts **69 .glb files in the repo** and **112 in
the recovery set** — use those numbers, not the 25.

---

**What Jay needs to do:** get the files off the other computer into the repo (or give this machine a road to that computer) and sign in once to Sketchfab and itch.io in his browser — everything else in this inventory is already reachable, blocked on a login, or not found anywhere.
