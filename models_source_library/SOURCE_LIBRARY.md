# SOURCE LIBRARY — every girl's full source, filed and accounted

Built 2026-12-04 (boss's order: ONE place where every girl has her
Blender/source-file/binary sources — from wherever she was downloaded
from — filed and READY). Companion to MASTER_REGISTRY.md (who she is)
and DOWNLOAD_MANIFEST.md / CHECKSUMS_SHA256.md (what was downloaded).

## The full-source standard (boss, 2026-12-04)

Every girl's entry accounts for the COMPLETE contents of her original
download — every mesh, all textures, physics, morphs/shape keys, rigs,
outfits, hair, materials. Per-girl manifests in
`models_source_library/manifests/<slug>.json` carry the full accounting:
source archive inventories (every file, with sizes) vs the working copy
on disk, with gaps split as:

- **SOURCE-MISSING** — the file was never in the maker's own download
  (named, with the route to get it).
- **NOT-YET-FILED** — the file is owned and on disk (usually still
  inside her archive) but not yet in her working copy (named, with the
  reason).

A girl is not READY while pieces of her full source sit unfiled or
unaccounted. Nothing is silently absent.

## Where things live (the repo's existing layout — no parallel system)

- **Originals (pristine, read-only):** `downloads/` — archives + loose
  maker files, SHA-256-tracked in CHECKSUMS_SHA256.md, gitignored.
- **Working copies (Blender-ready):** `renders/gallery_work/<girl>/` —
  the established gallery convention; new extractions land in
  `renders/gallery_work/<girl>/src/`. SFM conversions live in
  `renders/gallery_work/sfm/`. Gitignored scratch by design; the
  manifests in this folder are the committed record of what is there.
- **Game exports:** `builds/siren_league_game/models/*.glb` (15 girls,
  model-wave manifests in `builds/siren_league_game/models/manifests/`).
- **GTA-format girls:** source archives in `downloads/`; verified pack
  staging in `builds/gta_batch_1/`; Rosa's assembled ped pack in
  `builds/rosa_ped/`; the league skeleton in `builds/league_skeleton/`.

## Readiness

- **READY** — Blender opens her today from her working copy.
- **PARTIAL** — source owned and fully accounted, but something named
  stands between her and Blender/game use (format conversion, a rig, a
  missing-from-source file, this machine's RAM, or the disk quota).
- **NO-SOURCE** — no usable source on disk; the route to get her is
  named.

## COUNTS (2026-12-04)

- **197 manifest entries covering 198 owned girls** (the Gerudo pack
  entry covers 2 ladies). Registry's 180 + Batch D's 11 (landed
  2026-12-03) + RenderHub Batch 3's 5 (landed 2026-12-04) + the Gerudo
  pair.
- **READY: 72 · PARTIAL: 124 · NO-SOURCE: 1**
- The PARTIAL block is dominated by the 94 GTA-format girls: their
  sources are complete on disk, but .ydd/.yft only become Blender files
  through the Sollumz reader, which is Windows-only (verified) — the
  route is the boss's PC, or FiveM-native use today. They are counted
  PARTIAL, never hidden.
- **Disk-quota warning:** the home-directory quota filled repeatedly
  during this build (the volume itself has ~48 GB free). It blocked the
  working-copy extraction of the last big archives (Yennefer, Lilith
  REWORK, most VFox DAZ sets, Raven, Wren) — every one of those girls
  is PARTIAL with the blocker named in her manifest and her archive
  fully inventoried. Freeing the documented scratch piles
  (renders/all_previews, route_battle_3d/work, GameplayFootball
  outputs ≈ 2.1 GB) bought the room for the 20 extractions that DID
  land. The structural fix is the boss's call (45 GB gallery_work pile
  and the browser session folders are the big consumers).

## New working copies prepared for this library (2026-12-04)

Karlach · Frieren · Midna (imp + Twili) · Mei · Juri Han · Junker
Queen · Morrigan · Kainé (both parts) · Nina (Free3D V3 pack) ·
Catwoman V3 pack · Huntress · Selene (Underworld) pack · Cipher · Ivy
Valentine · Zarya (+textures) · Millie · Lilith V2 (+most textures) ·
DAZ: Emmy · Laura Venn · Selene (HXD) · Clemence · Beatrice (G8).

---

## 1. SmutBase Blender originals — 50 girls

All: working copy in `renders/gallery_work/<girl>/` (or noted), maker
rig, textures complete per COMPLETENESS_AUDIT except where a gap is
named. Game export = the model-wave GLB where one exists.

