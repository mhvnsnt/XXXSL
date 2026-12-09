# D0 / rig / layers checks — conditional-YES candidates

Per-girl verification against the league standard: D0 = bare body base,
clothing removable/swappable, nude capability (MORPH_STANDARD.md), real rig,
separable layers (SORTING_RULE.md: stock fixed = crowd/NPC, not league).

---

## Goblin Warrior Girl — Mythics slot 4, Monster-girl power (checked 2026-12-07)

Source: "Goblin warrior girl" by kostikim, Sketchfab
https://sketchfab.com/3d-models/goblin-warrior-girl-5d5832c4e2c946c99ef2c8ed2677aec8
(published 2026-11-06; metadata read from the Sketchfab API record for the
model, plus the listing preview image).

**Licence (context):** CC Attribution (CC BY 4.0) — "Author must be credited.
Commercial use is allowed." Licence is fine; the model itself is the problem.

### Q1 — Can she do the league default (D0 bare base, clothing removable/swappable, nude capability)?

**No — not as this model exists.** Evidence:

- The listing's own description: "Free version of the goblin warrior girl on
  the hunt. **More detailed, splitted to parts version available on my
  patreon**" — i.e. the free Sketchfab version is explicitly **not** split
  into parts; the split version is a different, paid, Patreon-only product.
- Sketchfab metadata: **materialCount = 1, textureCount = 0** for the whole
  model — one vertex-coloured material across everything, the signature of a
  single fused sculpt, not a body + separate clothing layers.
- The near-bare look in the render (strap harness, bikini bottom, leg wraps)
  is sculpted surface, not attire layers: there is nothing to take off, and
  no separate nude body underneath the sculpted garments. Whether a complete
  nude body exists under the sculpted bottom/straps is **UNPROVEN** at file
  level (see below) — and moot, because fused geometry can't be removed or
  swapped regardless.
- MORPH_STANDARD requires every model to be makeable nude with swappable,
  morphable parts; a one-piece sculpt meets none of that.

### Q2 — Posed statue or fully poseable (real skeleton/rig)?

**Posed statue.** Evidence:

- **animationCount = 0**; the listing carries no rigged/animated indication
  of any kind, and the maker's tags include **"figurine"**.
- The preview is a fixed display pose: she stands on a round **display base**,
  one foot raised onto a defeated blue creature's head prop, tongue out,
  holding a bow — a victory-figurine pose, not a bind pose. Nothing about it
  can be re-posed.
- **faceCount = 800,038 / vertexCount = 399,991** — 3D-sculpt/print density,
  roughly 10–40× a game character mesh, with a single material and no
  textures: a ZBrush-style figurine sculpt, not a rigged game model.
- File-level confirmation (glTF skins/joints count) is **UNPROVEN**: the
  model is flagged downloadable, but Sketchfab's download endpoint returns
  **401 without a signed-in account**, and no copy of her file exists on this
  machine (searched the workspace). Every listing signal, however, points the
  same way: no skeleton, no skinning, no poseability.

### Q3 — What are her layers (separate meshes/objects, what's removable)?

**One fused sculpt; no removable layers in the free version.** Visible
components in the preview — all part of the same single-material model
(materialCount = 1), none separable:

- Body (yellow-green goblin girl, shortstack build)
- Hair — dark pigtails
- Strap/harness top and bikini bottom (sculpted on)
- Purple leg wraps / thigh coverings (sculpted on, torn-look cutouts)
- Fur-trimmed boots (sculpted on)
- Cape (brown, worn over the shoulders)
- Accessories: orange earring, orange wristband (sculpted on)
- Weapon: bow, held in her left hand (part of the posed sculpt)
- **Set dressing fused into the model:** the round wooden display base and
  the defeated blue creature head (with an arrow in it) that her raised foot
  rests on

The exact mesh/object count inside the file is **UNPROVEN** without the
download, but the maker's own "splitted to parts version on my Patreon" line
settles the practical question: parts separation is the paid upgrade; this
free version doesn't have it.

### What would settle the UNPROVEN points

The signed-in Sketchfab run (already queued for ~90 girls): download the free
archive and inspect it in Blender — node/object list, presence or absence of
skins/joints, vertex groups. That converts the rig and mesh-count points from
"every listing signal says statue" to file-proven. Nothing in the listing
suggests the answer would change.

### Verdict: **STATUE-REJECT** (for league play)

Per SORTING_RULE.md ("stock fixed = crowd"), a fused, unrigged, posed
figurine cannot pass tryouts: no D0 bare base, no removable/swappable
clothing, no rig to animate. This is not a CONDITIONAL/build case — making
her league-ready would mean cutting the sculpt apart, re-topologising an
800k-face mesh, building a body under the sculpted garments, and rigging
from zero, i.e. rebuilding a new model in her likeness, and the maker's
split-parts version is a paid Patreon sculpt that still isn't rigged.
Legitimate uses if the boss wants her file anyway (CC BY, free): crowd /
arena display statue, trophy or set dressing. As a roster signing for
Mythics slot 4, she does not qualify — the slot needs a rigged, swappable
monster-girl model.
## NOCTHERIA — "The Faceless Sovereign" by Atahan3D (Sketchfab)
Dual-team candidate: Mythics slot 8 / Salem slot 18 (one girl, one slot).
Checked 2026-12-07. Boss is interested but undecided; decision hinges on what
is underneath the crown and gown.
Listing: https://sketchfab.com/3d-models/noctheria-the-faceless-sovereign-a6516abff8f34f7a99c4884427dc3633
Evidence pulled: listing page + Sketchfab API record + author's own preview
(front, 1920px) + zoomed crop of the head/neck area
(noctheria-head-zoom.png in this folder).

### Q1 — Is there a FACE underneath the crown?
**No. There is no head at all. The crown sits where the head would be.**
- PROVEN from the author's own preview, zoomed: the crown is a chess-queen
  style piece whose wide base ring is at face height. Directly under the ring
  is a smooth, featureless black column (neck) that flares into the shoulders.
  No face, no skull volume, no hair, no jaw — there is no head-shaped space
  for a face to hide in; the ring's underside meets the neck column.
- The author says so himself: the model is named "The Faceless Sovereign",
  the description calls her "this faceless empress", and his own tags include
  "faceless-sovereign" and "faceless-entity". Faceless is the character
  concept, not a covering over a face.
- The black neck column is the same dark speckled material as the gown, not
  skin. The only skin-tone geometry anywhere on the figure is the two forearm
  sections between the puff sleeves and the gloves.
- Residual unknown (does not change the answer): a fully hidden head mesh
  sealed inside the crown shell can't be 100% excluded without the file. It
  would not be a usable face either way — MORPH_STANDARD requires a real face
  with the full per-part dial set and face-swap capability from source.

### Q2 — Is there a complete BODY underneath the clothes?
**No evidence of one; everything visible says the gown IS the body.**
- Sketchfab API record for the model: 1,001,450 faces / 500,695 vertices,
  **materialCount: 1** — one single material across crown, gown, "skin" and
  staff — and 5 textures. That is a merged display sculpt, not a layered
  character build.
- The bust and torso form is the corset itself (laced bodice shaping), the
  bell gown runs to the floor with no legs, feet or footwear visible at any
  point, and the arms are sleeve + bare forearm + glove segments.
- Formal proof either way needs the file's mesh inventory (see "what settles
  it" below). Nothing in the listing, description or previews claims a body
  layer, a nude version, or removable clothing.

### Q3 — Can she do the league default (D0)?
**No — fails tryouts as she stands.**
- SORTING_RULE tryout rule: a league player must be able to go bikini or
  nude, with clothing swapped/removable. She has no evidenced removable
  layer at all (single-material merged sculpt).
- MORPH_STANDARD: nude capability required on every model, plus a full face
  dial set and face-swap on every model. She has no face and no evidenced
  body, so both requirements fail at the source level, and SOURCE FIRST
  forbids inventing them from scratch as "her" source material.

### Rig — statue or poseable?
**Statue.** API record: animationCount 0, no rig mentioned anywhere in the
listing, ~1M faces (roughly 100x a game character's poly count), shown in one
fixed display pose gripping the staff. Maker pattern confirms the line:
Atahan3D's VYRA (Goths candidate) is the same construction — 2,798,008 faces,
1 material, 0 animations. These are display sculpts.

### Layers (as presented)
Effectively ONE merged layer (1 material / 5 textures):
- Crown (in place of a head) with cross finial
- Black neck column, continuous with the bodice material
- Victorian gown: laced corset bodice, puff sleeves with floral appliqué,
  layered bell skirt with silver embroidery and lace
- Bare forearm sections (the only skin)
- Long black gloves
- Cross-topped ceremonial staff (held prop)
None of these are evidenced as separate, removable objects; the download is
a single-material export.

### Verdict: COVERING-IS-THE-CHARACTER
Strictly, there is no covering: the crown replaces the head, and the gown
replaces the body. Making her default-capable would mean building an entire
head/face, a full body and a rig from scratch and dressing that new girl in
her gown — a different character wearing her dress, not a component build of
this model. Under SORTING_RULE her correct role as-is is the fixed-outfit
category: crowd / NPC / clothed selectable character (a faceless sovereign
reads naturally as a boss/NPC presence), not a league player on either team.
The Salem-vs-Mythics slot call is therefore moot for a player slot.

### What settles the residual unknowns
The signed-in Sketchfab download — the model is free (price: none,
downloadCount 79) under CC Attribution 4.0 (commercial use allowed, credit
required), isDownloadable: true. A mesh inventory of that file formally
confirms: no head mesh, body-under-gown yes/no, object separability, zero
bones. This is the same Sketchfab sign-in already queued as the big account
unblock; no separate step needed.


---

## Tsukushi — Beach Queens slot 1 (checked 2026-12-07)

Boss verdict in chat 2026-12-07 23:08: CONDITIONAL YES ("probably works"),
conditioned on D0 support (bare body base, clothing fully
removable/swappable, nude capability per MORPH_STANDARD.md /
SORTING_RULE.md) plus the roster sexiness bar. She passed the visual bar
from her maker's hero render (tsukushi.jpg in this folder); this check
covers D0 only.

Source: Mustard (maker), "Tsukushi (Gen 1)", v1a, Status: Public.
Listing: https://www.mustard3d.eu/models/tsukushi/ (fetched 2026-12-07).
Download: SmutBase project 73ff77d2-abcc-48a1-9ee5-f418a44ac19d
(DOWNLOAD_MANIFEST.md item 13), "Free download, no login needed" per the
maker's page; the SmutBase page itself is Anubis-walled to text fetches.

**Verdict: PASS at listing/maker-standard level — one file-level
confirmation still owed (named below); no evidence points the other way.**

### Evidence

- **Her own listing's feature list** (mustard3d.eu/models/tsukushi):
  - "Dedicated bones for the genitals" — the rig carries genital bones,
    which exist to drive genital geometry on the bare body.
  - "Original outfit" plus "Additional outfits (with different textures
    and customization options)" — outfits are items over the body, not
    the body itself.
  - "Dedicated UI with outfit selector and materials/mesh properties"
    (MustardUI) — outfits are selected/toggled in the UI.
  - "Original rigged hair" — hair is its own separate piece.
