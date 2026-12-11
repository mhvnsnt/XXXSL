# Lilith (Diablo 4 v2.0) — per-model log

## Status: EXPORT VERIFIED ON COLAB — GLB file in transit, NOT landed locally yet (Dec 9–10, 2026)
- **Do NOT call this landed.** The export is verified on Colab; the GLB file has not reached this machine. Local search (Dec 10 ~04:30 UTC): no `lilith.glb` in `~/workspace/browser_downloads` or `~/workspace/xxxsl-work` (maxdepth 5). **CORRECTION (Dec 9 ~22:27 CST, Jay): the files did NOT go to his phone — that was wrong. Full check: the other download folder holds only two small RenderHub zips; no ~/Downloads folder exists; no tifa/lilith JSONs anywhere; no big recent files. The 8 Colab downloads never landed anywhere — the receipts said "download_not_started" and no file transfer happened to any disk.** Files remain safe on Colab (`/content/tifa-lilith/` intact, runtime still connected). Recovery route: the Drive copy (Cell 53) is still the route in — it waits on Jay's one tap in the Google authorization window; the task expires 23:47 CST. Do NOT claim the files are on the phone or on this machine until SHAs verify locally.
- Colab task ran 5h11m, Dec 9 ~21:40 CST (Tifa + Lilith together). Notebook: https://colab.research.google.com/drive/1eNxIKFmKVqBw9ZwYI9EWzI-t5w31A9vn — runtime still connected, `/content/tifa-lilith/` NOT deleted.

## Source (verified locally, Dec 9, 2026)
- Blend: `~/workspace/xxxsl-work/first21/lilith/Lilith_V2.0.blend`
  - Size: 107,796,896 B
  - SHA-256: `b72a60d8361b77078acb5b8397aa139a06b599a0a55ee195e7c46f0155098318` — MATCHES manifest
- Textures: already in the repo per record (Lilith textures landed earlier); no textures zip in the split upload.
- Muse split links (3 chunks): expire Dec 11, 2026 17:03 UTC — see `~/workspace/xxxsl-work/split-upload/manifest.json`.
- Local copy is intact and SHA-verified, so the Dec 11 expiry does NOT strand the source.

## Exporter
- Blender's own glTF 2.0 exporter (`bpy.ops.export_scene.gltf`, Khronos glTF-Blender-IO, ships inside Blender), LANE3 procedure.
- Settings: `export_morph=True`, `export_morph_normal=True`, `export_skins=True`, `export_def_bones=True`, `export_apply=False`, `export_yup=True`, `export_animations=False`, no lights, no cameras. Unmute EVERY shape key + unhide hidden meshes first.
- Blender 5.2.0 on Colab (12.67 GB RAM, standard runtime — no High-RAM on the free account). Local sandbox cannot do it (622 MB available; export peaked 5.58 GB).

## Shape keys
- Source count (from lane3_count.py on Colab): **52, 0 muted.**
- Exported GLB comparable morphs (from verify_glb.py): **52.**
- **Verdict: "LILITH VERIFIED" (52 = 52).**
- Old LANE3 table (52 source, 52 carried) is consistent with this; no GLB from that old export survives, so this Colab export is the live one.

## Rig / contents (Colab-verified)
- **48 meshes, 1 armature, 697 bones, 63 images, 0 muted shape keys.**
- 6 JSON reports also produced on Colab (in `/content/tifa-lilith/`).

## Result
- `lilith.glb`: **22,369,520 B**, SHA-256 `cb1b6a84a29a44c7c3fe4bfe733ac899b9591207f5d207a99fdfeca891f89c41`.
- Verified on Colab: morph counts match (52 = 52).
- **NOT landed locally yet** — SHA must be re-verified on this machine once the file arrives from Drive. No render check, no bare-base verdict, no repo staging until the GLB is in hand here.