| Girl | Source | Working copy | Game export | Readiness |
|---|---|---|---|---|
| Kasumi | SmutBase · Mustard | kasumi/Kasumi_model.blend | — | READY |
| Honoka | SmutBase · Mustard | honoka/Honoka_model.blend | — | READY |
| Ayane | SmutBase · Chrissy-Tee | ayane/Ayane_model.blend | — | READY |
| Mila | SmutBase · Mustard | mila/Mila_v1_1_2.blend | — | READY |
| NiCo | SmutBase · Mustard | nico/NiCo_model.blend | — | READY |
| Rachel | SmutBase · CHERRYX3D | rachel/rachel.blend | — | READY |
| Momiji | SmutBase · Darkness-Ringo | momiji/src/Momiji-Blender_model.blend | — | READY |
| Tina Armstrong | SmutBase · Mustard | tina/src/Tina-Armstrong_model.blend | — | READY |
| Christie | SmutBase · Mustard | renders/christie/christie_v1.blend | — | READY |
| Jill Valentine | SmutBase · Mustard (+ RE5 ped) | jill/jill_re3rem_v13.blend | — | READY |
| Claire Redfield | SmutBase · Mokujinh | claire/Claire by Mokujinh.blend | — | READY |
| Ashley Graham | SmutBase · Mokujinh | ashley/Ashley_Graham_v1.9.7_by_mokujinh.blend | — | READY |
| Ada Wong | SmutBase · keyd10iori (+ RE2 ped) | ada/Ada Wong.blend | — | READY |
| Chun-Li | SmutBase · Lacoux3D | chunli/Chun Li Model.blend (+ relinked copies) | — | READY (render OOMs on this VM — RAM note) |
| Cammy | SmutBase · lynya | cammy/Cammy_model.blend | cammy.glb | READY |
| Mai Shiranui | SmutBase · Digital Hell (+ 2 GTA peds) | mai/Mai Shiranui.blend | — | READY |
| Bayonetta | SmutBase · keyd10iori | bayonetta/bayonetta 1.1 model.blend | bayonetta.glb | READY |
| 2B | SmutBase · Likkez (+ 2B/A2 ped pack) | 2b/2b_smutba.blend + 2b_nude.blend | — | READY (source trait: body mesh IS her outfit) |
| Aerith Gainsborough | SmutBase · Mokujinh | aerith/Aerith_v2.2_by_mokujinh.blend | — | READY (render OOMs on this VM — RAM note) |
| Eve | SmutBase · Mustard | eve/Eve_model.blend | — | READY (render OOMs on this VM — RAM note) |
| Lara Croft | SmutBase · ChirpyChirp99 (+ casual ped) | lara/Survivor Lara Croft blend | — (export OOM) | PARTIAL — Rise outfit textures part 2 SOURCE-MISSING (maker's page); Main Outfit Assets Bundle owned but NOT-YET-FILED (quota) |
| Tifa Lockhart | SmutBase · Mustard | downloads/Tifa-FFVIIR-Mustard_tifa5_v1_11_0.blend (loose) | tifa.glb | READY (~5,300 shape keys stay in the source blend; GLB ships without them) |
| Shadowheart | SmutBase · Mustard | shadowheart/src/Shadowheart_model.blend | — | PARTIAL — 27/28 textures linked; one alt-hair UDIM set NOT-YET-FILED (link fix) |
| Android 18 | SmutBase · Mustard | android18/src/Android-18_model.blend | — | READY |
| Scarlet | SmutBase · Mustard | scarlet/src/Scarlet_model.blend | — | READY |
| Jessie Rasberry | SmutBase · Mustard | jessie/src/Jessie-Rasberry_model.blend | — | READY |
| Cassie Cage | SmutBase · Mustard | cassie/src/cassie_cage_v1.blend (1.18 GB) | — | PARTIAL — this VM OOMs on her; bigger-RAM pass |
| Mythra | SmutBase · Mustard | mythra/src/Mythra_model.blend | — | PARTIAL — 'BodyMark - smerared.jpg' decal SOURCE-MISSING (never in the maker's pack) |
| Aloy | SmutBase · Mustard | aloy/src/Aloy_v1.blend | — | READY |
| Tsukushi | SmutBase · Mustard | tsukushi/src/Tsukushi_model.blend | — | READY |
| Nina Williams | SmutBase · Mokujinh + Free3D | nina/src/Nina_Williams_T8_v1.2b blend + free3d_v3/ Poser pack | — | READY (V3 Poser pack needs rig — second format) |
| Reina | SmutBase · Mokujinh | reina/src/Reina Mishima blend | — | READY |
| Widowmaker | SmutBase (CC) + Open3DLab | widowmaker_bl/ + widowmaker_ow2/ blends | — | READY |
| Mercy | SmutBase (CC) | mercy/src/Mercy_model.blend | — | READY |
| Pharah | SmutBase | pharah/src/Pharah v5.3.45.blend | — | READY |
| Ana Amari | SmutBase · MrBag3D | ana/src/Ana-Amari_model.blend | — | READY |
| Symmetra | SmutBase · GREENGRASS | symmetra/src/Symmetra_model.blend | — | READY |
| Sombra | SmutBase · Dreamrider | sombra/src/Sombra_model.blend | — | READY |
| Sojourn | SmutBase · Dzooworks | sojourn/src/Sojourn_1.0_release.blend | — | READY |
| Illari | SmutBase · AlexaVL | illari/src/Illari_model.blend | — | READY (tone flag: her group shader renders pink-red — documented, not faked) |
| Brigitte | SmutBase · Kaepora | brigitte/src/Brigitte_model.blend | — | READY |
| Menat | SmutBase · hobossy | menat/src/Menatsf5.blend | menat.glb | READY |
| Laura Matsuda | SmutBase · Darber | laura/src/Laura-Matsuda_model.blend | laura_matsuda.glb | READY (fights animated in-game) |
| Marisa | SmutBase · Vana3d | marisa/src/Marisa_model.blend | marisa.glb | READY |
| Thrud | SmutBase · Plague99 | thrud/src/Thrud.blend | thrud.glb | READY (GLB import OOMs on this VM's editor) |
| Tanya | SmutBase · Plague99 | tanya/src/Tanya MK1.blend | — | READY |
| Jade | SmutBase · xzCrystal3D | jade/src/Mk11 Jade blend | — | READY |
| Jacqui Briggs | SmutBase · xzCrystal3D | jacqui/src/Jacqui blend | — | READY |
| Sindel | SmutBase · MrSmug | sindel/src/SindelBlenderFull.blend | — | READY |
| Julia Chang | SmutBase · Mokujinh | julia/src/Julia-Chang_model.blend | — | READY |

## 2. More Blender originals — 16 girls

| Girl | Source | Working copy | Game export | Readiness |
|---|---|---|---|---|
| Assumi | SmutBase · Mustard | assumi/src/Assumi_v2_Mustard.blend | — | READY |
| Female Draenei | SmutBase · Mustard | draenei/src/Female_Draenei_v7_Mustard.blend | — | READY |
| Gemma | Patreon free post → Drive · Akuma | gemma/src/Gemma v1.0.blend | — | READY |
| Julie | Open3DLab · Mokujinh | julie/Julie RAW port.blend | — | READY |
| Master Raven | Open3DLab · AD-8 Renders | masterraven/ ARP-rig + no-rig blends | master_raven.glb | READY (spine_02/03 unmapped — recorded) |
| FemHawke | SFMLab · Lazer81095 | sfm/femhawke.blend (converted) | — | READY |
| Ingrid | SFMLab · AniBun | sfm/ingrid.blend (converted) | — | READY |
| Nualia | SFMLab · LordAardvark | sfm/nualia.blend (converted) | — | READY |
| Caldreth | SFMLab · LordAardvark | sfm/caldreth.blend (converted) | — | READY |
| Malevola | SmutBase · Fryps | malevola/src/Malevola_model.blend | malevola.glb | PARTIAL — one outfit texture SOURCE-MISSING (24/25 in the maker's pack) |
| Lady Dimitrescu | SmutBase · GeneralButch | downloads/Lady-Dimitrescu_model.blend (loose) | — (export OOM) | PARTIAL — bigger-RAM export pass |
| Mileena | SmutBase · Mavixtious | model-wave extraction | mileena.glb | READY |
| Mei | SmutBase · gorodork | mei/src/Mei_definitive.blend (new) | — | READY |
| Frieren | SmutBase | frieren/src/Frieren rig.blend (new) | — | READY |
| Midna | SmutBase | midna/src/ imp + twili blends (new) | — | READY |
| Zarya | Open3DLab · nextr3d | zarya/src/Zarya_model.blend (new) | — | READY |

## 3. SFM-format girls — 3

| Girl | Source | Working copy | Game export | Readiness |
|---|---|---|---|---|
| Hsien-Ko | SFMLab · ThatSFMNoob | sfm/hsienko.blend (converted) | hsien_ko.glb | PARTIAL — her pack's PNGs are wired to no material in the blend (material job; all files on disk) |
| Nani Pelekai | SFMLab · JawSFM | sfm/nani.blend (converted) | — | READY |
| Female Dark Esau | SFMLab · VoidWillow | sfm/esau.blend (converted) | esau.glb | PARTIAL — same unwired-texture material job as Hsien-Ko |

## 4. Batch D Blender girls (landed 2026-12-03) — 11

| Girl | Source | Working copy | Game export | Readiness |
|---|---|---|---|---|
| Karlach | SmutBase · KenjjooNSFW | karlach/src/ G8F V4 FINAL blend + 211 files (new) | karlach.glb | READY |
| Lilith (Diablo v2.0) | SmutBase · Vana3D | lilith_v2/src/ blend + most textures (new) | lilith.glb | PARTIAL — a few texture files still inside the zip (quota aborts; all inventoried) |
| Lilith (Diablo REWORK) | SmutBase · Plague of Humanity | — (extraction quota-blocked) | — | PARTIAL — archives (743 MB) fully inventoried; extraction + bigger-RAM export pending disk room |
| Millie | SmutBase | millie/src/Millie_model.blend (new) | — (export OOM) | PARTIAL — bigger-RAM export pass |
| Yennefer | SmutBase | — (extraction quota-blocked) | — | PARTIAL — archives (1.24 GB) fully inventoried; extraction pending disk room |
| Kainé | SmutBase | kaine/src/ both rar parts (new) | — | READY |
| Ivy Valentine | SmutBase | ivy/src/Ivy-Valentine_model.blend (new) | — | READY |
| Cipher | SmutBase | cipher/src/Cipher_model.blend (new) | — | READY |
| Juri Han | SmutBase | juri/src/juri model .blend (new) | — | READY |
| Morrigan | SmutBase | morrigan/src/morrigan model 2.blend (new) | — | READY |
| Junker Queen | SmutBase · MikuArt3D | junkerqueen/src/JunkerQueen.blend (new) | — | READY |

## 5. DAZ girls (RenderHub, boss's own free account) — 14

All PARTIAL by format: DAZ content becomes a Blender file through
Diffeomorphic (in downloads/tools/). Zips are on disk in downloads/
and fully inventoried in each manifest. Extraction status per girl:

| Girl | Source | Sets on disk | Working copy | Readiness |
|---|---|---|---|---|
| Yasmin | RenderHub · VFoxGames | G8 + G9 zips | — (quota) | PARTIAL |
| Victoria | RenderHub · VFoxGames | G8 + G9 zips | — (quota) | PARTIAL |
| Ayame | RenderHub · VFoxGames | G9 zip | partial (11 files) | PARTIAL |
| Chloe | RenderHub · VFoxGames | G9 zip | partial (1 file) | PARTIAL |
| Selene (HXD) | RenderHub · Hyxod | zip | selene_hxd/src/ (68 files) | PARTIAL (format) |
| Clemence | RenderHub · UndeadCrabb | zip | clemence/src/ (20 files) | PARTIAL (morph base — rides on a G9 base) |
| Donna Ricci | RenderHub · Flaunts3D | morph zip | — (quota) | PARTIAL (morph only) |
| Emmy Kessler | RenderHub · Flaunts3D | morph zip | emmy/src/ (13 files) | PARTIAL (morph only) |
| Laura Venn | RenderHub · Flaunts3D | morph zip | laura_venn/src/ (13 files) | PARTIAL (morph only) |
| Luna | RenderHub · VFoxGames | G8 + G9 zips | — (quota) | PARTIAL |
| Vixen | RenderHub · VFoxGames | G8 + G9 zips | — (quota) | PARTIAL |
| Sarah | RenderHub · VFoxGames | G8 + G9 zips | — (quota) | PARTIAL |
| Eliana | RenderHub · VFoxGames | G8 + G9 zips | — (quota) | PARTIAL |
| Beatrice | RenderHub · VFoxGames | G8 zip only | beatrice/src/g8 (42 files) | PARTIAL — G9 zip (34.6 MB) secured in the account library, download failed 9× on 2026-12-04; retry from My Downloads |

Plus on disk, not counted as girls: **12 the Girls Morph Pack**
(GenDragon3D, 508 MB zip, inventoried) — 12 face morphs, not
individually named in any record.

## 6. itch.io free batch — 4 girls

| Girl | Source | Working copy | Readiness |
|---|---|---|---|
| Pippa Novak | itch.io · ManNeko | downloads/ loose blend + fbx + glb + textures (all 5 maker files) | READY |
| Raven | itch.io · Grigory Petrov | — (extraction quota-blocked; zip inventoried) | PARTIAL |
| Wren Halloway | itch.io · RetroStyle Games | — (extraction quota-blocked; zip inventoried) | PARTIAL |
| Huntress | itch.io · AHTu20 | huntress/src/ Huntress_Lite.glb + .fbx (new) | READY |

## 7. Landed singles + the Gerudo pack — 4 entries

| Girl | Source | Working copy | Game export | Readiness |
|---|---|---|---|---|
| Tzarina Katarin | SmutBase · Keoming | katarin/src/Katarin-Full/Katarin.blend | — | READY |
| Selene (Underworld) | Free3D | selene_underworld/src/ full Poser pack, 78 files (new) | — | PARTIAL — NO skeleton in source; route: rig on the league skeleton. Team: the Cutters (2026-12-04 ruling) |
| Paloma Duarte (Baker) | 1DesignTool | downloads/Day-of-the-Dead-Baker_model.glb (loose) | baker.glb | READY (stylized 25-bone rig — can't take UAL clips) |
| Savera + Tamira (Gerudo Pack) | Open3DLab · deadvnytri | gerudo/Gerudo_Pack_deadvnytri.blend | — | PARTIAL — hair normal texture SOURCE-MISSING (absent from the maker's pack); pack may hold more ladies (archive check owed) |

---

## 8. GTA-format girls — 95 entries

Every girl below: **source complete on disk** (archive in downloads/,
SHA-256 in CHECKSUMS_SHA256.md, full file inventory in her manifest),
**rig = GTA 5 skeleton family**, **textures complete in her archive**
per the ped audits except where noted. All are **PARTIAL** for one
shared reason: a Blender working copy needs the Sollumz reader
(Windows-only, verified on this machine) — route: the boss's PC with
Sollumz (in downloads/tools/), or FiveM-native use today, which needs
no conversion at all. Game export column is "—" for all except Rosa.

### 8a. Atlanta Alphas stock girls (8)
Rosa Delgado (PARTIAL-plus: add-on ped pack assembled in
builds/rosa_ped/ — the only missing component in ANY download is her
head mesh, route: extract from the boss's own GTA install, PC_STEPS.md)
· Summer Brooks · Coral Reyes · Tara Vale (source = the boss's own
GTA 5 game files; no download exists or is needed) · Diamond Cole ·
Ruby Hart · Lexi Lane · Brenda "Brick" Mason (Better Muscle file is
REPLACE-type, held out of the install pack — recorded).

### 8b. Nivinha modded stock peds (16)
Natasha Ferro · Liz Marano · Mercedes Kane · Candy Rourke · Vivienne
Ashford · Roxy Delane (face + lace top only in source — no nude body
texture, recorded) · Ines Duarte · Amanda · Georgina Cheng (physics
donor) · Maryann (physics donor) · Felicity Grant · Miranda · Dana
Whitaker · Billie Sandoval (these three share the
Miranda-Cop-and-Ranger archive) · Lena Fischer (face-only head texture
in source, recorded) · Janet Pruitt (HEAVY physics donor; extracted
donor copy in builds/gta_batch_1/physics_donors/janet).

### 8c. Sims 4 girls (4)
Megan Doyle · Ashley Reed · Kayla Frost · Vanessa Cruz — all four
inside the one Sims 4 Custom Female v3.0 pack (2 models × 2 skins).

### 8d. Named candidate peds (2)
Sophia Lin · Harley Quinn. (Ada Wong's and Mai Shiranui's peds are
second formats of their §1 rows.)

### 8e. Batch 6 add-on peds (6)
A2 · Kira Volkov · Sofia Herrera · Cindy Aurum · Ronin · Bianca
Serrano (2 fan-made "Lucia" peds, 1 girl — naming rule applied).

### 8f. Batch 7 add-on peds (11)
Black Cat · Estella Romano · Hitomi · Seori · Psylocke · Catwoman
(Telltale ped + Free3D V3 Poser pack — the V3 pack was extracted for
this library, 34 files, needs a rig) · Lilith (Borderlands) · Poison
Ivy · Wonder Woman (ped filed fine; her BLENDER archive is CORRUPT —
CRC error, no textures inside; route: re-download from the maker's
SmutBase page) · Jinx · **Fernanda Alves — NO-SOURCE: her download is
a texture set only, no mesh exists in it; she rides on an external
base ped that does not exist on GTA5-Mods; route: source a compatible
base ped or build her onto MP Female components.**

### 8g. Batch 8 diversity peds (6)
Storm · Yor Forger · Jiyingying · Black Widow · Adult Clementine ·
She-Hulk.

### 8h. Ped Collection girls (25)
Ped Collection 2022 Part 01 (14): Adriana Voss · Monica Hale · Priya
Raman · Greta Lindqvist · Juno Park · Sadie Larkin · Kerry McIntosh ·
Frankie Russo · Destiny Starr · Joanie Krell (same girl as the
standalone Bikerchic physics ped — donor copies in
builds/gta_batch_1/physics_donors/) · Poppy Mich · Tonya Reese ·
Britta Sorensen · Scarlett Vane.
Ped Collection 2021 (11): Kelsey Ward · Tanya Whitfield · Tiffany
Cross · Amber Sloane · Heather Blythe · Ginger Malloy · Heidi
Brunner · Maude Ellery · Sana Iqbal · Zoe Lindgren · Romy Castellano
(the last three have no ped-audit entry — recorded, not guessed).

### 8i. Carolina stock pool (12)
Tasha Greer · Nadia Petrova · Ebony Slater · Shanice Boyd · Marla
Eddings · Debbie Kowalski · Rochelle Vance · Bambi Sorrel · Alana
Prescott · Winnie Callahan · Keisha Freeman · Latonya Pierce — stock
peds; source = the boss's own GTA 5 game files (OpenIV/CodeWalker
route, tools on disk).

### 8j. K/DA ALL OUT pack (5)
Ahri · Akali · Evelynn · Kai'Sa · Seraphine — one archive, loose ped
files; a dlc build is owed before any of them appears in game
(builds/gta_batch_1 verify).

---

## 9. Named gaps — every one, with its route

**SOURCE-MISSING (never in the maker's download):**
1. Lara Croft — Rise outfit textures part 2 → maker's SmutBase page.
2. Mythra — 'BodyMark - smerared.jpg' decal → exists nowhere in her
   pack; maker-side only.
3. Malevola — one outfit texture (24/25 present) → maker-side only.
4. Gerudo pack — hair normal texture → absent from the source pack.
5. Wonder Woman (Blender format) — archive corrupt (CRC) →
   re-download from the maker's SmutBase page (official/free only).
6. Fernanda Alves — no mesh exists in her download (texture set
   only) → needs a base ped (see §8f).
7. Rosa Delgado — head mesh exists in NO download → the boss's own
   GTA install (PC_STEPS.md step 4).

**NOT-YET-FILED (owned, on disk, named blocker):**
1. Disk quota (home directory) — Yennefer + Lilith REWORK extractions,
   most VFox DAZ extractions, Raven + Wren extractions, Lara's Main
   Outfit Assets Bundle, the last few Lilith V2 textures, Ayame/Chloe
   partial extractions. All archives fully inventoried in their
   manifests; extraction is a rerun of the same scripts when the quota
   has room. Structural fix = boss's call on the big local piles.
2. This VM's RAM — game exports for Millie, Lilith REWORK, Lara
   Croft, Lady Dimitrescu; renders for Cassie Cage (filed blend is
   1.18 GB). Route: bigger-RAM pass.
3. Material wiring — Hsien-Ko + Female Dark Esau: textures all on
   disk, wired to no material in their converted blends.
4. Rigging — Selene (Underworld), Catwoman V3, Nina V3 (Poser packs,
   no skeletons): route = league-skeleton rig pass.
5. Beatrice G9 zip — in the boss's RenderHub library, download
   retries on a later auto-run day.

**NO-SOURCE beyond the owned set (pointers, not library entries):**
- Dani Vega — NOT OWNED (registry §19): paperwork gap in CREATORS.md
  §15; route = the maker's RenderHub page.
- The 44 Sketchfab/CGTrader girls (registry §17) — the download run
  is DEAD (blocked on the Sketchfab Google sign-in); nothing is on
  disk; route = relaunch that run after the sign-in is completed.
- Queued girls (registry §18: RenderHub queue + DeviantArt list) —
  land through the daily auto-run / the DeviantArt sign-in; each gets
  a manifest the day she lands, like Luna/Vixen/Sarah/Eliana/Beatrice
  did today.
