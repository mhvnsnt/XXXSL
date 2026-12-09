# WWE 2K / Tekken — Slot Taxonomy & Legal Fillers for XXXSL

**Date:** 2026-12-06
**Scope (revised):** Public slot / customisation organisation only, plus open-licensed assets that can legally fill those slots in a shipped game.
**Out of scope / removed:** No extraction, ripping, archive-decoding or converter instructions for commercial WWE 2K or Tekken files, and no recommendation to reuse their meshes/textures. The actual meshes, textures and art in those commercial games are copyrighted assets — they are not cleared for reuse or distribution in another game/repo, regardless of how a piece is categorised in-game. What *is* reusable from them publicly is the **organisational idea**: the names and grouping of slots, which XXXSL can adopt as its own taxonomy and then fill with its own / CC0 / CC-BY assets.
**Repo context used:** `mhvnsnt/XXXSL` docs summarised in the parent audit (`PUSH_BINARIES.md` itself states: do NOT add WWE 2K26 commercial files, Tekken 7 commercial GLBs, or any commercial rip to the repo), plus the builder's finding that on disk there were only whole-game archives / whole-character files and name-only CAW catalogues — i.e. no separable, legally-clear piece library was in hand. This report does not attempt to change that by ripping.

---

## 1. WWE 2K — Create-A-Superstar (CAS / CAW) organisation

Public sources describe a layered, per-slot system. There is no single official slot-ID table published by 2K; the taxonomy below is the menu organisation reported by guides/reviews for 2K23–2K26. Exact counts and some labels vary by year — treat per-year numbers as that year's, not universal.

### 1.1 Top-level structure (2K23–2K26)

- **Basic / Persona:** gender, starting class (Striker / Technician / Powerhouse / High Flyer in 2K23), weight class, persona templates (e.g. streetwear, cosplay), name info.
- **Body:** body-type presets (11 in 2K23; 40+ templates reported for 2K26), then per-part morphing.
- **Head / Face**
- **Appearance** (hair + facial parts + upper/lower appearance in 2K23 wording)
- **Attire:** saved as separate **Ring** and **Entrance** attires; 2 attire slots in 2K23/2K24 guides, each a Ring + Entrance pair.
- **Performance / stats, moveset, entrance.**

Sources: GamerJournalist 2K23 guide; Operation Sports / GameDaily 2K26 Ringside coverage; Ludo 2K24 guide (URLs in Sources).

### 1.2 Body morphing — per-part, including left/right

Reported sub-parts (not a single "body" slider):

- Head / face features: eyes, nose, mouth, jaw, ears, cheeks, brow
- Chest, stomach, **left arm and right arm separately**, upper arms / lower arms (2K26), legs, buttocks/"derriere" (2K26 mix-and-match body parts), veins, muscle tone / mass, height, weight

2K26 change reported by Operation Sports: head/body and attire now draw from **separate layer pools** — Body 40 layers, Attire (Ring 1) 60, Entrance Attire 1 60, Attire (Ring 2) 60, Entrance Attire 2 60 (previously 60 layers total for the whole Superstar). Two-tone hair colour blending (also for facial hair) was added in 2K26.

### 1.3 Attire / appearance slot categories (2K24 guide taxonomy)

| Group | Slots / sub-categories reported publicly |
|---|---|
| Hair | Hairstyles ("hundreds" per Ludo guide), hair colour/dye, two-tone blend (2K26), facial hair |
| Head / face | Head type, eyes (colour, shape, iris size), eyebrows (shape, thickness, colour), scars/marks, face paint / makeup |
| Upper body — tops | T-shirts, vests, jackets, tank tops, hoodies |
| Upper body — arms | Elbow pads, wristbands, gloves, arm sleeves |
| Lower body — bottoms | Trunks, tights, shorts, jeans, skirts |
| Lower body — legs | Kneepads |
| Footwear | Boots, shoes, socks (as a layer under boots) |
| Headwear / accessories | Hats/headwear: bandanas, caps, crowns, masks; glasses/sunglasses; chains/necklaces; belts (championship or decorative) |
| Surface | Logos & designs applied to attire pieces, materials / colour / texture per piece, tattoos/body art |

**Honest unknowns:** No public, authoritative per-piece file or slot-ID list for 2K24/25/26 CAS parts was found in this research. Community CAW catalogues the builder found are name-only lists. Do not treat any third-party "complete parts list" as verified unless it cites a specific game version and menu.

