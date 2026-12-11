# Dani Vega build + four G9 outfits registration — 2026-12-11

## Dani Vega (Mr shub, claimed FREE on RenderHub 2026-12-11)

Her name is **Dani Vega** everywhere in outputs; no shipped file contains
"Lucia"/"Lousia" (byte-checked in both GLBs: 0 hits). Licence Extended Use
(IP Restricted), record only per user ruling that licences don't decide
inclusion. Team assignment is the user's call: registered OPEN free agent /
unassigned, Bench both sports, no invented team slot.

Source: `dani_vega_mr_shub.zip` 160,749,658 B, sha256
`7aa4faef01e911da7d751f974b075bfeb7e0778f806b0ae4a9b58bd32aba8590`
(blend 180,071,351 B sha256 `ccf70ce9…a647bc` + textures zip).
Renamed working blend staged here as `dani_vega.blend`; build script
`build_dani.py` (Blender 5.3.1 headless).

### Exports (in game project + staged copies here)

| File | Bytes | sha256 |
|---|---:|---|
| `models/dani_vega.glb` (D0: body+hair+lashes, morphs, embedded images) | 59,687,372 | `85eb34615396e38045d5345b3da11ba04f958fb2a9d7cc94b87b991826ba0aa1` |
| `models/attires/dani_vega_attires.glb` (all layers, morphs off, images NONE — house attire pattern) | 6,355,724 | `69aa3f390db2c683edf733c8a5e9bbb8c7deacaaea5bf124c30bc4430df8be55` |

No texture downscale was needed; no OOM.

### Preservation check — PASS

Before/after snapshot in Blender (source blend vs renamed built blend),
identical vertex/bone hashes:

- Body `dani_vega_body`: 18,291 verts, 18,082 polys, 171 vertex groups,
  120 shape keys (Basic + 119 morphs, **all values 0** — basis is the
  authored look, no physique change), vert hash `792c68928eba0cfe` both sides.
- Main rig: 329 bones (171 deform), bone name/head/tail hash
  `9e96fa43ea08697e` both sides. GLB skin joints = 329, IBM count 329.
- Hair: 20,285 verts, hash identical; hair rig 8 ponytail bones, hash
  identical. GLB hair skin = 9 joints (8 + exporter neutral bone: 12,135 of
  20,285 hair verts are weighted only to non-bone groups in the source —
  "head neck upper"/"hair root" — so they ride the neutral bone/head-parented
  hair rig exactly as authored; ponytail verts keep their weights).
- Clothing pieces unchanged: top 4,606 v / 31 keys, bra 13,064 / 31,
  shorts 11,129 / 88, panties 4,518 / 84, shoes 14,246 / 6,
  bandana 442 / 30 (rigid, bone-parented to head, no skin weights in
  source), earrings 922 / 7. Hashes identical before/after.
- GLB morph targets: 119 on every body primitive, `targetNames` 119,
  authored weights all zero. Exporter truncates to top-4 joint influences
  (house pattern, warned in log); subsurf not applied (`export_apply=False`,
  house pattern).
- Authored morph profile registered: `dani-vega` in
  `league/data/authored_morph_profiles.json`, total_targets 119, values {}
  (nothing to apply in Godot — basis is authored). Generator
  `league/tools/extract_authored_morphs.py` now includes her.

### Materials (the DAZ Cycles-Only defect, fixed)

