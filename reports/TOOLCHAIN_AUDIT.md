# TOOLCHAIN AUDIT — D0 renders of Master Raven (AD-8 port), Gerudo pack, Lilith (Vana3D)

Date: 2026-12-08. Trigger: boss's charge that the first D0 render pass showed
invisible/missing/miscolored/broken pieces and that broken tools must be behind it.
Method: current Blender installed and used for everything; every source file
re-inventoried natively and compared field-by-field against the first pass;
disputed anatomy settled at mesh level; download hashes re-verified.

## Toolchain now in use

- **Blender 5.3.1 LTS** (current release), installed at
  `~/workspace/tools/blender-5.3.1-linux-x64/` from the official mirror
  (dotsrc). All re-inventories and re-renders below ran in 5.3.1.
- Previous readers on this box: Blender 5.0.1 and 4.2.9.
- Cycles CPU for renders (Workbench/EEVEE cannot run headless here: libEGL is
  absent on this VM — a real environment gap, see "Machine spec" below).

## Download integrity — the downloader is CLEARED

Re-hashed six downloaded files from this week against their recorded/published
hashes. **All six match exactly:**

| File | Result |
|---|---|
| Female Draenei v7 .blend | sha256 `122ef0f8…cded` = SmutBase listing hash ✓ (both copies on disk) |
| Master Raven Shinteo zip | `041871e6…fe84` = recorded landing hash ✓ |
| Urbosa Shinteo zip | `c5b0d278…d335` = recorded landing hash ✓ |
| Shadowheart_model.blend | `0e1a0645…fc2bc` = recorded hash ✓ |
| Gerudo_pack_JTFrLZu.blend | `262de9b9…521b2b7` = D0_CHECKS recorded hash ✓ |
| Master Raven AD-8 zip | `266f8f9e…` prefix = D0_CHECKS recorded hash ✓ |

No download was corrupted, truncated, or swapped. Whatever is wrong in the
renders was already inside the files as published, or was introduced by the
render method — never by the download.

## Per-girl attribution

### 1. Master Raven (AD-8 Tekken 7 port) — "floating head, no body"

- **Inventory delta, first pass vs 5.3.1 native: ZERO.** 195 objects; ARP rig
  595 bones; game armature 260 bones; hair armatures 11/8/6; Body collection =
  Head (1,399 v) + Eyes/Eyebrows/Eyelashes/Eyeshadow/Inner Mouth/Lip/Teeth
  only; collision proxy 3,959 v; four outfit sets (Main 9, Suit 3, Futuristic 2,
  Bikini 6) with skin carried on the outfit meshes' skin material slots.
- **Verdict: SOURCE FILE.** The file contains no body mesh at all — there is
  nothing under the outfits but the collision proxy. The first render's
  "floating head" is the file's true content. Verdict of the first pass stands.
