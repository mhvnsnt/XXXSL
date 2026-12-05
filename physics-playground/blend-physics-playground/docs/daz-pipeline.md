# Daz → Blender free pipeline (face+body rigs)

The cheapest way to get production-deep character rigs into the playground: Daz Studio itself is FREE, the Genesis starter figures are FREE, and the importer addon is FREE (GPL).

## The pipeline

1. **Daz Studio** — free download at daz3d.com (free account required).
2. **Genesis 8 / 9 Starter Essentials** — free with a Daz account. Genesis 9 comes with a full facial rig (100+ face bones via FACS morphs), full body rig, corrective morphs, and PBR materials.
3. **Daz Importer addon** — vendored at `../daz-importer/` (GPL-3.0, Thomas Larsson). Install in Blender, point its Global Settings at your Daz content library.
4. **Import** — in Blender: N-panel → DAZ Importer → Easy Import. The figure arrives with: full armature (face + body), morphs as shape keys with drivers, corrective shape keys, materials converted to Principled BSDF, optional Rigify/MHX conversion.

## What you get for physics play

- **Face rig:** every Genesis expression morph becomes a drivable shape key — combine with jiggle/soft-body for cheeks, lips, brow secondary motion.
- **Body rig:** dense bone chains (spine, twist bones) that take Wiggle 2 / Ragdoll Kitten beautifully.
- **Corrective morphs:** the addon transfers Daz's joint corrective morphs — elbows/knees/shoulders deform cleanly under extreme poses.

## Free-figure notes

- Genesis 8 Female/Male Starter Essentials: free, very deep rigs, huge free-asset ecosystem.
- Genesis 9 Starter Essentials: free, newer, denser face rig.
- Daz's free weeklybies rotate — grab base figures, morphs, and clothes while free.
- License: Daz 3D's standard license covers renders/animations you make; check daz3d.com terms for interactive/game use per asset.

## No-Daz alternative

**MB-Lab** (in the playground repo at `tools/character-gen/mb-lab/`, GPL-3.0) generates fully rigged parametric characters with face+body rigs inside Blender — no Daz account, no downloads, no license fine print. Less deep than Genesis, zero friction.
