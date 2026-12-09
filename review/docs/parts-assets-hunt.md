# XXXSL — Top-level industry-standard parts & assets to BUILD the kits (all 13 teams)

Date: Dec 6, 2026
Marquis, Dec 6, 2026: "how do we find top level industry standard parts and assets to make them from either from my files in Bannon, Western heart, WWE 2k26 labeled files that are mine I made and labeled 2j26, or thing u made like that from def jam, Tekken, etc names from any of my repos or from open source and modding communities to make all these and the rest and the lack of attires where they wear nothing but sports gear, or accessories, or both, with uniform or casual clothes obstruction on there bodies, and then with clothed and uniform options and swaps as well as accessories and gear swaps and etc"

**Corrections (Marquis, Dec 6, 2026):**
- WWE files are labeled **"WWE 2k26" OR "WWE 2k"** — search "WWE 2k26" / "WWE 2k" / "2k26" / "2k". **NOT "2j26"** — that was a typo in the original brief.
- **Attire defaults: DEFAULT is bare bodies** — with the ability to swap ANY parts in or off, interchangeable. **EXCEPT Carolina Clothed's: defaults are WITH clothes, secondaries are with bikinis, bare bodies for Carolina are made later (not now).**

**Source files (detail):**
- [parts-assets-hunt-repos.md](sandbox://workspace/xxxsl/parts-assets-hunt-repos.md) — Marquis's own repos, 444 lines, 174 rows, all paths verified in live listings
- [parts-assets-hunt-opensource.md](sandbox://workspace/xxxsl/parts-assets-hunt-opensource.md) — open source + modding, 217 lines, 105 links, all returned by web search Dec 6, 2026
- [parts-assets-hunt-variants.md](sandbox://workspace/xxxsl/parts-assets-hunt-variants.md) — attire variants + swaps mapped to the three systems

Nothing written to GitHub. No paid models downloaded. No proprietary Steam / commercial-game assets used as sources.

---

## 1. Headline — the WWE 2k26 files are NOT Marquis-made meshes

`mhvnsnt/WWE-2k-repo` (private, ~119 GB) is the commercial game itself: FitGirl repack bins (`fg-01/02/03.bin`, 61.9 + 27.9 + 25.6 GB), extracted 2K26 `.cak` archives (`bakedfile02.cak`, `bakedfile50.cak`), `WWE2K26_x64.exe` split into 25 MB parts, plus the CAK toolchain (AuroraForge). Same content mirrored in `Bannon/2k26-raw/` (verified identical `extracted/2k26` + `extracted/fg04` layout). **Commercial rip — NOT usable as kit parts.**

The only "2k26" files that are Marquis's own work are the indexes/catalogs built around the commercial files (CAW catalogs, CAS-screen JSONs, retarget scripts) and one retarget (`Bannon/assets/retargeted-2k26rig/cain_elias_2k26rig.glb` split parts — original Cain Elias mesh retargeted ONTO the commercial 2K26 rig; mixed provenance).

Code search: `2k26` = 0 hits (does not index filenames/binaries); `WWE 2k` = 15 hits, `WWE` = 59, `Tekken` = 119, `Def Jam` = 38 — almost all mentions in `physics-playground-pwa` docs, not files.

**"What u made like that from Def Jam, Tekken, etc" — the honest answer:** western-heart holds a huge parts catalog system (7,424 catalog / 7,960 index entries) and per-game teardown dirs, but most rows are **pending = name-only, no geometry** — Def Jam: 2,624 entries, 100% pending POINTS conversions, no meshes. Tekken 7: `SK_CH_*` skeletal-mesh GLBs are commercial Bandai Namco rips — NOT usable. Def Jam: ISO is a GitHub Release only, no meshes anywhere. DOA4: manifest says "No part files extracted yet", `parts: []`. Do NOT cite 7,424 / 7,960 as usable parts.

---

## 2. Usable NOW from Marquis's own repos (verified paths)

### 2a. AshLane set — the single best reusable kit-part pool
`western-heart/customization/parts/ashlane/` (mirrored at `Bannon/assets/customizer/`). README: "Owner's own assemblies. Hair parts derived from Quaternius CC0 packs (recolored); chains/masks/boots are owner-made." Attach bones in each `manifest.json`; hair → `mixamorig:Head`, chains → Neck/Spine2 (skinned, ship ~8× oversize).

- Hair (5 GLBs): `hair_echo_long_green.glb`, `hair_hollow_long_black.glb`, `hair_static_blond_beard.glb`, `hair_theory_locs_beads.glb`, `hair_theory_locs_pinned.glb`
- Gloves (8): boxing L/R, MMA L/R, opera_theory L/R, street L/R
- Footwear (8): sneaker_high L/R, sneaker_low L/R, theory_boot L/R, **wrestling_boot L/R**
- Masks (7): bandana_black/camo/red, hollow_superdragon, luchador_azul/crimson/sombra
- Hoods (2): `hood_purple_robe.glb`, `hood_purple_robe_dark.glb`
- Wristbands (6): pad L/R, sweatband L/R, wrap L/R
- Chains / jewelry (4 rigged): `chain_bannon_piece_rigged.glb`, `chain_diamond_ice_rigged.glb`, `chain_gold_ashlane_rigged.glb`, `chain_wizard_gang_rigged.glb`
- Plus: CC0 hair — 8 Quaternius glTF styles in `customization/parts/hair/cc0/` + `quaternius/` and `assets/characters/quaternius/`; face paint — 12 PNGs in `Bannon/assets/customizer/facepaint/`; ring — `Bannon/assets/ring/bannon_ring.glb`

**Gap in AshLane:** no helmets, no shoulder pads, no jerseys, no belts/harnesses/garters, no jewelry beyond the 4 chains, no boots beyond the 4 footwear styles.

### 2b. Cape Jones attire-2 pieces — owner-built
`cape-jones/3d-assets/attire2-pieces/cj_attire2_pieces.blend` — 15 owner-built pieces: `CJ_A2_DominoMask`, `CJ_A2_Cowl`, `CJ_A2_Cape`, `CJ_A2_Gauntlet_L/R`, `CJ_A2_Boot_L/R`, `CJ_A2_Belt` + 4× `CJ_A2_Pouch_*`, `CJ_A2_Emblem`. Unfitted blanks at approximate CJ head scale, placeholder colors. Builder: `build_attire2_pieces.py`.

### 2c. Bannon originals — whole-body models, parts must be separated
`Bannon/assets/models/` — 136 GLBs, incl. ~30 baked attire variants: Cain Elias gear/ring/snakeskin, Onyx corset/street/straightjacket, Triple XXX suit/tights/trunks, Wreck Patterson attire2/3, Cody wrestling gear, BANNON rigged/rig-ready/skinned. Plus 28 Tripo originals in `models/Models tripo3d/` (Onyx outfits, Cody wrestling gear).

### 2d. XXXSL itself — catalogs + specs, but kit/mesh files are NOT in the repo
- `wardrobe/wardrobe_catalog.json` — 202 girls, 446 attires (catalog only, not meshes)
- `builds/kits/<team>_home/` — each folder contains ONLY `KIT_README.md`; the `.ytd`/`.ydd` files (checksums listed) are NOT in GitHub — retrieve from the game disk / `downloads/`, not from GitHub
- `builds/siren_league_game/models/` — 16 export manifests + `.glb.import` sidecars only, no `.glb` files in the repo
- Cloth-physics donors: `builds/gta_batch_1/physics_donors/` — BikerChic v1.0/v1.1, Janet — the named route for real cloth physics
- `ASSET_GAPS.md` (Dec 3, 2026): helmets ❌, shoulder pads ❌, gloves ❌, boots/cleats ❌, football-cut jersey master ❌, Carolina one-piece swim ❌, wrestling ring ❌

### 2e. NOT usable — commercial rips, named plainly
WWE 2K26/2K25 FitGirl bins + `.cak` + exe parts; WWE 2K22 superstar GLBs + SvR 2006 Cena (`Bannon/models/Models tripo3d/`); per-superstar `Bannon/assets/models/2k26/` dirs; 2K19 `.pac` packs (WWE-2k-repo PR #1, NOT merged; `Bannon/assets/2k19-packs/`); WWF No Mercy meshes — README claim "2,431 attire meshes" is **not supported** by `no-mercy/models/manifest.json` (3,570 entries: 2,421 unlabeled, mostly arena/stage geometry; only 10 belts, 7 bras, 7 shirts, 14 shorts, 3 pads labeled); WrestleMania XIX OBJs (126 wrestlers); Tekken 7 `SK_CH_*` GLBs + per-character teardown dirs; Def Jam ISO + POINTS catalogs; DOA4 GLBs (272 claimed, not located — only `teardown/dead-or-alive-4/models/chrone-pkg00-assembled-v1.glb` verified).

---

## 3. Open source + modding — best verified source per part

**Recommended base — pick one, don't mix: Quaternius Universal Base Characters — CC0** — https://quaternius.itch.io/universal-base-characters — FBX/OBJ/Blend/glTF, humanoid rig, 6 bodies (Superhero/Regular/Teen × M/F), 20 hairstyles. Pairs with Modular Outfits (CC0, 62 parts) and Universal Animation Library. Kenney Animated Characters Protagonists (CC0) and KayKit Adventurers (CC0) are low-poly fallbacks only — outfits baked on, fantasy theme.

| Part | Best verified source | Licence | Format |
|---|---|---|---|
| Helmet / visor | Vinish Football Helmet — https://vinish.dev/free-3d-models/helmets | CC BY 4.0 | GLB/OBJ/STL, Face_Mask + Chin_Strap nodes |
| Helmet alt | Saidrax Football Helmet — https://sketchfab.com/3d-models/football-helmet-511c9263ce4f406cb3c144d3a12cb51f | CC BY | glTF, 34.9k tris |
| Shoulder pads | 3DAssets.dev shoulder pad assembly — https://3dassets.dev/assets?style=low-poly&page=111 | Free, no attribution per site | GLB, 624 tris |
| Jersey / crop top / tank | Atraxium Top06 — https://sketchfab.com/3d-models/top06-4653d67ab3904321b6222ca19d18db97 | CC BY | glTF, 8.3k tris |
| Sports bra / bikini top | Virtual Pandora Sport Bra — https://sketchfab.com/3d-models/sport-bra-473d0ab58a594ff7aa7729ae1b816fcb | CC BY | 10.4k tris, CLO3D |
| Bikini bottoms / boy-shorts | danigamer Bikini — https://sketchfab.com/3d-models/bikini-10bdff4280da4062959842f9936f942f + Dolphin shorts — https://sketchfab.com/3d-models/dolphin-pants-set-b922e052102f4379b7e2b56078132683 | CC BY / Free Standard | 3.7k / 23.6k tris |
| Shorts / pants | Vinish Athletic Shorts — https://vinish.dev/free-3d-models/pants-shorts-and-skirts | CC BY 4.0 | GLB/OBJ/STL |
| Knee-high socks | oscarherry3d Socks — https://sketchfab.com/3d-models/socks-3d79cc9684bd4c6094e1c0778e334ce4 | CC BY | 3k tris — lengthen to knee-high |
| Cleats / boots | Evan Schimming Football Cleats — https://sketchfab.com/3d-models/football-cleats-by-evan-schimming-5d2c970590ee4ac49f873c84e492e6ee | CC BY | 50k tris |
| Gloves | 3DAssets Hockey Gloves (pattern) — https://3dassets.dev/assets?category=props&style=realistic&page=106 | Free, no attribution per site | GLB, 1.9k tris — **no verified football glove found, GAP** |
| Elbow / knee pads | 3DAssets Knee+Elbow Pad Set — https://3dassets.dev/assets?category=props&page=135 | Free, no attribution per site | GLB, 544 tris |
| Wrist tape / wristbands | ownband wristband — https://sketchfab.com/3d-models/ownband-style-bedruckt-x-farbig-24218ffc6839474b8b4e90153881ba30 | Not stated — check page | 14.3k tris |
| Arm sleeves | **GAP** — build as tube from base arm | — | — |
| Eye black | **GAP** — face-paint texture, no mesh | — | — |
| Mouthguard | AlphaGrade MouthGuard — https://sketchfab.com/3d-models/alphagrade-mouthguard-6bc5f2a7188e490ca398c8825f7cfe3c | Not stated — check page | 126.7k tris, decimate |
| Chin strap | Vinish helmet Chin_Strap node — https://vinish.dev/free-3d-models/helmets | CC BY 4.0 | GLB |
| Belts | DeepDown Leather Hips Belt — https://sketchfab.com/3d-models/leather-hips-belt-bondage-portupeya-0b3ba61704dc45c6bd60b465460a8808 | Not stated — check page | 58.8k tris, 4k, quad |
| Harnesses | DeepDown 5-colour harness set — https://sketchfab.com/3d-models/five-leather-portupeya-harness-bondage-set-ceeb6bf06a154c6d8f62e6f74c44ad63 | Not stated — check page | 231.5k tris, black/red/orange/pink/rich |
| Garters / garter belts | lil_lunamoth / Atraxium Celestial Leg Garter — https://sketchfab.com/lil_lunamoth | CC BY per collection — verify page | — |
| Leg straps / arm straps | Reuse harness/garter + Punk Bracelet — https://sketchfab.com/3d-models/punk-bracelet-slimmest-version-5-4de24cf062a540e99bbd41b8006bbc45 | Not stated — check page | Low-poly, PBR |
| Lingerie | Atraxium Lingerie01 — https://sketchfab.com/3d-models/lingerie01-e2420b25084c4d549ca8632a284eb19a | CC BY | 14k tris |
| BDSM / goth / wrestling | DeepDown harness + hips belt + Punk Bracelet; CGTrader latex — https://www.cgtrader.com/free-3d-models/character/woman/latex-clothing-mask-character | Royalty Free | FBX/OBJ/C4D |
| Jewelry — necklace/choker | Atraxium Necklace02 / Choker02 — https://sketchfab.com/3d-models/necklace02-579e9f5e024c46b888f7634bad244f8a / https://sketchfab.com/3d-models/choker02-5f14baa47cc540fc84ba5d756bc3dee9 | CC BY | — |
| Jewelry — earrings/rings/watch | Vinish jewelry — https://vinish.dev/free-3d-models/rings-and-jewelry ; watches — https://vinish.dev/free-3d-models/smartwatches-and-wearables | CC BY 4.0 | GLB |
| Hair | Quaternius base, 20 hairstyles — https://quaternius.itch.io/universal-base-characters | CC0 | Included with base |
| Tattoos | **GAP** — paint into skin texture / decal plane | — | — |
| Numbers / name decals | **GAP** — build in-house PNGs in team fonts (Playball for Florida, S.T.A.R.S. swash for Stars) | Own work | PNG decal |
| Team badge decals | **Own logos** in `workspace/xxxsl/logos-generated/` — clean-alpha PNGs | Own work | PNG decal |

**Best kitbash creators (one-stop shops):** Atraxium (https://sketchfab.com/atraxium, 104 models, CC BY) + lil_lunamoth (https://sketchfab.com/lil_lunamoth, 47 models, CC BY) — 100+ CC BY women's small parts in one style. Vinish.dev (CC BY 4.0, GLB) and 3DAssets.dev (free GLB) for clean game-ready gear.

**License flags — honest:**
- **DAZ Genesis 9: NOT free for game use.** Genesis 9 Starter Essentials — https://www.daz3d.com/genesis-9-starter-essentials — $0 base + **$50 Interactive Licence per product**. Standard licence = 2D renders only. Do not ship DAZ mesh without buying it per product. Pirate mirrors (ZoneGFX/DesireFX) — do NOT download from them.
- **GTA5-Mods / FiveM: retextures of Rockstar meshes, licence almost always unstated.** Usable inside GTA V / FiveM only, not as standalone-game assets. Pipeline: fit CC meshes to `mp_f_freemode_01`, use Build Clothes — https://gta.mics.dev/tools/blog/make-fivem-addon-clothing-from-3d-model — to get .ydd/.ytd/.ymt. Cheerleader Set Halloween is DEAD. Do NOT pay for big paid FiveM female packs (e.g. THRYVEX, €35.74, licence unstated).
- **SmutBase / Open3DLab / SFMLab: free to download, licence per-upload, mostly unstated, NOT verified by moderators.** No specific SmutBase model was verified — no SmutBase model URL is claimed. SFMLab examples are game rips (Dragon Age, FFVII, Fire Emblem) — DO NOT USE commercially. Use only as construction reference.
- **CGTrader:** Royalty Free per listing, no standalone redistribution. **RenderHub:** Extended Use per item, mostly paid $5–$9. **Poly Pizza:** per-model CC0/CC-BY, hub only, no specific model ID verified. **OpenGameArt / itch.io:** mixed per-asset licences, check each file.

---

## 4. Attire variants + swaps — mapped to the three systems

**Defaults (Marquis Dec 6, 2026 — correction):**
- **D0 — league default, all teams EXCEPT Carolina: bare body** — ON: bare body (layer 0) + hair (slot 2) + tattoos (slot 10, if present). OFF: everything else, swap in as needed.
- **D0-Carolina — Carolina Clothed's only: WITH clothes** — clothed jersey (11) + shorts/pants (4) + shoes (6) + hair + tattoos + numbers/badge decals on jersey. **Carolina secondary: with bikinis.** **Carolina bare bodies: LATER — not now.**

Three systems: (1) ATTIRE — uniform / bikini / nude, (2) ACCESSORIES — jewellery, wristbands, belts, glasses, hair, (3) SPORTS GEAR — helmet, pads, gloves, boots, guards. GTA slots: 0 head, 1 mask, 2 hair, 3 arms/torso, 4 legs, 5 hands/gloves, 6 feet, 7 necklace, 8 undershirt, 9 armour/vest/pads, 10 decals, 11 top/jacket. Props: hat/helmet, glasses, earrings, watch.

| Variant | ON | OFF |
|---|---|---|
| **(a) Nothing but sports gear** | Helmet+visor, chin strap, mouthguard, shoulder pads (9), knee-high socks, cleats (6), gloves (5), elbow/knee pads, wrist+finger tape, arm sleeves, eye black, hair (2), tattoos, numbers/badge decals on pads/skin (10) | Bikini top/bottoms, jersey/crop/tank, shorts/pants, ALL accessories (belts, harness, garters, straps, lingerie, BDSM/goth/wrestling, jewelry) |
| **(b) Nothing but accessories** | Belts, harnesses, garters/garter belt, leg straps, arm straps, lingerie, BDSM/goth/wrestling parts, jewelry (7 necklace, earrings/watch props), wrist tape/wristbands, hair, tattoos | ALL sports gear, bikini, uniform, casual, numbers/badge decals |
| **(c) Gear + accessories** | Everything ON in (a) + everything ON in (b) — incl. garter + knee-high socks together | Bikini, uniform, casual |
| **(d) With uniform** | (d1) Football: bikini (8/4) + pads over bikini + helmet/visor + socks, cleats, gloves, elbow/knee pads, wrist tape, eye black, numbers/badge on pads+bottoms; football-cut jersey only as alternate. (d2) Basketball: sports-bra kit + sleeveless jersey (11) + shorts (4) + socks/shoes + wrist tape, numbers/badge on jersey+shorts | (d1) all accessories; (d2) helmet, pads, gloves, elbow/knee pads, mouthguard, all accessories |
| **(e) With casual clothes** | Casual top (T-shirt/tank/long-sleeve sports-bra/crop tee, 11), casual shorts/pants (4), casual shoes (6), belts, jewelry, hair, tattoos; themed harness/garter/lingerie only in themed casual | Uniform, ALL sports gear; bikini OFF as outerwear (ON as under-layer) |
| **(f) Clothed options** | (f1) long-sleeve jersey; (f2) tank ("SAN ANTONIO"/"ATLANTA" back print); (f3) warm-up jacket+pants; (f4) football-cut jersey + full pants; (f5) themed clothed — all with shorts/pants, socks, shoes, numbers/badge on jersey; belts/jewelry optional | Bikini/nude layer visible — never; gear OFF except flagged (f)+(d1) combined |
| **(g) Uniform options** | Pick one: (g1) football pads+bikini DEFAULT; (g2) basketball sports-bra kit; (g3) crop top+shorts; (g4) tank; (g5) football-cut jersey over pads+pants ALTERNATE; (g6) warm-up jacket; (g7) themed variant | The non-chosen uniform sub-variants; accessories OFF in game variants |
| **(h) Swaps** | One piece per swap, slot unchanged, rest untouched. (h1) accessories: belt, harness, garter, leg-strap, arm-strap, lingerie, jewelry, BDSM/goth/wrestling, wrist tape→wristband→bracelet. (h2) gear: clear visor→bar face-mask (Riddell), helmet colour, pads+decal, gloves, elbow↔knee pads, sock colour, cleats→boots, plain→team-name arm sleeve, mouthguard colour, knee pad→hinged brace. (h3) uniform: football↔basketball, jersey↔crop, jersey↔tank, football-cut↔pads-only, home↔themed, shorts↔pants, tie-front bikini↔sports bra, tie-side↔boy-shorts. (h4) casual: T-shirt↔tank↔long-sleeve↔crop tee, shorts↔pants, shoe swap, casual↔clothed, plain↔themed casual | A swap never turns another system ON/OFF |

**Exceptions:** Carolina overrides (a)–(c) — clothed base stays ON, bikini never turns ON as default (it is her secondary). Wrist tape is the one piece in both systems (accessory + gear). Numbers are never OFF in a game variant — only the surface changes (pads 8/18 refs, bottoms 6/18, skin 4/18). Pads go OVER the bikini, not over a jersey — 16/18 refs.

---

## 5. Per-part HAVE vs NEED (league-wide, all 13 teams)

- **HAVE-base — free/open-source file to retexture/fit (7):** helmet/visor (Vinish CC BY 4.0 / Saidrax CC BY), shoulder pads (3DAssets / Daniel Louis), sports bra/bikini top (Virtual Pandora CC BY), bikini bottoms/boy-shorts (Batch 1), cleats/boots (3DAssets / Evan Schimming CC BY), gloves (3DAssets receiver gloves + Sketchfab buh — UPDATED from NEED), elbow/knee pads (3DAssets Knee+Elbow Pad Set — UPDATED from NEED).
- **HAVE-2D only — design image, no 3D asset (10):** jersey/crop top/tank, shorts, belts, harnesses, garters, leg straps, arm straps, lingerie, BDSM/goth/wrestling parts, jewelry. Expanded-accessories 2D exists for 10/13 teams; **NEED-2D for HellHounds, Mythics, Florida Fighters**.
- **NEED-make — no ready file, build it (9):** knee-high socks (no source, never specced; most-visible gap, 15/18 refs), wrist tape (cheapest fix, 12/18 refs), arm sleeves, eye black (face decal), mouthguard, chin strap (with helmet), tattoos, numbers/name decals (0 produced league-wide), team badge decals.
- **NEED-3D — all 27 rows:** no .glb/.tscn exists for any of the 13 kits yet. Hair is HAVE-system (slot 2, Quaternius 20 styles CC0) but needs a physics/clip check (Wiggle 2 `bake()` Blender 4.0 fault).
- **NEED-2D also:** tank top for 12 teams (Stars only), football-cut jersey for 12 teams (Stars only), warm-up jacket for all 13 (Stars 5th variant owed), casual clothes for all 13.
- **Gaps with no verified free source:** arm sleeves, eye black, tattoos, numbers/name decals, team badge decals (build in-house as textures), football gloves, wrestling singlet. **No SmutBase model URL verified. No specific Poly Pizza model ID verified.**

**Still MISSING in Marquis's repos (nothing closes these):** helmets (incl. clear-visor LFL-style), shoulder pads (incl. HellHounds spiked pads), league boots/cleats beyond one wrestling-boot style, football-cut jersey master texture, Carolina full-coverage one-piece swim mesh, belts/harnesses/garters/leg straps/arm straps/jewelry beyond the 4 chains, wrestling-ring model.

---

## 6. Priority pull list — what to pull first

**San Antonio Stars first (Jill Valentine, captain — prove on ONE girl first):**
1. Knee-high socks — tube mesh + texture, white with teal/pink star band (oscarherry3d Socks CC BY, lengthen to knee-high)
2. Wrist tape + finger tape — texture band + cylinder mesh
3. Numbers/name decals + team badge decals — in-house PNGs, Stars #2 swash font (NOT Sansita), S★T★A★R★S
4. Gloves + elbow/knee pads — pull 3DAssets.dev Stadium Kit / pad set, retexture white with hot-pink trim
5. Helmet + shoulder pads retexture — Saidrax helmet + Daniel Louis pads, Stars colours (white / bright yellow-gold / teal / emerald green 4th / hot pink edges)
6. Arm sleeves — tube mesh, "SAN ANTONIO" in Stars wordmark script
7. Eye black — face-texture decal
8. Tank-top variant, warm-up jacket, accessories 3D pass (belt, harness, garter, leg/arm straps, lingerie, jewelry)

**Cairo Sphinxes next (Ana Amari):** same pull order, orange / white / dark grey + emerald green 4th + bright yellow/gold, sphinx badge decals, Playball is NOT their font — use their logo lettering.

**Then the rest (13 teams):** football-cut jersey master (0/72 — as an alternate per team, not the default), socks for all 13 teams (one mesh, 13 textures), wrist tape for all 13, decal pass for all 13, garter/choker nude-layer only, locker-room/shower scene props, mouthguard, chin strap, knee brace, towel, tattoos, ankle socks last. Casual clothes + clothed options after the game kits (Carolina first — clothed is her default).

**How to build:** Lock ONE base (Quaternius Universal Base Characters, CC0, Female). Build ONE kit template in Blender on that base, duplicate 13× and recolour materials/textures only — do NOT remodel per team. Numbers/names/badges are textures, not meshes. For GTA 5: fit to `mp_f_freemode_01`, run Build Clothes to .ydd/.ytd/.ymt. For Godot: SoftBody3D + Jolt cloth, Blender cloth bake, Wiggle Bones / Jiggle Physics for hair/loose hems. Keep a `CREDITS.md` with every CC BY author + URL. Do NOT ship a file whose licence you did not read on its own page.

**Do NOT build / do NOT use:** belt/harness for the game kit is now ALLOWED (Marquis Dec 6 scope override) — the old "do NOT build" note is superseded. Do NOT pull WWE 2K26/2K22/2K19, Tekken 7, Def Jam, DOA4, No Mercy, WrestleMania XIX, or any Steam/commercial game rip as kit parts. Do NOT ship DAZ Genesis 9 mesh without the $50 Interactive Licence per product. Do NOT ship Rockstar-mesh retextures as XXXSL originals outside GTA V / FiveM. Do NOT use branded Nike/Adidas/Puma/NFL scans.
