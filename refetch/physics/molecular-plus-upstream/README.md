# Molecular+ 1.21.9 (u3dreal) — Blender particle solver (cloth-like sheets, springs)

- **What this is:** a particle solver for Blender — self-colliding particle
  systems, cloth-like sheets, granular materials, links/springs between
  particles. The heavy lifting is a compiled C extension
  (`molecular_core`); the Python side is the UI + scene setup.
- **Source:** `https://github.com/u3dreal/molecular-plus`, release
  **v1.21.9** (2026-04-05), asset `molecular-plus_1.21.9_313_linux.zip`,
  fetched Dec 6, 2026. (The Python side was already vendored in Jay's own
  `blend-physics-playground` repo; this is the matching upstream release
  asset with the compiled solver wheel.)
- **Licence:** GPL-3.0.
- **What physics it covers:** particle / cloth-sheet / spring-link
  simulation in Blender — particle debris, cloth-ish sheets.
- **File:** `molecular-plus_1.21.9_313_linux.zip` — 298,467 bytes (exactly
  the size the release page lists), 12 entries in the zip, zip integrity
  checked (no bad entries). Includes
  `molecularplus/wheels/molecular_core-1.21.9-cp313-cp313-linux_x86_64.whl`.
  SHA-256: `6e4809257e78c1773b0ae59fe3d0d039776a895f6c59287851334fa6ae428716`
- **Verified:** size matches the release asset size exactly; zip opens
  clean; wheel file present inside.
- **Compatibility note (from Jay's own repo):** the prebuilt wheel targets
  CPython 3.13. Blender 4.0.2 bundles Python 3.11, so the add-on registers
  its UI but fails at `import molecular_core` there — a Blender build whose
  Python matches the wheel is needed (or build the C extension from source).
