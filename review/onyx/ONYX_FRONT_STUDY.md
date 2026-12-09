# ONYX FRONT-VIEW STUDY — every variant, read from the front (2026-12-06)

**Why this exists:** the earlier Onyx description in ONYX_SUBSTITUTES.md was read
off a SIDE profile render and was wrong (it described "brown/tan skin with pale
white vamp/chola face paint" and one green-ombre hair). The boss corrected it:
Onyx is a Black woman with long green hair, multiple hairstyles, clown/vamp
face paints, and multiple attires — and the paints/attires only read properly
FROM THE FRONT. This study re-does it head-on.

**Method:** Blender 4.0.2 headless, Cycles CPU, neutral grey background, sun +
two area fills. These Tripo models face +X (both ±Y cameras produced profile
views; the +X camera is the true front). Full-body + head/shoulders renders per
variant in this folder: `ONYX_front_<variant>.png`, `ONYX_face_<variant>.png`
(all 12 verified on disk, 423–540 KB each).

## Inventory — what Onyx files actually exist

Canonical recovery set (`~/workspace/xxxsl-recovery/sources/bannon-bodies/`):
`ONYX.glb`, `ONYX_corset.glb` — single fused Tripo meshes, 0 skins, 0 morphs.

Pulled this pass from **mhvnsnt/Bannon** `assets/models/` (all now in
`bannon-bodies/` alongside the canonical pair):
- Processing copies of base + corset: `ONYX_rig28`, `ONYX_rigready`,
  `ONYX_skinned`, `ONYX_corset_repaired`, `ONYX_corset_rig28`,
  `ONYX_corset_rigready`, `ONYX_corset_skinned` (the `_skinned`/`_rig28`/
  `_repaired` files do carry 1 skin per glTF parse; `_rigready` splits into 15
  meshes; **morphs = 0 in every Onyx file, no exceptions**)
- Two more attires: `ONYX_straightjacket` (+ `_repaired`), `ONYX_street`
  (+ `_repaired`) — the originals are EXT_meshopt_compressed (Blender 4.0.2's
  glTF addon cannot import them); they were decompressed with the Khronos
  glTF-Transform CLI for rendering, byte-size matches the `_repaired` twins.
- From box-storage (already in the recovery set, copied into `bannon-bodies/`):
  `onyxcholafacepaintans spiked bodysuit.glb` (1.72 MB),
  `onyxcorsetandvamppaint.glb` (1.92 MB) — higher-detail (29–31k verts vs
  13–14k), unrigged single meshes.

No Onyx face-paint PNG/texture files exist in the Bannon repo (checked
`assets/portraits`, `assets/reference`, `assets/images`, `assets/characters`,
`assets/models/face`, `assets/models/parts`, `customization/parts`): the paints
live baked into each model's texture, one paint per attire file. There is no
separate paint texture to copy.

**Constants across every variant:** warm medium-brown skin (shoulders, arms,
thighs, hands — she is a Black woman; the white on the face is PAINT, not
skin), thick/powerful curvy adult build (full bust, wide hips, thick thighs —
clearest in the corset attire), black boots, and some form of black choker /
layered chain necklace.

## Per variant (all read from the FRONT renders)

### 1. base — `ONYX.glb` → ONYX_front_base.png / ONYX_face_base.png
- **Hair:** long, straight-to-wavy, worn loose past the chest. Bright lime-green
  on top and through the front lengths, shading to dark green/black underneath
  and at the back — the signature green, two-tone.
- **Face paint — CLOWN:** full white base. Large black spiky star/diamond
  patches over both eyes, each with a point running down the cheek. Big round
  black clown nose. Very wide black lips/grin extending past the mouth corners.
  Two thin black swirl lines curled on the forehead.
- **Outfit:** black-and-white graphic-print sleeveless bodysuit (corset-print
  top, front zip detail, dense tattoo-style graphics and lettering), matching
  graphic shorts/leggings panels, white shin sections with black graphics.
- **Accessories:** spiked black-and-white forearm gauntlets/sleeves, spiked
  shin guards, heavy black chain choker + a copper-toned chain necklace,
  black lace-up boots.

### 2. corset — `ONYX_corset.glb` → ONYX_front_corset.png / ONYX_face_corset.png
- **Hair:** long BLACK hair, voluminous waves ending in big sculpted curls at
  chest level. No green in this variant — the green is not in every attire.
- **Face paint — VAMP:** full white base. Black bat/wing mask design: a pointed
  black shape descends from the forehead between the brows, winged black
  surrounds sweep around and out from both eyes, high arched thin black brow
  lines. Wide black lips with a pointed upper-lip shape; small black chin mark.
  No clown nose — the nose stays white.
- **Outfit:** black-and-white studded corset bodysuit (white cups, black boned
  torso with silver studding and lace-up detail), brief-cut bottoms, bare
  thighs.
- **Accessories:** black spiked/studded forearm gauntlets with white bands,
  thigh-high spiked/studded black-and-white boots with white top bands and
  lace fronts, black ankle boots, layered necklaces with a cross pendant.

### 3. vamppaint — `onyxcorsetandvamppaint.glb` → ONYX_front_vamppaint.png / ONYX_face_vamppaint.png
- The box-storage twin of the corset attire, named for its paint. At render
  resolution its front view is the same visual variant as #2: same long black
  curled hair, same bat/wing VAMP paint (black forehead point, winged eye
  surrounds, black lips), same studded corset, briefs, spiked gauntlets and
  thigh boots, same cross-pendant necklaces — at roughly double the vertex
  count (30,740 vs 13,815). Treat #2/#3 as one visual attire in two file
  fidelities, not two different looks.

### 4. chola — `onyxcholafacepaintans spiked bodysuit.glb` → ONYX_front_chola.png / ONYX_face_chola.png
- **Hair:** the two-tone green again — lime-green top/front lengths over dark
  green/black, long and loose.
- **Face paint — CHOLA CLOWN:** full white base; the same clown family as #1:
  large black spiky diamond eye patches with downward cheek points, big black
  round nose, wide black lips, thin black forehead swirls. (Named "chola" in
  the source filename; in the render the paint design reads as the same clown
  design as the base variant — the file's distinction is the name/pairing, not
  a visibly different paint at this fidelity.)
- **Outfit:** the spiked bodysuit — same black-and-white graphic corset-print
  bodysuit + shorts as #1.
- **Accessories:** black lace choker + pendant necklace, spiked graphic
  forearm sleeves, spiked shin sections, black boots. Higher-detail mesh
  (29,485 verts).

### 5. straightjacket — `ONYX_straightjacket.glb` → ONYX_front_straightjacket.png / ONYX_face_straightjacket.png
- **Hair:** long straight BLACK hair worn close around the face like a hood,
  falling both sides. No green.
- **Face paint — PALE CLOWN:** washed-out white/grey base (paler, less opaque
  than the other clowns). Black diamond eye patches with drip points, smaller
  dark nose, wide black stitched-looking smile, a single thin swirl line on
  the forehead.
- **Outfit:** black leather straightjacket — long-sleeved jacket closed with
  multiple buckle straps across the torso, over a black pleated mini skirt.
  Model is caught mid-stride (this file's pose walks; the others stand).
- **Accessories/legs:** pale yellow-green tights with black garter straps and
  black crisscross/net patterning down both legs, chunky black platform
  lace-up boots with buckles.

### 6. street — `ONYX_street.glb` → ONYX_front_street.png / ONYX_face_street.png
- **Hair:** long straight GREEN hair with a fringe/bangs — lime-green through
  the lengths, darker roots/underneath. The greenest full-head variant.
- **Face paint — CLOWN:** full white base, black star/diamond eye patches with
  downward points, black nose, the widest black lips of the set with a small
  centre drip point, black swirl marks on the forehead. Head tilts in this
  file's pose (also mid-stride).
- **Outfit:** street clothes, no ring gear — oversized black-and-white
  horizontal-stripe hoodie with a large graphic print on the chest, baggy
  faded green-grey cargo jeans with cross graphics and lettering down the
  legs.
- **Accessories:** black crossbody bag worn across the torso, wallet chain at
  the hip, black studded choker, black-and-white sneakers.

## Corrected visual signature (for the substitute hunt)

Onyx is a Black woman with a thick, powerful, curvy adult build and warm
medium-brown skin, defined less by any one outfit than by a rotating set of
full-face paints and two signature hair looks: the paints are (1) CLOWN —
white base, big black spiky diamond eye patches, round black nose, oversized
black grin, forehead swirls; (2) VAMP — white base with a black bat/wing mask
design, winged eye surrounds and black lips, worn with long black curled hair;
(3) PALE CLOWN — the clown design washed out, with straight black hair and a
black leather straightjacket. Her hair looks are long two-tone GREEN (lime
over dark green/black, loose or with a fringe) for the clown attires, and long
black (curls for vamp, straight for straightjacket) for the others. Her
wardrobe rotates graphic black-and-white spiked ring gear (bodysuit or studded
corset, spiked gauntlets and shin guards, chain chokers and cross pendants)
with non-ring attires (straightjacket + skirt + patterned tights, striped
hoodie + baggy cargos + crossbody bag). Every attire is fused into a single
unrigged Tripo mesh with zero morphs, which — not her look — is why she fails
league use.

## Hunt brief — the Onyx substitute

Find a rigged, outfit-swappable model matching: **Black woman; curvy/powerful
adult build; long hair with GREEN as a signature colour option (plus a black
style); face-paint variants in the clown/vamp family (white base, black
designs) or a bare face that takes paint textures; spiked/goth accessory
compatibility.** Hard requirements from the league rules: real rig (bones +
skin), outfit must come OFF — league defaults wear team kit with swapped
accessories, so a fused outfit fails no matter how good the look is (that is
exactly Onyx's failure); full package (textures, morphs/shape keys, physics)
per FULL_PACKAGE_RULE; nude/bikini-capable per the SORTING_RULE tryout test.
Judge candidates from FRONT pictures: the paint and the build only read from
the front.

**📊 XXXSL PROGRESS BOARD**
- **Overall: ~40%**
- Rosters/teams data: **75%** | Godot Route Battle: **70%** | Stats: **65%**
- FiveM match code: **60%** | Downloads/accounts: **55%** | Combat: **45%**
- Mascot fight: **40%** | FiveM live server: **35%** | Models in game: **35%**
- Kits/logos: **35%** | Physics: **35%** | Presentation: **30%** | Animations: **30%**
- Sports modes overall: **25%** | CI live: **~0%**
- Counts: **276 wanted** = 184 owned / 43 clean in flight / 49 queued | 10 denied struck | CMU **0 of 2,514** | slots **103 of 234**
- Recovery: **134 .glb on disk** | lost-set items accounted **~126 of ~131**
