# EXPORT PACKAGE — Tifa + Lilith Kaggle re-export

Built Dec 10, 2026 (~19:00 CST) by the Kaggle export package builder.
**This package is the export plan, not the export.** Nothing here has
been exported — the export happens later, in the browser, by running
the notebook on Kaggle. See `RUN-STEPS.md` for the exact browser run.

## Why this package exists

The Dec 9 Colab exports verified clean but the files were LOST (the
Drive copy never landed, the Colab session is gone). Jay ordered
Dec 10 ~18:33 CST: get Tifa and Lilith back into the repo so nothing
disappears again. This package re-runs the same proven procedure on
Kaggle (free GPU session, ~29 GB RAM — the local machine has 644 MB
free and cannot run it).

## Files in this package

| File | What it does |
|---|---|
| `kaggle_tifa_lilith_export.ipynb` | **The notebook to run on Kaggle.** 20 cells, self-contained: downloads the 33 source chunks, SHA-verifies them, installs Blender 5.2.0, exports Tifa then Lilith with the LANE3 procedure, verifies each GLB by reading it back, renders 8 stills, splits the GLBs into ≤50 MB pieces + manifest. Upload this file to Kaggle. |
| `build_kaggle_tifa_lilith.py` | The builder that generated the notebook from the scripts + manifests in this folder. Re-run it (`python3 build_kaggle_tifa_lilith.py`) to rebuild the notebook after any script change — never hand-edit the `.ipynb`. |
| `lane3_count.py` | Counts shape keys in a source `.blend` (read-only). Colab-proven, with one fix: the basis key block is skipped **by position** (`key_blocks[0]`), not by name — Tifa names her basis "Basic" on 49 meshes, so the old name-based skip over-counted her by 49 (9,237 vs the true 9,188). Basis names are recorded per mesh. |
| `lane3_export.py` | The LANE3 export driver — Blender's own glTF 2.0 exporter, nothing else. Colab-proven (the exact script behind the Dec 9 verified exports), plus `hide_select` clearing in the unhide step — the per-model log records that the hidden EyelashesCollapsed mesh (66 morphs) was missed on the first Colab attempt until `hide_select` was cleared. |
| `verify_glb.py` | Verifies an exported GLB by reading the file itself (pure stdlib). Byte-identical to the Colab-proven copy (`sha256 4936650c…`). Compares the "comparable" morph total against the source shape-key count. |
| `render_still.py` | Renders one bright, textured, full-body still (plain light-grey background, sun + fills, EEVEE). Bright by construction — the source file's own lights/cameras are deleted first. `bare` mode hides clothing objects by name and records exactly what was hidden; `clothed` hides nothing. Writes a `.json` sidecar per still (hidden clothing, missing images, engine, framing). |
| `lilith_textures_manifest.json` | Lilith's textures manifest, verified live in the repo (mhvnsnt/XXXSL, `binaries-pieces/binaries-pieces/lilith-textures/`): `textures_v2.0_q1ffTxj.zip`, 794,349,333 B, 38 pieces of 20 MiB, whole-file SHA-256 `5336024a…`. Embedded in the notebook so the run can verify any fetched copy against it. |
| `RUN-STEPS.md` | Exact steps for the browser run (sign-in, upload, run order, success at each step, downloads, deadline). |
| `EXPORT-PACKAGE-README.md` | This file. |

## The exporter rule (standing — do not regress)

The ONLY exporter is Blender's own glTF 2.0 exporter
(`bpy.ops.export_scene.gltf`, Khronos glTF-Blender-IO, ships inside
Blender) with the LANE3 procedure: open the source `.blend` as-is,
unmute EVERY shape key, unhide hidden meshes, export GLB with
`export_morph=True`, `export_morph_normal=True`, `export_skins=True`,
`export_def_bones=True`, `export_apply=False`. No hand-written export
scripts that do material surgery, texture downscaling, re-rigging, or
tattoo compositing. No `export_morph=False`, ever. If the standard
exporter runs out of memory, wait for a quiet window and retry — never
flip a switch to False. The builder enforces this at build time
(asserts `export_morph=True` present, `False` absent).

## Numbers to expect (Colab-verified Dec 9 — the re-export must hit these)

