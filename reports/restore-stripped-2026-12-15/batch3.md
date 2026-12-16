# Restore stripped physics-playground characters — Batch 3 (2026-12-15)

Source for all: free original blends in `mhvnsnt/physics-playground-pwa` release
`model-intake-20261108`, downloaded with `gh release download` (Essi via curl resume
on the release-asset API after gh timed out at 400 MB), sha256 verified against the
release `sha256s.txt`. Parsed/exported headless with Blender 5.3.1
(`--disable-autoexec`; no downloaded code run), glTF export with
`export_apply=False` (applying modifiers destroys shape keys), hidden/excluded
collections enabled so hidden attire/hair is included, WGT widget meshes excluded.

Root cause of the stripping: **the glTF exporter drops muted shape keys.** Every
missing morph below was a muted key in the source blend. Fix applied before export:
unmute each muted key and set its value to 0, so the morph data is preserved and
the default look is unchanged (muted keys do not affect the Blender viewport pose).
Authored non-zero values on unmuted keys are preserved as morph weights
(`export_morph_reset_sk_data=False`).

Landed to `mhvnsnt/XXXSL` main via git-data API (blobs/tree/commit/ref, no taps),
GLBs chunked at 16,000,000 bytes under `binaries-pieces/<slug>-restored/` with
`manifest.json` (file, bytes, sha256, parts, reassemble command, source blend +
sha256), `summary.json`, `inventory.json`, `export.json`. Each landing verified by
streaming the parts back from origin/main and matching sha256 to the manifest.
Local GLB/blend copies swept after verification.

## Essi — 253 entries / 106 unique served -> 260 / 111 restored

- Source: `Essi_1.0.blend` (400,664,346 B, sha256
  `bc2cb1bd587692ae8250fb97fb199f1f04185f8d09023ca23c1f1afd7b8095a4`), 271 shape-key
  blocks in source.
- Restored: `Essi_restored.glb` 160,694,272 B, sha256
  `4d3c4b79e7e92772cf88eec17a004fb8968a03aed5be51dc4e2a3eccbe1858cf`, 16 meshes,
  560 nodes, skins 501+41 joints, 1 animation (`00_A_RIG_MiruAction`, 1509 ch;
  served Idle/Walk were added by the pwa pipeline, not in source), 12 images.
- Recovered muted keys (7): `Flat`, `Miru.L`, `Key 77`, `Key 78`, `EssiFace`,
  `Key 80`, `Key 3` (new unique names: EssiFace, Key 3, Key 77, Key 78, Key 80).
- Attire/hair recovered as separate named meshes incl. pieces absent from served:
  `11_Jester_Panties`, `11_Jester_Socks`, `11_Jester_Top`, plus Bra/Collar/Hat/
  Horseshoe/Shoes/Baton/Hair_Bangles and `Hair_TwinTails.001`.
- Note: separate inventory pass OOM-killed (6 GB cell limit, 400 MB blend);
  counts above are from the export + GLB verification. `inventory.json`/`export.json` absent
  for Essi; `summary.json` landed. Read-back verified by matching all 11
  part blob SHAs on origin/main to locally computed git blob SHAs
  (raw download stream was flaky).
- Commit: c3d2f0a000dd2c4e418834fb75725f57fa8c69d5 (`binaries-pieces/essi-restored/`, 11 parts), read-back sha match.

## Poppy — 235 / 121 served -> 295 / 123 restored

- Source: `Poppy_v1.0.blend` (159,200,120 B, sha256
  `4bdc0b527763e0c5b3150bfe0d82155b02ca364e3395e747784aa2d60489ad60`), 308 shape-key
  blocks, 295 morph entries, 9 actions in blend, 25/27 images packed.
- Restored: `Poppy_restored.glb` 160,831,120 B, sha256
  `febcb95a1d3055529452455a0bbc70671f5eb3e07c62cb30a1406197b81c855c`, 22 meshes
  (served 20), 491 nodes, skins 425+29+11, 1 animation exported
  (`000_RIG_PoppyAction`, 1283 ch), 17 images.
- Recovered: 58 muted key entries unmuted+zeroed; new unique names `Bicep.Pull.L`,
  `Bicep.Pull.R` (plus a `Basis` morph entry on one mesh).
