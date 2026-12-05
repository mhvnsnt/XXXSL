# DAZ Importer — SOURCE

- **What:** Blender addon that imports native DAZ Studio files (.duf, .dsf) WITH full rigs, morphs, facial rigging (FACS-style), corrective shape keys, materials, and hair. This is the free pipeline for complex face+body rigged characters.
- **Source:** https://github.com/Diffeomorphic/import_daz (Thomas Larsson / Diffeomorphic)
- **Version vendored:** 5.2.0 (manifest min Blender 4.2.0, but enables cleanly under legacy addon path in 4.0.2 — verified headless 2026-10-14)
- **License:** GPL-3.0 (LICENSE vendored)
- **Verified:** `bpy.ops.preferences.addon_enable(module='import_daz')` → OK in Blender 4.0.2 headless.
- **Install:** Edit → Preferences → Add-ons → Install from disk → select this folder (or zip it). Then set your Daz content library paths in the addon's Global Settings (N-panel → DAZ Importer).
- **Why it's here:** the fastest legal route to deep skeletal rigs — Genesis 8/9 figures come with hundreds of face bones + full body rigs + morphs, all preserved on import. See ../docs/daz-pipeline.md.
