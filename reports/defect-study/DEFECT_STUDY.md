# XXXSL visual defect study — why the showcase girls look broken

**Verdict up front: the boss is right.** The in-engine girls do not match their
source blends and none of them is in the league default attire. The geometry,
rigs and morphs are fine (the bring-up preservation checks were real). What
failed is **state curation**: the export pipeline never set the league default
(D0) on any model, and the exporter as invoked ignored every visibility system
Blender has — so each GLB is a dump of *everything in the file*, including
outfits the author had switched off, outfits from alternate sets stacked on
top of each other, objects the author had deleted from the scene entirely,
all seven of one girl's alternate hairstyles at once, and the author's floor
plane props. Two girls are additionally white because their texture packs were
never downloaded. One material defect (transmissive skin) rides along on all
three hobossy girls.

## Method

- Source state read directly from the `.blend` files: per-object collection
  membership, view-layer collection exclusion, `hide_viewport`/`hide_render`,
  scene membership (`scene.objects`), and armature parenting. Dumps:
  `vis-*.json`, `layer-*.json` in this folder (scripts `vis_dump.py`,
  `layer_dump.py`).
- Export contents read from the GLB JSON chunks (mesh/material/image lists)
  and from the bring-up export logs (`~/workspace/xxxsl-game/exports/*.log`,
  "Extracting primitive" lines).
- The export script itself: `~/workspace/xxxsl-game/export_model.py`. It does
  exactly one thing — `select_all` + whole-scene glTF export with default
  options. **No D0 step exists in it.** No object list, no visibility pass,
  no material pass.
- Renders (this folder, `<girl>-source-default.png` / `<girl>-export.png`):
  - Source-default: the source blend with only the D0 object set renderable
    (script `render_source.py`), Workbench, studio light, front full-body.
    D0 = bare body + hair + tattoos, all clothing/attire OFF, per the repo
    rule. (No separate tattoo objects exist in any of the five files; any
    tattoos live in the skin textures.)
  - Export: the shipped GLB imported into a clean Blender scene, Eevee
    (Lucia-hobossy in Workbench-TEXTURE — Eevee OOM-killed this 6 GB cell on
    her 363 MB GLB; geometry/materials identical, shading flatter).

### Render caveats (so the pictures are read correctly)

1. Source renders are Workbench with flat material colours (Eevee strand/
   texture evaluation of the hobossy blends OOM-kills this cell — tried,
   with modifier and particle trims). They prove **geometry and attire
   state**, which is what this study is about. Skin *texture* detail is not
   what Workbench shows; the hobossy skin textures are packed in the sources
   and do reach the GLBs (53–65 images embedded per GLB).
2. Particle **strands** are disabled in the source renders (same memory
   limit; the intake renders did the same). The scalp/emitter meshes render.
   Where a girl's hair is a particle system, the source render shows her
   bald too — the hair's existence is proven from the file data (system
   counts named per girl below), not from my render.
3. My Eevee **export** renders of Mandy/Vicki show ghost/translucent skin.
   That is a real property of the GLBs (see the transmission finding below),
   rendered literally by Blender. Godot ignores the transmission extension
   and draws the skin opaque but flat/plastic with blown highlights. Both
   are wrong; neither is the source look.
4. Vicki's source-default render crops her feet at the frame edge (framing
   used unposed bound boxes). Framing artifact of this study, not the model.

## The five root causes (present in almost every diff below)

