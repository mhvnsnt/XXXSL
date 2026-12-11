# Day of the Dead Baker (Paloma Duarte) — GLB documentation log

- **Status:** **REMOVED by Jay, Dec 9 ~21:26 CST — low-poly, not league bar. Do NOT present as a league model.**
- **Documented:** 2026-12-10 (GLB-19 lane) — read from the GLB file itself with pure-Python `refetch/colab-export/verify_glb.py` + `refetch/glb19_dump.py`. No Blender run; no file modified. Source counts below are from `first21-exported/EXPORT-REPORT.md` (2026-12-08 export lane), labelled "from record (SHA matched)" because that report's recorded GLB SHA-256 matches this file's SHA-256.

## Source file (GLB in hand)

- **File:** `landing-clone/builds/siren_league_game/models/baker.glb` (read-only; the worktree is another lane's dirty checkout — nothing written there)
- **Size:** 332,780 B
- **SHA-256:** `f437c0a81b8705b515a6fbd4af1c2c5dae59f7ee68343dcb8953bba5e565b46c`
- **Generator:** THREE.GLTFExporter r180
- **Source:** Source IS a GLB: `first21/baker/day-of-the-dead-baker.glb` (Free3D / 1DesignTool)
- **Source size:** 332,780 B; **source SHA-256:** `f437c0a81b8705b515a6fbd4af1c2c5dae59f7ee68343dcb8953bba5e565b46c`
- **Source counts — from record (SHA matched):** n/a — no .blend / no shape keys / no bones recorded in the source (pre-existing GLB, verified only)
- **Morph-name check — from record (SHA matched):** n/a → 0 unique morph names in GLB

## Morph / shape-key counts (source vs GLB)

- **GLB morph comparable total: 0** (sum over meshes of the max targets in ONE primitive — do NOT use the raw per-primitive sum)
- **GLB morph raw total: 0** (per-primitive sum; over-counts where a mesh is split into several primitives repeating its morphs)
- **GLB unique morph names: 0** (union of `targetNames` across meshes; this is the reliable comparison against the source)
- **Source total shape keys (record):** see source counts above — note the source total sums keys per source mesh, so it is NOT directly comparable to the GLB comparable total when meshes were merged at export; the unique-name check above is the authoritative comparison.
- **Per-mesh morphs (max in one primitive):**
  - (none — 0 morphs in the whole file)

### Face keys

- **The file does not distinguish face keys from body keys — and it has 0 morphs at all.** There is no separate head/face mesh carrying its own keys, so no file-separated face-key count exists. Do not invent one.
- **Keyword scan of morph names (indicative only, NOT a file count):** 0 distinct face-related names, 0 distinct body-related names. Sample face names: (none)

## Rig

- **Skins:** 10 — `None` (25 joints); `None` (25 joints); `None` (25 joints); `None` (25 joints); `None` (25 joints); `None` (25 joints); `None` (25 joints); `None` (25 joints); `None` (25 joints); `None` (25 joints)
- **Joints (distinct, across all skins):** 25 (summed per-skin: 250; distinct is the true count when skins share joints)
- **Nodes:** 37

## Materials / textures

- **Materials:** 9; **with baseColor texture:** 0; **flat colour only:** 9
- **Textured materials:** (none)
- **Flat materials:** `skin`, `paper`, `accent`, `trim`, `hair`, `bottoms`, `prop`, `top`, `shoes`
- **Images embedded:** 0 (0 B total)
- **Image names:** (none — 0 images in the file)

## Contents

- **Meshes:** 10 (17,465 verts total). Meshes carry no names in the GLB JSON; identities below are from the node names + the export manifest (`models/manifests/baker.json`, verts match exactly):
  - `day-of-the-dead-baker.body` — 1,240 verts, 0 morphs
  - `day-of-the-dead-baker.face` — 207 verts, 0 morphs
  - `day-of-the-dead-baker.hair` — 388 verts, 0 morphs
  - `day-of-the-dead-baker.crown` — 780 verts, 0 morphs
  - `day-of-the-dead-baker.blouse` — 1,066 verts, 0 morphs
  - `day-of-the-dead-baker.sash` — 206 verts, 0 morphs
  - `day-of-the-dead-baker.skirt` — 868 verts, 0 morphs
  - `day-of-the-dead-baker.apron` — 64 verts, 0 morphs
  - `day-of-the-dead-baker.shoes` — 328 verts, 0 morphs
  - `day-of-the-dead-baker.prop` — 517 verts, 0 morphs
- **Hair / eyes:** Hair mesh `day-of-the-dead-baker.hair` (388 verts) + crown mesh, both flat-colour materials (`hair`, `trim`/`accent`), no textures. No eye meshes — eyes are part of the flat face mesh.
- **Animations / actions / poses in the GLB:** 0 — none. (Any motion comes from clips applied at runtime, not from this file.)

## Bare-base verdict

- **NO bare base.** The `day-of-the-dead-baker.body` mesh (1,240 verts) is a flat stylized doll body worn UNDER separate blouse / skirt / apron / sash / shoes meshes — the tunic IS the body mesh (per the audit: body is a flat doll 0.20 m deep, torso missing). No genital mesh, node, or material anywhere in the file; no morphs at all. The `skin` material is a flat colour (no texture). Face is a single `day-of-the-dead-baker.face` mesh (207 verts), no separate eyes — the audit records the face rendering black.

## What's missing / broken

- Everything a league model needs: 0 morphs/shape keys, 0 images/textures (9/9 materials flat colour), no bare base, no separate eyes, Mixamo 25-bone rig (0/22 UAL core), low-poly doll proportions (17,465 verts total). Removal is Jay's decision, already made Dec 9 ~21:26 CST.

## Notes

- **Audit (MEASUREMENTS-ALL-MODELS.md):** partial measurement only — height 5'0" + thigh 14.0 in; "Body is a flat doll (0.20 m deep), torso missing (no cross-section 0.50–0.75H). No bare base."
- **MODEL_NOTES.md:** 25-bone stylized rig (0/22 UAL core); "a roster/hub model; she cannot take UAL clips without a dedicated mapping." Her manifest baseline is a prep blend made from her own source GLB (the source IS a GLB; 10/10 meshes, textures verified — i.e. there never were textures; the GLB itself carries 0 images).

## Repo status

- **Staging/landing:** NOT done by this lane. The GLB lives in `landing-clone` (another lane's dirty checkout); the coordinator stages and lands centrally. Do not split, copy, or push from this lane.