- **Maker standard, documented in this project's own records:**
  - Repo `MASCOT_ANATOMY.md`: "Mustard's builds carry modeled, openable
    genitals (his MustardUI genital controls are documented on his own
    models' pages)."
  - Repo `MORE_NUDE_MODELS.md`, on Mustard's Gen 1 line: "his feature
    list for his models includes the nude body." Tsukushi is a Gen 1
    Mustard model, same generation/UI as the entry that note covers.
  - Repo `HANDOFF_WIRING.md` quality bar names "SmutBase/Mustard class
    sources" as passing the nude-capable/bare-body-default bar.
- **MustardUI itself** (Blender Extensions listing,
  extensions.blender.org/add-ons/mustardui/): "Outfit support: mix parts
  from different outfits, with automatic mask and armature-layer
  switching on the body" — clothing lives as separate outfit objects
  over a persistent body and can be switched off entirely; not a fused
  or baked outfit.
- **Her file is owned:** repo manifest
  `models_source_library/manifests/tsukushi.json` — Tsukushi_model.blend,
  722,289,412 B, readiness READY, textures complete per
  COMPLETENESS_AUDIT, no gaps recorded.

### Attire layers (as listed)

1. Bare body base (nude, with genital bones/anatomy per above).
2. Original outfit (the patterned bikini in the maker's hero render).
3. Additional outfits with texture variants/customization, switchable
   via the MustardUI outfit selector.
4. Rigged hair as a separate piece. (This maker's models also support
   outfit import, so league kits can be fitted as further layers.)

### What is UNPROVEN, and what settles it

- Mesh-level confirmation is outstanding. Her .blend exists only on the
  boss's disk (working copy `renders/gallery_work/tsukushi/src/
  Tsukushi_model.blend` per the manifest); it is not on this machine
  (workspace searched), so the object-level inspection run for the
  intake girls (outfits hidden → bare-body render + object inventory)
  has not been run on her.
- **Settles it, one step:** open Tsukushi_model.blend (boss's disk copy,
  or a fresh pull inside the signed-in SmutBase run) and run the
  standard layer dump: hide all outfit collections via MustardUI, render
  the bare body front, list the object inventory. Expected result per
  the evidence above: complete nude body, bikini/outfits as separate
  objects. If that dump showed fused clothing or no nude base, this
  verdict would flip to FAIL and the slot would reopen.

---

## Downloaded-batch file inspections (2026-12-08)

Files pulled by the live-browser SmutBase/Open3DLab/SFMLab run, hash-verified,
extracted and inspected headless in Blender 5.0.1 on this machine. Each girl
landed in the repo (binaries-pieces) as her inspection finished.

## Mei — Cairo slot 1 (inspected 2026-12-08, file-level)

- **File:** `MEI_DEFINITIVE.rar` (78,542,644 B, sha256 8d05c61d2370…5080389e — matches listing hash prefix and the repo DOWNLOAD_MANIFEST size exactly) → `Mei_definitive.blend` (443,563,044 B). Source: SmutBase · gorodork, project c46e5ac2-fe7f-4e9b-bdd8-e97cd1729743.
- **D0 bare: YES — PASS at file level.** One `Body` mesh (15,167 v) with material slots Face / Torso / Legs / Arms / **Genitals** — a complete Genesis-8-Female body including genital geometry, plus a separate `Pubic_Hair` mesh. Every outfit is separate objects in its own collection; hiding them leaves the full nude body. Nothing is fused.
- **Outfit inventory by name (boss asked):** 5 complete sets, matching her 5-panel costume sheet —
  1. **Default** (her Overwatch parka look): Default_Outfit, Default_Pants, Default_Boots, Default_Gloves, Default_Belts, Default_Neckfur, Default_Arms, Default_Backpack, Default_Glasses, HairPin.
  2. **Gym**: Gym_Top, Gym_Shorts, Gym_Socks, Gym_Gloves (+ Gym_Weight_Bar prop).
  3. **Micro Bikini**: Micro_Bikini_Top, Micro_Bikini_Bottom, Micro_Aviator glasses, Micro_Bracelet, Micro_Flipflops, Micro_Nails.
  4. **Pajamas**: Pajamas_Shirt, Pajamas_Shorts, Pajamei_Hair (own hair variant + hair rig).
  5. **Sexy Dress**: Sexy_Dress, Sexy_Panty, Sexy_Shoes, Sexy_Handbag, Sexy_Pearl_Earrings, Sexy_Pearl_Necklace, Sexy_Bracelet, Sexy_Glasses, Sexy_Nails.
  Plus base Hair and Eye.L/R, Teeth_Upper/Lower, Tongue.
- **Body-type variants / morphs by name (boss asked):** there are **no alternate body-type variant meshes and no physique morph dials** in the file — one body, fixed proportions (the soft/chubby Mei build). Her Body shape keys (7 + Basis) are all anatomy/cleavage keys: `Cleavage`, `Pussy_Open`, `Anus_Open`, `Glutes1_Spread`, `Glutes2_Spread`, `Genesis8Female__SL_Sphincter_Inflate`, `Genesis8Female__SL_Sphincter_Inflate_Out` — propagated to nails/pubic hair/teeth/tongue as matching keys. So the "body types" on her sheet are the 5 outfits, not 5 bodies.
- **Rig: fully rigged, not a statue.** `Mei_Rig` Rigify, 710 bones, plus the source metarig (159), Pajamei_Hair_Rig (29), Sexy_Handbag_Rig (3). No baked actions in the file (animations come from retargeting, as standard).
- **Verdict: PASS** — her conditional yes is settled at file level: D0-capable, layered, rigged. Landed: `binaries-pieces/mei`.

## Frieren — Mythics slot 1 (inspected 2026-12-08, file-level)

- **File:** `Frieren_xmXanim.rar` (26,240,197 B, sha256 84293326…2b8a0f40 — matches listing hash prefix) → `Frieren rig.blend` + TGA texture set. Source: SmutBase project d6dbdd92-f39e-4ddf-a0bc-ee48971a32f8 (listing: "Frieren (Beyond Journey's End)" by CatDreamer; Rigify-rigged per listing).
- **D0 bare: YES — PASS at file level.** Single `Frieren body` mesh (29,964 v) carries the full body; the outfit is separate objects (Dress, Shirt, Top shirt, Pants, boots, earrings) in the `Cloth Frieren` collection, hair is 5 separate meshes, props (Wand, Suit case) separate. Anatomy is modeled in the body mesh itself: shape-key group `--GENITALS--` with `vag open` and `anus open`, plus a `wgts genitals` rig widget. Hiding the cloth collection leaves the complete body.
- **Face/expressions:** unusually complete for an anime build — full viseme set (Ah/I/U/Oh), Smile/Sad/Angry/Happy/Kiss/Grin/Neko faces, brow and eyelid key sets, eyes-closed set.
- **Rig: fully rigged.** `Frieren rig` Rigify, 712 bones. No baked actions.
- **Verdict: PASS** — D0-capable, layered, rigged. Landed: `binaries-pieces/frieren`.

## Midna — Mythics slot 5 (inspected 2026-12-08, file-level)

- **File:** `Midna2.3.rar` (184,499,624 B, sha256 e0dd0e89…37c9de4da — matches listing hash prefix) → `3D/Midna-2.3.blend` + full texture tree. Source: SmutBase project e4bff253-4a43-43b9-9f4b-67da186bec1c, "The Midnight Princess 2.3" by Uncle_Lu91. This package is the **imp form only** — no Twili true-form model inside.
- **D0 bare: YES — PASS at file level.** `Midna-body` (16,560 v) is a complete body with modeled anatomy: shape keys `GenitalsAdjust`, `VagOpeness`, `No nipple shape`, `ButtRound`, `Big Belly` and a full set of genital control widgets (CS-Vag1/Vag2/VagHole/VagMaster, CS-Anus). Clothing is separate objects in the `Clothing` collection — Midna-Shirt, Midna-Panties, Midna-TubeTop — plus Crown and 4 hair variants as separate meshes. Nothing fused.
- **Rig: fully rigged, with baked animation.** `Midna.rig` 1,208 bones + Rigify `rig` 532 bones; actions included (Midna_Float-Idle, Midna_Float-Idle-Relaxed, Midna-Alt, Midna-Keying). Physics cage meshes (Breasts_Cage, Butt_Cage, BodyPhysics/ClothPhysics collections) present.
- **Verdict: PASS** — boss signed her tonight conditional on this check; condition settled: D0-capable, layered, rigged. Landed: `binaries-pieces/midna`.

## Laura Matsuda — Florida Fighters slot 3 (inspected 2026-12-08, file-level)

- **File:** `SFV_LAURA_BIKINI1.blend` (209,575,878 B, sha256 c5aaaa7d…3de307b — no trustworthy listing hash was recorded for her; size and contents match Darber's SmutBase listing "Laura - Street Fighter", project c8eba649-c940-449a-838a-15d41cebbb67). This is the file the browser pulled from that listing.
- **D0 bare: YES — PASS at file level, the strongest build in the batch.** One `Body` mesh (23,949 v) + separate Head; genital keys `Vagina Shape`, `Vagina Open`, `AnusOpen`. All clothing is separate objects across outfit collections: **Original** (L.Top/L.Pants/L.Socks/bracelet), **Alternative** (LA..Top/LA..Short/LA.Panty/shoes), **Beach/Bikini** (LB.Bra ×2, LB.Bikini, LB.Panty, blouse, beach shoes, earrings, glasses), **Sport** (LS.Shirt, anklets, earrings), plus socks variants and hair as its own mesh.
- **Body-type morphs by name (for the record):** Thick legs, Body Size, Body Tone, Pregnant, Bodybuilder Size, Bodybuilder Details, Fitness, Fitness Size, Voluptuous, Voluptuous 2.0, Petite, Mommy, Pear Figure, Heavy, Chubby, plus full breast set (Size, Implants, Natural, Gone, Areolae/Nipples) and glute set (Hip Size, Glute Width/UpDown/Size). ~40 keys on the body alone.
- **Rig: fully rigged.** `Rig_2.0` 949 bones + metarig (174). ProceduralEye with iris controls; mouth/tongue separate.
- **Verdict: PASS** — D0-capable, deeply layered, rigged, with real body-type range. Landed: `binaries-pieces/laura`.

## Marisa — Florida Fighters slot 4 (inspected 2026-12-08, file-level)

- **Files:** `SF6_Marisa_v1.0.blend` (79,381,953 B, sha256 e1d1193a…c22f532) + `textures_pE7zcYu.rar` (235,617,820 B, sha256 d2cd3877…ea6). Source: SmutBase · Vana3d, "Marisa (SF6) v1.0", project 34a90aa7-5f2b-403f-84a7-760d547df4e7. No trustworthy listing hash recorded; contents verified against the listing.
- **D0 bare: YES — PASS at file level.** `0.Body.Female` (23,399 v) complete with `VaginaOpen` and `AnusOpen` shape keys (plus Costume1/Costume2 fit keys); head/eyes/lashes/mouth are separate meshes. Both costumes are fully separate objects — **Costume 1** (1.Top, 1.Skirt, 1.Pants, 1.Gloves, 1.Footwear, 1.Hair) and **Costume 2** (2.Jacket, 2.Shirt, 2.Trousers, 2.Scarf, 2.Belt, 2.Glasses, 2.Jewels, 2.Mocassini, 2.Hair). The file also contains an alternate `0.Body.Futa` body mesh (23,490 v) — present in the package, not the league build; the Female body is the one that passes.
- **Rig: fully rigged.** `Rig.Body`, 877 bones.
- **✅ Texture set COMPLETE — earlier gap claim CORRECTED (2026-12-08):** the original inspection claimed the .blend's ~30 `esf017_*.tga` maps were missing from the download. That was a misread of the archive listing and does **not** reproduce. Verified two ways: (1) Blender 5.3.1 headless dump of the .blend's image datablocks — all 26 unique `esf017_*.tga` files it references (head/cloth/hair/eye albedo, masks, normals) resolve on disk under `//textures/`, as do the `cayley_interior_4k.hdr`, the 3 Marisa_1 UDIM PNG tiles, and the 3 FUTA UDIM images (resolving to the `.1002.png` tiles); (2) the landed `textures_pE7zcYu.rar` (sha256 d2cd3877…ea6, matches its repo manifest) lists all 33 files including every esf017 map — they were in the original download all along. No re-pull owed.
- **Picture:** front render from her own file saved as `marisa.png` in this folder (Costume 1, female body) — form, build and outfit read correctly. (The original note blaming the render's flat colours on a texture gap is withdrawn with the correction above.)
- **Verdict: PASS on D0/rig/layers; texture set complete as downloaded.** Landed: `binaries-pieces/marisa` + `binaries-pieces/marisa-textures`.

## Menat — Florida Fighters slot 5 (inspected 2026-12-08, file-level)

- **File:** `menatsf5.rar` (389,152,495 B, sha256 906d770b…760f2f4) → `Menatsf5.blend` (120,784,102 B) + texture folder. Source: SmutBase · hobossy, "Menat - Street Fighter", project a92deda0-e54d-445c-9241-60f195e47b44.
- **D0 bare: YES — PASS at file level.** G8F body mesh (`CP_Menat Mesh`, 20,141 v) with Genitalia material slots and the full DAZ genital morph set (PBMGensOpen01–03, PBMGensClose01–03, PBMGensSize/Position/PullOut, PBMAnusStyle01–03, PBMAnusEversion/PullOut), ~200 FACS + JCM keys; a second G8F body variant (`CP_Menat Mesh.001`, with Genitalia-1/Anus-2 slots) is also in the file. Her outfit is entirely separate objects: Menat Suit, Suit Top, Suit Bottom1, Belt, Collar, Crown 1, Crown 2, Glove, Legging, Arm Shaw, Cloth 01, Cloth 02; hair and crown have their own small rigs.
- **Rig: fully rigged.** `CP_Menat` MHX-style armature, 719 bones (+ hair 22, crown 22).
- **⚠️ LICENCE FLAG — CC BY-NC-ND 4.0: ND terms. She cannot ship in the game without the maker's permission, same status as the two Rokus. File is landed for inspection/build prep only.**
- **Verdict: PASS on D0/rig/layers; SHIP-BLOCKED on ND licence until permission.** Landed: `binaries-pieces/menat`.

## Katarin — bench depth (inspected 2026-12-08, file-level)

- **File:** `Katarin-Full.zip` (347,542,427 B, sha256 c85380cc…ac0baf4f6) → `Katarin-Full/Katarin.blend` (198,745,899 B) + texture tree. Source: SmutBase project b454e4e6-07df-41f9-bc26-4a6b9afa3232, "Tzarina Katarin - Total War" (listing maker shown as Eteeming; registry says Keoming — same person per the browser pass).
- **D0 bare: YES — PASS at file level.** The body mesh (19,573 v, named `Morrigan` in-file — the maker's shared G8F base) has Torso/Legs/Arms **and new_gens_V8 Genitalia material slots**, plus the full genital morph set (PBMGensSize/Close/Position/PullOut, PBMAnusStyle01–03, Vag/Anus Gape set, labia/clitoral controls), full face FACS + viseme keys, CurvyBody/Gen8F body-shape keys and a ButtJiggle set. Both outfits are separate objects: **Ice Outfit** (Ice_Armor, Dress, Collar, Crown, High Crown, boots fluff) and **Sexy Outfit** (Top, Pants, arm sleeves, Necklace), hair separate.
- **Rig: fully rigged.** `Katarin-Arm`, 308 bones.
- **Verdict: PASS** — boss signed her tonight conditional on this check; condition settled: D0-capable, layered, rigged. Landed: `binaries-pieces/katarin`.

## Yennefer — Salem slot 2 (inspected 2026-12-08, file-level)

- **Files:** `yennefer_v5_EPLJYDq.zip` (564,789,189 B, sha256 5bc755b9…a960e4) → `yennefer_v5.blend` (566,644,503 B, 402 images packed/linked) + companion `textures_1R4yQEv.zip` (735,609,787 B, sha256 4d61f515…a5e). Source: SmutBase · coderestricted, "Yennefer of Vengerberg HD" v5, project 2874beed-2951-4cbf-af18-4c4c2e299191. **Licence: CC0** (per listing).
- **D0 bare: YES — PASS at file level.** Body mesh `Yennefer of Vengerberg 8.1_HD` (18,675 v) carries **383 shape keys including the complete genital system modeled in the body itself** (LabiaMajora/LabiaMinora full sets, Vagina Open/Gape set, Anus Open/Gape set, clitoral set, prolapse set) — no separate gens object needed. FBM body-type dials on the same mesh: BodySize, BodyTone, BodybuilderSize/Details, FitnessSize/Details, Heavy, PearFigure, Thin, Emaciated, Voluptuous, Height.
- **Attire library (all separate objects, per outfit collections):** Classic, DLC, Destiny, Elementa, Fire Mage, Luxury, Modesty, Mystique, Wild, Wolfsbane, Arenaria Lace, Lilac Lace, Nilf Lingerie, Bondage (harness/cuffs/collar with their own micro-rigs), Extras (leather halter/pants/shorts) — 15 sets, matching the listing's "15 clothing sets, 2 hairdos" (loose Hair + Mega Updo hair system with its own rigs).
- **Rig: fully rigged.** `Yennefer` MHX armature, 528 bones; Standing/Laying pose actions included.
- **Verdict: PASS** — boss confirmed her tonight ("that same model"); condition settled: D0-capable, the deepest attire library in the batch, rigged, CC0 clean. Landed: `binaries-pieces/yennefer` + `binaries-pieces/yennefer-textures`.

## Gerudo pack — Savera / Tamira, Mythics adoption batch (inspected 2026-12-08, file-level)

- **File:** `Gerudo_pack_JTFrLZu.blend` (29,149,191 B, sha256 262de9b9…7521b2b7), extracted from the Open3DLab download. Source: Open3DLab · deadvnytri, "Gerudo Girls Pack - Ocarina of Time Remake", project 3044ff80-c967-4bbc-b64f-6864eba79843. **Licence: CC0.**
- **Boss's question 1 — can they go bare? CORRECTED (toolchain audit, 2026-12-08): NO — as published there is no complete body.** Every garment is a separate object (Pants_Bf trousers, FaceVeil + chain, Arm_Gaiter cloth wraps, Arm_Armor, ArmRing jewelry, SeeThrough tops, hair systems, swords), and each girl has a `Skin_Body` mesh (9,543–14,374 v) — but the earlier claim in this entry that hiding the clothing "leaves a complete body" was WRONG: it read object names and vert counts, never connectivity. The audit's connectivity analysis (`~/workspace/xxxsl-wiring/TOOLCHAIN_AUDIT.md`) is decisive: gerudo 1's Skin_Body has 9,543 verts but only 3,428 polys / 5,542 edges and fragments into **230+ disconnected islands** at any weld tolerance (largest island 194 verts: two upper-arm sections, an abdomen/pelvis section, feet, finger fragments — **no chest, thighs, calves or forearms are modeled**). Gerudo 3 has one 2,190-vert upper-body island plus the same patch pattern. The "Skin_Body" as published is a set of exposed-skin patches, not a continuous body — there is no complete body underneath the clothes to build on. The bodies also have zero shape keys, no genital material slot and no genital geometry anywhere in the file. By the league's nude-capability standard this FAILS on both counts: no complete body, and no anatomy. (Bikini-standard playability is unaffected — the patches cover what the outfits expose.)
- **Boss's question 2 — which of the 5 are Savera/Tamira? The file does not say.** There are exactly 5 girls, in collections named only `gerudo 1` … `gerudo 5` (mirrored as character1…character1.004), each with her own body, own armature (179–224 bones) and own full rig copy (688–733 bones). No object, material or collection in the file carries the names Savera or Tamira — those are the project's adoption labels (registry: "Savera = Gerudo Lady 1, Tamira = Gerudo Lady 2"), so by the adoption record they map to **gerudo 1 and gerudo 2** in file order, but the maker never named them; any of the five could be assigned either name.
- **Rig: fully rigged, ×5.** Each girl has her own armature plus a full rig; not statues.
- **Verdict: CORRECTED — layers and rigs PASS; bare-body FAIL (no complete body as published, per the connectivity finding above) and nude-anatomy FAIL (no gens).** A gens component build cannot fix this: there is no continuous body to graft onto. As-is they meet the bikini/swimsuit standard only. (Pack since deleted under the anatomy rule — see DECISIONS.md 2026-12-08 11:20; was landed at `binaries-pieces/gerudo-pack`.)

## Master Raven — Florida Fighters slot 6 (inspected 2026-12-08, file-level)

- **File:** `Tekken_7_Master_Raven_Blender_Model_Ported_by_AD-8_Renders.zip` (215,203,943 B, sha256 266f8f9e…8b9c0d1e2) → two blends: `T7 Master Raven ARP rig.blend` (inspected) + `T7 Master Raven No rig.blend`, plus the full T7 texture set. Source: Open3DLab · AD-8 Renders, project 267c45d4-2125-40fc-b3f2-90f2251f859d.
- **D0 bare: PARTIAL — retail game model.** This is a Tekken 7 retail-model port: the body is game-style split parts (Head/Eyes/Teeth/Lip/Inner Mouth separate; skin carried on the outfit meshes' skin material slots) and all four outfits are fully separate object sets — **Main, Suit, Futuristic, and Bikini** (bra/lower/sandals/necklaces) — plus 6+ hair variants and 4 glasses sets. Outfits swap cleanly, but there is **no nude body mesh and no genital geometry or morphs anywhere** — under the outfits is the retail game body. Fails the league's nude-capability point as-is; gens component build required (class B).
- **Rig: fully rigged.** Auto Rig Pro rig, 595 bones (+ the original game armature, 260 bones; hair armatures 6–11 bones each). Not a statue.
- **⚠️ LICENCE FLAG — CC BY-NC-ND 4.0: ND terms. Cannot ship without the maker's permission, same status as the Rokus and Menat.**
- **Verdict: layers + rig PASS, nude-anatomy FAIL (game rip), SHIP-BLOCKED on ND licence.** Landed: `binaries-pieces/master-raven`.

## Caldreth — Mythics adoption batch (inspected 2026-12-08, package-level — SFM format)

- **File:** `Caldreth_DazV4_v1-0-0.7z` (66,845,918 B, sha256 00e6ed92…8eb — matches listing hash prefix) → a **Source Filmmaker package**, not a Blender file: `caldreth_dazv4.mdl` + `.vvd` (100,299 verts), hair MDL, 33 VTF textures / 34 VMT materials. Source: SFMLab · LordAardvark, "Caldreth 2018 [Fallen Throne]", CC0. Inspected by package inventory + MDL/VVD header parse + string audit (Blender cannot open MDL natively).
- **D0 bare: YES — PASS on anatomy/layers evidence.** The MDL's reference mesh is literally named `ref_caldreth_nude_dazv4.smd` — the nude body is the base. Modeled genitals are textured and flex-driven: full texture sets `genitals_exterior` + `genitals_interior` (light and dark skin variants), genital flex controllers (`anus_open`, `legs_forward_genitals`, `legs_out_genitals`, …). The outfit is its own material set (outfit_top / outfit_skirt / outfit_panties / outfit_boots / outfit_arms) over body materials (elf_face/torso/arms/legs). Two full skin variants (pale + dark) as the listing picture showed.
- **Rig: fully rigged (Source standard).** 230 bones on the ValveBiped skeleton incl. breast jiggle bones (Bip01_L/R_Breast0/1 + jiggle roots).
- **⚠️ Format caveat:** she is SFM-native. League use needs the standard conversion (Crowbar decompile → SMD → Blender/Godot import); nothing about her is Blender-ready out of the box. That is a pipeline step, not a model defect.
- **Verdict: PASS on D0/rig evidence, with the SFM→Blender conversion step named.** Landed: `binaries-pieces/caldreth`.

## Lilith (Vana3D, Diablo v2.0) — HellHounds pick-list alternative (inspected 2026-12-08, file-level)

- **Files:** `Lilith_V2.0.blend` (107,796,896 B, sha256 b72a60d8…598318) + `textures_v2.0_q1ffTxj.zip` (794,349,333 B, sha256 5336024a…52bf78e3, 57 UDIM texture files). Source: SmutBase · Vana3D, "Lilith (Diablo 4) v2.0", project b7d254c8-4704-4a3d-a103-4287a9ad4c63. **Licence: CC BY 4.0** (per listing).
- **Boss's question — can she go bare? CORRECTED VERDICT (toolchain audit, 2026-12-08): YES — anatomy geometry is PRESENT on the Fem body.** Her outfit is fully separate objects in the `Clothes` collection — Lilith_Corset, Lilith_Gown, Lilith_Loincloth, Lilith_Top, Lilith_Sleeves, Lilith_Shoulderpads, Lilith_Veil_Head/Shoulders — plus Wings, Tail and Spine as separate meshes over a complete `Lilith_Body_Fem` (24,339 v). The first pass said the Fem body had no anatomy because it has **no genital material slot, no genital shape keys and no separate gens object** — all true — but it never inspected vertex groups. The audit did (`~/workspace/xxxsl-wiring/TOOLCHAIN_AUDIT.md`): `Lilith_Body_Fem` carries a full genital vertex-group set with ≈2,700 verts of modeled geometry in one tight pelvis volume — **Vagina 947 verts, Clitoris 368, Labia Majora 96+56 (L) / 89+53 (R), Small Labia 270/132/108/92 (L) and 229/127/93/77 (R)**. Control proof: the same groups on `Lilith_Body_Futa` are ~empty (0–4 verts), so the Fem assignments are real modeled geometry, not template leftovers. What she genuinely lacks is the material/morph layer: no genital material slot (pelvis polys use the Torso/Legs skin materials), no genital shape keys (her 22 keys are face FACS, breast JCMs and Thin_Shape/Top_Squish_THICC only), and the file carries **193 invalid DAZ drivers** referencing genital morph properties that do not exist in the file — the morph control layer was never included. The modeled geometry sits in its closed, flush rest state, which is why renders read smooth. **A gens build for Lilith is therefore a texture + morph upgrade on existing geometry, not a from-zero graft.** (The package's alternate `Lilith_Body_Futa` mesh carries a Dick material; that is not female anatomy and not the league build.)
- **Rig: fully rigged.** `Lilith_RIG`, 697 bones (MHX-style, GZM widget set). Not a statue.
- **Verdict: CORRECTED — layers + rig PASS; anatomy geometry PRESENT (vertex-group proven), anatomy materials/morphs ABSENT.** She is bare-complete at geometry level; the gens work owed is a texture + morph detail build on her existing geometry, not a graft. Also still NOT the registry's pinned Lilith (that entry's URL was wrong — see the index correction); she is the Vana3D alternative the boss was shown. Landed: `binaries-pieces/lilith` + `binaries-pieces/lilith-textures`.

## Master Raven (Shinteo G8F version) — Florida Fighters slot 6, alternate version (inspected 2026-12-08, file-level — DAZ package inventory)

- **File:** `master-raven-shinteo.zip` (20,358,288 B, sha256 041871e6b6a690fed148ccfc10222874ed6b5d53b79f65a4f4028cad3fccfe84) → DAZ content tree, 115 files (15 .duf, 24 .dsf, 76 texture images). Archive integrity verified; extracted and inventoried on this machine. Source: DeviantArt · Shinteo, "Master Raven for G8F and G8.1F" (published 2022-11-07), https://www.deviantart.com/shinteo/art/Master-Raven-for-G8F-and-G8-1F-935979031 — FREE under the maker's stated policy ("All models are free to download"). Pulled on the boss's pick from the alt-version hunt (`ALT_VERSION_HUNT.md`) to replace the AD-8 retail port checked above.
- **D0 bare: YES on the bare-base/layers leg — a DAZ Genesis 8 Female character pack, not a game port.** Character presets `Master Raven.duf` and `Master Raven G8.1F.duf` load the DAZ Genesis 8 Female / Genesis 8.1 Female base figure (`Genesis8Female.dsf`, `#Genesis8Female` / `#Genesis8_1Female` refs confirmed in-file) and apply Shinteo's own morphs (`Master Raven Body Morph.dsf`, `Master Raven Head Morph.dsf` under `data/DAZ 3D/Genesis 8/Female/Morphs/shinteo5/…`). The G8F base figure is a complete nude body by construction. Her T7 outfit is DAZ wardrobe, every piece its own DUF — Suit, Cape, Glove, Mask, Scabbard, Sword — plus Katana weapon, Hair, Skin MAT and Wearable presets: fully separate and removable, nothing fused.
- **Anatomy — stated plainly: NO genital morphs are included in this pack, and none are referenced anywhere in it.** Full filename scan plus a content scan of every .duf/.dsf (genital / PBMGens / PBMAnus / new_gens / Anatomical Elements) returned **zero hits**. That differs from Katarin/Menat, whose landed .blend files carry the DAZ genital morph set in-file. Here the anatomy leg rests entirely on the separate standard DAZ G8F Anatomical Elements / gens add-on applied to the same base figure at port time — it is **not** in this zip, and this pack does not reference it.
- **Rig: fully rigged** — the G8F/G8.1F skeleton, via the standard DAZ→Blender port step (the league build step for every G8F girl; nothing Blender-ready out of the box, same as the format caveat class on Caldreth).
- **Licence:** maker's free-download terms, no ND clause — the AD-8 port's ND ship-block does **not** carry to this version. ⚠️ The G8F base content carries the same open DAZ §4 Interactive Licence question as the other G8F girls (Katarin/Menat class).
- **Verdict: PASS on bare base / layers / rig (G8F foundation); anatomy NOT in the pack — no genital morphs included or referenced, so the anatomy leg is met only via the separate DAZ gens add-on on the same base, not from this file.** Landed: `binaries-pieces/master-raven-shinteo`.

## Urbosa (Shinteo G8F version) — Gerudo champion slot (inspected 2026-12-08, file-level — DAZ package inventory)

- **File:** `urbosa-shinteo.zip` (12,831,180 B, sha256 c5b0d278bc71886d6cc798ffe2e1c1d73b6f5aa97c5f6ce4b467e159b278d335) → DAZ content tree, 133 files (27 .duf, 40 .dsf, 66 texture images). Archive integrity verified; extracted and inventoried on this machine. Source: DeviantArt · Shinteo, "Urbosa for G8F and G8.1F" (2021), https://www.deviantart.com/shinteo/art/Urbosa-for-G8F-and-G8-1F-891663970 — FREE under the maker's stated all-models-free policy. Pulled on the boss's order ("get the one that can go bare body") from the alt-version hunt: she supersedes the smooth-bodied CC0 Gerudo pack as the Gerudo champion (the Sketchfab-queued Urbosa is the retail BOTW game mesh — no nude body, same failure class as the Master Raven port).
- **D0 bare: YES on the bare-base/layers leg — same G8F construction as the Shinteo Master Raven above.** Character presets `Urbosa.duf` and `Urbosa G8.1F.duf` load the DAZ Genesis 8 Female / 8.1 Female base figure and apply `Urbosa Body Morph.dsf` + `Urbosa Head Morph.dsf` (shinteo5 morph folder). The BOTW outfit is DAZ wardrobe in 11 separate clothing DUFs — Top, Skirt, Panty, Shoes, Shoulder Pads, Bracelet, Earring, Headband, Necklace, Rings, Sheath — plus Hair, Skin MAT, Wearable presets and 4 weapons (Daybreaker Shield, Gerudo Scimitar, Moonlight Scimitar, Scimitar of the Seven). Fully separate and removable over the complete nude G8F base.
- **Anatomy — stated plainly: NO genital morphs are included in this pack, and none are referenced anywhere in it** (same filename + full .duf/.dsf content scan as Master Raven above: zero hits for genital / PBMGens / PBMAnus / new_gens / Anatomical Elements). The anatomy leg rests on the separate standard DAZ G8F Anatomical Elements / gens add-on on the same base figure at port time — not in this zip, not referenced by it.
- **Rig: fully rigged** — the G8F/G8.1F skeleton, via the standard DAZ→Blender port step.
- **Licence:** maker's free-download terms, no ND clause. ⚠️ Same open DAZ §4 Interactive Licence question on the G8F base content as the other G8F girls.
- **Verdict: PASS on bare base / layers / rig (G8F foundation); anatomy NOT in the pack — no genital morphs included or referenced, so the anatomy leg is met only via the separate DAZ gens add-on on the same base, not from this file.** Landed: `binaries-pieces/urbosa-shinteo`.

---

## Open-candidate bare/anatomy checks (2026-12-08)

Run under the boss's standing rule (2026-12-08): never suggest a candidate
who cannot go bare; for those who can, the file must be checked for
anatomy before she is presented for signing. Summary table:
`~/workspace/xxxsl-wiring/BARE_CHECK_OPEN_CANDIDATES.md`.

## Shadowheart — Salem slot 1 (inspected 2026-12-08, file-level) ⭐ PRIORITY CHECK

- **File:** `Shadowheart_model.blend` (308,028,471 B, sha256 0e1a064559aee05d39fce89495363fb5fc62832db40f0c2bf7c3d937430fc2bc) — downloaded this session from the SmutBase project (93fd304a-56bb-486e-b050-8575bf7ce6bc, "[Baldur's Gate 3] Shadowheart" by Mustard), file entry "Model - Alpha 5", via the free Europe mirror. The hash matches the listing's own published SHA-256 for that file, and the size matches the repo manifest's boss-disk copy byte for byte. Saved to `~/workspace/xxxsl-acquisition/shadowheart/`. Note: the maker's page now lists Gen 4 **Alpha 7** as latest (Patreon-gated); the free SmutBase file is **Alpha 5** — the version inspected here. The companion "Textures - Alpha 2 and 3" file (453.85 MB) was not downloaded; it is not needed for the anatomy verdict and is owed only for landing completeness.
- **D0 bare: YES — PASS at file level.** One `Shadowheart Body` mesh (42,062 v) with material slots Fingernails / Legs / Mouth Cavity / Arms / Head / Body / **Shadowheart Genitals** — a complete Genesis-9-based body with a dedicated genital material zone. Every garment is a separate object in its own collection: **BG Camp Outfit** (Pants, Shirt, Shoes), **BG Underwear** (Bra, Panties), **Lingerie** (Bra, Panties), **Extras** (Heels, Stockings A, Stockings B), hair in its own collection. Hiding all outfit collections leaves the full nude body. Nothing is fused.
- **Anatomy: CONFIRMED, modeled in the body mesh.** The Body carries **747 shape keys, 66 of them genital**: the full GP set — `GP_Vagina_Open1`–`Open5` (each with Squeeze / Stretch / Lower / FW variants), `GPV_Vagina_Open_LabiaFrontWiden_L/R`, `GP_VaginaProlapse_CervixOpening1–4`, `GP_Anus_Open1–3`, `GP_UrethraOpen2–4` plus the `GP_UrethralOpening_*` set (Widen / Bump / Close / Deep / Puffy), and `body_bs_HipGenitalBulge`. The same key set is mirrored on the physics collision cage.
- **Rig: fully rigged, not a statue.** `Shadowheart` armature, 516 bones (MHX/GZM widget rig set + a full face-controller hierarchy of 80+ control objects), physics collection with body collision cage.
- **Verdict: PASS — BARE+ANATOMY CONFIRMED (file).** The parent chat's earlier "maker-level likely" is now settled at file level: she clears the bare-base + anatomy bar for presentation.

## Hitomi — Beach Queens slot 2 (checked 2026-12-08, listing-level)

- **Source:** GTA5-Mods, "Hitomi - Dead or Alive 5 [Add-On Ped] [Replace]" — a conversion of the retail DOA5 game model (listing credits Zareef's DOA5U costume rips, Costumes 1/2/7). Listing fetched 2026-12-08.
- **Bare/anatomy: CANNOT GO BARE.** The listing's full feature set is 4 haircuts, **3 tops**, accessories (eyelashes, belt, glasses, hairband), full facial animation, fully rigged. Clothing swaps at the top/accessory level only; there is **no nude body or anatomy component anywhere in the product** — under the tops is the retail DOA5 game body, which carries no genital geometry or morphs (same class as Master Raven's Tekken port, file-checked above). No bare version exists in the listing at all.
- **Verdict: CANNOT GO BARE (listing evidence).** Background-pool / FiveM-ped use only under the boss's rule; do not present for signing.

## Ronin — San Antonio Stars slot 1 (checked 2026-12-08, listing-level)

- **Source:** GTA5-Mods, "Ronin Rogue Company [Add-On Ped / Replace]" by alex189 — a port of the retail Rogue Company character (listing credits: "Model from Rogue Company belongs to Hi-Rez Studios & First Watch Games"). Listing fetched 2026-12-08.
- **Bare/anatomy: CANNOT GO BARE.** Features are outfit/hair/makeup variations (3 custom casual outfit sets + vanilla tactical), full facial animation, fully rigged — all clothed components over the retail game body. **No nude body, no anatomy, no bare version in the listing.** The maker additionally states "Don't use for porn" on the listing.
- **Verdict: CANNOT GO BARE (listing evidence).** Do not present for signing.

## Wren Halloway — Jersey slot 8 (checked 2026-12-08, listing-level)

- **Source:** itch.io, RetroStyle Games, "Stylized Female Character FREE – Rigged Animated Hand Painted Warrior". Listing fetched 2026-12-08.
- **Bare/anatomy: CANNOT GO BARE.** The product is **one stylized character in one fixed outfit** (crested helmet, gold-and-teal armor, short white tunic, khopesh): pack contents are the character + weapon, rig/skin, 5 animations, and 6 texture sets (body, outfit, helmet, hair, shoes, weapon). Texture-set separation is not a removable-clothing system — the listing offers **no nude/bare variant, no outfit removal, no anatomy**; the "body" texture set covers only the skin the outfit leaves visible. She is rigged and animated, but the outfit is the character.
- **Verdict: CANNOT GO BARE (listing evidence).** Do not present for signing.

## Amira Haddad — Carolina depth (inspected 2026-12-08, file-level)

- **File:** `Female_Adult_06.fbx` from the repo's own refetch (`refetch/rocketbox-amira-haddad/`, Microsoft Rocketbox avatar set, MIT) — inspected headless in Blender 5.0.1 on this machine.
- **D0 bare: NO — FAIL at file level, the strongest form of it.** The FBX contains exactly **one mesh** (`f202_hipoly_81_bones_opacity`, 3,669 v) with three materials (f202_body / f202_head / f202_opacity) and **zero shape keys**: body, hijab, dress and trousers are a single fused mesh. There is nothing to hide or remove — the clothing cannot come off at all, and there is no body underneath separate from the clothes, let alone anatomy.
- **Rig:** rigged (Bip01, 80 bones, full facial bone set) — irrelevant to the D0 fail.
- **Verdict: CANNOT GO BARE (file-confirmed).** Per SORTING_RULE she is a fixed-outfit character: Carolina's clothed-default slot or crowd/NPC use only; she can never take a bare-default slot. Do not present as a bare-capable signing.

## Sylvera — Mythics slot 1 (checked 2026-12-08, listing/API-level)

- **Source:** Sketchfab, "SYLVERA // The Emerald Enchantress" by Atahan3D, CC BY. Metadata read from the Sketchfab API record 2026-12-08.
- **Bare/anatomy: CANNOT GO BARE.** API record: **1,966,440 faces / 982,526 verts, materialCount = 1, animationCount = 0** — a single-material fused display sculpt, the identical construction already file/listing-proven for this maker's NOCTHERIA and VYRA in this document (one material across body + outfit, no layers, no rig). The outfit is sculpt surface; there is no body layer under it and nothing removable.
- **Verdict: CANNOT GO BARE (listing/API evidence).** Statue class; do not present for signing.

## Elf Woman — Mythics slot 1 (checked 2026-12-08, listing/API-level)

- **Source:** Sketchfab, "Elf woman" by vsevideovalera, CC BY, downloadable per API. Metadata read from the Sketchfab API record 2026-12-08.
- **Bare/anatomy: UNPROVEN.** API record: 84,284 faces / 43,928 verts, 5 materials, 2 textures, 0 animations. The listing description is AI-art prompt text ("…by Greg Rutkowski, fantasy style, 8K, ultra-detailed") that says nothing about the model's structure — no rig claim, no layers, no nude/bare version mentioned anywhere. Five materials hint at some segmentation but prove nothing about a body under the armor or anatomy.
- **Settles it:** her file, via the signed-in Sketchfab run (download endpoint is 401 to anonymous access, verified for this site 2026-12-07). Until that inspection exists she must not be presented — the listing carries no bare/anatomy evidence in either direction.
- **Verdict: UNPROVEN (file owed).**

## NEXMORA — Mythics slot 7 (checked 2026-12-08, listing/API-level)

- **Source:** Sketchfab, "NEXMORA // The Obsidian Matriarch" by Atahan3D, CC BY. Metadata read from the Sketchfab API record 2026-12-08.
- **Bare/anatomy: CANNOT GO BARE.** API record: **491,436 faces, materialCount = 1, animationCount = 0** — the same single-material fused display sculpt as this maker's NOCTHERIA. Additionally her form is a biomechanical obsidian shell with a porcelain face: the shell is the body (covering-is-the-character class), there is no skin body or clothing layer to remove.
- **Verdict: CANNOT GO BARE (listing/API evidence).** Do not present for signing.

## Elena — Florida Fighters slot 2 (checked 2026-12-08, listing/API-level)

- **Source:** Sketchfab, "Elena (street fighter)" by Bancho, CC BY, downloadable per API. Metadata read from the Sketchfab API record 2026-12-08.
- **Bare/anatomy: UNPROVEN.** API record: 21,323 faces / 11,695 verts, **16 materials**, 2 textures, 0 animations, **empty description**, single tag "streetfighter". Sixteen materials on a low-poly model indicate a segmented game-style build (body zones + outfit pieces), but the listing states nothing about a nude body, removable clothing or anatomy, and no evidence either way can be drawn from the metadata alone.
- **Settles it:** her file — she is item #1 (the designated test download) of the signed-in Sketchfab queue already prepared in `fetch-queues/SKETCHFAB.md`; one Blender layer dump converts this to file-level.
- **Verdict: UNPROVEN (file owed, already first in the download queue).**

## Mai Shiranui — Beach Queens slot 4 (checked 2026-12-08, listing-level)

- **Source:** GTA5-Mods, "Mai Shiranui Dead Or Alive 5 [Add-On Ped | Replace]" by alex189 & saldin93 — a port of the retail DOA5 Last Round model (listing credits: "Model from Dead Or Alive 5 Last Round, Belongs to Team Ninja & Tecmo"). Listing fetched 2026-12-08.
- **Bare/anatomy: CANNOT GO BARE.** Features: 3 outfit packs (incl. kimono & Chinese dress variants), new hairs/makeup, full facial animation, fully rigged — every component is a clothed retail-game mesh over the retail game body. **No nude body, no genital geometry or morphs, no bare version in the listing.** The maker additionally states "Don't use for porn" on the listing.
- **Verdict: CANNOT GO BARE (listing evidence).** Do not present for signing.

## Kameo — bench depth (checked 2026-12-08, listing-level)

- **Source:** DeviantArt, SAB64, "(MMD/Blender Model) Kameo Download" — listing states the original model was **ripped from the retail game Kameo: Elements of Power** (rip by Models124717) and converted by SAB64 to .pmx / .blend / .fbx. Listing fetched 2026-12-08.
- **Bare/anatomy: CANNOT GO BARE.** The listing's feature set is a full MMD rig, facial morphs, wing-control morphs, hair/bust physics — over the retail game's outfit meshes. A retail Xbox game rip carries **no nude body and no genital anatomy**, and the listing offers no bare/nude variant. Rig is real; D0 is absent at the source.
- **Verdict: CANNOT GO BARE (listing evidence).** Do not present for signing.

## Female Draenei — Mythics, monster-girl lane (checked 2026-12-08, file-level)

- **Source:** SmutBase, Mustard, "[World of Warcraft] Female Draenei" (Gen 1) v7 — https://smutba.se/project/e28f008c-192f-4e74-afbe-aab49b5667a3/. File `female_draenei_v7.blend`, 305,856,824 B, SHA-256 `122ef0f8c1538a5215c5cdc943ef7fecdf0791a3f3e83ecb005f27d66512cded` — re-hashed from the saved bytes on this machine, exact match with the listing checksum. Companion `rig_tools.zip` (Mustard rig-tools addon) downloaded with her. Inspected headless in Blender 4.2.9 on this machine; landed in repo at `binaries-pieces/female-draenei/` + manifest.
- **Licence: CC BY-NC-ND 4.0 — ND FLAG**, same status as Menat and the Rokus: wires and plays locally, **ship-blocked pending maker permission**.
- **Bare/anatomy: PASS, complete.** The file contains **no clothing meshes at all** — the bodies are bare by construction. Main body mesh `Female Draenei` (19,593 v / 39,150 polys) carries a dedicated **`DraeneiF_Gens` material slot with 2,530 polys of genital geometry** and **59 shape keys**, of which ~19 are genital/anatomy keys (PussyOpenL, PussyOpenWideL, PussyA1/A2, PussyB1L/B2L, PussyC1L/C2L, PussyD1/D2, PussyDown/Up/In, AnusOpen/Down/Up/In, LabMinoraSml, LabMinoraOff), plus NipplesOff/Small, Breast1–5, body morphs (Waist/Hips/Pelvis/Butt/Pregnant/Bulge) and a facial set (lids, brows, cheeks, smile/sad/kiss, mouth). Mustard's catalogue claim of full nude anatomy is **verified at file level**.
- **Variants in the same file:** standard body (59 keys); a Futa body variant (66 keys, own Futa/Glans material slots — the variant left visible in the saved file state); a full **Lightforged** skin-variant body (56 keys, own `LightforgedF_Gens` slot) plus its Futa variant (64 keys); a Gold Skin overlay mesh; separate Eye L/R meshes; `Draenei Hair` on its own 60-bone armature plus two Lightforged hair variants; Horse Shoes and Lightforged Rune 1–5 as separate small meshes. Everything is separate objects — nothing fused.
- **Rig:** main armature `Female Draenei_rig`, **634 bones** (Auto-Rig Pro-style control rig, IK/FK, tail bones, dedicated breast bones `c_breast_01/02.l/r`); anatomy is shape-key driven (no genital bones, Mustard's standard). Plus a 31-bone bend-helper armature and the three hair armatures.
- **D0 default render:** `~/workspace/xxxsl-review/signings2/d0-draenei.png` (standard body, all keys at base, hair + eyes on, all variant/accessory meshes hidden).
- **Verdict: PASS (file-confirmed).** Proven bare with anatomy; ND ship-block flag recorded in her repo manifest.

## Helen Parr / Elastigirl — extreme-hourglass lane (inspected 2026-12-08, file-level — SFM set, item-96828 fix)

- **Source:** SFMLab network, JawSFM (model by Skuddbutt), "Helen Parr (Incredibles)". The hunt's "item 96828" is a dead legacy network list ID (no live route, no Wayback capture); the maker's own DeviantArt post names **sfmlab.com/item/3299** as the Helen download, and the archived item/3299 changelog (Jan 2019, versions 1.0–1.4) matches the downloaded set version for version. Canonical set: **V1.5b**, landed at `~/workspace/xxxsl-acquisition/helen-parr/` with full evidence chain in `PROVENANCE.md` (SHA-256s verified). Licence: **CC0 1.0** on the listing.
- **Bare/anatomy: PASS, complete.** The body MDL (`helen_parr_body.mdl`, 62 bones, 67 flex controllers) leads with a dedicated **nude body group** (Helen_Body, 6,543 verts, skin material HelenBody) with NoUpper/NoLower/NoClip nude variants for wear under clothes. Genital anatomy is modeled, not textured: flex list (strings-verified in the MDL) includes **Body-Vagina-Hide, Body-Pussy-Open, Body-Pussy-Gape, Body-Pussy-Grip, Body-Pussy-Aroused, Body-L-Pussy-Rub, Suit-Cover-Vagina**, plus hard-nipple flexes (Body-Full/L/R-Hard-Nipple) and the full soft-body flex set (breast push/squish/pull, ass spread/squish/grip, belly, bulge). Head MDL: 24 bones, 99 flexes (full face set). The archived v1.4 changelog independently records "added vagina-hide flex" and "more nude body groups".
- **Clothing separation: full.** Every garment is its own bodygroup over the nude body: suit top, suit bottom + waistband, sweater, sweats, lingerie top, panties, swimsuit (2 colourways), gloves (2 lengths), boots, belt, logo — nothing fused; D0 = body group alone.
- **D0 default render:** `~/workspace/xxxsl-review/signings2/d0-helen-parr.png` — front render built from the extracted V1.5b set (custom MDL/VVD/VTX parse + VTF decode, Blender/Cycles): full nude body in T-pose with head, hair, eyes and brow meshes in place, nipples and modeled genitals visible, extreme-hourglass build (very large bust, narrow waist, huge hips/thighs) matching the hunt thumbnail. Every extracted mesh group verified against its MDL vertex count (body 6,543/6,543, head 4,890/4,890, hair 1,743/1,743, eyes 1,206/1,206).
- **Format caveat:** SFM (.mdl/.vvd/.vtx + .vtf) — she needs the SFM→Blender conversion for engine use, same path as Caldreth; the parse tooling used for this inspection is saved in `~/workspace/xxxsl-acquisition/helen-parr/tools/`.
- **Verdict: PASS (file-confirmed).** Proven bare with anatomy; the item-96828 wrinkle is fixed — substitute proven as the same model, not a stand-in.

## Thicc Spooky — monster-girl / ghost lane (inspected 2026-12-08, file-level)

- **Source:** SmutBase, VoidWillow, "Thicc Spooky (SJSM)" — https://smutba.se/project/417479ef-fdc3-4e19-bea9-d41d58ce7639/. File `SpookyV1.7z` (9,018,222 B), SHA-256 `410f7c667812605add2a0b71c1a58864b2791059489d7879b926b5bc4052b9f0` — exact match with the listing-published checksum. Extracted to `~/workspace/xxxsl-acquisition/thicc-spooky/` (`SpookyFinal.blend`, 25.4 MB + 5 texture files); inspected headless in Blender 5.3.1 on this machine; landed in repo at `binaries-pieces/thicc-spooky/` + manifest.
- **Licence: CC BY 4.0** — clean to ship.
- **Bare/anatomy: PASS, complete.** One `Body` mesh (19,612 v / 19,584 polys, single `Body` material — no separate genitalia slot) carries **45 shape keys**, of which **14 are genital/anatomy keys**: Pussy Close / Open / Hole Open / Hole Close / Inner Hole Close / Super Inner Hole Close / Pull / Push and Anus Open / Close / Pull / Push / Spread L / Spread R. Modeled anatomy is proven two ways: (1) key-displacement analysis — `Pussy Open` displaces **2,434 verts** localized at the pelvis (max 2.01 units), `Anus Open` displaces **1,427 verts** (max 3.33); (2) a proof render with `Pussy Open` at 1.0 shows a modeled vaginal opening with interior geometry (`~/workspace/xxxsl-acquisition/thicc-spooky/anatomy-proof-pussy-open.png`). The only clothing is a separate `Dress` mesh (9,884 v, own `Cloths` material) — nothing fused; hiding it leaves the full nude body.
- **Design fact:** she is a **ghost** — the body tapers to a tail point below the hips; **there are no legs**. Floating/monster-girl use; she cannot take leg-driven locomotion as-is.
- **Rest of the file:** Rigify armature `Ghost`, **529 bones** (+ widget/WGT sets); physique dials in the key set (Inflate/Preg, Thigh Definition, Butt Size, Boob Size) and a mouth/eyelid expression set (9 mouth keys, 14 eyelid keys, cheek puffs, claw-finger keys); Hair, Tongue, EyeL/EyeR as separate meshes (plus an unused duplicate `Eyes` object); 4K body + cloth colour/roughness textures. **No shipped animations (0 actions), no shipped physics** (no rigid bodies / particles / cloth sim data).
- **D0 default render:** `~/workspace/xxxsl-review/signings2/d0-thicc-spooky.png` (nude body, all keys at base, hair + eyes + tongue on, dress hidden).
- **Verdict: PASS (file-confirmed).** Proven bare with modeled anatomy; CC BY clean. Ghost-tail design recorded — a roster/lane fact, not a D0 defect.

## Elastigirl Definitive — Helen Parr, gorodork build (inspected 2026-12-08, file-level)

- **Source:** SmutBase, gorodork, "Elastigirl Definitive" — https://smutba.se/project/2af2a877-5d9c-4ef6-baf8-e47b59ea3c73/. File `SKD_HELEN_DEFINITIVE_V1.rar` (91,654,567 B), SHA-256 `3f73a07bdaa283498728c8572bc1ad75bfdaa44d392fca634069def1aed9e6a9` — exact match with the listing-published checksum. Extracted to `~/workspace/xxxsl-acquisition/elastigirl-definitive/` (`SKD_HELEN_DEFINITIVE_V1.blend`, 135.5 MB); inspected headless in Blender 5.3.1; landed in repo at `binaries-pieces/elastigirl-definitive/` + manifest. **This is a second, distinct Helen Parr build** — gorodork's Blender original, unrelated to the JawSFM SFM set checked above.
- **Licence: CC BY-NC-ND 4.0 — ND FLAG**: wires and plays locally, **ship-blocked pending maker permission** (same status as Menat, the Rokus, Female Draenei).
- **Bare/anatomy: PASS, complete.** One `Body` mesh (17,234 v / 17,186 polys) with material slots Head / Torso / Legs / Arms / **Genitalia** — the Genitalia slot carries **1,840 polys of modeled genital geometry**. Two anatomy shape keys, both verified by displacement analysis: `Vagina_Gape` (1,185 verts displaced, pelvis-localized) and `Anus_Gape` (1,525 verts). Every outfit is a separate collection of separate meshes — hiding all six leaves the full nude body (render-proven).
- **Rig:** Rigify `Rig`, **924 bones** (full face-rig widget set included), + source metarig (174 bones) + hair micro-rigs (ChinaHair armature 20 bones, Ponytail armature 2 bones). Eyes / Eyelashes / Eyebrows / Teeth Top+Bottom / Tongue are separate meshes in the core collection.
- **Outfits — 6 complete sets, all separate pieces:** Red Suit (8: top, bottom, crotch, waist, gloves, boots, mask, choker), China Dress (5: dress, gloves, shoes, lace hip, thong), Comfy (3: sweater, sweatpants, belt), Shadbase Gym (3: top with pink/white bra variants, pants, bracelet), Micro Bikini (2), Swimsuit (1). **Accessories:** 3 glasses styles (cateye, aviator, smart). **Hair:** 3 styles — Default, Chinese (own 20-bone rig + bun), Ponytail (own rig). 58 images, 57 packed.
- **Shipped animations: none** (0 actions). **Shipped physics: none** (no rigid bodies / particles / sim data).
- **D0 default render:** `~/workspace/xxxsl-review/signings2/d0-elastigirl-definitive.png` (nude body, all keys at base, default hair + eyes/teeth/tongue on, all outfit/accessory collections hidden; rendered from a stripped working copy because the full file OOM'd the shared VM at full settings — the render shows the same meshes, nothing altered).
- **MEI-class ruling: QUALIFIES — the second gorodork qualifier** (full trait-by-trait scoring in repo `docs/TOP_STANDARDS.md`, entry #12). Short form: she meets the bare-body/anatomy trait outright (dedicated Genitalia slot + modeled geometry), **exceeds the reference** on rig (924 vs 710 bones) and wardrobe (6 sets vs 5, plus 3 hair styles and 3 glasses), matches on file integrity (single hash-verified .blend), and is **below the reference only on anatomy-key depth** (2 gape keys, not propagated to sub-meshes, vs Mei's 7 propagated keys; no pubic-hair mesh). ND licence recorded separately from build quality, per the standard's own Menat precedent.
- **Verdict: PASS (file-confirmed).** Proven bare with anatomy; MEI-class qualifier; ND ship-block flag recorded in her repo manifest.

---

## Lilith REWORK (Plague99, Diablo 4) — UPGRADE CANDIDATE vs Vana3D (inspected 2026-12-08, file-level, mesh-level anatomy check)

- **Files:** `Lilith.rar` (687,299,010 B, sha256 d98321302d782c9c0d42…) + `Lilith_toe_claws.rar` (90,382,667 B, sha256 59dbaabfbcbe55746c66…), SmutBase, Plague99 "Lilith Rework (Diablo 4)". Extracted to `~/workspace/xxxsl-acquisition/lilith-rework/` (main: `Lilith.blend` 1,415,747,472 B, Blender v3.06 file, sha256 6df099b4cbd9a4850b4d… + 76 texture files; toe-claws variant blend; a `Lilith futa.blend` variant also in the main archive — not the league build). **Licence: CC BY-NC-ND — ND FLAG** (vs Vana3D's CC BY 4.0): wires/plays locally, ship-blocked pending maker permission.
- **Anatomy verdict: YES — modeled genital anatomy IS in the file, at mesh level.** This is a DAZ Genesis 8 Female build (Diffeomorphic import) with the gens add-on merged into the body mesh `D4 Lilith Mesh` (18,291 v / 18,082 polys, eyes/teeth merged, separate eyelashes). Geometry evidence: **Genitalia-1 material slot carries 1,450 polys / 1,490 distinct verts** occupying a real 3D volume at the pelvis (X 11.9 cm wide × Y 11.0 cm deep × Z 8.8 cm, Z 0.878–0.966 of a 1.79 m body — folds + recessed opening, not a surface patch); **Anus-2 slot carries 350 polys / 363 verts**; vertex groups `Genitals` (1,484 weighted verts) and `Anus` (339). **166 genital shape keys** on the body (full DAZ gens set: PBMGensOpen01–03 / Close / Size / Position / PullOut, PBMLabiaMajora + Minora styles/opens/eversion, PBMGlansClitoris set, PBMAnusOpen/Gape/Eversion/Styles) and they **measurably displace the gens geometry** (PBMGensOpen01 max 0.0304 units ≈ 3 cm on genitalia verts; Open02 0.0285). Dedicated 9-file **GensMap texture set** ships in the package (diffuse/bump/normal/SSS/specular/transparency incl. anus + swelling maps). D0 render shows the gens in their closed default state as a defined modeled cleft.
- **Body/rig:** complete body, bare by construction under separate outfits. Rig `D4 Lilith`, **506 bones** (Diffeomorphic MHX: DEF + (drv) drivers, Tail_0–11 bones, GZM widgets; 2 benign driver dependency cycles, same class as Vana3D's file). **784 shape keys** on the body (full DAZ FBM/PBM morph library + HD face FACS/eJCM expressions) — far deeper than Vana3D's FACS + breast JCMs + 2 body keys. **No shipped animations** (no actions) and **no shipped physics** (armature + subsurf modifiers only) — same as Vana3D on both.
- **Outfits/parts (all separate objects, nothing fused):** Default outfit — Lilith_Clothes (21,384 v), Cape, Skirt_0, Skirt_1, Jewel, Trinkets (9,070 v), Wings (3,200 v), Tail (2,095 v) — plus three extra full outfit sets: **X JUMPSUIT**, **Strip Sweater**, **Pandora Teddy** (lingerie), and a **Chains of Desire** set (95,611 v). Horns (5,944 v) separate. Every outfit mesh carries the transferred DAZ morph set (160–507 keys each), so outfits follow body morphs. Toe-claws archive = same model, inventory-identical at data-block level (claw option is in-file state, no separate objects). **No separate hair mesh** — horns are the headpiece (Vana3D's hair was never itemized either).
- **Vs Vana3D (trait by trait):** REWORK wins on anatomy system (full openable gens: geometry + 166 morphs + material slots + texture set — vs Vana3D's flush/closed vertex-group geometry with no genital keys and no genital material slot, per the toolchain-audit correction), morph depth (784 keys vs FACS/JCM/2), outfit count (4 sets + chains vs 1 clothes collection), and comes with a D0-proven render from this inspection. Vana3D wins on **licence (CC BY, shippable; REWORK is ND ship-blocked)**, bones (697 vs 506), UDIM texture set (57 files), a separate Spine mesh and veil/shoulderpad pieces, and keeps the gens question simpler (closed/flush by design). REWORK skin is DAZ Ophelia 7-based + custom Lilith maps (76 texture files).
- **D0 default render:** `~/workspace/xxxsl-review/signings2/d0-lilith-rework.png` (1000×1500, front, neutral gray, Cycles CPU from a slim append of body + eyelashes + horns + wings + tail, armature modifiers stripped — raw bind-pose geometry, same method as the Vana3D diagnostic; verified by view + PIL pixel sampling, sha256 94d01b9f…99ed). Full body, modeled nipples, gens cleft visible at the pelvis, wings spread, tail down.
- **Status: UPGRADE CANDIDATE ONLY.** Per the boss's standing order, the Vana3D Lilith is KEPT regardless; nothing of hers was deleted, moved or overwritten by this inspection. Any swap is the boss's call after seeing this verdict + render. Inspection working files (scripts, logs, downscaled textures, variant inventories) are in `~/workspace/xxxsl-acquisition/lilith-rework/`.

---

## Tsukushi — Beach Queens slot 1 (inspected 2026-12-08, file-level — file now on this machine)

- **File:** `tsukushi_v1a.blend` (722,289,412 B, sha256 ecd70b2b75decc8f4b953a6fb552480758ed2ff637821365eed8a90791f5d0b9) — downloaded this session from the SmutBase project (73ff77d2-abcc-48a1-9ee5-f418a44ac19d, "[Dead or Alive] Tsukushi" by Mustard) via the North America Free Server; byte size matches the listing exactly. This is the same file the repo manifest recorded from the boss's disk as `Tsukushi_model.blend` (identical byte size). Saved to `~/workspace/xxxsl-acquisition/tsukushi/`; inspected headless in Blender 5.3.1 (file is an uncompressed Blender 2.92 save); landed in repo at `binaries-pieces/tsukushi/` + manifest. **Licence: not recorded on the listing evidence — UNKNOWN** (unchanged from her inventory sheet).
- **D0 bare: YES — PASS at file level.** One `Tsukushi Body` mesh (17,479 v / 17,763 p) in its own `Tsukushi` collection, with material slots Face / Tongue / Teeth / Torso / Legs / Arms / Fingernails / Toenails / **Tsukushi Genitalia** / **Tsukushi Anus** — a complete Genesis-8-based body. Every garment is a separate mesh in its own collection: **Bikini** (Bra, Bottom), **Lingerie A** (Outfit), **Lingerie B** (Bra, Panty), **Lingerie C** (Top, Bottom, Stockings), **Sport** (Bra, Shorts), **Sweatshirt** (Sweatshirt, Top, Bottom), **Top** (Top, Panty), **Nyao** (Bodysuit, Ears), **Be Ambitious** (Jacket, Panties, Stockings, Leg Accessory, Bag), **Extras** (Glasses, Hat). Hiding all outfit collections leaves the full nude body (render-proven, below). Nothing is fused. Eyes and eyelashes are separate meshes; hair is a separate mesh with its own 136-bone armature.
- **Anatomy: CONFIRMED, modeled in the body mesh — geometry-proven, not name-inferred.** The **Tsukushi Genitalia material slot carries 1,450 polys** and **Tsukushi Anus 350 polys** (1,840 verts across both zones — the standard DAZ G8F gens add-on geometry). **~86 genital shape keys** on the body (of 290 total): the full PBM gens set — `PBMGensOpen01–03`, `PBMGensClose01–03`, `PBMLabiaMajoraStyle01/02`, `PBMLabiaMinora*` (Size/Position/Styles/Eversion/Thickness), `PBMGlansClitoris*` (Size/Expose/Up/Down/Left/Right), `PBMClitoralHood*`, `PBMVaginaStyle01`, `PBMVaginalOrificeStyle01–03`, `PBMAnusOpen/Eversion/Position/PullOut/Styles` + G3F/G8F gens correctives. **Displacement-measured:** `PBMGensOpen02` moves 1,484 of the 1,840 gen-zone verts (max 2.85 cm, max displacement located entirely inside the gen zone); `PBMAnusOpen` max 4.76 cm, likewise zone-localized. Genital vertex groups are weighted on the body (`vag.main` 1,323 verts, `vag.controller` 669, `anus.center.r` 1,532, `anus.center.l` 1,136, + top/bottom sets).
- **Rig: fully rigged, not a statue.** `Tsukushi_rig`, **759 bones** (MustardUI/Rigify-class + GZM-style widget set), including **dedicated genital bones**: `vag.main`, `vag.controller`, `vag.top`, `vag.bottom`, `vag.scale`, `gen.mid`, `anus.main`, `anus.controller`, `anus.top`, `anus.bottom`, `anus.center.r`, `anus.center.l`, `anus.scale` — the listing's "dedicated bones for the genitals" claim verified in the file. A leftover raw Diffeomorphic DAZ scene (`DazStuffs` collection, incl. a `Genesis 8 Female` armature) also ships in the file, hidden from render; it is not the league body.
- **Textures:** 155 images, **154 packed** into the file (external paths are dead DAZ-machine paths but the packed data is what renders — D0 render below is fully textured). **Shipped animations: none recorded** (no actions surfaced in the inspection). **Shipped physics: none recorded** beyond the rig.
- **D0 default render:** `~/workspace/xxxsl-review/signings2/d0-tsukushi.png` (nude body + hair + eyes/lashes, all outfit collections hidden, all keys at base, Cycles CPU) — full bare body, textured skin, modeled gens cleft at the pelvis, visually confirmed.
- **Godot import/load: NOT YET RUN** — no D0 GLB export was attempted this pass (her data was signed earlier from listing-level evidence; the GLB export + engine load check remain owed, same queue as Yennefer/Roku's export step). File-level D0 is now proven, so the earlier listing-level PASS is upgraded, not changed.
- **Verdict: PASS (file-confirmed).** Proven bare with modeled, morph-driven anatomy and dedicated genital bones; outfits fully separate. Settles the one named step her inventory sheet had open (§3: open the file on this machine and run the layer dump — done).

---

## Shadowheart — textures landed + re-export addendum (2026-12-08, later session)

- The owed companion file **"Textures - Alpha 2 and 3" is now downloaded**: `shadowheart_textures_alpha1_TSiglvk.zip` (475,897,476 B, sha256 82b78c2541167a3148a2a30c2915ad1d1838722438994d2e3786e076fab90f9c), extracted to `~/workspace/xxxsl-acquisition/shadowheart/textures/` (105 files). All 71 images in the staged export copy now resolve (0 missing) — the export copy's stored paths (`//../../../xxxsl-acquisition/shadowheart/textures/…`, relative to the staging folder) point at this folder. Landed in repo at `binaries-pieces/shadowheart-textures/` (23 pieces + manifest, reassembly sha256 verified).
- **Re-export:** `models/shadowheart.glb` in the Godot project replaced — **202,907,600 B** (was 64,661,448 B placeholder build), exported from the staged `export_copy.blend` with the wiring lane's settings (export_apply=False, morph normals/tangents off). **24 real images embedded** (Xi Yue skin UDIM tiles 1001–1005, LegsD, hair, eyes, mouth UDIMs, tear, genitals-zone maps) vs 4 placeholder images before. Preservation re-verified on the new GLB: **516/516 joints**, per-mesh shape keys **Body 746 / Eyebrows 52 / Eyelashes 76 / Eyes 1 / Mouth 6 / Tear 52 / Hair 0 = 933 — MATCH** with the source counts. Note: the body-zone materials (Legs/Arms/Head/Body/Genitals) share one UDIM skin image set in the source, so the glTF exporter merges them into per-tile variants of one skin material — that is the faithful standard export of this file, not a texture loss (the placeholder build only *looked* per-zone distinct because its repointed placeholder images defeated the exporter's dedup).
- **Blender-side proof:** a Cycles render of the same export copy with real textures shows correct realistic skin, arms in A-pose, modeled anatomy (`blender-d0-textured.png` in the signing staging folder).
- **Godot: import PASS** (`models/shadowheart.glb.import` now exists; project import completed clean for her — the only errors in the import log are the pre-existing fighter3d gaps). **In-engine capture:** `~/workspace/xxxsl-review/signings2/ingame-d0-shadowheart.png` (shoot_d0.gd, all 7 keep-list meshes, h=1.84). **Capture state — textures ARE live in-engine (grey-placeholder state gone), with two named engine-side defects for the wiring lane:** (1) skin reads flat glossy pink in-engine and the eyes read white — the same DAZ-base material family issue as the hobossy trio/Katarin, NOT a missing-texture state (her Blender render with the same textures is correct); (2) her arms sit rotated behind the body plane in the engine rest pose — only the hands peek out at hip height — while the file/Blender pose has them in a normal A-pose: a skeleton rest-pose issue in-engine, not a file defect.
- Her wiring status upgrades from "WIRED WITH TEXTURE GAP" to **WIRED — textures landed and in-engine; engine material/rest-pose defects open with the wiring lane.**

---

## D0-check template (reuse for every future conditional yes)

`YYYY-MM-DD — <Girl> (<Team> slot <n>): **PASS / FAIL / UNPROVEN** — nude base: <evidence>; clothing separation: <evidence>; genital/anatomy: <evidence>; file inspected: <yes — path + method / no>; settles it: <exact step for anything unproven>.`

## In-engine fix pass session 3 (2026-12-09) — in-game D0 status updates
- **Midna: IN-GAME PASS with one named minor defect.** Fixed GLB (sha256 0055076d…) in the Godot project + repo binaries-pieces/midna-std-glb. Stray emissive removed, bangs restored, preservation exact vs shipped baseline, IBM clean. Capture: ingame-d0-midna.png. Minor defect: procedural iris/pupil painting does not survive Principled conversion (three bake routes tested with file evidence); eyes render in the maker's sclera colour [0.815,0.584,0.05].
- **Marisa: IN-GAME PASS.** Fixed GLB (sha256 c9cc330f…) in project + repo binaries-pieces/marisa-std-glb. True albd diffuse replaces cmask (black face/glowing eyes fixed); hair colourized from the maker's own shader tint (signature red). 877 joints / body targets 4 preserved, IBM clean. Capture: ingame-d0-marisa.png.
- **Laura Matsuda: IN-GAME PASS — torso restored.** Fixed GLB (sha256 de077f98…) in project + repo binaries-pieces/laura-std-glb. Cause isolated: the Khronos exporter splits UDIM-image materials per tile when embedding images and drops faces (47,755 → 37,536; losses in tile 1001 + part of 1003). Repaired by a manual per-tile material split in the working copy (laura_prep.py); Body back to 47,755/47,755 tris, 36 targets/prim, IBM clean. FRONT capture: ingame-d0-laura.png. Green nails are the file's own authored polish colour.
- **Mandy: IN-GAME body PASS in capture; brow-colour re-export pending.** Fixed GLB in project; capture ingame-d0-mandy.png shows speckle gone, gens textured, 555 targets / 387 joints preserved. Remaining cosmetic defect in that capture: brows render white (Hair-Principled colour [0.018,0.006,0.002] dropped by the exporter); the cfg fix is written and the re-export is queued behind a quiet RAM window on this cell. Lucia (hobossy) and Vicki remain queued on the same proven recipe.
