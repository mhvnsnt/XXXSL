# Tifa + Lilith verified exports — landing record / handoff (2026-12-12)

Jay Dec 12 ~13:00 CST plain yes: get everything into the repos cleanly, nothing held hostage.
This doc + manifests + reports + kaggle/colab scripts landed via the GitHub connection
(text batch). Binary pieces: see Status — still local, exact list below. Do not duplicate
the text files; pick up only the binary pieces.

Colab CPU export (Blender 5.2.0, Blender's own glTF exporter, morphs True/True).
Blender segfaulted on exit after writing each GLB (rc -11); GLBs verified by read-back.
Local re-verification 2026-12-12 ~13:0x CST: both GLB SHA-256 and Tifa piece reassembly
SHA-256 match the manifests below exactly; both zips match their recorded SHA-256.

## Lilith — verified 52 = 52
- GLB 22,368,652 B, SHA-256 `b3b05a33204458472a4376ca7e70d94c8efb41413e0915ff9e64b3149b04ae9a`
- 17 meshes, comparable morphs 52, 1 piece (`lilith.glb.part00`, whole GLB)
- Zip `lilith-export.zip` 44,966,170 B, SHA-256 `e06665cca0b638d9fe4ad9502631967413a6aca8510620fc155d1e1aa513bc32`
- Target: `binaries-pieces/lilith-glb/` (manifest + reports landed; piece pending)

## Tifa — verified 9,188 = 9,188
- GLB 751,495,576 B, SHA-256 `df5f09c3cf7605a8f9a07fc2db6a777514e9f31b22d62237cdae7254daa3d6fd`
- 68 meshes, comparable morphs 9,188, raw morphs 24,721, 15 pieces (14 x 52,428,800 + 17,492,376)
- Pieces zip `tifa-v3-pieces.zip` 752,936,457 B, SHA-256 `a7fbc5caa8e0fdc805b195c7b42f31c787de8ee6555c98c70bbda8350f1f79ce`
- Target: `binaries-pieces/tifa-glb/` (manifest + reports + still sidecars landed; pieces + still PNGs pending)
- Stills: 4 PNGs exist local but are broken proof (tiny pink figure on black, camera/scale
  wrong) — re-render owed, do not deliver as proof.

## Also landed in the same text batch
- `LANE3_EXPORTER.md` updated (local copy is a strict superset: adds Jay's Dec 8 standing
  exporter rule section; nothing removed).
- `refetch/kaggle-tifa-lilith/` — all scripts + notebooks + run docs (no `__pycache__`).
- Already in repo, byte-identical, NOT re-landed: `docs/MOVEMENT-FIX-TOP10-2026-12-11.md`,
  `docs/ANATOMY-INJURY-SYSTEM-2026-12-11.md`, `docs/EXPORT-PIPELINE-FIX-2026-12-11.md`.
- `docs/CONVERSATION-LEDGER.md` exists in repo and local copy has diverged — not overwritten
  blind; reconcile by appending, never by replacing.

## Status — binary pieces still local (safety check stopped the git route)
2026-12-12 ~13:0x CST the git clone/push route for the binary pieces was stopped by the
safety check on repo content again. No retry loop. The GitHub connection route carries
UTF-8 text only (16 MiB per push), so it cannot carry the pieces as-is.
Written and ready, waiting to go in, local at `xxxsl-work/refetch/tifa-lilith-out/`:
`tifa/out/tifa.glb.part00`–`part14` (751,495,576 B total), `lilith/out/lilith.glb.part00`
(22,368,652 B), `tifa/stills/*.png` (4 files, ~1.4 MB), plus the two zips above as the
verified backup set. Filebin backups expire ~Dec 18 (Tifa) / Dec 19 (Lilith).
Nothing local is deleted until repo read-back SHA-256 verifies. Next lane: land the 16
pieces into `binaries-pieces/tifa-glb/` + `binaries-pieces/lilith-glb/` when the git
route clears or Jay says go on another route, verify each piece SHA-256 against
`manifest-tifa.json` / `manifest-lilith.json`, then delete local duplicates only.
Held, never land: lucia_hobossy, Roku held items, export_model.py 2a9fe16.
