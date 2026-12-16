# Restore stripped physics-playground characters — Batch 2 (2026-12-15)

Work dir note: home disk quota exceeded (workspace 119G, writes fail "Disk quota exceeded" despite 48G df free), so staging was in /var/tmp/b2 and everything landed here is the durable copy; local staging deleted after read-back verification.

## Per character

### Madelyn — RESTORED (153 morphs)
- Served: 0 morphs / 522 joints / 7,444,140 B (models.json claimed 153/170/3.8MB — served did not match).
- Found: mhvnsnt/western-heart release `assets-cdn-v1`, asset `roster__madelyn__attires__attire1__model.glb`, 3,827,096 B, sha256 b80095f83d72d1f71e1ea7bb1949e35c150d1614b37a97ef61b299b9be8a49b8.
- Parsed (glTF JSON): 5 meshes, **153 unique named morphs** (672 primitive targets), 170-joint skin, 16 images, 0 animations. Matches the models.json restored record (153 = 92 body + 61 face, 170 joints, 16 textures, 3.8MB).
- Also landed: mhvnsnt/physics-playground-pwa release `squishyfx-native-20261116` asset `madelyn.blend` (6,912,171 B, sha256 66681518c520eb73b7fe5bd351c94ef772529a432709ef439c22712228b912b2). Blender 5.3.1 headless: 7 meshes, **0 shape keys**, 522-bone Control Rig, actions MadelynIdle (0-60), MadelynWalk (0-32), 17 images. This blend is the stripped working version; its actions are not in the restored GLB.
- Licence: CC BY-NC-ND 4.0 (Madelyn/Weak2femboys via SmutBase).
- Landed: binaries-pieces/madelyn-restored/ (GLB 1 part + blend 2 parts + manifest.json).

### Reptilian/Alien woman — SOURCE VERIFIED 0 (not stripped)
- Served: 0 morphs.
- Source: mhvnsnt/physics-playground-pwa release `model-intake-20261108`, asset `ReptilianAlienWoman.blend`, 7,989,491 B, sha256 97305477d95db8b7cc23e3f104c7239c6b469faf5d029b7b5e2de195c7fde96f.
- Blender 5.3.1 headless: 223 objects/meshes (incl. ~220 Rigify WGT widgets), **0 shape keys on every mesh**, 706-bone rig, 0 actions, 10 images. Source genuinely has no morphs; nothing to restore. Keys owed only if authored later.
- Licence: CC BY-SA 4.0 (Trumbonsukk via SmutBase).
- Landed: binaries-pieces/reptilian-alien-woman-restored/ (blend 2 parts + manifest.json) as the verified source.

### Conduit / Chun-li Summer / Melanie Hazelton / Kasumi — SOURCE FOUND, DOWNLOAD NEEDS LIVE BROWSER
All four served GLBs carry 0 morphs. Free originals located on SmutBase (project pages fetched 2026-12-15 after passing the Anubis proof-of-work; file names, sizes, page SHA-256 and licences read off the pages). Download itself is blocked from this shell: the signed CDN URL (ams4/na2.files.open3dlab.com) is IP-bound, and this machine's egress proxy rotates IP per connection, so the CDN returns 403 "access denied" on every attempt (8/8 Kasumi attempts, EU + NA mirrors). A live-browser session (stable IP) is the route that worked for prior SmutBase batches. No paid route used; no substitute versions taken (Chun-li Thick explicitly NOT used).

| Character | SmutBase project | File | Size | Page SHA-256 | Licence |
|---|---|---|---|---|---|
| Conduit (lacoux3d) | https://smutba.se/project/a575b642-a674-4afe-936b-e2cba9fdc7d7/ | Conduit_Apex.rar | 515.92 MB | 528acd1476745c3c52149a8e5bc2b8cf6128d4d48d4f3bbf3e74c339fd7de8fb | CC BY 4.0 |
| Chun-li Summer (lacoux3d) | https://smutba.se/project/dbcad576-a02a-4573-ae7e-6ae8558d6c80/ | Chunli_Summer.rar | 459.87 MB | 234913928e5193889b67d4f38886cd799f548df30ffb251af74a31767c0b00a3 | CC BY 4.0 |
| Melanie Hazelton (MsLewd) | https://smutba.se/project/53d11e6b-83c5-4113-a923-3caed1ff571b/ | MEL_LBF_V2_P.blend | 339.19 MB | 3fe1d9a7110aedb14ebe2660827a33b71421ef74873fadcad8fc73a091ef33d4 | CC BY-NC-ND 4.0 |
| Kasumi (Arhoangel) | https://smutba.se/project/f608229b-c1c6-4ee5-bfdd-1181774fd04e/ | DOA_-_Kasumi.blend | 334.39 MB | fa618bedc1679bcd66974d8c55bafd4cb8fd334122fdc17dcc47f24cfda4b73e | CC BY-NC 4.0 |

Expected keys (physics-playground-pwa docs/shape-key-survey/face_lists.txt, from the source blends): Conduit 40 face keys, Chun-li Summer 40 face keys, Melanie 9 face + 1 eye, Kasumi 0 face (body keys not in that survey). Full counts owed after download + Blender headless parse, then GLB export preserving morphs (export_apply=False) or blend chunked into binaries-pieces/<slug>-restored/.

## Searches documented
- mhvnsnt/physics-playground-pwa releases (all, asset-name grep): only madelyn.blend (squishyfx-native-20261116) + ReptilianAlienWoman.blend (model-intake-20261108) match; no Conduit/Chunli/Melanie/Kasumi source assets.
- mhvnsnt/western-heart releases: Madelyn restored GLB in assets-cdn-v1; Kasumi hits are DOA6 animation bank, not the model.
- mhvnsnt/XXXSL, blend-physics-playground, Physics-sandbox-playground- releases: no matches. XXXSL tree: chun-li-source = Chun-Li Thick rar (rejected, Summer only), kasumi-source = Mustard Kasumi (different maker, not Arhoangel physics Kasumi — not substituted).
- physics-playground-pwa content/models.json, docs/bios/*, docs/all-urls-todo.md, docs/missing-favorites-download-queue.md: recovered the four SmutBase project URLs above.
- SmutBase direct route: Anubis PoW passed (session-pinned), project/mirror pages read, go-link 302 to signed CDN, CDN 403 IP-bound (see above).
- No downloaded code was run. No Quaternius/KayKit/Tripo material used. Nothing paid.
