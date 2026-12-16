# Yeah boy — physics playground inventory (batch B)

- Repo path: `mhvnsnt/physics-playground-pwa examples/yeahboy/yeahboy_phone.glb`
- File: 5,439,332 B, sha256 `1781dbf21b50698b67cfa981257b1a5da307249e842460cc0e8e6804ca7f1e0e`
- Generator: Khronos glTF Blender I/O v5.2.39; extensions: KHR_materials_sheen
- Licence/provenance (models.json): Licence not recorded in repo records — see source record; do not assume a licence
- models.json notes: Phone file landed 2026-11-03 (5,439,332 B, verified live). Existing male — keep only, do not add more males. 31 meshes, 0 images, 1 anim in this file.
- Physics profile: `content/profiles/yeahboy.json` (present in repo)

## Verdict
- Base-default: **PARTIAL** — 31 separate but unnamed meshes; hoodie/shoes/bra/socks are materials. Rich morph set (65 unique incl. Blink/Angry/Smile/Frown). Naming/separation pass owed.
- Statue/Tripo: No. Rigged 74, AnonRigAction clip, breast/butt physics bones. No Tripo/AI-statue markers in file or records.

## Morph targets
- Mesh-level targets: 116 rows, **65 unique names**; primitive-level count 147 (how repo notes count Daldri 117 / Qhala 143).
- By type (unique): body/corrective 8, expression/face 11, other/unnamed 46
- expression/face (11): Thickness, Surprised, Blink, Angry, Eyelashes, EyelashesAlt, Surprised/Sleeping, kinda hot i guess, Smile, Frown, WorriedSmile
- body/corrective (8): Armature, Thickness+, thinner, thinnerbutt, lowerballs1, lowerballs2, Size+, CorrectiveKey
- other/unnamed (46): Key 2, Key 1, AltProportions - Reverted, Key 4, Key 5, Fix, bra, Key 3, Key 6, Key 7, Key 8, Key 9, AltProportions, Hide, Girth+, lashes, joy, Key 10, BetterLineart, CurveFix, boobs, noboobs, Pull-Up, Tear-out, curvefix, Lewd, Shrink, thousand yard stare, :3, :3 - Alt, Worried, toothy, speaking, Yeah!, WiderGrin, Yap, :), :o, Boner, BetterLineartFix, BetterLineartFixAlt, BulgeFix, VisibleBoner, heels, NoToes, Move

## Animations (1)
- AnonRigAction: 1s, 222 channels, 74 target nodes, paths {'translation': 74, 'rotation': 74, 'scale': 74}

## Meshes / parts (31 meshes, 29,426 verts, 28,451 tris)
- Cube.008: 2 prims, 114 verts, 144 tris, morphs 2, materials ['dhead', 'Shine']
- Plane.003: 1 prims, 81 verts, 128 tris, morphs 1, materials ['shadow']
- mesh: 2 prims, 14,421 verts, 9,984 tris, morphs 7, materials ['Body', 'Black']
- Cube.006: 1 prims, 796 verts, 1,024 tris, morphs 6, materials ['Body']
- Cube.007: 1 prims, 849 verts, 1,128 tris, morphs 9, materials ['White']
- Cube.001: 1 prims, 142 verts, 156 tris, morphs 0, materials ['Black']
- mesh.004: 2 prims, 168 verts, 304 tris, morphs 3, materials ['White', 'SocksShine']
- Plane.008: 1 prims, 4 verts, 2 tris, morphs 1, materials ['White']
- Plane: 1 prims, 4 verts, 2 tris, morphs 1, materials ['White']
- Cube: 2 prims, 1,444 verts, 2,606 tris, morphs 4, materials ['Dick', 'dhead']
- Plane.009: 1 prims, 256 verts, 128 tris, morphs 2, materials ['BlackUnlitMaterial']
- Plane.006: 1 prims, 512 verts, 256 tris, morphs 10, materials ['White']
- mesh.001: 1 prims, 1,564 verts, 3,010 tris, morphs 4, materials ['White']
- Cube.003: 1 prims, 262 verts, 336 tris, morphs 2, materials ['White']
- Plane.013: 1 prims, 3,372 verts, 2,272 tris, morphs 0, materials ['outline']
- Sphere.004: 1 prims, 534 verts, 768 tris, morphs 2, materials ['Body']
- Vert: 1 prims, 41 verts, 39 tris, morphs 0, materials ['Body']
- Sphere.001: 1 prims, 59 verts, 48 tris, morphs 2, materials ['Body']
- Sphere.003: 1 prims, 39 verts, 48 tris, morphs 1, materials ['BlackUnlitMaterial']
- Cube.002: 1 prims, 1,317 verts, 2,346 tris, morphs 12, materials ['Hoodie']
- Cube.012: 1 prims, 125 verts, 192 tris, morphs 1, materials ['Hoodie']
- Plane.004: 1 prims, 4 verts, 2 tris, morphs 4, materials ['eyes']
- Plane.016: 1 prims, 1,280 verts, 640 tris, morphs 13, materials ['BlackUnlitMaterial']
- Plane.001: 1 prims, 137 verts, 156 tris, morphs 0, materials ['Body']
- Plane.010: 1 prims, 34 verts, 60 tris, morphs 0, materials ['White']
- Plane.005: 1 prims, 34 verts, 60 tris, morphs 0, materials ['White']
- Cube.011: 1 prims, 98 verts, 144 tris, morphs 2, materials ['dhead']
- Cube.024: 2 prims, 416 verts, 576 tris, morphs 13, materials ['Shoes', 'ShoesLine']
- mesh.003: 1 prims, 420 verts, 360 tris, morphs 4, materials ['White']
- Cube.004: 1 prims, 398 verts, 584 tris, morphs 8, materials ['Bra']
- Plane.002: 2 prims, 501 verts, 948 tris, morphs 2, materials ['Material.002', 'AssistantEmissionGreenMatGlowing']
- Cloth/attire meshes by name: none named
- Hair meshes by name: none named
- Body mesh candidates: none named

## Rig / skins / physics
- Skins: 1 (joints per skin [74]); nodes 107; mesh-node bindings 31
- Physics-bone candidates (unique, excl. thigh/forearm): 4 — Butt.L, Butt.R, breast.L, breast.R
- Physics wiring: profile json above; jiggle/spring behaviour is profile-driven in the PWA, no physics extension in the GLB itself.

## Materials / textures
- Materials (17): dhead, Shine, shadow, Body, Black, White, SocksShine, Dick, BlackUnlitMaterial, outline, Hoodie, eyes, Shoes, ShoesLine, Bra, Material.002, AssistantEmissionGreenMatGlowing
- Images: 0 embedded; textures: 0; image names: 

## Original source vs served GLB
- Licence/source not recorded in repo; web search did not identify the original. Yeah!-Chan (gal) sibling is CC0 as reported. Not paid-only on any evidence; source hunt owed.