---

## 2. Tekken 7 — Customisation slot taxonomy (best-documented of the three)

Tekken 7 is the one game in this set with a **public, numeric slot-ID table**, published in the TekkenMods TKDataPatcher documentation. This is taxonomy/documentation, reproduced here as organisation only.

### 2.1 Slot IDs (Tekken 7, per TKDataPatcher docs)

| Slot ID | Slot | Code / title | Item type |
|---|---|---|---|
| 1 | Head | HEAD | CharacterCustomizeItem |
| 2 | Hairstyle | HAIR | CharacterCustomizeItem |
| 3 | Full Head | FULL_HEAD | CharacterCustomizeItem |
| 4 | Hair Accessory | HAIR_ACC | CharacterCustomizeItem |
| 5 | Glasses | GLA | CharacterCustomizeItem |
| 6 | Face | FACE | CharacterCustomizeItem |
| 7 | Facial Hair | FACE_HAIR | CharacterCustomizeItem |
| 8 | Face Paint | MAKE_UP | CharacterItemTex (texture, not a mesh slot) |
| 9 | Upper Body | UPPER | CharacterCustomizeItem |
| 10 | Full Body | FULL_BODY | CharacterCustomizeItem |
| 11 | Lower Body | LOWER | CharacterCustomizeItem |
| 12 | Upper Accessory | UPPER_ACC | CharacterCustomizeItem |
| 13 | Lower Accessory | LOWER_ACC | CharacterCustomizeItem |
| 14 | Extra | EXTRA | CharacterCustomizeItem |
| 15 | Effects | — | EffectCharacterItem |
| 17 | Aura | — | AuraCharacterItem |

Plus non-item groups: Mirroring, Skin Tone, Aura, Effects (shown as negative slot-group IDs in the same doc).

In-game menu wording (Twinfinite / other guides) is the same list in friendlier language: Head, Hair, Full-Face, Hair Accessory, Glasses, Make-up, Upper Body, Lower Body, Entire Body, Upper Accessory, Lower Accessory, Effects, Aura, Skin Tone, Mirroring, Character Panel.

### 2.2 Category abbreviations used in asset naming (Tekken 7 modding docs)

`har` = hair, `hed` = full head, `fac` = face, `gla` = glasses, `mak` = makeup, `bdu` = upper body, `bdl` = lower body, `bdf` = full body, `opu` = upper accessory, `opl` = lower accessory. Mesh folders are per-character (3-letter character abbreviation), then per category (Upper, Lower, Full_body, Head, Face, …), per the CDDTreborn Tekken 7 modding wiki.

**Key organisational lesson for XXXSL:** Tekken has **no separate left-arm / right-arm / hand / fingers / wrist / elbow slots**. Arms/hands are part of Upper Body or Upper Accessory; legs/feet are part of Lower Body (Tekken 7 has no separate Shoes slot). The fine arm/hand segmentation the user wants exists in **WWE 2K's body-morph system, not in Tekken's item slots**.

---

## 3. Tekken 8 — Customisation organisation

UE5 successor; organisation is similar but not identical to Tekken 7 — do not copy T7 IDs onto T8.

### 3.1 Player-facing categories

Reported publicly (Bandai Namco / retail descriptions, Tekken Wiki): **full body, head, glasses, upper body, lower body, shoes (a new separate slot vs T7), and two accessory slots**. Accessories can be placed on face, head, left or right shoulders, arms, legs, back, or as hovering items — no two accessories in the same area, and Item Moves occupy the back accessory. Most accessories allow size/angle/depth/position adjustment. Per-part colour is dynamic.

### 3.2 Internal category abbreviations (from public Tekken 8 modding-resource wikis — naming only)

`acc` accessory, `bdf` full body, `fac` face, `har` hair, `gla` glasses, `hed` head (item on the head), `hef` full head, `bdu` upper body, `btm` lower body (note: **btm in T8 vs bdl in T7**), `sho` shoes, `ex0` (meaning not explained in the source found — unknown). Common-item prefixes: `cf0` common female, `cm0` common male, `cmn` common unisex.

Asset-reference hierarchy named in the T8 Swapping Guide: **CS_** Customize Set (a preset referencing items) → **IP_** Item Prefab (per category) → **BI** Base Item (mesh reference), **BCI** Base Character Item (which fighter / fit helpers for joining upper+lower), **CI** Customize Item (material/colour customisation, up to 16 colour IDs per material in T8 vs 4 in T7, per the T8 Coloring Guide).

