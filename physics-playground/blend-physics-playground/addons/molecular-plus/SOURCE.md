# Molecular+ — source

- **Source:** https://github.com/u3dreal/molecular-plus (original author;
  the `skrcby/molecular-plus` fork has no releases). Vendored from the
  **v1.21.9** GitHub Release (2026-04-05).
- **License:** GPL-3.0
- **What:** particle solver for Blender — self-colliding particle systems,
  cloth-like sheets, granular materials, links/springs between particles.
  The heavy lifting is a compiled C extension (`molecular_core`); the
  Python side (in `molecularplus/`) is the UI + scene setup.
- **Vendored:** the full prebuilt Linux addon from the release asset
  `molecular-plus_1.21.9_313_linux.zip`:
  `molecularplus/` (Python sources) + `molecularplus/wheels/molecular_core-1.21.9-cp313-cp313-linux_x86_64.whl`
  (compiled solver).
- **Install:** Edit > Preferences > Add-ons > Install from Disk, pick the
  `molecular-plus_1.21.9_313_linux.zip` release asset (or zip the
  `molecularplus/` folder), enable it. The addon installs its bundled
  `molecular_core` wheel into Blender's Python on first enable.
- **Compatibility note (verified 2026-10-14):** the prebuilt wheel targets
  **CPython 3.13**. Blender 4.0.2 bundles Python 3.11, so the addon
  registers its UI but fails at `import molecular_core` there — you need a
  Blender build whose Python matches the wheel (or build the C extension
  from source: see the repo's build instructions). The Python side parses
  clean; only the compiled core is version-locked.
- **Use it for:** particle debris, cloth-ish sheets, anything where Blender's
  built-in particles are too dumb and a full engine is overkill.
