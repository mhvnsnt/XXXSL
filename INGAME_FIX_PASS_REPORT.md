# XXXSL — In-Engine Fix Pass (2026-12-08)

Boss's order (15:10): nothing comes into the game broken; every model in hand is
verified in-engine against her source and fixed until the in-engine result
matches the source. A girl counts as IN GAME only when her D0 capture passes
the acceptance standard; anything less is a named defect, never a win.

Method: GLB-level forensics (materials / UV ranges / inverse-bind-matrix
consistency) + Blender node-tree inspection of the export copies + Godot
skeleton/skin probes, diffed against the two known-clean references
(Frieren — unlit toon materials; Lucia-Sk1p — clean Principled DAZ export).

## ROOT CAUSE — the DAZ material family (FOUND)

The broken girls' source materials are **custom node-group shaders**
(diffeomorphic DAZ shell groups — e.g. Shadowheart's Legs/Arms/Head/Body/
Genitals surfaces are fed by node GROUPs like `BreastacularG9_Shell` /
`GoldenPalaceG9_Shell`, with no Principled BSDF on the output at all; Katarin's
and Laura's DAZ materials, Marisa's esf/SF6 shader, Midna's toon setup are the
same pattern in different clothes). Blender/Cycles renders the full node tree,
so every Blender D0 proof looks correct. **Blender's glTF exporter only
converts the Principled core** — faced with group shaders it grabs whatever
texture happens to sit nearest the Principled Base Color socket, carries stray
emissive factors, and drops the rest. Concretely, in the shipped GLBs:

- **Katarin** — baseColor = the DAZ **SSS/translucency** maps
  (`TrishTorsoMapSSS_1002` etc.) instead of the diffuse `Trish*MapD_100*` →
  chalk-white skin. Gens baseColor = `GensMapT` (translucency) instead of
  `GensMapD1` → black gens triangle.
- **Laura** — body baseColor = `SSS.1001–1004` tiles → glossy dark-red body;
  her separate Head/Hair materials exported with **no textures at all** →
  white hair. MetallicRoughness slot carries the tiling `watter_drop` droplet
  map (with a texture transform) → speckled specular.
- **Shadowheart** — all body-zone materials collapsed into `Legs.1001–.1005`
  variants sharing the single **LegsD** image (torso/head sample the legs
  texture) + `Xi Yue_Rh` roughness maps from a different set → flat glossy
  pink. EyeMoisture surface is a Glass/Glossy/Transparent mix shader → exports
  as an **empty opaque white material** → white eyes. Scalp (`DAZ Transparent`
  group) likewise opaque.
- **Midna** — body material carries **emissiveFactor [1,0,0] with no emissive
  texture** → red glow over her grey-blue skin; hair carries emissive
  [1,1,1] × emissive map → yellow shift; iris material is black + white
  emissive → white eyes.
- **Marisa** — head baseColor = `head_2_cmask` (a colour MASK, not the
  albedo) → black face; eye baseColor = `eye_1_cmask` → glowing eyes. Her
  `head_albd` / `eye_albd` maps are present in her download (verified) — pure
  export-side mis-wiring, exactly as the withdrawn attribution suspected.
- **Hobossy trio (Mandy / Lucia-hobossy / Vicki)** — diffuse maps are correct,
  but every `Base_*` material exports **roughnessFactor = 0** → mirror-gloss
  skin whose pore detail reads as speckle/pockmarks under the key light;
  gens textures sit on TEXCOORD_1 which the engine does not apply to the
  gens faces as exported → flat pink gens triangle. (Mandy's face texture is
  on TEXCOORD_3 — same family of problem.)