**Honest unknowns:** No complete official T8 slot-ID numeric table equivalent to the T7 TKDataPatcher table was found. The abbreviation list above is from community resource wikis, not Bandai Namco documentation.

---

## 4. WMXIX `.ymg` — status under the revised scope

No research into decoders/converters was carried out under the revised scope, and none is provided here. Public web searches for a `.ymg` format specification returned no format documentation at all (results were about the 2003 GameCube game itself, and one static-recompilation project, `WMXIX-Static-Recomp`, GPL-3.0, code only / "No game data"). **Verdict: unknown / undocumented publicly — treat the 1,200 `.ymg` files the builder counted as a name-only catalogue entry, not a usable asset source, and do not budget work on them.**

---

## 5. Unified slot taxonomy XXXSL can adopt (recommended)

Merge WWE's per-side body segmentation with Tekken's clean item-slot IDs. This is XXXSL's own taxonomy — the commercial games are only the naming inspiration.

| XXXSL slot | WWE 2K equivalent | Tekken 7 / 8 equivalent | Notes |
|---|---|---|---|
| Hair | Hair (+ facial hair, two-tone) | HAIR (2) / `har` | Separate mesh, swappable — matches XXXSL's existing 14/16 finding |
| Headwear / helmet | Hats/Headwear, masks | HEAD (1) / `hed`, FULL_HEAD (3) / `hef` | Helmet goes here for football kits |
| Face | Face paint, scars, makeup | FACE (6), MAKE_UP (8, texture) | Makeup/eye-black is a texture, not geometry |
| Glasses / visor | Glasses | GLA (5) / `gla` | |
| Hair accessory | (under Accessories) | HAIR_ACC (4) | |
| Upper body / top | Tops | UPPER (9) / `bdu` | Jersey, crop top, tank, jacket |
| Bra / underlayer top | (under Tops/layering) | (part of UPPER / FULL_BODY) | No dedicated slot in either game — XXXSL must define its own; use its L1–L5 lingerie levels |
| Arm L / Arm R | Left/right arm (body morph + arm pieces) | — (no per-side slot) | WWE is the model here |
| Hand / fingers, wrist | Gloves, wristbands (Arms group) | — (part of UPPER / UPPER_ACC) | Define as sub-slots of Arm |
| Elbow / elbow pad | Elbow pads (Arms group) | — (part of UPPER_ACC in practice) | |
| Upper accessory | Chains/necklaces, belts | UPPER_ACC (12) / `opu`, T8 `acc` | Shoulder pads best filed here *or* as their own XXXSL Gear slot |
| Lower body / bottom | Bottoms: trunks, tights, shorts, jeans, skirts | LOWER (11) / `bdl` (T7), `btm` (T8) | Football pants, shorts |
| Underwear / underlayer bottom | (layering) | (part of LOWER / FULL_BODY) | XXXSL-defined, as with bra |
| Knee / knee pad, shin | Kneepads | — (part of LOWER / LOWER_ACC) | |
| Lower accessory | Belts | LOWER_ACC (13) / `opl`, T8 `acc` | Garter, harness leg loop |
| Footwear | Boots, shoes, socks | No slot in T7; SHOES / `sho` separate in T8 | Adopt the T8 model: separate Shoes slot, socks as a layer |
| Full body | (outfit sets / personas) | FULL_BODY (10) / `bdf` | Conflicts with Upper+Lower — Tekken treats it as mutually exclusive |
| Extra / gear | Weapons/props in entrance | EXTRA (14); T8 accessory placement areas | Helmets/pads/gloves/boots as a XXXSL **Gear** super-category is cleaner than scattering them |
| Effects / aura | — | Effects (15), Aura (17) | Not clothing |

---

## 6. Legally reusable fillers — open / free-licensed sources per slot

Only sources with a licence that permits shipping in a commercial game are listed as "fillers". **Verify the licence file in the actual download before shipping any item** — pack pages summarised by third parties are not the licence.

