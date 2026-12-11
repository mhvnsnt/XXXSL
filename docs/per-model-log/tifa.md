# Tifa Lockhart — per-model log

## Status: EXPORT VERIFIED ON COLAB — GLB file in transit, NOT landed locally yet (Dec 9–10, 2026)
- **Do NOT call this landed.** The export is verified on Colab; the GLB file has not reached this machine. Local search (Dec 10 ~04:30 UTC): no `tifa.glb` in `~/workspace/browser_downloads` or `~/workspace/xxxsl-work` (maxdepth 5). **CORRECTION (Dec 9 ~22:27 CST, Jay): the files did NOT go to his phone — that was wrong. Full check: the other download folder holds only two small RenderHub zips; no ~/Downloads folder exists; no tifa/lilith JSONs anywhere; no big recent files. The 8 Colab downloads never landed anywhere — the receipts said "download_not_started" and no file transfer happened to any disk.** Files remain safe on Colab (`/content/tifa-lilith/` intact, runtime still connected). Recovery route: the Drive copy (Cell 53) is still the route in — it waits on Jay's one tap in the Google authorization window; the task expires 23:47 CST. Do NOT claim the files are on the phone or on this machine until SHAs verify locally.
- Colab task ran 5h11m, Dec 9 ~21:40 CST. Notebook: https://colab.research.google.com/drive/1eNxIKFmKVqBw9ZwYI9EWzI-t5w31A9vn — runtime still connected, `/content/tifa-lilith/` NOT deleted.

## Source (verified locally, Dec 9, 2026)
- Blend: `~/workspace/xxxsl-work/first21/tifa/tifa5_v1_11_0.blend`
  - Size: 318,228,088 B
  - SHA-256: `631fe8e0f62e77974ccbba00dad8082a51116b416fa003ca2e81afa22cded94c` — MATCHES manifest
- Textures: `~/workspace/xxxsl-work/first21/tifa/tifa5_textures_v11.zip`
  - Size: 897,930,391 B
  - SHA-256: `a07a84371cb2ac592afaef2c56882818d39d883fed3c7339a72b2dfc7d35e5b2` — MATCHES manifest
- Muse split links (33 chunks total, all 3 files): expire Dec 11, 2026 17:06 UTC — see `~/workspace/xxxsl-work/split-upload/manifest.json`.
- Local copies are intact and SHA-verified, so the Dec 11 expiry does NOT strand the sources.

## Exporter
- Blender's own glTF 2.0 exporter (`bpy.ops.export_scene.gltf`, Khronos glTF-Blender-IO, ships inside Blender), LANE3 procedure.
- Settings: `export_morph=True`, `export_morph_normal=True`, `export_skins=True`, `export_def_bones=True`, `export_apply=False`, `export_yup=True`, `export_animations=False`, no lights, no cameras. Unmute EVERY shape key + unhide hidden meshes first.
- Blender 5.2.0 on Colab (12.67 GB RAM, standard runtime — no High-RAM on the free account). Local sandbox cannot do it (622 MB available; export peaked 5.58 GB).

## Shape keys — COUNT DISPUTE SETTLED (Dec 9, 2026)
- **True source count: 9,188.** The 9,237 figure was name-based over-counting: 49 meshes name their basis "Basic" not "Basis", so a name-based counter counted the basis as a morph on those meshes.
- Source count (from lane3_count.py on Colab): 9,188, 0 muted.
- Exported GLB comparable morphs (from verify_glb.py): 9,188.
- **Verdict: "TIFA VERIFIED: morph counts match" (9,188 = 9,188).**
- Old disputed figures for the record: manifest per-mesh sum 9,187; main-chat record 9,237, 0 muted; other records ~5,300 / 1,784 — all superseded by the Colab count.

## Rig / contents (Colab-verified)
- **176 meshes, 8 armatures, 915 bones, 226 images, 0 muted shape keys.**
- **EyelashesCollapsed present with 66 morphs** — the hidden mesh that caused the first mismatch; fixed by clearing `hide_select` before export.
- 6 JSON reports also produced on Colab (in `/content/tifa-lilith/`).

## Result
- `tifa.glb`: **751,495,576 B**, SHA-256 `df5f09c3cf7605a8f9a07fc2db6a777514e9f31b22d62237cdae7254daa3d6fd`.
- Verified on Colab: morph counts match (9,188 = 9,188).
- **NOT landed locally yet** — SHA must be re-verified on this machine once the file arrives from Drive. No render check, no bare-base verdict, no repo staging until the GLB is in hand here.

## Staged sources (STAGED-SOURCES lane, verified Dec 10 ~04:30 UTC)

- `first21/tifa/tifa5_v1_11_0.blend` — 318,228,088 B, SHA-256 `631fe8e0f62e77974ccbba00dad8082a51116b416fa003ca2e81afa22cded94c`, manifest MATCH. SmutBase, maker Mustard, https://smutba.se/project/108551b0-5dfa-4138-a946-6af34ffde304/, $0. Counts from record (Colab-verified): 9,188 shape keys, 176 meshes, 915 bones, 226 images.
- `first21/tifa/tifa5_textures_v11.zip` — 897,930,391 B, SHA-256 `a07a84371cb2ac592afaef2c56882818d39d883fed3c7339a72b2dfc7d35e5b2`, manifest MATCH. Listed, not extracted: 225 files under `textures/` (outfit sets, hair, G8F base maps, skin micro detail). Full listing: `_sources/tifa_textures_listing.txt`.
- Staging: split pieces + manifest in `landing-staging/repo-pieces/tifa-source/` (coordinator staging); target repo path `binaries-pieces/binaries-pieces/tifa-source/`. Not landed — push flag-blocked.