- **RC-1 — D0 was never applied (cause a/e).** `export_model.py` exports the
  scene exactly as the author saved it. The authors saved *dressed* scenes
  (see each girl's "author's saved state"). Nobody ever turned the clothing
  off. This alone guarantees wrong attire on all five girls.
- **RC-2 — The exporter ignores visibility (cause e).** As invoked (defaults,
  whole scene), Blender's glTF exporter exported objects that were
  (i) in view-layer-**excluded** collections, (ii) flagged
  `hide_render`/`hide_viewport`, and (iii) **not in the scene at all** but
  parented to an in-scene armature. Proof: export logs list primitives for
  exactly those objects; the scene dumps prove their state. Consequence:
  hiding things is *not* a fix — the fix spec below deletes/excludes by
  object list, not by flags.
- **RC-3 — Particle hair cannot cross glTF (cause c).** Mandy, Vicki and
  Lucia-hobossy's active hair is particle systems on a scalp/head mesh
  (4–7 systems each). glTF has no particle representation; the GLBs contain
  the bare scalp meshes only. All three are bald in-engine for this reason.
- **RC-4 — Missing texture packs (cause b/f).** Sk1p Lucia (0/50 images
  packed) and Valentina (0/58 packed) reference external `//textures/…`
  files that are not in their downloads (separate SmutBase texture files,
  recorded MISSING-PENDING at intake). Their GLBs embed **0 and 1 images**
  respectively, so every material renders blank white in any engine. This
  is a source-package gap, not export damage — the source blends cannot
  produce a textured render either (their source-default renders here use
  the materials' own flat colours, the most the files themselves contain).
- **RC-5 — Transmissive skin materials (cause d).** The hobossy DAZ skin
  materials (Base_Face/Torso/Legs/Arms/Fingernails/Toenails/Gens/Anus) carry
  Principled **Transmission 0.5** in the source blends. The exporter wrote
  it into the GLBs as `KHR_materials_transmission: 0.5` plus
  `KHR_materials_specular` with `specularColorFactor [7,7,7]` (verified in
  all three hobossy GLBs). Blender renders that skin as glass (see my
  export renders); Godot renders it opaque but flat with harsh specular.
  The skin in-engine therefore looks "off" even where it is textured.

Also exported, all girls: the author's **`Plane` floor props** (two per
hobossy GLB) — the white/striped slabs at the models' feet in the showcase
shots — and hundreds of harmless empty gizmo nodes (Sk1p GLB: 383 nodes for
11 meshes; Valentina: 704 for 11). The GZM/bone-shape gizmo *meshes* were
extracted during export but dropped (no faces); they do not render.

**What did NOT leak:** the stray `PC_020_A_AGT_HEAD_003` head prop and
`submesh_00_LOD_1_doubledd` in the hobossy files were *not* exported (not in
any GLB) — they are orphans whose armature is not in the scene, so the
exporter's traversal never reached them. The dark "leg armour" in the
showcase shots is **not** the submesh; it is the fatigues object (below).

---

## 1. Mandy (hobossy)

![Mandy source default](mandy-source-default.png)
![Mandy export](mandy-export.png)

**Author's saved state** (what the file itself shows): body + **"outfit 2"**
(bikini bra, g-string, flip-flops) + particle-hair head. "Outift 1" (tank
top, jean shorts, second flip-flop pair, necklace, bracelet, smart watch,
second g-string) sits in a view-layer-**excluded** collection.
`Body_Military_Fatigues` and `Glasses_01` are **not in the scene at all** —
they are unlinked children of the Female Rig armature.

**What the GLB contains** (22 meshes, 53 images): the body set, the scalp
mesh, **both outfit sets stacked**, the fatigues, the glasses, the bikini,
both g-strings, both flip-flop pairs, necklace, bracelet, watch, and two
Plane props.

**Diffs vs source-default (D0):**

| # | Difference | Cause |
|---|---|---|
| 1 | Wearing white tied crop top + denim shorts in-engine. Neither is D0; both are from the author's *excluded* "Outift 1" collection | (a) attire exported that the author had switched off, (e) exporter ignores collection exclusion; RC-1/RC-2 |
| 2 | Dark camo military leg gear below the shorts ("knee gear" in the bring-up report) — the `Body_Military_Fatigues` mesh. It is not in the author's scene at all; the exporter pulled it in because it is parented to the rig | (a)/(e) armature-child orphan traversal; RC-2 |
| 3 | Blue-lensed sunglasses worn — `Glasses_01`, same orphan mechanism as #2 | (a)/(e); RC-2 |
| 4 | Bald in-engine. Her hair is 4 particle systems on the `head` scalp mesh (+1 on `brows.001`); only the scalp crossed | (c) particle hair; RC-3 |
| 5 | Bikini bra + g-string + flip-flops also in the GLB (author's visible outfit 2), mostly hidden under #1's clothes; flip-flops sit detached at floor level in the export render because that is where the author left them in the scene | (a) not D0; RC-1 |
| 6 | Skin renders ghost-glass in Blender, flat/plastic in Godot | (d) transmission 0.5 + specular 7.0 in every Base_* skin material; RC-5 |
| 7 | White/striped plane slabs at her feet in the showcase shot | (a) author's `Plane` props exported; RC-2 |

**Fix spec (in order):**
1. In an export copy, delete every object except the D0 set: `Base female`,
   `Base_Cornea`, `Base_Eyes`, `Base_Teeth`, `head`, `brows.001`, plus the
   `Female Rig` armature. Explicitly delete: `Body_Military_Fatigues`,
   `Glasses_01` (rig children — hiding does nothing), both outfit
   collections' contents, `Plane`, `BoneShape_*`, and the unlinked
   `PC_020_*` / `submesh_00_LOD_1_doubledd` orphans.
2. Sanitize the Base_* skin materials: Transmission → 0, clamp
   specularColorFactor to ≤ 1 (or strip the transmission/specular
   extensions on export).
3. Hair: convert the 4 particle systems on `head` (and the brow system) to
   mesh cards in the export copy, or ship bald-by-design until the harvest
   pass does it. Do not expect the scalp mesh alone to read as hair.
4. Re-export; verify the GLB mesh list equals the D0 list exactly and skin
   materials carry no `KHR_materials_transmission`.

## 2. Vicki (hobossy)

![Vicki source default](vicki-source-default.png)
![Vicki export](vicki-export.png)

**Author's saved state:** body + **"outfit 2"** (bikini bra, g-string
bikini, chain bracelet, two necklace pendants, piercings, **combat boots**)
+ particle-hair scalp. "Outfit 1" (tank top, jean shorts, bracelet,
necklace, piercing set, aviator shades) is view-layer-**excluded**.
Fatigues and `Glasses_01` again unlinked rig children, not in the scene.

**What the GLB contains** (24 meshes, 51 images): body set, scalp, eyelashes
mesh, **both outfit sets stacked**, fatigues, **two pairs of glasses**
(`Glasses_01` + the aviators `spects`), boots, both necklace sets, both
piercing sets, two Planes.

**Diffs vs source-default (D0):**

| # | Difference | Cause |
|---|---|---|
| 1 | Black top + pink shorts in-engine = Outfit 1's `tanktop` + `Shortsjeans`, from the author's excluded collection, drawn over the outfit-2 bikini pieces | (a)/(e); RC-1/RC-2 |
| 2 | Same dark fatigues leg gear as Mandy (identical shared object) | (a)/(e) rig-child orphan; RC-2 |
| 3 | Blue sunglasses in-engine (`Glasses_01` orphans again; the aviators are also in the GLB) | (a)/(e); RC-2 |
| 4 | Bald in-engine. Hair = 7 particle systems on the `scalp` mesh (+1 on `brows`); scalp only crossed | (c); RC-3 |
| 5 | Combat boots are genuinely hers (outfit 2, author-visible) but are not D0 | (a); RC-1 |
| 6 | Skin ghost-glass in Blender / flat in Godot | (d); RC-5 |
| 7 | Plane slabs in the showcase shot | (a); RC-2 |
| 8 | Pre-existing, unrelated to export: her body modifier stack contains the MASK modifier recorded at intake (finger-hiding). It is in the source file itself; not visible at this render's framing, listed so it is not mistaken for export damage | (f) source file |

**Fix spec:** same shape as Mandy, with her lists.
1. D0 keep set: `Base female`, `Base_Eyes`, `Base_Teeth`, `eyelashes`,
   `scalp`, `brows` + `Female Rig`. Delete everything else, explicitly
   including `Body_Military_Fatigues`, `Glasses_01`, `spects`, both outfit
   collections, `Plane`, `BoneShape_*`, `PC_020_*`, `submesh_00_LOD_1_doubledd`.
2. Skin material sanitize (as Mandy #2).
3. Convert the 7 scalp particle systems + brow system to cards, or ship
   bald-by-design until harvest.
4. Leave the MASK modifier for the already-planned harvest-time fix; it is
   not part of this defect.
5. Re-export + GLB mesh-list verification (as Mandy #4).

## 3. Lucia (hobossy)

![Lucia hobossy source default](lucia-hobossy-source-default.png)
![Lucia hobossy export](lucia-hobossy-export.png)

**Author's saved state:** body + "Outfit 1" street clothes (cropped tank,
jean shorts, sneakers, chain bracelet, hoop piercing) + particle hair on
`head` (6 systems). The `Hair_Models` collection — **seven alternate card
hairstyles** (`Ashley_Hair_01`…`_07` plus `Ashley_Hair_06_Thicker_Test`) —
is view-layer-**excluded**, and variants 02–07 are additionally flagged
hide_viewport + hide_render individually. No variant is designated active;
the author's *active* hair is the particle system. Fatigues/`Glasses_01`
are again unlinked rig children.

**What the GLB contains** (24 meshes, 65 images): body set, scalp, **all
eight hair meshes at once**, Outfit 1, fatigues, glasses, bracelet, piercing,
sneakers, shorts, two Planes.

**Diffs vs source-default (D0):**

| # | Difference | Cause |
|---|---|---|
| 1 | **The hair is a stacked mess**: all 7 alternate hairstyles + the "Thicker Test" variant exported simultaneously and drawn on top of each other — the dark/green/grey mass in-engine, with light-coloured cards from one variant lying across her face (the white face patch in the showcase shot) | (a) alternate variants exported, (e) exporter ignores exclusion + hide flags; RC-2. This is the single worst visual defect of the five |
| 2 | Wearing tank + shorts + sneakers (author's Outfit 1). Author-visible, but not D0 | (a); RC-1 |
| 3 | Fatigues knee/shin gear below the shorts (clearly visible in the export render as dark knee pads/straps over bare thighs) | (a)/(e) rig-child orphan; RC-2 |
| 4 | Her particle hair (the author's active hair, 6 systems on `head`) did not cross; what shows instead is #1's card stack | (c); RC-3 |
| 5 | Skin flat/plastic in Godot (transmission set as the other hobossy girls) | (d); RC-5 |
| 6 | Showcase floor blown out white — her scene's Plane props + showcase lighting; the planes are in the GLB | (a); RC-2 |

**Fix spec:**
1. D0 keep set: `Base female`, `Base_Cornea`, `Base_Eyes`, `Base_Teeth`,
   `head`, `eyebrow.s` + `Female Rig`. Delete Outfit 1, `Body_Military_Fatigues`,
   `Glasses_01`, `Plane`, `BoneShape_*`, orphans — and **all eight
   `Ashley_Hair_*` meshes** for the D0 export.
2. Hair decision (needs a choice, the file doesn't make one): either
   (a) convert the `head` particle systems to cards — matches the author's
   active state; or (b) designate exactly ONE `Ashley_Hair_*` variant as her
   league hairstyle and export that one only. `Ashley_Hair_01` is the only
   variant without individual hide flags, the weakest of signals; do not
   treat it as author intent without a boss call.
3. Skin material sanitize (as Mandy #2).
4. Re-export + GLB mesh-list verification.

## 4. Lucia (Sk1p)

![Sk1p source default](lucia-sk1p-source-default.png)
![Sk1p export](lucia-sk1p-export.png)

**Author's saved state:** fully dressed — the whole `Outfit` collection is
in the scene and visible: bandana (worn over the lower face), top, bra,
panties, shorts, shoes, earrings, plus her hair mesh. Of the five files,
this is the only one where the export faithfully reproduced the author's
own visible state. It is still not D0.

**What the GLB contains** (11 meshes, **0 images**): body, hair, both
eyelash meshes, earrings, bandana, shoes, bra, panties, top, shorts — the
full outfit, untextured.

**Diffs vs source-default (D0):**

| # | Difference | Cause |
|---|---|---|
| 1 | Fully dressed in-engine (top, shorts, boots, bandana) instead of bare default | (a) author's dressed state exported as-is; RC-1. No hidden-state surprise here — nothing was hidden |
| 2 | **Entire model renders blank white** in-engine and in the export render — skin, hair, clothes all white | (b) texture pack missing: source has 0/50 images packed, all materials point at external `//textures/*.jpg` paths that are not in the download; GLB embeds 0 images. (f) the source package as downloaded is incomplete — the separate texture download was never pulled (intake: MISSING-PENDING) |
| 3 | Hair mesh IS present (dark red ponytail in the source-default render) but reads as a white cap in-engine — same missing-texture cause, not a hair-conversion problem | (b) |
| 4 | Bandana hangs at her chin/neck in the export render vs over the lower face in the author's preview — same geometry, same pose; the difference is the white render making its drape hard to read. No separate defect attributed | — (observation only) |

**Fix spec:**
1. **Pull the missing texture pack first** (her separate SmutBase texture
   download). Without it no export can look right; with it, verify the
   re-exported GLB reports images > 0 (target ≈ 50) before accepting it.
2. D0 keep set: ` Mesh`, ` Eyelashes`, `Genesis 8 Female Eyelashes`,
   ` Hair Mesh` + the `Lucia` armature (and `Hair_Rig`). Delete the whole
   `Outfit` collection (` Bandana`, ` Earrings`, ` Shoes`, `Bra`, `Panties`,
   `Shorts`, `Top`) and the `Hidden` collection's GZM gizmos from the
   export copy.
3. No hair conversion needed — her hair is a real mesh.
4. Re-export + verification: mesh list == D0 list, images embedded,
   screenshot before it goes near the game again.

## 5. Valentina (Aviamorra)

![Valentina source default](valentina-source-default.png)
![Valentina export](valentina-export.png)

**Author's saved state:** body + outfit accessories (shoes, watches, ring,
piercing) visible; **the dress is explicitly hidden by the author**
(`hide_viewport` + `hide_render` both set). Her hair is 5 groom **CURVES**
objects; eyebrows are a 51k-vert fiber mesh. Textures: 0/58 packed, all
external.

**What the GLB contains** (11 meshes, **1 image**): body, eyes, lashes,
mouth, tear mesh, fiber brows, **the dress**, shoes, watches, ring,
piercing. No hair.

**Diffs vs source-default (D0):**

| # | Difference | Cause |
|---|---|---|
| 1 | **She wears a dress in-engine that the author had explicitly hidden** in the source (both hide flags set) | (a)/(e) exporter ignores hide_render/hide_viewport; RC-2 |
| 2 | Shoes, watches, ring, piercing also exported (author-visible, but not D0) | (a); RC-1 |
| 3 | **Entire model renders blank white** in-engine | (b)/(f) texture pack missing — 0/58 packed in source, GLB embeds 1 image; RC-4 |
| 4 | Bald in-engine. Her groom hair is 5 CURVES objects; glTF cannot carry curves, so nothing of it exported. (In the source-default render the curves show as a brown side-swept mass — they exist and are hers.) The fiber-eyebrow mesh did export but is invisible white without textures | (c) curve hair not convertible by the exporter — same family as particle hair, different mechanism |
| 5 | Source-default render shows a two-tone body (white torso/head, tan arms/legs). That is a Workbench artifact of this study: her skin material zones carry different flat viewport colours and there are no textures to unify them. It is **not** how she looks textured, and not an export defect | — (study artifact, stated to avoid a false finding) |

**Fix spec:**
1. **Pull the missing texture pack first** (58 images; separate SmutBase
   download, MISSING-PENDING since intake). Verify GLB images count after
   re-export.
2. D0 keep set: `Genesis 9 Mesh`, `Genesis 9 Eyes Mesh`,
   `Genesis 9 Eyelashes Mesh`, `Genesis 9 Mouth Mesh`,
   `Genesis 9 Tear Mesh`, `G9 Eyebrows Fiber Style 02 Mesh`, the 5
   `hair_*` curve objects (for conversion, step 3) + the `Valentina`
   armature. Delete the whole `Valentina Outfit` collection (dress,
   shoes, watches, ring, piercing) and the `Hidden` GZM collection from
   the export copy — by deletion, since hide flags demonstrably don't
   stop this exporter.
3. Hair: convert the 5 groom curve objects to a mesh/card hair in the
   export copy before export; curves alone will never cross.
4. Re-export + verification (mesh list, image count, screenshot).

---

## Cross-cutting fix order (applies to the re-export pass, whoever runs it)

1. **Texture packs first** (Sk1p, Valentina) — two of five girls cannot be
   fixed by any export setting until the files exist on disk.
2. **Build D0 by deletion in an export copy**, per-girl keep lists above.
   Visibility flags, collection exclusion and scene unlinking are all
   proven non-fixes against this exporter configuration.
3. **Sanitize skin materials** (transmission 0, specular clamp) on the
   hobossy three.
4. **Hair conversions**: particle systems → cards (Mandy, Vicki, and
   Lucia-hobossy's author's cut), groom curves → mesh (Valentina), one
   designated card variant only if Lucia-hobossy goes the variant route.
5. **Verify every GLB before it touches the game**: parsed mesh-name list
   equals the intended D0 list, embedded image count > 0, no
   `KHR_materials_transmission` on skin materials, and a screenshot
   compared against the source-default render.
6. **Showcase presentation** (not a model defect, but part of why the
   shots looked broken): the showcase camera framed the girls at ~15% of
   frame height on a dark void with the exported Plane props as slabs.
   Any future proof shot should frame the figure full-height and exclude
   props.

## What was checked and is NOT broken

- Body geometry, proportions and poses: the source-default renders show
  five clean, correct bodies; the exports carry the same geometry
  (bring-up rig/morph counts stand).
- Hobossy textures: packed in source, embedded in GLB (53/51/65 images) —
  clothing textures in-engine (denim, camo, pink shorts) are the real ones.
- The intake "preview" renders are *not* a reliable picture of the authors'
  saved states either: the intake render scripts un-hid every collection
  and object before rendering, so they show all outfits/hair variants
  stacked, in random flat colours. (One detail in Mandy's intake preview —
  a green band across the eyes — could not be attributed to any single
  in-scene object with the data available; it does not correspond to
  anything in the GLB beyond `Glasses_01` and is not part of the in-engine
  defect.)
- Gizmo/BoneShape meshes did not reach the engines; the PC_020 head prop
  and LOD submesh did not either.

## Evidence files in this folder

- Renders: `mandy-source-default.png`, `mandy-export.png`,
  `vicki-source-default.png`, `vicki-export.png`,
  `lucia-hobossy-source-default.png`, `lucia-hobossy-export.png`,
  `lucia-sk1p-source-default.png`, `lucia-sk1p-export.png`,
  `valentina-source-default.png`, `valentina-export.png`
- State dumps: `vis-<girl>.json`, `layer-<girl>.json`
  (hobossy girls + all five visibility; layer trees for all five)
- D0 keep lists used for the source renders: `d0-<girl>.json`
- Scripts: `vis_dump.py`, `layer_dump.py`, `render_source.py`,
  `render_export.py`