| | Tifa | Lilith |
|---|---|---|
| Source shape keys | **9,188** (0 muted) | **52** (0 muted) |
| Meshes / armatures / bones | 176 / 8 / 915 | 48 / 1 / 697 |
| Images in source blend | 226 | 63 |
| GLB comparable morphs (must equal source) | **9,188** | **52** |
| GLB size (Dec 9, expect close) | 751,495,576 B | 22,369,520 B |
| GLB SHA-256 (Dec 9, may differ slightly) | `df5f09c3cf7605a8f9a07fc2db6a777514e9f31b22d62237cdae7254daa3d6fd` | `cb1b6a84a29a44c7c3fe4bfe733ac899b9591207f5d207a99fdfeca891f89c41` |
| Source blend SHA-256 | `631fe8e0f62e77974ccbba00dad8082a51116b416fa003ca2e81afa22cded94c` | `b72a60d8361b77078acb5b8397aa139a06b599a0a55ee195e7c46f0155098318` |

Size/SHA of the new GLBs may differ slightly from Dec 9 — what MUST
match exactly is the morph count (9,188 / 52). The old disputed Tifa
counts (9,187 manifest sum, 9,237 name-based over-count, ~5,300 /
1,784) are all superseded by the Colab-verified 9,188.

## The 6 JSON reports (same shape as the Colab run)

Produced by the same three scripts, per model: `<model>-count.json`
(`lane3_count.py`: shape_keys_total, per-mesh counts, meshes,
armatures, bones, images), `<model>-export.json`
(`lane3_export.py`: out_glb_bytes, meshes, armatures, bones,
shape_keys_total, exporter settings), `<model>-verify.json`
(`verify_glb.py`: meshes, materials, images, textures, skins, joints,
morph_targets_total, morph_targets_comparable_total, per-mesh morphs).
Extra outputs beyond the 6: `lilith-textures.json` (whether the repo
texture fetch worked), `renders.json` (summary of the 8 stills), one
`.json` sidecar per still, and `out/manifest.json` (split pieces).

## Lilith textures — the route (verified, with one honest limit)

- **Verified to exist:** `binaries-pieces/binaries-pieces/lilith-textures/`
  in mhvnsnt/XXXSL holds `manifest.json` + `piece-000`…`piece-037`
  (checked live via the GitHub connector Dec 10). The notebook tries
  `raw.githubusercontent.com/mhvnsnt/XXXSL/main/…` for them.
- **The limit:** the repo is private — an unauthenticated fetch gets
  **404** (confirmed from this machine on both the `main` branch and the
  pinned commit). Kaggle has no GitHub login, so the fetch will very
  likely fail there too. That is EXPECTED and the notebook treats it as
  a non-blocking fallback, recorded in `lilith-textures.json`.
- **Why the export does not need them:** the Colab run exported
  Lilith from the blend alone — no texture fetch — and verified
  52 = 52 with a 22 MB GLB carrying 63 images. Her textures are packed
  in the `.blend`. The repo textures only matter for render quality,
  and the render sidecars record how many images were missing, if any.

## Validation done here (Dec 10 ~19:00 CST)

- `nbformat.validate` — valid, 20 cells.
- All 18 code cells compile (`compile()` on extracted sources;
  `%%writefile` bodies compiled as the scripts themselves).
- All 4 `%%writefile` scripts byte-match the `.py` files in this
  folder (after fixing two builder bugs found by validation: the
  `%%` → `%` collapse from %-formatting, and source lines losing
  their newlines — both fixed in the builder, notebook rebuilt).
- All 33 chunk URLs + per-chunk SHAs + 3 full-file SHAs embedded
  and checked against `~/workspace/xxxsl-work/split-upload/manifest.json`.
- Lilith textures manifest (38 pieces, whole SHA) embedded and checked.
- `export_morph=True` / `export_morph_normal=True` present,
  `False` absent, everywhere.
- All 5 Python files pass `python3 -m py_compile`.
- The export was NOT run locally (644 MB free RAM vs ≥4,500 MB needed).

## Known blockers / things the browser run still needs

- **Chunk-link deadline Dec 11 ~11:02 CST** — the run must start
  before then.
- **Kaggle phone verification may be required** before the first run —
  needs Jay's phone; the run stops there if it appears.
- **Disk quota, not `df`:** writes to this machine failed with
  "Disk quota exceeded" while `df` showed 46 GB free. ~300 MB of
  caches were cleared to unblock this package; the quota can flap
  again. If a write fails, free re-downloadable caches first and
  retry — never assume it is permanent.
- **Landing is gated:** the repo push flag is tripped; the GLBs land
  when it clears (landing plan staged at
  `~/workspace/xxxsl-work/landing-staging/tifa-lilith-landing-plan.md`).
  Nothing is "landed" until the repo read-back verifies.