| Source | Licence (as reported by source/catalogue) | What it actually provides | Slots it can fill | Caveats |
|---|---|---|---|---|
| **Quaternius — Universal Base Characters** | CC0 | 6 bases (Superhero / Regular / Teen × M/F), humanoid rig, **20 hairstyles** (full/Source version; the free Standard pack is a subset — the repo's own audit found 6 hairstyles + male/female superhero in the free pack), eye/skin colour | Base body, Hair | Low-poly stylised, not realistic. Free vs Source version contents differ — this caused a real miscount in XXXSL already |
| **Quaternius — Modular Character Outfits (Fantasy)** | CC0 | 12 outfits split into **62 modular parts** (74 models), 3 colour variants each, made for the Universal bases; parts split body / arms / legs / feet, plus accessories (pauldrons, hood, etc.) | Upper, Lower, Arm, Footwear, Upper Accessory, Headwear (hood) | Fantasy themed, not sports kit — geometry source / retexture base, not finished XXXSL kits |
| **Quaternius — Superhero Female/Male + Universal Animation Library** | CC0 | Rigged athletic base (already in XXXSL), animation library | Base body; animation, not clothing | Skin texture has a bikini painted in (texture edit needed — a 2D paint-over, per repo audit) |
| **MakeHuman / MPFB** | Exported assets CC0 (app itself GPL/AGPL) | Parametric human generator: skins, hairstyles, clothing pieces, eyebrows/lashes/eyes, morph targets; Rigify/game rigs via MPFB | Base body, Hair, basic Upper/Lower clothing | Bundled clothing is plain/everyday, no sports kits — kits must be built/retextured on top |
| **CharMorph** (Blender) | CC0 (per community research doc) | Blender character generator with hair/clothing | Base body, Hair, clothing | Verify licence in the repo/download; catalogue claim, not independently re-checked here |
| **KayKit packs (Kay Lousberg)** | CC0 | Stylised rigged character packs (e.g. Adventurers: 4 characters, 25+ weapons/accessories, 75 animations; Skeletons, etc.) | Accessories/props, some clothing pieces, hands-held gear | Stylised low-poly; KayKit rig has hand-slot bones but **no finger bones** (per Free-Game-Dev-Assets catalogue measurements) — cannot fill a Fingers slot |
| **Kenney** | CC0 | Very large general asset library incl. character kits | Props, some gear/accessories | Blocky/stylised; little realistic sports clothing |
| **Microsoft Rocketbox** | MIT (keep copyright notice) | 115 rigged avatars, 4 LODs, 417 animations, facial blendshapes (FACS/ARKit) | Base bodies / crowd / NPC bodies | FBX, Unity-first tooling; realistic but not sports-kit clothing |
| **GDQuest 3D mannequin** | CC-BY 4.0 (credit required) | Rigged mannequin + Godot controller | Placeholder base only | Attribution required; not a clothing source |
| **CMU Mocap Database** (animation only) | Free for all uses (CMU) | 2,500+ mocap clips — the shelf XXXSL already holds un-retargeted | Animation for any slot system | Not clothing/hair geometry |
| **Mixamo** | Free with Adobe account; use in games allowed by Adobe terms, **raw redistribution not allowed** | Auto-rigging + animation library, some characters | Animation, rigging service | **Not an open licence** — do not redistribute raw files, do not treat as CC0. Listed here only to prevent it being mis-filed as open |
| **OpenGameArt / Sketchfab / itch.io individual items** | Varies per item (CC0 / CC-BY / CC-BY-SA / custom) | The long tail XXXSL already hunts: helmets, pads, gloves, boots, bras/underwear pieces, socks, etc. | Potentially every slot, incl. Gear | Per-item licence check is mandatory; CC-BY-SA and NC licences are traps for a shipped commercial game. This — not commercial-game rips — is where the repo's existing 47-part extraction (Vinish CC-BY, 3DAssets CC0, Mint CC0, AshLane, Megami, KayKit per the builder's report) already came from |

### Open-source / free *sports games* specifically

- **GameplayFootball** (open-source soccer) — already vendored in XXXSL's `builds/` as a standalone that plays; it is a *code/engine donor*, not a modular clothing library. Its asset licence was **not verified in this research** — do not assume its models are reusable until its repo licence is read directly.
- No open-source wrestling game with a modular, realistically-styled, CC0/CC-BY wardrobe comparable to a WWE/Tekken CAW library was found in this research. **That library does not exist off the shelf.** The realistic path, consistent with the repo's own rules, is the one already started: assemble the wardrobe slot-by-slot from CC0/CC-BY part sources (above) + MakeHuman/Quaternius bases, retextured and fitted in Blender — cataloguing commercial games for *which slots and styles should exist*, not for their files.