- Attire/hair: Cheerleader Armband/Pants/Shoes/Top, COW Choker/Gloves/Headband/
  Legs/Pants/Top, `03_Poppy_Hair`, `PHYSICS_HAIR` as separate named meshes.
- Commit: `a2644b661224cc9c7152583cba553e3b0ece4bb1`
  (`binaries-pieces/poppy-restored/`, 11 parts), read-back sha match.

## O'rn — 65 / 20 served (partial) -> 73 / 24 restored

- Source: `Orn_v1.blend` (100,770,700 B, sha256
  `ab860ffe98ea9b42014f0ebbd0eea5ac2c11210657888c392ac0d6af59f97cad`), 78 shape-key
  blocks, 73 morph entries, 1 action, 50/50 images packed.
- Restored: `Orn_restored.glb` 25,175,064 B, sha256
  `49fc410ce4c060fd70f6892bb02dadf925d2646d51c40442e5f7632f5ff5f011`, 19 meshes
  (served 15 unnamed Mesh_0..14), 505 nodes, skins 460+22 (cape rig),
  `000_HorsemannAction` 1385 ch, 35 images.
- Recovered muted keys (8 entries, 4 unique): `BrowsAngry`, `BrowsWorry`,
  `EyeClose`, `EyeWide` on eyebrows + eyelashes.
- Base-default resolved: body/brows/lashes/teeth/eyes/beard/hair (head/chest/
  pubic/tail mane) separate; attire collection (`Clothes_Guard`, excluded in
  source view layer) included named: BeltBuckle, Cape, Leather_Harness, Pants,
  Shoulders, Sword.
- Commit: `fbfdbdf857aa90baf44866989746907c74a72578`
  (`binaries-pieces/orn-restored/`, 2 parts), read-back sha match.

## Qhala — served verified complete; `Qhala_complete.glb` is the stripped one

- Source: `Qhala_Upgrade_Version_1.1.blend` (117,072,476 B, sha256
  `d5b715ec3f085f75fbac6a16b69c5b9f366c512ba56c36363b32ed4edff867b4`), 136 shape-key
  blocks = 128 real morphs + 8 basis/base keys (`base`, `Basis`,
  `Basis (do not delete)`, `Basis Old (do not delete)`), 0 actions in source.
- Served `examples/qhala/Qhala.glb`: 128 entries / 86 unique — **morph-complete**,
  all 8 meshes incl. eyebrows/eyelashes/TinyEye. Its Idle/Walk animations were
  added by the pwa pipeline (source has none).
- `Qhala_complete.glb` (models.json claim "143 morphs"): actually 5 meshes,
  71 unique morphs — eyebrows, eyelashes and TinyEye meshes missing entirely;
  143 is a per-primitive target count, not unique morphs. Do not use it.
- Landed source-faithful `Qhala_restored.glb` anyway for the full rigs:
  41,709,568 B, sha256
  `e9b4bfbe09ceec6d9232a1e3d1e05914ed72004c319c39c51f6f5497d8eca01d`, 128/86 morphs,
  8 meshes, 2250 nodes, skins 1463+774 (both `qhala_rig` and
  `cobra_girl_metarig`; served ships deform rig only), no animations.
- Commit: `f50bd98ba42fda9f64f4fae63149707b30611bd3`
  (`binaries-pieces/qhala-restored/`, 3 parts), read-back sha match.

## Caveats

- GLBs are uncompressed (PNG textures, no meshopt/Draco) so morphs/geometry are
  exact; Poppy/Essi are ~160 MB each. Run glTF-Transform meshopt+webp like the
  pwa pipeline before game use; do not re-export from Blender with modifiers
  applied or muted keys re-muted, or the morphs strip again.
- Modifiers (subsurf/mirror/solidify/corrective-smooth) are not baked
  (`export_apply=False` to preserve shape keys); base meshes are as authored.
- Particle/curve hair and drivers do not survive glTF; hair meshes/cards do.
- Home-disk quota was full during this batch (parallel batches + 58 GB xxxsl-git
  clone); freed regenerable caches only (Playwright/npm caches, one
  node_modules, shader caches). Characters processed one at a time and swept
  after verified landing.
