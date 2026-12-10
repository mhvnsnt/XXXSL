# G8F QUEUE BUILD — 2026-12-10 (Genesis 8 build pass, queue girls)

Eirie went first (reports/EIRIE_BUILD_2026-12-10.md). This record covers the
rest of the queue, built with the same chain by the generic builder
`build_girl.py` (durable copy in this lane's workspace; chain: Diffeomorphic
5.3 import of "Genesis 8 Basic Female.duf" with MORPHED fitting → shape keys
built directly from each pack's .dsf delta tables using Diffeomorphic's own
buildMorph conversion (DAZ cm (x,y,z) → Blender (x, −z, y) × 0.01) →
Principled material rebuild → morphs baked at 1.0 with in-script verification
→ Cycles D0 render → Khronos GLB → Godot D0 capture via shoot_d0.gd).

## Results (all seven: render + in-game capture clean, err=0)

| Girl | GLB bytes | SHA-256 (first 12) | Pieces | Bake mean / max (m) | Height in game |
|---|---|---|---|---|---|
| Arzu | 22,810,628 | 2510b1aa9ea6 | 2 | 0.0109 / 0.0869 | 1.79 |
| Nanami | 30,952,504 | 17877185d601 | 2 | 0.0105 / 0.0482 | 1.79 |
| Anemi | 11,182,092 | 584283b6e5d7 | 1 | 0.0131 / 0.0980 | 1.79 |
| Meena | 46,987,664 | c3ceb02b8395 | 3 | 0.0234 / 0.0614 | 1.82 |
| Mukta | 47,954,652 | 8dd941e4cf8d | 3 | 0.0022 / 0.0162 | 1.79 |
| Gymbo Fantasy FBB (dial) | 10,257,484 | 957e0109c6a3 | 1 | 0.0947 / 0.2173 | 1.89 |
| Gymbo Female Bodybuilder (dial) | 10,257,488 | e44a49a18fb7 | 1 | 0.0334 / 0.1062 | 1.77 |

Every bake's measured mean matched the exact expected mean computed from the
same .dsf delta tables (asserted in-script; a mismatch aborts the build).
All GLBs: 16,556 verts, 188-bone rig, 167 vertex groups preserved.
Captures: review/signings2/d0-<slug>.png (Cycles) and
review/signings2/ingame-d0-<slug>.png (Godot) for each girl.
GLBs: binaries-pieces/binaries-pieces/<slug>-glb/ (pieces + manifest.json).

## The skin trap found and fixed in this pass

The GordoElcorado MAT presets (Arzu, Anemi; Nanami similar) carry **zero
image references** anywhere in the .duf — no channels bind textures at all.
Skin is therefore bound by the DAZ texture-file naming convention, which all
three pack families follow:

- GordoElcorado / Voyage: `<Girl> <Surface>_UDIM.jpg` diffuse, `B` bump,
  `N` normal, `S` specular (variant files — Lips/MU/makeup/Ref — excluded).
- ZaapZone (Meena, Mukta): `<Girl>G8<Surface>.jpg` diffuse, `B` bump, `S` spec.
- Base figure (Gymbo dials, no skin in pack): `G8FBase<Surface>MapD_UDIM`
  diffuse, `MapB` bump, `G8FBaseEyes01_1007` eyes.

Surface map: Face/Lips/Ears → Face; Toenails → Legs; Fingernails → Arms;
Teeth → Mouth (Face fallback); Irises/Sclera/Pupils/EyeSocket → Eyes;
Cornea/EyeMoisture → transparent glossy. First Arzu run exported a textureless
GLB before this was caught (1.2 MB, discarded); the re-run binds all six
surfaces and the render was eyeballed before landing.

## Notes and gaps (all girls, same as Eirie)

- D0 is bald: these packs ship no hair geometry (dial/morph packs and MAT
  presets only). Hair comes from the parts system, not the body build.
- ERC bone-drive formulas (1,020 per morph in Eirie's case) are not applied;
  morphs are geometry-baked for the game GLB and stay live dials in the
  DAZ/customization layer.
- Physics wiring (Jolt + PhysicalBoneSimulator + SpringBoneSimulator3D per
  docs/EIRIE_TEARDOWN.md §13 values) is NOT done for any of the eight girls
  yet — it is the next step in this lane, and the motion contact sheets are
  owed with it (physics-eirie-contact.png first).
- Arzu fitting pilot (Mandy bikini base pattern fitted to Arzu's body via
  docs/FITTING_SYSTEM.md) is still owed; it starts from Arzu's landed GLB.
- Gymbo Fantasy's build was interrupted by a runtime restart after its blend
  was saved; it was finished from the saved blend (render + export) without
  redoing the verified bake. Its bake numbers above come from the original
  run's log.