- Re-render (5.3.1, rig evaluated, textures in place):
  [d0v2-master-raven.png](sandbox://workspace/xxxsl-review/signings2/d0v2-master-raven.png)
  — same floating head + Brown Dreads.
- Two pipeline traps found and fixed in the re-render (neither changes the
  verdict): (a) the file's scene carries VSE strips and a world whose
  `Background` node is **disconnected** (a second, connected `Background.001`
  holds the file's own dark setup) — a naive render comes out pure black;
  (b) the dread material's texture paths were baked relative to a different
  folder layout (`//mr/…`) and needed re-pointing. The dread strands still
  shade flat gray: the port's UE-style hair node group does not resolve its
  diffuse in Blender the way the face material does. The face texture resolves
  perfectly, which proves the texture pipeline itself works.

### 2. Gerudo pack (deadvnytri, CC0) — "body is patches only"

- **Reader delta: ZERO.** The file is Blender 5.3-native (file_version 5.3.31,
  zstd-compressed). Blender 5.0.1 and 5.3.1 read it **identically**: 426
  objects, 635,318 total verts, 58 materials, same names/verts/materials/keys
  in every field compared. The version gap the first pass worried about lost
  nothing — this is proven, not assumed.
- Skin_Body meshes per girl: 9,543 / 9,163 / 12,771 / 14,374 / 14,223 verts —
  matching the first file-level check's counts exactly. Zero shape keys, single
  `Mt_Skin` material slot per body, armatures 179–224 bones + rig copies
  688–733 — all as first recorded.
- **Connectivity analysis (the decisive test):** gerudo 1's Skin_Body has
  9,543 verts but only **3,428 polygons / 5,542 edges** — a continuous body of
  that vert count would carry ~9k polys / ~28k edges. Welded at any tolerance
  (1e-4 → 1e-2) it stays in **230–1,974 disconnected islands**, the largest
  194 verts: two upper-arm sections, an abdomen/pelvis section, feet, finger
  fragments. Gerudo 3 has one 2,190-vert upper-body island plus the same patch
  pattern. Raw and evaluated vert counts are identical (9,543 = 9,543), so the
  rig evaluation neither adds nor removes geometry.
- **Verdict: SOURCE FILE.** The "Skin_Body" mesh as published is a set of
  exposed-skin patches, not a continuous body. The first *render* pass's visual
  finding was correct; the earlier *file-level* D0 entry ("complete Skin_Body,
  hiding clothing leaves a complete body") was the wrong claim — it read
  object names and vert counts, never connectivity. **That ledger entry is
  corrected by this audit:** as extracted, the Gerudo girls have no complete
  body to build on. (Their bikini-standard playability is unaffected.)
- Re-render (5.3.1, rig evaluated, packed textures):
  [d0v2-gerudo.png](sandbox://workspace/xxxsl-review/signings2/d0v2-gerudo.png)
  — the same patches, correctly textured and colored.
- Texture note: 46 of 49 images are packed in the file. Exactly two are missing
  from the maker's package, referenced from the maker's own Desktop and never
  included: `Mt_Hair_Npc_Gerudo_GEN_011_Nrm.png` (gerudo 1's hair normal map)
  and `Hylia_Skin_A_Slt.png` (an unused LUT slot, 0×0 even in the maker's
  setup). **SOURCE package gap**, small: hair shading only.
- Housekeeping note: during this audit another lane moved the acquisition copy
  of the Gerudo file; the audit worked from the browser-downloads original,
  hash-verified identical (above).

### 3. Lilith (Vana3D) — anatomy dispute: SETTLED AT GEOMETRY LEVEL

The boss disputed the "no anatomy" verdict. He is right about the geometry;
the full picture has three layers:

- **Geometry: PRESENT — the first verdict was wrong.** `Lilith_Body_Fem`
  (24,339 verts — identical count in 5.0.1 and 5.3.1, zero reader delta)
  carries a complete set of genital vertex groups with heavy real assignments,
  all inside one tight pelvis volume (x ±0.04, z 2.08–2.34 on a 4.46-unit
  figure): **Vagina 947 verts, Clitoris 368, Labia Majora 96+56 (L) / 89+53
  (R), Small Labia 270/132/108/92 (L) and 229/127/93/77 (R)** — ≈2,700 verts
  of modeled genital geometry. Control test: on `Lilith_Body_Futa` the same
  groups are empty (0–4 verts), so the Fem assignments are real modeling, not
  template leftovers. **The record is corrected: Lilith's Fem body HAS modeled
  genital anatomy.**
- **But no genital material slot** (pelvis polys render under the Torso/Legs
  skin materials — no dedicated genital texture) and **no genital shape keys**
  (22 keys on the mesh: FACS, breast JCMs, Thin_Shape/Top_Squish_THICC only —
  no open/close morphs). The file also carries **193 invalid drivers**:
  leftover DAZ-import driver definitions referencing the maker's full morph
  property list (`LabiaMajora_Pinch…(fin)`, `Hood_Reduce…(fin)`,
  `Clitoris Inflate(fin)`, …) whose target properties **do not exist in the
  file** — the morph control layer was never included, only its driver
  references. Zero functional genital drivers or custom properties exist.
- **Why both renders looked smooth:** the modeled geometry sits in its closed
  rest state, flush, skinned with the body material and no genital texture;
  at full-body distance it reads as a smooth pelvis. The first pass checked
  material slots + shape keys + separate objects — all genuinely absent — and
  never inspected vertex groups or pelvis geometry. That method gap, not a
  tool failure, produced the wrong verdict.
- **Corrected verdict:** anatomy geometry YES; anatomy materials/morphs NO.
  She is bare-complete at geometry level; a gens *detail* build (texture +
  morphs) is a quality upgrade, not a from-zero graft.
- **Re-render status: NOT PRODUCED on this VM — stated plainly, not
  substituted.** Three attempts in 5.3.1 (full file, slim copy, lazy texture
  loading) were OOM-killed during file load/depsgraph evaluation: the file's
  193 invalid drivers + 28 driver dependency cycles + 697-bone rig evaluate
  while other lanes hold ~5 GB of this VM's 6 GB shared memory cap. The
  first pass only got its Lilith render out by stripping the rig and
  downscaling textures to 1024px — the silent downgrade this audit exists to
  stop. The v2 render needs the spec below; the geometry verdict does not
  depend on it.

## What WAS pipeline (fixed in this audit)

1. **Old reader for a 5.3-native file** — Blender 5.3.1 installed and now the
  standard reader. (Proven harmless for Gerudo — zero delta — but the gap is
  closed.)
2. **First-pass render method**: bind-pose geometry with rig evaluation
  stripped (Lilith/Gerudo), 1024px downscaled textures (Lilith), textures
  recovered ad hoc from a repo zip. The v2 renders use rig-evaluated geometry
  and full-resolution packed/source textures throughout.
3. **Scene-hijack traps in source files** (VSE strips, disconnected world
  nodes, stale relative texture paths, parent-collection hiding): the audit
  render script now clears VSE strips, builds a fresh world, re-points
  textures by basename, and hides at object level only. These traps — not
  broken exporters — are what produced black/miscolored frames during the
  re-render until fixed.
4. **Anatomy-check method gap**: file-level checks must include vertex-group
  assignments and pelvis geometry density, not only material slots, shape
  keys, and object names. Lilith is the proof of why.

## Machine spec — so files stop choking the pipeline (boss's standing order)

Current VM: **8 GB RAM total with a 6 GB shared cap, 1.5 shared CPU cores,
no GPU, no libEGL** (EEVEE/Workbench cannot run headless at all). Other lanes
(Godot, other Blender jobs) routinely hold ~5 GB of the cap, which is what
OOM-killed the Lilith load three times.

**Required render/processing spec for this library's file class** (100 MB+
blends, 4K UDIM texture sets, 700-bone driven rigs):

- **RAM: 16 GB minimum, 32 GB recommended**, dedicated to the render job
  (peak observed need: Lilith-class load+eval+full-res Cycles exceeds the
  6 GB shared cap before sampling even starts).
- **CPU: 4+ dedicated cores** (Cycles CPU at 1000×1500 took ~10 min per frame
  at 1.5 shared cores; 4 cores brings that to ~2–3 min).
- **GPU optional** (any CUDA/OptiX card removes the CPU bottleneck entirely);
  if GPU rendering is used, the box also needs working EGL/GL so EEVEE and
  Workbench preview renders become available headless.
- Until that spec exists: one heavy Blender job at a time on this VM, slim
  working copies (subject girl only — geometry-identical for the subject),
  and no texture downscaling ever — a render that can't run at full res gets
  reported as blocked-on-spec, as Lilith's is here.

## Bottom line

- Downloader: **cleared** (6/6 hashes match).
- Exporter/reader: **cleared** (zero inventory delta, 5.0.1 vs 5.3.1, all files).
- Master Raven head-only: **source file**.
- Gerudo patches: **source file** (fragmented skin-patch mesh as published);
  the "complete body" ledger line was the error and is corrected.
- Lilith: **the boss is right — the anatomy geometry is in the file**
  (≈2,700 verts, vertex-group proven). What's missing is the material/morph
  layer. First verdict corrected.
- Real pipeline faults found and fixed: outdated reader (now 5.3.1), bind-pose
  + downscaled-texture render shortcuts (banned by this audit's method), and
  an anatomy-check method that skipped vertex groups.
- One deliverable outstanding for a named reason: the Lilith v2 full-res posed
  render needs a ≥16 GB render box (spec above); it was not faked at lower
  quality.