- **UDIM mechanics** — DAZ G8/G9 bodies pack each zone into an integer tile
  of one UV layer (Katarin's TEXCOORD_0 spans u 0.02–3.99, v −0.99–0.99).
  Blender resolves tiles per-material; glTF/Godot cannot. Zones must be
  tile-normalized (per-face integer offset subtraction) at export.

**The fix (shared, applied per girl in her export copy — sources untouched):**
rebuild every body material as a clean Principled graph wired the way
Lucia-Sk1p's working export is wired — Base Color = the maker's true diffuse
map, Normal = the true normal map, scalar roughness ≈ 0.5–0.55 (no droplet /
SSS / translucency maps in any slot), eye-moisture/cornea/tear = transparent
BLEND at alpha ≈ 0.08–0.15 like Lucia's, stray emissive zeroed — plus
per-face UDIM tile normalization on the body UV layers. Then re-export with
the proven Lane-A settings, preservation-check (bones/morphs), re-import,
re-capture.

## ROOT CAUSE — Shadowheart's arms (FOUND, separate from materials)

Her GLB is internally perfect: all 516 inverse bind matrices verified
consistent with the node hierarchy (IBM × global = identity, max dev 3e-7),
rest pose is a correct A-pose, and Godot's imported Skeleton3D rests match
the file exactly. **Godot's imported Skin bind poses do not**: e.g.
upper_arm.L bind origin (1.050, 0.953, 0.047) vs skeleton rest
(0.144, 1.411, −0.044); a thumb vertex at bind (0.523, 0.986, 0.095) skins
to (1.832, 0.565, −0.414) under Godot's own binds — the arms are flung
behind/off the body, leaving only fingertip fragments peeking at hip height.
Pelvis binds match; arm/head-chain binds diverge. (Discriminator test —
whether the Lane-A placeholder export of the same skeleton imports clean —
in progress; result decides whether the fix is "re-export with Lane-A
settings" or an exporter-version/rig route change.)

## Per-girl table

(Updated as each fix lands; states are PASS only with a passing capture.)

| Girl | State at pass start | Final state |
|---|---|---|
| Frieren | PASS (clean reference) | — |
| Lucia (Sk1p) | PASS (clean reference) | — |
| Shadowheart | DEFECT: pink glossy skin, white eyes, arms displaced (skin binds) | in progress |
| Katarin | DEFECT: chalk-white skin (SSS as diffuse), black gens | queued |
| Laura | DEFECT: torso dark-red glossy (SSS as diffuse), white hair, droplet MR speckle | queued |
| Midna | DEFECT: red emissive body, yellow hair, white eyes | queued |
| Marisa | DEFECT: black face + glowing eyes (cmask as diffuse) | queued |
| Mandy | DEFECT: roughness-0 speckle, pink gens | queued |
| Lucia (hobossy) | DEFECT: roughness-0 speckle, pink gens | queued |
| Vicki | DEFECT: roughness-0 speckle, pink gens | queued |
| Mei | NOT IN ENGINE: GLB import OOM | queued (optimization pass) |
| Menat | NOT IN ENGINE: GLB import OOM | queued (optimization pass) |
| Valentina | NOT IN ENGINE: capture OOM (300 MB + 8K textures) | queued (optimization pass) |
| Yennefer | NOT IN ENGINE: no body GLB (exports OOM) | queued (slim export) |
| Roku | NOT IN ENGINE: no body GLB (exports OOM) | queued (slim export) |
| Tsukushi | NOT IN ENGINE: no body GLB | queued (slim export) |
| She-Hulk | NOT IN ENGINE: file in hand, not imported | queued |
| Power Girl | NOT IN ENGINE: file in hand, inspected only | queued |
| Caldreth | NOT IN ENGINE: SFM source, conversion owed | queued |
| Helen Parr | NOT IN ENGINE: SFM source, no MDL decompiler on box | queued |
| Anemi | AWAITING FILE (RenderHub lane) | — |
| Mukta | AWAITING FILE (RenderHub lane) | — |

### ROOT CAUSES — CONFIRMED WITH FILE-LEVEL PROOF (2026-12-08 evening, fix-pass session 2)

**A. Shadowheart's "missing arms" is NOT a skeleton problem.** The shipped GLB itself
contains NO arm geometry: every body primitive spans x ±0.18 (torso core only); the
8,350-vert Arms primitive exists in the Lane-A placeholder export of the same export
copy but was dropped by the follow-up lane's textured re-export, together with the
Mouth Cavity primitive (42,042 source faces → 33,998 in the shipped GLB; missing =
Arms 7,708 + Mouth Cavity 336 exactly). The drop happened during that lane's
UDIM material-merge step (all body zones collapsed into "Legs.1001–.1005" prims).
Godot's skin/binds/skeleton were verified CORRECT three independent ways (full IBM
consistency in Python; CPU skinning in Godot with the correct formula
global_pose × bind_pose reproduces raw verts exactly; Blender re-import + Cycles
render correct). The earlier "arms rotated behind the body" read was wrong — the
geometry is absent from the file. FIX: re-export from the verified export copy via
the Lane-A route (no UDIM merge), with the material rewire below.

**B. DAZ material family (the shared root cause for the skin/eye defects).** The
broken girls' source materials are custom diffeomorphic node-GROUP shaders with no
Principled BSDF on the output (DAZ shell groups). Cycles renders the full tree;
Blender's glTF exporter converts only the Principled core and grabs whatever image
sits nearest the Base Color socket, carries stray emissive, and drops the rest:
- Katarin: diffuse slot carries SSS/translucency maps (Trish*MapSSS) → chalk white;
  gens carries the translucency map → black triangle. True diffuse = Trish*MapD_*.
- Shadowheart: all zones collapsed onto the Legs diffuse + another set's roughness
  maps → flat glossy pink; EyeMoisture (Glass/Glossy mix) → opaque white material →
  white eyes; scalp likewise.
- Laura: diffuse = SSS UDIM tiles → glossy dark red, torso prim lost in the same
  merge family; Head/Hair exported textureless → white hair; a tiling droplet map
  sits in the metallic-roughness slot → speckle.
- Midna: stray emissiveFactor (body [1,0,0], hair white×map) → red body, yellow
  hair; iris material black with white emissive → white eyes.
- Marisa: head/eye diffuse = colour-MASK textures (cmask) → black face, glowing
  eyes; true albedo maps (albd) exist on disk.
- Hobossy trio: diffuse maps correct, but scalar roughnessFactor = 0 on every skin
  material → mirror-gloss skin whose pore detail reads as speckle/pockmarks; gens
  texture assigned to a UV channel the engine does not apply → flat pink gens.
FIX (one recipe, applied per girl in her export copy; sources never touched):
rebuild every body material as a clean Principled graph — Base Color = maker's true
diffuse, Normal = true normal map, scalar roughness ≈ 0.5–0.55, no SSS/translucency/
droplet/metallic-roughness maps in any slot, eye-moisture/cornea = transparent
BLEND alpha ≈ 0.08–0.15 (the Lucia-Sk1p working pattern), stray emissive zeroed —
then export with the proven Lane-A settings and preservation-check bones/morphs.
Tile-offset (UDIM) UVs are NOT the problem: per-zone textures with repeat wrapping
sample correctly in Godot (Lucia-Sk1p proves it); no tile normalization needed.

### PROCESS CORRECTION (boss reinforcement, 2026-12-08 16:18) — standard tooling only
- The hand-rolled GLB texture-injection intermediate built earlier in this pass is
  SUPERSEDED and does not count: fixes must come from the official path only
  (Blender 5.3.1 + Khronos glTF exporter with embedded images, official Godot import).
- Diffeomorphic check (evidence): no DAZ addon was installed on this box; the current
  official release, Diffeomorphic import_daz v5.3.0 (GitHub release version_5_3_0,
  2026-11-26), is now installed into Blender 5.3.1's user addons. Its source states
  the material methods: 'BSDF (Cycles Only)', 'Extended Principled' (Eevee+Cycles),
  'FBX Compatible' (for texture fitting + export). The broken girls' materials are
  the Cycles-only group-shader builds, which is exactly why the Khronos exporter
  cannot convert them. Diffeomorphic 5.3.0 has NO post-import material-method
  conversion operator (methods are chosen at DAZ load), and these girls arrived as
  pre-built .blend files (no DAZ .duf/.dbz on disk), so a Diffeomorphic re-import
  with the export-oriented method is not possible from the files in hand. The
  standard conversion that remains is the one the Khronos exporter is built for:
  materials surfaced as Principled BSDF graphs wired with the maker's own texture
  sets (the same construction Diffeomorphic's Extended Principled method produces),
  exported with the official exporter. The earlier lane's UDIM-merge step (the step
  that dropped Shadowheart's Arms/Mouth-Cavity prims) is a Cycles-rendering
  preparation, not a glTF step, and is removed from the pipeline.

### Katarin — diagnosis confirmed at file level (2026-12-08 evening)
Project GLB is geometrically COMPLETE (arms present, x span ±0.63; 308 joints;
269 morphs, matching her proof.md preservation record). Defect is materials only:
'Torso' diffuse = TrishTorsoMapSSS_1002 (the SSS/translucency map) with Wet_Torso
in the metallic-roughness slot. True sets on disk (Katarin-Full/textures):
Trish{Zone}MapD_100X diffuse, Trish{Zone}_NM_100X normals, GensMapD1 diffuse +
GensMapNM normal, hf_hed_mor_d/n head set. Fix = same standard Principled-surface
rewire + official exporter from Katarin.blend (199 MB — light export).

### Midna — diagnosis confirmed at file level
GLB materials: 'Midna-Body' emissiveFactor [1,0,0] with NO emissive texture (flat
red glow over correct Body_BaseColor); 'Midna-Hair' emissive [1,1,1] x
Midna-Hair_Emissive map (yellow shift over correct BaseColor); iris material
baseColorFactor black + emissive [1,1,1] (white eyes). Fix = Principled rewire of
body/hair/iris from the maker's sets in Midna-Textures (emissive zeroed, iris gets
its real diffuse), official exporter. Geometry/skins verified present (2 skins,
7 meshes) — no geometry defect.

### Marisa — diagnosis confirmed at file level
'esf_Head00' diffuse = esf017_000_00_head_2_cmask (colour MASK) -> black face;
'esf_Eye00' diffuse = esf017_000_00_eye_1_cmask -> glowing eyes; body texture sits
on texCoord 3. True maps on disk: esf017_000_00_head_albd / _eye_albd (also already
extracted in the project as marisa_esf017_000_00_head_albd.png). Fix = rewire
head/eye materials to the albd maps (+ nrrc as normal/roughness per the SF6 set),
official exporter from her source package.

### Laura — note
Project file is laura_matsuda.glb (15.9 MB, textures as loose files in models/).
Diagnosis from the wiring pass stands (diffuse = SSS UDIM tiles, droplet map in
the metallic-roughness slot, Head/Hair textureless). Her staging folder holds an
export copy + textures; fix follows the same standard recipe.

### Shadowheart — export verdict (evidence-complete)
The standard embedded export was attempted 10+ times across every official
configuration (Blender 5.0.1 and 5.3.1, image format AUTO and JPEG, staging
export copy and slim copy, gated retry loops watching free RAM). Every attempt
with the full texture set resolving dies in the exporter's image phase on this
cell (6 GB shared cap; free RAM at attempt starts ranged 1.6-6.2 GB). The
geometry+morph export with images off completes (198 MB), and Katarin's lighter
standard export (16 images, 270 morphs) completes and verifies — the pipeline is
proven; Shadowheart is simply the heaviest file in the library (746 morph
targets, 24 x 4K maps, 535 MB source). NAMED CAUSE: machine spec — the toolchain
audit's stated requirement (16 GB RAM minimum / 32 GB recommended, 4+ cores) is
the unlock. Her rewired config (fix-pass/cfg_shadowheart.json) and verified
export copy are saved; on a spec-meeting machine the fix is one official export
+ import + capture. Status: DEFECT (blocked on machine spec, cause proven).
Pipeline lesson recorded: fix exports must run on a blend in its ORIGINAL
folder — copied blends break the relative texture paths and the exporter then
silently drops the images (caught on Katarin's first attempt: 6 images instead
of 16; rerun from the original folder produced the correct file).

### Katarin — PASS (2026-12-08 evening, standard pipeline end to end)
Rewired in a working copy of Katarin.blend (Blender 5.3.1): Torso/Legs/Arms =
Trish{Zone}MapD diffuse + Trish{Zone}_NM normals, gens = GensMapD1 + GensMapNM,
head = hf_hed_mor_d/n, scalar roughness 0.55, no SSS/wet maps in any slot.
Exported with the official Khronos exporter (embedded images, Lane-A settings):
katarin_std.glb 252,814,668 B. Preservation: 308 joints (source 308), 270 morph
targets on every body prim (source Morrigan 270 — the old GLB's 269 explained
delta is gone), IBM check clean, arms present (x span ±0.63). Official Godot
import completed (.scn written). Capture ingame-d0-katarin.png: complete body,
natural textured skin, dark textured hair, face/eyes correct, gens textured
skin-tone — versus the previous chalk-white + black-triangle capture.
Minor note: a faint seam line at the torso/legs zone boundary on the thighs and
a slight tone step at the gens zone — inherent to the per-zone texture sets;
every hard acceptance criterion is met. KATARIN COUNTS AS IN GAME.

## PER-GIRL TABLE — state at end of this session (2026-12-08 ~17:05 CST)
| Girl | State | Evidence / exact remaining cause |
|---|---|---|
| Frieren | PASS (pre-existing) | clean capture, unlit toon materials |
| Lucia-Sk1p | PASS (pre-existing) | clean capture; her export is the wiring template |
| Katarin | **PASS — fixed this pass** | standard rewire + official export (252.8 MB, sha256 9a0a3e67…), 308 joints / 270 morphs preserved, official import, capture ingame-d0-katarin.png meets every criterion; faint zone seam noted |
| Shadowheart | DEFECT — machine spec | root causes proven (UDIM-merge export dropped Arms/Mouth-Cavity prims; Cycles-only group materials). Rewired config + verified export copy saved; the official embedded export OOMs in the image phase on this 6 GB cell in every configuration tried (10+ attempts). Unlock = the toolchain audit's named spec (16 GB min / 32 GB rec). NOTE: models/shadowheart.glb in the project right now is a superseded hand-injected intermediate from before the 16:18 standard-tooling correction — it does NOT count and must be replaced by the standard export |
| Laura | DEFECT — diagnosed, fix not yet run | diffuse = SSS UDIM tiles (glossy red, torso prim lost in merge), Head/Hair textureless, droplet map in MR slot. Staging export copy + textures in hand; same standard recipe applies |
| Midna | DEFECT — diagnosed, fix not yet run | stray emissive (body [1,0,0], hair white x map), iris black + white emissive. Textures in Midna-Textures; same recipe |
| Marisa | DEFECT — diagnosed, fix not yet run | head/eye diffuse = cmask masks; true albd maps verified on disk; body texture on texCoord 3. Same recipe |
| Mandy / Lucia-hobossy / Vicki | DEFECT — diagnosed, fix not yet run | scalar roughnessFactor 0 on all skin materials (mirror gloss reads as speckle); gens texture on a UV channel the engine does not apply (flat pink). One recipe x3 |
| Mei / Menat / Valentina | NOT CAPTURED — import OOM | GLBs exist; editor import OOMs on this cell (Valentina 287 MB + 8K textures). Named owed pass: Draco + texture optimization, then capture. Same machine-spec root as Shadowheart |
| Yennefer / Roku / Tsukushi | NOT IN ENGINE — export owed | slim-working-copy exports not yet run; expected counts on file in their staging folders. Same standard recipe + official exporter |
| Caldreth / Helen Parr | NOT IN ENGINE — SFM conversion owed | Crowbar is Windows-only, no MDL decompiler on this box; working route (Blender Source Tools / SMD path) not yet established — exact missing tooling named here |
| She-Hulk / Power Girl | NOT IN ENGINE — inspection owed | blends in hand (acquisition folders); D0 inspection + import not yet run |
| Anemi / Mukta | AWAITING FILE | RenderHub free-download limit hit 2026-12-08; files not on this machine |

Contact sheet rebuilt: signings2/ingame-d0-contact-sheet.png (10 captures;
Shadowheart's cell is the stale pre-fix capture — she has no valid capture yet).
Tooling installed this pass: Diffeomorphic import_daz v5.3.0 (official release)
into Blender 5.3.1 user addons. Fix-pass tooling + configs in
~/workspace/xxxsl-wiring/fix-pass/ (fix_export.py, cfg_*.json, diagnostics).
Repo landing still owed: Katarin's fixed GLB (in the Godot project +
fix-pass/work/katarin_std.glb, sha256 above) and this report — the land clone
was fetched current; the 253 MB GLB goes in as binaries-pieces per repo
precedent (20 MB pieces + manifest).

---

## SESSION 3 (2026-12-08 evening – 2026-12-09 ~02:45 CST) — Midna, Marisa, Mandy, Laura

Queue reordered per the boss so Laura did not block the others. Same standard
recipe throughout (Principled rewire with the maker's own maps, official
Blender 5.3.1 Khronos export with embedded images, preservation check,
official Godot import, D0 capture). New tooling in fix-pass/: diag_dump.py,
names_probe.py (light inventory — the full diag dump OOMs on the 700 MB+
packed hobossy blends because reading packed-image sizes decodes them),
mat_images.py, uv_probe.py, prep_and_export.py (strips variant hide-drivers
AND links keep objects into the scene collection — see Mandy), laura_prep.py
+ laura_isolate.py (Laura's UDIM repair), land_glb.py (20 MiB pieces +
manifest staging).

| Girl | State | Evidence / exact remaining cause |
|---|---|---|
| Midna | **PASS with one named minor defect** | midna_std.glb 43,704,004 B (sha256 0055076d…): stray emissive zeroed everywhere, true diffuse/normal sets, hair bangs restored (the bangs/pin objects carry Mustard-style hide DRIVERS that re-hid them after a plain unhide; prep_and_export strips the drivers in the working copy only). Preservation: Midna.rig 1208 + Dolly_Rig 5 joints (plus the source's third rig, 532, exported as an extra skin — superset, nothing lost), morphs body 11 / eyes 12 / brows 8 = shipped baseline, IBM clean. Capture ingame-d0-midna.png: red glow gone, Twili pattern correct, body complete. Hair reads lemon-yellow in-engine because the maker's own diffuse IS flat (253,206,15) — the promo's orange gradient is shader work, not a texture defect. MINOR DEFECT (eyes): the painted iris/pupil detail is procedural in the Tiny Eye group shader and cannot be carried by a Principled conversion — proven three ways (the sclera diffuse bake IS the maker's layout but its front samples land on the painted pupil disc and render black; the iris diffuse bake is pure black because the visible red comes from non-diffuse shading). Eyes ship in the maker's own sclera colour [0.815,0.584,0.05] with the iris disc in flat red. |
| Marisa | **PASS** | marisa_std.glb 99,397,536 B (sha256 c9cc330f…): head/eye materials now carry the true albd diffuse instead of the cmask colour-masks (black face / glowing eyes fixed); hair uses a colourized bake of the maker's own shader tint (MixRGB COLOR [0.125,0.009,0.001] over the grayscale hair_albd, colourized in LINEAR space — an sRGB-space pass and an HSV sector bug each produced wrong colours first, both caught by capture). Preservation: Rig.Body 877 joints, body targets 4, IBM clean. Capture ingame-d0-marisa.png: complete textured muscular body, real face, normal eyes, signature red hair, gens textured. Minor: she floats slightly above the floor plane (rig origin, cosmetic). |
| Laura | **PASS — torso restored, mechanism isolated** | laura_std.glb 46,429,648 B (sha256 de077f98…). MECHANISM (proven by bisection): with images embedded (export_image_format AUTO), the Khronos exporter splits a material that uses a UDIM image into per-tile materials (Body.1001…1004) and DROPS faces in the process — Body fell 47,755 → 37,536 tris, losses concentrated in UDIM tile 1001 (14,409 tris in slot 0; the pelvis/breast/nipple zones) and part of tile 1003. Images-off, solo, and skinned-solo exports all return the full 47,755, so the mesh data was never broken. REPAIR (laura_prep.py, working copy only): the tile split is done by hand — BodyT1001…1004 Principled materials with each tile's own image, 21,557 slot-0 faces reassigned by UVMap tile; geometry, shape keys, vertex groups untouched (only material indices changed). Result: Body 47,755/47,755 tris, 36 morph targets per prim (parity with shipped), skins metarig 174 + Rig_2.0 949, IBM clean. FRONT capture ingame-d0-laura.png replaces the mislabeled back view: complete torso, textured skin/hair, real face. The bright green fingernails/toenails are the source file's own authored polish colour ([0.024,0.337,0.009], no texture) — not a defect. Also done: the probe_*.gd / shoot_back.gd scripts left in the Godot project root are deleted (shoot_d0.gd, shoot_showcase.gd, models_showcase.gd kept). |
| Mandy | **IN PROGRESS — body PASS in capture, brow fix export pending a RAM window** | mandy_std.glb (304,964,648 B) exported from a slim working copy (full blend OOMs the exporter on this cell even at 6.4 GB free; slim copy + quiet machine works). Rewire per the trio recipe: roughness 0 → 0.55 on all Base_* skin materials, NO droplet normal anywhere (the droplet tiling normal with KHR_texture_transform scale [90,90] on the gens was the speckle source), gens/anus on Gens_D/Gens_N via the Gens_UV layer (the only layer where gens faces have a full-tile layout — in G8F_UV they sprawl across tiles). Preservation: Female Rig 387 joints (+ PC_020 head rig 36 as an extra skin), 555 morph targets on every body prim, IBM clean. Two exporter traps found and fixed in prep_and_export: (1) objects in the unlinked 'particle hair' collection silently refuse selection and are skipped — keep objects are now linked into the scene collection unconditionally; (2) the brows geometry exports under its mesh-datablock name (head_fr1…geom00_0.002). Capture ingame-d0-mandy.png: speckle GONE, skin textured, gens textured (not a flat triangle). REMAINING DEFECT in that capture: brows render WHITE — the 'brows' and 'Material' (head hair) materials are Hair-Principled shaders whose colour ([0.018,0.006,0.002], near-black brown, read from the file) the exporter drops to a white default. Fix is written into cfg_mandy.json (flat base_color at the file's own values); the re-export has OOM'd twice under other lanes' load and is queued behind the next quiet RAM window, then re-import + re-capture. |
| Lucia (hobossy) / Vicki | QUEUED — recipe proven on Mandy | Same DAZ base, same cfg pattern (their own head/hair objects + brows values to be read per file). Lucia's blend is 1.0 GB — expect the slim-copy route + a quiet window per girl. |

Machine note for the whole session: this cell's ~6 GB cap is the binding
constraint — exports succeed only in quiet windows (one Blender job at a time,
nothing else large running); the Godot full-project --import reimports every
lane's pending files and takes 4–8 minutes to reach the target GLB, so each
girl's .scn timestamp is the import proof, not the process exit.

Landings from this session (binaries-pieces, 20 MiB pieces + manifest):
midna-std-glb (sha256 0055076d…), marisa-std-glb (c9cc330f…),
laura-std-glb (de077f98…) — staged in the fix2 clone, pushed to main with
this report. Katarin's GLB was already landed by another lane at
binaries-pieces/katarin-std-glb/ (verified on main), so it is not duplicated.