---

## 7. Bottom-line answers for the parent agent

1. **WWE 2K taxonomy:** layered CAS — Body (per-part morphs, L/R arms separate) + Head/Face + Attire in Ring/Entrance pairs, with attire sub-groups Tops, Arms (elbow pads/wristbands/gloves/sleeves), Bottoms, Kneepads, Boots/Socks, Headwear, Glasses, Chains, Belts, Logos/Materials. No public numeric slot-ID table found.
2. **Tekken 7 taxonomy:** the cleanest — 17 documented numeric slots (table in §2.1), Upper/Lower/Full-Body as mutually exclusive core, accessories split Upper/Lower, makeup as texture. No per-side arm/hand slots, no shoes slot.
3. **Tekken 8 taxonomy:** same idea, UE5 — adds a separate Shoes slot and 2 placeable accessory slots; category codes change slightly (`btm`, `sho`, `hef`); no public numeric ID table found.
4. **WMXIX `.ymg`:** publicly undocumented; no decoder research provided under the revised scope; treat as catalogue-only.
5. **Legal fillers:** Quaternius (CC0, 20 hairstyles in Source version + 62 modular outfit parts) and MakeHuman/MPFB (CC0 exports) are the only sources found that can systematically fill Hair + Upper + Lower + Arm + Footwear slots at scale for shipping. Everything else is per-item hunting on CC0/CC-BY terms. There is no legal shortcut that imports WWE/Tekken's own wardrobe.

---

## Sources

WWE 2K:
- https://www.operationsports.com/wwe-2k26-creation-suite-upgrades-add-body-morphing-and-60-layer-attires/
- https://gamedaily.com/games/wwe-2k26-creation-suite-features-double-the-content
- https://gamerjournalist.com/wwe-2k23-creation-suite-how-to-create-a-wrestler-works/
- https://origin.ludo.guide/guide/wwe-2k24/character-customization-creation
- https://progameguides.com/wwe/how-to-change-a-superstars-hairstyle-in-wwe-2k24/
- https://2k.com/games/wwe-2k/wwe-2k26/

Tekken:
- https://tekkenmods.com/documentation/Tekken_7/TKDataPatcher/
- https://github-wiki-see.page/m/CDDTreborn/Tekken7_PC-Modding-Guides/wiki/Tekken-7-Basic-Modding-Information
- https://github-wiki-see.page/m/CDDTreborn/Tekken7_PC-Modding-Guides/wiki/Umodel-UE-Viewer-Quick-Start-Guide-or-Reference---Tekken-7 (folder/category organisation only)
- https://twinfinite.net/ps4/tekken-7-customize-character-how/
- https://github-wiki-see.page/m/CDDTreborn/Tekken-8-Resources/wiki/TK8-Diary-%E2%80%90-Customization-Assets
- https://github-wiki-see.page/m/CDDTreborn/Tekken-8-Resources/wiki/T8-Swapping-Guide-(Beginner)
- https://github-wiki-see.page/m/CDDTreborn/Tekken-8-Resources/wiki/T8-Coloring-Guide-v1.0
- https://tekken.fandom.com/wiki/Customize

WMXIX:
- https://recomp.fyi/game/wwe-wrestlemania-xix-gamecube
- https://en.wikipedia.org/wiki/WWE_WrestleMania_XIX_(video_game)

Free / open sources:
- https://quaternius.itch.io/universal-base-characters
- https://github.com/exo-place/aeriea/blob/HEAD/docs/research/paperdoll-asset-packs.md
- https://github.com/tmhsdigital/free-game-dev-assets/blob/HEAD/catalog/characters/README.md
- https://github.com/randroids-dojo/blockpunchkick/blob/HEAD/Docs/Research-3D-Characters-and-Animations.md
- https://godotengine.org/asset-library/asset/2129 (KayKit Character Pack: Adventurers, CC0)

Repo (internal, no writes made):
- `mhvnsnt/XXXSL`: `PUSH_BINARIES.md`, `SOURCES_BLOCKED_2026-12-06.md`, `MODEL_LOCATION_LEDGER_2026-12-06.md`, `GAME_STATUS_AND_PHASES.md` (local copies in `~/workspace/xxxsl-review/docs/`)