29 materials rebuilt as clean Principled graphs from the maker's own
textures. Body skin diffuse = maker's Face-C/Torso-C/Legs-C/Arms-C
(UDIM-offset UVs, repeat wrap), teeth = G8FBaseMouthMapD, eyes = Eye-1
(irises/pupils/sclera), cornea/eye-moisture = alpha 0.12 BLEND,
hair/lashes = base-texture alpha clip (MASK, cutoff via GREATER_THAN node;
maker's AO-as-alpha links dropped), clothing = maker's diffuse+normal.
G8 eyelash mesh kept as authored (alpha 0, invisible; visible lashes are
the separate lash mesh).

Genitalia/Anus: diffuse+normal on the **second UV** (`TEXCOORD_1` in GLB,
verified), normal = GensMapNM. Diffuse is a composite
(`dani_vega_gens_diffuse.jpg`, staged here): Torso-C baked into gens-UV
space through the body triangles (base UV → gens UV), blended to
0.85×GensMapD by GensMapT^1.5 (their Mix Shader factor is
Influence×GensMapT; their gens base is 0.5×GensMapD). First export with
raw GensMapD showed a bright-pink fan patch with a hard edge in the
crotch crop; flat-tone composite still showed the fan; baked-torso
composite blends seamlessly (see visual verdict).

### Registration (game project files changed)

- `models/dani_vega.glb`, `models/attires/dani_vega_attires.glb` (+ Godot
  `.import` + extracted textures `models/dani_vega_*.jpg/png` from import)
- `models/manifests/dani_vega.json` (new)
- `league/data/attires/dani_vega.json` (new: D0 + street outfit +
  bra/panties set, 7-piece library), `league/data/attires/index.json` (+1)
- `league/data/roster.json` (+1 OPEN free agent, SIGNED, Bench/Bench)
- `league/data/authored_morph_profiles.json` (+dani-vega) via generator
- `league/data/character_packages.json`, `morph_inventory.json`,
  `morph_map.json` (+dani_vega: 119 targets/dials, regions anatomy,
  butt_glutes, chest_breasts, full_body, other) via
  `league/creation/build_packages.py` (slug added to its map).
  Generator also refreshed `lucia_hobossy` morph_inventory mesh name
  (stale vs her current GLB; total unchanged 649) — only unrelated diff.
- `league/data/parts_catalogue.json` via generator (see below)
- `shoot_d0.gd` (+dani-vega entry), `shoot_dani_vega.gd` (new capture driver)
- Generators edited: `league/tools/extract_authored_morphs.py`,
  `league/creation/build_packages.py`, `league/tools/gen_parts_catalogue.py`

No GitHub push (parent lane lands), no git run in `~/workspace/xxxsl-git`.

### Visual gate — captures + honest verdict

Captures in `~/workspace/xxxsl-review/signings2/` and staged in
`captures/` here: `ingame-d0-dani-vega.png` (front, shoot_d0),
`dani-vega-d0-back/left/right.png`, `dani-vega-crop-face/crotch/hand_l/hand_r.png`.

Inspected by eye:
- Front/back/side: clean A-pose, skin textured (no chalk), ponytail present
  back/side, proportions and silhouette clean, no spikes/holes seen.
- Face crop: eyes blue and correctly textured (no white/black eyes),
  lashes present, brows/lips painted, hairline is a hard slicked edge
  (authored), slight grey specular streak in hair at roughness 0.5 —
  raised to 0.65 in final export.
- Hands: clean fingers/nails, no distortion.
- Crotch crop: first export FAIL (bright pink fan patch, hard edge);
  final composite PASS — fan patch gone, seamless blend into torso skin,
  anatomy present closed/flush as authored with pink detail visible in
  the crop, no black gens. Verified on runtime-loaded final GLB
  (`dani-vega-runtime-crotch.png`) and re-verified on the imported scene
  capture below.
- Skin reads glossy/plastic under the D0 stage lights (maker roughness
  0.5046 kept); same stage look as other DAZ girls.

## Four G9 outfits — registered, pending Genesis 9 base

Genesis 9 base is **not yet fetched**: every piece is registered with
`fitted_state: pending_genesis9_base_not_fitted`, `fitted_bodies: []`,
`target_base: Genesis 9`, fit note stating no mesh-on-pilot proof exists.
Nothing extracted into the game; piece lists from `unzip -l` only.
Parts catalogue 338 → 355 (+7 Dani pieces, +10 G9 pieces); by_kind gains
`g9_outfit: 10`; swimming tag 0 → 1 (swimsuit), all_sport +4 (trainee).

| Piece id | Slot | Source zip (sha256) | Contents proven by listing |
|---|---|---|---|
| `g9-sexy-pleated-swimsuit` | outfits, swimming | sexy_pleated_swimsuit…zip `02c2de35…f983b29` | zer: 1 wearable duf + 25 material presets, 122 dsf, 62 png |
| `g9-trainee-shirt/jeans/sneakers/suspenders` | bras_tops/pants/footwear/torso_accessories, all_sport | trainee_outfit…zip `b291525e…c5724` | KuraiKya: Shirt/Jeans/Sneakers/Supenders [sic] dufs + Load All, 313 dsf |
| `g9-london-streetwear-tanktop/pants/shoes` | bras_tops/pants/footwear, casual | london_streetwear…zip `491a6b9d…0266e` (nested My Library.zip) | KuraiKya: TankTop/Pants/Shoes dufs + Load All, 221 dsf |
| `g9-kathy-tai-chi-top-materials` + `g9-kathy-tai-chi-pants-materials` | bras_tops/pants, casual | kathy_tai_chi…addon.zip `388e70f4…2ce0f` | KuraiKya ADDON: 5 top + 5 pants material dufs + textures, **zero .dsf geometry — base outfit NOT in zip**, presence elsewhere unconfirmed |

Generator: `G9_ENTRIES` in `league/tools/gen_parts_catalogue.py` (sport
overrides for swimsuit/trainee), so regeneration keeps them.

## Open items for parent lane

1. Land staged files + game-project diffs to repo (batched, fewest taps).
2. Team assignment for Dani Vega (user's call) → reskins/uniform generate
   from her piece library then.
3. Genesis 9 base fetch → fit the 10 G9 pieces (Kathy needs its base
   outfit geometry first; addon alone cannot be worn).
4. Bikini layer for Dani (missing from source, flagged in attire JSON).
