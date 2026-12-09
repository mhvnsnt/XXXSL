# XXXSL Offload Inventory — xxsl-recovery + xxsl-acquisition

Inventory ONLY, generated 2026-12-09 (America/Chicago). No git commands were run; nothing was deleted or moved. All SHA-256 values below were computed with SHA-256 over the file bytes in this session and copied from that output. Sizes are exact bytes plus human-readable. BVH trees: file count + total size + SHA-256 of 3 sample files (first 3 in sorted order), per instructions, instead of hashing every BVH.

Headline discrepancies / notes:
- `sources/`: **147 GLB files found, not 149** (expected 149 in the task brief). Full list in §1.6.
- No `.fbx` and no `.7z` files exist anywhere in either tree (searched case-insensitively).
- `cmu-batch2/` GLBs are derived retarget outputs (2,428 GLBs + 2,437 JSON sidecars), not original archives; they are hashed in full anyway per the brief.
- Recovery top-level loose files (not in a subfolder): `RECOVERY_LEDGER.md` (63,124 B) and `kaykit_split.py` (2,191 B).

## 1. ~/workspace/xxxsl-recovery/

### 1.0 Summary

| path | file count | total size (bytes) | total size | notes |
|---|---:|---:|---|---|
| ~/workspace/xxxsl-recovery/intake-2026-12-06/ | 180 | 7767415374 | 7.23 GiB | Original .rar archives present (mandy, vicki, lucia-hobossy) + loose .blend originals + extracted trees (ext-*) + texture .zip files |
| ~/workspace/xxxsl-recovery/cmu-full/ | 2555 | 4387894972 | 4.09 GiB | BVH tree (original mocap) + 1 original archive mirror.zip; no GLB/blend |
| ~/workspace/xxxsl-recovery/cmu-batch2/ | 4873 | 4273410975 | 3.98 GiB | Extracted/derived tree only: GLB retarget outputs + JSON; no archive, no blend, no BVH |
| ~/workspace/xxxsl-recovery/cmu-batch1/ | 364 | 277485972 | 264.63 MiB | Derived GLB outputs + BVH subset + scripts/reports; no archive |
| ~/workspace/xxxsl-recovery/per-girl-bake/ | 32 | 249111812 | 237.57 MiB | Derived GLB outputs (2) + scripts/logs/JSON; no archive, no blend |
| ~/workspace/xxxsl-recovery/sources/ | 147 | 158439988 | 151.10 MiB | GLB source-asset tree only (147 GLB in subfolders); no archives, no blends |
| ~/workspace/xxxsl-recovery/pilot/ | 21 | 12494446 | 11.92 MiB | 1 original archive (ual_jponzo.zip) + extracted glTF tree + derived GLBs |
| ~/workspace/xxxsl-recovery/morph-layer/ | 2 | 5509931 | 5.25 MiB | 1 original archive (SY200 morphs zip) + ledger .md only |

### 1.1 intake-2026-12-06/ — 180 files, 7767415374 bytes (7.23 GiB)

Largest 15 files:

| path | size (bytes) | size | sha256 | notes |
|---|---:|---|---|---|
| intake-2026-12-06/roku-gifdoozer-unpacked.blend | 1238262865 | 1.15 GiB | 774e17880e7c9d216c9834566f832fa44eb61f8c1adab367d48609f12f876062 | hashed (archive/model type) |
| intake-2026-12-06/ext-lucia-hobossy/Lucia.blend | 1000816501 | 954.45 MiB | 402d1f245f8ec775d4a570443773b5aaa184b99662f4cce971087f8966332c12 | hashed (archive/model type) |
| intake-2026-12-06/ext-vicki/vicki.blend | 744555608 | 710.06 MiB | 461efb0a0455a9f21e57f6e9f138d938802858d02af389a83ce7d7addc195a86 | hashed (archive/model type) |
| intake-2026-12-06/ext-mandy/mandy.blend | 716045448 | 682.87 MiB | d8cb726ce94830a23a51c1ebe462e6a9a5388bffe8842e6a3540d0df0d23535f | hashed (archive/model type) |
| intake-2026-12-06/roku-gifdoozer.blend | 662500365 | 631.81 MiB | e3b9195254d49a3283fbd5b0b0bb5402416aa0c4d4e97c2bd6bafb9e7d54346d | hashed (archive/model type) |
| intake-2026-12-06/ext-mandy/slim_mandy.blend | 595133809 | 567.56 MiB | b96d457e2fb9f301a7d2bbf4e9d5ef441c7e363ebf8222348813c81530386645 | hashed (archive/model type) |
| intake-2026-12-06/lucia-hobossy.rar | 562672552 | 536.61 MiB | c275401f081797f900ae65033529586eb39d20a98e55fc19af5bbaec12bcfe8a | hashed (archive/model type) |
| intake-2026-12-06/vicki.rar | 523652238 | 499.39 MiB | f5b865b388f7dd66d872087c6ce6b95a8a61f57ef43c523cf17f76f07b1ce996 | hashed (archive/model type) |
| intake-2026-12-06/mandy.rar | 496893944 | 473.87 MiB | 2870fd4f71b3ccc538dcd5e6f9210ef85e86cb8877b2d6448a2c747e12dba35e | hashed (archive/model type) |
| intake-2026-12-06/valentina-unpacked.blend | 356217889 | 339.72 MiB | d765324377eeeeda2ed52ebbc2c3f304e553ce7e1e804288501fe2b5fd1aa240 | hashed (archive/model type) |
| intake-2026-12-06/roku-cabot-v2-unpacked.blend | 223669487 | 213.31 MiB | fdb1634c5d0c7dd64a322a5cadf2d972bb9b3f50be3c861dfbcb8a4cdfc82b7b | hashed (archive/model type) |
| intake-2026-12-06/valentina-textures.zip | 176820857 | 168.63 MiB | 402009be090dd2a46848d621ceca95feaf998505cd85be354987282e1b78e421 | hashed (archive/model type) |
| intake-2026-12-06/roku-cabot-v2.blend | 145954540 | 139.19 MiB | 2ca4b410a585bd711cb5fe022af33625e9ba622bc03b9059c3803774d3729a9e | hashed (archive/model type) |
| intake-2026-12-06/valentina.blend | 102237992 | 97.50 MiB | 03ec5b9cf318130857999fa344648977dcbc7ac761cd0de1baf36a9416421749 | hashed (archive/model type) |
| intake-2026-12-06/lucia-sk1p.blend | 99954794 | 95.32 MiB | 9d282418678ab366f24ce6dc1d70173a29b0e288bf3241d76c8f04c61735645f | hashed (archive/model type) |

All archive/model-type files (.zip/.rar/.7z/.blend/.glb/.fbx): **16 files** hashed:

| path | size (bytes) | size | sha256 | notes |
|---|---:|---|---|---|
| intake-2026-12-06/ext-lucia-hobossy/Lucia.blend | 1000816501 | 954.45 MiB | 402d1f245f8ec775d4a570443773b5aaa184b99662f4cce971087f8966332c12 | .blend |
| intake-2026-12-06/ext-mandy/mandy.blend | 716045448 | 682.87 MiB | d8cb726ce94830a23a51c1ebe462e6a9a5388bffe8842e6a3540d0df0d23535f | .blend |
| intake-2026-12-06/ext-mandy/slim_mandy.blend | 595133809 | 567.56 MiB | b96d457e2fb9f301a7d2bbf4e9d5ef441c7e363ebf8222348813c81530386645 | .blend |
| intake-2026-12-06/ext-vicki/vicki.blend | 744555608 | 710.06 MiB | 461efb0a0455a9f21e57f6e9f138d938802858d02af389a83ce7d7addc195a86 | .blend |
| intake-2026-12-06/lucia-hobossy.rar | 562672552 | 536.61 MiB | c275401f081797f900ae65033529586eb39d20a98e55fc19af5bbaec12bcfe8a | original archive |
| intake-2026-12-06/lucia-sk1p-textures.zip | 53460092 | 50.98 MiB | 54a696a8061b4b5746930706706f73248bf16712ba9a6b35ad99e24b18694400 | original archive |
| intake-2026-12-06/lucia-sk1p.blend | 99954794 | 95.32 MiB | 9d282418678ab366f24ce6dc1d70173a29b0e288bf3241d76c8f04c61735645f | .blend |
| intake-2026-12-06/mandy.rar | 496893944 | 473.87 MiB | 2870fd4f71b3ccc538dcd5e6f9210ef85e86cb8877b2d6448a2c747e12dba35e | original archive |
| intake-2026-12-06/roku-cabot-v2-unpacked.blend | 223669487 | 213.31 MiB | fdb1634c5d0c7dd64a322a5cadf2d972bb9b3f50be3c861dfbcb8a4cdfc82b7b | .blend |
| intake-2026-12-06/roku-cabot-v2.blend | 145954540 | 139.19 MiB | 2ca4b410a585bd711cb5fe022af33625e9ba622bc03b9059c3803774d3729a9e | .blend |
| intake-2026-12-06/roku-gifdoozer-unpacked.blend | 1238262865 | 1.15 GiB | 774e17880e7c9d216c9834566f832fa44eb61f8c1adab367d48609f12f876062 | .blend |
| intake-2026-12-06/roku-gifdoozer.blend | 662500365 | 631.81 MiB | e3b9195254d49a3283fbd5b0b0bb5402416aa0c4d4e97c2bd6bafb9e7d54346d | .blend |
| intake-2026-12-06/valentina-textures.zip | 176820857 | 168.63 MiB | 402009be090dd2a46848d621ceca95feaf998505cd85be354987282e1b78e421 | original archive |
| intake-2026-12-06/valentina-unpacked.blend | 356217889 | 339.72 MiB | d765324377eeeeda2ed52ebbc2c3f304e553ce7e1e804288501fe2b5fd1aa240 | .blend |
| intake-2026-12-06/valentina.blend | 102237992 | 97.50 MiB | 03ec5b9cf318130857999fa344648977dcbc7ac761cd0de1baf36a9416421749 | .blend |
| intake-2026-12-06/vicki.rar | 523652238 | 499.39 MiB | f5b865b388f7dd66d872087c6ce6b95a8a61f57ef43c523cf17f76f07b1ce996 | original archive |

### 1.2 cmu-full/ — 2555 files, 4387894972 bytes (4.09 GiB)

Largest 15 files:

| path | size (bytes) | size | sha256 | notes |
|---|---:|---|---|---|
| cmu-full/mirror.zip | 1157149223 | 1.08 GiB | b5f823b6654faaf24c141ad24123851b586dd4f525a4b31a50fe88ee73843694 | hashed (archive/model type) |
| cmu-full/src/data/015/15_05.bvh | 17335595 | 16.53 MiB |  |  |
| cmu-full/src/data/015/15_04.bvh | 17068089 | 16.28 MiB |  |  |
| cmu-full/src/data/015/15_02.bvh | 16547967 | 15.78 MiB |  |  |
| cmu-full/src/data/012/12_04.bvh | 13565781 | 12.94 MiB |  |  |
| cmu-full/src/data/029/29_12.bvh | 11321789 | 10.80 MiB |  |  |
| cmu-full/src/data/030/30_11.bvh | 11242597 | 10.72 MiB |  |  |
| cmu-full/src/data/030/30_12.bvh | 11128229 | 10.61 MiB |  |  |
| cmu-full/src/data/032/32_12.bvh | 11053430 | 10.54 MiB |  |  |
| cmu-full/src/data/029/29_13.bvh | 11049395 | 10.54 MiB |  |  |
| cmu-full/src/data/032/32_11.bvh | 11010471 | 10.50 MiB |  |  |
| cmu-full/src/data/031/31_09.bvh | 11003682 | 10.49 MiB |  |  |
| cmu-full/src/data/031/31_10.bvh | 10275605 | 9.80 MiB |  |  |
| cmu-full/src/data/120/120_19.bvh | 9556690 | 9.11 MiB |  |  |
| cmu-full/src/data/015/15_03.bvh | 9450811 | 9.01 MiB |  |  |

BVH: **2548 files, 3229831313 bytes (3.01 GiB) total**. Sample hashes (first 3 sorted):

| path | size (bytes) | size | sha256 | notes |
|---|---:|---|---|---|
| cmu-full/src/data/001/01_01.bvh | 2073307 | 1.98 MiB | 305cc58cba2314e2686b7207ffb433946d7bbfd0a396ac8110df8f57b54f8481 | BVH sample (of 2548) |
| cmu-full/src/data/001/01_02.bvh | 3292154 | 3.14 MiB | 0086a96afe641d30af6c285e93ccf3bb9bb95630b31f91ee6a761b293219545f | BVH sample (of 2548) |
| cmu-full/src/data/001/01_03.bvh | 3420320 | 3.26 MiB | 54f298c2ce0f833320166a97c5f6b500d07dfc28ac1ba7c0953311df4a1bd1a8 | BVH sample (of 2548) |

All archive/model-type files (.zip/.rar/.7z/.blend/.glb/.fbx): **1 files** hashed:

| path | size (bytes) | size | sha256 | notes |
|---|---:|---|---|---|
| cmu-full/mirror.zip | 1157149223 | 1.08 GiB | b5f823b6654faaf24c141ad24123851b586dd4f525a4b31a50fe88ee73843694 | original archive |

### 1.3 cmu-batch2/ — 4873 files, 4273410975 bytes (3.98 GiB)

Largest 15 files:

| path | size (bytes) | size | sha256 | notes |
|---|---:|---|---|---|
| cmu-batch2/out/cmu_09_12_walk.glb | 2344936 | 2.24 MiB | b09fe0e45a9b12042a6fb3d8b94e2f6f653eca6638a6d78bb088363dbb0db13b | hashed (archive/model type) |
| cmu-batch2/out/cmu_113_29_misc.glb | 2344936 | 2.24 MiB | 6a6a78f513a37c239133368cdc373a43025d7ee96600ead4e4f3f40a3124d3c3 | hashed (archive/model type) |
| cmu-batch2/out/cmu_14_16_misc.glb | 2344936 | 2.24 MiB | 099cfe6e7468747f38bafa0bc40d521c20bc9dea9b39bab471587a1aa84509b4 | hashed (archive/model type) |
| cmu-batch2/out/cmu_15_04_dance.glb | 2344936 | 2.24 MiB | 511ff38769a3097e446b22e9e7d117f423a76cf1b5f26e7ea309999c459a8c15 | hashed (archive/model type) |
| cmu-batch2/out/cmu_26_08_sport.glb | 2344936 | 2.24 MiB | dbd7578eca947244c1d6b87f16747c694c571c88fae9914506303577c941b3be | hashed (archive/model type) |
| cmu-batch2/out/cmu_36_36_walk.glb | 2344936 | 2.24 MiB | e4945bfb7e658cfb2f4c5862660dec44146cfe4f6283110745081b43fc255ed6 | hashed (archive/model type) |
| cmu-batch2/out/cmu_38_04_walk.glb | 2344936 | 2.24 MiB | 98d9c1747532e4a2900ed3cefab7e0ab6d15fd1495ca163f523dee9dc9e7f97c | hashed (archive/model type) |
| cmu-batch2/out/cmu_86_04_punch.glb | 2344936 | 2.24 MiB | b155411fccc7eeb57d7ec4395a9d0ca839d5f127c0584e1e514f957a65083425 | hashed (archive/model type) |
| cmu-batch2/out/cmu_86_09_getup.glb | 2344936 | 2.24 MiB | c0d4db296cf47a847da8897ed26bf116dd3d99dd93118ca53a8f00a529eab7b1 | hashed (archive/model type) |
| cmu-batch2/out/cmu_94_05_dance.glb | 2344936 | 2.24 MiB | 568b2c1e1798c3d3766f8df351f3c5c220e89d22d39c21f713dfab05df890262 | hashed (archive/model type) |
| cmu-batch2/out/cmu_137_21_misc.glb | 2342348 | 2.23 MiB | 6aafe9c360386a9cbe8080dd52c37ef61bdcd2ae8e7bed4ab5e9d5816198849b | hashed (archive/model type) |
| cmu-batch2/out/cmu_13_10_jump.glb | 2342348 | 2.23 MiB | f3712cc0d405ed22faee1aedd308b65cee5d35a0c7f7dec8a5f40a82dcbc9ed0 | hashed (archive/model type) |
| cmu-batch2/out/cmu_15_05_dance.glb | 2342348 | 2.23 MiB | af521a8da12591a8c142456a1ac84325b8ac1dab1ffbd134c7edb3fc354c461b | hashed (archive/model type) |
| cmu-batch2/out/cmu_15_12_dance.glb | 2342348 | 2.23 MiB | 21aac52281c368a6fd5151b5f00ee86d2684897c1edd4ba071284bf2d6904c16 | hashed (archive/model type) |
| cmu-batch2/out/cmu_27_06_sport.glb | 2342348 | 2.23 MiB | 2a201c6f5e528eeca534f87e53420a24fb7839fedf4ed97a1e565ea0d68b0f27 | hashed (archive/model type) |

All archive/model-type files (.zip/.rar/.7z/.blend/.glb/.fbx): **2428 files** hashed:

| path | size (bytes) | size | sha256 | notes |
|---|---:|---|---|---|
| cmu-batch2/out/cmu_01_01_jump.glb | 2290252 | 2.18 MiB | f81ec9500c19b9e4993959f65ecf7827e5780b12156daacd3c67af6c072e4f6a | .glb |
| cmu-batch2/out/cmu_01_02_misc.glb | 2227756 | 2.12 MiB | b0dcf50f3d4b870076d5a8e3ed8a7faf8e4b389cde12fc9a870723b7d12c73db | .glb |
| cmu-batch2/out/cmu_01_03_misc.glb | 2269436 | 2.16 MiB | 7b335ec632a488d450c48a66cc1136a142d9c05e0892c43a93632300f08d48e1 | .glb |
| cmu-batch2/out/cmu_01_04_misc.glb | 2339744 | 2.23 MiB | b114b8faf8d607b8e528d6790a797337d8413df4556ba2b5746a5cd7f1938177 | .glb |
| cmu-batch2/out/cmu_01_06_misc.glb | 2311100 | 2.20 MiB | 43398abbac82ea448497b8c707d4344c2bc1208858c00bd3e661042350380c38 | .glb |
| cmu-batch2/out/cmu_01_07_jump.glb | 2240792 | 2.14 MiB | f4e448109018d36e9503c48f6cf4c53d542070631ab07c928fd9e7f24b8a0bbb | .glb |
| cmu-batch2/out/cmu_01_08_misc.glb | 2227756 | 2.12 MiB | 163a3cd3182524eda09d5a0fd1c07f2bb67479d071760e43c944a0557f658a63 | .glb |
| cmu-batch2/out/cmu_01_09_misc.glb | 2324120 | 2.22 MiB | 8fa25aca13f407e3ae6e889e0bac4ad8c0d8d6f300501be6501dc1acacfc78f9 | .glb |
| cmu-batch2/out/cmu_01_10_misc.glb | 2311100 | 2.20 MiB | d4860eb9e0957ec12b1ee4302644ff95b1b0c1417e50e91e74a9ecbe5b618df9 | .glb |
| cmu-batch2/out/cmu_01_11_jump.glb | 2308496 | 2.20 MiB | a315019e8126b707e373dad4affd788d41ab9a9eedc0aeda34783b096cf9e045 | .glb |
| cmu-batch2/out/cmu_01_12_misc.glb | 2285060 | 2.18 MiB | 3edf05fe7b18c1fd2a44fab6bf1c408b282e686439d481b08d1a383849516708 | .glb |
| cmu-batch2/out/cmu_01_13_jump.glb | 2196508 | 2.09 MiB | 01153d6e8025cfefa15bca4d0a56bf0ec3f78723f081f22e65301d215db5c1a6 | .glb |
| cmu-batch2/out/cmu_01_14_contact.glb | 2313688 | 2.21 MiB | 6d5bd960af8aa4ad4dd816df3d0fdcfffeda38ea41871b5f23b3a5bf9d4a9f24 | .glb |
| cmu-batch2/out/cmu_02_02_walk.glb | 1289988 | 1.23 MiB | eed8dea6889fd9b2d19b178313b58677103f60f7f4183080c1b9d17f12af2c4e | .glb |
| cmu-batch2/out/cmu_02_03_run.glb | 1206612 | 1.15 MiB | 0b96ae598326e3898022804a52c9511fd46c2d8a157bbddef8de97f08a5c7450 | .glb |
| cmu-batch2/out/cmu_02_04_jump.glb | 1410112 | 1.34 MiB | b63ef91379085b97a9b9e5c4a482d36b82898805123c31ab1df4c038d996e273 | .glb |
| cmu-batch2/out/cmu_02_05_punch.glb | 2303288 | 2.20 MiB | f493279c50f8d7c09c1f2247988e3a8e8e22a7d6bf304f0dee8ab730218bd991 | .glb |
| cmu-batch2/out/cmu_02_06_misc.glb | 2259004 | 2.15 MiB | 2af0c686de57953aff6a4eccde4da6064eebd2a724e74b8e4bb00b85b8cfb2a6 | .glb |
| cmu-batch2/out/cmu_02_07_misc.glb | 2266816 | 2.16 MiB | 0ac7e383d5073e96c31cefd0ca9ea45f6561b4d87bd5abc568a126644e1738ea | .glb |
| cmu-batch2/out/cmu_02_08_misc.glb | 2071516 | 1.98 MiB | b97826147670d230df0a67fd9dc4cf66680a16f6a9ba0600bbd5e5805142cfa1 | .glb |
| cmu-batch2/out/cmu_02_09_misc.glb | 1766848 | 1.68 MiB | ac7e036e4c7f6cc21a0bd6c43715ba15980d35139fef4d3c59ea55fa66cb51c1 | .glb |
| cmu-batch2/out/cmu_02_10_misc.glb | 2243380 | 2.14 MiB | ade271dfc1617be1d7ea216c7a253447fcb746e99f7cd177e5fa69492fe40f79 | .glb |
| cmu-batch2/out/cmu_03_01_walk.glb | 1376248 | 1.31 MiB | e5783e0ef5387e9c9b0d592b51855dd8e97df4f83948a6c30455fc316d9bf765 | .glb |
| cmu-batch2/out/cmu_03_02_walk.glb | 1331796 | 1.27 MiB | 53ccc7bec9b0a0955867d7d76fc04d156c83550876997179c91883633e103df1 | .glb |
| cmu-batch2/out/cmu_03_03_walk.glb | 2285060 | 2.18 MiB | b18b71757740ed431fe9b003a1774709fd31256985ba9b9365c910c646a64d3f | .glb |
| cmu-batch2/out/cmu_03_04_walk.glb | 2326724 | 2.22 MiB | de7f5754a421c21c429c4526b75dae55c53076cf72b3bb3ec29f3a2373c2c470 | .glb |
| cmu-batch2/out/cmu_05_01_walk.glb | 1485612 | 1.42 MiB | 43f376c280fd0be478fd1c187e2508a197cbc4073eb8b2edeb838ef3377c6577 | .glb |
| cmu-batch2/out/cmu_05_02_dance.glb | 1826756 | 1.74 MiB | ebadb827ec3af56cb21d902c53721bb9d91f861ddd65744489cfc16823b1fd1c | .glb |
| cmu-batch2/out/cmu_05_03_dance.glb | 1378868 | 1.31 MiB | 937558473b624b4e752bd50fa209b6d9b1dde6884415dee9f1c198d3574851c6 | .glb |
| cmu-batch2/out/cmu_05_04_dance.glb | 1876216 | 1.79 MiB | 57fd3e5b90a6f0316770810ddc96b580d79276c0f3e5966aedfab93700f58b1c | .glb |
| cmu-batch2/out/cmu_05_05_dance.glb | 1691344 | 1.61 MiB | a557f6e65f363e074225eb7c1e842a9524fee282d22ed49e8289d8e3b9c91395 | .glb |
| cmu-batch2/out/cmu_05_06_dance.glb | 1670512 | 1.59 MiB | b705e5938c95fb2b6ea1b863eb5bd111b4f1f670e7b121acf5d342789d8a150d | .glb |
| cmu-batch2/out/cmu_05_07_dance.glb | 1871024 | 1.78 MiB | e60073d619d4f3bba3d5a97f14417e40453254ff0879bf56ddca8557e9077e90 | .glb |
| cmu-batch2/out/cmu_05_08_dance.glb | 1563732 | 1.49 MiB | 8d3ff48d48747ad3f06e2d1447373cfe0b257c61327b94e094f1035d35055ebe | .glb |
| cmu-batch2/out/cmu_05_09_dance.glb | 1839776 | 1.75 MiB | 533e5a9e1cdc70534023d23e078be458e2504824ee901740478756c80cfc2a3c | .glb |
| cmu-batch2/out/cmu_05_10_dance.glb | 1626232 | 1.55 MiB | f6fe159e90aec52c35454891b91190e31db35900e1de0d2d788e7ced7d521c3e | .glb |
| cmu-batch2/out/cmu_05_11_dance.glb | 1480420 | 1.41 MiB | 177094a98bcd9e46e02933db966149e0b9f7e893abb2bbe1dd195843e89d3a45 | .glb |
| cmu-batch2/out/cmu_05_12_dance.glb | 1977772 | 1.89 MiB | e3056e9f6c49f7f68e8b59eda5ddc1d6ed247a9e4ba5abf2529af538c2e757e3 | .glb |
| cmu-batch2/out/cmu_05_13_dance.glb | 1808528 | 1.72 MiB | 44347e65ff7ab54ea6422eed36225799a2ffcfa7c3ee9902152c781179b07265 | .glb |
| cmu-batch2/out/cmu_05_14_dance.glb | 1514272 | 1.44 MiB | 480d6f0de8afceab086c6c774132375693b689b905f3cd701a54cebf957effd2 | .glb |
| cmu-batch2/out/cmu_05_15_dance.glb | 1446556 | 1.38 MiB | 2db738aa91db81a2698851ec6e0770412e0e02ff2c10f49f6ac44c3b270d734e | .glb |
| cmu-batch2/out/cmu_05_16_dance.glb | 1436152 | 1.37 MiB | ed26a7d226c146e479693e190e9d186803c5088da15787562aa0eff5431a7661 | .glb |
| cmu-batch2/out/cmu_05_17_dance.glb | 1774660 | 1.69 MiB | 52804d4730bee82e5a45c835cbd0126d6dcfcf8eee63f383ffe86e53e1a9c8e7 | .glb |
| cmu-batch2/out/cmu_05_18_dance.glb | 2285060 | 2.18 MiB | 1be59e1a575718a4b58ca48bec55e5444302546357ce938d7ace87c4f3d652e0 | .glb |
| cmu-batch2/out/cmu_05_19_dance.glb | 1654888 | 1.58 MiB | 3dd7e82a1aaa8a6e5916c3da5a5ee648c1205c03a006c85c3e5ed6925901188c | .glb |
| cmu-batch2/out/cmu_05_20_dance.glb | 1808528 | 1.72 MiB | d4c55b44d37b3755d41e791e222a5725223021b5917326e660435342e4b06984 | .glb |
| cmu-batch2/out/cmu_06_01_sport.glb | 1417924 | 1.35 MiB | 03e8bc17a58c0c96e4b00c590a3812d3783ec05b70f052e62cbddaaaff74b36c | .glb |
| cmu-batch2/out/cmu_06_02_sport.glb | 1563732 | 1.49 MiB | 64a51aa688f4ce9ee9bf98931c44484866a4a5c24481961032f4e0146c4fc438 | .glb |
| cmu-batch2/out/cmu_06_03_sport.glb | 1438744 | 1.37 MiB | 93515ca3eb4e64450df8bfa7ecb6fa165a81113fabcb78960e43aab39bcd93a9 | .glb |
| cmu-batch2/out/cmu_06_04_sport.glb | 1352812 | 1.29 MiB | 5981a8a29fcaf5bac6268943b9cc95cbaeb6abb6f432ef450a5a4e0c7e043ee4 | .glb |
| cmu-batch2/out/cmu_06_05_sport.glb | 1344804 | 1.28 MiB | 11c0e93b5a8be3dbb92c9068996b24fa6bdd4f923be5d92f52da393decfd49a4 | .glb |
| cmu-batch2/out/cmu_06_06_sport.glb | 1358036 | 1.30 MiB | 2e92b828d88f48e79f3994996f6d0490fc24149544c3711d15160ce83303e1dc | .glb |
| cmu-batch2/out/cmu_06_07_sport.glb | 1469992 | 1.40 MiB | 58d4000d62f796701b05062c174ddddc301a71a3043b0c254a428380eff8962d | .glb |
| cmu-batch2/out/cmu_06_08_sport.glb | 1318780 | 1.26 MiB | 660f015145fd62655a2e74681d8a384d5aa654581e51a8b112e2b44101698f78 | .glb |
| cmu-batch2/out/cmu_06_09_sport.glb | 1289988 | 1.23 MiB | 30fcf0543f60d16320332beca7c2aeb6eefe57557261ca4b81848b6f04795abf | .glb |
| cmu-batch2/out/cmu_06_10_sport.glb | 1818944 | 1.73 MiB | b1353cdbb08ffbdec885466bf292267e4ce3bb40f2442ec865deacc62ff5e5e2 | .glb |
| cmu-batch2/out/cmu_06_11_sport.glb | 1842380 | 1.76 MiB | 8585d6e6a20306e17c8bc44cfc86740c488ac86f7b2b429b242f253117f0d10c | .glb |
| cmu-batch2/out/cmu_06_12_sport.glb | 1891840 | 1.80 MiB | c8793ec8747c3d245e4be658e79b85039c8230704e2a5526de54218ef3233811 | .glb |
| cmu-batch2/out/cmu_06_13_sport.glb | 2256416 | 2.15 MiB | 5df49345e9a764f114d5d3df3f4dcaf37e86b4d553c59837cd397ab2c7719824 | .glb |
| cmu-batch2/out/cmu_06_14_sport.glb | 1407492 | 1.34 MiB | 63243f741d74febdeca64c17ece5a53ebc79f37ee8d83901575f36c20bf97c3b | .glb |
| cmu-batch2/out/cmu_06_15_sport.glb | 1449172 | 1.38 MiB | 27966660820d74f57d8daca0029d845f7142390f213fda8f10a17b8717e19444 | .glb |
| cmu-batch2/out/cmu_07_01_walk.glb | 1300420 | 1.24 MiB | 906add765ac4f61228846fc46e39acd4422f8fbc5e7ed3b354d1adad22086111 | .glb |
| cmu-batch2/out/cmu_07_02_walk.glb | 1308232 | 1.25 MiB | 68a1abfd4a7e914cee13e0806b1be5b09189523f73640a328015f2ed3c1add30 | .glb |
| cmu-batch2/out/cmu_07_03_walk.glb | 1365844 | 1.30 MiB | 1db8b9cf6f91a6a8dc32d6c5131b5956a040442a8fcd574e8be7622d8905e3d3 | .glb |
| cmu-batch2/out/cmu_07_04_walk.glb | 1386680 | 1.32 MiB | 2e6a21a8a2905f785342fd49706c969f92457cc603b624759c697138c193e97d | .glb |
| cmu-batch2/out/cmu_07_05_walk.glb | 1430932 | 1.36 MiB | 0ce525b7bf4e7285991e790c2e5e13f6034c6fd8730d2f7c34b34e926d14ce15 | .glb |
| cmu-batch2/out/cmu_07_06_walk.glb | 1365844 | 1.30 MiB | 9ba846658a6508a7ff0f5b4c15bff874eddceaa43556eee72d97f248ba9435d4 | .glb |
| cmu-batch2/out/cmu_07_07_walk.glb | 1342216 | 1.28 MiB | cacd3fac31409019a501ae8f7920090b4e659f45e8845b7747c2b35373eeeb50 | .glb |
| cmu-batch2/out/cmu_07_08_walk.glb | 1331796 | 1.27 MiB | 19a15dc7ddc577a6d686e3b371bb5f3c66a21220d69e1635ef168480e40ba2f8 | .glb |
| cmu-batch2/out/cmu_07_09_walk.glb | 1295212 | 1.24 MiB | a969e1e916adae289c6d2afde6d52d332a041e016a851309221b3d17f0f443ef | .glb |
| cmu-batch2/out/cmu_07_10_walk.glb | 1289988 | 1.23 MiB | e96b2d747e0eaf5306d8ade84e23121b73a99c1a467b02f551d3d5a03f359410 | .glb |
| cmu-batch2/out/cmu_07_11_walk.glb | 1300420 | 1.24 MiB | d3f67e593b61045e3253d7f8b27780504fe6b142fe61b001faaead942264dcab | .glb |
| cmu-batch2/out/cmu_07_12_walk.glb | 1263964 | 1.21 MiB | 5bf05d83bae9bd6456b037195cae08d61f2b2fa7ae73860b0b089b2547660536 | .glb |
| cmu-batch2/out/cmu_08_01_walk.glb | 1274364 | 1.22 MiB | 374780142d2509beb7edeaf4a1d58f82cc76aae532a97d4cfe7788722f56dcf8 | .glb |
| cmu-batch2/out/cmu_08_02_walk.glb | 1295212 | 1.24 MiB | 02a78d2eef0de4a58190e974cb7ed8b509b1bc88636307eb9d3d6a5318817856 | .glb |
| cmu-batch2/out/cmu_08_03_walk.glb | 1323984 | 1.26 MiB | aac7923f6e15f241880b289aced7f06a8f73c7c265a4fea2283a0ea99599b755 | .glb |
| cmu-batch2/out/cmu_08_04_walk.glb | 1410112 | 1.34 MiB | a5692e3608de4ae73306dc1e49fd20d29fc1e9ce476b683380b5f20f86fe8081 | .glb |
| cmu-batch2/out/cmu_08_05_walk.glb | 1289988 | 1.23 MiB | 6c12415db87d47aae8152406767526131f7af4a65e3d22babedd38e6f20dd6dd | .glb |
| cmu-batch2/out/cmu_08_06_walk.glb | 1287400 | 1.23 MiB | 0c5b32e09b228cbd2517f303f1be619071fbd191624daca0ff9a785eb0a09512 | .glb |
| cmu-batch2/out/cmu_08_07_walk.glb | 1292608 | 1.23 MiB | 6e19dba2ca32ea4218e19f36f2a7cb06f5cfa1176db7e54a93b6dd485f9ae5a1 | .glb |
| cmu-batch2/out/cmu_08_08_walk.glb | 1279588 | 1.22 MiB | 7602c6e1b3fc77ccd143314c0390ffd4d7f723f5dc486ba47ec53e607bc45c77 | .glb |
| cmu-batch2/out/cmu_08_09_walk.glb | 1284796 | 1.23 MiB | 9f064e257f899c7495e68bae0f2801eb61d00edb423efea815352e809d6f61dc | .glb |
| cmu-batch2/out/cmu_08_10_walk.glb | 1274364 | 1.22 MiB | 77b785dd7a1fe8d2ccbd54a0ff3128719029d7bbcddcbe024e0314d97c4b946e | .glb |
| cmu-batch2/out/cmu_08_11_walk.glb | 1339612 | 1.28 MiB | 29703c445c17b63372ee1c56a2a7ee3073ee2c310ee7246427b4c5afa06e6cfa | .glb |
| cmu-batch2/out/cmu_09_01_run.glb | 1190988 | 1.14 MiB | 2f7a85a5af4d94dc8b2bef2606f0cff2039d10b2e4dd983c5064206c6cbfe6fd | .glb |
| cmu-batch2/out/cmu_09_02_run.glb | 1180556 | 1.13 MiB | ce22cc0c23fa5c6325e934e9771563313c178495c71712e295f2be8f74ac8c4b | .glb |
| cmu-batch2/out/cmu_09_03_run.glb | 1177968 | 1.12 MiB | 509ec0f0897aca3c12790d49b8da2391f563546c4ffa28122ede1cad0ab0f664 | .glb |
| cmu-batch2/out/cmu_09_04_run.glb | 1183176 | 1.13 MiB | 0ef85b40282dc21b7845f951f44f1201a218a6dbb5af211c854f4a43cd3ee751 | .glb |
| cmu-batch2/out/cmu_09_05_run.glb | 1188368 | 1.13 MiB | a6e7dab1f597debc0e26a0e4c25e48b941d8be9de7324453b254534b20acbb84 | .glb |
| cmu-batch2/out/cmu_09_06_run.glb | 1185780 | 1.13 MiB | 1e127c8be71b14185ef8e21a7b6aca60ee34c9cb9983a5067a18f24cfb22c47a | .glb |
| cmu-batch2/out/cmu_09_07_run.glb | 1185780 | 1.13 MiB | b97184698be45f553a99e445d9ca4d7294425b4279acf686db73ffce35452096 | .glb |
| cmu-batch2/out/cmu_09_08_run.glb | 1177968 | 1.12 MiB | 3543b2bdb8caa318b1e9ec152ea5e7d9161f3b9f39d642f3ead45eb9613003e5 | .glb |
| cmu-batch2/out/cmu_09_09_run.glb | 1193592 | 1.14 MiB | 452b221fa811108d56e33de13d0d613c6abc71b429a0fcd356ea9c9f41d3bafc | .glb |
| cmu-batch2/out/cmu_09_10_run.glb | 1177968 | 1.12 MiB | a26142348346618a237c278cd94219e8beaa0a3737422ec1c0aa0f5bc8b748e2 | .glb |
| cmu-batch2/out/cmu_09_11_run.glb | 1201404 | 1.15 MiB | 5fe83c572760582e7e57630bec8c32f0eac917ac5eee7086fba2f5a4ba577edd | .glb |
| cmu-batch2/out/cmu_09_12_walk.glb | 2344936 | 2.24 MiB | b09fe0e45a9b12042a6fb3d8b94e2f6f653eca6638a6d78bb088363dbb0db13b | .glb |
| cmu-batch2/out/cmu_102_01_sport.glb | 1274368 | 1.22 MiB | 3bc3b82140d99f062c6f6b621fb347c2057ff8ffaa884a377ee0fe54afde6f60 | .glb |
| cmu-batch2/out/cmu_102_02_sport.glb | 1209216 | 1.15 MiB | 7f7449bf3509385e6bf22655a267e72130e65d90b5a21362826dabae3ee5a537 | .glb |
| cmu-batch2/out/cmu_102_03_sport.glb | 1193592 | 1.14 MiB | 1a2ecf186b78ce2c3f67f4c69fdd03e6829ddcabd03188a4cf88407512d9a23d | .glb |
| cmu-batch2/out/cmu_102_04_sport.glb | 1203992 | 1.15 MiB | 918eb6ed3672d6cca9948dfe6d724e805df0944a9045b708ad3a6c877a157e51 | .glb |
| cmu-batch2/out/cmu_102_05_sport.glb | 1164932 | 1.11 MiB | d798f1ec33f775b087858f1fd9fe9dfd69ba2a07c7b5e3fb311fde841bcd7866 | .glb |
| cmu-batch2/out/cmu_102_06_sport.glb | 1185780 | 1.13 MiB | 1225c06751e2ba9d0ebf9bfae3a28332fb27a56c02e16b9d86af391653bd5870 | .glb |
| cmu-batch2/out/cmu_102_07_sport.glb | 1167552 | 1.11 MiB | 6e826ea8c0fc648e96c28a06da702f97f9530ca22a722428fe8c2625fe239f3d | .glb |
| cmu-batch2/out/cmu_102_08_sport.glb | 1185780 | 1.13 MiB | 8d6ee1a34ecf296f28b53609586a6e4a3fd9437f85b13c53ba3228cfed29db70 | .glb |
| cmu-batch2/out/cmu_102_09_sport.glb | 1125872 | 1.07 MiB | 574d89fcfb373127a62cb155151e0051fe3c5fe621b6245c9132c4f3daa218db | .glb |
| cmu-batch2/out/cmu_102_10_sport.glb | 1157120 | 1.10 MiB | 1e4a4051e73582127b033aa023ef585b6332766f80aaed5f409b5771fdf18135 | .glb |
| cmu-batch2/out/cmu_102_12_sport.glb | 1206612 | 1.15 MiB | 3aa5e3f80ee74d345bee17eecf0226e4d2005a7767dae1aa69fa9c58da792eab | .glb |
| cmu-batch2/out/cmu_102_13_sport.glb | 1193592 | 1.14 MiB | 76fee3dcb307092bac43021f79dbc45b35444293e1965660db46ffbdade94807 | .glb |
| cmu-batch2/out/cmu_102_14_sport.glb | 1222236 | 1.17 MiB | 8a8b65a69e6f9041a697ddcedf6dddfe0cd9d7d13525b1c667b928792905b40c | .glb |
| cmu-batch2/out/cmu_102_15_sport.glb | 1211804 | 1.16 MiB | 9c6b1c39abe11cc3bccfca76f83a1932ef70bc8798e7bbe1c933570061453b7a | .glb |
| cmu-batch2/out/cmu_102_16_sport.glb | 1232652 | 1.18 MiB | cfd98394ac5a75bea5b446de39363a6337ed5951c8ed390dc353d7ff3dcbaa4e | .glb |
| cmu-batch2/out/cmu_102_17_sport.glb | 1209216 | 1.15 MiB | 1003fb22428697447dacaaf4fdd77f2669c9bc53ccc03f55454255671708dffd | .glb |
| cmu-batch2/out/cmu_102_18_sport.glb | 1245672 | 1.19 MiB | fe8112113deeedfa567c3a950b179de190fe2b85719f9411071147477cb34615 | .glb |
| cmu-batch2/out/cmu_102_19_sport.glb | 1243052 | 1.19 MiB | 1dbf4147fccb50a5c47370863de3a14ec97269038546aecb353e8c9c161d032b | .glb |
| cmu-batch2/out/cmu_102_20_sport.glb | 1490840 | 1.42 MiB | f89664ec69ed0c7ef1b96be3106a8f885a6ba3386ed70b106456c7841061a9e7 | .glb |
| cmu-batch2/out/cmu_102_21_sport.glb | 1433552 | 1.37 MiB | 28c8d3183a34972acb5358d14ddd5e4027829af0bf537ab67015dc43360bee85 | .glb |
| cmu-batch2/out/cmu_102_23_sport.glb | 1326592 | 1.27 MiB | 9aeaae148f58777c9dbd42795f9dff9558e510aef165afd449f11f44694fa6b9 | .glb |
| cmu-batch2/out/cmu_102_24_sport.glb | 1308232 | 1.25 MiB | 344c8f6118bfab9c12acbfc5784c5b0d62338755d1634af48741616d47dc793d | .glb |
| cmu-batch2/out/cmu_102_25_sport.glb | 1287400 | 1.23 MiB | aa9ce4b52a754530719e48a0300d4839b27f5cb73a309ca96735debb115d7350 | .glb |
| cmu-batch2/out/cmu_102_26_sport.glb | 1386680 | 1.32 MiB | e9872a5c06c5221636a930b1ec67d4d57613388a3f78b83604b45af6dbb651f6 | .glb |
| cmu-batch2/out/cmu_102_27_sport.glb | 1206612 | 1.15 MiB | ebc647cf65f412ef18a474e479e5413ce98aa6e7e0a596d815a18b6d7745ead4 | .glb |
| cmu-batch2/out/cmu_102_28_sport.glb | 1553336 | 1.48 MiB | 8340313454798d8d4dee856b6474797d52f440409910a4c85d2982b5fcc99730 | .glb |
| cmu-batch2/out/cmu_102_30_sport.glb | 1235240 | 1.18 MiB | 90ff650b0e4dbe5ad13f2135a8b0d3568b786495216696674596453f760b60cb | .glb |
| cmu-batch2/out/cmu_102_31_sport.glb | 1243052 | 1.19 MiB | 62351bb271ab202d82927a93a04c282cb6ad3cd05b9887cd0a6c0e8dac092dfd | .glb |
| cmu-batch2/out/cmu_102_32_sport.glb | 1292608 | 1.23 MiB | 78b829ecf8cddefe970438bea88097b6d5a5029c3bd1f75fe420633305b1b194 | .glb |
| cmu-batch2/out/cmu_102_33_sport.glb | 1237860 | 1.18 MiB | 9c3b741a86bb139fb82fe11f65048f589ffa70d5d00ba8c88aada8818f82555a | .glb |
| cmu-batch2/out/cmu_103_01_misc.glb | 1107268 | 1.06 MiB | 83978bea2338a1d858fe6b67b5cbbf0b9cdbe745f90b3af69b5a99fa9cfcba9e | .glb |
| cmu-batch2/out/cmu_103_02_misc.glb | 2066324 | 1.97 MiB | 85285e14ac4a10211839a3a5b9e2d4d1bc69da2da5b54babc255d8a2df8db17d | .glb |
| cmu-batch2/out/cmu_103_04_dance.glb | 1425740 | 1.36 MiB | f05d508c4a21456457bbbc40ad3def9c20cb77c88e387fe1998195d1ca2964ad | .glb |
| cmu-batch2/out/cmu_103_05_dance.glb | 1451780 | 1.38 MiB | 864df216bf96393cb6c6fe0a03c3b661a4767b0f90c66d485dbd4caaa585b1da | .glb |
| cmu-batch2/out/cmu_103_06_jump.glb | 1358036 | 1.30 MiB | 83c15a90090fcfd153faea167a80bba9ef299e42ad9b4c262b1e99718e204a5a | .glb |
| cmu-batch2/out/cmu_103_07_walk.glb | 1248276 | 1.19 MiB | 833b412b2af1faf4edde27b72001c93cb2dfb97635bc26fee7d7c6fab4ded58a | .glb |
| cmu-batch2/out/cmu_104_02_fall.glb | 1670516 | 1.59 MiB | bf9382ca9efcdc0d6e6b5cf8b3c588f60e10278f3347cf16ae041bbb2b924198 | .glb |
| cmu-batch2/out/cmu_104_03_fall.glb | 2149640 | 2.05 MiB | e2fe393acc9a0ff702071c9d316f60c8d4dbd4ce2bcf5d4d486899d208c0a4cd | .glb |
| cmu-batch2/out/cmu_104_04_misc.glb | 1224840 | 1.17 MiB | c38ab743d54d9bf8e99b2abc75f17a26f64795df85aecf37a8fddb32e6b99cf7 | .glb |
| cmu-batch2/out/cmu_104_05_misc.glb | 1412720 | 1.35 MiB | 6d1207209803ac8b19e4dba49bf87a101f0e3915b8f3794119fc867b1951581c | .glb |
| cmu-batch2/out/cmu_104_06_misc.glb | 1313556 | 1.25 MiB | 5f20701bfec6fbfb79311f243226e8f7c97deec940cf75e0d6d4a5c1c1ed7e95 | .glb |
| cmu-batch2/out/cmu_104_07_misc.glb | 2295476 | 2.19 MiB | 4f15f03fc9ef1617ca02fe8e9de590d2df3a0ccbfa90b0a117b957e61990132b | .glb |
| cmu-batch2/out/cmu_104_08_misc.glb | 1300420 | 1.24 MiB | 48f13c416cfaafbde4d306e495f0d2b0f77d8a515d349e6d3796ec47b5edcab5 | .glb |
| cmu-batch2/out/cmu_104_09_misc.glb | 1321368 | 1.26 MiB | a22daaf03de1663f733c1773477d1940c16d46472e514088444e6805a40dc3e7 | .glb |
| cmu-batch2/out/cmu_104_10_misc.glb | 1313556 | 1.25 MiB | 236412630ce7bc653443f61ff5dd92b66b0ed13b88e7e7ef299572f9afb3de26 | .glb |
| cmu-batch2/out/cmu_104_11_walk.glb | 1446556 | 1.38 MiB | 2555e973e8e6864a7c7290c301c415c141716e50293b965dfd8179da00210535 | .glb |
| cmu-batch2/out/cmu_104_12_walk.glb | 1368436 | 1.31 MiB | 3f61d06aab63456df60dce4459013aef2c3836e926b1b5b175b3a4f92ca32bdc | .glb |
| cmu-batch2/out/cmu_104_14_walk.glb | 1555924 | 1.48 MiB | 2072a4c887c5028533b83bd50dcf8da69de1e372ad7cf4489773b5396631ad43 | .glb |
| cmu-batch2/out/cmu_104_15_misc.glb | 1230048 | 1.17 MiB | 3c27f992ee201ffcb1cbe44a8db646c07dfd48ca729660bd245a9542d9eb8a9e | .glb |
| cmu-batch2/out/cmu_104_16_walk.glb | 1308232 | 1.25 MiB | 20c53016efb08d030530426ad5882381276ca41809a03a74d6ec52c2cf7df1c9 | .glb |
| cmu-batch2/out/cmu_104_17_misc.glb | 1397096 | 1.33 MiB | fa57a3fb3811bc3412fc2d023f5cf7af44cb2785fa3cbd2063b9d32c2a27444f | .glb |
| cmu-batch2/out/cmu_104_19_walk.glb | 1693952 | 1.62 MiB | 5b2eeb9101daf089e9f63056a3e5fe2fc950ab3b7ebabb97e8035f03a68d52df | .glb |
| cmu-batch2/out/cmu_104_20_misc.glb | 1550732 | 1.48 MiB | f9e2bc8f1219a5988653abe28e415cd083ff6dbddff7506d08b9303b52d2065b | .glb |
| cmu-batch2/out/cmu_104_21_misc.glb | 1602796 | 1.53 MiB | afbcd2c1aa32d78531551efd00297e9c1797797c3fc24166fcecb16333d5c275 | .glb |
| cmu-batch2/out/cmu_104_22_walk.glb | 2292872 | 2.19 MiB | 825849d8539f1ef5a24e16e8a69b8e93491663357ecf85e28723765310f590b9 | .glb |
| cmu-batch2/out/cmu_104_23_misc.glb | 2290256 | 2.18 MiB | 26f34294ed466d103481b89a2698fd22c52e42ded1fbb55b9899d7142b345401 | .glb |
| cmu-batch2/out/cmu_104_24_misc.glb | 2329316 | 2.22 MiB | 15232eb23785545e115b4a6492b5f22dc0116355874042a86637dab935180a84 | .glb |
| cmu-batch2/out/cmu_104_25_misc.glb | 2160068 | 2.06 MiB | 98a605d8194f672500ad704cfdc681d4ffa6df13afce18cc74f502d93fecf5a4 | .glb |
| cmu-batch2/out/cmu_104_26_misc.glb | 1811132 | 1.73 MiB | abde6f5ff408d8115ba1ac9ec3960d21c6d84e863f4b478350dddf724f4b3c9f | .glb |
| cmu-batch2/out/cmu_104_27_walk.glb | 2152256 | 2.05 MiB | ad466581041185b374f39bd7116eedd83c31678f3f7f4792704b3b5defcd3a51 | .glb |
| cmu-batch2/out/cmu_104_28_walk.glb | 1464800 | 1.40 MiB | 34d14474a94205676e65c810be7e7675cdee31c6a2b68e72c398863e342036e1 | .glb |
| cmu-batch2/out/cmu_104_29_walk.glb | 1407496 | 1.34 MiB | 56230df077cf6624304c40938bb1abc29857a01d1aa189f458fdc5f28726be3a | .glb |
| cmu-batch2/out/cmu_104_30_walk.glb | 1982996 | 1.89 MiB | d9f691f66152a66caae177a06135be4c8a2675c1357306e11ce015fc8ee84c0d | .glb |
| cmu-batch2/out/cmu_104_31_misc.glb | 1933520 | 1.84 MiB | f02ea8c14679f97c8d054165966e9ec012c1d0ddd255295a49a5426af137798c | .glb |
| cmu-batch2/out/cmu_104_32_walk.glb | 2113196 | 2.02 MiB | a8430c702b93fdf165c400c95161074441788afffd01a648cf5d5e532f3da1b2 | .glb |
| cmu-batch2/out/cmu_104_33_misc.glb | 2063708 | 1.97 MiB | e3fbd509ec8b9ab3b335e5d4db667ff57a044bb4651538f6bda7ac396f4bc760 | .glb |
| cmu-batch2/out/cmu_104_34_misc.glb | 1821532 | 1.74 MiB | 64233721cc4ef5b9cda943ba9bb49907a3582e1b5cbeb1397c81d18e59916abb | .glb |
| cmu-batch2/out/cmu_104_35_walk.glb | 1795508 | 1.71 MiB | 31432ec81572afe71d181575d0026c0c750d018ba88612eb23702f9af3042fd1 | .glb |
| cmu-batch2/out/cmu_104_36_walk.glb | 2300684 | 2.19 MiB | e4ad5ec58afe7d9c19faf89de8910fd1dff473cbb869c18a643da01b17bd0778 | .glb |
| cmu-batch2/out/cmu_104_37_misc.glb | 1193592 | 1.14 MiB | 3d8bd0eb172ef5eb7e614185f60c917c6440f50dd575a7610a5d88abf0c0b0f3 | .glb |
| cmu-batch2/out/cmu_104_38_misc.glb | 2251196 | 2.15 MiB | 30ccbda7f7f3cdfb7375ad60da1157023a48f337fae15ab8a92628324010c24c | .glb |
| cmu-batch2/out/cmu_104_39_walk.glb | 2290256 | 2.18 MiB | 13bf84f1bdabe0db512d9406ea1f8b7e8c361690523c825772558fe815091436 | .glb |
| cmu-batch2/out/cmu_104_40_misc.glb | 2225168 | 2.12 MiB | 44d9d039ac7cc7a72fc5fd74c56d83688ebb2b8bd4c86f9626b283a5b2f256a3 | .glb |
| cmu-batch2/out/cmu_104_41_walk.glb | 2110576 | 2.01 MiB | 4510513dbbcfb74f0735e43307f45f58a122511b863e509fbd07539333f0d786 | .glb |
| cmu-batch2/out/cmu_104_42_walk.glb | 2230376 | 2.13 MiB | 1ac21aeb90e6d262082b61d14babe76d989244c2bf49e1ef804b2f5af6c6d57d | .glb |
| cmu-batch2/out/cmu_104_43_walk.glb | 2193920 | 2.09 MiB | d988199c7fdb60ccb9f368f2f5d382038f7a44cf9b001a33c37a11ae41f77965 | .glb |
| cmu-batch2/out/cmu_104_44_walk.glb | 1803320 | 1.72 MiB | 37c16501c6667fe3ac344b6fea2847af9541bb55dd13849f9412f92761fe1883 | .glb |
| cmu-batch2/out/cmu_104_45_walk.glb | 2246000 | 2.14 MiB | 244abf67817a69e23bba35fa7c2dd6d64d8daa354692d5b16d429158b2d6f920 | .glb |
| cmu-batch2/out/cmu_104_46_walk.glb | 2303288 | 2.20 MiB | cf886ffd801c26e2f9e37b808902d6914de4c7c93f239ca7f76b39c6c91178b6 | .glb |
| cmu-batch2/out/cmu_104_47_misc.glb | 2199128 | 2.10 MiB | f31b8ba733f6af2bb50cf55f85f6a00a577f7057e56d1a4aa3bb33f9b995dcc8 | .glb |
| cmu-batch2/out/cmu_104_48_misc.glb | 1172744 | 1.12 MiB | bde7d2e83394af2c90321f635479124a7eb3e40eee9d77154b5cef1fd9ebd218 | .glb |
| cmu-batch2/out/cmu_104_49_misc.glb | 2279852 | 2.17 MiB | b6a769d8d93db8b1789bc13790b61ebee0a8891047d94b32ac25781fa5b16f6a | .glb |
| cmu-batch2/out/cmu_104_50_misc.glb | 2287664 | 2.18 MiB | 6db38d405ed52450056f3deadcd2ab206bfbcc35970a15765feb8f363faeafc4 | .glb |
| cmu-batch2/out/cmu_104_51_misc.glb | 1996016 | 1.90 MiB | 44d9c3642077318f9e97fe647017390b665af864c32710dadc29ad2c15813433 | .glb |
| cmu-batch2/out/cmu_104_52_misc.glb | 2272040 | 2.17 MiB | ae71efe6ec9e3829a86b53ee676d8eb3d43d0b172314e1d9c6a90531d18c235e | .glb |
| cmu-batch2/out/cmu_104_53_misc.glb | 1289992 | 1.23 MiB | f712aaabc12bf8a7283505088278fbcea2fc57db9f5eca00e5da697db3d4d363 | .glb |
| cmu-batch2/out/cmu_104_54_misc.glb | 1256152 | 1.20 MiB | 1d88e1d29f5becd7798dde7ec7ba19507fed2445934c1e833254a40a38e5d9a4 | .glb |
| cmu-batch2/out/cmu_104_55_misc.glb | 1423120 | 1.36 MiB | c252b2967fba38e9e742bedb42036be7e78760f43fd71a22045e37514a8dc8ae | .glb |
| cmu-batch2/out/cmu_104_56_misc.glb | 1334404 | 1.27 MiB | 6067b3b27eeb54a73d2297279a2bed73ce19186ee5444aaf3f1c164f383a6cbf | .glb |
| cmu-batch2/out/cmu_104_57_misc.glb | 1344804 | 1.28 MiB | c8f010ddda3dcb570abc76e7c7e4671776fd0b4bedefd2afe2b8aa6785aa900a | .glb |
| cmu-batch2/out/cmu_105_01_walk.glb | 2282444 | 2.18 MiB | e4e2178e7d233571a3e60ff3de69d6179aa22113b0ed108cc5f9edc435a0e714 | .glb |
| cmu-batch2/out/cmu_105_02_walk.glb | 2232980 | 2.13 MiB | 6680c245a3e650caf54b45f9345e50099837200e2fd73d0c9fd329c03aef8156 | .glb |
| cmu-batch2/out/cmu_105_03_walk.glb | 2308496 | 2.20 MiB | 328894b74c6dddef42d1b28fff74e5ffb8a6c0fec9ff88909db331e11e104cdc | .glb |
| cmu-batch2/out/cmu_105_04_misc.glb | 2222564 | 2.12 MiB | 8e62661ed9aa109811abb91148d1ae54dd39eb46f1db2e904207ea1be0ada9d7 | .glb |
| cmu-batch2/out/cmu_105_05_walk.glb | 2266816 | 2.16 MiB | b4a9e627bb22d1060266da08ea6f921d892df8f587b6f183a0baa0e0abb1c81f | .glb |
| cmu-batch2/out/cmu_105_06_misc.glb | 1183176 | 1.13 MiB | a9e4b3f577a2672250379ea351a81398ef62550c99f2ef451f1cf2c4197c58c2 | .glb |
| cmu-batch2/out/cmu_105_07_misc.glb | 2217356 | 2.11 MiB | 7bab5342717a3941679d52cf291414ea7439ed3f1ab79441ac472cf580cd5af4 | .glb |
| cmu-batch2/out/cmu_105_08_misc.glb | 2246000 | 2.14 MiB | 371da0fca765c440f9bb25686db2001116e74ffef2f73da71c6d0ff890b914c0 | .glb |
| cmu-batch2/out/cmu_105_09_walk.glb | 2269436 | 2.16 MiB | 1c0eabaeaa4f4dcc8352d77d5ecdb830dc66522a9ee691f32741858a0232d88b | .glb |
| cmu-batch2/out/cmu_105_10_walk.glb | 2277248 | 2.17 MiB | 9f1ebd1401b31a9de4a2c3ead40ebec512758a0bb70b8382c72caa3c29e6dd7c | .glb |
| cmu-batch2/out/cmu_105_11_walk.glb | 2308496 | 2.20 MiB | 8862a35938f7a13b86b7e96641c1e894df02e26eaebcf5e5cc392f64d4100f40 | .glb |
| cmu-batch2/out/cmu_105_12_walk.glb | 2253812 | 2.15 MiB | d4a8677e27d15d76a6dd4dff4a59ed9ee9e015c4c5ee6c415c7d3530cfbdfb01 | .glb |
| cmu-batch2/out/cmu_105_13_walk.glb | 2196512 | 2.09 MiB | f604a6496cc9af06c16ee78953bb6ecd94629dcffee67b2ee1517700911f0e25 | .glb |
| cmu-batch2/out/cmu_105_14_walk.glb | 2298068 | 2.19 MiB | a8ed38aea2b174f47b996b3d1ae5d51387db655ed36222f9bcb75c2a46f5e2a6 | .glb |
| cmu-batch2/out/cmu_105_15_walk.glb | 2246000 | 2.14 MiB | 23276f714a07471dbb6a8a5528702234baf1dab01b6143d79e31f4e3a524ac16 | .glb |
| cmu-batch2/out/cmu_105_16_misc.glb | 2326724 | 2.22 MiB | ad0f20531eea742a3ee046f50044d203215f73e2e9e253cdb999c4033d0744b9 | .glb |
| cmu-batch2/out/cmu_105_17_walk.glb | 2084552 | 1.99 MiB | 436250ad71ffe9c6ef8554df2821455734a35e3f33c1d00c79c520c97b732291 | .glb |
| cmu-batch2/out/cmu_105_18_walk.glb | 2191316 | 2.09 MiB | d3f8bfc3903a44f505252e8f37932914933c9198f33e1591174ad0d807c6e81d | .glb |
| cmu-batch2/out/cmu_105_19_walk.glb | 2321504 | 2.21 MiB | 402e559c6949674c07c3e3f0a4f51e05715a92011f7e31b2f999c9bb03918f86 | .glb |
| cmu-batch2/out/cmu_105_20_walk.glb | 2300684 | 2.19 MiB | c7abcebb544d837d973e7670a38cbad0a31a610f879e2ae8b3a640f35dcee90a | .glb |
| cmu-batch2/out/cmu_105_21_walk.glb | 2214752 | 2.11 MiB | 06ffecef7fbfac2500628431060ae23f28e1ff5d5bd84e3d7a035aebc6542a90 | .glb |
| cmu-batch2/out/cmu_105_22_walk.glb | 2191316 | 2.09 MiB | 9746ed01d61737ef72ee7561dfea5364f91220e1d38e42d58d18082f82c63dab | .glb |
| cmu-batch2/out/cmu_105_23_walk.glb | 2253812 | 2.15 MiB | fb052e0a8e4e300b3b077287b8f34afaa851a3ff80c7687c01c0ac85d3e9d456 | .glb |
| cmu-batch2/out/cmu_105_24_walk.glb | 2334536 | 2.23 MiB | cd0d22f64730130aa97d5704f3192c42493174b0598c12898d46323566f867e5 | .glb |
| cmu-batch2/out/cmu_105_25_walk.glb | 2261624 | 2.16 MiB | 713e44f195ec36294a74fb36bcab41390934ef43b93c95379504b1526fcd0e7b | .glb |
| cmu-batch2/out/cmu_105_26_walk.glb | 2180888 | 2.08 MiB | 4e5210dc0d0173dc072a722bef555f40e8329dc75d888703fb8551136604ddf4 | .glb |
| cmu-batch2/out/cmu_105_27_walk.glb | 2173076 | 2.07 MiB | 93c46e44319251497e5bfce2999c10d94cd3dea05b48625e342b4af3a21a092a | .glb |
| cmu-batch2/out/cmu_105_28_walk.glb | 2326724 | 2.22 MiB | 9e1d1e81126b3f75ea59008500ceec6a9ee309d26ebb32122c66eddd9461b84f | .glb |
| cmu-batch2/out/cmu_105_29_walk.glb | 2230376 | 2.13 MiB | e16365ae4637e3c3a2c0dd8721475592eeadc6e0b225846e10fbea23d89a1b22 | .glb |
| cmu-batch2/out/cmu_105_30_walk.glb | 2264228 | 2.16 MiB | 788ab4eb117aabdc857eb29cb48a9a66007cb59c95fdb5754fcdb2793328929c | .glb |
| cmu-batch2/out/cmu_105_31_walk.glb | 2134016 | 2.04 MiB | 2df498c26f8dbeb902e01fc8755381126f2bd795c1bbec53dbe2e4ba1be97b81 | .glb |
| cmu-batch2/out/cmu_105_32_walk.glb | 2308496 | 2.20 MiB | f756c1fac714cdec909adff95fcc76952a55e9bde6db6fc6caea20ae59a2621e | .glb |
| cmu-batch2/out/cmu_105_33_walk.glb | 2266816 | 2.16 MiB | 66cd8e2e8596c45738ce164f8d238b52fb6d7949e329c304e2e38d60597cc6d2 | .glb |
| cmu-batch2/out/cmu_105_34_walk.glb | 2246000 | 2.14 MiB | 49a9b46c76c52a68caf842e2f0ad0711bad59406ace59309dec9b412fbb4caba | .glb |
| cmu-batch2/out/cmu_105_35_walk.glb | 2230376 | 2.13 MiB | 90e5b2b0d116096803361ad1d39db886d03a60acbde5a3472d9fd972ad820be8 | .glb |
| cmu-batch2/out/cmu_105_36_walk.glb | 1673104 | 1.60 MiB | 7ec7c4252fb6c803e24e2e5792c8e56cc8bd201e891b489697c9a9a88319c389 | .glb |
| cmu-batch2/out/cmu_105_37_misc.glb | 1300420 | 1.24 MiB | b83a2f33f3de29168c85885679d857bd3cbd1c7d48a590d019966c9c8327c4f5 | .glb |
| cmu-batch2/out/cmu_105_38_misc.glb | 1394492 | 1.33 MiB | e0a00d44799c534c4b8b9e5023329e397d726cf28020320c2b0dd9d13d8b0c48 | .glb |
| cmu-batch2/out/cmu_105_39_jump.glb | 1386680 | 1.32 MiB | 482fad8d9c053d7a018f78b99083e1beab3f3eaff6abd475019e98a1423ef6ec | .glb |
| cmu-batch2/out/cmu_105_40_jump.glb | 1399684 | 1.33 MiB | ba702d580ba1692bb74c3d8e98f13d6e54a9c40fafc91f7d1a6c0d97cee8fc52 | .glb |
| cmu-batch2/out/cmu_105_41_jump.glb | 1423120 | 1.36 MiB | 3a43bf8e0c9149fd8f32b8a1774836e381eaac08c85f178f2cbcd550ca77d425 | .glb |
| cmu-batch2/out/cmu_105_42_jump.glb | 1459592 | 1.39 MiB | 568b93537e51881012b41ed4ad6192a7fc855ee4a5558eede75922d70fc21ad5 | .glb |
| cmu-batch2/out/cmu_105_43_jump.glb | 1243052 | 1.19 MiB | 52e107f9481410d96965b82bff63fca7cce02286aef316d54f07fa47bcd4b554 | .glb |
| cmu-batch2/out/cmu_105_44_jump.glb | 1316176 | 1.26 MiB | 449bed2116f456162eca82bb5f35364f47d6a64c7bdb612122f08c3d37cb3921 | .glb |
| cmu-batch2/out/cmu_105_45_jump.glb | 1336992 | 1.28 MiB | af41d3fa720e399516d27558bac55d6bcbfd1172e0b07caa8290f1d2a2369a81 | .glb |
| cmu-batch2/out/cmu_105_46_jump.glb | 1305616 | 1.25 MiB | 83b1197b4aaf111284a46afdb9a310bc33b1b94ec6f77643ed9cfeace9d9f773 | .glb |
| cmu-batch2/out/cmu_105_47_jump.glb | 1399684 | 1.33 MiB | d4c0bc504da54879e1a8b1ad0864e52bc61c839a491cb2d1e5942b9d6110e67a | .glb |
| cmu-batch2/out/cmu_105_48_jump.glb | 1381472 | 1.32 MiB | edd4e77d1e93de04ca1e512daef990859614ab90dbab2360895996fbd69a8879 | .glb |
| cmu-batch2/out/cmu_105_49_jump.glb | 1410116 | 1.34 MiB | 9328879ddf0ef947245ff1db1264f30f69828ae2001df752076df23161555f81 | .glb |
| cmu-batch2/out/cmu_105_50_jump.glb | 1527296 | 1.46 MiB | 2e35825c707b23b90afaf7fee585ffe60508c7d49b15cb10f544478f45184859 | .glb |
| cmu-batch2/out/cmu_105_51_jump.glb | 1410116 | 1.34 MiB | a2523f3430ad3e2dc2eafe81744b93725ee83faefab423d5ddf034e4a3f15051 | .glb |
| cmu-batch2/out/cmu_105_52_jump.glb | 1425740 | 1.36 MiB | 49cc0822628983fa504459a1f35f460c7f827cbd805b10c1bdc93c18d1272eec | .glb |
| cmu-batch2/out/cmu_105_53_misc.glb | 1456988 | 1.39 MiB | 34e5bbf82df67f9628bf3d2a2c08f69176c438ddbc2ba9b0e88c5fd25af8c45f | .glb |
| cmu-batch2/out/cmu_105_54_misc.glb | 1537712 | 1.47 MiB | 8b057781c74583bef885981a7a255d8f57695a90a67a15a53d80f85d85779025 | .glb |
| cmu-batch2/out/cmu_105_55_misc.glb | 1399684 | 1.33 MiB | 6077ddd90ae4dd3d434ccdeaf35ff54f207ecdc2f34efcc2ec9e2954e55d9dcc | .glb |
| cmu-batch2/out/cmu_105_56_misc.glb | 1420532 | 1.35 MiB | 2b472747124980248b3984b5e3fba7e14cd99acfe328792cfba15255bb94b9d0 | .glb |
| cmu-batch2/out/cmu_105_57_walk.glb | 1860592 | 1.77 MiB | 125cf707213cbd48d2211a4604fb91421d3d9444a74236e4b98f3f5ae3a87049 | .glb |
| cmu-batch2/out/cmu_105_58_misc.glb | 1415308 | 1.35 MiB | 870c15640572bd93ff2c272f55326cdbdf4641b6c32faca8f15b652d05276de8 | .glb |
| cmu-batch2/out/cmu_105_60_misc.glb | 1334404 | 1.27 MiB | 3e708f9d80713dc5088fcbd7f255f483bf91c5d099e16845bedce04366ec15db | .glb |
| cmu-batch2/out/cmu_105_61_misc.glb | 1331800 | 1.27 MiB | 2d60101a7686c8a644f7e15e4623bf2acd52ccc9bf5433c769be607f1e27cb93 | .glb |
| cmu-batch2/out/cmu_105_62_walk.glb | 2298068 | 2.19 MiB | 0e582dea9ae964400346deb4951153472330f5dce42a8788ff1d47c29aca4252 | .glb |
| cmu-batch2/out/cmu_106_01_misc.glb | 1144116 | 1.09 MiB | 6a8ba3597f5b48f1b223f0464a135279fe338b8584fec775fa6f49c6a020cb13 | .glb |
| cmu-batch2/out/cmu_106_02_misc.glb | 1167552 | 1.11 MiB | 41bbfcb3b744cff604a5db9f34e781c888e95345d46db45ba537f7dc0dd032f0 | .glb |
| cmu-batch2/out/cmu_106_03_misc.glb | 1245672 | 1.19 MiB | 506ba4d3d153faaf347d317b9d7b69bd542f5d24fc46357d76106de5d9e27ed1 | .glb |
| cmu-batch2/out/cmu_106_04_misc.glb | 1451780 | 1.38 MiB | acf4225ac94948f7739772e689b5ff823afaa60b9861b16e80005123342916c4 | .glb |
| cmu-batch2/out/cmu_106_05_misc.glb | 1245672 | 1.19 MiB | 9248c5701cd3c50ae464a58ca705acbce12128de404ea21476df07066588cff4 | .glb |
| cmu-batch2/out/cmu_106_06_misc.glb | 1519484 | 1.45 MiB | a31c407f0956c76dd276cff4d8aeb7f51b3d0d4d00997dffde30142998d7e4bf | .glb |
| cmu-batch2/out/cmu_106_07_misc.glb | 1289992 | 1.23 MiB | 206ae303a4929f139ae631fa33747466b05b9f8805904de017e24c11b0ecaf74 | .glb |
| cmu-batch2/out/cmu_106_08_misc.glb | 1310968 | 1.25 MiB | 9f9f0f8d79217804ec37178f81bbd4d13d4f85457c9344fb2dc7e0bb6369f979 | .glb |
| cmu-batch2/out/cmu_106_09_misc.glb | 1248276 | 1.19 MiB | f60f1c954df79c9edc27250d727e7130a0a42ac932571ab06d8d48a307a24068 | .glb |
| cmu-batch2/out/cmu_106_10_misc.glb | 1425740 | 1.36 MiB | d8bff6b9b08e904ce264b6961390e32538397ef8f3b429c3fab0dc84f4cc1cd5 | .glb |
| cmu-batch2/out/cmu_106_11_misc.glb | 1542920 | 1.47 MiB | 7200dc7a400d3652a0b0c81cf7623469eb71a5a576c52347c7ba2b6df96b2137 | .glb |
| cmu-batch2/out/cmu_106_12_misc.glb | 1464800 | 1.40 MiB | be13f74e0fe036dc8a01ebb51837e728882bcfc46f8456c36228b686ad684ddc | .glb |
| cmu-batch2/out/cmu_106_13_misc.glb | 1334404 | 1.27 MiB | 72797d3977cf8c0f2667a73f360ccbe1e4bdf45d83ca102e191415d91a6f5017 | .glb |
| cmu-batch2/out/cmu_106_14_misc.glb | 1469992 | 1.40 MiB | 75f3146f91ebdffdbe85e8fdeb5535b4f08d75245ccb0d4667da4e9e4191a671 | .glb |
| cmu-batch2/out/cmu_106_15_misc.glb | 1852780 | 1.77 MiB | b4b015743687942c98c43698fc3b2f0029262164cf8dd9ae2ffe7a04d9fbf3e2 | .glb |
| cmu-batch2/out/cmu_106_16_misc.glb | 1289992 | 1.23 MiB | 6772f26b93e803d2d471d3679d03034d7f3c214ca07001fd7a3253a11d8434da | .glb |
| cmu-batch2/out/cmu_106_17_misc.glb | 1459592 | 1.39 MiB | 67d012fe7a7da2377d94194d4abae673d683e606b85417eda67685d46dbbc655 | .glb |
| cmu-batch2/out/cmu_106_18_misc.glb | 1347424 | 1.29 MiB | 3eae531d6e18a52b5a44f90f83038231ffdc276a05941b9b96a937ce8d0030a8 | .glb |
| cmu-batch2/out/cmu_106_19_misc.glb | 1871024 | 1.78 MiB | c422045f11bc1604bc5383677a0b09025e683e7a045f628cc3578df5ecf5f128 | .glb |
| cmu-batch2/out/cmu_106_20_misc.glb | 1592396 | 1.52 MiB | d392e91b4529596d6c031cb10716711e2c4b05cb85cb7f195974404189f68a6c | .glb |
| cmu-batch2/out/cmu_106_21_misc.glb | 1271776 | 1.21 MiB | 77b15cfa26a6535ed3615d442472f5a1380d88d239ba5115e83710834b7a2982 | .glb |
| cmu-batch2/out/cmu_106_22_misc.glb | 1224840 | 1.17 MiB | e1f6fcd10ae43d567e1d545de20a37263c00899c44ae317f7f17836b35dd714a | .glb |
| cmu-batch2/out/cmu_106_23_misc.glb | 1261360 | 1.20 MiB | 58579092d7777dd9adb7ed30ce43d929a14469803d1969f6df8c382ecc051f2f | .glb |
| cmu-batch2/out/cmu_106_24_misc.glb | 1263964 | 1.21 MiB | c3c4438c8487c162081aff414f19e6062c7730ce0f4aa276688fab83f33dfa0f | .glb |
| cmu-batch2/out/cmu_106_25_misc.glb | 1496048 | 1.43 MiB | 186e7be61a0f3f695984d3f5ace39821e58a5ef01addebcb16af474cb925fa58 | .glb |
| cmu-batch2/out/cmu_106_26_misc.glb | 1355432 | 1.29 MiB | ba9c4b3d1864e02167c5188ed3901d1becbb2899f0fa94c02448b1398b693edb | .glb |
| cmu-batch2/out/cmu_106_27_misc.glb | 1456988 | 1.39 MiB | e33487c9006cda555912c0c1aceca801a3b03e26aef84668dd052bfa796efa71 | .glb |
| cmu-batch2/out/cmu_106_28_misc.glb | 1326592 | 1.27 MiB | de3a7a149ccc87d768ad5affb23bc4e8004821a46985d6adc0a25c60887c8388 | .glb |
| cmu-batch2/out/cmu_106_29_misc.glb | 1855400 | 1.77 MiB | 94c09aa35c911063eeb10342e1bd045c1fc66019ea7584c72a4b5ac28898da02 | .glb |
| cmu-batch2/out/cmu_106_30_misc.glb | 1563736 | 1.49 MiB | b89f319615b531e577d127bbeb765fb6a7b411889bc578f2242a0437de4fa9d6 | .glb |
| cmu-batch2/out/cmu_106_31_misc.glb | 1532488 | 1.46 MiB | ef1aa4a2b08ac888de96fc77703b495410b0cdfdff7410e4a3f58f6c053463db | .glb |
| cmu-batch2/out/cmu_106_32_misc.glb | 1673104 | 1.60 MiB | 6b07acdce00f2e4cbd9545f630e2991e480996b35b8a06f883a388ec03e2eb0b | .glb |
| cmu-batch2/out/cmu_106_33_misc.glb | 1785092 | 1.70 MiB | a22120deaf1fad5e43fcbab79652be830cf1da35f3fbd06dc11f12700ac7dac0 | .glb |
| cmu-batch2/out/cmu_106_34_misc.glb | 1300420 | 1.24 MiB | cbdc82dd0e453e002461bdd9fc2841fde7e28d6ac881dadd18c7b32f40c002df | .glb |
| cmu-batch2/out/cmu_107_01_walk.glb | 1441364 | 1.37 MiB | 2977f1c4a02ee4cdbad12643c5ad5c16894071109661b2e8e665636d878d9c63 | .glb |
| cmu-batch2/out/cmu_107_02_walk.glb | 1542920 | 1.47 MiB | c334330c874ec2ebf3696a8e9796b77b5531b42241039062a5639d8a92faf7b5 | .glb |
| cmu-batch2/out/cmu_107_03_walk.glb | 1428344 | 1.36 MiB | 9ed3b8ff048bfb97a902d3df4bb4bd3c43daa29169c7c42e20c5a82b7a73a001 | .glb |
| cmu-batch2/out/cmu_107_04_walk.glb | 1378868 | 1.31 MiB | 2c696eb832ce78b4e06339d877cb9d8c2799a54e6de33e294d01ade6126c1a64 | .glb |
| cmu-batch2/out/cmu_107_05_walk.glb | 1376248 | 1.31 MiB | b6bb754f28e96e88370fdf64fd7d9f07aafdf3fc108a84c0d6d9343c8aee2a19 | .glb |
| cmu-batch2/out/cmu_107_06_walk.glb | 1334404 | 1.27 MiB | f1cc8d83f9fb7f488b38bc35b2115b3885ae0d763182cf7aab499ee8c6b55307 | .glb |
| cmu-batch2/out/cmu_107_07_walk.glb | 1430932 | 1.36 MiB | 5a1cd87d1f01de48904dd9e406dda816ec23ab5b6343aabaffc307ce46e4409b | .glb |
| cmu-batch2/out/cmu_107_08_walk.glb | 1634044 | 1.56 MiB | f3c5106fd7313e7a1250e86ad16ed24a8f3c0183c3d2a51b41cd9f2d49f0c7fd | .glb |
| cmu-batch2/out/cmu_107_09_walk.glb | 1503860 | 1.43 MiB | a2a40c229cf80c272dcd391294df7c8fd57379cbb91d49c50669ccd1382b49c6 | .glb |
| cmu-batch2/out/cmu_107_10_walk.glb | 1464800 | 1.40 MiB | 950af7035b91f237ac9a75d4213b3efd5d945c34f08a242edd929c60eaf3cc43 | .glb |
| cmu-batch2/out/cmu_107_11_walk.glb | 1485616 | 1.42 MiB | 748f3c4dbaea4697c4797fe1073759fc44a63c389a16f59b180583edbf7fb750 | .glb |
| cmu-batch2/out/cmu_107_12_walk.glb | 1261360 | 1.20 MiB | 86b299a03fd33e58b95bfc61f53ce363cf0d40235559aabd10243bc0099dfade | .glb |
| cmu-batch2/out/cmu_107_13_walk.glb | 1235240 | 1.18 MiB | 3f4d8288385aecd9f3897662d4fcc610a1fe367fe8f1dc3f2471b6c950d5b28a | .glb |
| cmu-batch2/out/cmu_107_14_walk.glb | 1384060 | 1.32 MiB | 7aa0a8a06b123161d38bc4764f42c7050311da3e19e0aaba118621b71071301e | .glb |
| cmu-batch2/out/cmu_108_01_walk.glb | 1566356 | 1.49 MiB | b5b981241cb087d42f7019e37f7349521f39d309f68054080bf7cd4beec91dab | .glb |
| cmu-batch2/out/cmu_108_02_walk.glb | 1839776 | 1.75 MiB | 80f2ae501d49ceecd7cb0ad9c387481ac805b308083b727855502b0e96c3f411 | .glb |
| cmu-batch2/out/cmu_108_03_walk.glb | 1894460 | 1.81 MiB | 60e7f9604cba368d9dbbc038ea5757e30e3fdf207a31de13f8d96a67ae0131f4 | .glb |
| cmu-batch2/out/cmu_108_04_walk.glb | 1214424 | 1.16 MiB | c2ad5a914a518a423363eae2d4cfdefa9962fc9d836bcdaf85a58c35573c1e05 | .glb |
| cmu-batch2/out/cmu_108_05_walk.glb | 1214424 | 1.16 MiB | 8d567898e7e6ef408d040dd0d8e07fa1c5f480c97c2794ff9fff19caacb3cea0 | .glb |
| cmu-batch2/out/cmu_108_06_walk.glb | 1217028 | 1.16 MiB | 6002c034a0fab13aae371034d8d5f8125acadfbc2d03aa1f3b2caf90d584042a | .glb |
| cmu-batch2/out/cmu_108_07_walk.glb | 1240464 | 1.18 MiB | 1d6d2ecf423f643b320501052472b00b4ffe29e1f4c12f65eb6deb8bfab39411 | .glb |
| cmu-batch2/out/cmu_108_08_walk.glb | 1240464 | 1.18 MiB | 427974e7ee24c5244532b1c3a1e21049d3643852b57fabd5ac0d2adfc6df30e8 | .glb |
| cmu-batch2/out/cmu_108_09_walk.glb | 1258744 | 1.20 MiB | eb2af592fb7d9c871def3966ee22c14697ba3420fa1da2cabb89637762d0f306 | .glb |
| cmu-batch2/out/cmu_108_10_walk.glb | 1250864 | 1.19 MiB | 0c2fe7545326e345e4a190e6384d94860e3bd8f6daf8b3dd32eb26b88a60fcef | .glb |
| cmu-batch2/out/cmu_108_11_walk.glb | 1253484 | 1.20 MiB | 5efd83bf83d474a26260a728028c14a2b4beec0992343aa54b5c37198ebc808e | .glb |
| cmu-batch2/out/cmu_108_12_walk.glb | 1183176 | 1.13 MiB | 7bc712830b7fece2519bbe6dae78402f3746b92ba8072f90d2530daf5a794cba | .glb |
| cmu-batch2/out/cmu_108_13_walk.glb | 1196180 | 1.14 MiB | 4bd236cc7034ac2386dcb01502bcd4e4d8230bcbec9227247fff26e64dbcaae1 | .glb |
| cmu-batch2/out/cmu_108_14_walk.glb | 1209216 | 1.15 MiB | a4b95904f70bdbda6af642bad59d547800373f488b780eb4a69c2d24be6dac38 | .glb |
| cmu-batch2/out/cmu_108_15_walk.glb | 1326592 | 1.27 MiB | 8491741aafa4df9b6d58129aedd11c6bcf837da67ce156bc339cf49f4a77b0db | .glb |
| cmu-batch2/out/cmu_108_16_walk.glb | 1323988 | 1.26 MiB | b7047d235264a1a36a0fb210a45d85faaf8ad5a9bef50a430ffe40a2b0ce38b6 | .glb |
| cmu-batch2/out/cmu_108_17_walk.glb | 1245672 | 1.19 MiB | 7f2b29b46ad53356f4308f4461dda28256ba1031efaa7d4cb4013c53cde63438 | .glb |
| cmu-batch2/out/cmu_108_18_walk.glb | 1256152 | 1.20 MiB | cff136dbd257818bd489ea55dc327e9fa502df5d4e9680f9a173aa14934108fa | .glb |
| cmu-batch2/out/cmu_108_19_walk.glb | 1261360 | 1.20 MiB | 2958a9b8f1fdfed2019d1cbe2566c0c05695b009d7335ecc64558ee54808001f | .glb |
| cmu-batch2/out/cmu_108_20_walk.glb | 1276984 | 1.22 MiB | f6f3ead350d73753c62d5cce82daf9c0c440b6dcdc1b145eee1b392ef3afdc59 | .glb |
| cmu-batch2/out/cmu_108_21_walk.glb | 1417928 | 1.35 MiB | 4622395bb748749736993e85e956687cbe80363baf0b4b68b8cf9bf52ef6e3b7 | .glb |
| cmu-batch2/out/cmu_108_22_walk.glb | 1397096 | 1.33 MiB | 11067936b72f736942f7e8e1eedaa06b0bc0050ba9cc1ebc6f8e2b913d5637be | .glb |
| cmu-batch2/out/cmu_108_23_walk.glb | 1527296 | 1.46 MiB | 49d29f801abd580cd09cd628b4084b9933467248bee157f7e5332da17f5a82d1 | .glb |
| cmu-batch2/out/cmu_108_24_walk.glb | 1441364 | 1.37 MiB | fcc244d85d8c50d2109778dda246c7d71560ed4f8e10f169dd858b630cb4cec3 | .glb |
| cmu-batch2/out/cmu_108_25_walk.glb | 1493428 | 1.42 MiB | 01173794e0a1cebb1e2403f95cc4dd40ba3471049a8cdca87a411b5ae1b99b81 | .glb |
| cmu-batch2/out/cmu_108_26_walk.glb | 1454368 | 1.39 MiB | f68831a15403260c92c9debea8d79f2fd8fb724f16448f1a4e34490f93bf2e8b | .glb |
| cmu-batch2/out/cmu_108_27_walk.glb | 1368436 | 1.31 MiB | 2dce0a9863a07845fe7e6d39b8c14b2ed83553f5442bdfa7df228dbf2e4130fc | .glb |
| cmu-batch2/out/cmu_108_28_walk.glb | 1331800 | 1.27 MiB | aec084887b897f69c7b3423ad15e439a017dc5b432676e07111e815d6087f5bd | .glb |
| cmu-batch2/out/cmu_10_04_sport.glb | 1451776 | 1.38 MiB | c379b13b94934aeddc0d36e04f40d6e1b51dd20deacc032470956e367f41a875 | .glb |
| cmu-batch2/out/cmu_111_01_walk.glb | 1746032 | 1.67 MiB | f625f367634ca93ccd6820ed6aa48699f409d93117be1d84f8e02bccc859ca15 | .glb |
| cmu-batch2/out/cmu_111_02_misc.glb | 1371056 | 1.31 MiB | 95e57336d5a9a7dadc49e7441f7585d6fe68ae3ec7903f11f22c917bfa00eaf1 | .glb |
| cmu-batch2/out/cmu_111_03_misc.glb | 2087144 | 1.99 MiB | 8e349b54c3394bf845e46269bb23cc07cea334d6ad853d456b5f0333aafc7b90 | .glb |
| cmu-batch2/out/cmu_111_04_misc.glb | 1568960 | 1.50 MiB | ecc9ff9b74db36cfd8f1281576c049f01b1dfe525f32249d535e18aeea4c4ea6 | .glb |
| cmu-batch2/out/cmu_111_06_getup.glb | 2087144 | 1.99 MiB | cd71e5320025ae109d87d928afe3a8feeb7ab6e5e3f1861a0949a70ed2d00c90 | .glb |
| cmu-batch2/out/cmu_111_07_getup.glb | 2123612 | 2.03 MiB | 330beaf1e1127b51d86a3e23d0450091d546ca58b35980d4c41d72fc83c723c9 | .glb |
| cmu-batch2/out/cmu_111_08_getup.glb | 2094956 | 2.00 MiB | 60dc48ea8f8b8cf38d368b59a3157d79cce85ef836cc00514f3cc27dc8d3d9e4 | .glb |
| cmu-batch2/out/cmu_111_09_getup.glb | 1605416 | 1.53 MiB | 2eabc379a606a9d198c37d6b8f080d86496491871bd0e9992f08614d5cde2f6d | .glb |
| cmu-batch2/out/cmu_111_10_getup.glb | 1386680 | 1.32 MiB | b115da53a670acdb562c6afbd036c843f321ef476062af11ba85ec0d477aaecd | .glb |
| cmu-batch2/out/cmu_111_11_getup.glb | 1467404 | 1.40 MiB | f07fb59a90b93f93d3d6d1dd3967c9928227cfe1c71093eb2e95ef9faebbd210 | .glb |
| cmu-batch2/out/cmu_111_12_misc.glb | 2147048 | 2.05 MiB | 6b75b5999b23cbb9b5ba87e7498d4e9878dfc1ac987fa32222fc3621d3772a57 | .glb |
| cmu-batch2/out/cmu_111_13_walk.glb | 1928312 | 1.84 MiB | 46d089f32875caffa38f6948465be78f6b3bdc1663dc19cbeebb88fa84bf62b0 | .glb |
| cmu-batch2/out/cmu_111_14_misc.glb | 1933520 | 1.84 MiB | 51e6c2e1adefa1a4b0b0b1ed532c839661204ea40f1da95f96f5d17810459e15 | .glb |
| cmu-batch2/out/cmu_111_15_misc.glb | 1269172 | 1.21 MiB | 6e83287c6b27eac67f44e7e49aae15faea90ef282325e6b0fd4faf46af69a07c | .glb |
| cmu-batch2/out/cmu_111_16_misc.glb | 1376248 | 1.31 MiB | 63ee179e715f64fe3a29696bc446f58ae9ebc6239472a9f06c5012cfa40ce1ca | .glb |
| cmu-batch2/out/cmu_111_17_misc.glb | 1462180 | 1.39 MiB | e3296fe404578d457c7c5b44b31613ceb123f6dd539ca0b33e144ca153f23d16 | .glb |
| cmu-batch2/out/cmu_111_18_misc.glb | 1446556 | 1.38 MiB | 85a9d02f58befa0e963c75777f2db56f1fc1a9c2c38ee4b522384da2876b8e3c | .glb |
| cmu-batch2/out/cmu_111_20_misc.glb | 1785092 | 1.70 MiB | a30549f7c95b5af35008b40c8b144840058b8360269df77d2cf58cb56f58e474 | .glb |
| cmu-batch2/out/cmu_111_21_misc.glb | 2279852 | 2.17 MiB | df9177a3f336ba1cdfcd211c58a3c380f3adbc29695bc85c29ffdf59777bd4d0 | .glb |
| cmu-batch2/out/cmu_111_22_misc.glb | 2282444 | 2.18 MiB | 2ce5064ba31622e10b3ce21594ffb7210035ca1397e8b4f3d9e65d71049806d9 | .glb |
| cmu-batch2/out/cmu_111_23_run.glb | 1829344 | 1.74 MiB | 5e63860a052996e44adcae7147cc933dfeac8bb3f78f79dbf9cd1edc8c302353 | .glb |
| cmu-batch2/out/cmu_111_24_run.glb | 1657480 | 1.58 MiB | ae6928e75f900906c7427e0c6b3c504ad4f04970711a311dc88e78446a802f78 | .glb |
| cmu-batch2/out/cmu_111_25_misc.glb | 1284796 | 1.23 MiB | 4f40385676cfd4878ccbcfd821c8467d0df4ef3ef39d20d5540f0d0e59bbbab6 | .glb |
| cmu-batch2/out/cmu_111_26_walk.glb | 2277248 | 2.17 MiB | 812e6ef4658cfaa24f40c55bf673f8a408101fa1b9b26d27254178fbec80469f | .glb |
| cmu-batch2/out/cmu_111_27_walk.glb | 2040272 | 1.95 MiB | 66b3fbb3bc4b56cf0a39cbf9b0b31e6c6e6f6ec6c89b5f613b1bf8d546292fe7 | .glb |
| cmu-batch2/out/cmu_111_28_misc.glb | 2337128 | 2.23 MiB | ef57ac5e69c4c5d0433dbb3a0e6a046627ee8046b99efa7d94f59692b8c741f4 | .glb |
| cmu-batch2/out/cmu_111_29_misc.glb | 1449176 | 1.38 MiB | efeab62ac7ed48477cb37ce167a167804d0f51ad8bfe15b4097ab31d5b8760ac | .glb |
| cmu-batch2/out/cmu_111_30_misc.glb | 1397096 | 1.33 MiB | 1315bec113d72c77d5f4a98eb81ed3ecf42e30105e61aecd86a0b46ee2201b48 | .glb |
| cmu-batch2/out/cmu_111_31_misc.glb | 2266816 | 2.16 MiB | 682b735c4f054502a8e6567929586eecde2a5ddb30a84705b230ca474b135aa5 | .glb |
| cmu-batch2/out/cmu_111_32_misc.glb | 1581980 | 1.51 MiB | 4a3f7d21911da728b770f820e9f8f75f78d7d6aba9eb9ea184d827fa0c46d6c9 | .glb |
| cmu-batch2/out/cmu_111_34_walk.glb | 2290256 | 2.18 MiB | d2b88f15f5304e856deab475eda0f57f4d37b34a871ae743a0c0a228d4bf6f3a | .glb |
| cmu-batch2/out/cmu_111_35_walk.glb | 2074136 | 1.98 MiB | be18ddf9be30449e23a2ad8fb80b6694e43694128a2dc950d61e65be75f26404 | .glb |
| cmu-batch2/out/cmu_111_36_walk.glb | 2048084 | 1.95 MiB | d07da2cc962c6b5b8a5a8d74b158d786861cbb604cd4306a4b719f753d638dd6 | .glb |
| cmu-batch2/out/cmu_111_37_misc.glb | 1305616 | 1.25 MiB | 11e5c7989ee739e1aea1e04419b2971701d9af2606a5c7e140e160169754f423 | .glb |
| cmu-batch2/out/cmu_111_38_misc.glb | 2240792 | 2.14 MiB | f900a7e6be68ec795761d4264c825eb849c87b64a281cff29ab677a177af292a | .glb |
| cmu-batch2/out/cmu_111_39_misc.glb | 2279852 | 2.17 MiB | aebcde0d30535c52437c9a976fa7dde579ef46578a4a6f6bdcf598b1bc643bd3 | .glb |
| cmu-batch2/out/cmu_111_40_misc.glb | 1295212 | 1.24 MiB | 6afe9270e12a87e1d2bcee87af13abfe1944d1f38758a7d7e5a7683792ce2076 | .glb |
| cmu-batch2/out/cmu_111_41_misc.glb | 2298068 | 2.19 MiB | 8efeb943af346103e3baebd5c5ac8543ccc6bb8736316f060107bb8401aa4735 | .glb |
| cmu-batch2/out/cmu_113_01_walk.glb | 1639268 | 1.56 MiB | 8aea5f4661b4cb7a5e686ec1bc5b76a7bbfa5cabf6ebed8fd8000d4c10155eef | .glb |
| cmu-batch2/out/cmu_113_02_misc.glb | 1438744 | 1.37 MiB | 523a27d3afb85ca142f176fede897782be6c3b3d306bc610c7570f490d708a1f | .glb |
| cmu-batch2/out/cmu_113_03_misc.glb | 1410116 | 1.34 MiB | 4fd72dd54615777af57a5ab1857fb48ae0794576dbdd2de1b9b05565e7b724fc | .glb |
| cmu-batch2/out/cmu_113_05_walk.glb | 2251196 | 2.15 MiB | 9df66f62fd923f0d17e7eb3b19811590dcdcf4f92666d00454dec9d99c0ced03 | .glb |
| cmu-batch2/out/cmu_113_06_walk.glb | 2149640 | 2.05 MiB | f15e8314ce9b72733870ef6b93d703bbb595bf384090e4b775a3229179c1d4b3 | .glb |
| cmu-batch2/out/cmu_113_07_run.glb | 1475216 | 1.41 MiB | ba47fe06db7483c28a0b4d9411e91c0cfac11d388407975b6ebfe020a465aa3b | .glb |
| cmu-batch2/out/cmu_113_08_getup.glb | 2295476 | 2.19 MiB | e59ecf2b00aebf496d4485a81962a9ca5ad08c1ad3b1f52d38bdf131efc67601 | .glb |
| cmu-batch2/out/cmu_113_09_walk.glb | 1876216 | 1.79 MiB | 4797845afae516e47a42e81748e43516bf0e7fc411068566eeb9d6903f9ac044 | .glb |
| cmu-batch2/out/cmu_113_10_walk.glb | 1964768 | 1.87 MiB | 65fc7e4d8f312edb677606cfd9d240ec4686583d803d5ece1a9234edfc1eaec4 | .glb |
| cmu-batch2/out/cmu_113_11_misc.glb | 1276984 | 1.22 MiB | c66b710ce71f81916a1f9a57355a77b8471860b9db185c9b0eabdabc7899ec89 | .glb |
| cmu-batch2/out/cmu_113_12_misc.glb | 1352812 | 1.29 MiB | fc19fb14a741948f73e29ccf8ff918d24ef8e243febfdbe02a17459d68dad819 | .glb |
| cmu-batch2/out/cmu_113_14_misc.glb | 1753844 | 1.67 MiB | 9bb706f6f14eab6ec22a580999312077ff04a41ea48950b3d054be66b6497ceb | .glb |
| cmu-batch2/out/cmu_113_15_getup.glb | 1714784 | 1.64 MiB | 6d8542a2ebe5ee01a54f8bcd51bd8155d15d3685bc74527963d732a79660a03e | .glb |
| cmu-batch2/out/cmu_113_16_misc.glb | 1550732 | 1.48 MiB | 4767082109d3baeb78ae8708ae8749990a20065bb4468be1bcdeb500b22e3aef | .glb |
| cmu-batch2/out/cmu_113_17_walk.glb | 2303288 | 2.20 MiB | 75e7196ada9ab715cb3aeeaf4cf433f130e57aef7a2d9202000065b0029a1ece | .glb |
| cmu-batch2/out/cmu_113_18_walk.glb | 2238188 | 2.13 MiB | c5c43759e28a514edd0061d03d42179d898a255ba569cc4f1a8c248266abf1cf | .glb |
| cmu-batch2/out/cmu_113_19_walk.glb | 1618420 | 1.54 MiB | 6ca83acc5714d43b34440fff2db93cea7f0dfc0d27342620c7115b5cc942f686 | .glb |
| cmu-batch2/out/cmu_113_20_walk.glb | 2037680 | 1.94 MiB | 1974521582e582f76f236f81e63be79534e8a3e85af072f96c4f31c34033f406 | .glb |
| cmu-batch2/out/cmu_113_21_misc.glb | 1985588 | 1.89 MiB | f6a65cf9e2ad0803e45e328a41ac218ae0ddc362093d4e5aa6f43edb6337956e | .glb |
| cmu-batch2/out/cmu_113_22_misc.glb | 1871024 | 1.78 MiB | 4119422afb2c8e49caa5e96f84736950d13ea381c56e0326cdc4e0c62392f2f6 | .glb |
| cmu-batch2/out/cmu_113_23_misc.glb | 1753844 | 1.67 MiB | 1dc376996d94ded0b6a3b3d4a521964e809e2a30bd10f7857205096ab8b9ad26 | .glb |
| cmu-batch2/out/cmu_113_25_walk.glb | 1542920 | 1.47 MiB | f9f9b1ff3f43c763cd07488ae642d53f47e340e95706f05c9a1405c68e2a5f25 | .glb |
| cmu-batch2/out/cmu_113_26_walk.glb | 1951748 | 1.86 MiB | 623da330257696193696246fbc69e4fc2994cf793f32cc6795ce9769a5fb8519 | .glb |
| cmu-batch2/out/cmu_113_27_misc.glb | 1326592 | 1.27 MiB | 1fa12f472922d3457b2bc30c674cb21867f4edf1be6240e31f15351970afc702 | .glb |
| cmu-batch2/out/cmu_113_28_misc.glb | 2316308 | 2.21 MiB | fbe2f1d29aa58fff4213ac6dd2da58ff53a5bea506bb55bd7518babffe43ea45 | .glb |
| cmu-batch2/out/cmu_113_29_misc.glb | 2344936 | 2.24 MiB | 6a6a78f513a37c239133368cdc373a43025d7ee96600ead4e4f3f40a3124d3c3 | .glb |
| cmu-batch2/out/cmu_114_01_misc.glb | 1303024 | 1.24 MiB | 105000e20c604a30072f724fe7958ac2b65f1743463dea7c6655db3025dc1c24 | .glb |
| cmu-batch2/out/cmu_114_02_misc.glb | 2230376 | 2.13 MiB | 46c0c5954c159f5ecd05d9f5640801867f87fcb524df32d500874631a64c412e | .glb |
| cmu-batch2/out/cmu_114_03_misc.glb | 2337128 | 2.23 MiB | 7071548885fbe2e7f6a16eceb82eeec2ee5a0e6a45b0e6487046b71de8ffdbab | .glb |
| cmu-batch2/out/cmu_114_04_misc.glb | 1678328 | 1.60 MiB | 909d8def771aabe89ca855d537934910852a3c47dd3a40b29ec94a78ff878442 | .glb |
| cmu-batch2/out/cmu_114_05_misc.glb | 2277248 | 2.17 MiB | 138fbded78a5f21a1390ece99596da9c381a4ba2e4735ae8798b220fc97417e0 | .glb |
| cmu-batch2/out/cmu_114_06_misc.glb | 1761656 | 1.68 MiB | 89960a8e1890b386239399d8d31c803b3676c346f4c1fc2fc663ff6081f0a076 | .glb |
| cmu-batch2/out/cmu_114_07_walk.glb | 2149640 | 2.05 MiB | 56874c52cabcad90995722a6988dda69bd1ef19dbb8be3c8b67271a2ecce1518 | .glb |
| cmu-batch2/out/cmu_114_08_walk.glb | 2141828 | 2.04 MiB | 010481e30537a50fd7cba69d83fd433258dd03bca6b159433e2287b0d304ab4c | .glb |
| cmu-batch2/out/cmu_114_09_walk.glb | 2282444 | 2.18 MiB | 3d0b7da9560c38ffe9e8da65e3b188793c0b83bb37e82af2b257e0e287d87b24 | .glb |
| cmu-batch2/out/cmu_114_10_misc.glb | 2329316 | 2.22 MiB | 22f5e2e8eee74fa90119237dbb8b3c3808fdcf109d9e09ea07f6d3470e4d119d | .glb |
| cmu-batch2/out/cmu_114_11_misc.glb | 2230376 | 2.13 MiB | 42abee5ea7c7fb56c0faba4918622a27e91d3ba851f78552bf5fed1720516abf | .glb |
| cmu-batch2/out/cmu_114_12_misc.glb | 1826756 | 1.74 MiB | ed8d1e7ee3f011c134de49793e0ad69bb345069bbda5ccca07ba92a2309b3ac9 | .glb |
| cmu-batch2/out/cmu_114_13_walk.glb | 2261624 | 2.16 MiB | f0106290b9b10acfb2413fd86197ae83cfbe5bed9dc51eca25d29cb741f86ae1 | .glb |
| cmu-batch2/out/cmu_114_14_walk.glb | 2269436 | 2.16 MiB | 4256017ea469e7253c69fc363ed5c2a38d07446790052fc8ec1e4e31e69a26fe | .glb |
| cmu-batch2/out/cmu_114_15_walk.glb | 1996016 | 1.90 MiB | cda9d254dba2af7058d0225369c92f8968a6bba65acb9ef1ac8e94e68de301cf | .glb |
| cmu-batch2/out/cmu_114_16_misc.glb | 2219948 | 2.12 MiB | 9afda740962a2fb975158fff3be0971f93e6d3b79c3564ff87c28bbb878a1c70 | .glb |
| cmu-batch2/out/cmu_115_01_misc.glb | 1399684 | 1.33 MiB | 56411eac32a9471f88ac77afd1bd8f53f84b747bb4d6d71718be9ee3efa35155 | .glb |
| cmu-batch2/out/cmu_115_02_misc.glb | 1355432 | 1.29 MiB | d765253f30494d93076c46eb9b3a52e4c64a4ac01a6a1a8a1ef7ac3664ba606a | .glb |
| cmu-batch2/out/cmu_115_03_misc.glb | 1389284 | 1.32 MiB | ca1f93ef96dd488266debcfc2e087c85ce0dc5406652a54602030584ca73acac | .glb |
| cmu-batch2/out/cmu_115_04_misc.glb | 1342216 | 1.28 MiB | f192e8d24b8649b86d8bcb996fddbd517a559aad916da0509bb6ff733eb9ac1a | .glb |
| cmu-batch2/out/cmu_115_05_misc.glb | 1475216 | 1.41 MiB | 39939f4a92db71c7c50c90aeb16f33e9176f6b6f79f73e63214d10f559ece156 | .glb |
| cmu-batch2/out/cmu_115_06_misc.glb | 1326592 | 1.27 MiB | fa63fccfb2d4d06570dd4d62df1dec85b87f4142002ec5e5fe50971e22e88381 | .glb |
| cmu-batch2/out/cmu_115_07_misc.glb | 1365848 | 1.30 MiB | 98b7715cc7676237d76940f933c6409aa66754cf62e2639123e080015e75b7a4 | .glb |
| cmu-batch2/out/cmu_115_08_misc.glb | 1412720 | 1.35 MiB | 26bb8fe5994c460d6856357466f6c36439e95e004a8a1a9b3489dcf4bd81affd | .glb |
| cmu-batch2/out/cmu_115_09_misc.glb | 1355432 | 1.29 MiB | a1edaf543cc1e24e8bb6bf86e9e193611d3d9449f573fd9ec42186ab53b1717e | .glb |
| cmu-batch2/out/cmu_115_10_misc.glb | 1334404 | 1.27 MiB | 740d9090627020f696441f8b68865d5cb8a7a194a29386b30c997c70b63270b9 | .glb |
| cmu-batch2/out/cmu_117_01_misc.glb | 1746032 | 1.67 MiB | ff0929f6f2000007afe6ac62694fba47b34b31de90123a444f99bdaad7ba2538 | .glb |
| cmu-batch2/out/cmu_117_02_misc.glb | 1623644 | 1.55 MiB | 7d9383df17369990f4d26f7ceddb08f6397a218201f114677e67988f17db1207 | .glb |
| cmu-batch2/out/cmu_117_03_misc.glb | 2303288 | 2.20 MiB | d92ccbcd68aae6b565617063da418a8b0b69a2d270d6a3d2c28686ac0a800e18 | .glb |
| cmu-batch2/out/cmu_117_04_misc.glb | 2204324 | 2.10 MiB | 0c1b47fe7721d2e6a54fc867113bfe211b290a0fccf68e43ffbbd524f4b4275d | .glb |
| cmu-batch2/out/cmu_117_05_misc.glb | 2160068 | 2.06 MiB | 4b087ba8529a130a191dd8a084fce8d6d160516347b6b53c166668b46e99f36a | .glb |
| cmu-batch2/out/cmu_117_06_misc.glb | 1714784 | 1.64 MiB | 32642481cb60e0fb10b94d3bfd5b47120bc7f76691c935c4d115ffbaf3e6f0be | .glb |
| cmu-batch2/out/cmu_117_07_misc.glb | 1719976 | 1.64 MiB | 7e39ee0d09d66d3cef7556b09b7e80ade1ddb206777e4976da95c1a9cfd5bea3 | .glb |
| cmu-batch2/out/cmu_117_08_misc.glb | 1756448 | 1.68 MiB | cd0bbe41ed81c073f01ec8bfd36497ba65a61813e63f0b324480c83c3e6d879b | .glb |
| cmu-batch2/out/cmu_117_09_misc.glb | 1258744 | 1.20 MiB | 4735c2463fe6fcf4df997eff6a5dade1d59377be925bca89ff92397addd2c511 | .glb |
| cmu-batch2/out/cmu_117_10_misc.glb | 1600208 | 1.53 MiB | f10813b25d56241d37eb777b2e8e9d1f07398f0bf5f05ad8cf7eb07bcdac2981 | .glb |
| cmu-batch2/out/cmu_117_11_misc.glb | 2269436 | 2.16 MiB | 0410509adabd0b4941b308a986984fa3ab8dc5b105361dcc511c090b75ebfe23 | .glb |
| cmu-batch2/out/cmu_117_12_misc.glb | 2266816 | 2.16 MiB | 64efd2bff4e58c08aec1ff6d6e5c65ae88ce280b8df1625c26af5fa621cf2d74 | .glb |
| cmu-batch2/out/cmu_117_13_misc.glb | 2037680 | 1.94 MiB | 24bd4fba39a841659390857a9e561cd3344f01eaa942774599e4d5c74aa6d0e6 | .glb |
| cmu-batch2/out/cmu_117_14_misc.glb | 2199128 | 2.10 MiB | e67775b31d0799baf8b4bcb85af56d9f983a6ccc9db785a1366241f8053915c8 | .glb |
| cmu-batch2/out/cmu_117_15_misc.glb | 1956956 | 1.87 MiB | c3bd25344c3313d35548f0faf5a3e519ff86e0c27d8f0ae10d0b43f5c80bd592 | .glb |
| cmu-batch2/out/cmu_118_03_jump.glb | 1417928 | 1.35 MiB | 79efabbd3ebb841bc79dc10097d6b2131f9b4e2abedbaaacd3a00c9477706a23 | .glb |
| cmu-batch2/out/cmu_118_04_jump.glb | 1514276 | 1.44 MiB | 789b998d1324705465b68d50655311c152045843436ca11e0e707c453a86df6d | .glb |
| cmu-batch2/out/cmu_118_05_jump.glb | 1555924 | 1.48 MiB | 24ae2e9cbcb0fec3fcf24d69d495d0757a39932fb72a180a12e8399e916495f4 | .glb |
| cmu-batch2/out/cmu_118_06_jump.glb | 1449176 | 1.38 MiB | 9db3864f074bf0c208c554cfb39bb41164f5315464f342cff07ba701a3b8f780 | .glb |
| cmu-batch2/out/cmu_118_07_jump.glb | 1548112 | 1.48 MiB | d1a8f78e5c7b8d3da93057c85cd59d7080e0413ab4edba2da4025799c4944a1f | .glb |
| cmu-batch2/out/cmu_118_08_jump.glb | 1514276 | 1.44 MiB | 10e9f8b181f7e2b0ff58c01e281b438807ba498414559aeabc3e8f5aa0e53d15 | .glb |
| cmu-batch2/out/cmu_118_09_jump.glb | 1407496 | 1.34 MiB | 6d93562c581f244f2af6ebad645047d989f4f0861aeea89ca9d6c9f759d97889 | .glb |
| cmu-batch2/out/cmu_118_10_jump.glb | 1436156 | 1.37 MiB | d0babc5ddee1584227ec2f729f54914fcbc73032a7caf6351d8e4d7291a7a1aa | .glb |
| cmu-batch2/out/cmu_118_11_jump.glb | 1545524 | 1.47 MiB | 6d0e308ae522f47f6d0715a474dce345824c5a6f590cb3caa2dcad1cf51ad677 | .glb |
| cmu-batch2/out/cmu_118_12_jump.glb | 1555924 | 1.48 MiB | 03a241cf856867de549fdd494baceff523318ac35358b67fe6e54020c755ce74 | .glb |
| cmu-batch2/out/cmu_118_13_jump.glb | 1537712 | 1.47 MiB | 5aa308ce069ed8d3fa770e34fc528d75aa3be104d495a191c03cae62c9550329 | .glb |
| cmu-batch2/out/cmu_118_14_jump.glb | 1594984 | 1.52 MiB | 34b52f5fbfdad08a61cb6aaf586a51ce48731fc18ba780bbab8c7db82f4160e2 | .glb |
| cmu-batch2/out/cmu_118_15_jump.glb | 1511672 | 1.44 MiB | afa5393d474717c7f0c43b3a8db1caa91a621bee45759202a4ba33e0cbd70474 | .glb |
| cmu-batch2/out/cmu_118_16_jump.glb | 1527296 | 1.46 MiB | fdf8f4b91ee70e9dad01d77e49408495051b55c64818f3f0c6ec91e8da4ba8b1 | .glb |
| cmu-batch2/out/cmu_118_17_jump.glb | 1516864 | 1.45 MiB | 914a53bf7b6b80ce624c70cb2699c22d5c572dfd9d7241c8ced50fd6343b5a29 | .glb |
| cmu-batch2/out/cmu_118_18_jump.glb | 1480424 | 1.41 MiB | 513acd9c943d1fb77d18db7a5f73ddf45c657f24b3598d1bcc5eea49ffc8d182 | .glb |
| cmu-batch2/out/cmu_118_19_jump.glb | 1493428 | 1.42 MiB | 31716b5bbc840736df47d2d816c1a1c5e244a98c6183ee90b553c54c223b1b9b | .glb |
| cmu-batch2/out/cmu_118_20_jump.glb | 1459592 | 1.39 MiB | 3ea3c3a344dce8eeb081aa56c35709d9c3d33b44a0e5d91efa02be10c81b127c | .glb |
| cmu-batch2/out/cmu_118_21_jump.glb | 1587172 | 1.51 MiB | e88169a04251c3eb052b9d3e1361863b1f03ed3f2190c4db111b443bd4ddbc0f | .glb |
| cmu-batch2/out/cmu_118_22_jump.glb | 1516864 | 1.45 MiB | d65379882007a819a83150368a66c5e04c70d96d59ccea0f6e74839b880aff3b | .glb |
| cmu-batch2/out/cmu_118_23_jump.glb | 1522088 | 1.45 MiB | 772735e7043eef8496a59acdd1ea5d5255e74d53e5de24bb44fd2eb0fbc4e967 | .glb |
| cmu-batch2/out/cmu_118_24_jump.glb | 1555924 | 1.48 MiB | 3b4c7eb89071fe666bed6c323511897d6f539dd75044533fae11b878a03c0fd0 | .glb |
| cmu-batch2/out/cmu_118_25_jump.glb | 1477804 | 1.41 MiB | e1e462343bc14150dab36c581f6e6c3875b64cb9f5acc58ff86b7b48e518eb12 | .glb |
| cmu-batch2/out/cmu_118_26_jump.glb | 1519484 | 1.45 MiB | 2e0f72fd6990ec3da87cd158b1cb0c884a4552ecf8832e48b088d094bf8a5a2e | .glb |
| cmu-batch2/out/cmu_118_27_jump.glb | 1519484 | 1.45 MiB | 69fc20f78e2ce0df223f149af45cb262bf472d2b30e30f1f19a50b28e7c0ba64 | .glb |
| cmu-batch2/out/cmu_118_28_jump.glb | 1548112 | 1.48 MiB | ca8d6f1511d33779f98f337774c636d3a63368f87b9d3122296f5537103148ca | .glb |
| cmu-batch2/out/cmu_118_29_jump.glb | 1475216 | 1.41 MiB | 7b88ff19e2f39777160bf3c96b81e492c04658a13b423932247e7fd3408cd179 | .glb |
| cmu-batch2/out/cmu_118_30_jump.glb | 1631456 | 1.56 MiB | fefa7c05f82c9f82a771882c0def82df78c9d77e1922e65e04f406eb12607627 | .glb |
| cmu-batch2/out/cmu_118_31_misc.glb | 1230048 | 1.17 MiB | 8e3ad5b76f71062cec4587bb766bfcae327a4f51f15475a562345f943655bb8f | .glb |
| cmu-batch2/out/cmu_118_32_misc.glb | 2316308 | 2.21 MiB | ac70bb1c257769be965a8bd455af6b3dd566440e54899297c9d856d04f67b38a | .glb |
| cmu-batch2/out/cmu_11_01_kick.glb | 1483024 | 1.41 MiB | bfd14deec8d7c9102eaefec25a22567a5b3f8b99c8d2bf18e7db649fe0cf5356 | .glb |
| cmu-batch2/out/cmu_120_01_misc.glb | 1889252 | 1.80 MiB | 75c110367242aec90fe5162d12595ba65e76907d960733d2e4c7208c6b9b7874 | .glb |
| cmu-batch2/out/cmu_120_02_misc.glb | 2024648 | 1.93 MiB | e1d5697e3986d46dcb3fffc469369d5a75186155e032eb682bb01c98869ffe7a | .glb |
| cmu-batch2/out/cmu_120_03_misc.glb | 2081948 | 1.99 MiB | 3424c5d3a88b4ff45f5af807d9fbad2b83e6f1e97e7f131c7b5f11ad850c5a5a | .glb |
| cmu-batch2/out/cmu_120_04_misc.glb | 2305880 | 2.20 MiB | dd85635eacb33f23e1805e58ed4d1cb3bcda6094b2013a57943f6a1175e5ecb0 | .glb |
| cmu-batch2/out/cmu_120_08_walk.glb | 1878836 | 1.79 MiB | 2ffe2ff1a6ad19a21fbe19dd6833bb3817e7eb6904a10db674f35c5f860e3b96 | .glb |
| cmu-batch2/out/cmu_120_09_walk.glb | 1925708 | 1.84 MiB | bb54986dcb3c9ca06b09814e7daa11bedb320a9a77a95cc2bcf0835c71481af5 | .glb |
| cmu-batch2/out/cmu_120_10_walk.glb | 1891844 | 1.80 MiB | a49864890d28ca91a9b1a50db5d8205cfbf1b5778e66adb37673ae2f029790cc | .glb |
| cmu-batch2/out/cmu_120_11_walk.glb | 1902272 | 1.81 MiB | d06fb904c39b3763fbbe592a508e7a8fadd6f6a13de57a47550213e59f7be0c9 | .glb |
| cmu-batch2/out/cmu_120_12_walk.glb | 1774660 | 1.69 MiB | f12aca635c563b221283a50eeb9a3745ac608a3f5e493feea1752ceabdfbb778 | .glb |
| cmu-batch2/out/cmu_120_13_walk.glb | 1746032 | 1.67 MiB | 778e1e22a2a20e0933c7b1efbdb384ade0a2c6093dc9346e87a8cb5317c0da15 | .glb |
| cmu-batch2/out/cmu_120_14_walk.glb | 1930904 | 1.84 MiB | 919696219dc91d4d1d93fe963ef94a2b06ad0aae1cd2d1a6ac70e2aba7721286 | .glb |
| cmu-batch2/out/cmu_120_15_misc.glb | 2053304 | 1.96 MiB | b169cabb11fda92862632f518ba21f8402f434c3f782100e71617feaadc4b06c | .glb |
| cmu-batch2/out/cmu_120_16_misc.glb | 2081948 | 1.99 MiB | 5cdec0f6c9fcf0dc9d9fbebc19cdd718dcbc295c2a21e7fd644bd808d10d564e | .glb |
| cmu-batch2/out/cmu_120_17_walk.glb | 1847588 | 1.76 MiB | 6df6a15964eb3987458ea1b8a7ab4c4fa01792c468a1c3db644959654298af69 | .glb |
| cmu-batch2/out/cmu_120_18_walk.glb | 1985588 | 1.89 MiB | b7c22f7a60a81bbf3e2dac6a1fef732e73c92d52fef93b298aa3595980f1c5f9 | .glb |
| cmu-batch2/out/cmu_120_19_walk.glb | 2329316 | 2.22 MiB | a4f4ca8cf86df8bf55308ec20a24b557a4230f9ebc25a9872c2042512c888a8f | .glb |
| cmu-batch2/out/cmu_120_20_walk.glb | 2311100 | 2.20 MiB | c03eacb334e21fbb0be3d377da0859a34c4b1e81b17bd88a1f8475975fb883b2 | .glb |
| cmu-batch2/out/cmu_120_21_misc.glb | 2253812 | 2.15 MiB | 6ecbc3058f7e8f155c8c9270d24b279f54126af42ed1d792537b5c4c2356bb88 | .glb |
| cmu-batch2/out/cmu_120_22_misc.glb | 1956956 | 1.87 MiB | 11690eda8ff44fda8019c17187a914654242f6348c5c630954f930513e57e057 | .glb |
| cmu-batch2/out/cmu_121_01_misc.glb | 1608020 | 1.53 MiB | 3190d7fb16ed2fcc2f1fce9b953138ec5cded95d59456a4e0f92c847582dc3ba | .glb |
| cmu-batch2/out/cmu_121_02_misc.glb | 1602796 | 1.53 MiB | 15d8851fe3b516a4bfa9763b799c64c398e60a9044f031efe0a6baa10b7ca75b | .glb |
| cmu-batch2/out/cmu_121_03_misc.glb | 1670516 | 1.59 MiB | eb383e963d28f7fab096b4eab7ac140ba68089d7841212041f48b9902d1577ad | .glb |
| cmu-batch2/out/cmu_121_04_misc.glb | 1550732 | 1.48 MiB | 480d5546bba18e3365244b0482eda7a20c91b42fb2ce099548205f48acd82b89 | .glb |
| cmu-batch2/out/cmu_121_05_misc.glb | 1428344 | 1.36 MiB | 8f6f2c45c7869b1423b74bed28bd7848bb2d76a5649459c5b0ce1678d498b725 | .glb |
| cmu-batch2/out/cmu_121_06_misc.glb | 1501240 | 1.43 MiB | ddc7cbb45519b1ea2b853c275ff4c592c8cff7b5b37025fd23e6b6855254fbf4 | .glb |
| cmu-batch2/out/cmu_121_07_misc.glb | 1678328 | 1.60 MiB | 4d3d0e20c78cb67bd4bb9c8df4384f3353eaac2830edb5ac84b9ac8ef8f91f92 | .glb |
| cmu-batch2/out/cmu_121_08_misc.glb | 1313556 | 1.25 MiB | 3dd147f56d18441991061d684f895797c82ed67136d40ad01d57b15c9bace379 | .glb |
| cmu-batch2/out/cmu_121_09_misc.glb | 1292608 | 1.23 MiB | 70eb86d07d32cbfe97c76e6f72a81b8b6f3a374e7ff6f05c89632b3f1cda1ee4 | .glb |
| cmu-batch2/out/cmu_121_10_misc.glb | 1096568 | 1.05 MiB | ae7bd2950f21379a543f28eed7c50a7186da80d606e7b7c91f755efd05d1e721 | .glb |
| cmu-batch2/out/cmu_121_11_misc.glb | 1211804 | 1.16 MiB | 96a36d0a9ad75b70c57ea5a88d7a253e99a18fcebf301d54bce1f7f61025483c | .glb |
| cmu-batch2/out/cmu_121_12_misc.glb | 1634044 | 1.56 MiB | a6dedcfcea23bd1c9a986676184e830b1c8d28c8a0357cc6cd755375d0b99b3e | .glb |
| cmu-batch2/out/cmu_121_13_misc.glb | 1699160 | 1.62 MiB | 5e23832ccbf2db8a051e0b682e626a4c0a9372635f046d828dabd82cc2d4d295 | .glb |
| cmu-batch2/out/cmu_121_14_misc.glb | 1641856 | 1.57 MiB | 6d027b2ede82e8082d5e2194cb1de028364e827c73e8df084a900dc3c46fd983 | .glb |
| cmu-batch2/out/cmu_121_15_misc.glb | 1868404 | 1.78 MiB | b3022bb97eab0687cb103da06d8ef410286549502a16bda3430ea0c03153ce57 | .glb |
| cmu-batch2/out/cmu_121_16_misc.glb | 1566356 | 1.49 MiB | 8b54a3eb3a4973d488141a2adbf5f90113e6e7c27da4db457cc556c05d8edfe7 | .glb |
| cmu-batch2/out/cmu_121_17_misc.glb | 1488236 | 1.42 MiB | 05f172e713923f9d48749cba728737b4b6394fc4032c7667021e8c4a4d0a3a9e | .glb |
| cmu-batch2/out/cmu_121_18_misc.glb | 1352812 | 1.29 MiB | 39e0ca9201c856d3b257909cf040ca609140d005a1f7f8d87fc34fed44387594 | .glb |
| cmu-batch2/out/cmu_121_19_misc.glb | 1772072 | 1.69 MiB | 9e74ec99ac4d3c27caba85f20403f25d59a59536bc1fb06c94f219df06dd089b | .glb |
| cmu-batch2/out/cmu_121_20_misc.glb | 2253812 | 2.15 MiB | 6644e968ba6debfa22960cfbfba8806133c83579057287ff79155c45a07ee7b2 | .glb |
| cmu-batch2/out/cmu_121_21_misc.glb | 1977776 | 1.89 MiB | a6c8f7f9d02189de414e4b29a8206abbe5e86dbf246648fa7b80528a94a99c66 | .glb |
| cmu-batch2/out/cmu_121_22_misc.glb | 1545524 | 1.47 MiB | fe154d0f0799d1fbec636652e87b26459d0e37b4f4361a06c5a1743ca3c000be | .glb |
| cmu-batch2/out/cmu_121_23_misc.glb | 1868404 | 1.78 MiB | 6836ce73a4622ff4e20a712ad26f49560561437fa73ef1bd1f8b87a8cc67139c | .glb |
| cmu-batch2/out/cmu_121_24_misc.glb | 1608020 | 1.53 MiB | 8dd118d3f87862375d441db7334c65eaaabd406926e5987f1f811eb78fbd55c6 | .glb |
| cmu-batch2/out/cmu_121_25_misc.glb | 1920500 | 1.83 MiB | ab02db617f9bf6825bb2b937f965da22fdfed8c49cbbf02e5e683ab643a8e5fe | .glb |
| cmu-batch2/out/cmu_121_26_misc.glb | 2027264 | 1.93 MiB | 3a9bf1c42ad18c10c8bd36174f5bcc645988ab00cbd475210234b07865e7c012 | .glb |
| cmu-batch2/out/cmu_121_27_misc.glb | 1891844 | 1.80 MiB | 1fc550a9304d060702ed1f5faa58eb09bd2c9fc13751998bd4b585a73e559168 | .glb |
| cmu-batch2/out/cmu_121_28_misc.glb | 1597604 | 1.52 MiB | 9bb14a728597eb50bd8ca7ce253e1f33b9b45834d9345bf2a5c95fdc2397cfe4 | .glb |
| cmu-batch2/out/cmu_121_29_misc.glb | 2061116 | 1.97 MiB | f59d7cd86a9c5b2c125141070befdbd3d2092d236cdc0b7f49a2df6ce061d10f | .glb |
| cmu-batch2/out/cmu_121_30_misc.glb | 2027264 | 1.93 MiB | b118aac1e867a8f73789220d61f97409eb3e3990532fbe1b8ae8b856f817ece3 | .glb |
| cmu-batch2/out/cmu_121_31_misc.glb | 1733012 | 1.65 MiB | 54f5908350e0206e54cbe13fa1aecbd4e6d5443ee6f55cdcf6a90c41aee5f965 | .glb |
| cmu-batch2/out/cmu_121_32_misc.glb | 1566356 | 1.49 MiB | 4f8dd551abd8e79357bbd604d40240c93dc2cae5c5087c6a211dae99e920dd68 | .glb |
| cmu-batch2/out/cmu_121_33_misc.glb | 1678328 | 1.60 MiB | 2b0d11f7fb49c94809e8db94fa5d01c87f4f3352207b7ef68686fab2bb830c4d | .glb |
| cmu-batch2/out/cmu_121_34_misc.glb | 1641856 | 1.57 MiB | e95fa6f630ee4f3d6a8df6fc0fe28d3f074bfc023a6a6fb6d7bc062dd3cc4d2d | .glb |
| cmu-batch2/out/cmu_121_35_misc.glb | 1548112 | 1.48 MiB | afe3e92696da3949d824a91cd3d66d672cd6ae2604f82b0bcd40865c5790b500 | .glb |
| cmu-batch2/out/cmu_121_36_misc.glb | 1522088 | 1.45 MiB | 519bae5194d570031bfb35cc4db7b362bec75c5c7e1df6792fe6cff2621fa3da | .glb |
| cmu-batch2/out/cmu_122_01_misc.glb | 1506464 | 1.44 MiB | dcd945a6fa4aed86edeb27ceb9cc41c20fccf640a276f6e495e970925fa8dc2e | .glb |
| cmu-batch2/out/cmu_122_02_misc.glb | 1331800 | 1.27 MiB | af7471f8acd086a6040b5a8dbd0c13f0ed55169c985a83ff0ca30b6b8e6f70eb | .glb |
| cmu-batch2/out/cmu_122_03_misc.glb | 1529900 | 1.46 MiB | 731dbf69916bf806889438fa7091400b0a7f577073deab2d92d70b87d31868e9 | .glb |
| cmu-batch2/out/cmu_122_04_misc.glb | 1399684 | 1.33 MiB | 196008944e7321355b52ac49a94a01eac27a46fe5aa52b4911d1d8853e51402e | .glb |
| cmu-batch2/out/cmu_122_05_misc.glb | 1412720 | 1.35 MiB | b29661ff31ed006f3be8007a748331b35395fe9d960e48db5825d54400308a44 | .glb |
| cmu-batch2/out/cmu_122_06_misc.glb | 1355432 | 1.29 MiB | b468da8f442b3211c8c133efa67521d1eaf55d7be52df6c9cfaf9a5e94256ce9 | .glb |
| cmu-batch2/out/cmu_122_07_misc.glb | 1371056 | 1.31 MiB | 665137827d78bbf2b76beafdaec86636c07a1b88e17a3ec649fdd334afa44d79 | .glb |
| cmu-batch2/out/cmu_122_08_misc.glb | 1397096 | 1.33 MiB | a8567574cd33dcec95841ad24d5bd09a70aaf40769e6a89f409492bd28063d1c | .glb |
| cmu-batch2/out/cmu_122_09_misc.glb | 1389284 | 1.32 MiB | d39285229b09443d1ce157638d93fda403a04e68143374bb04b2106dea6f1686 | .glb |
| cmu-batch2/out/cmu_122_10_misc.glb | 1407496 | 1.34 MiB | db7c3767c307ad127d709c798137ac8470f8ea258ff59dba0b82a39bc5d97224 | .glb |
| cmu-batch2/out/cmu_122_11_misc.glb | 1159740 | 1.11 MiB | d89724858fae94b218cce0ddb981f32f438a097ed45165419e65890449430063 | .glb |
| cmu-batch2/out/cmu_122_12_misc.glb | 1425740 | 1.36 MiB | 2f583b5d88e63d418e7d7ed0c3bd3b8061291c9ed0a3d4eb27a7d8f7929e156a | .glb |
| cmu-batch2/out/cmu_122_13_misc.glb | 1425740 | 1.36 MiB | e785bb0a1981550c79bb18e1cd76c75691b7e3ef52c53f2e8c8d9619f663fe20 | .glb |
| cmu-batch2/out/cmu_122_14_misc.glb | 1373660 | 1.31 MiB | db1b87dad3cb2417e5d06742526efc1550a7cc86e7663f35d940438bf46bbe06 | .glb |
| cmu-batch2/out/cmu_122_15_misc.glb | 1436156 | 1.37 MiB | dce1fea024c37d5cdd47e69113f4545ab12ae285648c2a5ae57e311c4fccacdf | .glb |
| cmu-batch2/out/cmu_122_16_misc.glb | 1428344 | 1.36 MiB | de6160a2c67f18b0da4763e134e046a1f1089361ef6bbdc2864c06a4c7149c9c | .glb |
| cmu-batch2/out/cmu_122_17_misc.glb | 1436156 | 1.37 MiB | 1b2c651d8fc9ded18217996a60d9902b8f1bb8c62af30a04953699c3d2040d0a | .glb |
| cmu-batch2/out/cmu_122_18_misc.glb | 1399684 | 1.33 MiB | 4e4760e318a61f3a3313ea67133151201abb9d75152afda01acce2339db9ea7c | .glb |
| cmu-batch2/out/cmu_122_19_misc.glb | 1425740 | 1.36 MiB | 81206fd1f65889da2daf1adb8178e4ad52e0926da773473cedd2deee398c3ead | .glb |
| cmu-batch2/out/cmu_122_20_misc.glb | 1436156 | 1.37 MiB | d127bb83489069f7b759fa34da876b5ede7317f82c7437be55634b3eeb4b1060 | .glb |
| cmu-batch2/out/cmu_122_21_misc.glb | 1433552 | 1.37 MiB | 86f1909d5e31f442863ade533c26ea693efee069dfb810d90fe208c4b557f483 | .glb |
| cmu-batch2/out/cmu_122_22_misc.glb | 2261624 | 2.16 MiB | 94bd8b9188324877741a9d61077b04efaf5afec7977d67888c0fb4b77db049c6 | .glb |
| cmu-batch2/out/cmu_122_23_misc.glb | 1449176 | 1.38 MiB | fda9e17752adedaeaf73234ab0cbc7e497b82d8050e6d88ed6a9e68238e52595 | .glb |
| cmu-batch2/out/cmu_122_24_misc.glb | 1441364 | 1.37 MiB | c81ce043a6da689dd0d9ec81a1ec23387f1eb211dff566dcc713b5156855ffab | .glb |
| cmu-batch2/out/cmu_122_25_misc.glb | 1446556 | 1.38 MiB | 2655cf09481d03926f2125e9985faa91661531c7f5f8cf7bc3d2cc9398f551a0 | .glb |
| cmu-batch2/out/cmu_122_26_misc.glb | 1436156 | 1.37 MiB | f92b6f8cda880b80ddb414e2c64c36b5a9e0cc705169b1d1c87b3d682b4551e7 | .glb |
| cmu-batch2/out/cmu_122_27_misc.glb | 1735600 | 1.66 MiB | c15fc48dc5a0897d2004191748ab3ebbe8275f1322c41b4bdf22abfc53b72f58 | .glb |
| cmu-batch2/out/cmu_122_28_misc.glb | 1701764 | 1.62 MiB | 5facb9415eb74e6f48089ed203c76f4cbe1500348bd2ec7f9195d26a143fdd67 | .glb |
| cmu-batch2/out/cmu_122_29_misc.glb | 1712164 | 1.63 MiB | cc7174ec56302cb067c3bb6088d11a260fa59577845d43e3b6017d8840936d7f | .glb |
| cmu-batch2/out/cmu_122_30_misc.glb | 1751224 | 1.67 MiB | 81cbf46b709bb68305f7299153801851906500afbc71ca3d970dd2188a20f33d | .glb |
| cmu-batch2/out/cmu_122_31_misc.glb | 1704352 | 1.63 MiB | 38b38d2352c2fa2a177fb4424def5146da6b4e6cf791c31f6df0e14123ad081b | .glb |
| cmu-batch2/out/cmu_122_32_misc.glb | 1772072 | 1.69 MiB | 6f1fc132eacc4fd2d0019a5f5caaa7a9cc7fe30737ad08bee687943ee1b03955 | .glb |
| cmu-batch2/out/cmu_122_33_misc.glb | 1936124 | 1.85 MiB | b196e9d1635447e9d8bfb5960b6b0e3bb7e16e650fe3b866a83a629e045caa76 | .glb |
| cmu-batch2/out/cmu_122_34_misc.glb | 1725200 | 1.65 MiB | 472aa4f8e7e03d0eeb310a94a0c492e45ee69f4a7f78e6cf21341907e14721d0 | .glb |
| cmu-batch2/out/cmu_122_35_misc.glb | 1777280 | 1.69 MiB | e1faf92df66f3025deb0212f6ba4be3048f6181eb78e12f8905f2dfdf3072c36 | .glb |
| cmu-batch2/out/cmu_122_36_misc.glb | 1787696 | 1.70 MiB | cdb739dae88da7d54fdb48b705de5c13f10e59562953af13961bff3bf1511c2b | .glb |
| cmu-batch2/out/cmu_122_37_misc.glb | 1719976 | 1.64 MiB | e81d243728b493621129c1b2e094d7422c0833b45e2e4beb0d0a7aadf518c30d | .glb |
| cmu-batch2/out/cmu_122_38_misc.glb | 1751224 | 1.67 MiB | f8f90c954119a92c643caef1294dab7e7dad8f0456cb73af0cf668f1fe99ecec | .glb |
| cmu-batch2/out/cmu_122_39_misc.glb | 1727788 | 1.65 MiB | 1e80275de70d51bb3c38e13ba5e5c138856ddde51c895e88c238ae627eb9730d | .glb |
| cmu-batch2/out/cmu_122_40_misc.glb | 1441364 | 1.37 MiB | 830d0f286ecdb875cae6e53fa9c76263c65863720c1c66c3b8080219587a8ed1 | .glb |
| cmu-batch2/out/cmu_122_41_misc.glb | 1402304 | 1.34 MiB | 668dd589e46bb08d1b13d07bb9892ffb3f446da590c2566c6321fecce770b604 | .glb |
| cmu-batch2/out/cmu_122_42_misc.glb | 1446556 | 1.38 MiB | c383b592f06c31cdb3eb8f9baae1ada48b6ed6bfd0484ba44c4bf6c19d69ac08 | .glb |
| cmu-batch2/out/cmu_122_43_misc.glb | 1483028 | 1.41 MiB | 2a51b4302bc1447a67ff97f96eb4134aa8da90a64ca4544440869458326c106f | .glb |
| cmu-batch2/out/cmu_122_44_misc.glb | 1524676 | 1.45 MiB | cf973c18662e63be55d6b0401f3945c044f4650ab831dcc29b13d0516bde221f | .glb |
| cmu-batch2/out/cmu_122_45_misc.glb | 1417928 | 1.35 MiB | 63f59719384bb7da7f66364b2dc6f91d3be2ab8ac6262fca9ea2d394ff68c462 | .glb |
| cmu-batch2/out/cmu_122_46_misc.glb | 1420532 | 1.35 MiB | d92fd17b20a202fceca9420ca272039a4bc1153ad3c37da85f1907e31ca456bb | .glb |
| cmu-batch2/out/cmu_122_47_misc.glb | 1501240 | 1.43 MiB | c81ea9706e7c115267b336f37cc11d07342200449c6e98ce82164cd69cb4fb20 | .glb |
| cmu-batch2/out/cmu_122_48_misc.glb | 1384060 | 1.32 MiB | 0322391b07d943e522067011e77419583b1163d309ec59ffb0bd5eb7e89f8d6c | .glb |
| cmu-batch2/out/cmu_122_49_misc.glb | 1391872 | 1.33 MiB | 87055a4bb3751dec4373063b1a86e7ef4e4b0225d45d3e414237efa7f2096170 | .glb |
| cmu-batch2/out/cmu_122_50_misc.glb | 1438744 | 1.37 MiB | 2e0d189b225298dcfa92115d70fde54e76fd56f3136df47db7ce1352ae755c93 | .glb |
| cmu-batch2/out/cmu_122_51_misc.glb | 1480424 | 1.41 MiB | 190085be29dc1db706017a27f070fae55d450d81910fec4ebb65922f25835c81 | .glb |
| cmu-batch2/out/cmu_122_52_misc.glb | 1425740 | 1.36 MiB | 9557fc568a58f33dbe81e132d745f6dcf388caecc6005cf0241c8d15ef0ad4f1 | .glb |
| cmu-batch2/out/cmu_122_53_misc.glb | 1446556 | 1.38 MiB | d95ffa5e2b18f94dfc9abd3890ffac66b381857763d78a7a08067c8be71a2e82 | .glb |
| cmu-batch2/out/cmu_122_54_misc.glb | 1368436 | 1.31 MiB | 6c71c83ace197df7578666378ddd139add9aa30a37ad99ed1a252160ff6096cb | .glb |
| cmu-batch2/out/cmu_122_55_misc.glb | 1574168 | 1.50 MiB | 92e7660eaa931449f054ecb0fd4669ef66ef1760ca4b651071a8bb5f93abe2be | .glb |
| cmu-batch2/out/cmu_122_56_misc.glb | 1420532 | 1.35 MiB | abfa3723d4a1e691d8d480fe31a924765ad259160082d65f081857ef15ad747c | .glb |
| cmu-batch2/out/cmu_122_57_misc.glb | 1360624 | 1.30 MiB | 7bdc34d65f64fb45040dadaa3244264e128f08cc8037e74ee13a9d2b149cf1b3 | .glb |
| cmu-batch2/out/cmu_122_58_misc.glb | 1331800 | 1.27 MiB | 347c416211e564e393235b44d059a276df3726a0e528a55460202b52627d7424 | .glb |
| cmu-batch2/out/cmu_122_59_misc.glb | 1488236 | 1.42 MiB | 075d29806e9c90785e06202e25168780e11f490e995ae79982afaff15ba4a9f2 | .glb |
| cmu-batch2/out/cmu_122_60_misc.glb | 1360624 | 1.30 MiB | d52dafb1d4fae5367f7ac48d4be8e1b8b8feb6594184c8b342b82bc45df17c23 | .glb |
| cmu-batch2/out/cmu_122_61_misc.glb | 1423120 | 1.36 MiB | 3e7a66d50fccbce190c971a997d47389dc8b504fedc930a52929b43b1a9952fa | .glb |
| cmu-batch2/out/cmu_122_62_misc.glb | 1404908 | 1.34 MiB | ff7fa9b19c2a1c515700c57bf46e7fd5bdbadfeb895df5d44b32c824b20e6c0e | .glb |
| cmu-batch2/out/cmu_122_63_misc.glb | 1540300 | 1.47 MiB | beb6280e6c9fec7b5b974571afd9b1aaf61a8450dbf0776af6016dfcacf5142b | .glb |
| cmu-batch2/out/cmu_122_64_misc.glb | 1472612 | 1.40 MiB | 2031fea4241f060341e42904002284b60e71a0adb1252c224cb940801830e9c1 | .glb |
| cmu-batch2/out/cmu_122_65_misc.glb | 1355432 | 1.29 MiB | 8475169f5f6c070a048ab0593a68e1f623697e97ba0bc57239e2ce0714dc8a48 | .glb |
| cmu-batch2/out/cmu_122_66_misc.glb | 1532488 | 1.46 MiB | 885f70c8ec0c8155476adbaae4763b4f926778ad8b09a49010343745e8276c57 | .glb |
| cmu-batch2/out/cmu_122_67_misc.glb | 1535108 | 1.46 MiB | 8ba7262bd36f2b421e3934c727b871acc24e9fd403275fac40eb582bac5557ee | .glb |
| cmu-batch2/out/cmu_122_68_misc.glb | 1524676 | 1.45 MiB | 77777280464354879bbf70b8c8fdaf266b975c691abf8f7459b2a4878e07d86a | .glb |
| cmu-batch2/out/cmu_123_01_misc.glb | 1561148 | 1.49 MiB | ac0cfedab19f2026aa85e6bdd9220691588e299b6634ba4b3991e92955d7c8c7 | .glb |
| cmu-batch2/out/cmu_123_02_misc.glb | 1589792 | 1.52 MiB | 14c147f8fb667348cadf00c72151d3f18a43591f87dad6f6e37c3d9491e1124e | .glb |
| cmu-batch2/out/cmu_123_03_misc.glb | 2300684 | 2.19 MiB | 32e9622eb1f9e3747bc71107e2b36dac3d6e116a091641301dba556933349355 | .glb |
| cmu-batch2/out/cmu_123_04_misc.glb | 2180888 | 2.08 MiB | 7a5e573e3a14a991ab43dcdf865245e8de7c490da74e210b8e01f694f9b22fd2 | .glb |
| cmu-batch2/out/cmu_123_05_misc.glb | 1683536 | 1.61 MiB | a3c70808c4c06816bdfac96ce4498b3e353c73b876ab6cfe55cb01f925ee4ddd | .glb |
| cmu-batch2/out/cmu_123_06_misc.glb | 1639268 | 1.56 MiB | 6d989ec8ddf54832df480ddafb20c76cdffba0a85d133f55b1a82bed3019fc3b | .glb |
| cmu-batch2/out/cmu_123_07_misc.glb | 2110576 | 2.01 MiB | f2adb928c8994c13a18c1f119918eb2cf0b84a6d3f4a4c4a2bb84d6b14c579cc | .glb |
| cmu-batch2/out/cmu_123_08_misc.glb | 1652288 | 1.58 MiB | a603baa3be562f88937c6675dbe219985615ae7342b0d4691cfa34fa06f1e53f | .glb |
| cmu-batch2/out/cmu_123_09_misc.glb | 1641856 | 1.57 MiB | 7f9b389a2263e208c45316058e15461f4ce12bc4c095c06ef7d63a2f0408a698 | .glb |
| cmu-batch2/out/cmu_123_10_misc.glb | 1615832 | 1.54 MiB | 59eb4153c7f1cd8eab4184db6a7b18a907db5c4164d1c10acf43c5b8e5c82c39 | .glb |
| cmu-batch2/out/cmu_123_11_misc.glb | 1503860 | 1.43 MiB | e136b2deb62e15a29efdaad16d975c14d074effea69a403b69a43f799e26ddd9 | .glb |
| cmu-batch2/out/cmu_123_12_misc.glb | 1613228 | 1.54 MiB | 18aa310cb52e46ae328377650d21b5f9fb76cbdfc068d9bca46bfda5f2d090db | .glb |
| cmu-batch2/out/cmu_123_13_misc.glb | 1532488 | 1.46 MiB | 9bbc5bfbb2a6caaf5cba3bf33a504792e7ad982c9340b1aa487ba4113c55cd83 | .glb |
| cmu-batch2/out/cmu_124_02_throw.glb | 1954336 | 1.86 MiB | 6895f9c7df2d52d1797d199f1f508ccc7f5391d0acb9b51e70f70a9c5214ab0a | .glb |
| cmu-batch2/out/cmu_124_07_sport.glb | 1938716 | 1.85 MiB | fb8aaeeea744648ef7e5940bf66ffd365bf04b2f38aefceff984779179055fa9 | .glb |
| cmu-batch2/out/cmu_124_08_sport.glb | 1608020 | 1.53 MiB | 8b80b21f52b77463f193363ad0a09fc5983013ce96186e6cdd65c7ad5e2ba2dd | .glb |
| cmu-batch2/out/cmu_124_09_misc.glb | 2165264 | 2.06 MiB | 85436be4214d89e7bf6661d346b568818e2cada2bacf03cfc2d81b426c6eafd4 | .glb |
| cmu-batch2/out/cmu_124_10_misc.glb | 1256152 | 1.20 MiB | ce091a4c60917b41bf4b74e78a6611b80d9b3c688aa58ef40b0d9765f38266a0 | .glb |
| cmu-batch2/out/cmu_124_11_jump.glb | 1746032 | 1.67 MiB | 68b49c6902d72b1b11c72d302bca5abeee540757ae6b20f59cf0f3ae5b8afa3e | .glb |
| cmu-batch2/out/cmu_124_13_throw.glb | 1660100 | 1.58 MiB | 16068d4574f86a101e7ed35767c1b97ca81aa99126a83e97f88272e17b2deb70 | .glb |
| cmu-batch2/out/cmu_125_01_sport.glb | 2326724 | 2.22 MiB | b60b2271c2544ffc62fbe3ff341d191a0012f4ffc4612eaf7a125fd0e8bd0eae | .glb |
| cmu-batch2/out/cmu_125_02_sport.glb | 2331932 | 2.22 MiB | bca2cf5d963b800c5344102bb3cafc023b983dec8ecba11784353198758f9e4b | .glb |
| cmu-batch2/out/cmu_125_03_sport.glb | 2243384 | 2.14 MiB | 0784d79369611c9f349c847f1fc4fec3091c16764f4f4b2edda894230717940f | .glb |
| cmu-batch2/out/cmu_125_04_sport.glb | 2235572 | 2.13 MiB | b2a9f3227adf77d44fee1f1b1bb887179d9edcb108b5d675f805c9f95e868932 | .glb |
| cmu-batch2/out/cmu_125_05_sport.glb | 2259008 | 2.15 MiB | 43cc66f4ec983d6dff0b4dafc8b583b7fa4d2358ea0b75fd78d1bce1a8e95215 | .glb |
| cmu-batch2/out/cmu_125_06_sport.glb | 2251196 | 2.15 MiB | 00c8c0fbdb8e064df55391c864235f86ee17a999d74cc7c2d5a831c44cb21799 | .glb |
| cmu-batch2/out/cmu_125_07_sport.glb | 1331800 | 1.27 MiB | 1c5a592769bb4dbe9aece4d2785560fd354105d1fdca70d9f94f81168fe97f89 | .glb |
| cmu-batch2/out/cmu_126_01_sport.glb | 2219948 | 2.12 MiB | bc7e43d9985132282f2160f8f58e999f409a70ca835136ca5f011a18d5d3ab08 | .glb |
| cmu-batch2/out/cmu_126_02_sport.glb | 2240792 | 2.14 MiB | 2a747722f9d5ef454f52e8a4478987f29a9ce2897f28ef3ca42d8ae3ccd0e5c2 | .glb |
| cmu-batch2/out/cmu_126_03_sport.glb | 2217356 | 2.11 MiB | 32c68c8748c22da5a96c5ae54dd824706129797436d4219f08ead707d14b2cd8 | .glb |
| cmu-batch2/out/cmu_126_04_sport.glb | 2173076 | 2.07 MiB | 29a05d927de30d9e383e9ddf623ee478cc4ac829a511220f7a7557e8576bcf40 | .glb |
| cmu-batch2/out/cmu_126_05_sport.glb | 2110576 | 2.01 MiB | aed64106ad06f937bbe3bf156ad94147fa35ae4ca4e91c8b34d928db67973de8 | .glb |
| cmu-batch2/out/cmu_126_06_sport.glb | 2183504 | 2.08 MiB | fc6baddc30bf403cce7f49a98f9194845bd60d07b3e3c027dc559cb1a31aa113 | .glb |
| cmu-batch2/out/cmu_126_07_sport.glb | 2188696 | 2.09 MiB | 5109c1b0fa272c2f3861ed343930c49f10ac8e17c3f378e0bc29c099dd15a849 | .glb |
| cmu-batch2/out/cmu_126_08_sport.glb | 2094956 | 2.00 MiB | b67005cd1af1f948ee29aa4444ce1565531d672777b4af629358b4da1f85f58a | .glb |
| cmu-batch2/out/cmu_126_09_sport.glb | 2253812 | 2.15 MiB | 65f91bac5658acc188d57ab08bdd7f8b5becd7288f969cfada747f27394bdfd1 | .glb |
| cmu-batch2/out/cmu_126_10_sport.glb | 1910084 | 1.82 MiB | b5eb385e39221624e81388be0ef29da9ef2b167724f6b9e1d0069331fe5fcc04 | .glb |
| cmu-batch2/out/cmu_126_11_sport.glb | 2285060 | 2.18 MiB | 3ef1690321c4220f462394db7bbb30efd5e8ac4fdc2831f1c39504923e789ff9 | .glb |
| cmu-batch2/out/cmu_126_12_sport.glb | 2144444 | 2.05 MiB | 531bf20ae230f2b603f1a657db30604c980f329e774e6fe4927b11cdf0598622 | .glb |
| cmu-batch2/out/cmu_126_13_sport.glb | 1170156 | 1.12 MiB | c7500b5ee2802a1cde68e36377169d50f25b8bd0458ee60bd783604df3353bd9 | .glb |
| cmu-batch2/out/cmu_126_14_sport.glb | 2269436 | 2.16 MiB | 5c5538d6564f5e45228ae34003f5d5010f9f0c02382cbfa2457ed892b8e2cf79 | .glb |
| cmu-batch2/out/cmu_127_01_misc.glb | 1258744 | 1.20 MiB | f91620a00a3d7e78912ec9729d5d244f1d05006abbbe04027e12a482e1e3a2a3 | .glb |
| cmu-batch2/out/cmu_127_02_misc.glb | 2240792 | 2.14 MiB | b9d0688a070515095ad3d3ac9f6bae90a750bb3f9677ad6ee25c56f2d483083b | .glb |
| cmu-batch2/out/cmu_127_04_run.glb | 1386680 | 1.32 MiB | 86bf5e3230d29c7944ef6642fa2639dc7299eb51b0a188d5dd4eceab0e2cbce9 | .glb |
| cmu-batch2/out/cmu_127_05_run.glb | 1347424 | 1.29 MiB | 086118ee7ae98bfd9bdc35e56218d93f65cd5bd297fa10d3dd0756d42d880d2b | .glb |
| cmu-batch2/out/cmu_127_07_run.glb | 1188368 | 1.13 MiB | 0731043be266164a98a0b981d2a1e318c1cb12a16c0fe676e29886caf1870857 | .glb |
| cmu-batch2/out/cmu_127_08_run.glb | 1185780 | 1.13 MiB | bf60cc2b446c1cfadb58db37773eb525a2ac0805e508a794d5daff7fd877b758 | .glb |
| cmu-batch2/out/cmu_127_09_run.glb | 1224840 | 1.17 MiB | bb494500ff826819a94dc152959ca7821129d4c6cbd8f88251f85f11d755fc45 | .glb |
| cmu-batch2/out/cmu_127_10_run.glb | 1203992 | 1.15 MiB | 8ea04ab156169681de9188ccbc6548567adf5ad794c8d825dbc665add8872336 | .glb |
| cmu-batch2/out/cmu_127_11_run.glb | 1224840 | 1.17 MiB | 507e482130f511f23df87d2ae07ab246353fb8cf2a32b1628a9ef3a9c977776c | .glb |
| cmu-batch2/out/cmu_127_12_run.glb | 1209216 | 1.15 MiB | 37e11a017d2dd702e39ab97345456c2551654288ca668682de3a13a96a19d928 | .glb |
| cmu-batch2/out/cmu_127_13_run.glb | 1214424 | 1.16 MiB | cae185acbc87a3cae33703844af279dbfde33d73447bce9728520a3490f1469b | .glb |
| cmu-batch2/out/cmu_127_14_run.glb | 1193592 | 1.14 MiB | f5666b67e107cb1b3b59fa713e4edcc77fd45ab75ca47861ac77248ba836bb87 | .glb |
| cmu-batch2/out/cmu_127_15_run.glb | 1201404 | 1.15 MiB | 24350183b4777f1d7a9968f182e7ba9e64d3b7869f8322a5c323377d755ee2be | .glb |
| cmu-batch2/out/cmu_127_16_run.glb | 1263964 | 1.21 MiB | e54ef07e832f7b06bdd37d6c4f41fd96c9efb71a6cbc517d755df07d9f79c126 | .glb |
| cmu-batch2/out/cmu_127_17_run.glb | 1342216 | 1.28 MiB | af153a799bf0e254efc3cc9710b62664a7a0ea18fec0d250df41806756b3b67b | .glb |
| cmu-batch2/out/cmu_127_18_run.glb | 1350028 | 1.29 MiB | a54f026260b37e4307365d09ff17305c9b6443ea4f41e52943c9a5dc467c8ece | .glb |
| cmu-batch2/out/cmu_127_19_run.glb | 1381472 | 1.32 MiB | cc935db99c300e090e59d86d0b6ec63564e5bc3dfa0d7c0daea217d98e9d5784 | .glb |
| cmu-batch2/out/cmu_127_20_run.glb | 1329180 | 1.27 MiB | 7b3f63ec32cb972e240395b0ae9872c8180e92d5886e8d6503a02a61c594e412 | .glb |
| cmu-batch2/out/cmu_127_21_jump.glb | 1326592 | 1.27 MiB | fd06c79dd4da554dcf68de16e97974d19e4895da27968c84012777da6aa2a68e | .glb |
| cmu-batch2/out/cmu_127_22_jump.glb | 1329180 | 1.27 MiB | ebd9488a99b5e9bf37512c4c721bc83ad25d7c7473b0b037229b07848bd1a3e4 | .glb |
| cmu-batch2/out/cmu_127_23_run.glb | 1321368 | 1.26 MiB | f707384022b9b5eddd4cefea7f38b77ff52da5c61451966c2683061503542a6c | .glb |
| cmu-batch2/out/cmu_127_24_run.glb | 1316176 | 1.26 MiB | 118c990a73322fa39a286d12e61567a3fe961a5cbc4f2be1a8c7bff869f5d3de | .glb |
| cmu-batch2/out/cmu_127_25_jump.glb | 1245672 | 1.19 MiB | 3b7ee21496eeca00336a68ffc235a3ed082150a67885cfc4fe49a64a7503196f | .glb |
| cmu-batch2/out/cmu_127_26_jump.glb | 1256152 | 1.20 MiB | a496932749a2771df776840466175a3eba18cb32f5fee06f3209b52e2223bb55 | .glb |
| cmu-batch2/out/cmu_127_27_jump.glb | 1256152 | 1.20 MiB | eba31674c9031003f3d15017d0de0c7d4eb6847d67e0cc6ee866018609dddc8a | .glb |
| cmu-batch2/out/cmu_127_28_jump.glb | 1235240 | 1.18 MiB | 9f453afe0ec7c9d8d2267780ab46e3dc3cf337cdc78780af0a92d2375e3b1cb6 | .glb |
| cmu-batch2/out/cmu_127_29_run.glb | 1230048 | 1.17 MiB | b6dfe03ec9f4c52cd9cfddd013149eded4a499871b80529ffc2908dd281a493a | .glb |
| cmu-batch2/out/cmu_127_30_run.glb | 1250864 | 1.19 MiB | a2b81e7d7b45c6dbc9eca1cf87a391537908e6e9862cfcaade26678f6c89f8b5 | .glb |
| cmu-batch2/out/cmu_127_31_run.glb | 1428344 | 1.36 MiB | 4d4c362112af5154d9bf22e3887ce4496ceaf7f9a642910ccc6a2310de82ff05 | .glb |
| cmu-batch2/out/cmu_127_32_run.glb | 1308232 | 1.25 MiB | 0e366064f43fbcd7fe6ada32a647ea290e14667b6cb2c5db2a43c019afe6d958 | .glb |
| cmu-batch2/out/cmu_127_33_run.glb | 1227428 | 1.17 MiB | 8448acfc44c78596ed86ea1b5bbd76b2d03cee600ec8a2fafa9662648f43ba9d | .glb |
| cmu-batch2/out/cmu_127_34_run.glb | 1227428 | 1.17 MiB | b6844edf7e501b398a657de52f3b6f341ccad01888528d79ba45e55900174e41 | .glb |
| cmu-batch2/out/cmu_127_35_run.glb | 1250864 | 1.19 MiB | 9d6352c09b5480e1b8453636498487660d7068a2e9c6bc7e1c4ad751c4d2f76d | .glb |
| cmu-batch2/out/cmu_127_36_run.glb | 1235240 | 1.18 MiB | 3534ebc593acd4964512d1f8b299ae3ef4199bfe51e4b8138cf8342b27b9f465 | .glb |
| cmu-batch2/out/cmu_127_37_run.glb | 1318780 | 1.26 MiB | 1660253d15acaec6b363c8a338631163239baa3c05b6f5c4b5fbce6986fdef7a | .glb |
| cmu-batch2/out/cmu_127_38_run.glb | 1219616 | 1.16 MiB | 597d7450445b00254b5d6a222bddb46b0becd09ecaee761da707eb2bdd7ab63e | .glb |
| cmu-batch2/out/cmu_128_01_misc.glb | 1305616 | 1.25 MiB | 43f433a23f56c3e37b91f57aa8ab32d4eb60878f6349082fd059119fccde4b78 | .glb |
| cmu-batch2/out/cmu_128_04_run.glb | 1183176 | 1.13 MiB | f68585507bd353be632b41e04d27a3465ef1cd2b597d3325ae81b6608eeec6b8 | .glb |
| cmu-batch2/out/cmu_128_06_run.glb | 1222236 | 1.17 MiB | 156917729953e5fd43fa251d509bc81ec38f943944010d6d8fde96668a6818b1 | .glb |
| cmu-batch2/out/cmu_128_07_run.glb | 1321368 | 1.26 MiB | 160c162fc6d42dc709a89b63778c0c5d0ffa9cf789e4c413d1e1df1a2dd5e047 | .glb |
| cmu-batch2/out/cmu_128_08_run.glb | 1310968 | 1.25 MiB | 090ee9c7402c7d06575fd90b3c63d8b13b98a23751b480b456f73e041c9a7b45 | .glb |
| cmu-batch2/out/cmu_128_09_run.glb | 1206612 | 1.15 MiB | b4469342f271800b14d7961616c5fd930256edbb79c1b8a5187702296c9d4590 | .glb |
| cmu-batch2/out/cmu_128_10_run.glb | 1373660 | 1.31 MiB | a0830d45d91a12dc1766311bcfa4c52390ae2d92a0aaa4ed5c1a85ceebbde251 | .glb |
| cmu-batch2/out/cmu_128_11_run.glb | 1342216 | 1.28 MiB | 42aa649f53f7d6f2ccf29af65f8bf26bf77df2f1ea114c0b37a530973253d152 | .glb |
| cmu-batch2/out/cmu_12_01_walk.glb | 1436152 | 1.37 MiB | 6336f16e3925ad01dfb17101de8e44de99f3463de9bf18bdf9a5e2e9db36ad9f | .glb |
| cmu-batch2/out/cmu_12_02_walk.glb | 1532488 | 1.46 MiB | d86dcd556df3b937446fa0c4fd37730042a04db67b6efb8ae3a5ca13a3755caf | .glb |
| cmu-batch2/out/cmu_12_03_walk.glb | 1462180 | 1.39 MiB | 215573cdd85c2d614ab2874254d9c037d10b5fd0753798fd358d3ca7e17d3aa6 | .glb |
| cmu-batch2/out/cmu_12_04_misc.glb | 2316308 | 2.21 MiB | 98e00eb70dc7b32df26b05ed345e79df45eb51ae8b531e213846d5b1884bb29d | .glb |
| cmu-batch2/out/cmu_131_01_walk.glb | 1743412 | 1.66 MiB | b62efd138fa6b6b9d0235731a1fc21750cfc9ed6bf5c03f6f2b85fc110344e5f | .glb |
| cmu-batch2/out/cmu_131_02_walk.glb | 1907468 | 1.82 MiB | 669c05aca9521b7dc335ad185e4b99e236ceaad9ee09301fca2edc9b663bff6f | .glb |
| cmu-batch2/out/cmu_131_03_jump.glb | 1813720 | 1.73 MiB | b2cb769e0e6afe48de1e260ca230da558de86c11afbe0a324091e4b88d2d76e4 | .glb |
| cmu-batch2/out/cmu_131_04_jump.glb | 1803320 | 1.72 MiB | b5a0489ad34131ce6d620aeaa70f9d3326c835afae991cd3dc91a7a5d6734378 | .glb |
| cmu-batch2/out/cmu_131_05_misc.glb | 1917896 | 1.83 MiB | b666eca6491a8b7bd931840b7e6f03dd374e0b759fc7c5e9d6cb8f1ee76840e4 | .glb |
| cmu-batch2/out/cmu_131_06_misc.glb | 1865816 | 1.78 MiB | 394da876723ff7e5c28ebce2049bfa9d3172cb89819b1d1ba49c03b5a946b1e7 | .glb |
| cmu-batch2/out/cmu_131_07_jump.glb | 1545524 | 1.47 MiB | ac3cde85b12b1ecb957ff1b24d9330d1737554c1bf4221dc6b32480f9b727f81 | .glb |
| cmu-batch2/out/cmu_131_08_jump.glb | 1605416 | 1.53 MiB | ed2853125256904788eaec781adb768fa2d27b5fe8a585922319b1afc3ea1f48 | .glb |
| cmu-batch2/out/cmu_131_09_walk.glb | 2290256 | 2.18 MiB | ebf9990de0d4724bf720aaf0b21873e21d992e0ea2e32fdd57cd10c84d1ceff1 | .glb |
| cmu-batch2/out/cmu_131_10_walk.glb | 2251196 | 2.15 MiB | bc13af298e3a1602e3cc0ff1e5918a3f33cff550fed9a6b17ec42a2d3852c622 | .glb |
| cmu-batch2/out/cmu_131_11_walk.glb | 1855400 | 1.77 MiB | f86c1a4ab1114ff1b554a846b5c8892e4770536d9b3d460166db39df9cdfdc39 | .glb |
| cmu-batch2/out/cmu_131_12_walk.glb | 1594984 | 1.52 MiB | 038ead34a1c1394146ec36b4695cf57b8e10aa420b1775124a2c5521c8cb65ae | .glb |
| cmu-batch2/out/cmu_131_13_walk.glb | 1951748 | 1.86 MiB | 63bd493ab2b8e470243ef78b1dc290ff688fe64a47cec04045cbaa8d34e52c7b | .glb |
| cmu-batch2/out/cmu_131_14_walk.glb | 2102768 | 2.01 MiB | a45708aa82802539a6ceee811aebe7a0da6411bc5644a7b2730613d2163a07d0 | .glb |
| cmu-batch2/out/cmu_132_01_walk.glb | 2014244 | 1.92 MiB | 1094ed65b32f3de4a8672e1f2d90140e181baa18916d0ad4d22169ca72a73b0b | .glb |
| cmu-batch2/out/cmu_132_02_walk.glb | 1837156 | 1.75 MiB | 5db4cae3924d533656236b67690ce6415d43ba0551268063b933c6b531abb76b | .glb |
| cmu-batch2/out/cmu_132_03_walk.glb | 2055896 | 1.96 MiB | c85ce031b8f638ac55dc197abe2e8082c59291adc6b16b949771e2fa861766ab | .glb |
| cmu-batch2/out/cmu_132_04_walk.glb | 1975184 | 1.88 MiB | 7b3e901362002f7c0c786f34050bffa8424ef1337f7c8298b5db128f3ea9b525 | .glb |
| cmu-batch2/out/cmu_132_05_walk.glb | 1951748 | 1.86 MiB | 4b5a1f92b660409f142d6f9927f93569182c4e60318423b6eabf7866e9b5502a | .glb |
| cmu-batch2/out/cmu_132_06_walk.glb | 1959560 | 1.87 MiB | 0d60605ce2cd06d7723d7f316696c49ac3fde0a7da59b147cd5ee9aba8c1c88f | .glb |
| cmu-batch2/out/cmu_132_07_walk.glb | 1683536 | 1.61 MiB | 9c950b8ed1ee0ba2622d13d6c53117ecee18ee5ca09b05ffcce96238ab7289be | .glb |
| cmu-batch2/out/cmu_132_08_walk.glb | 2040272 | 1.95 MiB | 7fd82f532c3f78bfb0fbc8e04f646c2d509860f404a677b2928451ae0564519d | .glb |
| cmu-batch2/out/cmu_132_09_walk.glb | 1865816 | 1.78 MiB | eb437ae8d22bf41776c075f30e9c66b48dcb48aabe8e5a63d994cc3c59af2c28 | .glb |
| cmu-batch2/out/cmu_132_10_walk.glb | 2152256 | 2.05 MiB | 0a33cb541b456c827398cafa9c813054b4dde43317fba5f32abedb87a6247a89 | .glb |
| cmu-batch2/out/cmu_132_11_walk.glb | 2144444 | 2.05 MiB | 083705c2b9c1af9d064c5d6b15052d26e4d8db1c0c50ddef3b16758c083ac69c | .glb |
| cmu-batch2/out/cmu_132_12_walk.glb | 2123612 | 2.03 MiB | f97ec98747955701b1c9a06e475d813b2816ad5e1167b02512e71cda80a92623 | .glb |
| cmu-batch2/out/cmu_132_13_walk.glb | 2334536 | 2.23 MiB | f9ab90214c25c2b15aa9453b7da042433738661fb7996786ef1a80700a0c3b05 | .glb |
| cmu-batch2/out/cmu_132_14_walk.glb | 2329316 | 2.22 MiB | b75e85de12dcdcc415f9d6c4df9d5b5102a242be01032590a072fe60faf41791 | .glb |
| cmu-batch2/out/cmu_132_15_walk.glb | 2313692 | 2.21 MiB | cb2f9987099b1296698bc5cf661326ffa19f90068e63ae4425c1a098fdda95fd | .glb |
| cmu-batch2/out/cmu_132_16_walk.glb | 2308496 | 2.20 MiB | 7d74d4a10122c687eaf6b25a535c622e50f95a9b58d3f1e81b1f616693fe8978 | .glb |
| cmu-batch2/out/cmu_132_17_walk.glb | 1269172 | 1.21 MiB | 6c51815555167131dafe93b99fd8a1d342e8fdf48481b76e1236354223ccc6c2 | .glb |
| cmu-batch2/out/cmu_132_18_walk.glb | 1371056 | 1.31 MiB | 4ab3d95d5863217cf8f63f6ade7156d4cd2294a8c5020c1bb4524344d03284a4 | .glb |
| cmu-batch2/out/cmu_132_19_walk.glb | 1271776 | 1.21 MiB | b1ab35f234641ac2b6dfa3a16c7421925b4051d91e2bde1875e50645ce84424d | .glb |
| cmu-batch2/out/cmu_132_20_walk.glb | 1318780 | 1.26 MiB | 7ff88c3f956d0cf8a3d58d983fe116457e766bbd73d30c60705b6dbf9d4b9e88 | .glb |
| cmu-batch2/out/cmu_132_21_walk.glb | 1326592 | 1.27 MiB | 44b8b7f5712d9447fa52ff83bac751c40cbd9584ddf969e4151c4f7e188b4822 | .glb |
| cmu-batch2/out/cmu_132_22_walk.glb | 1336992 | 1.28 MiB | 8d66d27250494c4a4d7ac724570769209fbafe64e9adf308f88d9ad471ca0f08 | .glb |
| cmu-batch2/out/cmu_132_23_jump.glb | 1581980 | 1.51 MiB | 0a5044a709777b853807d59c985a85131273527c2d3fac59cc8280b328b0d047 | .glb |
| cmu-batch2/out/cmu_132_24_jump.glb | 1576772 | 1.50 MiB | 0ab82a43df1eafe825b9b73f5008c36e7b176c819d52d26d819c315318fbf13d | .glb |
| cmu-batch2/out/cmu_132_25_jump.glb | 1456988 | 1.39 MiB | a3e27a46dede4eafe488a602214cb352def7a040df75fd1ac6a4e9c2db4624e1 | .glb |
| cmu-batch2/out/cmu_132_26_jump.glb | 1509052 | 1.44 MiB | 800d7b23125df678ece7b355ef5cfc302c734cfad9691dc647a44d09e7e394d5 | .glb |
| cmu-batch2/out/cmu_132_27_jump.glb | 1568960 | 1.50 MiB | 5617713193f6bbb6118b156c444799cd1e2866db1a1f3721d123aa6bb1d545fb | .glb |
| cmu-batch2/out/cmu_132_28_jump.glb | 1563736 | 1.49 MiB | ae40cb44e799844c7723e8f2c47a3fbbd649d4cf50626a27dfb293f6434e5692 | .glb |
| cmu-batch2/out/cmu_132_29_walk.glb | 1600208 | 1.53 MiB | c5e107d5b176f175c0e59677ed800d95dbc9df0542eacee33f25e8873d9d1408 | .glb |
| cmu-batch2/out/cmu_132_30_walk.glb | 1605416 | 1.53 MiB | a4e0bd3bb4af3b3109ccf5d4600f550280625d91b2f61cbf155a338f3247efc2 | .glb |
| cmu-batch2/out/cmu_132_31_walk.glb | 1563736 | 1.49 MiB | 5ce241a4cb641635ec2fa0ed38e5e9fe7233670d2f0daf22e4ac25c031e6b506 | .glb |
| cmu-batch2/out/cmu_132_32_walk.glb | 1514276 | 1.44 MiB | 17657227cd484b534f50eb2603c92e0504bc9661cf6b9e50187dee837d68aa58 | .glb |
| cmu-batch2/out/cmu_132_33_walk.glb | 1363244 | 1.30 MiB | 6a9a1296d43b1e0f54657713a29aff81a717536ce0b0d9223479dadf8022e2b4 | .glb |
| cmu-batch2/out/cmu_132_34_walk.glb | 1430932 | 1.36 MiB | 756d03a993e21baa5618de4c4fc0e43eb5b326f807695980058354b5faa657ea | .glb |
| cmu-batch2/out/cmu_132_35_walk.glb | 1917896 | 1.83 MiB | 109012150f68a4d9c926308425d3885e938e69c46e6d343bbcd94561d4de3b47 | .glb |
| cmu-batch2/out/cmu_132_36_walk.glb | 2222564 | 2.12 MiB | 048528277bec3b28df49df4bef00d9da7595c1c89c687289cb7580429b7f1266 | .glb |
| cmu-batch2/out/cmu_132_37_walk.glb | 2264228 | 2.16 MiB | e05511bb85aadc69be8688ceb88207e2e309a0c782e62c69780405dd047b3a62 | .glb |
| cmu-batch2/out/cmu_132_38_misc.glb | 1211804 | 1.16 MiB | cfa369d9086f3ebcee866d3f141c7fcc2ac2c3a364a3dd06c620644658cdf582 | .glb |
| cmu-batch2/out/cmu_132_39_walk.glb | 2259008 | 2.15 MiB | fa5e6192b058b8736cff1c2a826ce2b1e383c3ef1c1a4770358e73dae3075118 | .glb |
| cmu-batch2/out/cmu_132_40_walk.glb | 1647080 | 1.57 MiB | 300024d04f0c0d37b7879751ebe94b9ac552164cb42a2f5cc3cf0ef51fa44b9a | .glb |
| cmu-batch2/out/cmu_132_41_walk.glb | 2279852 | 2.17 MiB | 0a84ac8411073ecd852d9e8beba63662d8e773701078a3c67e3227e804a931fa | .glb |
| cmu-batch2/out/cmu_132_42_walk.glb | 1545524 | 1.47 MiB | af94d8819f96faf2387c435567f7727e49822d93787dfd8f537be9c7a225164a | .glb |
| cmu-batch2/out/cmu_132_43_walk.glb | 1618420 | 1.54 MiB | a33dc152db223cbd951036cdf40cc0d94bfb2d5464e00b433b48abbc9c2be218 | .glb |
| cmu-batch2/out/cmu_132_44_walk.glb | 2326724 | 2.22 MiB | c8438c075be09f8268a16a5fbb631814fd2017715fd975bbb06b49ae3f6005b6 | .glb |
| cmu-batch2/out/cmu_132_45_walk.glb | 2092364 | 2.00 MiB | bcb5ea78e70ca26cd699e6f0e3ac0b121371c1b66fd5e58b57a55a416dcc22ee | .glb |
| cmu-batch2/out/cmu_132_46_walk.glb | 1891844 | 1.80 MiB | 07787ff4ab5d7a53baf6e7e4b4ce4b6c4271bdc0f274bb3a9066efb7842a770d | .glb |
| cmu-batch2/out/cmu_132_47_walk.glb | 2079332 | 1.98 MiB | 26f024a484e5629bdd7dc0e230ff91234ab65631ea5879002a8d8792ed4cbef2 | .glb |
| cmu-batch2/out/cmu_132_48_walk.glb | 2152256 | 2.05 MiB | fa223fba4c1e42ee0fb6532f7a3cc43759ceb80678691edb761d1d58541b3855 | .glb |
| cmu-batch2/out/cmu_132_49_walk.glb | 2232980 | 2.13 MiB | ff6419c0c06a58dac5afee3c114d0a1622ca6e5789c125371f95c7ce8068dc73 | .glb |
| cmu-batch2/out/cmu_132_50_walk.glb | 2209544 | 2.11 MiB | 912079dcc5448c7b9037e64260916c4b1427404356b313a91a86faa1f7ad45bc | .glb |
| cmu-batch2/out/cmu_132_51_misc.glb | 1209216 | 1.15 MiB | 88f6934c19bd187eaf5aa9e0bfc8eaf627f9bd294c3270168f49e3ad56f65d8d | .glb |
| cmu-batch2/out/cmu_132_52_misc.glb | 1964768 | 1.87 MiB | e182ec2a5dccf4306c0f482f9bdbbd3753da24d3d15fae5b3d4992dcf76f4498 | .glb |
| cmu-batch2/out/cmu_132_53_walk.glb | 2305880 | 2.20 MiB | ba8f0afde0195a838063a73dcac5dca93ac74a3763263821dc047c5b3c462aec | .glb |
| cmu-batch2/out/cmu_132_54_walk.glb | 2303288 | 2.20 MiB | 9c3580831edff6a796c5ac02d51c41fc3de551630781da56afea3d1c8a7338de | .glb |
| cmu-batch2/out/cmu_132_55_walk.glb | 2246000 | 2.14 MiB | b0dbea0fb577a64540995863c55b63684400f45901438ef801dd305e334e0307 | .glb |
| cmu-batch2/out/cmu_132_56_walk.glb | 2326724 | 2.22 MiB | 1b9eeb04678a124065cfe5f20a212f1805cebf39ede47152247b5e25ffe70448 | .glb |
| cmu-batch2/out/cmu_133_01_walk.glb | 1990808 | 1.90 MiB | 3463ec7a9248613e32452e86e47e0b302b1466e8168bd4e6849b020df4cc39fa | .glb |
| cmu-batch2/out/cmu_133_02_walk.glb | 2029868 | 1.94 MiB | 220b87faeb8ec56511dd649c60eddfc348c5682db198f63a6a9e19c7bb8b4f53 | .glb |
| cmu-batch2/out/cmu_133_06_jump.glb | 1667912 | 1.59 MiB | 2e1248798d9dbc828e9dbda37bc02ac058df194ca29f8553171b2f4473f9c5a9 | .glb |
| cmu-batch2/out/cmu_133_07_jump.glb | 1735600 | 1.66 MiB | dcbd035b8fc7ca9bd5f8be4539e4a2106e026527033e0629722a78249ebd7f82 | .glb |
| cmu-batch2/out/cmu_133_08_walk.glb | 1897064 | 1.81 MiB | e686045103278be5f7a3baf71e239c90045987dcff073a1c70b893aa666ed267 | .glb |
| cmu-batch2/out/cmu_133_09_walk.glb | 2219948 | 2.12 MiB | a34b07b27e34140cadfb2b424c90b4caa19b31fbdc0e9a43923368529ac8a3ed | .glb |
| cmu-batch2/out/cmu_133_10_walk.glb | 1956956 | 1.87 MiB | 3de939724f0f644fd89560ac3760dc0b4cfb093fc15d31d3bde311e8c32f51a6 | .glb |
| cmu-batch2/out/cmu_133_11_walk.glb | 1787696 | 1.70 MiB | 6035c82a112b076e88940c5b5640113bdf5166fb49e5e07b2697fb506e178a09 | .glb |
| cmu-batch2/out/cmu_133_12_walk.glb | 1727788 | 1.65 MiB | 5d69222ebe8fbe00be5a32329bb4a04b7e086154107b47aa17141692cd3b7314 | .glb |
| cmu-batch2/out/cmu_133_13_walk.glb | 1839776 | 1.75 MiB | 599157b5d9019f483e7548524853fa8f7fe64cecf24ecddf48ee59b159e3a79d | .glb |
| cmu-batch2/out/cmu_133_14_walk.glb | 1673104 | 1.60 MiB | b9ab236e797de0dc28ea5153d1b1dace97f6e687682ec18387941a587a563639 | .glb |
| cmu-batch2/out/cmu_133_15_walk.glb | 1673104 | 1.60 MiB | eac0e1d490599ac79c1069be668a28ccc83ea6b34496cde98e7b961d8a8f1ea4 | .glb |
| cmu-batch2/out/cmu_133_16_walk.glb | 1423120 | 1.36 MiB | 800f485a253682109affdaa4d21fce888f38e3c85d2706d2778866e1c20bfdfa | .glb |
| cmu-batch2/out/cmu_133_17_walk.glb | 1469992 | 1.40 MiB | 7bd199b8ca6dee5eda46e670a7516162f7fcc9eb354fa4ccda63da8883270ed2 | .glb |
| cmu-batch2/out/cmu_133_18_walk.glb | 1399684 | 1.33 MiB | 650281f88818e91b50ca6ae0f95447bffa79ba253604f3ca3b8354775d9f3d5f | .glb |
| cmu-batch2/out/cmu_133_19_walk.glb | 1639268 | 1.56 MiB | 851966d74f1e0ff6b2a9da9da74143793896ffb16bc1d73efc144a4ca27fe468 | .glb |
| cmu-batch2/out/cmu_133_20_walk.glb | 1805908 | 1.72 MiB | 546413764da2594e6dc254dd53cb78c930def8e450db3438c1a53181fdea5c6d | .glb |
| cmu-batch2/out/cmu_133_21_walk.glb | 1608020 | 1.53 MiB | df9682a3919da60068d1820a478ac09d6b6274b6c87ce5ad524b7f0d282c5a91 | .glb |
| cmu-batch2/out/cmu_133_22_walk.glb | 1589792 | 1.52 MiB | cdd8512f549cad9c0f42ac4343759ce4aae00b578f3be233efe40d7a58d784d5 | .glb |
| cmu-batch2/out/cmu_133_23_walk.glb | 1647080 | 1.57 MiB | 125db1a45fbccf7ce83c1a63719e21f83c6862e96a5c58066dd98f384247f544 | .glb |
| cmu-batch2/out/cmu_133_24_walk.glb | 1712164 | 1.63 MiB | 899f056590a743c846c99aa919b789ac39db11bc1ee324c3e23009cabe74e9c8 | .glb |
| cmu-batch2/out/cmu_133_25_misc.glb | 1363244 | 1.30 MiB | 04f732d25f6232a0e1fc87b50c14b59a52d31122541e6b0e83ea76bed6ce10dc | .glb |
| cmu-batch2/out/cmu_133_26_misc.glb | 1897064 | 1.81 MiB | 917982eacf9ac7e8da2771bd954482b6b2c5d7aef3422acd38fc3a6151b54f01 | .glb |
| cmu-batch2/out/cmu_134_01_sport.glb | 1326592 | 1.27 MiB | 4ddb19809322fc0bfcce4ea35ed67fb5d5a7e462aebfe5c351a89612ee826ba2 | .glb |
| cmu-batch2/out/cmu_134_02_sport.glb | 1266556 | 1.21 MiB | 5ee1ce8d8863c3cfdf6d8ae6140cd594ddd8b6f8412b4ed4ec88ff3d953d0e4f | .glb |
| cmu-batch2/out/cmu_134_03_sport.glb | 1355432 | 1.29 MiB | 220a6b834de0dc15015d9d5fc7db39a1b51a7acee35bd8d1e291d61de2d6f408 | .glb |
| cmu-batch2/out/cmu_134_04_sport.glb | 1219616 | 1.16 MiB | f8de29d49f3811d8567e046511bcb947628828476e6f0c828f2a3ca0167b6e0c | .glb |
| cmu-batch2/out/cmu_134_07_contact.glb | 1292608 | 1.23 MiB | 9828a1944f0925d7c46686f2dbd3d0981e905db2fb73e3ef96030a0a005f6db9 | .glb |
| cmu-batch2/out/cmu_134_08_contact.glb | 1263964 | 1.21 MiB | c5f3f04c3acc709e6c993b66f5f32de79e281c8e432cd74669804928b9859a1c | .glb |
| cmu-batch2/out/cmu_134_09_contact.glb | 1227428 | 1.17 MiB | ab2923ffa09876a3351491580376dc050aae33bc8369bb1d0989fb2ccfbb7099 | .glb |
| cmu-batch2/out/cmu_134_10_sport.glb | 1318780 | 1.26 MiB | eaa56b8641860b55aa2a80927907b135a45479001756d7210372176ed07307c5 | .glb |
| cmu-batch2/out/cmu_134_11_sport.glb | 1316176 | 1.26 MiB | f3d96967faa1e4ead4213179f0f1d215ca72ead56f680ccab0f009de8199f670 | .glb |
| cmu-batch2/out/cmu_134_12_sport.glb | 1334404 | 1.27 MiB | bb3c06dbdbba72bf0dcc68b068678731af099ff573b6c63da31c21174c6e19fa | .glb |
| cmu-batch2/out/cmu_134_13_sport.glb | 1381472 | 1.32 MiB | 6b2357afb809e8adfa1d7bee652bf79083275b34ad4588c0278283e98718c855 | .glb |
| cmu-batch2/out/cmu_134_14_sport.glb | 1404908 | 1.34 MiB | 13182a5d5ff1ab0525e30980d04be60fbcbe9be7f1281efb0de6fa286a2a47e1 | .glb |
| cmu-batch2/out/cmu_134_15_sport.glb | 1263964 | 1.21 MiB | 82aa43d280482072d401a266cdbe4af2156a849564593320c0a5fb418327eb43 | .glb |
| cmu-batch2/out/cmu_135_02_misc.glb | 2326724 | 2.22 MiB | daf5db887aeb8e5f31cba6a23f4ed54d102fe0bdcc17db2456236ff5d6e98855 | .glb |
| cmu-batch2/out/cmu_135_03_misc.glb | 2287664 | 2.18 MiB | 0c70d238f1b564bf5dc835352b247265b203cf9e2a4261432b792672c94c54b2 | .glb |
| cmu-batch2/out/cmu_135_05_misc.glb | 2162672 | 2.06 MiB | a66326bf2ccda5cfd3134e276671cebe28845ea9119308aaf0328bda6f00ceb8 | .glb |
| cmu-batch2/out/cmu_135_06_misc.glb | 2308496 | 2.20 MiB | 25b788d6a222140812fb5157119ddda4ce11706a11b2f906f14df73831a9c02c | .glb |
| cmu-batch2/out/cmu_135_07_misc.glb | 2053304 | 1.96 MiB | 2d4d748a5365a2b44068518859efba496ca43bc1c7b9f99888f069fa3bfa2470 | .glb |
| cmu-batch2/out/cmu_135_08_misc.glb | 1284796 | 1.23 MiB | fd908171043155643206ea19d36fa98a0ee6a4b8fbdeedb2f6a1ce8eec86b196 | .glb |
| cmu-batch2/out/cmu_135_10_misc.glb | 2136632 | 2.04 MiB | 8074dc82ad5496d2e1459179a1c5ee959f466c3f34796e4f8cd3000af3d93572 | .glb |
| cmu-batch2/out/cmu_135_11_misc.glb | 2157452 | 2.06 MiB | e7d6afa32a37ce2c7bf56964776f899555c42921a4ec1463ff4333e61e09c028 | .glb |
| cmu-batch2/out/cmu_136_01_walk.glb | 1662704 | 1.59 MiB | b107a416d287ffd31ddf892f7b37cd98e9623eda628ede4ac127ab258019c148 | .glb |
| cmu-batch2/out/cmu_136_02_walk.glb | 1654892 | 1.58 MiB | 6fa1b3f32451eb5c00881a0974959ad4f963892825b494466948e287db1b1cc6 | .glb |
| cmu-batch2/out/cmu_136_03_walk.glb | 1873628 | 1.79 MiB | f745b90b54a4f032a8ebe36999d04685e940646b33d0496b7cbb40c0f6187e38 | .glb |
| cmu-batch2/out/cmu_136_04_walk.glb | 1920500 | 1.83 MiB | e5cbf2c07bf164dd405638cfcc408b236887d44c2ac12c2d668eb5e4fb938990 | .glb |
| cmu-batch2/out/cmu_136_05_walk.glb | 1761656 | 1.68 MiB | 8b4cc8fa0362ee791e9285a6748952c6fa77a7f896d6cb670c2f345fdc678ada | .glb |
| cmu-batch2/out/cmu_136_06_walk.glb | 1709576 | 1.63 MiB | f9ee0da78745b8e75f5c43721c862bf32c439d1b53429c79569ac5a3b9126bea | .glb |
| cmu-batch2/out/cmu_136_07_walk.glb | 1816340 | 1.73 MiB | dbf19c67989cf811f2986bba0f79fa0a554ae7300f923331bfad546c00ad73e3 | .glb |
| cmu-batch2/out/cmu_136_08_walk.glb | 1962152 | 1.87 MiB | 762c955ad847616eb269ae08de7945857d7e07e4ca3f4840ab35efe8557a5115 | .glb |
| cmu-batch2/out/cmu_136_09_walk.glb | 1831964 | 1.75 MiB | 1771e34f9cadb3a37471da5aa67396cb200e2eb838ffa6ba5dd3a2f20932e609 | .glb |
| cmu-batch2/out/cmu_136_10_walk.glb | 1964768 | 1.87 MiB | 374b299fdcf93b7e5bae79ac5df647d490647e4b0584fc6395a14f6ad09f7731 | .glb |
| cmu-batch2/out/cmu_136_11_walk.glb | 2032456 | 1.94 MiB | 915d72e21b9319ce7932e763ad4214f0498e7dd61bdafecc4b09407f711344ed | .glb |
| cmu-batch2/out/cmu_136_12_walk.glb | 1946528 | 1.86 MiB | b59c3688356e656c6b8d0d91f872aa6af8a892f388cb6c0cd1d549cac42c6e2f | .glb |
| cmu-batch2/out/cmu_136_13_walk.glb | 1910084 | 1.82 MiB | bb25fe9a98b94c13010e91f5701bbed961c6fddec78ac108420adbfa04fc715f | .glb |
| cmu-batch2/out/cmu_136_14_walk.glb | 1787696 | 1.70 MiB | fc110111337444c29c78c17aec42a55723391ac69ae8e9676bf797a7ddeda78d | .glb |
| cmu-batch2/out/cmu_136_15_walk.glb | 1975184 | 1.88 MiB | 23c94203323c45fe3907e0b2448ee59e78840a2e1654583e1e4abc445f615a02 | .glb |
| cmu-batch2/out/cmu_136_16_walk.glb | 1915280 | 1.83 MiB | c3b9a8eb2047dda1446cd3158794526c77095a27a3adecfdc398a5bd11c60714 | .glb |
| cmu-batch2/out/cmu_136_17_misc.glb | 2199128 | 2.10 MiB | 24b759c875cc838c70c41042e46d1845a87990460185ae0ad103cf1906603cf7 | .glb |
| cmu-batch2/out/cmu_136_18_misc.glb | 2066324 | 1.97 MiB | 0f1818aab72e2da0c49ef55a3a1b734b835f6cc8912172a32af1a989bd7b3e8a | .glb |
| cmu-batch2/out/cmu_136_19_misc.glb | 1209216 | 1.15 MiB | ace7670de375c65a3292af8677f710ccfe30e173944a89ec9faea9d177b44268 | .glb |
| cmu-batch2/out/cmu_136_20_walk.glb | 1740824 | 1.66 MiB | 4d3fd185e9806398cb3c612098a3317c8192850eb32c1a450a6a09d62da5cb02 | .glb |
| cmu-batch2/out/cmu_136_21_walk.glb | 1485616 | 1.42 MiB | af7fe6e20e47e680df87d802d702c2bd8f0b53445febe281e37837781ff4e836 | .glb |
| cmu-batch2/out/cmu_136_22_walk.glb | 1639268 | 1.56 MiB | e766ce73e7c651f6806284564c7d59e0cfa6ed92c844f90a161489f027170ad6 | .glb |
| cmu-batch2/out/cmu_136_23_walk.glb | 1579360 | 1.51 MiB | cd6f3009eede110df80a1fe2d0c45727de04305d8703d64538c21f0ec3159718 | .glb |
| cmu-batch2/out/cmu_136_24_walk.glb | 1795508 | 1.71 MiB | 7af73fcdd30fb85d2f18535497ebe702a4464a23f51fa41d44b2d1221a448b11 | .glb |
| cmu-batch2/out/cmu_136_25_walk.glb | 2259008 | 2.15 MiB | 9ccf6198e5c382ce8e631ced27661db266fa054c21a6cbb4844f702d29c43bad | .glb |
| cmu-batch2/out/cmu_136_26_walk.glb | 2022056 | 1.93 MiB | 7f6dfa3d567f29c397a7a230f069a798f6dbcc4a7559142e93758de057617f9f | .glb |
| cmu-batch2/out/cmu_136_27_walk.glb | 1803320 | 1.72 MiB | ae69966b228cb6060934acf6b0a3288ceb7e22012f75b021461526b245b4ecf6 | .glb |
| cmu-batch2/out/cmu_136_28_walk.glb | 1821532 | 1.74 MiB | 5bc98fb515b06cc7c3f4756b0c2f12ad5d9d123d25f080340dfa55e1fabdac3c | .glb |
| cmu-batch2/out/cmu_136_29_walk.glb | 1865816 | 1.78 MiB | f96ff40f0edf53ce36a3b79aff3422ca91ad939cdc02bf64edf5129064c01227 | .glb |
| cmu-batch2/out/cmu_136_30_walk.glb | 1923092 | 1.83 MiB | 1f463027e015cda5b37360d24b707f0ce4af7cacd6c8432d4b14f9ff6a2a761b | .glb |
| cmu-batch2/out/cmu_136_31_misc.glb | 2029868 | 1.94 MiB | 939c160056a5bac1b5a22612556088eab49e0e8544747bb5ef718f62da094a81 | .glb |
| cmu-batch2/out/cmu_136_32_misc.glb | 2035076 | 1.94 MiB | 252de3e1e98427575cc2a464705f446bc6c31d905bcfbaae450285c93086218d | .glb |
| cmu-batch2/out/cmu_136_33_misc.glb | 1738220 | 1.66 MiB | 9974f1b7048f68beabf026892e204f44ebc29c480821d51e5e4ecfb36d0e4add | .glb |
| cmu-batch2/out/cmu_137_01_misc.glb | 2222564 | 2.12 MiB | 0b86938ae9b2e8a1aa0a6425516b5ff6a6a3fc8ce4d042a043e45beec01ce1b5 | .glb |
| cmu-batch2/out/cmu_137_02_misc.glb | 2225168 | 2.12 MiB | 7b60a551a7afede4409925d3f32b9c12ca98eec249220d854ec48b1ddaf85bac | .glb |
| cmu-batch2/out/cmu_137_03_misc.glb | 2313692 | 2.21 MiB | 5a9fb1c253fc6e47b7391b2b76a23093e01bc6e7fc3806075978de423fb276cb | .glb |
| cmu-batch2/out/cmu_137_05_misc.glb | 2240792 | 2.14 MiB | 81a1622add0ac4fd514e74c1c3054f296b2a37a1a0dd943d18cd95f781501f85 | .glb |
| cmu-batch2/out/cmu_137_06_misc.glb | 2154860 | 2.06 MiB | 532712fbdc6c807810b6d4dda9e9269b6616e96f5200416469b5220137f6355c | .glb |
| cmu-batch2/out/cmu_137_07_misc.glb | 2339744 | 2.23 MiB | f710c24712b966b6407e8e1eecd5e32fd58f6f8e8f151c6cdae91ec3eb650c77 | .glb |
| cmu-batch2/out/cmu_137_08_walk.glb | 2105384 | 2.01 MiB | a97f7636d33bd2fb2709d7b070f046f53ade5263e7c62042bb12b5530262cf15 | .glb |
| cmu-batch2/out/cmu_137_09_misc.glb | 2167880 | 2.07 MiB | 651a93142679ef0dd35d2e8bf9f236a73d495ca0429a95a898df56cd60b058e1 | .glb |
| cmu-batch2/out/cmu_137_10_misc.glb | 2264228 | 2.16 MiB | eaff40847163e30855c55f58458a1e55c13dd3427a33b266ad24491759b609d1 | .glb |
| cmu-batch2/out/cmu_137_11_misc.glb | 2264228 | 2.16 MiB | 9dfad11ee7a9061dd65b8df7852b820140a7255ba934f4556e342318a0375f09 | .glb |
| cmu-batch2/out/cmu_137_12_walk.glb | 2121008 | 2.02 MiB | 84b8573913ef7d960fb7c92059a70e8e0834c773718b53073f1b02041a584cd8 | .glb |
| cmu-batch2/out/cmu_137_13_misc.glb | 2199128 | 2.10 MiB | 4822878635d6f32c581a039e7a34e63f0c188d6c0bf6d28eead008034d952f02 | .glb |
| cmu-batch2/out/cmu_137_14_misc.glb | 2274632 | 2.17 MiB | b96b99701d62b964f92090c46f5dee80416e6c7d7d895ee5bf2ce9baa2800d10 | .glb |
| cmu-batch2/out/cmu_137_15_misc.glb | 2264228 | 2.16 MiB | 13f84de7a3865491e5ea5a85ed2976d2e6768671bf322d521b4fc256eb76b0ae | .glb |
| cmu-batch2/out/cmu_137_17_misc.glb | 2110576 | 2.01 MiB | c0cb5985e873fb3fa64bd9a1e440e78ffb4fd335ed1beac150bf9c1a056c7956 | .glb |
| cmu-batch2/out/cmu_137_18_misc.glb | 2003828 | 1.91 MiB | 392f596f7ac72878bad48e6fac6dedf8d7e848c19b68eb345a80519647ccbfa8 | .glb |
| cmu-batch2/out/cmu_137_19_misc.glb | 2251196 | 2.15 MiB | 35b36001317b6efea2225320ff724354f7ab61529039a89c9dec830d1e916729 | .glb |
| cmu-batch2/out/cmu_137_20_walk.glb | 2139236 | 2.04 MiB | 399896aade55a05c3fb786760007d31e4a0e76ce8e07276c93b64fc2afdbd3bf | .glb |
| cmu-batch2/out/cmu_137_21_misc.glb | 2342348 | 2.23 MiB | 6aafe9c360386a9cbe8080dd52c37ef61bdcd2ae8e7bed4ab5e9d5816198849b | .glb |
| cmu-batch2/out/cmu_137_22_misc.glb | 2165264 | 2.06 MiB | 47c7d22cc1dbfe6b57a4b0ecd5a3c6ac74f402ef057601aea7cfecf324792035 | .glb |
| cmu-batch2/out/cmu_137_23_misc.glb | 2279852 | 2.17 MiB | 0d6587b8721debfaa7ae99724ea57d4d087ab96c54d068031f597876daae3427 | .glb |
| cmu-batch2/out/cmu_137_24_walk.glb | 1871024 | 1.78 MiB | 1c1032c3f99211adfbf6af09b080b5f027d6a337d0f39366dda64cb75db25d39 | .glb |
| cmu-batch2/out/cmu_137_25_misc.glb | 1196180 | 1.14 MiB | 8e2712d9f693686f986f35c8c625aa1f770bd839107874af51a7e4d3b31d1f35 | .glb |
| cmu-batch2/out/cmu_137_26_misc.glb | 2121008 | 2.02 MiB | dac08fa1f76288ab6044cd08b403ec9a84ef8668f5c73e536ed0f1f7a91cd2af | .glb |
| cmu-batch2/out/cmu_137_27_misc.glb | 1850192 | 1.76 MiB | b7ef8c56fe81801e88f8d51f0a785aaf210a9feeea30384c13e869272d2a3a6e | .glb |
| cmu-batch2/out/cmu_137_28_misc.glb | 2308496 | 2.20 MiB | 87262a3f16159a1393c3e59d200c9de802f6eeed456b27594f3a9515dc57f9db | .glb |
| cmu-batch2/out/cmu_137_30_misc.glb | 2240792 | 2.14 MiB | f4f8c6e9f25ef54b7312e6c9bdc06a07bf77e15efd6b1f75c23b9ad226c21f87 | .glb |
| cmu-batch2/out/cmu_137_31_misc.glb | 2191316 | 2.09 MiB | 6afbebd7105a5df9e7a38d8ff14d1b83c30840f99fae668debce21e7f421eaa7 | .glb |
| cmu-batch2/out/cmu_137_32_misc.glb | 2285060 | 2.18 MiB | bf81c6d5d4d0fc2ccf57ecb57a010a29f3e98ede9b955ccec79a64d6871df8cc | .glb |
| cmu-batch2/out/cmu_137_33_walk.glb | 2235572 | 2.13 MiB | 667585120deda8f46879c578e434aa2a8ecadb869ec1af5872d1b042593f80d5 | .glb |
| cmu-batch2/out/cmu_137_34_misc.glb | 1678328 | 1.60 MiB | 55854c7ec4cdd4e182196ba1730407ca0a7f52dc7e5f1baa1d8d39e2cd57917f | .glb |
| cmu-batch2/out/cmu_137_35_misc.glb | 2178296 | 2.08 MiB | cd47fbb5bef1de994c88b3b588894e36f71ed3adf38553742f2f087456229aae | .glb |
| cmu-batch2/out/cmu_137_36_misc.glb | 2204324 | 2.10 MiB | 2504e004a15deedd1c7a47887cf7e5b0008acef19d32d0367acedefaad96ef0f | .glb |
| cmu-batch2/out/cmu_137_37_misc.glb | 2308496 | 2.20 MiB | 331e14692ecbe9cb46fd29f09890e87d68b15d12d14e8cf9e3b902836b737b0c | .glb |
| cmu-batch2/out/cmu_137_38_walk.glb | 2147048 | 2.05 MiB | b611627005c3751764887801a758d48f012841f09e65eee525e10f0ec89ef366 | .glb |
| cmu-batch2/out/cmu_137_39_misc.glb | 2186108 | 2.08 MiB | dc1f0911cc7b9d5dcbd5544f970b64b200dfcb56d05f64411cf084d341d0bdbe | .glb |
| cmu-batch2/out/cmu_137_40_misc.glb | 2157452 | 2.06 MiB | e9f23324cb007e918bc0d20c48843faef36a6f77cb301a597dc0d752baecac4b | .glb |
| cmu-batch2/out/cmu_137_41_misc.glb | 2326724 | 2.22 MiB | d666593ac9c40b5aa8f2ab21b659167f52f12931b8f4f5ba0d79eab695f227bb | .glb |
| cmu-batch2/out/cmu_137_42_walk.glb | 2232980 | 2.13 MiB | 4a84dfdc86ec27f0a0e6fa8ee6dd9b8697768db580a556fdfa59068b8ea94be8 | .glb |
| cmu-batch2/out/cmu_138_01_walk.glb | 1621040 | 1.55 MiB | 995d28d0f146e86cee5a1645a84d42c789e1c5eb05b036c169f900e2a9e1abf5 | .glb |
| cmu-batch2/out/cmu_138_02_walk.glb | 1602796 | 1.53 MiB | 3b42c251da594b0a9f133b5c9c72371bafe594d853484d9231b74832545f66b1 | .glb |
| cmu-batch2/out/cmu_138_03_walk.glb | 1537712 | 1.47 MiB | bfb5d1e3154dcbbfa6083505cb027b695177869ec0f9ebe286e37884eeeca3de | .glb |
| cmu-batch2/out/cmu_138_04_walk.glb | 1550732 | 1.48 MiB | baac3900811c4d16bc3208f3e5e34b9efed65f34cfc06aea9ee035e645512c43 | .glb |
| cmu-batch2/out/cmu_138_05_walk.glb | 1336992 | 1.28 MiB | 576a3f3376359b0816b1864d889cfef12d9fa4f18f018aa4f98d203da85d4be6 | .glb |
| cmu-batch2/out/cmu_138_06_walk.glb | 1355432 | 1.29 MiB | 623740ad77dd361f14884d72c0ef900bbef723301933d25083dd3cd80d2f7246 | .glb |
| cmu-batch2/out/cmu_138_07_walk.glb | 1344804 | 1.28 MiB | 3ab0981b268fdb0c647c8ad3d94faf9cf0ed9a545117af24c4780b4a94a9e5d8 | .glb |
| cmu-batch2/out/cmu_138_08_walk.glb | 1355432 | 1.29 MiB | 4654984d8b3f349c05cfe56db329a5b479773751bef24fee0c4ffbec64b3337c | .glb |
| cmu-batch2/out/cmu_138_09_walk.glb | 1373660 | 1.31 MiB | 07e09fe6394b51504e9955b6fa68dde93a750df85945a8b07aac6858bc20bd2a | .glb |
| cmu-batch2/out/cmu_138_10_walk.glb | 1378868 | 1.31 MiB | aed129ac9452c82042daeb104aec26a26f08dc6f7760e8b527503d8199a4ba09 | .glb |
| cmu-batch2/out/cmu_138_11_misc.glb | 1384060 | 1.32 MiB | b87f5122aa9a99b0e488c200687bc9b65df14c44de6fd20ba40dd7ca2c98a931 | .glb |
| cmu-batch2/out/cmu_138_12_misc.glb | 1305616 | 1.25 MiB | f64c45098c4a5a7c0e5a034024d905c5206ec27d56008aea5189633cd8252569 | .glb |
| cmu-batch2/out/cmu_138_13_misc.glb | 1376248 | 1.31 MiB | 4184cd68b9dfb52bd44ca214ed6d5783f53445529423b4fe1efb9af5caca1330 | .glb |
| cmu-batch2/out/cmu_138_14_misc.glb | 1368436 | 1.31 MiB | 23bedf4ea802a4e78a2246f4b21ff5948c2f1574cb49b9533f6571aaacfd2d40 | .glb |
| cmu-batch2/out/cmu_138_15_misc.glb | 1363244 | 1.30 MiB | e22fb19d41ecbb05773e8cb547bbc8682a2ddeb26034cfd0c1f335754cc06f5d | .glb |
| cmu-batch2/out/cmu_138_16_misc.glb | 1373660 | 1.31 MiB | 3dfa31d1a91f3dbb447a2fda581f94851c995316288054802726260819179e91 | .glb |
| cmu-batch2/out/cmu_138_17_misc.glb | 1381472 | 1.32 MiB | 43881070156305915916915687d9c28d4b3b891397b2a811103bd2d79c95d63a | .glb |
| cmu-batch2/out/cmu_138_18_misc.glb | 1347424 | 1.29 MiB | dea0c79af3792751075f19e6fa3ff7a5c4f9e41bd3d287f2f1e4527997fa3634 | .glb |
| cmu-batch2/out/cmu_138_19_misc.glb | 1394492 | 1.33 MiB | 18f3ce044b3850cd43cc46c0fe39e155ce130eb2512b83c96dc68e6b9d679bc7 | .glb |
| cmu-batch2/out/cmu_138_20_misc.glb | 1389284 | 1.32 MiB | 3c6df22cec6486a1a82a5d8a7fbd3015c867d730422981b69d048112f6970c3c | .glb |
| cmu-batch2/out/cmu_138_21_misc.glb | 1352812 | 1.29 MiB | e1fc25f6314988ec15ce2e86eec16d8aac331a2bcc167636d2b79661dd06612f | .glb |
| cmu-batch2/out/cmu_138_22_misc.glb | 1347424 | 1.29 MiB | 10c98f765fb698c628123e536cd2ae3ed9e816423e36ef30836adfb4e7fa47d1 | .glb |
| cmu-batch2/out/cmu_138_23_misc.glb | 1394492 | 1.33 MiB | 2ed3d24ce513c3d705fb6ff02214eedffa7fefb2e5388be7577fc6a13e584dec | .glb |
| cmu-batch2/out/cmu_138_24_misc.glb | 1423120 | 1.36 MiB | 7a297025ddac0e7a161439060f6d1d8acbe1f398ee78ddd64f06b6ce7c6acf43 | .glb |
| cmu-batch2/out/cmu_138_25_misc.glb | 1326592 | 1.27 MiB | d3fc21d15cfc3c23fa6447b687d960c209bb8b6d86f219dba9ad6d8efd804e9d | .glb |
| cmu-batch2/out/cmu_138_26_misc.glb | 1712164 | 1.63 MiB | 9fcd0560bea11d86b3fa8ccd71628368520493dbcf1af5ecc132e349670e888f | .glb |
| cmu-batch2/out/cmu_138_27_misc.glb | 1706972 | 1.63 MiB | 16cee9cc64923867dfa4b97b62370fa43b9a31c510bc3351dc0678fb2fe93432 | .glb |
| cmu-batch2/out/cmu_138_28_misc.glb | 1719976 | 1.64 MiB | 27e5d9e6e46d380cab5478c81d1fe2c2f74e362054091fa3ee65b45c215b8c0b | .glb |
| cmu-batch2/out/cmu_138_29_misc.glb | 1626232 | 1.55 MiB | 9927e6c2c16d988d1cdea945b7f49a2ee20dd6ef2b6b24da590239be6ae331ca | .glb |
| cmu-batch2/out/cmu_138_30_misc.glb | 1803320 | 1.72 MiB | d85250fa5388f5a3be321a17e2ee1ee293a22f97ac2638aab724dd53c727a352 | .glb |
| cmu-batch2/out/cmu_138_31_misc.glb | 1610608 | 1.54 MiB | 748d387ae619ecceea9acfda9ec3f283b9d844b3eff6dc54e5b8a746bc1f5e75 | .glb |
| cmu-batch2/out/cmu_138_32_misc.glb | 1686140 | 1.61 MiB | e9e28a00ad2b15620fc2d741b611dfa3675f3bbbb22ae3f490667a8a5010c630 | .glb |
| cmu-batch2/out/cmu_138_33_misc.glb | 1774660 | 1.69 MiB | 5431fa29351a8896b222bbc96b651e55a993d9cca6296384c1366f857e95cfed | .glb |
| cmu-batch2/out/cmu_138_34_misc.glb | 1696540 | 1.62 MiB | 91760a36efb1c5c78dbd3e072e036c66741965285d31069200912421b52c8c28 | .glb |
| cmu-batch2/out/cmu_138_35_misc.glb | 1686140 | 1.61 MiB | c171174aabee3f662e61c5cc337f39651e03d2a56ff9403b5270a3037c7a351b | .glb |
| cmu-batch2/out/cmu_138_36_misc.glb | 1798096 | 1.71 MiB | 64f8bb2d8680076be1204b759c306dfca0458d46265b9734626ec2d152b94674 | .glb |
| cmu-batch2/out/cmu_138_37_misc.glb | 1621040 | 1.55 MiB | 719f22e1b6309410d0456674f05bd6aa3459eae43ed82953b42850b0f68ca4a4 | .glb |
| cmu-batch2/out/cmu_138_38_misc.glb | 1722596 | 1.64 MiB | b899ff8ce86fe8205f2d75a1a8b2fcd5a31384f767e16e2b95d4be5b917ade28 | .glb |
| cmu-batch2/out/cmu_138_39_misc.glb | 1665292 | 1.59 MiB | 775e6272ea68708c381837c48344947f96bfa614a77659a945c6984f81657937 | .glb |
| cmu-batch2/out/cmu_138_40_misc.glb | 1628852 | 1.55 MiB | a1320b87728e30315333df728e7c4d474a9a3701e9cd4d93414e3743bd8beac8 | .glb |
| cmu-batch2/out/cmu_138_41_misc.glb | 1605416 | 1.53 MiB | 0307655215efc674712a301951ed4f47d4e1b6844d665de4cfb9c89d7bf28c06 | .glb |
| cmu-batch2/out/cmu_138_42_misc.glb | 1693952 | 1.62 MiB | dbca27d05525111f1e17f35b4175bf17b8dfaf930f116c69865f27c0018b828c | .glb |
| cmu-batch2/out/cmu_138_43_misc.glb | 1581980 | 1.51 MiB | ee2500ccf64a10ea8204694b21698a06bc3302242222f8a50cf86fcf1d0369c0 | .glb |
| cmu-batch2/out/cmu_138_44_misc.glb | 1753844 | 1.67 MiB | ebdd0a523aeb0d7cdcbdd4be7d3f46a0f7e795b4d4105f3ef507f4007150ee5f | .glb |
| cmu-batch2/out/cmu_138_45_misc.glb | 1524676 | 1.45 MiB | d69537f040da87077d51207f56e8bf2a07b02707283703b4837a87e6518aba8f | .glb |
| cmu-batch2/out/cmu_138_46_misc.glb | 1300420 | 1.24 MiB | d5948353986d8120a749e2c9457eabef5b21f428aa45c73016f8c729a0cfe7be | .glb |
| cmu-batch2/out/cmu_138_47_misc.glb | 1540300 | 1.47 MiB | 9e481e1063004f247948b5f383d23942422b8d840b81b1fca289224f1345c31c | .glb |
| cmu-batch2/out/cmu_138_48_misc.glb | 1506464 | 1.44 MiB | 639b2f4bddb411de196a95cca1daeccba403b4de0d0935c405e27628673af3ed | .glb |
| cmu-batch2/out/cmu_138_49_misc.glb | 1503860 | 1.43 MiB | fc79f9aa5bfb445d9cf70824e7a4256b6f8267a419dccd9696c1870bb65b5398 | .glb |
| cmu-batch2/out/cmu_138_50_misc.glb | 1602796 | 1.53 MiB | ad7f225e5125cbae566a63e7a81465da491117889e1d7328c91a87b612d86635 | .glb |
| cmu-batch2/out/cmu_138_51_misc.glb | 1553336 | 1.48 MiB | c259a01b08ce4b0d004149a083f02ef2cc19b6b25ce9f75c605c2dc36160ddd3 | .glb |
| cmu-batch2/out/cmu_138_52_misc.glb | 1662704 | 1.59 MiB | 34e191d6dc69c2ee3b44faa8dfca3e1cecf8baa4c292880d83eacc1a0f911d3a | .glb |
| cmu-batch2/out/cmu_138_53_misc.glb | 1587172 | 1.51 MiB | 0deb850ad79059ed1cb01a9b7a45708822022eb4007ebea9b9f39d71db6e0f7e | .glb |
| cmu-batch2/out/cmu_138_55_misc.glb | 1352812 | 1.29 MiB | 17b523f5aeff4cace0a7c9ea11084a92b028aea011ed78e5288d5c6e5f184260 | .glb |
| cmu-batch2/out/cmu_139_01_misc.glb | 1805908 | 1.72 MiB | 6fc3935c1eb17c3276ca3303c2e8e09343ef0c27ac3d33021b9259b73d1b6350 | .glb |
| cmu-batch2/out/cmu_139_02_misc.glb | 1704352 | 1.63 MiB | 66c644d48bff049d02c17b11a279c343f2a0e6730aca52e1d48d0ced0e5d35f9 | .glb |
| cmu-batch2/out/cmu_139_03_misc.glb | 1735600 | 1.66 MiB | 091cb2d065229b9a37677efdb3116519c4bba068ee78cca76b72c25ef6491fe4 | .glb |
| cmu-batch2/out/cmu_139_04_misc.glb | 1670516 | 1.59 MiB | 01f18c8d382928c2eb683beaf0d40b482a5962ce29ac3d0fe44d02c37decef4a | .glb |
| cmu-batch2/out/cmu_139_05_misc.glb | 1428344 | 1.36 MiB | ae8a6abbf25784f101b9841df13e155bb67ca6831370273af4d8957759563b84 | .glb |
| cmu-batch2/out/cmu_139_06_misc.glb | 1975184 | 1.88 MiB | 79bb412b664ef4bbe06c01ee8ff02d51b2b2951a06925d9382d8ea2514a092b6 | .glb |
| cmu-batch2/out/cmu_139_07_misc.glb | 1423120 | 1.36 MiB | c2c7a35342f76f69cc782b2327d0e51ec7f2625332f7eedc08a28263194f2267 | .glb |
| cmu-batch2/out/cmu_139_08_misc.glb | 1751224 | 1.67 MiB | c0dd6098db09364754c1424a049341aeca2c042d906e15d27910247a997050dd | .glb |
| cmu-batch2/out/cmu_139_09_misc.glb | 1738220 | 1.66 MiB | 2b8495b152f026ddfed5b92237969bfa61b3bf9439cd01feab68de17064c4354 | .glb |
| cmu-batch2/out/cmu_139_13_run.glb | 1998620 | 1.91 MiB | 7ba0acacbb825bebd2f5481d6381bff659d79213d89ff81af3cd36690b4a3850 | .glb |
| cmu-batch2/out/cmu_139_14_walk.glb | 1740824 | 1.66 MiB | a26b765711cde54f48c2a16e92d9c4577893b4d6a544a14c210d5f3682ef4cae | .glb |
| cmu-batch2/out/cmu_139_15_walk.glb | 1798096 | 1.71 MiB | a66251e21487e82c76f9a1745eda6e2c9191d8f39fa361f3d5b13e7e4a5c5a6e | .glb |
| cmu-batch2/out/cmu_139_20_walk.glb | 2118392 | 2.02 MiB | 5c388b60363f7be5f8c6198a0afcef62a9589af9db7ea6c86d81ff8ebe9c17a5 | .glb |
| cmu-batch2/out/cmu_139_21_misc.glb | 1949144 | 1.86 MiB | 9a8111f45a0671878b37c82f06bd66225567f60c2737e5130fffc26495539f6b | .glb |
| cmu-batch2/out/cmu_139_22_walk.glb | 2022056 | 1.93 MiB | ef35903cceed67fa284f3924a4d04e03d5da559cb515f440156b671adbd1fefa | .glb |
| cmu-batch2/out/cmu_139_23_walk.glb | 2131424 | 2.03 MiB | 98db39b730e6582bf38a8e6d145bd1f8c967dae6b25a9ba3d0ab0d5b95a89e22 | .glb |
| cmu-batch2/out/cmu_139_24_walk.glb | 1561148 | 1.49 MiB | 580ef4b777665a96d8c91fe7a79bb09aae2c3b5c5ac548fae760c38b1a646530 | .glb |
| cmu-batch2/out/cmu_139_25_misc.glb | 1527296 | 1.46 MiB | 5d5beb9d274b6a4be4666a7cf0c1dae8b2d6833bad1ac679b01cd84bee1aad43 | .glb |
| cmu-batch2/out/cmu_139_26_misc.glb | 1519484 | 1.45 MiB | 584098ec4ad6180645b4363a8aec4b9cceaa03abff91ea5b1daeb527ce509680 | .glb |
| cmu-batch2/out/cmu_139_27_misc.glb | 1568960 | 1.50 MiB | d5281ff4d8aca6f9e3664d9abea557378c4ab92f66f02f86b775b070a537487f | .glb |
| cmu-batch2/out/cmu_139_29_walk.glb | 2191316 | 2.09 MiB | 686d419bf99da29e3bf9312bec9b62e232c09f33b59a9f250a47aefe0192c2ea | .glb |
| cmu-batch2/out/cmu_139_31_walk.glb | 2191316 | 2.09 MiB | 63b9571ab288b4e36654b80a836470057fabbd930edf1edf18446521ae58d0be | .glb |
| cmu-batch2/out/cmu_139_32_walk.glb | 2329316 | 2.22 MiB | ab726ef0099802fc3db83e5a30ad8c478eece6d176f676a17369656160e31fb4 | .glb |
| cmu-batch2/out/cmu_139_33_walk.glb | 2209544 | 2.11 MiB | e9d15ded98bea3976c560ada3d40f0af9effdf96988467d012352c2ec8f6e70d | .glb |
| cmu-batch2/out/cmu_139_34_walk.glb | 1826756 | 1.74 MiB | 8b0f3a2032db246526d74485c11e64090711a522ae3d0e3616c67d7ad3542c60 | .glb |
| cmu-batch2/out/cmu_13_01_getup.glb | 2300684 | 2.19 MiB | b55a6885217105d5785c7d4545f47fdf79a0d4a60d7e9a8302c3fbdb38578b3a | .glb |
| cmu-batch2/out/cmu_13_02_getup.glb | 2227756 | 2.12 MiB | 6e1fd480b21132e2ea81f11c559d2ffced8619128c9ab2788990acfce2d80ef3 | .glb |
| cmu-batch2/out/cmu_13_03_getup.glb | 2305876 | 2.20 MiB | 276a2f997c4c7c3aa7b1248ba39b17df1ff68a2a54dbb209af86230a48b8eed7 | .glb |
| cmu-batch2/out/cmu_13_04_misc.glb | 2334536 | 2.23 MiB | 47c08a0cb2f0c7648221805ff9c0dbe56bc2cd6307bfb191128d2a68bb9dada8 | .glb |
| cmu-batch2/out/cmu_13_05_getup.glb | 2243380 | 2.14 MiB | a6a0671cd3f214a7d1deb7be223b15641b06560821191d553da90a2d5aad821a | .glb |
| cmu-batch2/out/cmu_13_06_getup.glb | 2246000 | 2.14 MiB | 20a2fd2373d8596578d56bf82ddf6c6f466f5c384ebac8d7b175d8e3510e2b10 | .glb |
| cmu-batch2/out/cmu_13_07_misc.glb | 2040268 | 1.95 MiB | 193d3aa0d90ba549490b4f0754b50a0a78a41ba6f2e697d1519c869648e83508 | .glb |
| cmu-batch2/out/cmu_13_08_misc.glb | 2139236 | 2.04 MiB | b62fe6450f2f550a16ad0dfb5dba00a11e5386e5bb3a49e924fd94f80c477939 | .glb |
| cmu-batch2/out/cmu_13_09_misc.glb | 1813720 | 1.73 MiB | 8a538fd2ea523223e2d7b9e1c3b504df7b2d2d0c93a6b53122e5f656c2d29e14 | .glb |
| cmu-batch2/out/cmu_13_10_jump.glb | 2342348 | 2.23 MiB | f3712cc0d405ed22faee1aedd308b65cee5d35a0c7f7dec8a5f40a82dcbc9ed0 | .glb |
| cmu-batch2/out/cmu_13_11_jump.glb | 1365844 | 1.30 MiB | 99dc394bb0ea96463016147e3e9ffeb4d0dae0a34dd9348231e99a230dd13b2e | .glb |
| cmu-batch2/out/cmu_13_12_jump.glb | 2214752 | 2.11 MiB | 513872dc8b7103193348562b88f7f1ac97ba643fac5f4f91610e3e5bc5ae2c92 | .glb |
| cmu-batch2/out/cmu_13_13_jump.glb | 1381472 | 1.32 MiB | 9cda0cd80efa8b57bb1908844484704652b4c6aea68a26c98ecd4450091a5045 | .glb |
| cmu-batch2/out/cmu_13_14_misc.glb | 2147048 | 2.05 MiB | 89b31f4c551bd31d510cf5f53a727877fa1d84d592d9fefa1d6f4fbc83815044 | .glb |
| cmu-batch2/out/cmu_13_15_misc.glb | 2337124 | 2.23 MiB | f5bda0d2743c4fa44db9b4ca7193c1e40eac5e109d4091c6468a5fb5e204cbbb | .glb |
| cmu-batch2/out/cmu_13_16_misc.glb | 2279852 | 2.17 MiB | d8a0f23cce1f2dad693eb770a326f54549557c2b589b507324eca3e1c65be0d7 | .glb |
| cmu-batch2/out/cmu_13_18_punch.glb | 2212132 | 2.11 MiB | 0d5814b55fd04fdba033b289adddd0102deb42f42faf4da64631df933e1f5ce3 | .glb |
| cmu-batch2/out/cmu_13_19_jump.glb | 1373656 | 1.31 MiB | 9afbc0a876716e824c22da2af87985cda09cf335adefb974044431007787c3f0 | .glb |
| cmu-batch2/out/cmu_13_20_misc.glb | 2337124 | 2.23 MiB | 0b6aab40e9630b2598cbd5f830e0630079dab728a70c64201ee81637ef1a37f1 | .glb |
| cmu-batch2/out/cmu_13_21_misc.glb | 2277248 | 2.17 MiB | bbf5300ce9990905ac03eeff844e5d0964bb466890785b0823e1d05481db3b70 | .glb |
| cmu-batch2/out/cmu_13_22_misc.glb | 2269436 | 2.16 MiB | bb835748d287b6a8cb03350cbdcf01bd6c3dede04f9ef205a7b2090897952e17 | .glb |
| cmu-batch2/out/cmu_13_23_misc.glb | 2259004 | 2.15 MiB | 4337f0ee35d1728c2e6ed067ceda7cb25a551bcadc3ea64ea18436281bdecdb4 | .glb |
| cmu-batch2/out/cmu_13_24_misc.glb | 2264228 | 2.16 MiB | 882dbf62910d6b20f9a2260040a9a512ff163a298cca3608f4571234b2028b27 | .glb |
| cmu-batch2/out/cmu_13_25_misc.glb | 2256416 | 2.15 MiB | ccbfc00fe26f66c54155680841f7abe8003ca6e6751b3c188200658988c0358a | .glb |
| cmu-batch2/out/cmu_13_26_misc.glb | 2222564 | 2.12 MiB | f44fcc5238c781925e3189b86b9879bc10a292a1e88f208b6885614a936739a6 | .glb |
| cmu-batch2/out/cmu_13_27_misc.glb | 2303288 | 2.20 MiB | b80974ac54d080dde8af75bdafa0ea9813efaf780c9665b04612f42acaf9b6ad | .glb |
| cmu-batch2/out/cmu_13_28_misc.glb | 2287664 | 2.18 MiB | 41a5ecb45318009dbfe557cc2190a9a560bf651c3d0244573ce6ef0787f6212c | .glb |
| cmu-batch2/out/cmu_13_29_jump.glb | 2292872 | 2.19 MiB | da8236b64022819bea64a78b81c011de4e5c23981823536e81a2f7a1f56e74b8 | .glb |
| cmu-batch2/out/cmu_13_30_jump.glb | 2165260 | 2.06 MiB | bbd7caf7c94e194ab2e517874352060791e7a28608e428e79fbd3124548e0587 | .glb |
| cmu-batch2/out/cmu_13_31_jump.glb | 2217356 | 2.11 MiB | 3f94e354d4674de8d03e3b8689e11d3928b253a804e7400ec02c9a8bed042417 | .glb |
| cmu-batch2/out/cmu_13_32_jump.glb | 1313556 | 1.25 MiB | 2c97771cd1730b1426106eb8be50b2b923abf642d3757bd9eb8884eedd8f1737 | .glb |
| cmu-batch2/out/cmu_13_33_misc.glb | 2071516 | 1.98 MiB | 88923e5ce9a04d451ee4b1e5ae867dbd2d5b8a0a1317c5d8dcabeefe30b6ba46 | .glb |
| cmu-batch2/out/cmu_13_34_misc.glb | 2016832 | 1.92 MiB | 94073f56d533bc3becb75e3d94868fc4b7d32e79193e3119f5d571e04134f313 | .glb |
| cmu-batch2/out/cmu_13_35_misc.glb | 1876216 | 1.79 MiB | 85714a51e7262fba2e0aacb205f0cd446a3aafc4a8a854e06ca2904052904cf2 | .glb |
| cmu-batch2/out/cmu_13_36_misc.glb | 1993396 | 1.90 MiB | 19e2e7235b2f7cde4f28007bf5c002d07868e8ad3da2079a81185be90eb83fab | .glb |
| cmu-batch2/out/cmu_13_37_misc.glb | 2058512 | 1.96 MiB | ba40ff1ea9616f16994516ec6c6a26ce5bcfc3e00a6498f19fa46386845fbdc8 | .glb |
| cmu-batch2/out/cmu_13_38_misc.glb | 1904876 | 1.82 MiB | 508361852f819bec5c08e1ec941cf613a34349a2b3ce27c525f4f5d667f42c11 | .glb |
| cmu-batch2/out/cmu_13_39_jump.glb | 1323984 | 1.26 MiB | 301e6dbad320139f82a287d11a3798035cb0cd93e1ff9fb4397742f39d8f136a | .glb |
| cmu-batch2/out/cmu_13_40_jump.glb | 1303024 | 1.24 MiB | 38ad10c0048392449c7bdf002f9d850b34be5c45fdca9bb831444ca5d998e5e4 | .glb |
| cmu-batch2/out/cmu_13_41_jump.glb | 1334400 | 1.27 MiB | 744725234047cdc45ac78aecb7fb4d075b0c6d49188c83524661dd0b0f7ee6fa | .glb |
| cmu-batch2/out/cmu_13_42_jump.glb | 1355432 | 1.29 MiB | 29f0bb55b61c3cc7c5750024cf9a88abe9efb94c4ffb4065ad442892cad8032f | .glb |
| cmu-batch2/out/cmu_140_04_getup.glb | 1813720 | 1.73 MiB | dfb72226d458b348605bf9d92c8a8b6e896e78136455539a9cefa0512d9fb965 | .glb |
| cmu-batch2/out/cmu_140_05_misc.glb | 1112544 | 1.06 MiB | f063ca9b1be9bb52d389cbdacfee7d87070cd55bca4aa44c58bbcec4a1f2ed3b | .glb |
| cmu-batch2/out/cmu_140_06_misc.glb | 2256416 | 2.15 MiB | c3b01586234368b2bdc96fe3f5d111926297a38bca2652a88723ee3975773f8f | .glb |
| cmu-batch2/out/cmu_140_07_misc.glb | 1899656 | 1.81 MiB | f003b061fae70674adaccd9c54dfaa488fd70ec1a5bb3deb06eb2f93c9d891e5 | .glb |
| cmu-batch2/out/cmu_140_08_getup.glb | 1680916 | 1.60 MiB | 047c6ff3fcbbabc203bb60773125ad8ea963693842247b7a377a49580d15d2c5 | .glb |
| cmu-batch2/out/cmu_140_09_getup.glb | 1626232 | 1.55 MiB | 393478b163bd658e7c05f064571b040ecc7abd49e7f64a3c100aee312c1cbe2e | .glb |
| cmu-batch2/out/cmu_141_07_walk.glb | 1289992 | 1.23 MiB | 2f6abc3293fa9c98d1effaaf70d7a2648a34a0aaa065d1aa4d3d4ed7fd4b17f3 | .glb |
| cmu-batch2/out/cmu_141_08_walk.glb | 1310968 | 1.25 MiB | 42959218c31ce8891617e587488b57513b1c21c79a6f124bc0625a25b36adcca | .glb |
| cmu-batch2/out/cmu_141_09_misc.glb | 1248276 | 1.19 MiB | e136929e073e11ef11bcbf620c70174e8171f8a3ba51fe8402e1717cbc00a435 | .glb |
| cmu-batch2/out/cmu_141_13_misc.glb | 1334404 | 1.27 MiB | 60c21b1073c07fd2f247840554d8d9b6aca0859698ac37026d1ce399a38714ea | .glb |
| cmu-batch2/out/cmu_141_15_misc.glb | 1852780 | 1.77 MiB | 8587c05a6e9b89f38f6497a63b185fa15b36e252767633e20fefce8813cb3304 | .glb |
| cmu-batch2/out/cmu_141_16_misc.glb | 1289992 | 1.23 MiB | 7aef94f1e00b4d479dd6078d69f6d8185677f0f288adab850c904d08816b73f8 | .glb |
| cmu-batch2/out/cmu_141_17_misc.glb | 1459592 | 1.39 MiB | 8c5355615ee508cf866059973620260dfda4848441926469a91ea95aa9cd77dd | .glb |
| cmu-batch2/out/cmu_141_18_misc.glb | 1347424 | 1.29 MiB | e54671c2642a1c6b122519b9b9dcfcdb70895663a7c20291b68f9b58fe45fced | .glb |
| cmu-batch2/out/cmu_141_20_misc.glb | 1592396 | 1.52 MiB | 99a3437ea741f8c020d1163859cc56f5b5b751102569adeab1b1e12a95746542 | .glb |
| cmu-batch2/out/cmu_141_21_misc.glb | 1271776 | 1.21 MiB | 3749c54e2faeca140c844bd5649400e73e2395f3271a48716f6945575bf583a7 | .glb |
| cmu-batch2/out/cmu_141_22_misc.glb | 1224840 | 1.17 MiB | 9ba2a71a15a81c0fb9f790f7065c186114fe9a39cb12885cf8b6dcca7822b443 | .glb |
| cmu-batch2/out/cmu_141_23_misc.glb | 1261360 | 1.20 MiB | 3e677a22636e3f0283684b14b611f4d56da789f3e6de94570e5a1e3c3714e14c | .glb |
| cmu-batch2/out/cmu_141_24_misc.glb | 1263964 | 1.21 MiB | 088c345623a37fea2ab98f0b74c2cc6ccb65a4035b40d21ff5dec5d0586c25c3 | .glb |
| cmu-batch2/out/cmu_141_26_misc.glb | 1355432 | 1.29 MiB | aeb27bb2746143d66f811afc0c0338ac065505f1df1b6ac1c7a7b1c3381a5c1b | .glb |
| cmu-batch2/out/cmu_141_27_misc.glb | 1456988 | 1.39 MiB | 479135bd0a26a44a86205510a1f2d44c5a67caf1ae141cb16f637729ba5b1d56 | .glb |
| cmu-batch2/out/cmu_141_30_walk.glb | 1563736 | 1.49 MiB | 164d06c7ba66eaf026ed65de10809cffbe37e9f204e27c6cbe18d1327fec33ac | .glb |
| cmu-batch2/out/cmu_141_31_walk.glb | 1532488 | 1.46 MiB | 15b78241b919821dc5529c421c1edfbdd7a9632b09485a6db572a0e8719657c7 | .glb |
| cmu-batch2/out/cmu_141_32_walk.glb | 1673104 | 1.60 MiB | a81bae92c5374a037fd515845738890d6c5c2cd9195c5be3b255bdd0d06fd7f6 | .glb |
| cmu-batch2/out/cmu_141_33_walk.glb | 1785092 | 1.70 MiB | 534ff3d2881e26b27b8f6748e648238110a95426325a5d1d3e528cdfe27afdf4 | .glb |
| cmu-batch2/out/cmu_141_34_run.glb | 1300420 | 1.24 MiB | 21beb98aaf0d8931f3e6106cbd999c7ec0134c4a43895387312312932a82ccd2 | .glb |
| cmu-batch2/out/cmu_142_01_misc.glb | 2337128 | 2.23 MiB | 042fcb2b0dd98e669a8bc00712da8473db4fb1ef410c84b8e2e95a8cdd26159d | .glb |
| cmu-batch2/out/cmu_142_02_misc.glb | 2321504 | 2.21 MiB | a729548d8aeffb6805b7881560403b90f2545291da5dc1fafe63954e5b769f57 | .glb |
| cmu-batch2/out/cmu_142_03_misc.glb | 2149640 | 2.05 MiB | 23d0c0015331b826aac38eaab9c7ec86c2230b08c81af940ba339925669aa57c | .glb |
| cmu-batch2/out/cmu_142_04_misc.glb | 2311100 | 2.20 MiB | 3d45e6a93722ad1ed58f3df6da153ecea94cde20bd23fe1e0e14a4fb8646b4cc | .glb |
| cmu-batch2/out/cmu_142_05_misc.glb | 2264228 | 2.16 MiB | 8762a0fc74f2dfd1266884c051b27d7c1fac13d652aef3fc77195e83852a439f | .glb |
| cmu-batch2/out/cmu_142_06_misc.glb | 2243384 | 2.14 MiB | 285e017ddfc1ac2757444b61674f62bbe8eaaea55a2d578e511b26e55de80355 | .glb |
| cmu-batch2/out/cmu_142_07_misc.glb | 2308496 | 2.20 MiB | 41a21daba95cc3b7eabe979e10c9962896d52f021b85630b1d762ad171cc6c38 | .glb |
| cmu-batch2/out/cmu_142_08_misc.glb | 2225168 | 2.12 MiB | ede4c1a370f9883d56894acf948a87278b7c34d68630101d4080e11efbf5dd04 | .glb |
| cmu-batch2/out/cmu_142_09_misc.glb | 2253812 | 2.15 MiB | dd9d80b1c107110731aca1bf3f98f874072b1557a4bb51d4e9037d0edc6f7d9e | .glb |
| cmu-batch2/out/cmu_142_10_misc.glb | 2269436 | 2.16 MiB | d79ff359a494cdbbd945b1dbc4d20322818e313e2827bcfb4de3ca84f96f6550 | .glb |
| cmu-batch2/out/cmu_142_11_walk.glb | 2313692 | 2.21 MiB | d0dcd1bd77a8b1dcbc064e64713120c624e89e7547576be479799105d11727e3 | .glb |
| cmu-batch2/out/cmu_142_12_misc.glb | 2321504 | 2.21 MiB | 7bf3f84ad6400d463194107fbe6b4d39fd815225d4002247472fd163a6795faf | .glb |
| cmu-batch2/out/cmu_142_13_misc.glb | 2316308 | 2.21 MiB | d212866669559cb7efd30970664a6dea4c58850839024ed4ead203d9feb58ad9 | .glb |
| cmu-batch2/out/cmu_142_14_misc.glb | 2178296 | 2.08 MiB | 02741710b9b8e35aaeddc122bbcb19edc675483bbf96c910da033d84b64e4924 | .glb |
| cmu-batch2/out/cmu_142_15_misc.glb | 2261624 | 2.16 MiB | 90490177eb5c4b9784dcd4a27328008b7cb0d1595eca947bd77994f691df8ebf | .glb |
| cmu-batch2/out/cmu_142_16_misc.glb | 2261624 | 2.16 MiB | 329b656eccc85152ce178d105515a8b270d00a11b351d7f59cc5198f6d61e149 | .glb |
| cmu-batch2/out/cmu_142_17_misc.glb | 2248604 | 2.14 MiB | ed8096b4b3faca495c77faa740812d315593c6031c14cd33af6c88370b944d0e | .glb |
| cmu-batch2/out/cmu_142_18_misc.glb | 2256416 | 2.15 MiB | 24e0b19fdcaefba2fe8a2a20373ab192e2b7898f42e47a54f8f32b222b8bf9e6 | .glb |
| cmu-batch2/out/cmu_142_19_misc.glb | 2266816 | 2.16 MiB | 37fadedd2492865c2ed33c429c2975ff20134cfd0480c08c2ccc08a34d53e89d | .glb |
| cmu-batch2/out/cmu_142_21_jump.glb | 2014244 | 1.92 MiB | 6886e07f3b7368674b3b2443332af0eb9f02d2c86e3a2c509363b3dce9439ee7 | .glb |
| cmu-batch2/out/cmu_142_22_walk.glb | 2331932 | 2.22 MiB | 8bff6cf708284247989567e645ff4ca9b0fe20151270486264b6a4bc31179e62 | .glb |
| cmu-batch2/out/cmu_143_03_run.glb | 1250864 | 1.19 MiB | 3a17f71b079ce7a0895a9b276c3307c291a76d528eb9308c85f679cd8955efbc | .glb |
| cmu-batch2/out/cmu_143_04_run.glb | 1800716 | 1.72 MiB | 881dc648551fa5f410ec76709195b9548c8cd83787f2baa0b5a82736b768221a | .glb |
| cmu-batch2/out/cmu_143_05_jump.glb | 1316176 | 1.26 MiB | 4751d99f1317858ea3f99a719794303788f827d495147964d5acb660480ec340 | .glb |
| cmu-batch2/out/cmu_143_06_jump.glb | 1350028 | 1.29 MiB | 64b78c738348e85a1a26621e32102c3b1c6bf1c02a4f628d9b7f387a1d5fc1ed | .glb |
| cmu-batch2/out/cmu_143_07_jump.glb | 1456988 | 1.39 MiB | 35e8008be25f78152e58731910892c8d725a2c1c9cfcea418fe2b40b3d8813ac | .glb |
| cmu-batch2/out/cmu_143_10_walk.glb | 1469992 | 1.40 MiB | 6dcbce8e15a5669e88e6a8d1b1346eaa8f0f571cf5b198dd5d31f8b7a59209c0 | .glb |
| cmu-batch2/out/cmu_143_11_walk.glb | 1522088 | 1.45 MiB | 8cd95b7744fee279fd240bf6d7dcbd4c1c286760895846817485303528635e56 | .glb |
| cmu-batch2/out/cmu_143_12_walk.glb | 1480424 | 1.41 MiB | d9decbf72ada19f7ff00a6699010d050cad8285fdd055561d3d49581b6e278be | .glb |
| cmu-batch2/out/cmu_143_13_walk.glb | 1472612 | 1.40 MiB | a25c565fe19823f789b58bbd6feb5436e5255b884850b7c5775f9bf1e6cb24a4 | .glb |
| cmu-batch2/out/cmu_143_14_walk.glb | 1566356 | 1.49 MiB | b6c7250cae6e2b58a16c8ea806fe1a65d43a63b62f9d2acc9739d8cc223cb4a9 | .glb |
| cmu-batch2/out/cmu_143_15_walk.glb | 1555924 | 1.48 MiB | 259aa20378c2b1ce448db45a5c7f77c1fd87bc9b94d2d3a1b70472603d5b4c98 | .glb |
| cmu-batch2/out/cmu_143_16_walk.glb | 1493428 | 1.42 MiB | 96311b7cf12f519247d4f2c9ac96e8f50f7769992c932855a04236fe360b3e1c | .glb |
| cmu-batch2/out/cmu_143_17_walk.glb | 1506464 | 1.44 MiB | c79257c8b269225002a40e622ad4ff0d2986afac80a516290005030e1b6538dd | .glb |
| cmu-batch2/out/cmu_143_21_misc.glb | 2217356 | 2.11 MiB | 344809a0688d5221689f7712ecf77cc8608cfafa15ef748a20ddf5fcda6e1900 | .glb |
| cmu-batch2/out/cmu_143_25_misc.glb | 1524676 | 1.45 MiB | 6cf3d3c61c46ed6fa3a9d8cff07abaca79406d8d17c296fd8dc7fa5b9ecd9e57 | .glb |
| cmu-batch2/out/cmu_143_26_misc.glb | 1509052 | 1.44 MiB | 7480881c974f05edeb05d042dfe3ac6244c8b650f417f550bced1056caf3f970 | .glb |
| cmu-batch2/out/cmu_143_27_misc.glb | 1553336 | 1.48 MiB | 057ad465d1234b97ad93c1d3c64263562d141fd5ca0fa78eabb8aa65ed027377 | .glb |
| cmu-batch2/out/cmu_143_28_contact.glb | 1514276 | 1.44 MiB | 2213f0863063cdd4992e732ddff37f583b95d4eeb44103a2dcd3d8dd0cdef48d | .glb |
| cmu-batch2/out/cmu_143_29_misc.glb | 1798096 | 1.71 MiB | 1b7ec129d47b5cf00d412fe211035537d114763f965a91a16acfe68c887548ab | .glb |
| cmu-batch2/out/cmu_143_30_misc.glb | 1336992 | 1.28 MiB | 5a8733eee6ee91d7eaf29f27f029bdbfe411aae1f9cce24753cc6cf0a34761cc | .glb |
| cmu-batch2/out/cmu_143_33_misc.glb | 1329180 | 1.27 MiB | 100f1c51f00447ee84089726f3549eb8858b3677763f221a0761020412b9d5fe | .glb |
| cmu-batch2/out/cmu_143_36_misc.glb | 1589792 | 1.52 MiB | 7a7f22f2665248777e87085347a412c6f1c0e8e0deb26f64b04734034c35bb47 | .glb |
| cmu-batch2/out/cmu_143_37_misc.glb | 1454368 | 1.39 MiB | 6392744588a81e1ff1c27c05a7c0befa826229fefff75b020a0e62eeaa71a59b | .glb |
| cmu-batch2/out/cmu_143_39_walk.glb | 1800716 | 1.72 MiB | 654260696cb9e8090ffb3f8ae5c4d666f9490c6d27744b6ed03a792f470ec75c | .glb |
| cmu-batch2/out/cmu_143_41_walk.glb | 1855400 | 1.77 MiB | b176900d9491e17064522765263383f614be1309ff9f9029df2586eb282bac9a | .glb |
| cmu-batch2/out/cmu_144_01_misc.glb | 2162672 | 2.06 MiB | c2163108bb4d723e1c3c842b15b5e97c976395187c930e1fd5d46fbe420db302 | .glb |
| cmu-batch2/out/cmu_144_02_misc.glb | 2305880 | 2.20 MiB | 1a70867743f2d4b8d7697e7b8d62717a6706e94dee516e52bbb9f01c9d74f0e6 | .glb |
| cmu-batch2/out/cmu_144_03_misc.glb | 2261624 | 2.16 MiB | 77042122c324c597435da5a6be4e8d9526dde447e326728ecaf39562aace0e5d | .glb |
| cmu-batch2/out/cmu_144_04_misc.glb | 2217356 | 2.11 MiB | 0fb8d05154e6a26a813ca982cf285738f05aeb07e94a2f0b7817ecc5732dceae | .glb |
| cmu-batch2/out/cmu_144_05_kick.glb | 2305880 | 2.20 MiB | 3216c046ae7b2d2640aa1b2127008525bed1f55c2b334f09a58c7e5b6a33e334 | .glb |
| cmu-batch2/out/cmu_144_06_kick.glb | 2277248 | 2.17 MiB | f3c9891431026fac0e66bcf8625538036e771f6f183f2025fb6222c0241a9df1 | .glb |
| cmu-batch2/out/cmu_144_07_misc.glb | 2157452 | 2.06 MiB | 6c51dd4e8b2d94e5e1db4974514db8ee17e84fe99318ecc3c8edb9f505a61d5c | .glb |
| cmu-batch2/out/cmu_144_08_misc.glb | 2212136 | 2.11 MiB | 762e57365c25adffd7297bb20b54efdcb8fb3f9c5b02d4f47274a1a4c5eed612 | .glb |
| cmu-batch2/out/cmu_144_09_kick.glb | 2196512 | 2.09 MiB | 273869662ebc6281a4a473820bbfa617284e151cf7bc8453bc9213a479b797c5 | .glb |
| cmu-batch2/out/cmu_144_10_kick.glb | 2235572 | 2.13 MiB | 7ad4c9b617dafa485294561a877cbaa48dbbcbc147ab016f27f0a4895c484da3 | .glb |
| cmu-batch2/out/cmu_144_11_misc.glb | 2212136 | 2.11 MiB | 91f7572b7bf9d56dc355a26af9e81cba2352d154ee02e389733f722426327e9c | .glb |
| cmu-batch2/out/cmu_144_12_misc.glb | 2329316 | 2.22 MiB | 6611ecb44681ee3dc0f9fa301595e8a5f05d843ea77461166d2ca8a47d130c5c | .glb |
| cmu-batch2/out/cmu_144_13_punch.glb | 2107988 | 2.01 MiB | e0b15cdaaca84cb17d56adae5c4dd4e837fcc9b39eb2aa8e898117fc4fbf4368 | .glb |
| cmu-batch2/out/cmu_144_14_punch.glb | 2165264 | 2.06 MiB | 11048db06656070438a0e4d4cb285564f5ff189b2ba81e19942ea272bb193ff5 | .glb |
| cmu-batch2/out/cmu_144_15_misc.glb | 2324120 | 2.22 MiB | 6077319c263a3bb035a809ecedb5ecb2529d891d38759cad402966427693136d | .glb |
| cmu-batch2/out/cmu_144_16_misc.glb | 2243384 | 2.14 MiB | 31df383c9cab08714644a12462e300921db34c534ff08fda5712f89d26735d30 | .glb |
| cmu-batch2/out/cmu_144_17_misc.glb | 2318912 | 2.21 MiB | 6c4be3ce47bb2b96b255bc45b229ec3d139cca27b17228fa961a65985c6f89f8 | .glb |
| cmu-batch2/out/cmu_144_18_misc.glb | 2248604 | 2.14 MiB | fe795e22430676ca0264ed992f976a0840fef1570f644cae0afa9d401b02cb24 | .glb |
| cmu-batch2/out/cmu_144_19_misc.glb | 1321368 | 1.26 MiB | 444663d0e735e12349319489ae79f1f3add10caf73833148ea7d9890b39e76fc | .glb |
| cmu-batch2/out/cmu_144_22_misc.glb | 2337128 | 2.23 MiB | d4b3bedb9daa336fd13fa8667b48cf948841b4d89296cc114e93b0e8d132ad2f | .glb |
| cmu-batch2/out/cmu_144_23_misc.glb | 2204324 | 2.10 MiB | 571274991eaf271a202c371096aab40b5d55f39b55bfabcbc2c0940d804f7792 | .glb |
| cmu-batch2/out/cmu_144_24_misc.glb | 2318912 | 2.21 MiB | b7a3c9fa6c07bcec9b204e1d7a41092a8610c01da452c54fa644e4cd6731ebde | .glb |
| cmu-batch2/out/cmu_144_25_misc.glb | 2337128 | 2.23 MiB | 7062bb1e530f0bb6db6aec15d28675c40a3766e63e5b0dfe9618e695e17bd7c4 | .glb |
| cmu-batch2/out/cmu_144_26_misc.glb | 2339744 | 2.23 MiB | fc4df965ac265cacfa1411f7d160a3748f70c273e4bf205bac4c37eeac1ae43f | .glb |
| cmu-batch2/out/cmu_144_27_misc.glb | 2248604 | 2.14 MiB | 76d6d837e99515959ee537b355c5401e4d19af3e4ae0129121fb27f97c5561b1 | .glb |
| cmu-batch2/out/cmu_144_28_misc.glb | 2285060 | 2.18 MiB | bbb2ee264723d11712a9cdfb5f844d8ff30a11fe7e88c293f7763c1bbc6c93c5 | .glb |
| cmu-batch2/out/cmu_144_29_misc.glb | 2243384 | 2.14 MiB | 2c1b62660dfa8861a664982a7884036dce9ff181ebad1dde88c4a2e19dbada9b | .glb |
| cmu-batch2/out/cmu_144_30_misc.glb | 2269436 | 2.16 MiB | 2061ba59ca2ee792fd0e8bdfb1691e1b598ff556d3f1e5ee2327aeaceef72dfd | .glb |
| cmu-batch2/out/cmu_144_31_misc.glb | 2240792 | 2.14 MiB | c08bc9b1d9032e385344ab3815c71ea6371602f904d93e2f960aceb57c4c985e | .glb |
| cmu-batch2/out/cmu_144_32_misc.glb | 2326724 | 2.22 MiB | 21ea5bb7fa4bc0ce3bf1de207d0b7e58e79b3c86b69ffd9e2757da54c75827b9 | .glb |
| cmu-batch2/out/cmu_14_02_punch.glb | 2272040 | 2.17 MiB | f30189923273910f8731005dd0a1d7ea94a2efd5c957b65070ee5a9ba0b9fb4a | .glb |
| cmu-batch2/out/cmu_14_03_punch.glb | 2298064 | 2.19 MiB | 2f895080e628b96ade79862f85d57e48498584c485a9c55532ca54f1cda0d892 | .glb |
| cmu-batch2/out/cmu_14_04_misc.glb | 1589788 | 1.52 MiB | e32571e8c690e615f61124d7269063f8025387306e661dbb278092d306bf6cb4 | .glb |
| cmu-batch2/out/cmu_14_05_misc.glb | 1647076 | 1.57 MiB | 7e1d616ab04bc775c787a6db37379d979a73d2c793a055f9162e82e2724c9294 | .glb |
| cmu-batch2/out/cmu_14_06_jump.glb | 2259004 | 2.15 MiB | 4ca696a821f979746f28924ecda72d1eaef2eb5da10aac600c70f57cab940966 | .glb |
| cmu-batch2/out/cmu_14_07_jump.glb | 2251192 | 2.15 MiB | 4f074bc4987dcd40502762c5f0b149c18feb6df45b1d5569e9df2bfb1965e1a4 | .glb |
| cmu-batch2/out/cmu_14_08_jump.glb | 2235568 | 2.13 MiB | db064612b03a21c4186992763558a0da9d439692902481e216745427d645901f | .glb |
| cmu-batch2/out/cmu_14_09_jump.glb | 2318912 | 2.21 MiB | efb8ccfce48574f378cbefc54e979d1083eef5fe6f60a74978a0d2b7d7931f15 | .glb |
| cmu-batch2/out/cmu_14_10_misc.glb | 2321500 | 2.21 MiB | 1bb9a40750fb9d8bfc7c5b84be645b92cf11fb79501ac67252dd965562d592a8 | .glb |
| cmu-batch2/out/cmu_14_11_misc.glb | 2321500 | 2.21 MiB | abb421e771448efa0f2b06bd98a4b63fe8c56994a8ab95f0553f902aa0e50a94 | .glb |
| cmu-batch2/out/cmu_14_12_misc.glb | 2290252 | 2.18 MiB | 53584110599e5cb4ec6823e3ff7f62cc4186cdab28e8920c1f706866d7f4e283 | .glb |
| cmu-batch2/out/cmu_14_13_misc.glb | 2311100 | 2.20 MiB | e22d9d067860c7700d590358833fef1193335ea61ca61c6b6f8148934d2a2154 | .glb |
| cmu-batch2/out/cmu_14_14_jump.glb | 2308496 | 2.20 MiB | f28fe32d43a66f0d89511e8d9d9dd39e04d45269948e70dfcec6d86d0c1eec00 | .glb |
| cmu-batch2/out/cmu_14_15_misc.glb | 2287664 | 2.18 MiB | ce7005336cb368c0b37beb5137666375c771a6bb88c884b904d53baba2ea111a | .glb |
| cmu-batch2/out/cmu_14_16_misc.glb | 2344936 | 2.24 MiB | 099cfe6e7468747f38bafa0bc40d521c20bc9dea9b39bab471587a1aa84509b4 | .glb |
| cmu-batch2/out/cmu_14_17_misc.glb | 2180884 | 2.08 MiB | e050da046369a6a6439d56315d31ba51c801353426b1656ef9d9b1ceae35cdd3 | .glb |
| cmu-batch2/out/cmu_14_18_misc.glb | 2277248 | 2.17 MiB | d15bbea3b37cdcca6316cae6778f73910bb1a3782e506d2a0fcf1282adca9465 | .glb |
| cmu-batch2/out/cmu_14_19_misc.glb | 2279852 | 2.17 MiB | d50c89779d75c8c6848217b393ed57cc2bebf818a6ca15237c43fb3474d8ed7f | .glb |
| cmu-batch2/out/cmu_14_20_jump.glb | 2305876 | 2.20 MiB | 7578bfe15521560e3a9218c28e12f93c2575006087e1948c02ae66ca1f569815 | .glb |
| cmu-batch2/out/cmu_14_21_misc.glb | 1886648 | 1.80 MiB | e072b1f9290a179a65edeffe8d5a4026ec07562cc85b547296f32df44363c2f5 | .glb |
| cmu-batch2/out/cmu_14_22_misc.glb | 1886648 | 1.80 MiB | 882deb0b88ed7a58af3c04fd6cc85058b67fad775a7c100f2dbd5e28e0f17931 | .glb |
| cmu-batch2/out/cmu_14_23_misc.glb | 1954336 | 1.86 MiB | 9d41eeff361f8ccda2b950d4b55f2b62d84f9370390d599ae8370c0eac9a6d30 | .glb |
| cmu-batch2/out/cmu_14_24_misc.glb | 2300684 | 2.19 MiB | e36ea8032587be8de23d5a7b30f54e9bc67522818b88d003a751718fc4b50ac1 | .glb |
| cmu-batch2/out/cmu_14_25_misc.glb | 2251192 | 2.15 MiB | 6ef2cae914cfdf805547da6c164a86eea1c121c0da76343a9bbeee705e38db75 | .glb |
| cmu-batch2/out/cmu_14_26_misc.glb | 2324120 | 2.22 MiB | 8fe6302585b44a47b876fdb65bceda224cc561e7c7e0634bf1e43c34fb123add | .glb |
| cmu-batch2/out/cmu_14_27_getup.glb | 2217356 | 2.11 MiB | c4abc4a64e25468d731ecdd62f855ab6b069ae37b99148df8be40c6aa33b1e6b | .glb |
| cmu-batch2/out/cmu_14_28_getup.glb | 2165260 | 2.06 MiB | 9c10b90a5b635de67853f167ff5f9df03d3f4b90a803ceaae123e4359055d661 | .glb |
| cmu-batch2/out/cmu_14_29_getup.glb | 2191316 | 2.09 MiB | 4a0ecdd403fe684e369c93eb72f44bc59b63db5311a83198ae302e9d01f3ec14 | .glb |
| cmu-batch2/out/cmu_14_30_misc.glb | 2212132 | 2.11 MiB | 67f139c9d142d81a13ac52bedc21d14326417530b8a3ee0ce41317fea632ccca | .glb |
| cmu-batch2/out/cmu_14_31_getup.glb | 2186108 | 2.08 MiB | 99419ea7cc7b052d3df0496bf622133d72ae61a8474da49205a35fef4de7ebf9 | .glb |
| cmu-batch2/out/cmu_14_32_getup.glb | 2240792 | 2.14 MiB | 1b70abad3af1e01467b185b14e4b888e3da96a0051a2386b2c7b7fa803f6a998 | .glb |
| cmu-batch2/out/cmu_14_33_misc.glb | 1998620 | 1.91 MiB | eacbf79496f2d3d3ea8b155285a19d031731658a024de35d0fcb6da118619d5a | .glb |
| cmu-batch2/out/cmu_14_34_misc.glb | 2027264 | 1.93 MiB | 3621ccbfb4daac2160cf1e3b05bd20cb183cc63e205d52f35d637e8630177cf7 | .glb |
| cmu-batch2/out/cmu_14_35_misc.glb | 2147048 | 2.05 MiB | 847eedc639032fc7b80ffe3232840e5a139ddbf751d6de074a7274bf18c048ef | .glb |
| cmu-batch2/out/cmu_14_36_getup.glb | 2186108 | 2.08 MiB | ea1ffcf31fe62cf7da9272a7d06b9f972702c743526c098ba4edc0989b04a2de | .glb |
| cmu-batch2/out/cmu_14_37_misc.glb | 1428340 | 1.36 MiB | 705a852ed7398b5d31226ef3c3651e9056a44e903364b14ed5db7e6624fb7dcd | .glb |
| cmu-batch2/out/cmu_15_01_walk.glb | 2295476 | 2.19 MiB | d07600b6a622b353097deae43e5a333b8c546a4d80120c01a9f2794ab0079601 | .glb |
| cmu-batch2/out/cmu_15_02_misc.glb | 2339744 | 2.23 MiB | b379420404692133103c17e021408e9b7f8f1f0c719e11a45857db7f1feda803 | .glb |
| cmu-batch2/out/cmu_15_03_walk.glb | 2305876 | 2.20 MiB | e32a8be435ff6aea445eaf912517a497450709567210e2b96ba72333cb4be410 | .glb |
| cmu-batch2/out/cmu_15_04_dance.glb | 2344936 | 2.24 MiB | 511ff38769a3097e446b22e9e7d117f423a76cf1b5f26e7ea309999c459a8c15 | .glb |
| cmu-batch2/out/cmu_15_05_dance.glb | 2342348 | 2.23 MiB | af521a8da12591a8c142456a1ac84325b8ac1dab1ffbd134c7edb3fc354c461b | .glb |
| cmu-batch2/out/cmu_15_06_misc.glb | 2269436 | 2.16 MiB | 34384b8b95a923aec9271e869d2fe8e027d866faaa16f854a52cacb164e810f5 | .glb |
| cmu-batch2/out/cmu_15_07_misc.glb | 2290252 | 2.18 MiB | f6d014449fe91d0bad855e6a9070cc2521a0b1ddee815e4950309f649d7afb73 | .glb |
| cmu-batch2/out/cmu_15_08_misc.glb | 2212132 | 2.11 MiB | 52d23e8b1d5f7b718b6640e62df08f298ebb2e68d2efac90a6063aa9a5d35d92 | .glb |
| cmu-batch2/out/cmu_15_09_walk.glb | 2303288 | 2.20 MiB | ff32f3e2fb9b08b810963cbe3bc1ad689ab2619d11b39a9cf6395d50495be680 | .glb |
| cmu-batch2/out/cmu_15_10_getup.glb | 2303288 | 2.20 MiB | 9cb4af32646d6c8f4b5fd243badf771202077e64dd804ecaf91b1a521a5fc53b | .glb |
| cmu-batch2/out/cmu_15_11_misc.glb | 2318912 | 2.21 MiB | b6f43328b4a19b9bf9ecdb00e779602defe3ee979f50ff52ccef2f8a07eed066 | .glb |
| cmu-batch2/out/cmu_15_12_dance.glb | 2342348 | 2.23 MiB | 21aac52281c368a6fd5151b5f00ee86d2684897c1edd4ba071284bf2d6904c16 | .glb |
| cmu-batch2/out/cmu_15_13_punch.glb | 2311100 | 2.20 MiB | f4cd9dd246ea95aaa5cb51b021a67fdb2ce36339ec697cb7a3c649fac1077817 | .glb |
| cmu-batch2/out/cmu_15_14_walk.glb | 2329312 | 2.22 MiB | 517b8fade1d07f9d45d120cf376e9905984318dd9ebc14566eb94a45ea5f22aa | .glb |
| cmu-batch2/out/cmu_16_01_jump.glb | 1305612 | 1.25 MiB | 97c682e751dac4eaeb777e01f944feee9559c5427b75f72fceaadf3a90810970 | .glb |
| cmu-batch2/out/cmu_16_02_jump.glb | 1399684 | 1.33 MiB | b33898cc191144d3a81e7ab5283dca4450e022c9408bb7c596f3238c2a2b62a4 | .glb |
| cmu-batch2/out/cmu_16_03_jump.glb | 1363240 | 1.30 MiB | 11fd95cc6ad3918b3a892bdb46491f9fcc84cf0adac878dc665fd0467977a346 | .glb |
| cmu-batch2/out/cmu_16_04_jump.glb | 1342216 | 1.28 MiB | 1b92244fcaab2076fefb415fe452694b3af624ab1e90fe7c503b4f97aa3eb312 | .glb |
| cmu-batch2/out/cmu_16_05_jump.glb | 1287400 | 1.23 MiB | 8f6e5e0c1ef80520bf2644874f55686bc0113f1c25aaacc801f95d7db9be82fe | .glb |
| cmu-batch2/out/cmu_16_06_jump.glb | 1360624 | 1.30 MiB | 7f1817c7426ce69acb14429eda8182ca4acef16ffcafa98656573b2d0b420e86 | .glb |
| cmu-batch2/out/cmu_16_07_jump.glb | 1371052 | 1.31 MiB | bd66c907e90243c08c5016b3ba431040eb7e7404cd7680063e1bb8de67e3d4d0 | .glb |
| cmu-batch2/out/cmu_16_08_run.glb | 1250864 | 1.19 MiB | aa9be60300fab69e558679543b881fedb5075f6a41b1f386732d5c5b6b5bb862 | .glb |
| cmu-batch2/out/cmu_16_09_jump.glb | 1417924 | 1.35 MiB | 919098876002eee577f3a72d4e2efe00b26f15348e9b8290f10ce48beb522c2e | .glb |
| cmu-batch2/out/cmu_16_10_jump.glb | 1394492 | 1.33 MiB | f045549ab21185427c656af65c7ae3f1c5caec0cd32db4d4b3fd9f0484140f33 | .glb |
| cmu-batch2/out/cmu_16_11_walk.glb | 1443964 | 1.38 MiB | 756cc8a038033f5705bac85588af4bbc7aa1300fb2530a91c8af100ad6ddb27f | .glb |
| cmu-batch2/out/cmu_16_12_walk.glb | 1381472 | 1.32 MiB | b86d9d6e8e37ad7e602d548e03f20a458ae65f267bf62d56ac7b71af57ccc48c | .glb |
| cmu-batch2/out/cmu_16_13_walk.glb | 1384060 | 1.32 MiB | 672df7abb1475661c3edc27aea780d1fa7a280a4d079c9c0e3be8d0666dede89 | .glb |
| cmu-batch2/out/cmu_16_14_walk.glb | 1404904 | 1.34 MiB | ff1fd6613d72317026c557260aef9a1b826d9f356bc1b6bf142ff3e5e9ec67c0 | .glb |
| cmu-batch2/out/cmu_16_15_walk.glb | 1402300 | 1.34 MiB | 665f5833dadc021e77ac6fac703e78c1ea9bf92c75d70c4770b1219f21e23f72 | .glb |
| cmu-batch2/out/cmu_16_16_walk.glb | 1428340 | 1.36 MiB | 8c60f5fec2108029dfd0f875b34d622223b1a83dac50b81c6c9707304db73e52 | .glb |
| cmu-batch2/out/cmu_16_17_walk.glb | 1433548 | 1.37 MiB | c27be401144f0ca1d5117eb1ce81325664120931c7283d68462a609cd0ab73e0 | .glb |
| cmu-batch2/out/cmu_16_18_walk.glb | 1433548 | 1.37 MiB | 20f352bc6ab2ef0ee172d2d34c02d1f2893c979e1c5f19979eb28434b89d15b2 | .glb |
| cmu-batch2/out/cmu_16_19_walk.glb | 1363240 | 1.30 MiB | 2bf9ff40386414f037e9e78cb541d658a7be281017e119271da4f8125d239dc0 | .glb |
| cmu-batch2/out/cmu_16_20_walk.glb | 1423120 | 1.36 MiB | 689d3fa215888cd83a169e7a7e894bd6225bbf5cee50c8b2e605502218e512e8 | .glb |
| cmu-batch2/out/cmu_16_21_walk.glb | 1297800 | 1.24 MiB | a480f5e51386dcaa419b457712223a9543063eb9ac49590059f2d4c6b568094c | .glb |
| cmu-batch2/out/cmu_16_22_walk.glb | 1295212 | 1.24 MiB | f1e6d32024e92afd2d1217e25313659c892b475ef29c7cecbc450492215270db | .glb |
| cmu-batch2/out/cmu_16_23_walk.glb | 1289988 | 1.23 MiB | b889160187edb8f052a02497649f449e83da1bdf4774e2ee545384abb85141ff | .glb |
| cmu-batch2/out/cmu_16_24_walk.glb | 1287400 | 1.23 MiB | 1b0c94801d60272de618a539bc3331a9342758216fd23e3ff31f8bad4df79561 | .glb |
| cmu-batch2/out/cmu_16_25_walk.glb | 1279588 | 1.22 MiB | adc117ee1b77850faeaca7f75efe5453c36d809e5eb432cfb2c2beda22cfd453 | .glb |
| cmu-batch2/out/cmu_16_26_walk.glb | 1269172 | 1.21 MiB | e9fa2a9b649f22180374e1f6d831a9cd6b7bd1b8a98322cdbcad1f42f590a389 | .glb |
| cmu-batch2/out/cmu_16_27_walk.glb | 1253484 | 1.20 MiB | af981ff4da3c268a1240fff17722a587c7d2d3610685de87f0e44521ec6c7032 | .glb |
| cmu-batch2/out/cmu_16_28_walk.glb | 1271776 | 1.21 MiB | a2a4be41a9c1c982c531d5c2210c751f014cca77db0f6aa424baa9d9c57e8f3b | .glb |
| cmu-batch2/out/cmu_16_29_walk.glb | 1279588 | 1.22 MiB | 3dc6378dd42045ad53d9a16e1fae2a138fed862d42a8e94a69490a65458b77e4 | .glb |
| cmu-batch2/out/cmu_16_30_walk.glb | 1269172 | 1.21 MiB | 27731a37525e88d5a863683ba6370e5058aca5be5b2f9667d5dd792731116b5b | .glb |
| cmu-batch2/out/cmu_16_31_walk.glb | 1371052 | 1.31 MiB | 6ab417e79a3d91cf06d3e20c36a5b3844bfd5364ffe6e33ac602f31a82153caf | .glb |
| cmu-batch2/out/cmu_16_32_walk.glb | 1472608 | 1.40 MiB | 01dbe3e1b390286c44c38793b21b5a9bcf2ef56e98e2e16d11fc84328abebe54 | .glb |
| cmu-batch2/out/cmu_16_33_walk.glb | 1279588 | 1.22 MiB | ab29cc679d652a31f3763b13215e5d909efcfc78a15e1dde156185526c1de931 | .glb |
| cmu-batch2/out/cmu_16_34_walk.glb | 1321368 | 1.26 MiB | e9ce4e05809cc59c137d88ad49533e4b34ea945259eabad4a8859aa56b76b9c9 | .glb |
| cmu-batch2/out/cmu_16_35_run.glb | 1201404 | 1.15 MiB | c6269678a8d6907a3f67775e991048b66cf3b6d72616ac2f9c85c6e7bab522b2 | .glb |
| cmu-batch2/out/cmu_16_36_run.glb | 1217028 | 1.16 MiB | b4935926acfd7006a5cd080dc0566fe0ac523a8e21bd7496783f0295bff5d4ed | .glb |
| cmu-batch2/out/cmu_16_37_run.glb | 1214424 | 1.16 MiB | d25fb198b2e2702c4b4d0d67ecad41efeb1211d6b672a02b9606aca7d3c61b90 | .glb |
| cmu-batch2/out/cmu_16_38_run.glb | 1203992 | 1.15 MiB | 060952dc2633f1972bbaaed262cc5608d0b1c2458e75d997798bed9b7b3e0ad0 | .glb |
| cmu-batch2/out/cmu_16_39_run.glb | 1190988 | 1.14 MiB | 668c26a51ba38d322c7815ba0546f464363df8e061d6ee1c7532e3b9bf6b7379 | .glb |
| cmu-batch2/out/cmu_16_40_run.glb | 1222236 | 1.17 MiB | 5805242bf770998a0409a933f3cecaba610feb38cd41443a30e2493a7a6eb913 | .glb |
| cmu-batch2/out/cmu_16_41_run.glb | 1198800 | 1.14 MiB | 9559396456d01200526b2a1ec8e864317c34bb82d24b9bb24889036c05ab7132 | .glb |
| cmu-batch2/out/cmu_16_42_run.glb | 1230048 | 1.17 MiB | cde0bfecf22c685d466a5a2407e0404c3dec36d362a6b4bdb7ca0847fce2c8f1 | .glb |
| cmu-batch2/out/cmu_16_43_run.glb | 1232652 | 1.18 MiB | 7a21c1978d5fdc40ab6e4ad143a866a0f717c4e31d5027f71c4e7a0bd18106f4 | .glb |
| cmu-batch2/out/cmu_16_44_run.glb | 1235240 | 1.18 MiB | 0b38ff32f58309c121256a428bb729e34edb26ffd1025650ee66ec2888827a9c | .glb |
| cmu-batch2/out/cmu_16_45_run.glb | 1183176 | 1.13 MiB | db3f00f2463d7604e06dff9b84ae0383596640c61fe4845e043fb0f809b1f3f6 | .glb |
| cmu-batch2/out/cmu_16_46_run.glb | 1183176 | 1.13 MiB | 23edb05b3c8ef4d71adb19e5ce3bb7bdbb3f5f6e320017126f2442a85ed318ff | .glb |
| cmu-batch2/out/cmu_16_47_walk.glb | 1365844 | 1.30 MiB | dc169c6f3d4a0cda382dae5ccfd9ebce00ba57e1188f7d1d7e4a2627de56c66d | .glb |
| cmu-batch2/out/cmu_16_48_run.glb | 1177968 | 1.12 MiB | 92b8b631d19c74ce02e9da429ee1c785c30dda3c83bc30266ab8c1d9c31f7058 | .glb |
| cmu-batch2/out/cmu_16_49_run.glb | 1177968 | 1.12 MiB | 852adbcc7c48505b8d0957752bf1d20a21ec258abced27fd00db3fca148a810d | .glb |
| cmu-batch2/out/cmu_16_50_run.glb | 1180556 | 1.13 MiB | 4867ad44dbc7c0c464d99b4da88d4285a06daacddd1087355dd18cdb9f5d9b56 | .glb |
| cmu-batch2/out/cmu_16_51_run.glb | 1211804 | 1.16 MiB | 889636522bd6367b13d184ae246d8383d18a9cd7af29448f599b8fb8db8d34b8 | .glb |
| cmu-batch2/out/cmu_16_52_run.glb | 1206612 | 1.15 MiB | 8b8655df436c1ffcb90a99ad004f368f0780d1c5fa4d607ab4ee1a76c70c6895 | .glb |
| cmu-batch2/out/cmu_16_53_run.glb | 1188368 | 1.13 MiB | 1ffa74f65b88f1c2cad6fe32c705cac403f38a2e7a65f046aef7fb36f6c9d083 | .glb |
| cmu-batch2/out/cmu_16_54_run.glb | 1185780 | 1.13 MiB | c7a7a90026c61bcc3518dc5df22867102bb7fced90011ce394de558c5573311b | .glb |
| cmu-batch2/out/cmu_16_55_run.glb | 1211804 | 1.16 MiB | d4c5a6f2ceb2cda6da780c86e1a0d70c3580418aa40ba9b2105ec68fea8b0322 | .glb |
| cmu-batch2/out/cmu_16_56_run.glb | 1203992 | 1.15 MiB | 7bd6b5f42424d96fc3ccbe11537bc271a8185f42505534458502e4d8c4a2b8b6 | .glb |
| cmu-batch2/out/cmu_16_57_run.glb | 1269172 | 1.21 MiB | 28caded247c2268576354fc8fd0ce5ac165738dc9308292acb6bb1fb2921de6c | .glb |
| cmu-batch2/out/cmu_16_58_walk.glb | 1318780 | 1.26 MiB | 8c8663012e968cc3ef8e1dc8056ec4a3bed045ae1707d8624f870cf358f3a49c | .glb |
| cmu-batch2/out/cmu_17_01_walk.glb | 2269436 | 2.16 MiB | a9ffb8c590dbf03f818b29ad4c62de431816af5c4cec46c927ebabd95811e30f | .glb |
| cmu-batch2/out/cmu_17_02_walk.glb | 2279852 | 2.17 MiB | 42f311fda889826891863eb9d876a81688e785e7a3c0f82ea31b0c337ca32f3f | .glb |
| cmu-batch2/out/cmu_17_03_walk.glb | 2277248 | 2.17 MiB | 2f029bb6b0cca1e349717180faa9d14d1459fe8cc094da87cacacf356d91c4ad | .glb |
| cmu-batch2/out/cmu_17_04_walk.glb | 2282440 | 2.18 MiB | 52c9342b5c5ad055e4c5b09e657fde4d30e280a30eb645cb895afdf91ce85332 | .glb |
| cmu-batch2/out/cmu_17_05_walk.glb | 2274628 | 2.17 MiB | 610524a24db0c35d8c29057dde80c578ed0ce1eea8d220f000eee02596757cb9 | .glb |
| cmu-batch2/out/cmu_17_06_walk.glb | 2337124 | 2.23 MiB | bf91480e2cc3b381ff21d1c09746dd91aefbe7c161b33455a947dc792d931695 | .glb |
| cmu-batch2/out/cmu_17_07_walk.glb | 2290252 | 2.18 MiB | f7330b0d9759c58e294ac899987c13727fefb01b9883d85eb8485fff7539bad2 | .glb |
| cmu-batch2/out/cmu_17_08_walk.glb | 2334536 | 2.23 MiB | 60d718314bba271564a803b23419e8d339c457e472b737f8c883078fc9e903d7 | .glb |
| cmu-batch2/out/cmu_17_09_walk.glb | 2313688 | 2.21 MiB | 73689e84b00319bf4942d610ee9120d2ba911d69eb022e352f197d2a646eb6e3 | .glb |
| cmu-batch2/out/cmu_17_10_punch.glb | 2303288 | 2.20 MiB | 04f0f0b69c3ce67d099f99e79d8758b119da60f6c5e01ee688f97fbf8d009a85 | .glb |
| cmu-batch2/out/cmu_18_01_walk.glb | 1292608 | 1.23 MiB | eb956e6acc66560cfde58bc04544ab2cc5cd4fc4f51ac321338579cc527bdbf8 | .glb |
| cmu-batch2/out/cmu_18_02_walk.glb | 1289988 | 1.23 MiB | da6e6d2e8c02208e8eb67a6e6bd3700012fd52846ae5fe0417ec95c965db07e5 | .glb |
| cmu-batch2/out/cmu_18_03_misc.glb | 1480420 | 1.41 MiB | a4da1700c3ebf63b69be1cc038dce8d41191e2f6992027bb2da11412d84b61e2 | .glb |
| cmu-batch2/out/cmu_18_04_misc.glb | 1358036 | 1.30 MiB | 171e1835373d3212175a1c1f104c892780fc94fe17d7ec69b39ddd47ed007f58 | .glb |
| cmu-batch2/out/cmu_18_05_misc.glb | 1381472 | 1.32 MiB | 45d36404ab290cb0afa85ef7254b0e934ee7379a7e12ff56557ab3fb46e48800 | .glb |
| cmu-batch2/out/cmu_18_06_misc.glb | 1360624 | 1.30 MiB | 03e6ee95d56e68a0bca81b6d61363adddfba567cbccfe90dd77d67b6c7f32f52 | .glb |
| cmu-batch2/out/cmu_18_07_walk.glb | 1284796 | 1.23 MiB | dd2b3ecaf44040c00c731844ecd7e3dda612c69496f6945afe21560fa09a84bb | .glb |
| cmu-batch2/out/cmu_18_08_misc.glb | 2180884 | 2.08 MiB | 411c8305c88b8f1914864f6f9cd91477dbc576761b861cc1f817347d62ca6c89 | .glb |
| cmu-batch2/out/cmu_18_09_walk.glb | 1245672 | 1.19 MiB | 7cfb4a69f6f38179e88e394bfcfcd4ddfb5f58842cff3edf8eec47073f6ffc49 | .glb |
| cmu-batch2/out/cmu_18_10_misc.glb | 2269436 | 2.16 MiB | dcb2785cb3663f0086407b36e99a9933b09fb1e21248400d0743ba19f332ed5b | .glb |
| cmu-batch2/out/cmu_18_11_misc.glb | 2339744 | 2.23 MiB | 234c99e7dcf280b933c21bde9ff4806d70ace475951309ccec8b8857736b5826 | .glb |
| cmu-batch2/out/cmu_18_12_misc.glb | 1910084 | 1.82 MiB | 6f418933b4d0ce1a0429a5308d7420eedca72ba89791847b46b7ffbdb0db59a2 | .glb |
| cmu-batch2/out/cmu_18_13_run.glb | 1399684 | 1.33 MiB | cec87eaa9f810eb6f210c93ebe2b0fe07fdb450b4010fda97f66a950ac7def8a | .glb |
| cmu-batch2/out/cmu_18_14_run.glb | 1310968 | 1.25 MiB | 9db569ec993ca682b84af86a3998d0969c944a7e6ce6c6a5a30f2a9ca506df13 | .glb |
| cmu-batch2/out/cmu_18_15_dance.glb | 2094952 | 2.00 MiB | 11bf0599de3c41d81ac21877e5be073067a885a5d47ead987047a4adb66410f7 | .glb |
| cmu-batch2/out/cmu_19_01_walk.glb | 1292608 | 1.23 MiB | c68c456c63d8093b8c9d295882665c6c446907a5a7a5ca833a8bdbd21b0435e9 | .glb |
| cmu-batch2/out/cmu_19_02_walk.glb | 1289988 | 1.23 MiB | e5539386f0497d17ef395cf6555c5ce03a1034d637d012cf879a329152bed88e | .glb |
| cmu-batch2/out/cmu_19_03_misc.glb | 1480420 | 1.41 MiB | 9dd433d226f22a2464662df2b209a9616739e02ebf38bb030b945d7dbb127948 | .glb |
| cmu-batch2/out/cmu_19_04_misc.glb | 1358036 | 1.30 MiB | 08c49a97df1a4c2190f68fc73c12fdaf031985a558f999e218ceda5bb2573f50 | .glb |
| cmu-batch2/out/cmu_19_05_misc.glb | 1381472 | 1.32 MiB | 81c47db0e6fc16d124bbe18c9090c9a888c5085080713076fb563b28174f1bd9 | .glb |
| cmu-batch2/out/cmu_19_06_misc.glb | 1360624 | 1.30 MiB | 2e9621e8ed2f309a20d96555b61c593aa6e1e657f22d58383b6dee5d4f0cfffc | .glb |
| cmu-batch2/out/cmu_19_07_walk.glb | 1284796 | 1.23 MiB | 6e0b3738263a53f65d14d7b43836ad8bc186227dfc05e262144e36b468f2c2ef | .glb |
| cmu-batch2/out/cmu_19_08_misc.glb | 2180884 | 2.08 MiB | 0b4d7a7e946e8f31804d2a1a07b8f739af96b7f72c82dda15b53f76be783fb00 | .glb |
| cmu-batch2/out/cmu_19_09_walk.glb | 1245672 | 1.19 MiB | c12f0de3552ce083a63b4b98cee4d8a10556cca901ea4c3866e3fab74e2927d0 | .glb |
| cmu-batch2/out/cmu_19_10_misc.glb | 2269436 | 2.16 MiB | 6a2db25b5759f5d8327eac5fe637478e36f2e350a4eb0afa34523849cbcb3fbb | .glb |
| cmu-batch2/out/cmu_19_11_misc.glb | 2339744 | 2.23 MiB | 59cc7a0947bf047f051ee50164def7e892cdcd5a262ceb47eddacce8b6cd5e25 | .glb |
| cmu-batch2/out/cmu_19_12_misc.glb | 1910084 | 1.82 MiB | 387e4f551adcb6b2faf51a864d3ff8d4e62e8305cbfedd2c68a9a2db29743429 | .glb |
| cmu-batch2/out/cmu_19_13_run.glb | 1399684 | 1.33 MiB | 8f5788e0f2a1d6debb04b6925853bca58937fe214756926b13127fa187534e72 | .glb |
| cmu-batch2/out/cmu_19_14_run.glb | 1310968 | 1.25 MiB | ad268af63374ba129a8a3c7ad87ac85426e453da01e1a891d5903a95c3c27aea | .glb |
| cmu-batch2/out/cmu_19_15_dance.glb | 2094952 | 2.00 MiB | b47da48438204ff992a9a3a6b27cfb4daf83bf8ed5afb34219d29c673f03a297 | .glb |
| cmu-batch2/out/cmu_20_01_dance.glb | 1930900 | 1.84 MiB | 3220548e4eda7a9970c285c55cafb7bd2849a88b21ea85541e19e59a2e74d280 | .glb |
| cmu-batch2/out/cmu_20_02_walk.glb | 1243052 | 1.19 MiB | 1a8451ee4d73bb623b5076425c090e42928146c4c4c23a9de1ca21a90a7b33d6 | .glb |
| cmu-batch2/out/cmu_20_03_walk.glb | 1274364 | 1.22 MiB | d1288f5c784e8605ab22bec50ba2a15d4db49e42dcbd37542bb0f299a399972d | .glb |
| cmu-batch2/out/cmu_20_04_walk.glb | 1256152 | 1.20 MiB | 1cc257810837601e352b85d9a409e3114ca0a7d8ab2a8afdc0f8924df8832260 | .glb |
| cmu-batch2/out/cmu_20_05_walk.glb | 1245672 | 1.19 MiB | a83346cec950c7317e714807e5537a47c0b15752d95a08ff34b18d27d0d393cc | .glb |
| cmu-batch2/out/cmu_20_06_walk.glb | 1282176 | 1.22 MiB | 2176d7c3eca6aa9d8adf353d40786ea8c4cefeb54ae93b010754ec90c56c6efa | .glb |
| cmu-batch2/out/cmu_20_07_walk.glb | 1253484 | 1.20 MiB | dc480df105abd528a6ce190b838eea6b36f0d84e54b4273666ff7b7cd2db1a2c | .glb |
| cmu-batch2/out/cmu_20_08_walk.glb | 1235240 | 1.18 MiB | 638a7449813f4da1f25b5e501f089a9669d62ba50c43abc5d907f631a4898f6f | .glb |
| cmu-batch2/out/cmu_20_09_misc.glb | 1519480 | 1.45 MiB | 11a18330ad10e663d96c0c52366f32beee506d50ab7b8d93d6e19785e78b1066 | .glb |
| cmu-batch2/out/cmu_20_10_misc.glb | 1423120 | 1.36 MiB | 42126f5a3168230b6a82826b9c2fd2d8b03ea9b89880113ea8297d56e5b4ad96 | .glb |
| cmu-batch2/out/cmu_20_11_walk.glb | 1245672 | 1.19 MiB | b3b09268ffbe283605eb3fcdf8fffdebfdf5c0bb5f08b62313a4a07ce05d96fe | .glb |
| cmu-batch2/out/cmu_20_12_walk.glb | 1256152 | 1.20 MiB | 390710aa69d10fcd012b26bdf9742a8fc7f7406d4a48eff89ea3ca68498aadd1 | .glb |
| cmu-batch2/out/cmu_20_13_misc.glb | 2147048 | 2.05 MiB | b422cdcec451b66e13153f3f3c6fec128c239d4c6b5d7e659e09f3fbcc0574a4 | .glb |
| cmu-batch2/out/cmu_21_01_dance.glb | 1930900 | 1.84 MiB | 563b8de0b4894e6b978e543bc2c3af04e697400401700aa6110769387c03dbfa | .glb |
| cmu-batch2/out/cmu_21_02_walk.glb | 1243052 | 1.19 MiB | 0eb9fea47b8c5e1b9e7a6d9c79d781c129472cf3d74af322034bcf82e7d2bd71 | .glb |
| cmu-batch2/out/cmu_21_03_walk.glb | 1274364 | 1.22 MiB | 3617d76c4d1b2f093d9955f217591f2587e641ec386a6f255646c3fa6f0a9280 | .glb |
| cmu-batch2/out/cmu_21_04_walk.glb | 1256152 | 1.20 MiB | 163d48f07df4593f0b8b32d30e7afaecc787f4077b4d72a431bbc99c8bd807a8 | .glb |
| cmu-batch2/out/cmu_21_05_walk.glb | 1245672 | 1.19 MiB | a4190e48a7dfd356eb47fefb087da0a8f33c52b55251ff48497321177a7d9ce6 | .glb |
| cmu-batch2/out/cmu_21_06_walk.glb | 1282176 | 1.22 MiB | b19d9e5ab55719d1beddac81b43d81b44ff4ad58cd63591f7a6c085f19c08c9b | .glb |
| cmu-batch2/out/cmu_21_07_walk.glb | 1253484 | 1.20 MiB | b5a27853cf7ac8d724221a4cd8f3d8ee28e2d8d42670f620a8692af9a97b1a3b | .glb |
| cmu-batch2/out/cmu_21_08_walk.glb | 1235240 | 1.18 MiB | 8ff5d3d14883bdb01af82e7940074de232a79ec4e659a9bd91a680882da6aad4 | .glb |
| cmu-batch2/out/cmu_21_09_misc.glb | 1519480 | 1.45 MiB | 0dad647c259a639ee9bf5634cf8aa46a25913863543ed0eb19a023f8772f3606 | .glb |
| cmu-batch2/out/cmu_21_10_misc.glb | 1433548 | 1.37 MiB | 98ec7de0bcd8b671faa7c1e274a4573760eec91491d9abef794458ffafe44ab5 | .glb |
| cmu-batch2/out/cmu_21_11_walk.glb | 1245672 | 1.19 MiB | 34f91af6cbe80af591efe888b96fc99b1bd9faea9df423c9f1ff7bb1efd45b17 | .glb |
| cmu-batch2/out/cmu_21_12_walk.glb | 1256152 | 1.20 MiB | b4ec50a02e49e77d53efff1bac47fdb9f8cf1e96a14b8bc557565cb192613f6a | .glb |
| cmu-batch2/out/cmu_21_13_misc.glb | 2147048 | 2.05 MiB | 417f107c1758e5e190537cd8948b782a6f310783dea84e805cbd06572ff092ef | .glb |
| cmu-batch2/out/cmu_22_01_misc.glb | 1605412 | 1.53 MiB | af1bc1490d4ded5ce9013691b771843f378c23c12fe396227ccce08e151cde48 | .glb |
| cmu-batch2/out/cmu_22_02_misc.glb | 1402300 | 1.34 MiB | 7ed1a242e1a8cf84e904b936090afc5c0d9bc330df903a5f5bd5b3f1d9674652 | .glb |
| cmu-batch2/out/cmu_22_03_misc.glb | 1623640 | 1.55 MiB | 58e2f20fc3721f714bd017bf93f1a98f0d155d24854edc1cd1cf13b128f11cc3 | .glb |
| cmu-batch2/out/cmu_22_04_misc.glb | 1433548 | 1.37 MiB | 21bc9c9e84eb595a255e15a1437062aae9cf9fbbaf282406a9247a93cc8c3c49 | .glb |
| cmu-batch2/out/cmu_22_05_misc.glb | 1436152 | 1.37 MiB | ac56ddafcb2171800c28c9122eae3d384d636d400f411112cdc1c1a8759321bd | .glb |
| cmu-batch2/out/cmu_22_06_misc.glb | 1423120 | 1.36 MiB | 106579372df789e52ab73319958ef874d3854b843492638b7492e79aca4e050c | .glb |
| cmu-batch2/out/cmu_22_07_misc.glb | 1292608 | 1.23 MiB | 07452952a729610644f71b90e14cb76a304b9291d57b0429ca5c423a512e7ef4 | .glb |
| cmu-batch2/out/cmu_22_08_walk.glb | 1243052 | 1.19 MiB | 4a45c7f44509dd0c8c95b36ffde09e8589362777ebc057fa169a42c5ef53f438 | .glb |
| cmu-batch2/out/cmu_22_09_misc.glb | 1446556 | 1.38 MiB | 9e1314968c82587888968966f568248559b5b9b39ab54a13d37e43a1f188b060 | .glb |
| cmu-batch2/out/cmu_22_10_misc.glb | 1430932 | 1.36 MiB | 1c39efcfb80b9654ffea57bae510a40c8e1da35662dec512be979c1bb39daab0 | .glb |
| cmu-batch2/out/cmu_22_11_misc.glb | 1446556 | 1.38 MiB | 001d4aa718fa74c4ad16fd0d13c4af59c32a3d5b01788e5f155955f49822b854 | .glb |
| cmu-batch2/out/cmu_22_13_misc.glb | 1693948 | 1.62 MiB | ef8c7364b51fa132325a2208439fa4f924270e7fc429d41935ecd15d66f6f03b | .glb |
| cmu-batch2/out/cmu_22_14_misc.glb | 1555924 | 1.48 MiB | c1647e75642be3bef84758cd5f267768dff7346fe45b37819437a036d5624c35 | .glb |
| cmu-batch2/out/cmu_22_15_jump.glb | 1417924 | 1.35 MiB | a06edf1b36d26e0c190f60d5769cc36cee85262eab8316013d1071f54e12795a | .glb |
| cmu-batch2/out/cmu_22_16_jump.glb | 1376248 | 1.31 MiB | 6d7901892788c2c2d619677358fd2cfa9b53025906f9ff38c1d9f351528ff3cd | .glb |
| cmu-batch2/out/cmu_22_18_misc.glb | 1446556 | 1.38 MiB | e74b007b3af5d9a05e51e187fba118729c38c26de798af35f7da886cf111e6a6 | .glb |
| cmu-batch2/out/cmu_22_19_misc.glb | 1407492 | 1.34 MiB | 98e071c13d583b5cdc1bf1cd3001abc22635fea163ba8f3a5db6d99c977cc91c | .glb |
| cmu-batch2/out/cmu_22_20_misc.glb | 1339612 | 1.28 MiB | fdcb7a06d10ac581eb03db55320f74d67d59086ea89d184be823d40a4db88336 | .glb |
| cmu-batch2/out/cmu_22_21_misc.glb | 1347424 | 1.29 MiB | 20d275ea2f0bd0ccd250c617d4d4ee9e1c0a5b647fd181d31a59afdd2452d245 | .glb |
| cmu-batch2/out/cmu_22_22_throw.glb | 1211804 | 1.16 MiB | 1cbe2131f28c3fff6ba0ce4d5448c32e6809c823213f19dfc94947ea2e13c7f0 | .glb |
| cmu-batch2/out/cmu_22_23_throw.glb | 1235240 | 1.18 MiB | 2ae216408d5ef0b61b654b415513c2b5f34a0fecc86e7db6b9be4b79bc775977 | .glb |
| cmu-batch2/out/cmu_22_24_throw.glb | 1235240 | 1.18 MiB | 70f07d3965540915eea415462caaddaf6641132dbd0c291b98036a5a410c7c1b | .glb |
| cmu-batch2/out/cmu_22_25_throw.glb | 1209216 | 1.15 MiB | a9f66d5660cfcb11e99ee406ce751b3a5eec63c3cae04c1fe9cbd21011f21a24 | .glb |
| cmu-batch2/out/cmu_23_01_misc.glb | 1605412 | 1.53 MiB | 28c5f4ac0350d8d9b0094df5dac47aa57bbe9517946b5409d6b431538a0cba8c | .glb |
| cmu-batch2/out/cmu_23_02_misc.glb | 1402300 | 1.34 MiB | a1f4b31203fcb00ffa0c1879a04d44bf4de7b1e4a7830fea5e6ecda9b1ebd166 | .glb |
| cmu-batch2/out/cmu_23_03_misc.glb | 1623640 | 1.55 MiB | b7fffc8b6e7d6012846b2b3707c09e7cfed9accd06eb1b1b2f1e682d93239de8 | .glb |
| cmu-batch2/out/cmu_23_04_misc.glb | 1433548 | 1.37 MiB | cb08e5300f85436e96caaa7ca76f162db0ba8f9667c06ea9914099c88e8d14d3 | .glb |
| cmu-batch2/out/cmu_23_05_misc.glb | 1436152 | 1.37 MiB | c61f093fff682abab612216ee0a9d3ed8a75fb1daac97dbb964164721dafd2e4 | .glb |
| cmu-batch2/out/cmu_23_06_misc.glb | 1423120 | 1.36 MiB | 3aeaf10536aace5212d6720924a9765f77464d05ef7fa0d03fe14b4c13399b81 | .glb |
| cmu-batch2/out/cmu_23_07_misc.glb | 1292608 | 1.23 MiB | b5cee46854554ece6dc68360639387e967c5c4c04b952ca6a49b3ca61d4e0acf | .glb |
| cmu-batch2/out/cmu_23_08_walk.glb | 1243052 | 1.19 MiB | 6b12f16769a0ed8de6bdfccc7da12337d7f8076129c509d46426e9b6a690ffa0 | .glb |
| cmu-batch2/out/cmu_23_09_misc.glb | 1446556 | 1.38 MiB | 785f3c65c7810e37316a026e2efac9b32b633d844697971e7f8fe744096ae106 | .glb |
| cmu-batch2/out/cmu_23_10_misc.glb | 1430932 | 1.36 MiB | c16b8280a0219299c631f8bc6e42cc5d4cd4c6e60b73417d5f4009733dcb2581 | .glb |
| cmu-batch2/out/cmu_23_11_misc.glb | 1446556 | 1.38 MiB | b28eca5f91e547fae5958727dbefe60dd5f1eb862ec4c34418a45165c514bb1e | .glb |
| cmu-batch2/out/cmu_23_13_misc.glb | 1693948 | 1.62 MiB | 608107f8bd7a3eb23c7d507a10270a4f9da06e2c31f3b3b33e4d5eaf85c38219 | .glb |
| cmu-batch2/out/cmu_23_14_misc.glb | 1555924 | 1.48 MiB | 60586fec780c13876095e3266f8fc99b1d80ee8d2a4774b97706ba7ac3f36be8 | .glb |
| cmu-batch2/out/cmu_23_15_jump.glb | 1417924 | 1.35 MiB | 3b942ef81580471a746f78cc04aeb428ae8f983b533ccba90009e883db88672b | .glb |
| cmu-batch2/out/cmu_23_16_jump.glb | 1376248 | 1.31 MiB | aaebe2f6fb7e9f364369d820de3babd6203325286e1ebb476809fb0d92a43f16 | .glb |
| cmu-batch2/out/cmu_23_18_misc.glb | 1446556 | 1.38 MiB | 9d3eb21f4cb876136a5835ca16d4016d0ff98568b47331f94b2d492996c5b2d3 | .glb |
| cmu-batch2/out/cmu_23_19_misc.glb | 1407492 | 1.34 MiB | d51310a9582fe25f5c0e670aa8e9e3b838e91a37b835591d502b7ca25ef7fdf9 | .glb |
| cmu-batch2/out/cmu_23_20_misc.glb | 1339612 | 1.28 MiB | 8e2ae8e3b246ed02515ff5849bad94d0b145d381363f6e43bf861c639e060710 | .glb |
| cmu-batch2/out/cmu_23_21_misc.glb | 1347424 | 1.29 MiB | f845ab18cc6534daeb4e50d9692cca57e030b0e58327ac90d945a189f03ffafe | .glb |
| cmu-batch2/out/cmu_23_22_throw.glb | 1211804 | 1.16 MiB | d14cfb311de8e1abfcd3c0660e896511f63f733bc12a38c5195e49a8d5b67a52 | .glb |
| cmu-batch2/out/cmu_23_23_throw.glb | 1235240 | 1.18 MiB | c560422f00ca81c97699e9901d473691f588a14f60b976364d5b17cda85874ae | .glb |
| cmu-batch2/out/cmu_23_24_throw.glb | 1235240 | 1.18 MiB | cc4aa0f9e2cea852965ed06f0fcfcf2cf961f3bd5b62f249f0c4fddef8f17732 | .glb |
| cmu-batch2/out/cmu_23_25_throw.glb | 1209216 | 1.15 MiB | 47952945066d5b7aecf0b0100b15a49488e7f87b1e88f72c505c96b9f2c7167c | .glb |
| cmu-batch2/out/cmu_24_01_misc.glb | 2175692 | 2.07 MiB | fa0f464ee8b11f82f3520dea3853d505ae4c1057b3b8067976e1068edc1a9a7b | .glb |
| cmu-batch2/out/cmu_25_01_misc.glb | 2149636 | 2.05 MiB | e5643778222da992e0daf6c814f2be07a0d922722a81ae7842b49f88efa0abfc | .glb |
| cmu-batch2/out/cmu_26_01_sport.glb | 1636660 | 1.56 MiB | 86ea3a7ca2c2e8d97a7f82fb36b24081217371f61b54a5e955644b6976258747 | .glb |
| cmu-batch2/out/cmu_26_02_sport.glb | 2308496 | 2.20 MiB | 841866caf0daa7c97ffbce810629db08efc563f0222b6697c24b7cfd50bee85e | .glb |
| cmu-batch2/out/cmu_26_03_sport.glb | 2264228 | 2.16 MiB | cd30eec305f1f40e69276b08c456a1cc6ee4cb7ea411740944cc54bbd7123265 | .glb |
| cmu-batch2/out/cmu_26_04_sport.glb | 2222564 | 2.12 MiB | aa9184ad80449b53523686c4d8988313b2bd0730fde487daaf34ca08dc003942 | .glb |
| cmu-batch2/out/cmu_26_05_sport.glb | 2279852 | 2.17 MiB | 30310d935853d14568a3707e84f5759fc26577913aa3ad8a81a5e3ec5ed675fa | .glb |
| cmu-batch2/out/cmu_26_06_sport.glb | 2269436 | 2.16 MiB | c9ed237be37ad1ec40e819acde3b2074b54c63c5df7db3fe5efdc187f15ee148 | .glb |
| cmu-batch2/out/cmu_26_07_sport.glb | 2285060 | 2.18 MiB | cf72486850e7e20ee06693844238b15b247ef8955ccc6f406ae441c689d8ba18 | .glb |
| cmu-batch2/out/cmu_26_08_sport.glb | 2344936 | 2.24 MiB | dbd7578eca947244c1d6b87f16747c694c571c88fae9914506303577c941b3be | .glb |
| cmu-batch2/out/cmu_26_09_sport.glb | 1576768 | 1.50 MiB | dd0de298cb1a8a9ef33268270d998b1fa90555fd4f565536b6e97d8164d8b317 | .glb |
| cmu-batch2/out/cmu_26_10_sport.glb | 1548112 | 1.48 MiB | d471fbee6323d72e59e47f4241279ccd21eafd5b75062ff104ed831c2e0b1f66 | .glb |
| cmu-batch2/out/cmu_26_11_sport.glb | 1451776 | 1.38 MiB | 216b30829e84f1233e72977d577357139b77d83a0d186b2c1607cbacda2a26f3 | .glb |
| cmu-batch2/out/cmu_27_01_walk.glb | 1766848 | 1.68 MiB | 738953466fe3fda339f1705e67c9a2647bb2a2bdebd024c960d2e510252ce7ba | .glb |
| cmu-batch2/out/cmu_27_02_sport.glb | 2256416 | 2.15 MiB | 72d54b89884f1e8c2735cbb18af90fe8c0b47e68b389c2d6b8d27dd0e5ceeb9e | .glb |
| cmu-batch2/out/cmu_27_03_misc.glb | 2214752 | 2.11 MiB | c9142975ca52d78c374dfe8d1d2d7e36acc3165c1511bda1b5999842d5e5ee9f | .glb |
| cmu-batch2/out/cmu_27_04_misc.glb | 2282440 | 2.18 MiB | e3fe6e464e92ee98eaaab746888c00662acffa5e6a1db6b6cb7dbd787c7e3d7d | .glb |
| cmu-batch2/out/cmu_27_05_misc.glb | 2279852 | 2.17 MiB | 51f5a597cd6190f5893e6e89c520a61cc21d60ec02b5d815fc7fa832f924707d | .glb |
| cmu-batch2/out/cmu_27_06_sport.glb | 2342348 | 2.23 MiB | 2a201c6f5e528eeca534f87e53420a24fb7839fedf4ed97a1e565ea0d68b0f27 | .glb |
| cmu-batch2/out/cmu_27_07_misc.glb | 2261624 | 2.16 MiB | 9c1e5ab3cef64095d9abd036cb9fcc882a96503d717448ad11abade3dbffff86 | .glb |
| cmu-batch2/out/cmu_27_08_misc.glb | 2238188 | 2.13 MiB | 50fb92289570f57e506b156b8fa8879264edea52d49a514bbba2c6260e22b27e | .glb |
| cmu-batch2/out/cmu_27_09_misc.glb | 2324120 | 2.22 MiB | 482584df97acaef3909ff086e51ff9b057ef05f060fbafab681cf3c59eaedf65 | .glb |
| cmu-batch2/out/cmu_27_10_misc.glb | 2290252 | 2.18 MiB | 76d5bc7cdf79859c75235ab9d0d41fef960712c99b24916e97490ee80a2b9e58 | .glb |
| cmu-batch2/out/cmu_27_11_misc.glb | 2105384 | 2.01 MiB | 6d8c06ad6a268ff6a65f4131d462fe00551a242209f28a4e99f1453b52c7aa72 | .glb |
| cmu-batch2/out/cmu_28_01_sport.glb | 2269436 | 2.16 MiB | a4b07e77cdbc8fb7b40b4457134cbef796f56649fd23754fe0350c18cee3877f | .glb |
| cmu-batch2/out/cmu_28_02_misc.glb | 2206940 | 2.10 MiB | 52e32a4df5a6b6c742480406a99e69f4b11ed6d873a29dae022400de26f87eaf | .glb |
| cmu-batch2/out/cmu_28_03_misc.glb | 2324120 | 2.22 MiB | 156c93487d25edb5c839fd114e45392b77c20a16da29aed12ff7dbb1ef9e66ad | .glb |
| cmu-batch2/out/cmu_28_04_misc.glb | 2305876 | 2.20 MiB | d109cf1ad9dea2013378b36a7ff43c964c471c7ace17fcc64df091a890f8cdc5 | .glb |
| cmu-batch2/out/cmu_28_05_sport.glb | 2303288 | 2.20 MiB | 17efc33407ec59eb1da76c3fc3a1a530fd95b88244efecaa16d9e2a975067015 | .glb |
| cmu-batch2/out/cmu_28_06_misc.glb | 2248604 | 2.14 MiB | 28a1bac7379a2cf4e68175d681a2d54746fcd643b3cbbb9cbd2c177eaeafb153 | .glb |
| cmu-batch2/out/cmu_28_07_misc.glb | 2287664 | 2.18 MiB | 7bbe5fb0a8283f62eb8adbbef764fa76e6f1da51426fe159044bcc31d9859140 | .glb |
| cmu-batch2/out/cmu_28_08_misc.glb | 2311100 | 2.20 MiB | d604fbd8211d5302a9bd3c888f1ee7aa48eab154c7f5b4f6eae6ab89138402d6 | .glb |
| cmu-batch2/out/cmu_28_09_misc.glb | 2209544 | 2.11 MiB | bedf09171c21b478bb78275af8e840464ffc6dd1387baeb1e86f40e9cc72e750 | .glb |
| cmu-batch2/out/cmu_28_10_misc.glb | 2175692 | 2.07 MiB | ba306fdaced773e74beaba5b01e25f937a5d3a5c0d5015a8376247f699e29466 | .glb |
| cmu-batch2/out/cmu_28_11_misc.glb | 2326724 | 2.22 MiB | 260aea3c48d5df0832f972b7f1ad84fdc618bd38058317a5db27be65251bdb00 | .glb |
| cmu-batch2/out/cmu_28_12_misc.glb | 2313688 | 2.21 MiB | c4afbf6e6e3b1019204373850eac5140e4769f25865508d00ecdb5b3505b1860 | .glb |
| cmu-batch2/out/cmu_28_13_misc.glb | 2274628 | 2.17 MiB | d292b29927777463a319a1b1c6bfe560e77509f9c982995627deedf7c105c931 | .glb |
| cmu-batch2/out/cmu_28_14_misc.glb | 2313688 | 2.21 MiB | 6c5b2efaaa90a7ddf4335ba0542845aacb0a2d8280366214e54e1342a8e540a7 | .glb |
| cmu-batch2/out/cmu_28_15_misc.glb | 2217356 | 2.11 MiB | d5c9d73275b977e162fa86eac95eaa453532815d24ef5a098330baa34a6b0d33 | .glb |
| cmu-batch2/out/cmu_28_16_misc.glb | 2311100 | 2.20 MiB | fbd4a5fcac4efb3f1d359b9175b71ac8f87e9faad064b4463ec45bd0600ebf50 | .glb |
| cmu-batch2/out/cmu_28_17_misc.glb | 2253812 | 2.15 MiB | dfee8893bde5782938c36a551c80d612b41e96b8c4490f1f89a7a9feb1299f3a | .glb |
| cmu-batch2/out/cmu_28_18_misc.glb | 2324120 | 2.22 MiB | 7f47890dab7e142fcbb608f03a496848286d080ce0cb6d51be469b45a7995ef9 | .glb |
| cmu-batch2/out/cmu_28_19_misc.glb | 2274628 | 2.17 MiB | 400b6d624f32efa906d12ec80439ab71ada689a4f749e4ad5f87d4134dfe7588 | .glb |
| cmu-batch2/out/cmu_29_01_walk.glb | 1951748 | 1.86 MiB | cc65ef289004387d46c289975e4ecbc17b75fac3162be83725289a3d98017ebf | .glb |
| cmu-batch2/out/cmu_29_02_sport.glb | 2256416 | 2.15 MiB | 5e8b99ab253e4fc35210f05c369d64b47f45a89e6743f7ac10b120566e3a4d1b | .glb |
| cmu-batch2/out/cmu_29_03_misc.glb | 2272040 | 2.17 MiB | 8e50a39dbec8cd3088ea7840fdcf45c20001b50f250584dc7213a4810d879e54 | .glb |
| cmu-batch2/out/cmu_29_04_misc.glb | 2342348 | 2.23 MiB | fb2d7cb11f31d0bb67108b91d46d5c9f885fcc8c7d1c9c362f8c8daa5dffa5e2 | .glb |
| cmu-batch2/out/cmu_29_05_misc.glb | 2305876 | 2.20 MiB | 981f2e08daaad054d8d4f9f3be63557366a40df59b21cfd1684ddedfdb47d1f7 | .glb |
| cmu-batch2/out/cmu_29_06_misc.glb | 2326724 | 2.22 MiB | ab00244e33b1607c0545be717a2c4f539b33ce2d91bd0b8e2494a4f93d4bc262 | .glb |
| cmu-batch2/out/cmu_29_07_sport.glb | 2266816 | 2.16 MiB | dada75b3e4e51fee9808d201ee52dd2a3544876492ef29f85e0dcc4d24314d1a | .glb |
| cmu-batch2/out/cmu_29_08_misc.glb | 2285060 | 2.18 MiB | a0f69faf1dcd0913052f4f5c25d6427ceb1ad004c285a3993ad0aebb25c4c178 | .glb |
| cmu-batch2/out/cmu_29_09_misc.glb | 2311100 | 2.20 MiB | ce697276db615b863e38941e9cc4516422b75ea8b22721e3cf1c13355c2278ab | .glb |
| cmu-batch2/out/cmu_29_10_misc.glb | 2313688 | 2.21 MiB | ec60b81ba0cae393a682f3ad54ddcaafe7aa824b5913e929e13c24d5f534c91a | .glb |
| cmu-batch2/out/cmu_29_11_misc.glb | 2305876 | 2.20 MiB | 91b9e1cd22838f97a676ecc3e7ec3c8ee3c8eb4da2e30669ffe015fc468821f0 | .glb |
| cmu-batch2/out/cmu_29_12_misc.glb | 2318912 | 2.21 MiB | ca9ced7870d69788ecb1580f1090590d39fa8f4bce09e2da8bfa61df894cbb88 | .glb |
| cmu-batch2/out/cmu_29_13_misc.glb | 2329312 | 2.22 MiB | 4621277fda14d780a4cfa13a3a1715eda58a82faf3e80fe24048ddb6918ca3bf | .glb |
| cmu-batch2/out/cmu_29_14_misc.glb | 2193920 | 2.09 MiB | aab3db4fe5f831f7c2c4c632c1282b6a9a8baa2e0892515352a4e9532b12c159 | .glb |
| cmu-batch2/out/cmu_29_15_misc.glb | 2248604 | 2.14 MiB | a3b08abef57f36667a063498fa1e2375b1d50286d52a35ee3c4bb713337cad29 | .glb |
| cmu-batch2/out/cmu_29_16_misc.glb | 2251192 | 2.15 MiB | a4c8b879242683e5540f99af325047ec8d718275f0597dd046b6999af8ec5bf5 | .glb |
| cmu-batch2/out/cmu_29_17_misc.glb | 2342348 | 2.23 MiB | fd2cde550f1e8968e475a20c85cc3b6d387d44d836435515a2dc495b639fafd3 | .glb |
| cmu-batch2/out/cmu_29_18_misc.glb | 2290252 | 2.18 MiB | f7ec7a3ff36231e227e00b214435553d9979f425c66a7ace8264a198c7071d53 | .glb |
| cmu-batch2/out/cmu_29_19_misc.glb | 2256416 | 2.15 MiB | 2006f9e9109a7894a908298ba97a8ee9870f1a253449127a4c70de5067a7eee4 | .glb |
| cmu-batch2/out/cmu_29_20_misc.glb | 2308496 | 2.20 MiB | 1d5ec9b5589f3e655088879c324eee44c3b128c57125673218b67d6af0323040 | .glb |
| cmu-batch2/out/cmu_29_21_misc.glb | 2251192 | 2.15 MiB | 96e26bb9aa5b1aebf684737b4dfe47a23a3c3f2c7fe9688c9eb1904f6ae39f3b | .glb |
| cmu-batch2/out/cmu_29_22_misc.glb | 2308496 | 2.20 MiB | 719db4c104440cdfdfd023a79ede602f07ee9772b75ec03d8deb8856dae19fe4 | .glb |
| cmu-batch2/out/cmu_29_23_misc.glb | 2290252 | 2.18 MiB | 99ad5b0661960206e19c8734b756286898edfe60df0259d608d69d37ce52a682 | .glb |
| cmu-batch2/out/cmu_29_24_misc.glb | 2326724 | 2.22 MiB | b6a37d52b3006e8f3c6cf498240e07d5962069d959cf07259fddcff9cc2ac919 | .glb |
| cmu-batch2/out/cmu_29_25_misc.glb | 2253812 | 2.15 MiB | 62f651fe9627951ed0ea774aa3e56d5c9215a9f28b7fb50161bcc1fc7091a420 | .glb |
| cmu-batch2/out/cmu_30_01_sport.glb | 2298064 | 2.19 MiB | ac03656992798edcb680f5a5c60c8252d7c0a58e4e6ba67e6a75634bddd8d729 | .glb |
| cmu-batch2/out/cmu_30_02_misc.glb | 2337124 | 2.23 MiB | f0eafad3bbaf3e94329d19311599799fdf231cf02c9d978de60a9b5cae3dfc74 | .glb |
| cmu-batch2/out/cmu_30_03_misc.glb | 2303288 | 2.20 MiB | a6214b963e6bb4b28e261d86b8a1ede865e00fe0602a6d16680472df2fa82544 | .glb |
| cmu-batch2/out/cmu_30_04_misc.glb | 2300684 | 2.19 MiB | 54bf7d456d91de8dbaec4af4a2a50be80e8cd1eb04ec5c649e964269c038fdb5 | .glb |
| cmu-batch2/out/cmu_30_05_misc.glb | 1725196 | 1.65 MiB | 74a94b335ad666da006f623c58309baaf8a8b0af5c0948fc1c380107b03137ce | .glb |
| cmu-batch2/out/cmu_30_06_misc.glb | 2326724 | 2.22 MiB | cb6c2c552c997770c965ad1b8a8a496860aa433cdf9eb6c6e9e7444298a477c9 | .glb |
| cmu-batch2/out/cmu_30_07_sport.glb | 2269436 | 2.16 MiB | ae408ad07e294cc3304d0f55db2e3a6485a18d7437b9e8e5716702d081108fc8 | .glb |
| cmu-batch2/out/cmu_30_08_misc.glb | 2238188 | 2.13 MiB | b3feb349ec45b325b34b6d39c3ee4f493a5c4813b943eda194cf3e13f7005837 | .glb |
| cmu-batch2/out/cmu_30_09_misc.glb | 2318912 | 2.21 MiB | 6753a6b1b4266914c5c8ecef5cfe5ea9f592b57b971376858ac437006c421d64 | .glb |
| cmu-batch2/out/cmu_30_10_misc.glb | 2316308 | 2.21 MiB | c6cfefe383a45eeb720e4b0d58363d489984828dd55ca23493a50b41882845d9 | .glb |
| cmu-batch2/out/cmu_30_11_misc.glb | 2308496 | 2.20 MiB | 264ba3490d28c83fdf568dc52c45c6ae63365b57586dde673f282ddeb37363ee | .glb |
| cmu-batch2/out/cmu_30_12_misc.glb | 2337124 | 2.23 MiB | 5ef6d289c7b191ad6a6806a417379b796d6c590136f8d69cf456a192446d89a8 | .glb |
| cmu-batch2/out/cmu_30_13_misc.glb | 2118388 | 2.02 MiB | 16de3ee69d9adb7474c5e82bbe1818bbb593d0d1c8468b2d643a0dd9c196340a | .glb |
| cmu-batch2/out/cmu_30_14_misc.glb | 2212132 | 2.11 MiB | 214c982dba7c6301bc65f8c3851f02f2f6145215e6bdc109a22097ef4eb2f3c2 | .glb |
| cmu-batch2/out/cmu_30_15_misc.glb | 2292872 | 2.19 MiB | dcae9c818f348db941ec5b5fc4e705207cb888005c4162bde380e4f3af242c55 | .glb |
| cmu-batch2/out/cmu_30_16_misc.glb | 2274628 | 2.17 MiB | 9fae0ac4b22c4ba933582d22d3709fb2d1dab077a90f4a27a1a3fa2719421ab5 | .glb |
| cmu-batch2/out/cmu_30_17_misc.glb | 2175692 | 2.07 MiB | 4f1a027d96f198f295c3a745750aacc92c1615d5989b7e8ebc3d1c93ecfd5022 | .glb |
| cmu-batch2/out/cmu_30_18_misc.glb | 2256416 | 2.15 MiB | fd07988eda460731dbfe943ad40c5f22818ed7bfde012c6e77e17be41f4b25cc | .glb |
| cmu-batch2/out/cmu_30_19_misc.glb | 2279852 | 2.17 MiB | 6f89410f407f1b6f851ebfbfb4cc2fe28d007d5e67503d9bc8038245e0d3b8e0 | .glb |
| cmu-batch2/out/cmu_30_20_misc.glb | 2209544 | 2.11 MiB | 8a32e355ef41f78d4f3da97be023c87fbb9eb6796ce9be6e21e4a67ffc09c103 | .glb |
| cmu-batch2/out/cmu_30_21_misc.glb | 2277248 | 2.17 MiB | 2adbb52b38e92dc8949a7652079aacea6b1e8028112dd66f2a9cb7d40dcd2de3 | .glb |
| cmu-batch2/out/cmu_30_22_misc.glb | 2318912 | 2.21 MiB | d842890d3b40bb10a1095c428ce7026f6a0074a7f2b4bafe4e3aeb1930fdce96 | .glb |
| cmu-batch2/out/cmu_30_23_misc.glb | 2230376 | 2.13 MiB | dfbd578b54482ad2252f40b607b0ba818462aaa03d571ba053271a7ef0123749 | .glb |
| cmu-batch2/out/cmu_31_01_sport.glb | 2240792 | 2.14 MiB | 30af2b7f61d2223236722ba27141598b88f5712ddd14e0dc4b935da555a4c5c8 | .glb |
| cmu-batch2/out/cmu_31_02_misc.glb | 2279852 | 2.17 MiB | 26284473f9cb57306b7c3601b75a560f08ab6bd101a284b50c9407192e8f6093 | .glb |
| cmu-batch2/out/cmu_31_03_misc.glb | 2300684 | 2.19 MiB | 2fb7db2f177d9a11fee97bca926c4727c1bd92be771c916d2aab2380ba1e202f | .glb |
| cmu-batch2/out/cmu_31_04_misc.glb | 2342348 | 2.23 MiB | d3956872a3e625b12907839abdfbe61a840463ceb7d2c9598353a6cef4b1412e | .glb |
| cmu-batch2/out/cmu_31_05_sport.glb | 2279852 | 2.17 MiB | af5241f5e11184d99ec8791d23573d49396f41133729c62e6031f235ce198717 | .glb |
| cmu-batch2/out/cmu_31_06_misc.glb | 2193920 | 2.09 MiB | 25ea1de8fa4e92bdc2be270db0029a021b85ceea0c6dd662391a7ba60aacb2d2 | .glb |
| cmu-batch2/out/cmu_31_07_misc.glb | 2298064 | 2.19 MiB | 51bbad6afd03a068e0a6fc73047ca087a243d341b3bd1041648784099a73dcc8 | .glb |
| cmu-batch2/out/cmu_31_08_misc.glb | 2300684 | 2.19 MiB | 0258d77cff8c4c8ff24ca4d285e7140f80e4b582dc9b690327cd1fba659ad1ae | .glb |
| cmu-batch2/out/cmu_31_09_misc.glb | 2326724 | 2.22 MiB | 53ebc09a9f9c66e948addaa0bcd792de85112ba03a9ddbdc33319112fc979472 | .glb |
| cmu-batch2/out/cmu_31_10_misc.glb | 2321500 | 2.21 MiB | bb1372f6a51fce38f5e710ea65f04990789af270d46ed39e33b7f3c2af215702 | .glb |
| cmu-batch2/out/cmu_31_11_misc.glb | 2217356 | 2.11 MiB | ff0b4c86f8e070aa8a79ae774b087309bc386f49de1f5d0d415da7e15ae35fdc | .glb |
| cmu-batch2/out/cmu_31_12_misc.glb | 2324120 | 2.22 MiB | d22a2b1648f261e54b23b8a025057bade0ec6278b1e0b22278e50b74db92b591 | .glb |
| cmu-batch2/out/cmu_31_13_misc.glb | 2219944 | 2.12 MiB | 2189014870b5c24c4a3f3e23e5bb41623465f98ce3145c46e2def18a51f9a564 | .glb |
| cmu-batch2/out/cmu_31_14_misc.glb | 2329312 | 2.22 MiB | e20005d21a994778b931d34650142325ac439bd8d6710e8f7730a86c3fc128f6 | .glb |
| cmu-batch2/out/cmu_31_15_misc.glb | 2303288 | 2.20 MiB | 4e5dfd5de3d865949cc7280806ab6742514de14a844997970f04b4be5c8071fa | .glb |
| cmu-batch2/out/cmu_31_16_misc.glb | 2227756 | 2.12 MiB | 25cd4748e495f716813b1267e1d3ea83459f10c9b7341df17c452ff91029ae90 | .glb |
| cmu-batch2/out/cmu_31_17_misc.glb | 2251192 | 2.15 MiB | 55ef11e4ce765487ff3ccca87acaa1e0a43d790236b3cdc95021fa9ee5c0f8a1 | .glb |
| cmu-batch2/out/cmu_31_18_misc.glb | 2321500 | 2.21 MiB | 45a775b8763dd9ea34c4e4c34bda64d1beb00f8b13953d01551f664432d503cb | .glb |
| cmu-batch2/out/cmu_31_19_misc.glb | 2251192 | 2.15 MiB | c30002318759a8a553d67c0c02dcc74f9d05357667dd1a6f43c2c7b7f62b3770 | .glb |
| cmu-batch2/out/cmu_31_20_misc.glb | 2238188 | 2.13 MiB | a032cfe93cab4abdda522712755a7b13e00ea1bd5f325b6a967f8007c0c403ab | .glb |
| cmu-batch2/out/cmu_31_21_misc.glb | 2277248 | 2.17 MiB | cf77cacd55cccceb24ff320f6313f1ac64ea2268eb498f15d94d5271b4b2b503 | .glb |
| cmu-batch2/out/cmu_32_01_walk.glb | 1410112 | 1.34 MiB | bff27c0ca98c7622d241400c34ec7dc375b28804e2d580e2d4ffded660814e87 | .glb |
| cmu-batch2/out/cmu_32_02_walk.glb | 1378868 | 1.31 MiB | 68fcc910cb20e58bcbc46740064e8d4457b43d9c02db4b50fbeb07f1b192d41c | .glb |
| cmu-batch2/out/cmu_32_03_sport.glb | 2300684 | 2.19 MiB | fc0d93c461429b388482e56dcbe23cb5d49fb2895abd4dd17c8bb898fa7761ca | .glb |
| cmu-batch2/out/cmu_32_04_misc.glb | 2298064 | 2.19 MiB | 5a0563944f2ad7da98ea2c52eb655ca5f40bb6bedbae68a352c5141d8f470415 | .glb |
| cmu-batch2/out/cmu_32_05_misc.glb | 2282440 | 2.18 MiB | b65f6e3ff3195416935a75e8d18cacaaa506380a161b95567605f75a3dd8619e | .glb |
| cmu-batch2/out/cmu_32_06_misc.glb | 2298064 | 2.19 MiB | 1a58c1e80cfad9d78e7910bb075016a86f4eab18b2c2157fb22196bf187589a0 | .glb |
| cmu-batch2/out/cmu_32_07_sport.glb | 2256416 | 2.15 MiB | 24ba4da1d5f57d93635bd58293bdb8cce1eb7cace47312c3af4e783de84707f6 | .glb |
| cmu-batch2/out/cmu_32_08_misc.glb | 2261624 | 2.16 MiB | fa043f10b40b2edd2a13dd6fdfdfe1d3a1fa7d624820e7c488d999e050002dd2 | .glb |
| cmu-batch2/out/cmu_32_09_misc.glb | 2311100 | 2.20 MiB | 6c2ae024f26fe8e56fe490d72cfb6d7c3035dc1cfc8717c8ad29c82e5a3eafb7 | .glb |
| cmu-batch2/out/cmu_32_10_misc.glb | 2313688 | 2.21 MiB | e907f4d6df459f3ad527b780be737a231910511857be7f012d270b7b986558fc | .glb |
| cmu-batch2/out/cmu_32_11_misc.glb | 2329312 | 2.22 MiB | 12f0f44d2195f9aa2551df80e9fe89efebdcb06a8d644972ab9d5533d6b46b4b | .glb |
| cmu-batch2/out/cmu_32_12_misc.glb | 2331932 | 2.22 MiB | 8b486e551d4c3739fc48fa690a085de3f119956aab06242f011b3e41e0de3295 | .glb |
| cmu-batch2/out/cmu_32_13_misc.glb | 2298064 | 2.19 MiB | 19dc61267e4164d5035bdab02cbb3bf10594fc3b8dff4e640bea8c76e945fb3f | .glb |
| cmu-batch2/out/cmu_32_14_misc.glb | 2253812 | 2.15 MiB | 5bf477c88be554dccee1d22f27d89736a11bc22f15f964e6918c8c726b1a03fc | .glb |
| cmu-batch2/out/cmu_32_15_misc.glb | 2277248 | 2.17 MiB | 5c007c953d2fba6602bf1814073ef65c9433f3cf37c83657ed4d56d6542e9aa4 | .glb |
| cmu-batch2/out/cmu_32_16_misc.glb | 2238188 | 2.13 MiB | 81d0f180d7c8c32864e56fb264fe90be54de1e4830fe4d96a542408c5d5e5188 | .glb |
| cmu-batch2/out/cmu_32_17_misc.glb | 2326724 | 2.22 MiB | b5e614589685844bb3f86b236faa0a2d47dbe1b39ec215fa68ab71b02fa7238e | .glb |
| cmu-batch2/out/cmu_32_18_misc.glb | 2222564 | 2.12 MiB | 467db8e4c0242aac93b223eac1969101950c27711ff8245c8850f73c9273025b | .glb |
| cmu-batch2/out/cmu_32_19_misc.glb | 2298064 | 2.19 MiB | 3fe33af748df027104da364950e4503026df63e31053781a9ec123988e346e8d | .glb |
| cmu-batch2/out/cmu_32_20_misc.glb | 2253812 | 2.15 MiB | 4f3513c02d4453caa1b26068dcb6e603b16b388416c2b8d4df2accf34284b0fe | .glb |
| cmu-batch2/out/cmu_32_21_misc.glb | 2157448 | 2.06 MiB | d25c5d98f5bc0287b75540d52f9da10ad1d7338247c6b63767cfa440065b97d9 | .glb |
| cmu-batch2/out/cmu_32_22_misc.glb | 2331932 | 2.22 MiB | afb489118d88b5fa2480faca9477e236c258ec951099e0b0badc8b2198789bb7 | .glb |
| cmu-batch2/out/cmu_33_01_throw.glb | 2269436 | 2.16 MiB | 9f252372f9599bc869c3756b83315f6dabc3aff33b546c468c8bab64a3e35f67 | .glb |
| cmu-batch2/out/cmu_33_02_throw.glb | 1930900 | 1.84 MiB | 779b627c859f53093a77523938a9d9be56774de7e1b720c8228e8dc9804ffefc | .glb |
| cmu-batch2/out/cmu_34_01_throw.glb | 2269436 | 2.16 MiB | aef8750ff2c36b4b226aa583337daec607049458e16cdf6d99684535e36241d3 | .glb |
| cmu-batch2/out/cmu_34_02_throw.glb | 1930900 | 1.84 MiB | 6a188e27461944c1643669c685f0255088b43928cbbf0b0101d93c1e12ec5b72 | .glb |
| cmu-batch2/out/cmu_35_01_walk.glb | 1329176 | 1.27 MiB | d94f9fced055e6eee3db0e8fa616ec387b134cce9dd8c5e7f845301cc46e01b2 | .glb |
| cmu-batch2/out/cmu_35_02_walk.glb | 1360624 | 1.30 MiB | 3f69b2f480ff00680883914898966a46d7c2e9388113c12920ae9de12d891c38 | .glb |
| cmu-batch2/out/cmu_35_03_walk.glb | 1373656 | 1.31 MiB | f0cb6938c1d4dd05bfe719363c6ee36288caf0aec276ad4ee18cd29a62a0bae2 | .glb |
| cmu-batch2/out/cmu_35_04_walk.glb | 1376248 | 1.31 MiB | 1514fed0deb24cbf3daf8186ebc8146a315e7505b5983f008f80a9d9ee564d40 | .glb |
| cmu-batch2/out/cmu_35_05_walk.glb | 1373656 | 1.31 MiB | 95c177ca088754cee8dc003701713705c920a7178749025c24c39f42afc30968 | .glb |
| cmu-batch2/out/cmu_35_06_walk.glb | 1381472 | 1.32 MiB | 9d493acbda1401307d22b7b5c68339968da7237915a7aacc36e230797c9eedb3 | .glb |
| cmu-batch2/out/cmu_35_07_walk.glb | 1329176 | 1.27 MiB | f8009594496c0a73befedf8d82d37a25b8fb4f02b9eea881cb631c7f2bdc1fcc | .glb |
| cmu-batch2/out/cmu_35_08_walk.glb | 1391872 | 1.33 MiB | 0f9cf7d8e90991c633961a72eae55609173a63ba099c28147f51c2c6ee691f7b | .glb |
| cmu-batch2/out/cmu_35_09_walk.glb | 1344804 | 1.28 MiB | c835431b3ba0c9b11e91f4e0ae0946f304652b2763d0c9579181009b6b6bf1eb | .glb |
| cmu-batch2/out/cmu_35_10_walk.glb | 1376248 | 1.31 MiB | d77d0751259fea3b1527dc5f5bbbeced088fa530b6bba9e07fc85771512cc49e | .glb |
| cmu-batch2/out/cmu_35_11_walk.glb | 1344804 | 1.28 MiB | c7b8ee7b8b0c842bb661f9c2106ebd636bb8d0fc26d443fdfb5b60d0ce6e3cfc | .glb |
| cmu-batch2/out/cmu_35_12_walk.glb | 1352812 | 1.29 MiB | 679ae5cb24b04d07ac75770093c5b14367e2412d7351e8da1f2347c5f28454a1 | .glb |
| cmu-batch2/out/cmu_35_13_walk.glb | 1391872 | 1.33 MiB | 748398c56a8985b81173481bf9b6c51bf9dcba3460d79fe0781d0c1efff2b793 | .glb |
| cmu-batch2/out/cmu_35_14_walk.glb | 1363240 | 1.30 MiB | 7c6f98097c74bb25811059473afd2dd9ee55501caa69f6d8b7bdc4b55c92120b | .glb |
| cmu-batch2/out/cmu_35_15_walk.glb | 1360624 | 1.30 MiB | 8ab860c925d236aae1b97c84c4b2b94eb23c3cd42ddb2c71db2863f2e9733370 | .glb |
| cmu-batch2/out/cmu_35_16_walk.glb | 1384060 | 1.32 MiB | 9e5435364e763d17350b64b14f726fb9500d4c85877530727d2813e4db1ae797 | .glb |
| cmu-batch2/out/cmu_35_17_run.glb | 1203992 | 1.15 MiB | 9af86553e5edbab0940a8cf05ba0c756217ea1ee0636e0da80673203ba486a83 | .glb |
| cmu-batch2/out/cmu_35_18_run.glb | 1209216 | 1.15 MiB | a0dcb291caebed2a5f159b7030c7de3ae3ad73c92c307f7d7f612ddc42c3da67 | .glb |
| cmu-batch2/out/cmu_35_19_run.glb | 1198800 | 1.14 MiB | c9b573af33cf69cdacfb728e953cadfa0271f386d550676dacd2a7853f18aae0 | .glb |
| cmu-batch2/out/cmu_35_20_run.glb | 1201404 | 1.15 MiB | d9334d96b687e558acf5aa542604b0e88cd1403e01c5ba019b923a210b630742 | .glb |
| cmu-batch2/out/cmu_35_21_run.glb | 1198800 | 1.14 MiB | 2ca6b8266c5ccd26292edbf64761ffdf3d6a524b1be1e0c11d17fe99a68f544e | .glb |
| cmu-batch2/out/cmu_35_22_run.glb | 1203992 | 1.15 MiB | dc54e80a0a3b6cc457cd34fb4a2b042836599c7f9cde88e7c124244c0e9c268e | .glb |
| cmu-batch2/out/cmu_35_23_run.glb | 1201404 | 1.15 MiB | 8ec4386415fa6cccd7704c6b3b16029f7bd6bfa93f0fecec44fb85b04a0fc9a2 | .glb |
| cmu-batch2/out/cmu_35_24_run.glb | 1193592 | 1.14 MiB | ddc0f774e8359b86855eb3604165b6469e6a25791c6f01611be237534d3f5479 | .glb |
| cmu-batch2/out/cmu_35_25_run.glb | 1201404 | 1.15 MiB | 2584cf2c3c3c8bd3d4b7788be9749f73d8f55c1bc6adb7b09d236795507e4e4a | .glb |
| cmu-batch2/out/cmu_35_26_run.glb | 1185780 | 1.13 MiB | 0caa5d749db6292d558c46d52c270c051db03cfe1d13ad9b89edb9b7ed45794c | .glb |
| cmu-batch2/out/cmu_35_27_misc.glb | 2311100 | 2.20 MiB | c373f315d74375db2e448cab8ceb70972132ef309f5175a66bb2a738df7fa7ea | .glb |
| cmu-batch2/out/cmu_35_28_walk.glb | 1365844 | 1.30 MiB | f2268514ea358161d067b054120a362cb1fc29cd15ce18a7e5f04ebde5068c0d | .glb |
| cmu-batch2/out/cmu_35_29_walk.glb | 1417924 | 1.35 MiB | 6aa97b747d07639915e27b95c3439d9cd6ad851ea7947a21462ad401eb7ecef5 | .glb |
| cmu-batch2/out/cmu_35_30_walk.glb | 1363240 | 1.30 MiB | 27e3c8faa8376d333a778a902e50f4a7fdf5352e5ef2d9b0f0216037f4f16e65 | .glb |
| cmu-batch2/out/cmu_35_31_walk.glb | 1368436 | 1.31 MiB | dbd1a377074c31f94c918dcf678a0064ff3a67a930aeac70419fb759e18431dd | .glb |
| cmu-batch2/out/cmu_35_32_walk.glb | 1350028 | 1.29 MiB | 7fdbf4129be9fa9e5464a5a252d2ac2b5fac41dc60edda4a3a91efbd949afa65 | .glb |
| cmu-batch2/out/cmu_35_33_walk.glb | 1368436 | 1.31 MiB | e6bd4ba2a8bc2ae0fb6bac61d21da34c4765e1f26b6d1f6fd1af3b1e65719a18 | .glb |
| cmu-batch2/out/cmu_35_34_walk.glb | 1365844 | 1.30 MiB | e3706e542d242caa4e4db141997b1f50b69570e5d358c07b54417b99a57d969a | .glb |
| cmu-batch2/out/cmu_36_01_walk.glb | 1456984 | 1.39 MiB | 5854d9a7c5c21991dc80305a0451796e1c179b800465b1a5117285cb7b3b1045 | .glb |
| cmu-batch2/out/cmu_36_02_walk.glb | 2331932 | 2.22 MiB | ee282bde1cb86a0a56fd07607c29c605c4363f50bc39d391f0c8caefc4eb2e28 | .glb |
| cmu-batch2/out/cmu_36_03_walk.glb | 2209544 | 2.11 MiB | 0b69c5fe80d9da04df38b7ab456a8429053fdfe86beb78ff0c33bc132881d225 | .glb |
| cmu-batch2/out/cmu_36_04_walk.glb | 2308496 | 2.20 MiB | 4eb23075bfaf23926ad8fca83f38fb246e094d535f02130bec544bcb522bb42c | .glb |
| cmu-batch2/out/cmu_36_05_walk.glb | 2311100 | 2.20 MiB | 3b2d29eed0634e519225f74239475c5f05ea0dc260ad1acbb67a9f163f7105c0 | .glb |
| cmu-batch2/out/cmu_36_06_walk.glb | 2222564 | 2.12 MiB | fc01fb1893dfa4f9e0dbf355ba5d2c458437bb884620f628ba30f24e24bec0f4 | .glb |
| cmu-batch2/out/cmu_36_07_walk.glb | 2324120 | 2.22 MiB | 25a2dc0f91793c8467ddca572d6f9a0606d372e25f622839861cca7a6c25ca5d | .glb |
| cmu-batch2/out/cmu_36_08_walk.glb | 2305876 | 2.20 MiB | a574cc00016a0fe790426d7e3ca2366144fe510e35400c52fe47b2fe23220bb2 | .glb |
| cmu-batch2/out/cmu_36_09_walk.glb | 2222564 | 2.12 MiB | 74c898f5960e0dc8e9117ba645d6d9a5dc6a7609244163fa84c2100a18570cc0 | .glb |
| cmu-batch2/out/cmu_36_10_walk.glb | 2342348 | 2.23 MiB | 83cf2f31ab1a79827d30e24bcda5843348d4aef953868194164f7cec5038b8cc | .glb |
| cmu-batch2/out/cmu_36_11_walk.glb | 2300684 | 2.19 MiB | 5797391640af240246249d645b0159335c0b80e0a214c04d089cf68794d24571 | .glb |
| cmu-batch2/out/cmu_36_12_walk.glb | 2290252 | 2.18 MiB | 14f812bce49a45dc1b7aa1e48b7b4c8bdb65d07382b89fdcf35e16ed66b7538f | .glb |
| cmu-batch2/out/cmu_36_13_walk.glb | 2324120 | 2.22 MiB | 4bb8b09e2f034674728c3c990118883d6eb40ec98bbe6299c9326cfce961288a | .glb |
| cmu-batch2/out/cmu_36_14_walk.glb | 2295476 | 2.19 MiB | 82b0d10b8177c5f3a8493fc8f63b4b1224a3705425ebd4db8461aa1dae8e921d | .glb |
| cmu-batch2/out/cmu_36_15_walk.glb | 2300684 | 2.19 MiB | 9bb3a7e06b8b8ca71621a5651b178e677e7ee2a477b576366991e59cfc8ddf03 | .glb |
| cmu-batch2/out/cmu_36_16_walk.glb | 2240792 | 2.14 MiB | d0d8bb00aa50953b48db34eccf583a1545eb326b280606d19417a0f3e5e65b5c | .glb |
| cmu-batch2/out/cmu_36_17_walk.glb | 2230376 | 2.13 MiB | 280e22ed18b6bc3b6503554d0ab7bcd63d6702751543951108e31a9d9b930926 | .glb |
| cmu-batch2/out/cmu_36_18_walk.glb | 2342348 | 2.23 MiB | c26b25b2eddf28e6ff116ba9aebe423c9a9bae5b123a4acc79b1ea25a5eaea1e | .glb |
| cmu-batch2/out/cmu_36_19_walk.glb | 2308496 | 2.20 MiB | cd2c3d8f9153382d281388aa2350e97ac0efabdc166c4924460ab955bf7e8f48 | .glb |
| cmu-batch2/out/cmu_36_20_walk.glb | 2279852 | 2.17 MiB | cb8359cb4a9940db15ee189a4f87fb8f1aa5599f978749d40034fd2b39f40141 | .glb |
| cmu-batch2/out/cmu_36_21_walk.glb | 2261624 | 2.16 MiB | 114e2af8aad428110ca04d3a54dde7b51fc390c477dbb4bda9181bc1c3566abc | .glb |
| cmu-batch2/out/cmu_36_22_walk.glb | 2342348 | 2.23 MiB | ac2ecb8440510c30fe006090988532e78d5eb60a5ac2718bdb5786851bd78d80 | .glb |
| cmu-batch2/out/cmu_36_23_walk.glb | 2240792 | 2.14 MiB | 36394c6ce5766cc011d7ec467f2985717dddc0b4fa6df634fd0a9662a2535fb6 | .glb |
| cmu-batch2/out/cmu_36_24_walk.glb | 2298064 | 2.19 MiB | 07e88901d4c418a9b33b1f1893c163f4aec041cfb6175ff1058cda2bec9a2265 | .glb |
| cmu-batch2/out/cmu_36_25_walk.glb | 2316308 | 2.21 MiB | 118411d729f3730471c03ae19a5e1d0ef88738fa17b2cf012e0489d8452c8957 | .glb |
| cmu-batch2/out/cmu_36_26_walk.glb | 2321500 | 2.21 MiB | 2885c5ed2f2815c71ad4b4c37313ae5b8ad81513424046b35a402df8b8f692d1 | .glb |
| cmu-batch2/out/cmu_36_27_walk.glb | 2324120 | 2.22 MiB | 3b16e8470ec9cec0731065ccc712a8841ede66b9feec062f0930cf8ce63017d2 | .glb |
| cmu-batch2/out/cmu_36_28_walk.glb | 2339744 | 2.23 MiB | 18f847a7c7ce6fb296256dc2f16d9c00b4aec64656af722a1427bf7757081f86 | .glb |
| cmu-batch2/out/cmu_36_29_walk.glb | 2259004 | 2.15 MiB | ed9e63033c22815671d4da851197a6f0a55b7eb25cca1887601efcbf0080c4a4 | .glb |
| cmu-batch2/out/cmu_36_30_walk.glb | 2246000 | 2.14 MiB | c852bba75e3ef7b36ce5ccd5fe05a5556bf5b64f3e2762e22c965ee9b9c0b713 | .glb |
| cmu-batch2/out/cmu_36_31_walk.glb | 2311100 | 2.20 MiB | bd96ab8b64f7fe9730b1169b19efd5337e5c5cc48d6b8daa6f0f76754797b10c | .glb |
| cmu-batch2/out/cmu_36_32_walk.glb | 2259004 | 2.15 MiB | 887e8554a2743d2a7d2a08b6ed69c723f4e9623ab57cb44112d8958b8197cd39 | .glb |
| cmu-batch2/out/cmu_36_33_walk.glb | 2342348 | 2.23 MiB | 0bc77198b844e452f5f9f7b15f9544df63aca82a242e7f8e95723d7831cf9933 | .glb |
| cmu-batch2/out/cmu_36_34_walk.glb | 2222564 | 2.12 MiB | 190b90ec3be911a7e26329330450f1298e3eb047cf1ccb93c1334daf4e62b9ba | .glb |
| cmu-batch2/out/cmu_36_35_walk.glb | 2225168 | 2.12 MiB | 4b6e94db655691205a8ea093dea15c1d6bbf68497b73f4ec78ba7432f4938318 | .glb |
| cmu-batch2/out/cmu_36_36_walk.glb | 2344936 | 2.24 MiB | e4945bfb7e658cfb2f4c5862660dec44146cfe4f6283110745081b43fc255ed6 | .glb |
| cmu-batch2/out/cmu_36_37_jump.glb | 2222564 | 2.12 MiB | 7fa8d637f1993e1427f579640fe8835fd33f6f611b67f8de7b3459d28c673114 | .glb |
| cmu-batch2/out/cmu_37_01_walk.glb | 1428340 | 1.36 MiB | 20640e6a3fdb68f0a73b215b0865edb46d51ecf84de3624d4af2c7e0eaf290fb | .glb |
| cmu-batch2/out/cmu_38_01_walk.glb | 1323984 | 1.26 MiB | 7b2191471331120c850feafed1376c97726d880d52e9f27db1195f59db0e100c | .glb |
| cmu-batch2/out/cmu_38_02_walk.glb | 1368436 | 1.31 MiB | 67e572551c45e50369178dd009d72bfcba97a1efbeca4752c8d42b380bfb65ac | .glb |
| cmu-batch2/out/cmu_38_03_run.glb | 1589788 | 1.52 MiB | 3de0e948182a5f943b510b01f82391e9e9aa7bf12acf4429984f0e282ce4f3c1 | .glb |
| cmu-batch2/out/cmu_38_04_walk.glb | 2344936 | 2.24 MiB | 98d9c1747532e4a2900ed3cefab7e0ab6d15fd1495ca163f523dee9dc9e7f97c | .glb |
| cmu-batch2/out/cmu_39_01_walk.glb | 1342216 | 1.28 MiB | 52cfaeacb56ccca0378d81097a67e7407b2d9e102d951f7237e1667212ac783c | .glb |
| cmu-batch2/out/cmu_39_02_walk.glb | 1355432 | 1.29 MiB | 955245fe9260961854b40f1ab03ef6f705b7351773271453262a9234021d430e | .glb |
| cmu-batch2/out/cmu_39_03_walk.glb | 1360624 | 1.30 MiB | 1290f459d0025299e7a38771908c79d3c73e32f709a29f86e75f856edaa90a41 | .glb |
| cmu-batch2/out/cmu_39_04_walk.glb | 1363240 | 1.30 MiB | 77fed81927de35b92310d7f45f501f82b4c59c0b01c09585add84a71561551c2 | .glb |
| cmu-batch2/out/cmu_39_05_walk.glb | 1355432 | 1.29 MiB | ee9ee43c19609b72b79495b54c83fab85798e7ca7f3f94ff9aeb88391d5a1dc8 | .glb |
| cmu-batch2/out/cmu_39_06_walk.glb | 1334400 | 1.27 MiB | 50b01002bcf144614f50a9794b1e069882b93015daa74275b0189ce5b5cb7f51 | .glb |
| cmu-batch2/out/cmu_39_07_walk.glb | 1334400 | 1.27 MiB | 249b811a8f13dbed79cb8e4974ef08b0165bdb02ef92d28b2499ed90512e6c3b | .glb |
| cmu-batch2/out/cmu_39_08_walk.glb | 1323984 | 1.26 MiB | 847fab0ea731804972025d7534cacf3e166e08cf6f7cb0a5a4ab6bdf81661933 | .glb |
| cmu-batch2/out/cmu_39_09_walk.glb | 1352812 | 1.29 MiB | 34a3423d3e9f7d77cdecd6a5e55404796f0fcf5e810fa0135abcc02298d6435e | .glb |
| cmu-batch2/out/cmu_39_10_walk.glb | 1350028 | 1.29 MiB | 00748b66774e4c981265641682f7fea347d6a276cfe7be69da04f7d52a8c090b | .glb |
| cmu-batch2/out/cmu_39_11_walk.glb | 1678324 | 1.60 MiB | 4e05ddd4f241d245c8cf61beee19ee3327d6dded9aea5366b24ca334a0aaba1e | .glb |
| cmu-batch2/out/cmu_39_12_walk.glb | 1373656 | 1.31 MiB | 34c17c0e9aa2e79d83013d189b6f041c35f8b24764b24fcdcb05efba49381e0c | .glb |
| cmu-batch2/out/cmu_39_13_walk.glb | 1342216 | 1.28 MiB | f1b5d72663266d87ce3193ef7cadacb466083297949ead7f1cf7ec0e8ee21790 | .glb |
| cmu-batch2/out/cmu_39_14_walk.glb | 1355432 | 1.29 MiB | 2f4c58f314fb368cdd4f4dd30ce7ca88ca05c2bba3885369dd4ce94113c622c4 | .glb |
| cmu-batch2/out/cmu_40_02_walk.glb | 2277248 | 2.17 MiB | 449db000eedb64f8f0b23f138f7b7ff354e8775001832757190cb3170f2a41b0 | .glb |
| cmu-batch2/out/cmu_40_03_walk.glb | 2334536 | 2.23 MiB | b0a3579b367116eb87589258df82511ce0ebdda3aec7058249583b483ab5f5b3 | .glb |
| cmu-batch2/out/cmu_40_04_walk.glb | 2277248 | 2.17 MiB | 3b3e6da3dbebb5d2453e8c843aec86060c0731ff60925e78fbe9527f53180558 | .glb |
| cmu-batch2/out/cmu_40_05_walk.glb | 2313688 | 2.21 MiB | 703002bc94ee13781d7a245be25992b1fbe50f3f4de96e0b578842fcfc9ad23c | .glb |
| cmu-batch2/out/cmu_40_06_jump.glb | 2321500 | 2.21 MiB | dcf61f38d061380805e207bafdbe448f2f3880e06ea5f083f074f70fd9c1c20d | .glb |
| cmu-batch2/out/cmu_40_07_jump.glb | 2290252 | 2.18 MiB | 4e47404f392dd64cc320d823e0765687ea7d62f7123b2ebb5238a59198d71078 | .glb |
| cmu-batch2/out/cmu_40_08_jump.glb | 2303288 | 2.20 MiB | db5c6296bd397c26209826ea1ca758a03723b064c4f0d210e5ebf72d67194e6b | .glb |
| cmu-batch2/out/cmu_40_09_jump.glb | 2318912 | 2.21 MiB | 3fa90b7cca9a264a63d0272e98660961272928f29135904d4f4bdbae4d08736b | .glb |
| cmu-batch2/out/cmu_40_10_misc.glb | 2339744 | 2.23 MiB | 7d823b33ef0bc0655914c4462738956be5dfae48ad516e34c88cdf83fb3f10d1 | .glb |
| cmu-batch2/out/cmu_40_11_misc.glb | 2300684 | 2.19 MiB | 2ebce08303f92abe57f9fd825700c16edb17d332c25e7b14732a8531cb102015 | .glb |
| cmu-batch2/out/cmu_40_12_sport.glb | 2316308 | 2.21 MiB | d76c2247a1e42f387348c0fcac609151d1412e52665aa500a4e7c1f221d0794f | .glb |
| cmu-batch2/out/cmu_41_02_walk.glb | 2238188 | 2.13 MiB | 6801656811b67b246a8c74b06b1c9f49173b038828a63374dcc4a822eb1be0e1 | .glb |
| cmu-batch2/out/cmu_41_03_walk.glb | 2287664 | 2.18 MiB | 4e3a529078f1a218faf6184fa8432bdad54b16627d881c216d99971ea8b2225b | .glb |
| cmu-batch2/out/cmu_41_04_walk.glb | 2324120 | 2.22 MiB | e54c3825280fd779bdeb41ee29bd65ee32c1f00d7b251518d240e713d02802d8 | .glb |
| cmu-batch2/out/cmu_41_05_walk.glb | 2272040 | 2.17 MiB | 79e1c917d7799e0bccf6aedc48c274ca1a3ba86f46e46437935202074c8b2de1 | .glb |
| cmu-batch2/out/cmu_41_06_walk.glb | 2329312 | 2.22 MiB | 4043867f990d0423be9dec773198d91ecb90c330711ff9e4f67f9d26713c6149 | .glb |
| cmu-batch2/out/cmu_41_07_jump.glb | 2321500 | 2.21 MiB | d0ec05ba543e90ec0a137a615a7ebea1e97f56377170add4b06edfa7771409f8 | .glb |
| cmu-batch2/out/cmu_41_08_jump.glb | 2313688 | 2.21 MiB | 033c4891b595ef24298e16aa918828c5fd738319b02dc92ea0d9178d5381c0f7 | .glb |
| cmu-batch2/out/cmu_41_09_jump.glb | 2277248 | 2.17 MiB | 14e2777c64349664622e822b33205bbdcd13c09bbc73e2e467d12b252df32461 | .glb |
| cmu-batch2/out/cmu_41_10_sport.glb | 2227756 | 2.12 MiB | e242981fb43ae43edf92f2bd3493e032e2602bd44ac7fe756d24f1ae3a920887 | .glb |
| cmu-batch2/out/cmu_41_11_sport.glb | 2266816 | 2.16 MiB | 26fd9b2942d25269dfb6afa5ad544dabc47609e590a9517c0c472a92fe003b28 | .glb |
| cmu-batch2/out/cmu_42_01_misc.glb | 1834568 | 1.75 MiB | 74b033073f6d1110e2201d8c9ec02e295512c70a67a4d043dd3c866b32bbba66 | .glb |
| cmu-batch2/out/cmu_43_01_walk.glb | 1368436 | 1.31 MiB | c519c097a312d19980c54639d8602718b787c4ba65d387e5ad1857f8105bf6b9 | .glb |
| cmu-batch2/out/cmu_43_02_misc.glb | 1683532 | 1.61 MiB | e21f997fabcf9122793a9b98b1e5055292387ffaac425c73b562b30edadd91c2 | .glb |
| cmu-batch2/out/cmu_43_03_misc.glb | 1641852 | 1.57 MiB | 31f1a01cebf89ffa37e4f2c5ed08bee9d0902674a21a1a8f129f45617f86c531 | .glb |
| cmu-batch2/out/cmu_45_01_walk.glb | 1391872 | 1.33 MiB | 5320348f1a8767b66dbdbead774bc59bb4f7f2fd0aa7555b92867008c8b24dba | .glb |
| cmu-batch2/out/cmu_46_01_walk.glb | 1496044 | 1.43 MiB | 4b3cf4cad3e113630fc3470bd0b021006986c92d63247bda7bc5bdc0ffd16a5d | .glb |
| cmu-batch2/out/cmu_47_01_walk.glb | 1954336 | 1.86 MiB | bb6b3637a95acd56cba9f7fafd9a4e640dc354554778cf55ad26b946ee8fb13a | .glb |
| cmu-batch2/out/cmu_49_01_walk.glb | 1519480 | 1.45 MiB | 12b7f89cef057f713a7132df549cb0acf49912fef4a103db2659d7719166dcf5 | .glb |
| cmu-batch2/out/cmu_49_02_jump.glb | 2180884 | 2.08 MiB | 137d2c111cc9784474a909e153dcfed3bbccb0e768669a3c8a179f599f79ead5 | .glb |
| cmu-batch2/out/cmu_49_03_jump.glb | 2074136 | 1.98 MiB | f98e1ef4106bac32bec4ce6e7332273ddcb586b2d75dcc5387c2eaa38724309e | .glb |
| cmu-batch2/out/cmu_49_04_jump.glb | 1258740 | 1.20 MiB | 220c4ab9e61dd7323918dc05284862e4f5dbc4da2a8280505f73770bb68c8c13 | .glb |
| cmu-batch2/out/cmu_49_05_jump.glb | 1201404 | 1.15 MiB | dffb177ad5c7a9402539c180c57dd6ef34e9845ac6dbfafdc51931363a0c9a68 | .glb |
| cmu-batch2/out/cmu_49_06_misc.glb | 1407492 | 1.34 MiB | 6268d77dd73c0af16966af3cd7f9315d27a9215bc99f76100afe5bf9a27afaaf | .glb |
| cmu-batch2/out/cmu_49_07_misc.glb | 1402300 | 1.34 MiB | 99ffc3883bef3ff3a491818c6219889abbcb128d06eb1bbde8420c8671534064 | .glb |
| cmu-batch2/out/cmu_49_08_misc.glb | 1469992 | 1.40 MiB | 3b23483fbee0b93b62d4d974c30abe49d9cf21d0bf6389ae938d768f7d2bf5ee | .glb |
| cmu-batch2/out/cmu_49_09_dance.glb | 2342348 | 2.23 MiB | 5b35bba0ff877c76fffcb468ec11e530f4ec4bef20d87a3905561f58dd3baf81 | .glb |
| cmu-batch2/out/cmu_49_10_dance.glb | 2022056 | 1.93 MiB | 7b8f3d9b5f5e08a462060cbe3d1ad8ab295e2303c4a77c510a9973cc36f16fe0 | .glb |
| cmu-batch2/out/cmu_49_11_dance.glb | 1873628 | 1.79 MiB | 034f8f64d53928da7ccd4b496aecce02693b7814414d49da92190f1bd8a6fddf | .glb |
| cmu-batch2/out/cmu_49_12_dance.glb | 1831964 | 1.75 MiB | 65041c29f14e39b7512e4d830a38e6d19c3eec9d6e4c05ee9a317981cb3ad5bc | .glb |
| cmu-batch2/out/cmu_49_13_dance.glb | 1436152 | 1.37 MiB | a377f4c2eb87ab703e2ff631e55a38a8392b7a7818007b901182cd8cc24ea56c | .glb |
| cmu-batch2/out/cmu_49_14_dance.glb | 1498648 | 1.43 MiB | 849dd2d6cfeb887ebe65a91df2637101dcda5211ef57ab4ef8648b335794d5db | .glb |
| cmu-batch2/out/cmu_49_15_dance.glb | 1712164 | 1.63 MiB | b5e9a487a0725af320e61f9639992eb8ad15914f64ec2817c7598446c312699c | .glb |
| cmu-batch2/out/cmu_49_16_dance.glb | 1834568 | 1.75 MiB | 9071d8a229286f7f785ca0f41e8ad70de5caec2d4c5a54c3d374ef6c3930f4a1 | .glb |
| cmu-batch2/out/cmu_49_17_dance.glb | 1584580 | 1.51 MiB | 4adf219a4cae91bb77f84dd333fe381a816e9daa8313e901bd7781e7c494d31c | .glb |
| cmu-batch2/out/cmu_49_18_misc.glb | 1813720 | 1.73 MiB | 9cff58c48314c49389891c2269b439937caa72b68ade4fadbd14b18bb5a01488 | .glb |
| cmu-batch2/out/cmu_49_19_misc.glb | 1717384 | 1.64 MiB | 2c5b1ad074ebe8f1ee7d58c02f636a7b8b1dea7a92bbf296765a2b1996473b0c | .glb |
| cmu-batch2/out/cmu_49_20_misc.glb | 1680916 | 1.60 MiB | 19b49d4357224494a3016e543b32ff2afc233942e79c69d32b932641b40371ca | .glb |
| cmu-batch2/out/cmu_49_21_misc.glb | 2147048 | 2.05 MiB | e6a38fe2da6f6daa397ba32fda14c700d1b7c465110d195b60ae8dd4eb2833ee | .glb |
| cmu-batch2/out/cmu_49_22_dance.glb | 1933520 | 1.84 MiB | bc916e3f1a51145f77a383aa73178461ffb2a21c138ecf3b26833a12ea757637 | .glb |
| cmu-batch2/out/cmu_54_01_misc.glb | 2094952 | 2.00 MiB | 03a201bd3d1106d73717fbd3e23fd27e7f747b29fef4e7f94625e0f9e90f9209 | .glb |
| cmu-batch2/out/cmu_54_02_misc.glb | 2214752 | 2.11 MiB | 31d421525e8cf4e199b23eb5c49a023b8b5004ecd646d438cd3123b7566f1ada | .glb |
| cmu-batch2/out/cmu_54_03_misc.glb | 2298064 | 2.19 MiB | 40562691559b7238d6cf56a6f43a979a8ae13ca5522d7f0d8cbd8ee82c797827 | .glb |
| cmu-batch2/out/cmu_54_04_misc.glb | 2295476 | 2.19 MiB | 55d45e1a6f8a88fb7b5a28e3d02b3272ec699bcb971da350e6d9656262bec3f1 | .glb |
| cmu-batch2/out/cmu_54_05_misc.glb | 1790284 | 1.71 MiB | eeaad86cc0e9305c2440b6d7591dda782b01a375d5770fbf79d8c054dbedff86 | .glb |
| cmu-batch2/out/cmu_54_06_misc.glb | 2303288 | 2.20 MiB | 34986a591f235fc6327e84bc11d6b0974fc0900ee30678a1c1b70574bebbbc11 | .glb |
| cmu-batch2/out/cmu_54_07_misc.glb | 2256416 | 2.15 MiB | d71c51ef216f87b8b3583f74a701b57dd1d8f9eb72c22dad0077eb5be6d200aa | .glb |
| cmu-batch2/out/cmu_54_08_misc.glb | 2321500 | 2.21 MiB | 7281cbe39235570089f4973898b36e9b7014c64a387d142a688c491b78f012e8 | .glb |
| cmu-batch2/out/cmu_54_09_misc.glb | 2102764 | 2.01 MiB | a56e42b6499f69f2a2a3f6bbfa5bc499683db9e2be690768fa99a3ecd187f711 | .glb |
| cmu-batch2/out/cmu_54_10_misc.glb | 2321500 | 2.21 MiB | b71277012290859de17f504055aa278ab96fe918f0c4223e0c9dee91a1e96e7c | .glb |
| cmu-batch2/out/cmu_54_11_misc.glb | 2206940 | 2.10 MiB | adc24d14fcd210704bf7db42c23d7628a26b76b6b1fa70d42c781de0d0ee6951 | .glb |
| cmu-batch2/out/cmu_54_12_misc.glb | 2290252 | 2.18 MiB | d35c774d68f7975f2fa1f9a9865cc3ea8d6e18af824c8c8d8944d13a53309deb | .glb |
| cmu-batch2/out/cmu_54_13_misc.glb | 2157448 | 2.06 MiB | ad3563fbf51a5dce97f05373a695d931cf72e2f11ec549a9c295ce98267b0e7b | .glb |
| cmu-batch2/out/cmu_54_14_misc.glb | 2154860 | 2.06 MiB | 0cfd43cdf5d45bbd05c7dc578c199d51877b0e34b2bc7875ee8cfa0f1abd9df2 | .glb |
| cmu-batch2/out/cmu_54_15_misc.glb | 2290252 | 2.18 MiB | 3b14c0a6eb0011e5189b95a64713a942c6542a7d624572db5e177fb8b3372084 | .glb |
| cmu-batch2/out/cmu_54_16_misc.glb | 2287664 | 2.18 MiB | 3172102f95d5c13c82df8c26578e64cf56b8ce76476cf2a363f1ee0fff269fd4 | .glb |
| cmu-batch2/out/cmu_54_17_misc.glb | 2318912 | 2.21 MiB | 45b127fc17a557ece991dee4d789cc71801cc3e2d07ce3b624f0984fcb3d1a9c | .glb |
| cmu-batch2/out/cmu_54_18_misc.glb | 2149636 | 2.05 MiB | 950d9f085b185c2c0e33d455977e53726c966e514c6c01002e48faa9603bee7b | .glb |
| cmu-batch2/out/cmu_54_19_misc.glb | 2253812 | 2.15 MiB | c8e26f6dccbd092378e2c74cf92323f92360eb5afbf74586c3cc860c7bb08acb | .glb |
| cmu-batch2/out/cmu_54_20_walk.glb | 2337124 | 2.23 MiB | 5d609284856831047504d75d8f6cf88806552010f43ab348c054fb4dc6631a84 | .glb |
| cmu-batch2/out/cmu_54_21_walk.glb | 2308496 | 2.20 MiB | 8e4b6f5329ecb21a9d7ab7382224fc22f79aa4711d8053655fbfd5dc3752849c | .glb |
| cmu-batch2/out/cmu_54_22_walk.glb | 2196508 | 2.09 MiB | 12b4795d9d8b043ba3adbf6d0aea89b93607b401f1cd14bc99134be9ecf9f954 | .glb |
| cmu-batch2/out/cmu_54_23_misc.glb | 2339744 | 2.23 MiB | 648eb450b0d868d8a99e2473072cfcaf457e6e2bc3ad3405cc2b90fdadeeb903 | .glb |
| cmu-batch2/out/cmu_54_24_misc.glb | 2261624 | 2.16 MiB | 9eb324b83b77a4ae184728af07605f559af5c6cb8ceb5020980a200e44dcc501 | .glb |
| cmu-batch2/out/cmu_54_25_misc.glb | 2279852 | 2.17 MiB | bc24aff3ba2702dd94825e126ea956bae4eb3646d5235eb96807d65e13e7e4a4 | .glb |
| cmu-batch2/out/cmu_54_26_misc.glb | 2115800 | 2.02 MiB | 0a96381956e9e94a78fb39d940960290a3cb025fc6b91df5c54ee2ed2f01655b | .glb |
| cmu-batch2/out/cmu_54_27_misc.glb | 2214752 | 2.11 MiB | 4b4a8d5b8b2cfc099ce955ddbbe305c8ec8a69ab9a99aa277618eb855b96fa14 | .glb |
| cmu-batch2/out/cmu_55_01_dance.glb | 2272040 | 2.17 MiB | 6a8ba13122f0ea6a87b33a9886d84c49fb5431e6c5d981dc8ffa0fdfa03c38cc | .glb |
| cmu-batch2/out/cmu_55_02_dance.glb | 2230376 | 2.13 MiB | 0dfcdbf49323112bcc6c93061357881723ff8e33aefc1609f992c63e97adad34 | .glb |
| cmu-batch2/out/cmu_55_03_misc.glb | 2274628 | 2.17 MiB | a3f763ba5f2b1ec28c9e63220c4c5200fd2b267d764a389387327e63bc54d65f | .glb |
| cmu-batch2/out/cmu_55_04_walk.glb | 1441360 | 1.37 MiB | 4bf37a60b81d6fbd8d6d910199f4300525c9c89a36609354c53bebdca2d35db9 | .glb |
| cmu-batch2/out/cmu_55_05_misc.glb | 2316308 | 2.21 MiB | 6e7fc7d293f80a5e24b661251bf99f653ba627f4b1bfdaa5a07420d4f187c1ef | .glb |
| cmu-batch2/out/cmu_55_06_misc.glb | 2303288 | 2.20 MiB | 7c99cd29f78ac4af91648ebf4aa41772cc4b4a1cfaececc594bd88736dc47c0c | .glb |
| cmu-batch2/out/cmu_55_07_misc.glb | 2285060 | 2.18 MiB | 399ddb39513d34ef2a2662484449a9aa5f8a13297f4de9ebc0d31a8eb6ef67f5 | .glb |
| cmu-batch2/out/cmu_55_08_misc.glb | 2253812 | 2.15 MiB | beb19a436cd07275e9952cfe07f557223f41624246d83e5b30b338a26dbbc893 | .glb |
| cmu-batch2/out/cmu_55_09_misc.glb | 2316308 | 2.21 MiB | 361fc85e2b06cfc5d2cc344cae1120ecb4eea458fa75fa0e6eb79aba3e2ae822 | .glb |
| cmu-batch2/out/cmu_55_10_misc.glb | 1982996 | 1.89 MiB | 82461293e73e5e861b78d147607dd0067c8f5674fbd5209d272289770bd7a7fc | .glb |
| cmu-batch2/out/cmu_55_11_misc.glb | 2232980 | 2.13 MiB | 8b67e1649061a217d8691ceddedca252561c0ad460572c8c23edfa953a992ebe | .glb |
| cmu-batch2/out/cmu_55_12_misc.glb | 2175692 | 2.07 MiB | 2cd812642c58272989b5e682919f2a924aa720d37370f0f4210849d0c22121ea | .glb |
| cmu-batch2/out/cmu_55_13_misc.glb | 2303288 | 2.20 MiB | aa99d0cef79d4106e9ef6d699293bc0fb3acb655d4aff39bcce5e1a56f9b416f | .glb |
| cmu-batch2/out/cmu_55_14_misc.glb | 2326724 | 2.22 MiB | d96e71130ecc8f6f4a12f8f93459a77175d4da6b3e61212bbaeffd42cebc7547 | .glb |
| cmu-batch2/out/cmu_55_15_misc.glb | 2298064 | 2.19 MiB | 1e9272869707b8b7a1a5a6fe22aee4a068107c92fa90038c2d23828a7b78e5d4 | .glb |
| cmu-batch2/out/cmu_55_16_misc.glb | 2313688 | 2.21 MiB | 1d8e5b8c1ed2a5c01555ad2a4393d04cac1aca1a3f62b0627a31b60c5decc87f | .glb |
| cmu-batch2/out/cmu_55_17_misc.glb | 2331932 | 2.22 MiB | 2aec3ffaff36ea9ed92f7ad5bd0e832f5e7704fd1b10eb8aa2e85dff9263b1cd | .glb |
| cmu-batch2/out/cmu_55_18_misc.glb | 2264228 | 2.16 MiB | 68a63486d5ece1d4b7c7369f418196cf3e4d247a92d8c8a52672c786c01c4d8e | .glb |
| cmu-batch2/out/cmu_55_19_misc.glb | 2329312 | 2.22 MiB | 9a5b3747ce246bdb7da1534e5a6e2c94dbbfeaf087a89cc83e6ea89964220ac7 | .glb |
| cmu-batch2/out/cmu_55_20_misc.glb | 2292872 | 2.19 MiB | 6552b6cee39b719da7bdc2afba55bbb6df22b564f1e3b657d1915de3cd711088 | .glb |
| cmu-batch2/out/cmu_55_21_misc.glb | 2235568 | 2.13 MiB | ba29b1c92125f6ee7184b0dd7d75b098a32e10965f79f739c157f16c847abce0 | .glb |
| cmu-batch2/out/cmu_55_22_misc.glb | 2313688 | 2.21 MiB | f0ff8563e957ed85a116e600e1cf87e01a061ec61c290755c80ba4c45d6b896a | .glb |
| cmu-batch2/out/cmu_55_23_misc.glb | 2292872 | 2.19 MiB | 5b10b1a258b28c66c1302674077403066231c8d38f843797bd5b593303695a43 | .glb |
| cmu-batch2/out/cmu_55_24_misc.glb | 2337124 | 2.23 MiB | 55a2c19279281a343fe62ec7649f96e7148a71dab79972d3928c99a50eaf8a5d | .glb |
| cmu-batch2/out/cmu_55_25_misc.glb | 2282440 | 2.18 MiB | 40b6c0aa93d697cddb95c3f2d32921e914af52b86b04cb37e107d6bd09919506 | .glb |
| cmu-batch2/out/cmu_55_26_misc.glb | 2282440 | 2.18 MiB | 1075562989c9f989adfcea5d1d5866f7b88b56679b70773e7ef306c6182accf2 | .glb |
| cmu-batch2/out/cmu_55_27_misc.glb | 2279852 | 2.17 MiB | ec3802af4b09eb140c0b21adb71d834c5b558017c5d5cef466431ecd51d7b7e5 | .glb |
| cmu-batch2/out/cmu_55_28_misc.glb | 2298064 | 2.19 MiB | 069920faff6d2cbd913797c08273f358809ba1d4cae408486e89b51fa2d9b2d6 | .glb |
| cmu-batch2/out/cmu_56_01_walk.glb | 2076740 | 1.98 MiB | 5a82aa236c0a89899c688f51cf07121aecf4ad8d6948415cbca5bd77ebf5c366 | .glb |
| cmu-batch2/out/cmu_56_02_misc.glb | 2209544 | 2.11 MiB | 1fc48c826b1ec03aa35dbb3bc40cfbc0db2eadc3b1fc19a7bd0cb98bef118b67 | .glb |
| cmu-batch2/out/cmu_56_03_punch.glb | 2342348 | 2.23 MiB | be15312637be9e40cdd8e937abb291e75e7b6f43d03c0599227b25f459b8520c | .glb |
| cmu-batch2/out/cmu_56_04_punch.glb | 2272040 | 2.17 MiB | 0252363669b62fa355a9d66c6259a75d9d2a5a3cee368d8413ab986a1949b2c1 | .glb |
| cmu-batch2/out/cmu_56_05_punch.glb | 2292872 | 2.19 MiB | 442d22bd820e6ecfd3751ca6332849215028cbdcb17ba77d86f867d245d05cb0 | .glb |
| cmu-batch2/out/cmu_56_06_punch.glb | 2274628 | 2.17 MiB | 774546e324926401ea12862e42de917d1547cc4daecfb8f3d6afe55a9767a883 | .glb |
| cmu-batch2/out/cmu_56_07_jump.glb | 2321500 | 2.21 MiB | a7bdd4d67e7225a4ca4539d63a30a2dc864d64b23e04e58b70a86d9a43bed8ae | .glb |
| cmu-batch2/out/cmu_56_08_jump.glb | 2303288 | 2.20 MiB | 567175005184a4917cd3e16d6a4c158e50ec79bb540bf1185b02c0311daab8fb | .glb |
| cmu-batch2/out/cmu_60_01_dance.glb | 2264228 | 2.16 MiB | 0d57b04a42d696b48c1def9447a2fde6cc20211f0a581b1d9ec49d4c547b4505 | .glb |
| cmu-batch2/out/cmu_60_02_dance.glb | 2188696 | 2.09 MiB | 717882ce6feffa8703303f88cf741ee9bb7220b9c40ce629aa7b661ada7193fc | .glb |
| cmu-batch2/out/cmu_60_03_dance.glb | 2287664 | 2.18 MiB | 215bf8f388ac74d6c8ca8a08d4bf49b9c37f0d361d38753049bb8c94bd7843ac | .glb |
| cmu-batch2/out/cmu_60_04_dance.glb | 2313688 | 2.21 MiB | 2c57927155ec87995e805c6566d82324ae86f9c5469a3bd1edeb5f3b19480853 | .glb |
| cmu-batch2/out/cmu_60_05_dance.glb | 2188696 | 2.09 MiB | ea97c4040d13d3cb7ea04dc526a7228742730b59487d5ff1fa5299d0ddb4224e | .glb |
| cmu-batch2/out/cmu_60_06_dance.glb | 2248604 | 2.14 MiB | 72a608ae32e3a1c5709475e08f02f1d70baa29907a41f7dc09d9df3eb571dbf5 | .glb |
| cmu-batch2/out/cmu_60_07_dance.glb | 2173072 | 2.07 MiB | a3b0ea5945d2886a3978bbdec167557ed22c953d727d45da8d1372ec003ed22c | .glb |
| cmu-batch2/out/cmu_60_08_dance.glb | 2209544 | 2.11 MiB | 32a19cfbb5bac3eda51c15ff36dd64377f900ff0af4ae8ba58820fc4312da43a | .glb |
| cmu-batch2/out/cmu_60_09_dance.glb | 2212132 | 2.11 MiB | 4c2e56ab0563bcd3e854df06405c3f4308b3047d0857849a37e3c57ac92c2688 | .glb |
| cmu-batch2/out/cmu_60_10_dance.glb | 1873628 | 1.79 MiB | cdaa0161802dc37b7137bb9641cc4a69a5c6a875d82bff4e81b8fea55950d900 | .glb |
| cmu-batch2/out/cmu_60_11_dance.glb | 2193920 | 2.09 MiB | 0a3e4faf5a8d4c287a34af9fe373678196da0dd25c22871239d0575388238aa9 | .glb |
| cmu-batch2/out/cmu_60_12_dance.glb | 2196508 | 2.09 MiB | e6b804a32e629bb458d6b883cca0143c1fe3e2647b17d290c2aee1712b3374e9 | .glb |
| cmu-batch2/out/cmu_60_13_dance.glb | 2277248 | 2.17 MiB | 9e69e800ecb1c46ed52549b8c8b27d2f9fcecd16b74358f5bac8d6f11fccc137 | .glb |
| cmu-batch2/out/cmu_60_14_dance.glb | 2110576 | 2.01 MiB | 2460848f95d39d7330491c4252928d9f90d7a9d2753494c9c900b17c2d05da1c | .glb |
| cmu-batch2/out/cmu_60_15_dance.glb | 2209544 | 2.11 MiB | 78e4096c893c6d92d547e801c7963ea29b378de3af231f008ded9fa09baf8c40 | .glb |
| cmu-batch2/out/cmu_61_01_dance.glb | 2264228 | 2.16 MiB | a580f36210afb7367315a0faf7d2d4abcf38748c6486d61d0c564f5d9bfa6fdd | .glb |
| cmu-batch2/out/cmu_61_02_dance.glb | 2188696 | 2.09 MiB | 875392d3cbc4c941f5ba50492bf41e8d81e51bda33f572ec979b401b4ecc8a6a | .glb |
| cmu-batch2/out/cmu_61_03_dance.glb | 2287664 | 2.18 MiB | d8a3007e4b4f87bb1f487506a846cb1efef978f52e0b072f4897e1ed820bd569 | .glb |
| cmu-batch2/out/cmu_61_04_dance.glb | 2313688 | 2.21 MiB | 2e03913d27b827bcdd77251fbe53a585483e968adc11309ea8f5bc9565a5cbc2 | .glb |
| cmu-batch2/out/cmu_61_05_dance.glb | 2188696 | 2.09 MiB | d886c9a0d2450bc8f99ad7f7c706bc91d9b27f8e6a2d44e4172f4248f18343d5 | .glb |
| cmu-batch2/out/cmu_61_06_dance.glb | 2248604 | 2.14 MiB | 0d6ae3b90974d83e8fe324e21512cad02cf60d13bd6973b93ce9d3aad01a7560 | .glb |
| cmu-batch2/out/cmu_61_07_dance.glb | 2173072 | 2.07 MiB | 6388a00e3354c6a08408fa43a12efdd228b52f8f9ae983efb8f04131a1f43fa0 | .glb |
| cmu-batch2/out/cmu_61_08_dance.glb | 2209544 | 2.11 MiB | 7ebb0e3949800c4201a300c7836df3d8448659958c77c61a35c7ae6bde77b8ff | .glb |
| cmu-batch2/out/cmu_61_09_dance.glb | 2212132 | 2.11 MiB | 1a8f769f9a843dece70b844beb727439c64e8771d598db2540ae1cc5704481e6 | .glb |
| cmu-batch2/out/cmu_61_10_dance.glb | 1873628 | 1.79 MiB | 8c15faefe7ca5a0ba78ae0eb627930fdc5182846020737f2fc32df3b983ef133 | .glb |
| cmu-batch2/out/cmu_61_11_dance.glb | 2193920 | 2.09 MiB | 5c1eb658ce322d9a8df481404c614cbd7aa8934df9dd299fbad710eb927cc15a | .glb |
| cmu-batch2/out/cmu_61_12_dance.glb | 2196508 | 2.09 MiB | dedf19389b323bc0fc8bcc748656d7f9febdfc3ca2f9e109af35aa09b000480b | .glb |
| cmu-batch2/out/cmu_61_13_dance.glb | 2277248 | 2.17 MiB | 55cd7be8636bce14680cbc18f0c9fa81031435e5b77749671edf44da65ec1733 | .glb |
| cmu-batch2/out/cmu_61_14_dance.glb | 2110576 | 2.01 MiB | df1b90dac519bca2d962d2680689f6b75960f5349a801cd802e5279ce7d0f923 | .glb |
| cmu-batch2/out/cmu_61_15_dance.glb | 2209544 | 2.11 MiB | fc733007eb9a1872fda481a0c0f66a71b18de1343d7ae0781c9d4b9ae7f7bb01 | .glb |
| cmu-batch2/out/cmu_62_01_misc.glb | 1800716 | 1.72 MiB | c82d09c32653998f951d0aa27e05f736cba4a25e77c0a0e47ecd6a469ba03c1c | .glb |
| cmu-batch2/out/cmu_62_02_misc.glb | 1772072 | 1.69 MiB | 15a24d3d42dfe98e665e5e67b2dc9dca9e9a5e7bbf87a22d3658ec040dc83dcc | .glb |
| cmu-batch2/out/cmu_62_03_misc.glb | 1990808 | 1.90 MiB | 7eb481e8dfeaf7fee2b254745c2480d951c88932bf0fa035689d5fe9910074ca | .glb |
| cmu-batch2/out/cmu_62_04_misc.glb | 1975184 | 1.88 MiB | c3a88cfbd902756ca440d1d5334e6bb9c6a2c44a34b3aa50b83107d3ec47c9c2 | .glb |
| cmu-batch2/out/cmu_62_05_misc.glb | 1850192 | 1.76 MiB | 54cdef07302df3d133916683262af2be9e8f0a035e91d6ddaf7d090ec211a9de | .glb |
| cmu-batch2/out/cmu_62_06_misc.glb | 2246000 | 2.14 MiB | 48ff95c460f3022d509225d3ce3f1b1682731401e60e3efafb8e215293887a9f | .glb |
| cmu-batch2/out/cmu_62_07_misc.glb | 1821532 | 1.74 MiB | cc77d9652506d6a9e5ab73f9fb790fd3980963d1a2ab7509989c70fc16d8e198 | .glb |
| cmu-batch2/out/cmu_62_08_misc.glb | 1678324 | 1.60 MiB | cef1a55e485a2d806084f7cf51531b1730cdf42091d5157793466bd9d38b7189 | .glb |
| cmu-batch2/out/cmu_62_09_misc.glb | 1837156 | 1.75 MiB | d1181a6d3b99f37175409d0bd8c9e0dde88a76b9c978e3f745f0aa98580c9ccc | .glb |
| cmu-batch2/out/cmu_62_10_misc.glb | 2147048 | 2.05 MiB | 678f023cebfdcb3956b0c8724940c58be53ef90ab186acdf4ffd506a50ad3383 | .glb |
| cmu-batch2/out/cmu_62_11_misc.glb | 2303288 | 2.20 MiB | 355c05abe1bf80a0d4ebb2c99f8fad65f0725ebcdc59e9dde379a001ec9a15f2 | .glb |
| cmu-batch2/out/cmu_62_12_misc.glb | 1735600 | 1.66 MiB | 84ff1298369cc2f29b6ddd5aaa383de8130fa396c6e0efd4eb98a8a3955f0b38 | .glb |
| cmu-batch2/out/cmu_62_13_misc.glb | 1917896 | 1.83 MiB | 4327cc60bd5f4d8623210208ec2f8e7fdab2aab7b9d1883fe38e988edfefe1fa | .glb |
| cmu-batch2/out/cmu_62_14_misc.glb | 1535104 | 1.46 MiB | 324c32dec00d069f07bc50dfe1292484fa74baa8b8b1796e45bc803af3093086 | .glb |
| cmu-batch2/out/cmu_62_15_misc.glb | 1537708 | 1.47 MiB | 78f9b27cc69cc7678a2f0c2a4a8ff0a259f8baf647e1eeb197cffb8096fe569f | .glb |
| cmu-batch2/out/cmu_62_16_misc.glb | 1503856 | 1.43 MiB | 861866f6fae685119fa9e932fd1d7d17f31f6725df6120ac88893ad0e9ccde6d | .glb |
| cmu-batch2/out/cmu_62_17_misc.glb | 1563732 | 1.49 MiB | 0852aa6606cf9aa0eba9daac75649583ed5f7c4696e1503de7d18c83002c0c12 | .glb |
| cmu-batch2/out/cmu_62_18_misc.glb | 1462180 | 1.39 MiB | d2a5ce13b90302de13fa8e9433d12dadda1ebb474bc5b87217690e599816cdca | .glb |
| cmu-batch2/out/cmu_62_19_misc.glb | 1524676 | 1.45 MiB | a729507211986ee38616f9ad2d93687c1b117aba8ade524d9dfbce7f0ca80f47 | .glb |
| cmu-batch2/out/cmu_62_20_misc.glb | 1722592 | 1.64 MiB | 6049302c0186871e18aa332bfbdb3ff29e033dc3ab69d57c761d5b1ec97816ad | .glb |
| cmu-batch2/out/cmu_62_21_misc.glb | 2217356 | 2.11 MiB | d6c1b7be7655c2c9f8b6f88fd17ab5958182c777c1f66d5bb50c534669c224a2 | .glb |
| cmu-batch2/out/cmu_62_22_misc.glb | 1782472 | 1.70 MiB | 54023b746a4ebbd2e699d9c831ad0b4a0bd6c3ac340dc1429e1f598cc732b8e8 | .glb |
| cmu-batch2/out/cmu_62_23_misc.glb | 1717384 | 1.64 MiB | 3929b096a662ee62609b9138844fa1f019f88654b273667d03bc565d7efd5c1d | .glb |
| cmu-batch2/out/cmu_62_24_misc.glb | 2170484 | 2.07 MiB | 0603dbaeb26468041e4a54bac3350d3045dc35334ace55af73dfac458ed05275 | .glb |
| cmu-batch2/out/cmu_62_25_misc.glb | 1956956 | 1.87 MiB | f9e3d67584e10e8f7c336d66c33bfab46d38d187ce49be2bf390eb3f0b74a2c3 | .glb |
| cmu-batch2/out/cmu_63_01_sport.glb | 1386680 | 1.32 MiB | bcad06f568e4199accb747ee97cad7f53b513d6b35c0864434c8a84f9ee2d8d8 | .glb |
| cmu-batch2/out/cmu_63_02_misc.glb | 1415308 | 1.35 MiB | 3e4552cbd586906e7c5ac1eac55090cdd05fb45b09f571aad86106d09f835a03 | .glb |
| cmu-batch2/out/cmu_63_03_misc.glb | 1384060 | 1.32 MiB | 952827e175fced64d89aa8ffe1a6c2391624d1406154f26e3fd666f9c2915dc1 | .glb |
| cmu-batch2/out/cmu_63_04_misc.glb | 1363240 | 1.30 MiB | 98ae135871e649966378fe56e43a08578d59a8f58740ffe3daaa51e1c501c5fa | .glb |
| cmu-batch2/out/cmu_63_05_misc.glb | 1347424 | 1.29 MiB | 2137ab516c23a6746d70987d2af89a40ffe33b313d2f525a6672b68e2eadafb5 | .glb |
| cmu-batch2/out/cmu_63_06_misc.glb | 1438744 | 1.37 MiB | d2b4bba367fe9db8ba4d6a033926746de6e9dfbae6632a93bf6a5f46bfef25f9 | .glb |
| cmu-batch2/out/cmu_63_07_misc.glb | 1339612 | 1.28 MiB | 984188c8912888ef33c2b62be8ad2842f742bbeeb75f7c4eb2005b3b59c8f708 | .glb |
| cmu-batch2/out/cmu_63_08_misc.glb | 1331796 | 1.27 MiB | 7938bba243f7bd880ccc43789aa78fe39d3398647c885055d461d3d0620bdf00 | .glb |
| cmu-batch2/out/cmu_63_09_misc.glb | 1389284 | 1.32 MiB | 859efcdcbc01d979dece5fad11637d6b1158e50542af8878ff69a0b9acb4d031 | .glb |
| cmu-batch2/out/cmu_63_10_misc.glb | 1462180 | 1.39 MiB | e7791037814cd3e53012a428e088d229c51140ed229a15ffcbd88066a3380990 | .glb |
| cmu-batch2/out/cmu_63_11_misc.glb | 1480420 | 1.41 MiB | 26a9f2cb74b6b9f074ca33f810d439972f9e75bb11d3eba0a4b7da568f522bd1 | .glb |
| cmu-batch2/out/cmu_63_12_misc.glb | 1423120 | 1.36 MiB | 8f7f3058ce1e47ba49153906ebf3fea0220f49b9186effcdf89ac2e8508c9b82 | .glb |
| cmu-batch2/out/cmu_63_13_misc.glb | 1378868 | 1.31 MiB | 775d29dbccc4f86e707f6bb9f0118bf150d2cb88b325bf6ada45e91c6157d076 | .glb |
| cmu-batch2/out/cmu_63_14_misc.glb | 1459588 | 1.39 MiB | 8a073c045527d57541b5df868d67eece31438a52c3c33106ed608c610a1b8b7c | .glb |
| cmu-batch2/out/cmu_63_15_misc.glb | 1365844 | 1.30 MiB | b21119384094d6321c190e3b03c5f55ab3e9f4786f3b1fdfa8b0dd232287d5de | .glb |
| cmu-batch2/out/cmu_63_16_misc.glb | 1498648 | 1.43 MiB | 3f60b977f1168aa1863bfafa3c795fcae7e7b6aa4be9f851a107dd3e62f4866d | .glb |
| cmu-batch2/out/cmu_63_17_misc.glb | 1443964 | 1.38 MiB | c2add4112c698c38a88f6cf4d3f18232cfd356b0d4542e27a7fcdd1287d1b818 | .glb |
| cmu-batch2/out/cmu_63_18_misc.glb | 1404904 | 1.34 MiB | a372ea04f5af11138c9d4730c26465700e0207feda16833226d471833c256f4b | .glb |
| cmu-batch2/out/cmu_63_19_misc.glb | 1334400 | 1.27 MiB | f045a9fd4f159e3cc71a0d7263b3660aa71723c264c6d076a64340ac20b08c68 | .glb |
| cmu-batch2/out/cmu_63_20_misc.glb | 1477804 | 1.41 MiB | 4a9b8f2a592f64a7c56509d0ba94f520410d73ac0630aa7892bd477b0656525b | .glb |
| cmu-batch2/out/cmu_63_21_misc.glb | 1378868 | 1.31 MiB | 42017c02828eb11d01e16121d18bb27786874a84e652bee5db6c107550eb1676 | .glb |
| cmu-batch2/out/cmu_63_22_misc.glb | 1438744 | 1.37 MiB | e074373318ddb18579b15c946e4319e7b059e15aa18ffca8019d98f923e0a5ed | .glb |
| cmu-batch2/out/cmu_63_23_misc.glb | 1433548 | 1.37 MiB | ebb9a49b6111e7e2b39a379370f2de609858407d97ca6afce525bb6fbc7627ef | .glb |
| cmu-batch2/out/cmu_63_24_misc.glb | 1472608 | 1.40 MiB | ef021adf8a30fd1f2c4be6016794acea68378929cf1810a573a5dc4102e105ca | .glb |
| cmu-batch2/out/cmu_63_25_misc.glb | 1496044 | 1.43 MiB | 03b7dd8711d0dd1b47fac6a39644f5544fc75b8bd6c8e0a79213c60c65b5d488 | .glb |
| cmu-batch2/out/cmu_63_26_misc.glb | 1462180 | 1.39 MiB | d675d724dac7742c2aebde2cff06271bd39fbbb5a97112af013d349a0b042a4b | .glb |
| cmu-batch2/out/cmu_63_27_misc.glb | 1464796 | 1.40 MiB | 158c718802a97fb13847f43f199ba4da462bebed765e6c459ca3beb59431b599 | .glb |
| cmu-batch2/out/cmu_63_28_misc.glb | 1430932 | 1.36 MiB | 178d7f584e460291d1f3b9b630236321b2c997bfea7e818320ccb2f591803c91 | .glb |
| cmu-batch2/out/cmu_63_29_misc.glb | 1472608 | 1.40 MiB | 73d344df1d1477ee73d569f5111a5920957180b86a220f9f7eb84a03009216a3 | .glb |
| cmu-batch2/out/cmu_63_30_misc.glb | 1496044 | 1.43 MiB | 9f444e637bdc402d42b46c84afbbbed35142ebeacae9678f547516cce29c3f0f | .glb |
| cmu-batch2/out/cmu_64_01_sport.glb | 1386680 | 1.32 MiB | 866c57902d177cda733c10c0472a45fb671f5cce1db60933f5efcf2796dd235b | .glb |
| cmu-batch2/out/cmu_64_02_sport.glb | 1415308 | 1.35 MiB | 54f6a8834934fc21d2cf6979fe9b99149a3d69e1c6c8d666f6d267f1c3fff852 | .glb |
| cmu-batch2/out/cmu_64_03_sport.glb | 1384060 | 1.32 MiB | f0cf93ebd9741e46c5512a441b832cea7db3ee78a7e81398e21e444695e93521 | .glb |
| cmu-batch2/out/cmu_64_04_sport.glb | 1363240 | 1.30 MiB | 9adbf2f3deb203ab684ff1dbdede3297812ebb1116960ed62f999b34e6ffbcbb | .glb |
| cmu-batch2/out/cmu_64_05_sport.glb | 1347424 | 1.29 MiB | d53fc382b8baddcc3623bbce8abc6624091df82079a02021b3afb73b0062126c | .glb |
| cmu-batch2/out/cmu_64_06_sport.glb | 1438744 | 1.37 MiB | 6c3ca4f4412a43083ef08bd3364e3267649c68148dc534fe8b56e5db413038b9 | .glb |
| cmu-batch2/out/cmu_64_07_sport.glb | 1339612 | 1.28 MiB | 9cade9a0c030952937a8974ba94f343557345d843a94dff6fc4369861274e6a9 | .glb |
| cmu-batch2/out/cmu_64_08_sport.glb | 1331796 | 1.27 MiB | 5d88c4dcb847aa581e8e4ea5cf289c57b04354a7c00ce15b40bd431665d4bcfe | .glb |
| cmu-batch2/out/cmu_64_09_sport.glb | 1389284 | 1.32 MiB | ebfaedd35874d4edbd938805af2642b5b733955ad1797c05aa99094c2cb104c5 | .glb |
| cmu-batch2/out/cmu_64_10_sport.glb | 1462180 | 1.39 MiB | 9a23cd693e70ccadafe3d7072767e323feba713305732436ff1326d44a9d8598 | .glb |
| cmu-batch2/out/cmu_64_11_sport.glb | 1480420 | 1.41 MiB | c08752927392f1903f2559230ff67fd21896d19e17afbac40d5760db412e30d3 | .glb |
| cmu-batch2/out/cmu_64_12_sport.glb | 1423120 | 1.36 MiB | 386418286a1870535999fd112ff825f42e5dc2e568117d3e9cbe13e7ac4b9a96 | .glb |
| cmu-batch2/out/cmu_64_13_sport.glb | 1378868 | 1.31 MiB | 14db9d24062b6ff295c84f5b1687219c715dd86a2ea0834086e476e374c4a697 | .glb |
| cmu-batch2/out/cmu_64_14_sport.glb | 1459588 | 1.39 MiB | cc7af6c660bfc66c89090f520829dc70a5fa297c1f2184cd7cf3b9e2b5db50f1 | .glb |
| cmu-batch2/out/cmu_64_15_sport.glb | 1365844 | 1.30 MiB | 8e2f402ce7b44a7db384d6023227d33e88922b7892d3c2356a176c69dca50891 | .glb |
| cmu-batch2/out/cmu_64_16_sport.glb | 1498648 | 1.43 MiB | 2550c32777673a5f5e3d877c469d7146d30b607dc31b6bbaacae3d7ddd1bbd8f | .glb |
| cmu-batch2/out/cmu_64_17_sport.glb | 1443964 | 1.38 MiB | f15a86c4deeb0a16e7f96be88b13b935ed0c6fbc9e4a31b866936ff712712a75 | .glb |
| cmu-batch2/out/cmu_64_18_sport.glb | 1404904 | 1.34 MiB | 5ff4c23a05a67dc851b02c86e1db31d642ac1463f471e240b8191e0e365f35a7 | .glb |
| cmu-batch2/out/cmu_64_19_sport.glb | 1334400 | 1.27 MiB | c0d0e343f84e851b530b3feab8bba2c701a4add8dc243f745406eaf1bc099ad5 | .glb |
| cmu-batch2/out/cmu_64_20_sport.glb | 1477804 | 1.41 MiB | 531bac208cd4a91ee0a4c7be3a0c6aa6e496db4ea74aff814feb62559bc36b53 | .glb |
| cmu-batch2/out/cmu_64_21_sport.glb | 1378868 | 1.31 MiB | a48894f3b87e2032fa4b74faf395090b715a1cfc2a725798cd683b9c8e17dae9 | .glb |
| cmu-batch2/out/cmu_64_22_sport.glb | 1438744 | 1.37 MiB | 54a299c46efc4c35e1c5e343cf2eda503a7f6a7ba93a0235f2a64649a58496b6 | .glb |
| cmu-batch2/out/cmu_64_23_sport.glb | 1433548 | 1.37 MiB | 6ea952e5d335433e5aa0407a24d26865070819afe3b9e3b7688045704dcb2c7b | .glb |
| cmu-batch2/out/cmu_64_24_sport.glb | 1472608 | 1.40 MiB | b50ca72c30f5cec3e0a63bfeecbe8001700c6333e773d0e601640827a0c65c10 | .glb |
| cmu-batch2/out/cmu_64_25_sport.glb | 1496044 | 1.43 MiB | 237f6ff6c4a87e49258863e21c181ac46c9f79f239d627841fb0f3a2c73149eb | .glb |
| cmu-batch2/out/cmu_64_26_sport.glb | 1462180 | 1.39 MiB | 48a249c462bda11f6d4f45c2ea428ab10538130013a6bc09b62b7985e4942be9 | .glb |
| cmu-batch2/out/cmu_64_27_sport.glb | 1464796 | 1.40 MiB | 17baae74a0b3eb51b7c46896b694599c6764e327308ec181fa485f29a3cb4ea1 | .glb |
| cmu-batch2/out/cmu_64_28_sport.glb | 1430932 | 1.36 MiB | 3b2c25735c64c727b216808f0987a1a9de69ccd4eb48bb6c1db4bac0cc69f2ae | .glb |
| cmu-batch2/out/cmu_64_29_sport.glb | 1472608 | 1.40 MiB | 206ffa7018683d6554b6d30e8bea5e3186a7cb058f4200663afa1d424e742501 | .glb |
| cmu-batch2/out/cmu_64_30_sport.glb | 1496044 | 1.43 MiB | 3dedc15c5d14dc677911d2ee8168899b45891cfdad8941eecc18ac71b5933def | .glb |
| cmu-batch2/out/cmu_69_01_walk.glb | 1399684 | 1.33 MiB | ea53b7fb822cff0b8962439e11a44e0e904b0ce39a86b57a45e1bb25168f64a6 | .glb |
| cmu-batch2/out/cmu_69_02_walk.glb | 1318780 | 1.26 MiB | bc0dee3ecb100c779acfa33a258f7adbbd5b7fbfec89685367aaa5ac879b717a | .glb |
| cmu-batch2/out/cmu_69_03_walk.glb | 1376248 | 1.31 MiB | 6f7ba04b97efa451504642e451e99ffc1adccac281b46d44136af7cf638f912c | .glb |
| cmu-batch2/out/cmu_69_04_walk.glb | 1373656 | 1.31 MiB | 9400af5db49428ed61c919cc6de1f654d70bedb805e1e9780053be510e28bb50 | .glb |
| cmu-batch2/out/cmu_69_05_walk.glb | 1389284 | 1.32 MiB | 614ad8ca6bf8dddc7cfb77c03cfbc9f5dc4fd1d6a4bfa51e3957121a76b952e0 | .glb |
| cmu-batch2/out/cmu_69_06_walk.glb | 2329312 | 2.22 MiB | c599b485c347b7e454498d910a8ac256a7fee96369078af1d596e630a199cecb | .glb |
| cmu-batch2/out/cmu_69_07_walk.glb | 2337124 | 2.23 MiB | 31cb0c6e99a5287555eb30124773eb6f9e1456da6f30a26e4c79665672f495f2 | .glb |
| cmu-batch2/out/cmu_69_08_walk.glb | 2248604 | 2.14 MiB | 0abffe7e1336add57bac6bdfd04fe3d2d4b620eabe9b6536770a1860f8625e35 | .glb |
| cmu-batch2/out/cmu_69_09_walk.glb | 2305876 | 2.20 MiB | c16482c490d22a03d20c234fc9f12659beebde981b42baa3a183acd1c85e42f5 | .glb |
| cmu-batch2/out/cmu_69_10_walk.glb | 2342348 | 2.23 MiB | d8fed7881934c529dedd551db52deeb9ed877c29b66dd436be411ac6548079f3 | .glb |
| cmu-batch2/out/cmu_69_11_walk.glb | 2269436 | 2.16 MiB | 256830690b1185fec28e08dabcc6bb1331cfdf4a86eabc1ec03edd6903961f35 | .glb |
| cmu-batch2/out/cmu_69_12_walk.glb | 2238188 | 2.13 MiB | a649d286e427b838f5be3cdebdb6999cfe26bf63e9e8cf86d0ee409c923a3ba3 | .glb |
| cmu-batch2/out/cmu_69_13_walk.glb | 2331932 | 2.22 MiB | 3ca0ecc71ef414f64134b5bfade382da2488b5afe657a995594b7a81f79f05cc | .glb |
| cmu-batch2/out/cmu_69_14_walk.glb | 2259004 | 2.15 MiB | 67c6eecdb11a11a044a9993c4d94911f3c7c3f037d8108eb734f9e46fe164a24 | .glb |
| cmu-batch2/out/cmu_69_15_walk.glb | 2269436 | 2.16 MiB | e99099e6962add0164d1aa9538145a6f61c857f888e925000b013e6c5f4be246 | .glb |
| cmu-batch2/out/cmu_69_16_misc.glb | 1829344 | 1.74 MiB | 34a09d0d50085ce68f713f962d274f990482fe24d25a163310c88510d1f580eb | .glb |
| cmu-batch2/out/cmu_69_17_misc.glb | 1746032 | 1.67 MiB | 3845750a4cbe4eb63b70e0c138a5dbd69b41b60495e3603179b643af0dad0c95 | .glb |
| cmu-batch2/out/cmu_69_18_misc.glb | 1782472 | 1.70 MiB | d22ef954340065bf36e38845d0837136a6e983f2c73cb34b6516569b6202f8a1 | .glb |
| cmu-batch2/out/cmu_69_19_misc.glb | 1824152 | 1.74 MiB | fa8d9a7d094958c51c53f595a1498656168b44b1cd4bc6bdf517c26407422953 | .glb |
| cmu-batch2/out/cmu_69_20_walk.glb | 1451776 | 1.38 MiB | 5c32e511ab74374c6ea2beb409baf18365e7f418f3d0c1d8fa0ba40682efd501 | .glb |
| cmu-batch2/out/cmu_69_21_walk.glb | 1490836 | 1.42 MiB | b45d1e83cdc496c8d6d95f381b36cf20a0a723bffd3066fe3f759c86ddc452ca | .glb |
| cmu-batch2/out/cmu_69_22_walk.glb | 1417924 | 1.35 MiB | d138a09542bf99620ad1ec8c9fddf615a3eb8592e2ee1a35f972d0f9364a4a2d | .glb |
| cmu-batch2/out/cmu_69_23_walk.glb | 1459588 | 1.39 MiB | cd35bc4e0fe8715cfb6ff793eb88cdb00a8530f4b22d7afadcb9f9517c7f2b95 | .glb |
| cmu-batch2/out/cmu_69_24_walk.glb | 1373656 | 1.31 MiB | b586719365b8ccf9d224807d0ace8c6f94b435f8d8164a8a9db372d788c0c559 | .glb |
| cmu-batch2/out/cmu_69_25_walk.glb | 1397096 | 1.33 MiB | 5d2a8596c7a935c827adb60c0ed5e4900fbc8f4938f8ea7577b92ab8ac69c089 | .glb |
| cmu-batch2/out/cmu_69_26_walk.glb | 1373656 | 1.31 MiB | 87a1f8232a829adc4be61f6fce21af84a81b4da3672f5a85f2fa08a18867baf4 | .glb |
| cmu-batch2/out/cmu_69_27_walk.glb | 1371052 | 1.31 MiB | 40992ce01fdedfdde94a790e6dac1955fea7a1922781017767ac2f015fe046c9 | .glb |
| cmu-batch2/out/cmu_69_28_walk.glb | 1397096 | 1.33 MiB | 957f83f754726eace171915fbd3e882b53535e9017627e11835de65900c294f1 | .glb |
| cmu-batch2/out/cmu_69_29_walk.glb | 1350028 | 1.29 MiB | c8c283503f70f402c1cf3ef52168e017929a6f1ba147f678ef7da28b34cc18a1 | .glb |
| cmu-batch2/out/cmu_69_30_walk.glb | 1347424 | 1.29 MiB | 5b4e254572e0341d907dfd0192c9632e8b8734d4e252398618b959bc537eff1d | .glb |
| cmu-batch2/out/cmu_69_31_walk.glb | 1336992 | 1.28 MiB | ace6e05c300a64e383a06706a4355c0f28b2201c0276066acf24af882867f56d | .glb |
| cmu-batch2/out/cmu_69_32_walk.glb | 1347424 | 1.29 MiB | ddbd17cec90e3badfcbb2df71572123bdbec1e883b283a21c294971d3bc8d9c0 | .glb |
| cmu-batch2/out/cmu_69_33_walk.glb | 1355432 | 1.29 MiB | 0db216168dc331a89b79203dd1f46f4d3a9d0f6afae7a95de4ab3215b11ab4e0 | .glb |
| cmu-batch2/out/cmu_69_34_walk.glb | 2337124 | 2.23 MiB | 1d3a82534025e8c223db28a0e09018f1e779a0f74a07db9984dda9b586fdc380 | .glb |
| cmu-batch2/out/cmu_69_35_walk.glb | 2282440 | 2.18 MiB | e48fccbcd7cc2084e514025f48848e9e29e33ebe47fdfb7ffe936bd0db5ddfc0 | .glb |
| cmu-batch2/out/cmu_69_36_walk.glb | 2292872 | 2.19 MiB | db24b01a9aa5ef398ec10efbcbb1db716fe6c051f647bd06dc50f8ea1151b9e4 | .glb |
| cmu-batch2/out/cmu_69_37_walk.glb | 2225168 | 2.12 MiB | fcd5a7dbb5fc7fc5f6116a800e73ce58f32899aa2070e2bd2a18b8d6fd689aa1 | .glb |
| cmu-batch2/out/cmu_69_38_walk.glb | 2261624 | 2.16 MiB | 804c7fa79791f7ff9df72d8f852d0546472595f011699443ed1250c340849dbb | .glb |
| cmu-batch2/out/cmu_69_39_walk.glb | 2261624 | 2.16 MiB | cd2518ff9757e469756a6b8a45f92496d305939229ce78758c3544e895317511 | .glb |
| cmu-batch2/out/cmu_69_40_walk.glb | 2305876 | 2.20 MiB | 5576751735cb2329b41addc9895413774d65a31739f68869ec9962cbbc4b7f72 | .glb |
| cmu-batch2/out/cmu_69_41_walk.glb | 2318912 | 2.21 MiB | f19f8744b724c6c99b6a560d298696b3a31815705ea68028018b67b8494f3bd5 | .glb |
| cmu-batch2/out/cmu_69_42_walk.glb | 2305876 | 2.20 MiB | 221f881ff70593358d240b99e876d447e335ecf2546af2147b291d5824b5343f | .glb |
| cmu-batch2/out/cmu_69_43_walk.glb | 2272040 | 2.17 MiB | b2979ef4909da79731b2f34b1f96d6230b97bb2f0cb7b8a8b022e00ab286c185 | .glb |
| cmu-batch2/out/cmu_69_44_walk.glb | 2321500 | 2.21 MiB | 90669ed2cc1f715bc32c60723c54f81f6bcf9ff068c25a18c7b0e6e35ec7fbd0 | .glb |
| cmu-batch2/out/cmu_69_45_walk.glb | 2334536 | 2.23 MiB | 9503ab3f553b0fe1c0276f4d7d9b4d9cffc4684e25394ec237c55e748e64277a | .glb |
| cmu-batch2/out/cmu_69_46_walk.glb | 2331932 | 2.22 MiB | 5ce9ceea3c8389286682f78318061317bebd88420b22d09ae820da7e37d26a9d | .glb |
| cmu-batch2/out/cmu_69_47_walk.glb | 2243380 | 2.14 MiB | 3c49c84549e13bdc81d8f3d0d09dc3610e55bb7ec7a6b809740e493596415e73 | .glb |
| cmu-batch2/out/cmu_69_48_walk.glb | 2285060 | 2.18 MiB | 8ba4220054a19abe8ac50561830a8598d2733cf17e13a500b5602f9017f8b5c7 | .glb |
| cmu-batch2/out/cmu_69_49_walk.glb | 2331932 | 2.22 MiB | a659a62005c16fd09f1dd60204b03095759822241a68de1d1a22e21bb61f0836 | .glb |
| cmu-batch2/out/cmu_69_50_walk.glb | 1438744 | 1.37 MiB | 482a03740d3d5b328defd0afda106f37c821d402111a20e40bbec70725cc29fa | .glb |
| cmu-batch2/out/cmu_69_51_walk.glb | 1503856 | 1.43 MiB | 9bb471e833e63ff98c9d01683db10d7f0fed2ace6d9e326eeb9a06c9c3c66ab6 | .glb |
| cmu-batch2/out/cmu_69_52_walk.glb | 1449172 | 1.38 MiB | 3ffef57062885d8ad489c5857208eb9d3a03b348c25836c69988229e77a40088 | .glb |
| cmu-batch2/out/cmu_69_53_walk.glb | 1391872 | 1.33 MiB | bb23682bd6ba69492e2c7b378a96e9ff9c598961417fa5ad4c013011d673abfb | .glb |
| cmu-batch2/out/cmu_69_54_walk.glb | 1420528 | 1.35 MiB | 92762606c2be69ef11306f07c31c64c38548846273c2b23aa6bff88500f443b4 | .glb |
| cmu-batch2/out/cmu_69_55_walk.glb | 1404904 | 1.34 MiB | d6b2cfb2476af8c49e3d5c04d2a09e2dec41dc4462b52cf7733b4f70c766e509 | .glb |
| cmu-batch2/out/cmu_69_56_walk.glb | 1597600 | 1.52 MiB | 0a222470942229f0713bae5f8965831b17b934d24f7528d633f7fbc6d3305390 | .glb |
| cmu-batch2/out/cmu_69_57_walk.glb | 1496044 | 1.43 MiB | e93acab13be53d3e47bc243a358f03fff04cf342b77872f955b069f168286430 | .glb |
| cmu-batch2/out/cmu_69_58_walk.glb | 1584580 | 1.51 MiB | abcbe67b9d1168ac1cb2cc3c21cbc65782a21890714324c4e2acb18232b3e11d | .glb |
| cmu-batch2/out/cmu_69_59_walk.glb | 1553332 | 1.48 MiB | 8a05ccc6c48875d4d04c364fc503b9a4cefa7811553d20c80be622af5360f328 | .glb |
| cmu-batch2/out/cmu_69_60_walk.glb | 1516864 | 1.45 MiB | c568a98b2cc6e080aa300d9a52d1c499b965ca9d97f49945c9df33cb9370243d | .glb |
| cmu-batch2/out/cmu_69_61_walk.glb | 1506460 | 1.44 MiB | d25ba73e20e98a2757bb2a5bb0252c27a306dfeabb4a76798d62e8cf9557ff23 | .glb |
| cmu-batch2/out/cmu_69_62_walk.glb | 1522084 | 1.45 MiB | 4f1e7df743eb65eef6ae5400efbead38964f2f6a7989caa29bbd08e6b5a969de | .glb |
| cmu-batch2/out/cmu_69_63_walk.glb | 1449172 | 1.38 MiB | 8c05198325f0dca9ebcb47fc17af7a2825a05d669b34459c38fd46da2c557862 | .glb |
| cmu-batch2/out/cmu_69_64_walk.glb | 1454368 | 1.39 MiB | 80ec4837cc73d32a024721a7c4e8a6d5cd1907b182e9485c0bf78e556e76b5a1 | .glb |
| cmu-batch2/out/cmu_69_65_walk.glb | 1527292 | 1.46 MiB | 51b1da4516c3777f6c2d357a9323ed480545f97b22963bfc0b5c2bc7c60f19e8 | .glb |
| cmu-batch2/out/cmu_69_66_walk.glb | 1475212 | 1.41 MiB | c82231e8843c2553fdaee1b4196f9859e5cfade6dc750106d590bbc01548dcfb | .glb |
| cmu-batch2/out/cmu_69_67_walk.glb | 1509052 | 1.44 MiB | 86cf8d746c3999daa6c677106c4e29330ce48758ed259958670f21b3650f97e1 | .glb |
| cmu-batch2/out/cmu_69_68_walk.glb | 1631452 | 1.56 MiB | 030ef534c4afd7a5ffc08c639817f64b7bef452eb06f182f99c67b1d99aedc7a | .glb |
| cmu-batch2/out/cmu_69_69_walk.glb | 1615828 | 1.54 MiB | 02e796f57c2fc5563b5e909167fab16b49ddc25ad78d90eff8061313f1e41255 | .glb |
| cmu-batch2/out/cmu_69_70_walk.glb | 1774660 | 1.69 MiB | 786482f554aabea5740e42d696911c182c13af686606eae2410e54c06782858d | .glb |
| cmu-batch2/out/cmu_69_71_walk.glb | 1954336 | 1.86 MiB | a7498d5b292f057960c282dae7b6cc7b20b6cd038418a022c08d4cb4168c8d63 | .glb |
| cmu-batch2/out/cmu_69_72_walk.glb | 1831964 | 1.75 MiB | d96fe918bdc38aec4fda44d44fe1699a23e1323b4d746fd5ee7fec271966f875 | .glb |
| cmu-batch2/out/cmu_69_73_walk.glb | 1805908 | 1.72 MiB | a29e413f9e3999b7d75f76b02c30892a9325d48107aebde1e4ad7a42fe0d8e1a | .glb |
| cmu-batch2/out/cmu_69_74_walk.glb | 1735600 | 1.66 MiB | 6f3e2490152dedfb649503300e884c6842c809c273ec87a39c6c658478b5a515 | .glb |
| cmu-batch2/out/cmu_69_75_walk.glb | 1811132 | 1.73 MiB | f305209656b30c02076fe4e79ca7ba7d4b350ee30cc6c111da66bd3a62db3f94 | .glb |
| cmu-batch2/out/cmu_70_01_misc.glb | 1561144 | 1.49 MiB | addafb31d7fb28cb4e9a5d8dc4bd83033c5d224704f99e2ebf91e1364710dee9 | .glb |
| cmu-batch2/out/cmu_70_02_misc.glb | 1589788 | 1.52 MiB | 88b49a8dd3d4c1aa3ecd4092f17a23be97811bc67797d7f7d0031cb29731b976 | .glb |
| cmu-batch2/out/cmu_70_03_misc.glb | 2300684 | 2.19 MiB | 1b99e7d3c7d1fba24de9e2bf3985808a538592c8c03aad7fcfef4067224dfe4e | .glb |
| cmu-batch2/out/cmu_70_04_misc.glb | 2180884 | 2.08 MiB | 54ce02d764efcc1c11dd29480f9c900cc406fd3593caeeec23c0ee732e9d3dba | .glb |
| cmu-batch2/out/cmu_70_05_misc.glb | 1683532 | 1.61 MiB | ea4d5d519579db49c9742ad99da75c0879ee8989809b8b0ca8c5b51a3ecf8c5a | .glb |
| cmu-batch2/out/cmu_70_06_misc.glb | 1639264 | 1.56 MiB | c7e5d42cccf9a6f361943a1bb381741f5d50ba38547d9b545eda82c147f34c26 | .glb |
| cmu-batch2/out/cmu_70_07_misc.glb | 2110576 | 2.01 MiB | 829ae6dc43eb31dd5f0e943a3d818432a35027dfcd88e08f703e89043764e312 | .glb |
| cmu-batch2/out/cmu_70_08_misc.glb | 1652284 | 1.58 MiB | 83a6abd1e68791b10a30aec796c95dba7d997b77f0fefdbf3335b139c73acf00 | .glb |
| cmu-batch2/out/cmu_70_09_misc.glb | 1641852 | 1.57 MiB | a3dcfc1741f438e9841023d448a9759822919f55cc3ebb5300b642e37d0ad877 | .glb |
| cmu-batch2/out/cmu_70_10_misc.glb | 1615828 | 1.54 MiB | e5077603ab25d7f0ebb1fbeafae089ba31991c22133a59b3ba4769bacdde155d | .glb |
| cmu-batch2/out/cmu_70_11_misc.glb | 1503856 | 1.43 MiB | dde82bb0fbe3f6d4b1b3a41dca445ff75d8525b7f23b7a83710099b5525bedd7 | .glb |
| cmu-batch2/out/cmu_70_12_misc.glb | 1613224 | 1.54 MiB | 49ff475730359382a91acf68b3fa3ea25e05ab688787350f038a372f047e38f3 | .glb |
| cmu-batch2/out/cmu_70_13_misc.glb | 1532488 | 1.46 MiB | c776c1dc68044235e2ceb78114c23285923e16e4b0d0c4139b9f71bdcdf03ed8 | .glb |
| cmu-batch2/out/cmu_73_01_misc.glb | 1561144 | 1.49 MiB | a08db3647abae6bd5909c46edd323fa41cebec250d14a1d46a46e4c0181535ee | .glb |
| cmu-batch2/out/cmu_73_02_misc.glb | 1589788 | 1.52 MiB | 3e31470ce17fdb0f3d2b325a89add5f02c282c0e6d538acde39ff3d3c0b3b98c | .glb |
| cmu-batch2/out/cmu_73_03_misc.glb | 2300684 | 2.19 MiB | f8a99e4a5324b4a002fc854dcf72cd92f2eb1022addbdb88826e863f55ffcf2d | .glb |
| cmu-batch2/out/cmu_73_04_misc.glb | 2180884 | 2.08 MiB | 04c9290628b05de9b9d7f20be76812c3da0691cac7d75e3afeaa06426bb22667 | .glb |
| cmu-batch2/out/cmu_73_05_misc.glb | 1683532 | 1.61 MiB | d9a373054b36026165e0bde79f2fdb04bc510bc9ac10968b1992efba804dfb0d | .glb |
| cmu-batch2/out/cmu_73_06_misc.glb | 1639264 | 1.56 MiB | 4721a4ef0335aff1e9c92516654088fbfe8a4fef7e5f2c7eb13fbc7435f2bd22 | .glb |
| cmu-batch2/out/cmu_73_07_misc.glb | 2110576 | 2.01 MiB | 19962c42b1f99e2161cea982b3dbfde3920a6a04e28768728fc7f959d1cefa25 | .glb |
| cmu-batch2/out/cmu_73_08_misc.glb | 1652284 | 1.58 MiB | 042104c828d5eca3cc3abaea39a7ec089d09c93b37e9c5252c14a82e888d4d59 | .glb |
| cmu-batch2/out/cmu_73_09_misc.glb | 1641852 | 1.57 MiB | cdee4bb42759d9ea8ed04d41ef67d37021779d237a8d0a6ea5a66d1dd4630ab5 | .glb |
| cmu-batch2/out/cmu_73_10_misc.glb | 1615828 | 1.54 MiB | 157b917d657330d0392c7f82b00c8b5b21942a346eb3706021804eda22a5acab | .glb |
| cmu-batch2/out/cmu_73_11_misc.glb | 1503856 | 1.43 MiB | ef79a221853ed1ab01bb2bb50f878e53d66d458c3d533c9adbaae8b6db4c566c | .glb |
| cmu-batch2/out/cmu_73_12_misc.glb | 1613224 | 1.54 MiB | 2cfa836d19da92132af8d03b033e809b6b681b81ec7abbae6cf6513085f0ef05 | .glb |
| cmu-batch2/out/cmu_73_13_misc.glb | 1532488 | 1.46 MiB | 15f6ba742d7d818bb23a79a802938c7e0855a820c0bc46e7c647c50ce06affbf | .glb |
| cmu-batch2/out/cmu_74_01_walk.glb | 1397096 | 1.33 MiB | e4e78c878009b64e726e9bb20e092d17e5ddd82b54373086e69656cdfe91d2d1 | .glb |
| cmu-batch2/out/cmu_74_02_walk.glb | 1266552 | 1.21 MiB | 0d2ba3eae11b1e704f05a2b2a6203ab85a2f559bff6e100ba6ca53491456c85f | .glb |
| cmu-batch2/out/cmu_74_03_kick.glb | 1352812 | 1.29 MiB | 62f2cc28b8edb4370854d3abeed2d3feee8ea826bfb19123ac839cf3a09acb33 | .glb |
| cmu-batch2/out/cmu_74_04_kick.glb | 1300420 | 1.24 MiB | 4204e9c77dec3a24efc18f038c03c529baa262e1f3e190c7fe309fe89a5e6063 | .glb |
| cmu-batch2/out/cmu_74_05_kick.glb | 1305612 | 1.25 MiB | 262b19f8fcc39746c44b72444bc4a86e518d99a8f2973faa21fa0d56916c2041 | .glb |
| cmu-batch2/out/cmu_74_06_kick.glb | 1305612 | 1.25 MiB | 8e1c61ea2f0ca93a7c707b763a324bac65d6b183cdd823c7c444f74157eb5b18 | .glb |
| cmu-batch2/out/cmu_74_07_misc.glb | 1297800 | 1.24 MiB | d8ae134e45bf8cedd116902c449120d9b62ce59d93012d7bacf839bceb8f52db | .glb |
| cmu-batch2/out/cmu_74_08_misc.glb | 1203992 | 1.15 MiB | bc4a39cac8b930f5f6f5fc64650bffa750890ae0e6bbb77a32faa09652807783 | .glb |
| cmu-batch2/out/cmu_74_09_kick.glb | 1224840 | 1.17 MiB | 22e72cad168e167b342cfef8dd5ea4d6ddaae997ec926e31ab5fb70514562f06 | .glb |
| cmu-batch2/out/cmu_74_10_misc.glb | 1313556 | 1.25 MiB | 0920e63ca2271f5b9ada3bc4678826863b9a9ab5684570e9787070bc3ee95a28 | .glb |
| cmu-batch2/out/cmu_74_11_misc.glb | 1321368 | 1.26 MiB | cde482bc2e93646a2b3bf74ca332ad5810bfcb98c6f0e724bcc7564930702078 | .glb |
| cmu-batch2/out/cmu_74_12_misc.glb | 1292608 | 1.23 MiB | 329a8220c7be67671f834aea2a2f71a49425eb41c060c8207055a2ad045c3067 | .glb |
| cmu-batch2/out/cmu_74_13_misc.glb | 2191316 | 2.09 MiB | 3bb5c498b8a763f7917eed68fed84b5c5d219e0ae3f5fda17c928a436b819696 | .glb |
| cmu-batch2/out/cmu_74_14_misc.glb | 1386680 | 1.32 MiB | 0cef64ab8144a2c8a0cc63f74461c659eaf5b3d93b17f3c82aa65ece498f88e5 | .glb |
| cmu-batch2/out/cmu_74_15_misc.glb | 1381472 | 1.32 MiB | 07f7ba1ba8e227ab170337c785c83ef05f45ebb1e37478994c3e928c6a9e729d | .glb |
| cmu-batch2/out/cmu_74_16_misc.glb | 1415308 | 1.35 MiB | 33a88115ad2ba175bdacc75d30abc1d1c173babb24868125a0dae8bba0b25037 | .glb |
| cmu-batch2/out/cmu_74_17_misc.glb | 1433548 | 1.37 MiB | 67901f18014aaada29aae5954698b2f50c9731dcc6eb158c91dde23cd4ec5f7f | .glb |
| cmu-batch2/out/cmu_74_18_misc.glb | 1415308 | 1.35 MiB | 06bd4125cc487f0effa7021569f5dc74d723d084906d60cfaa6420c90a8e9f68 | .glb |
| cmu-batch2/out/cmu_74_19_misc.glb | 1412716 | 1.35 MiB | 95b40b0286c37115cc5c816fceb9574bd0569fcbdf509569449023c42b3e2790 | .glb |
| cmu-batch2/out/cmu_74_20_walk.glb | 1469992 | 1.40 MiB | 0481df1e4cb98f91c6201b00d40fddec00cdbf793293da13590ff28ec576b975 | .glb |
| cmu-batch2/out/cmu_75_01_jump.glb | 1342216 | 1.28 MiB | 2e287de4be568f2f5241c2a9600f533caf45808c617292138588fc721e543266 | .glb |
| cmu-batch2/out/cmu_75_02_jump.glb | 1250864 | 1.19 MiB | 605a2cae0911adadfaa8aa252bf30a80dbcbc6303ab521ee44da646b17bcff00 | .glb |
| cmu-batch2/out/cmu_75_03_jump.glb | 1230048 | 1.17 MiB | 83dd0981f27681da9812d4a691d573085cec28e9de1698065f5abd51940a8048 | .glb |
| cmu-batch2/out/cmu_75_04_run.glb | 1284796 | 1.23 MiB | f89ac369e18791416b9cddb46dd0f4df53cfe55c7af5b188b6e0058ce88cb72e | .glb |
| cmu-batch2/out/cmu_75_05_run.glb | 1289988 | 1.23 MiB | de13cf9c01e9afd491627cc0a4b95190a709268cb8fe30e95df02927834e7072 | .glb |
| cmu-batch2/out/cmu_75_06_jump.glb | 1568956 | 1.50 MiB | 8efe9a28657be1fd11cf7e8835d2a9c21429a83a687bbc5aeac81e6869dadb6b | .glb |
| cmu-batch2/out/cmu_75_07_jump.glb | 1824152 | 1.74 MiB | 5dbcbf5d6c9df54beeb495e3b8b23944eb7a8da0b48d44cad9a38f91037a2cc2 | .glb |
| cmu-batch2/out/cmu_75_08_jump.glb | 1821532 | 1.74 MiB | 79928df92538c7bb6f1b525e1783bc7f2a5306ce9bb817bf2662d0c9a931f9a5 | .glb |
| cmu-batch2/out/cmu_75_09_jump.glb | 1336992 | 1.28 MiB | 5217be82ff58dd6e162a981d89ff5f1d49c6e4e0ea7d50c84a7a6d43f18fa959 | .glb |
| cmu-batch2/out/cmu_75_10_jump.glb | 1274364 | 1.22 MiB | 5e65e8e8b83c44b40cd4ad34427f60d9cd402750a2fd4907cf6952bf16be81cb | .glb |
| cmu-batch2/out/cmu_75_11_jump.glb | 1209216 | 1.15 MiB | 6519b0316051eda2442355e8616da5c2ed84429a954379ac51528a14450eb2dd | .glb |
| cmu-batch2/out/cmu_75_12_jump.glb | 1397096 | 1.33 MiB | 5ad3454741183bbe80652ac492cff1fd8f628652e2d6aeb453ded508f389bfe3 | .glb |
| cmu-batch2/out/cmu_75_13_jump.glb | 1336992 | 1.28 MiB | 718cb0099d424dd4ef46889570e1be7237ba346bc474afacf2200a0b4a90b220 | .glb |
| cmu-batch2/out/cmu_75_14_jump.glb | 1386680 | 1.32 MiB | 68274789793e9dc1178f551e1727614d908622ee2eaa348162818854b395b763 | .glb |
| cmu-batch2/out/cmu_75_15_jump.glb | 2230376 | 2.13 MiB | bbe0d9b741b6586c5b04ec1b333d79645fac1b28935c088ffcdd87da0b875f38 | .glb |
| cmu-batch2/out/cmu_75_16_kick.glb | 1318780 | 1.26 MiB | a352f05d095153893049c4133feea639b1c448ae6dc67ce7eb2971ffa0d37e0e | .glb |
| cmu-batch2/out/cmu_75_17_misc.glb | 1305612 | 1.25 MiB | 07b00ca4f1d1243efcb6d2e87c13321e2e57bec35b7b387230269c5afd7b97ee | .glb |
| cmu-batch2/out/cmu_75_18_misc.glb | 1292608 | 1.23 MiB | df93757045ee0af0c5efb606b4640f9235b8299192962a1f38e4a8df00076f6d | .glb |
| cmu-batch2/out/cmu_75_19_misc.glb | 1594984 | 1.52 MiB | 2c07edb8143c5dea146b97fb21dd39de4d6ee09e0902b069d3db917dfe00edf1 | .glb |
| cmu-batch2/out/cmu_75_20_misc.glb | 1417924 | 1.35 MiB | 53c040b5033987575da968ec74aa5831db1fc585b209f5cc5494ce4ab5ca7953 | .glb |
| cmu-batch2/out/cmu_76_01_punch.glb | 1701760 | 1.62 MiB | 3d780f5c7b432966300a5767c5ffadb4cd03653a437f68692ef720a0703e9306 | .glb |
| cmu-batch2/out/cmu_76_02_walk.glb | 1852780 | 1.77 MiB | d5f5ee0e13b057b0740191504f32ac7af7d0066432689a49119d230ef90a798f | .glb |
| cmu-batch2/out/cmu_76_03_misc.glb | 1800716 | 1.72 MiB | dddfcaa6b2d73b8239e922dd828e1dbe9c35c68ede28561f7661fb9ff54a7579 | .glb |
| cmu-batch2/out/cmu_76_04_sport.glb | 1365844 | 1.30 MiB | 869511843d1e3122974c80eee72a00ca4fb87312f4726baf673f6f86bc4e238e | .glb |
| cmu-batch2/out/cmu_76_05_misc.glb | 1660096 | 1.58 MiB | be56a49c2201db43bd5f9de9cfaee6bf3d82522bb19037ccca62843d706addbc | .glb |
| cmu-batch2/out/cmu_76_06_misc.glb | 1535104 | 1.46 MiB | a92590bb293fa24e2a9674f0777f674a04767f3c5742d6a1b92f1f3e05baa5a5 | .glb |
| cmu-batch2/out/cmu_76_07_dance.glb | 1107268 | 1.06 MiB | 5780af17fd980019c0211097243b97485066e1dc94b2ba4444e8a1cd55d9b018 | .glb |
| cmu-batch2/out/cmu_76_08_misc.glb | 2074136 | 1.98 MiB | e21c6800755cd3530561dd98d035dce434cfc7641d96622d43327446c1b45ff9 | .glb |
| cmu-batch2/out/cmu_76_09_walk.glb | 2128820 | 2.03 MiB | 1ab4aa377d08c05adcde79e291214a367790280d52fd4a820208fc3a21782b96 | .glb |
| cmu-batch2/out/cmu_76_10_misc.glb | 1982996 | 1.89 MiB | 641cff86029dd540d75797e9c85d6f61bdbe0ad288c46e6acfc978dc3d4f2958 | .glb |
| cmu-batch2/out/cmu_76_11_misc.glb | 1428340 | 1.36 MiB | 07ac96116009bd77e5c9390dc2617830768d819ac41b04865ff35d5e36858f4d | .glb |
| cmu-batch2/out/cmu_77_01_misc.glb | 1805908 | 1.72 MiB | 699531116ce482420e740844c259c7fa6d14a5b22c90e4193cd33fd6c6c55f59 | .glb |
| cmu-batch2/out/cmu_77_02_misc.glb | 1704352 | 1.63 MiB | 9265daa4bd5b8bb4affe5381d23f498a9eaabadd8e92b755c12678ca8e8b6895 | .glb |
| cmu-batch2/out/cmu_77_03_misc.glb | 1735600 | 1.66 MiB | c2c60ccd99b5091111c481b060a12fe51421a76c9eca35e13c3abaafc6082810 | .glb |
| cmu-batch2/out/cmu_77_04_misc.glb | 1670512 | 1.59 MiB | b5566ee47323b7d3e86b5ce1ba0ae19c3edbd329082d6a2b2b09a3512b06ad4a | .glb |
| cmu-batch2/out/cmu_77_05_misc.glb | 1428340 | 1.36 MiB | 7f4656dc322547608bcfd1dd7563343e0686d95608b0052e92a0bca07f4f69ca | .glb |
| cmu-batch2/out/cmu_77_06_misc.glb | 1975184 | 1.88 MiB | 4a6c31b0631b998474a50b2b78cbdd173e234621121a141108a90b6f8c0a3462 | .glb |
| cmu-batch2/out/cmu_77_07_misc.glb | 1423120 | 1.36 MiB | f27278d797f234864ca4be06699eef04aed8f4f62b64c6dcbcbfcd4a3016503a | .glb |
| cmu-batch2/out/cmu_77_08_misc.glb | 1751224 | 1.67 MiB | 05d1360d5ac4939c4b3f62f2a7e10ff542e27e52b4a09582273d1267dcc43aa0 | .glb |
| cmu-batch2/out/cmu_77_09_misc.glb | 1738216 | 1.66 MiB | fbfec0c0d0387acccbd56afd60b06e7719ea358449708a11a6eb0d11519a6002 | .glb |
| cmu-batch2/out/cmu_77_10_run.glb | 1545520 | 1.47 MiB | bc4b7452ad65882c0b15b0427ece7fc5d16db11a823f6270b35ebb0d2d0e78eb | .glb |
| cmu-batch2/out/cmu_77_11_run.glb | 1303024 | 1.24 MiB | 983c6594cfa340659f34c7f238a9d901731f539d386a950e8111b0d1ca12680b | .glb |
| cmu-batch2/out/cmu_77_12_run.glb | 1733008 | 1.65 MiB | 20257a9c018731f0ff40afd0c3448b22d00a6afd81f9612c1da6e99fde6b3f81 | .glb |
| cmu-batch2/out/cmu_77_13_run.glb | 1998620 | 1.91 MiB | c19c5ee68072a02c1a37d42367197a1430491726e2edf8388cce85ae7e8ed72e | .glb |
| cmu-batch2/out/cmu_77_14_misc.glb | 1740820 | 1.66 MiB | c724cc01e0d757d83882c05ed73121a04941eb3614faba78704b27d8aa24aefb | .glb |
| cmu-batch2/out/cmu_77_15_misc.glb | 1798096 | 1.71 MiB | e736b500a6961a99501aecf08f97db173c9cd66175e4f5a01eb59b93be90fcb6 | .glb |
| cmu-batch2/out/cmu_77_16_misc.glb | 1519480 | 1.45 MiB | 84ed060ed3e487302beb58e24db84822af60b5d834b2b092cf3a5c8fe483c688 | .glb |
| cmu-batch2/out/cmu_77_17_misc.glb | 1563732 | 1.49 MiB | af42d69d9b26b84729aeddf0585063bfabe63bad59957e84160ea8dbdace2aae | .glb |
| cmu-batch2/out/cmu_77_18_misc.glb | 1652284 | 1.58 MiB | e046554f452efc341fa1628b749f30fac6d13a191ca040c299fab077867de809 | .glb |
| cmu-batch2/out/cmu_77_19_misc.glb | 1746032 | 1.67 MiB | 3cbef83293897aadb6a549b002d64d42be3f74715089aa7e667b66c1c492d1c3 | .glb |
| cmu-batch2/out/cmu_77_20_misc.glb | 2118388 | 2.02 MiB | 8c3a315adb104dce0387dc0c23751dc02a7f9284e9d727650807f0278157a0ba | .glb |
| cmu-batch2/out/cmu_77_21_misc.glb | 1949144 | 1.86 MiB | 116410a0403b3fec88911989a4db5cae4d8199d70b25b204e4437b4ab10568b6 | .glb |
| cmu-batch2/out/cmu_77_22_misc.glb | 2022056 | 1.93 MiB | c9b7bed6aacd4b6f56f13fd8b93139be3c7fb63902378843e7a2766cb5a5b42c | .glb |
| cmu-batch2/out/cmu_77_23_misc.glb | 2131424 | 2.03 MiB | fb379d26c22f17dc3c60df1438a012a7115094e83c1336ca8c0272e0f28cf87a | .glb |
| cmu-batch2/out/cmu_77_24_misc.glb | 1561144 | 1.49 MiB | 825e9036693837e2230d639f1f36e4cde5bbf4c6e2a2f090106cf5f195d3feff | .glb |
| cmu-batch2/out/cmu_77_25_walk.glb | 1527292 | 1.46 MiB | 6ae39eb69837276789c25e988bd8c4610666706d2e1dbf26dfb2dcab111840ba | .glb |
| cmu-batch2/out/cmu_77_26_walk.glb | 1519480 | 1.45 MiB | db23898693189e44c5dedd4dc0ac998a7926333c7fd588e71fb4608120ea0239 | .glb |
| cmu-batch2/out/cmu_77_27_walk.glb | 1568956 | 1.50 MiB | 18b8d00751387c93eb37883f9e35a6577b06379d9b3c22b89cde1e474bca25fd | .glb |
| cmu-batch2/out/cmu_77_28_walk.glb | 2201732 | 2.10 MiB | e6c048f50aee38a1c6b9118ab68c7b01719026d236da24f0ccf91a0d5f11cf0d | .glb |
| cmu-batch2/out/cmu_77_29_walk.glb | 2191316 | 2.09 MiB | 494879c09ef440a9c7ae2d3152457296176707c2810523278ca853699804a65b | .glb |
| cmu-batch2/out/cmu_77_30_walk.glb | 1915276 | 1.83 MiB | c0f5f21528dd7b8abd87f83a6f46ee7fafa020b0974be931d77a2c83461caa07 | .glb |
| cmu-batch2/out/cmu_77_31_walk.glb | 2191316 | 2.09 MiB | e2362cfc8bd16fee0e1962e984b0811566d9a7e09cce77877ba4791622ff57c7 | .glb |
| cmu-batch2/out/cmu_77_32_walk.glb | 2329312 | 2.22 MiB | d28505909fce01beaaf446eff427a26143e0187e309d38ca4dc68d0d96ed1b46 | .glb |
| cmu-batch2/out/cmu_77_33_misc.glb | 2209544 | 2.11 MiB | 00b24d102fd07eb4d669befb734ef053073296664601dc86a6bce98b9319832e | .glb |
| cmu-batch2/out/cmu_77_34_misc.glb | 1826756 | 1.74 MiB | 8df05cbf46b1bdfe5e43ac97fb95c11072aaa43051ddc54b290b52f22a0d689c | .glb |
| cmu-batch2/out/cmu_78_01_misc.glb | 1203992 | 1.15 MiB | ad823f7e9062526212618dfa12c3397c1ae64ffe5f573d0362e876458e990c3f | .glb |
| cmu-batch2/out/cmu_78_02_misc.glb | 1274364 | 1.22 MiB | 864ab7480e15d888dafe51d8a51a4dcb70acb006aa2e7b61c045171b304bef3e | .glb |
| cmu-batch2/out/cmu_78_03_misc.glb | 1209216 | 1.15 MiB | 63d2df2524a6d46585054c252072b8154424599c2dd4151d716f1d4769c654bd | .glb |
| cmu-batch2/out/cmu_78_04_misc.glb | 1193592 | 1.14 MiB | abb658da710169fb4e2f892ea605043ba4fdf51b14c7ac062d5f596119312b7d | .glb |
| cmu-batch2/out/cmu_78_05_misc.glb | 1203992 | 1.15 MiB | e04e2030720896ca805919352badf69313ef080bd77e75a01e1b326d09502e8a | .glb |
| cmu-batch2/out/cmu_78_06_misc.glb | 1164932 | 1.11 MiB | ed5893557fc2008734ad8423e797e4de8109c63aa7e3c807c06f14fcaf254c88 | .glb |
| cmu-batch2/out/cmu_78_07_misc.glb | 1185780 | 1.13 MiB | 8760408f3809ffb4504bf72f832b1fa861efe28aca5bf430accfc25198697bb7 | .glb |
| cmu-batch2/out/cmu_78_08_misc.glb | 1167552 | 1.11 MiB | f9b1c5cb9103b4b8a90fad5e175a82780afc24afa94811b7c85d2efe6719b6ed | .glb |
| cmu-batch2/out/cmu_78_09_misc.glb | 1193592 | 1.14 MiB | df559a2f9155687759d1976cc512ec4fa70ab9712ae855c8c00b6325eea418f3 | .glb |
| cmu-batch2/out/cmu_78_10_misc.glb | 1185780 | 1.13 MiB | 2742b49f99deed98a27faf6ab2d97cff3e2c99759ab65ff00dd7b95a411db131 | .glb |
| cmu-batch2/out/cmu_78_11_misc.glb | 1125872 | 1.07 MiB | c0f47563438bcf6628cafdb3a7daa1342e0cb3777b1a6b069c31c3c7541a38b5 | .glb |
| cmu-batch2/out/cmu_78_12_misc.glb | 1157120 | 1.10 MiB | ad41deaed738561996f93bfe79a373f6c457d10a93b939c427b5a6bcbfc347c2 | .glb |
| cmu-batch2/out/cmu_78_13_sport.glb | 1209216 | 1.15 MiB | 32e29f8eabf4e3dc9f239a8b3b79d6d743fc8656e4faa8d5ac5142104e8233f1 | .glb |
| cmu-batch2/out/cmu_78_14_sport.glb | 1206612 | 1.15 MiB | 96fdc840e08e3fe9a0fc408885de90cebc7fe8a9cde4df7b37be64761454020c | .glb |
| cmu-batch2/out/cmu_78_15_sport.glb | 1193592 | 1.14 MiB | 0cb89abf73cea9a476813e3124fef41b816388f8e9e651366b17558e417dc958 | .glb |
| cmu-batch2/out/cmu_78_16_sport.glb | 1222236 | 1.17 MiB | a4957604ecca40908c036a1896c862f6ad8fe683f4d8eb7a3c1c65dc4103aca5 | .glb |
| cmu-batch2/out/cmu_78_17_sport.glb | 1211804 | 1.16 MiB | 028033091767a1bc0b2723f89b097ddb9ab4bc40a3dae1e20ad763db66d67b29 | .glb |
| cmu-batch2/out/cmu_78_18_walk.glb | 1232652 | 1.18 MiB | 7c8fd7985e9634299ac172485f74d5c80295f942728574fb1e7ad05fba97cd2d | .glb |
| cmu-batch2/out/cmu_78_19_walk.glb | 1209216 | 1.15 MiB | ed1fd8a490e39d9cffa7be82ebd7a556e6e9e4b14a1d5fbf2a07bc3c5fb4a60b | .glb |
| cmu-batch2/out/cmu_78_20_misc.glb | 1245672 | 1.19 MiB | b5553d587f297d0f60c736a02f9e1202f550d6a5a1524e28c40bc987b34e9528 | .glb |
| cmu-batch2/out/cmu_78_21_misc.glb | 1243052 | 1.19 MiB | 8ae16f0792b46b46c36bc3b42b92cbab85e579d5baf0238739eab625e5db1516 | .glb |
| cmu-batch2/out/cmu_78_22_misc.glb | 1490836 | 1.42 MiB | 1fb9ef6139ec18fbbb2ad0d4f16652e64cf38834311619797a005fa697f2e7a3 | .glb |
| cmu-batch2/out/cmu_78_23_misc.glb | 1433548 | 1.37 MiB | 1f5a3bda7cacfac5a05059f49ab9c56d0bdf335831cd1e9177a4bcb0e6a5b1e0 | .glb |
| cmu-batch2/out/cmu_78_24_sport.glb | 1256152 | 1.20 MiB | bcc0b8560feb32531ff6ba1d0e55b7483afea42fe4d2178fd43141231cdde611 | .glb |
| cmu-batch2/out/cmu_78_25_sport.glb | 1326588 | 1.27 MiB | 3aaa3a3c8112a2111ec2d6b1011bd60d1e3d56a6c3c939bbc9a1f22cda5f2f92 | .glb |
| cmu-batch2/out/cmu_78_26_sport.glb | 1308232 | 1.25 MiB | 166cd8f6c1ae93bdc1c235566d59d692d324f75738d1e419ab5d15be8a91f111 | .glb |
| cmu-batch2/out/cmu_78_27_sport.glb | 1287400 | 1.23 MiB | e0e2dd059c26dc1f062f34d6ed4bcaefd97af56777af9e1448e6ec8bbee143d0 | .glb |
| cmu-batch2/out/cmu_78_28_sport.glb | 1386680 | 1.32 MiB | d8b7e152253c1231dabb614b775bd296a14f4fa4d0903ab55a4a4729668e5788 | .glb |
| cmu-batch2/out/cmu_78_29_sport.glb | 1206612 | 1.15 MiB | b284609df10749fc053475dacfea391ad0956228f29814ce57de320dcf180c3f | .glb |
| cmu-batch2/out/cmu_78_30_sport.glb | 1553332 | 1.48 MiB | 8a117f6daea17fd4a04c84d277802d7cc50d75fd3829da54602be53cb4581c00 | .glb |
| cmu-batch2/out/cmu_78_31_sport.glb | 1615828 | 1.54 MiB | be1af4797f64d49fc6e2df5d6d9408eaff87e15cc1547be4c62d38a0f28b67ae | .glb |
| cmu-batch2/out/cmu_78_32_misc.glb | 1235240 | 1.18 MiB | e8f738c653bff83288a5063760e4fe2c6f2726c0cd7c2f3350553df32927b838 | .glb |
| cmu-batch2/out/cmu_78_33_misc.glb | 1243052 | 1.19 MiB | e4502997d536711b106d8513aaea0970ff516a6e5f1c86f3f77edfc31472c882 | .glb |
| cmu-batch2/out/cmu_78_34_misc.glb | 1292608 | 1.23 MiB | 500d4d68d35b9eb884546fd0d783b553a34fe9992f144f191ab65295caead898 | .glb |
| cmu-batch2/out/cmu_78_35_misc.glb | 1237860 | 1.18 MiB | c7b3906c00ce5d788ae1d5dd0ec77a57d4e90c05b3d58fc53cd63061045d10a5 | .glb |
| cmu-batch2/out/cmu_79_01_jump.glb | 1477804 | 1.41 MiB | 1070d6c4a40b8bd5bb3b565d6b84f6dd40e1c9c45d7396bdf5e0c65f3504c881 | .glb |
| cmu-batch2/out/cmu_79_02_sport.glb | 1600204 | 1.53 MiB | 7a6b1af30235350822b89db97f1a31b4756a18933f37f122d8c679d15bd78758 | .glb |
| cmu-batch2/out/cmu_79_03_sport.glb | 1644472 | 1.57 MiB | b743eff0fa9c4d1847e08650e22ec560ff52ac62ddb6f3cd727942f8520daf95 | .glb |
| cmu-batch2/out/cmu_79_04_misc.glb | 1686136 | 1.61 MiB | 69d4c50198d67da7ed81699cfa6f921d13d4f8e030c08eaad2dec9223a462c81 | .glb |
| cmu-batch2/out/cmu_79_05_misc.glb | 1733008 | 1.65 MiB | 3cb10979c14c067f2cc7e76794eab345a0ff9e7fca35921db0e6ec1c9d4b82c8 | .glb |
| cmu-batch2/out/cmu_79_06_misc.glb | 1480420 | 1.41 MiB | 5b531fd50e19b4407ce6fb288965d2f49da80d4d2f12b53af3c305c8eeffb2ad | .glb |
| cmu-batch2/out/cmu_79_07_misc.glb | 1308232 | 1.25 MiB | 9ad5b32cbc82ac761c13225ff65ec3dd67c8c2e150ccf98b983aa32bed4e8053 | .glb |
| cmu-batch2/out/cmu_79_09_misc.glb | 1641852 | 1.57 MiB | b7f9925167b290f29421920d8b9a450745f3a28e59acedcc0bd5edf1ccbfa952 | .glb |
| cmu-batch2/out/cmu_79_10_jump.glb | 1553332 | 1.48 MiB | d3761971d2d734b52e82d6e708d8167ea869c2b639c60904bedad2e235dd33cc | .glb |
| cmu-batch2/out/cmu_79_11_misc.glb | 1180556 | 1.13 MiB | ecaf050dbaeef5eb0bbb95beb88e20e4568c4bda20ff920f925216d9cb8395bc | .glb |
| cmu-batch2/out/cmu_79_12_misc.glb | 1761656 | 1.68 MiB | c6a44afdad9bffac2e8e5bd0a85575deaeed3d3bcff7a3486121bbab5272cb6f | .glb |
| cmu-batch2/out/cmu_79_13_misc.glb | 1527292 | 1.46 MiB | e103f471681ece20d2c9c40bd57783cfe1e79a63882b04a41a5a9a3d23cdd0f4 | .glb |
| cmu-batch2/out/cmu_79_14_misc.glb | 1571548 | 1.50 MiB | ce5ae4192a0995ea5330026db1a4923f4f6488a3d0165f557971cffaca23c9f1 | .glb |
| cmu-batch2/out/cmu_79_15_misc.glb | 1665292 | 1.59 MiB | 46f5ef085abbc153a74d382b3ca92a31c19197badc9188eec9db81968f724bb1 | .glb |
| cmu-batch2/out/cmu_79_16_misc.glb | 1563732 | 1.49 MiB | 86bc36ea910e7e08dc345f895609008644f05aedb60cc42b4a2b69328d24d1d4 | .glb |
| cmu-batch2/out/cmu_79_17_misc.glb | 1618420 | 1.54 MiB | fd1d283db881af66ceafb48fed2ce4a7548cfff5af52071b13c38555ce48910b | .glb |
| cmu-batch2/out/cmu_79_18_misc.glb | 1618420 | 1.54 MiB | 0e55d726736ccc7be1e1ebba9f72659b81b3be91a93ef140a09c5bf77d715bf8 | .glb |
| cmu-batch2/out/cmu_79_19_misc.glb | 1545520 | 1.47 MiB | 76a7b917a811e6ce34b955ece3fca995fe9c403a06a2bbb38c20166cb80305df | .glb |
| cmu-batch2/out/cmu_79_20_misc.glb | 1581976 | 1.51 MiB | cbe3bc1a1d33cad6a8d910a350fae80b622928b1e0de130ed9fa3d1f9e224a6a | .glb |
| cmu-batch2/out/cmu_79_21_misc.glb | 1626232 | 1.55 MiB | 19404310dac66f8e2d74c4465cbc5ffb4a9c9dc5dab10b4c8440a55be95243ef | .glb |
| cmu-batch2/out/cmu_79_22_misc.glb | 1667908 | 1.59 MiB | d29e76845ffa0e6fd0d2930fadb2e7bce3124606ac063a23b419bd4a3ed410cf | .glb |
| cmu-batch2/out/cmu_79_23_misc.glb | 1571548 | 1.50 MiB | 0d408e21ab4c208e7427c459f97bfdc6a2a71f2bd630a30922915ff57d579139 | .glb |
| cmu-batch2/out/cmu_79_24_misc.glb | 1579360 | 1.51 MiB | 99d1fbb3452e1423febecda6f5f787cd40694d8a236b97f88f7668ea830d673b | .glb |
| cmu-batch2/out/cmu_79_25_misc.glb | 1488232 | 1.42 MiB | f802d247ac6ca531da1ed1217ce70dd45c61b98fb413ddf689baaabbdcfb40b3 | .glb |
| cmu-batch2/out/cmu_79_26_misc.glb | 1766848 | 1.68 MiB | 836990376363daf1bb8721c7a90549eb39469230c5f2f946f10157668bde88f8 | .glb |
| cmu-batch2/out/cmu_79_27_misc.glb | 1670512 | 1.59 MiB | 2c487604107b6b3dfd1b6c181c9014810e688d90ce165118e96754034812f719 | .glb |
| cmu-batch2/out/cmu_79_28_misc.glb | 1360624 | 1.30 MiB | 66671fa5aec6d5615ef705a93a9a8448eb642c295dd65c4d2cc055e52815d2e2 | .glb |
| cmu-batch2/out/cmu_79_29_misc.glb | 1537708 | 1.47 MiB | 7161a68efe6c435793c61fcd4683aef1eea4a6d030d73dbd2368f4af082580b7 | .glb |
| cmu-batch2/out/cmu_79_30_contact.glb | 1615828 | 1.54 MiB | 48d4bdd092cdb23e0d6e79362202b83e0c1fc22ff02eb00b0f03447e3d1c5d72 | .glb |
| cmu-batch2/out/cmu_79_31_misc.glb | 1472608 | 1.40 MiB | 86a46d4f70b30a4abd46ebd7f780326df8c521ed5650558d201e7117b507908d | .glb |
| cmu-batch2/out/cmu_79_32_misc.glb | 1722592 | 1.64 MiB | 8ab5ac1fe97f20886d83d584e2a16153de219c997bb7c7343c9ae373947d63c7 | .glb |
| cmu-batch2/out/cmu_79_33_misc.glb | 1472608 | 1.40 MiB | 4609976ab556fdf6535eff4877359690ffc60e2310f647e721dcd794c93c7695 | .glb |
| cmu-batch2/out/cmu_79_34_misc.glb | 1581976 | 1.51 MiB | 22a27ddd15ab0e1aa1c15112506ad5e6db98519ffc33941749e62a2a684b4294 | .glb |
| cmu-batch2/out/cmu_79_35_misc.glb | 1873628 | 1.79 MiB | 89fdaaacb604092a24a767aea0b55dc14f01f5308663e22e5d718c0931ac7a25 | .glb |
| cmu-batch2/out/cmu_79_36_misc.glb | 1433548 | 1.37 MiB | c8151356bfbad0dafc08808ce23284037500c11681a44ecdab79b082c1dbeba4 | .glb |
| cmu-batch2/out/cmu_79_37_misc.glb | 1488232 | 1.42 MiB | 744f17c3bd49f2e6b7f95540f386706f01ecb5d6f0ded4b637c21ef733b43d80 | .glb |
| cmu-batch2/out/cmu_79_38_misc.glb | 1446556 | 1.38 MiB | b0da6cc8b46d77a6f0f4eca860ffb1c6bf9006c76aa261a346da62130d1321f5 | .glb |
| cmu-batch2/out/cmu_79_39_misc.glb | 1621036 | 1.55 MiB | e06b90a4ce88756c1b06502a81f7448a313e101886a752e9fe689bf403e38f8f | .glb |
| cmu-batch2/out/cmu_79_40_misc.glb | 1660096 | 1.58 MiB | 6daf99411c48aaab0f28da6b81ad5c4531da438e978a1a6af1974e82b7b963b9 | .glb |
| cmu-batch2/out/cmu_79_41_misc.glb | 1816340 | 1.73 MiB | 8da47935e4bbfe8ba8482cb01933248636bcfbaf3108e8f38dd91fc1168fbbda | .glb |
| cmu-batch2/out/cmu_79_42_misc.glb | 1610608 | 1.54 MiB | 708a793ca3459d4b15ed543f75f042c27981947cbb53aaf5ae2a2fdeda38e110 | .glb |
| cmu-batch2/out/cmu_79_43_misc.glb | 1738216 | 1.66 MiB | 873dce8e5df293ff8f9da4c70550d503da3b3fb1d5db729bd045b33048a0ea3a | .glb |
| cmu-batch2/out/cmu_79_44_misc.glb | 1652284 | 1.58 MiB | df6a723274c654c18bb1fa5f2cd29739ce7eac558db990060ace5bce4d482740 | .glb |
| cmu-batch2/out/cmu_79_45_misc.glb | 1657480 | 1.58 MiB | b540ae7ec3817501b50ff25bfce023c89dfa02593fa60374ba3973df2e761acd | .glb |
| cmu-batch2/out/cmu_79_46_misc.glb | 1938712 | 1.85 MiB | fdb8c592b4de64ce5b31bd62d0e295ee8427bfc628af1397f112402193bf39f8 | .glb |
| cmu-batch2/out/cmu_79_47_misc.glb | 1899652 | 1.81 MiB | 65a525036743899b6bc3852bd455ef3c03cc1bcc363351f1e525037de1d01a3a | .glb |
| cmu-batch2/out/cmu_79_48_misc.glb | 1917896 | 1.83 MiB | 440009b55d076a9f8c71b3c3f340264b57f897c2a7e37dd31e546bcf84790dd0 | .glb |
| cmu-batch2/out/cmu_79_49_misc.glb | 1772072 | 1.69 MiB | e293e87e15d83b4d44f1693da0808dbee68908f0c9a03675efd598a5be976973 | .glb |
| cmu-batch2/out/cmu_79_50_misc.glb | 1574164 | 1.50 MiB | 1b982e24bd7d3454dac5350b53989733c20ade29355d8b75cf50e22f920dd5f8 | .glb |
| cmu-batch2/out/cmu_79_51_misc.glb | 1652284 | 1.58 MiB | 2b7f3e475b0351b248e7ea722ca186ac3f2d9cc0c0da29f3e630a48e70c3b86c | .glb |
| cmu-batch2/out/cmu_79_52_misc.glb | 1680916 | 1.60 MiB | e2ae630a2023714e628433a1b5d5407d43667805cc4b4c7d49911a009721b60f | .glb |
| cmu-batch2/out/cmu_79_53_misc.glb | 1581976 | 1.51 MiB | 9c417509d33ca13236023ca036da27c97c59f85dd84d34b25b59742f3c8409bc | .glb |
| cmu-batch2/out/cmu_79_54_misc.glb | 1855400 | 1.77 MiB | 3b852c049f0344e3646e4ee4006d4ff97cf00404470affeb35cfb0ceca043794 | .glb |
| cmu-batch2/out/cmu_79_55_misc.glb | 1511668 | 1.44 MiB | a0ec556e7b53b17800efc653702927b8a874a1c6e7ea4914bd50ae902f4bfbf4 | .glb |
| cmu-batch2/out/cmu_79_56_misc.glb | 1654888 | 1.58 MiB | d3385a0bda90c13b7c4728a71b110a0726eaeb855f0656b5c7b18822e9950fe9 | .glb |
| cmu-batch2/out/cmu_79_57_misc.glb | 1725196 | 1.65 MiB | 500cf66b55d534b8c70a27624599610aa78c937b6dcb324d6cbb48266ded0e37 | .glb |
| cmu-batch2/out/cmu_79_58_misc.glb | 1647076 | 1.57 MiB | a19e622b2ec54c840dbf27621ee46e14d63b1658d04c19798f0f324d6fb8e9a0 | .glb |
| cmu-batch2/out/cmu_79_59_misc.glb | 1649668 | 1.57 MiB | 80b56680b564129ceb65c3b61f210e20ee2ae85f38d9cc6ee70691e0b7b23a2f | .glb |
| cmu-batch2/out/cmu_79_60_misc.glb | 1615828 | 1.54 MiB | e22da0767901e7ce37300583107fa959b131e65d76de092c1e777d293c1321cc | .glb |
| cmu-batch2/out/cmu_79_61_misc.glb | 1805908 | 1.72 MiB | c826f52306793162df44f6ece375dad5f128216fb54db4158ffcd302dc4bf1f6 | .glb |
| cmu-batch2/out/cmu_79_62_misc.glb | 1644472 | 1.57 MiB | 720b1f1173670e69a58413ed21a810be777ad1591ae964e216aca0646e7b3dc5 | .glb |
| cmu-batch2/out/cmu_79_63_misc.glb | 1805908 | 1.72 MiB | f3df5210f640af8c6633f45f52d300187d0d7e033ced2068826afb4ea7de11ac | .glb |
| cmu-batch2/out/cmu_79_64_misc.glb | 1798096 | 1.71 MiB | ac253068b572d663d4bc1aa0999162f4c3390393ffae4601175b9516b9aeaf9b | .glb |
| cmu-batch2/out/cmu_79_65_misc.glb | 1519480 | 1.45 MiB | 5becf5a09f6124d5ad7386ecdec0af5cd0cabdba1b7d2f3e02cc00cb86b5582f | .glb |
| cmu-batch2/out/cmu_79_66_misc.glb | 1563732 | 1.49 MiB | ddd051d367dd9f9a91a6f2ddacb376c8ffc5f57c53d96110cd7b539394460322 | .glb |
| cmu-batch2/out/cmu_79_67_misc.glb | 1917896 | 1.83 MiB | e31833ce97c8b910eeec2f6c9b35fbc3fb2410b7d40d35a374b29fb1d36d7a3d | .glb |
| cmu-batch2/out/cmu_79_68_misc.glb | 1863212 | 1.78 MiB | dc373594ace6fa0a12dbcee361faff099fe6cd5e2ad1d7d485af83622a510bd5 | .glb |
| cmu-batch2/out/cmu_79_69_misc.glb | 1626232 | 1.55 MiB | cb041a9a3166cc80e17069244df217f5bab7d9ad1ba42a7d447afcfede99289a | .glb |
| cmu-batch2/out/cmu_79_70_misc.glb | 1592392 | 1.52 MiB | 9fe1552d2ab6b6acc13ab88ce4c47efb95bba6d374dc5d08aba0d38c6c7d54d4 | .glb |
| cmu-batch2/out/cmu_79_71_misc.glb | 1798096 | 1.71 MiB | 50df65ee66ce421977d83c71e29ff81351944369f4e3b93edae0938d57ed76df | .glb |
| cmu-batch2/out/cmu_79_72_misc.glb | 1714780 | 1.64 MiB | 44ee0a17bc40d5fc3947db53a0328e071a622b2de8559144d803e890aab7cad9 | .glb |
| cmu-batch2/out/cmu_79_73_misc.glb | 1673104 | 1.60 MiB | 233f31b91e7cc668b250c35c33904d87e8a6132e0aa0c0a7436c63800a1a2d39 | .glb |
| cmu-batch2/out/cmu_79_74_misc.glb | 1696540 | 1.62 MiB | 43a738873d7e1efe744bbe7b8c37475d05f62a15a7671c63a3629323e2929967 | .glb |
| cmu-batch2/out/cmu_79_75_misc.glb | 1936124 | 1.85 MiB | 42a02444ab69e85a6b8f13465fb559c1913693813b7ef11562e472c10f6374ee | .glb |
| cmu-batch2/out/cmu_79_76_misc.glb | 1912688 | 1.82 MiB | 076e788b36facde70862a062e2c8f068502e23014fa34ef25d181d2ac2612f64 | .glb |
| cmu-batch2/out/cmu_79_78_misc.glb | 1923088 | 1.83 MiB | 902e3a3dd927378d8c5103bec242d77cf92037749700f05ab16d288b3f3900a7 | .glb |
| cmu-batch2/out/cmu_79_79_misc.glb | 1641852 | 1.57 MiB | bff79d80976ffe4c6980071b2a1d962e195425e153721d2418f72b4f855c615b | .glb |
| cmu-batch2/out/cmu_79_80_misc.glb | 1738216 | 1.66 MiB | 545fee1c514231f7893ac7cc18a7be5c05e1045bb7b764797d8ba732ee72bd34 | .glb |
| cmu-batch2/out/cmu_79_81_misc.glb | 1706968 | 1.63 MiB | 38b82f329aa7e00158ee4293415bbda12765b0b0720dbdb1e6165b4d3a4d2132 | .glb |
| cmu-batch2/out/cmu_79_82_misc.glb | 1594984 | 1.52 MiB | c8d13cc6833feb652e6648a886a7ac58503071ea199e059ba8f1f04fdf4ee8ff | .glb |
| cmu-batch2/out/cmu_79_83_misc.glb | 1876216 | 1.79 MiB | 4056898f340a29d3695672f71ea5898753e7b02bb19d05e84b5a4804290766fc | .glb |
| cmu-batch2/out/cmu_79_84_misc.glb | 1665292 | 1.59 MiB | 351a3d694c16875cf4f9d71d2e372767cbc316cce6395450fd9463e2577bf05f | .glb |
| cmu-batch2/out/cmu_79_85_misc.glb | 1777280 | 1.69 MiB | 657e03c63979ee90916e44483a659822a536687a8fb59cce2b01ff02110e7362 | .glb |
| cmu-batch2/out/cmu_79_86_misc.glb | 1537708 | 1.47 MiB | 453ced7be87777b1fa5483d29654745f5d99f2354886028eeaba5d8a971486b9 | .glb |
| cmu-batch2/out/cmu_79_87_misc.glb | 1610608 | 1.54 MiB | 1aa5c53441845d7853c20ecb4a6bf0ceca15b01fae54d521ca3ff975a37aee75 | .glb |
| cmu-batch2/out/cmu_79_88_misc.glb | 1686136 | 1.61 MiB | b1333df6f6e1ecac548be65d55d5c622ab93f8b4dd1177a99c5d8e0826ae0770 | .glb |
| cmu-batch2/out/cmu_79_89_misc.glb | 1670512 | 1.59 MiB | 26b03aca8ae30073031190bde590544255719f71b892d379b90f7964ae3fa859 | .glb |
| cmu-batch2/out/cmu_79_90_misc.glb | 1980392 | 1.89 MiB | 0813ed7deba7a9efbfc47e02d8f4fc52b9f847073bf79f61f733544d953142af | .glb |
| cmu-batch2/out/cmu_79_91_sport.glb | 1420528 | 1.35 MiB | 79edcd7182fbcc3550bb68ae9bf8a6652015e14ffab6b17eb6f34545c131305a | .glb |
| cmu-batch2/out/cmu_79_92_misc.glb | 1511668 | 1.44 MiB | 06068ad7331c6b513705a7fae058f443760af2b22f4e56d6ff5604f1e03a231d | .glb |
| cmu-batch2/out/cmu_79_93_misc.glb | 1837156 | 1.75 MiB | af92398c599142cd25cdb3f7f323364ae2b137aa8c01e3bfaba09466c809c794 | .glb |
| cmu-batch2/out/cmu_79_94_misc.glb | 1704352 | 1.63 MiB | 455dc333ee987a39c140c314e62fbbbe7dc308865de865f8872323dabf4f9105 | .glb |
| cmu-batch2/out/cmu_79_95_sport.glb | 1709572 | 1.63 MiB | db19aaea20d3ba01124d8faada95e030ea5119b292f5916779085a08284fdc1a | .glb |
| cmu-batch2/out/cmu_79_96_misc.glb | 1459588 | 1.39 MiB | e2fe578875e76d8fd7198b5806ffdc3cb44b2aab24b6bc9eb70420d85eccb16d | .glb |
| cmu-batch2/out/cmu_80_01_misc.glb | 1647076 | 1.57 MiB | 8ddcf78ed00afb4e32ca886fab4f90c4fdbaa6d30dde903c479fd719068b77d1 | .glb |
| cmu-batch2/out/cmu_80_02_jump.glb | 1553332 | 1.48 MiB | fea096f2e66de03a70d1f2a699b129e32ec3ad2d9259286439b04385bf981449 | .glb |
| cmu-batch2/out/cmu_80_03_misc.glb | 1524676 | 1.45 MiB | b5134a8729a6ba8cc7cb97bbcab023f28ee2c745fce13adc7fc560782ad9c534 | .glb |
| cmu-batch2/out/cmu_80_04_misc.glb | 1813720 | 1.73 MiB | f3392b5263205c69d4da755755403620cd0220e572a8da7d80e96b5f0a686b3c | .glb |
| cmu-batch2/out/cmu_80_05_misc.glb | 1850192 | 1.76 MiB | c08638a450c9f92a39b9f9313af8544085be01336e469ee2aabebd5cc2fcf5c3 | .glb |
| cmu-batch2/out/cmu_80_06_misc.glb | 1722592 | 1.64 MiB | 74b77bcaee4f7eb6f1f10a57a9068ea53f8b1a3e86816840ad856a536d2723fe | .glb |
| cmu-batch2/out/cmu_80_07_misc.glb | 2110576 | 2.01 MiB | ba3282de4f6741388e4fc86594a286f9932b0e9bfdba2e93d9d358c9f9b27637 | .glb |
| cmu-batch2/out/cmu_80_08_misc.glb | 1667908 | 1.59 MiB | a600f795315cab3d0e5eec10c7fbd707a6cbbce0c7245460eb12349c31613f48 | .glb |
| cmu-batch2/out/cmu_80_09_misc.glb | 2081948 | 1.99 MiB | 70cd70af6d210f0d6fa6c0c2b319f4a45a6e5deb28161e09882ff31c6929c172 | .glb |
| cmu-batch2/out/cmu_80_11_misc.glb | 1553332 | 1.48 MiB | 345544fc8bcb69c48776ee29f66cdc3bff8056490a3cbb895e64d522c48f81ac | .glb |
| cmu-batch2/out/cmu_80_12_misc.glb | 2144444 | 2.05 MiB | 2ee2ef7a5fa23245dcacd2b9c1a340172f2f7c3a5259722b074027a865435dd5 | .glb |
| cmu-batch2/out/cmu_80_13_misc.glb | 1756448 | 1.68 MiB | 2826e48a6569a2907762302ea0f78b06b7dccf4b89f81b94949e61b670760c2d | .glb |
| cmu-batch2/out/cmu_80_14_misc.glb | 2225168 | 2.12 MiB | d420e79d38b9241dbbc9c9080fe6606e19cceee9f13ef487c9ddfac8336abda6 | .glb |
| cmu-batch2/out/cmu_80_15_misc.glb | 1899652 | 1.81 MiB | ee719d288d14db26e4ef1f04d2e923fda0a62c2786d3f9363be157d5e56bd004 | .glb |
| cmu-batch2/out/cmu_80_16_misc.glb | 1915276 | 1.83 MiB | c989a21ed2a78ad7173f539b20de3789b0c51b93620533643afbc095f71d1b52 | .glb |
| cmu-batch2/out/cmu_80_17_misc.glb | 2032456 | 1.94 MiB | f36150d5e504e8b7295dfb1a97329fcc403737692426cda84461f56cf0be6b5d | .glb |
| cmu-batch2/out/cmu_80_18_misc.glb | 2079328 | 1.98 MiB | 560cba54c680f030c287ed5d7b95d539bd7c7b2c70e9d1873114308a67fb37c2 | .glb |
| cmu-batch2/out/cmu_80_19_contact.glb | 2282440 | 2.18 MiB | 708285c1f896132ca4ba4892850978aff30a3f79dc96fc8e40f45b9d52f6dc80 | .glb |
| cmu-batch2/out/cmu_80_20_misc.glb | 2147048 | 2.05 MiB | 3d554d00df9146bdbcc47e82602f76f299aefa29ab10090268a5aaa0632ffb66 | .glb |
| cmu-batch2/out/cmu_80_21_contact.glb | 2006432 | 1.91 MiB | 2f54d408f25c7f71b1e56586dcefa6a93da1e78abe517f523682a388783700c0 | .glb |
| cmu-batch2/out/cmu_80_22_misc.glb | 1782472 | 1.70 MiB | c915aca80b4882d0ffaf2ff0681abe82ad55b60d9015e47d84857afec6084f84 | .glb |
| cmu-batch2/out/cmu_80_23_misc.glb | 1761656 | 1.68 MiB | 5c0f2a46cf7292aa144d78da9c041f3943e4bdd559b980cfeba54412cd9ec8d1 | .glb |
| cmu-batch2/out/cmu_80_24_misc.glb | 2256416 | 2.15 MiB | ed5135a37d352d993b7900cdf51d08420b88698f417f5e14298b13f0e303787c | .glb |
| cmu-batch2/out/cmu_80_25_misc.glb | 1816340 | 1.73 MiB | bd4d90ae5334b8f38f82b05d4e28852b27a5f420e7bde9487f32c066d7376d9a | .glb |
| cmu-batch2/out/cmu_80_26_misc.glb | 1897064 | 1.81 MiB | 2abb14f6ddb4182e1b83fac5265d8b567fe97209ebbf863cced85e44d8c8ce6b | .glb |
| cmu-batch2/out/cmu_80_27_misc.glb | 1803320 | 1.72 MiB | 2da2e5653489c4f3c84b1d2d1f243236a243eac4a9b9069d8997d13c784f1920 | .glb |
| cmu-batch2/out/cmu_80_28_misc.glb | 1889252 | 1.80 MiB | b839db85da7da25591892175af4455caff751b17e79adfc2b274c768def1bbd2 | .glb |
| cmu-batch2/out/cmu_80_29_misc.glb | 1829344 | 1.74 MiB | d816ef66c40753ef340e3ecf98f7a3d94a2186ce90f930a8115e9fcbafdb5888 | .glb |
| cmu-batch2/out/cmu_80_30_misc.glb | 2219944 | 2.12 MiB | 03bc209d2c0633775f663d4209c6f6c29057e2f21120a7087fa657a2b8ed7d16 | .glb |
| cmu-batch2/out/cmu_80_31_misc.glb | 2110576 | 2.01 MiB | 854af1eff5d3b0327dba6cda4c6ae65e474689bacd18d4e2dfff413720f16cb5 | .glb |
| cmu-batch2/out/cmu_80_32_misc.glb | 2147048 | 2.05 MiB | 0040b7365664b469e9dcb76494003726c2bb393c7932d715c1b783d2fd77df66 | .glb |
| cmu-batch2/out/cmu_80_33_misc.glb | 2105384 | 2.01 MiB | d1d17fc7a3b74706b60c964fc02578c919f005ad8af162c292fd6cbdf512382b | .glb |
| cmu-batch2/out/cmu_80_34_misc.glb | 2183504 | 2.08 MiB | 9d0b323914d45830532f95a56b23c627766b84528f240a066948df4de163e24e | .glb |
| cmu-batch2/out/cmu_80_35_misc.glb | 2107988 | 2.01 MiB | ecceaedf48c42daacb25a524fc1225d2d2a559915472ca2cc15c96eff965690d | .glb |
| cmu-batch2/out/cmu_80_36_misc.glb | 2193920 | 2.09 MiB | e8456d636631d31abd2d2da2e38b28663cbd4312c8cb15824d0840b20e86dd93 | .glb |
| cmu-batch2/out/cmu_80_37_misc.glb | 2264228 | 2.16 MiB | 9cfbc33c3f810cb278de36df77cc45d6df1398f20dbb92e6ec374342dd041b87 | .glb |
| cmu-batch2/out/cmu_80_38_misc.glb | 2165260 | 2.06 MiB | 536601f91b2370926d384d95a0354b93667bf0dd66861b02f0de1ad885c3c2aa | .glb |
| cmu-batch2/out/cmu_80_39_misc.glb | 2282440 | 2.18 MiB | 1231788cc5c7735fb1c99e2683ecfc614cd57a1fc8a354c5061d7806fa10233a | .glb |
| cmu-batch2/out/cmu_80_40_misc.glb | 1691344 | 1.61 MiB | d9246b4059a4b1b93ad2cd8db757a255eb27e7dca89ca255654478330daf66a3 | .glb |
| cmu-batch2/out/cmu_80_41_misc.glb | 1787696 | 1.70 MiB | 8306b5b4813b8bd8dfd66dbdc9617c54eb0f907f7a661f082da2c6279a936c86 | .glb |
| cmu-batch2/out/cmu_80_42_misc.glb | 1899652 | 1.81 MiB | be452bafa2fe5b02cdddcf2313d41d7768daa281b17036d660fad787c7b190aa | .glb |
| cmu-batch2/out/cmu_80_43_misc.glb | 1733008 | 1.65 MiB | 677d09a8d6ae9370b6af91ace280f85b8fc08c9d802fca6b124c460da4ea2974 | .glb |
| cmu-batch2/out/cmu_80_44_misc.glb | 1701760 | 1.62 MiB | 97c8c12b9c2185e5f3d47eff082977ada22f7afa1f8fbe327ec5cf0e2a631fd8 | .glb |
| cmu-batch2/out/cmu_80_45_misc.glb | 2139236 | 2.04 MiB | 75cae7ed1bd77163bdadfa609f16d3aa7ac240bc863523bcaa6e0c8b93f29d2d | .glb |
| cmu-batch2/out/cmu_80_46_misc.glb | 2131424 | 2.03 MiB | f3226d1eee89590110e5df4f30fe2a6ed422b88fc4144912c0438246846f1e81 | .glb |
| cmu-batch2/out/cmu_80_47_misc.glb | 1748636 | 1.67 MiB | c37423eb720e74a1a9ed1ea067bf0eb31e86b04d03684f8d74907a8b526dae37 | .glb |
| cmu-batch2/out/cmu_80_48_misc.glb | 1844968 | 1.76 MiB | 5352229cf8492e5c02c9492696e2327788345350df16646083109a4cb5f41863 | .glb |
| cmu-batch2/out/cmu_80_49_misc.glb | 2311100 | 2.20 MiB | 1b7962654717d2c8cd95419fd446afee3f94404475942cf08ab542dc0876bfb0 | .glb |
| cmu-batch2/out/cmu_80_50_misc.glb | 1910084 | 1.82 MiB | 3e97192b0fb2184228f71319f68b68345fd246adc13bd0729d82171e5ede792a | .glb |
| cmu-batch2/out/cmu_80_51_misc.glb | 2071516 | 1.98 MiB | ed0a49f5ff0e3769b1c600ed388f747ccd2eec702e4a8a8efa019aae7fb484ef | .glb |
| cmu-batch2/out/cmu_80_52_misc.glb | 2118388 | 2.02 MiB | 6b637261d1b34d5730ccff834cee920c20176cbf6f519908439c8e11ace2d3ad | .glb |
| cmu-batch2/out/cmu_80_53_misc.glb | 2272040 | 2.17 MiB | 9851cdb84d4074ee7cf4cd28f9cab96bedc82a7723482932114fdf51147b038d | .glb |
| cmu-batch2/out/cmu_80_54_misc.glb | 2154860 | 2.06 MiB | ecdc017fa1ebada1470d94f9c0c83188b2c30c71cd1f29ae418e0565be037c29 | .glb |
| cmu-batch2/out/cmu_80_55_misc.glb | 1990808 | 1.90 MiB | d595e9860c43627b26a2bfb848d9a01ac9358a34d417a1801ac5a53fa57aa24e | .glb |
| cmu-batch2/out/cmu_80_56_misc.glb | 1545520 | 1.47 MiB | 66ee33d864ea718bcd2a3b6f7acc2dbab742d47322408ce3f5ebc8c54fe94b0d | .glb |
| cmu-batch2/out/cmu_80_57_misc.glb | 2149636 | 2.05 MiB | 1c48dc1e50cf24bc248ac63dc14e84e7d0f67a8311d2ad67116796660026d4a1 | .glb |
| cmu-batch2/out/cmu_80_58_misc.glb | 2321500 | 2.21 MiB | e72d6a1149be0b062011019f2a0fc6b06478b7bb847c2859d039f41cc73612f8 | .glb |
| cmu-batch2/out/cmu_80_59_misc.glb | 2097572 | 2.00 MiB | 4cbb2bbff2fbc1ef9332b34d5c0c67682729025efdfa76e95a0923f476ae5b13 | .glb |
| cmu-batch2/out/cmu_80_60_misc.glb | 2167880 | 2.07 MiB | 8f2838698314eeeb66c4138d12ea01caa09fe333e94be4a544582c246b5aaf6c | .glb |
| cmu-batch2/out/cmu_80_61_misc.glb | 1782472 | 1.70 MiB | 4950cfea315fc90aa1c76cdc3c6abd5441fa34028c7d0f8a9b190fa260959647 | .glb |
| cmu-batch2/out/cmu_80_62_misc.glb | 2287664 | 2.18 MiB | 150ce0cebd14fcb6a69f7fe5cde40cc1d9325f6aec811c5b2b66c0980a0a07a4 | .glb |
| cmu-batch2/out/cmu_80_63_misc.glb | 2279852 | 2.17 MiB | 5f78a60274bfd87d0546f1aef5aff5cd27954564f793af48f379fbe4e69b18b2 | .glb |
| cmu-batch2/out/cmu_80_64_misc.glb | 2152256 | 2.05 MiB | 4adbff40911a1528f02b8b90c02606c1128678d4fa16a40de8b8f379f8dcd6de | .glb |
| cmu-batch2/out/cmu_80_65_misc.glb | 2277248 | 2.17 MiB | e523fce7ee150aa0fc73358908e4fde071334ff7daeeab32270d9093b6d84f51 | .glb |
| cmu-batch2/out/cmu_80_66_misc.glb | 2173072 | 2.07 MiB | c5f5b6450721f0ce607619e5457d11e5a0a8c198b58507c287b846698db51a4e | .glb |
| cmu-batch2/out/cmu_80_67_misc.glb | 2217356 | 2.11 MiB | 9b83e4f02108f35c13fd94d17ece952d5c413ac769dba014ae80e71a0572bb48 | .glb |
| cmu-batch2/out/cmu_80_68_misc.glb | 2300684 | 2.19 MiB | ecf76c54d2e704a177e8ef2291ca13333bba35ee93cdf8b9b9b99d591b559f44 | .glb |
| cmu-batch2/out/cmu_80_69_misc.glb | 2334536 | 2.23 MiB | 261c9f7a2d172a044159862b394dc29dcdf7b293d80ff1f6437b9c0c17730ee2 | .glb |
| cmu-batch2/out/cmu_80_70_misc.glb | 2266816 | 2.16 MiB | d0837d64c67e1ce4ee97abebcbae8235fae977f149ddfba6e987cf6faa2aeaea | .glb |
| cmu-batch2/out/cmu_80_71_jump.glb | 1803320 | 1.72 MiB | 776cbad6f2b002a746d55d9c15803398f238a55ecd168aa0680c0ddc044f9c4b | .glb |
| cmu-batch2/out/cmu_80_72_sport.glb | 1803320 | 1.72 MiB | b3a5f40e022507b21875b19ad242410477409038a082390889f24336e9afed6d | .glb |
| cmu-batch2/out/cmu_80_73_misc.glb | 1610608 | 1.54 MiB | 77b50fc7a7ef6aa15d3bc14218de6ab6a5006e17b1c12a5920270e6abbca5670 | .glb |
| cmu-batch2/out/cmu_81_01_walk.glb | 1910084 | 1.82 MiB | a98623046fda5a6136a23ccde0ff92b3ef63fc094bed7c9088955ac05e62a7ec | .glb |
| cmu-batch2/out/cmu_81_02_walk.glb | 1449172 | 1.38 MiB | a062a0448617c12d8575770cf391bb68cfce21e009aa1e87d8315322909ba876 | .glb |
| cmu-batch2/out/cmu_81_03_walk.glb | 1795508 | 1.71 MiB | faa50c4b257040656bd13e48e0fef6cc30693d26dfef71a25e9ce93764cf2128 | .glb |
| cmu-batch2/out/cmu_81_04_walk.glb | 1719972 | 1.64 MiB | 95cbd616f8ca9c28a878eaa4fda281ac05bbdd57a81fd5b3213d15f6ca77af98 | .glb |
| cmu-batch2/out/cmu_81_05_contact.glb | 1982996 | 1.89 MiB | 4d8ae250e8b255b59717e28ea8359c1b8f959c36d53cd9f6ebc651aeb2cf1436 | .glb |
| cmu-batch2/out/cmu_81_07_misc.glb | 1884028 | 1.80 MiB | 095ffe957e3ea992e981926152db132d2e615989df844a568f0ec660e657288d | .glb |
| cmu-batch2/out/cmu_81_08_misc.glb | 1993396 | 1.90 MiB | 7d47bf9c6236edfd423b0bc905acef9dd89c9782f2bb2152dc101961eb0e1758 | .glb |
| cmu-batch2/out/cmu_81_09_misc.glb | 2003828 | 1.91 MiB | 272cbfff462f67a85fae95286a3339cec772f689b8d33c57673499ea62fd084a | .glb |
| cmu-batch2/out/cmu_81_10_contact.glb | 2256416 | 2.15 MiB | eac913b901f3e2e9ccf4a0c7aefe90d610e51c31a737ecf715e797b60bd74872 | .glb |
| cmu-batch2/out/cmu_81_11_contact.glb | 2193920 | 2.09 MiB | eebcf4575954fce05ae6d66bff9d9b61647affd5b0b17bae17e5f57ad17ecadb | .glb |
| cmu-batch2/out/cmu_81_12_jump.glb | 1423120 | 1.36 MiB | 7a5474ce2cc0c0ca5a25ce42840fd9ee4b59adaee2d97c399cc75ba8117ca776 | .glb |
| cmu-batch2/out/cmu_81_13_jump.glb | 1514272 | 1.44 MiB | 2c2849ee5bd8aabb64e2d201cd05b853d9322b414d99a91f4d2f48cd5b32689f | .glb |
| cmu-batch2/out/cmu_81_14_misc.glb | 2183504 | 2.08 MiB | 0d4df94a6bdd81f4b1a7f4ba53e2da897846ac31cc05e7a6ba8a689d871c4618 | .glb |
| cmu-batch2/out/cmu_81_15_misc.glb | 2152256 | 2.05 MiB | 1aa0d4a6380f8542acc0cc90db4b1a3d59112f5ee3e0a1a30ca79164bf6edb7c | .glb |
| cmu-batch2/out/cmu_81_16_contact.glb | 1102044 | 1.05 MiB | 1ce7979560674953aa5c5c136b5f7bb21b7305f9824fc32d9572ceab9a9833cc | .glb |
| cmu-batch2/out/cmu_81_17_walk.glb | 1691344 | 1.61 MiB | 6f0aa3727e6169f296ba55e70e38c3421ba454590810f2155b2e6eb6af02a06f | .glb |
| cmu-batch2/out/cmu_81_18_walk.glb | 1844968 | 1.76 MiB | 9418251c7638500e7da79ebc5dccea09b55d2f3d6d3846392a7ada5d80c0a333 | .glb |
| cmu-batch2/out/cmu_82_01_misc.glb | 1102044 | 1.05 MiB | 54b9498cce115e367cc53ca832ad5817b44247a0e970406167de2e737520fe77 | .glb |
| cmu-batch2/out/cmu_82_02_jump.glb | 2272040 | 2.17 MiB | 2a1d3f528e12fa0dac32c5b763d3dab30507bfb108afba73796feb64cc88a7de | .glb |
| cmu-batch2/out/cmu_82_03_jump.glb | 2331932 | 2.22 MiB | 958f12e1cf96dccfcf7508bd0047cf483785a89239fc75f1588f007bd717ece3 | .glb |
| cmu-batch2/out/cmu_82_04_jump.glb | 1686136 | 1.61 MiB | a6a591ac3f38fdf0d796373eb909dce1d251cc92e8e7cea5729daba913295faa | .glb |
| cmu-batch2/out/cmu_82_05_misc.glb | 2266816 | 2.16 MiB | 158a35b712c2534f2f151a2d5ac148f9cd5b616d99a4e27a279cd8ca814d4225 | .glb |
| cmu-batch2/out/cmu_82_07_contact.glb | 1876216 | 1.79 MiB | 765acd72acdf44520ed44ccc22d05279fdb42c63b0e4eb896d6254fc064cfb59 | .glb |
| cmu-batch2/out/cmu_82_08_walk.glb | 2201732 | 2.10 MiB | 7fe3b15b6f1304bcdb0aaf2d2121367fed313f6385602243b3aa077c80d6bc9c | .glb |
| cmu-batch2/out/cmu_82_09_walk.glb | 1936124 | 1.85 MiB | 2ddb7a4ec3c9e6de6633d714df584d3a0ed34ec147725148179685f803bc82c2 | .glb |
| cmu-batch2/out/cmu_82_10_walk.glb | 1462180 | 1.39 MiB | abe8347d48f4cb33197a2a805182ff8acdc116e3b6d88cf820c5f242881450cd | .glb |
| cmu-batch2/out/cmu_82_11_walk.glb | 1548112 | 1.48 MiB | ba6426d10fea5b3d0b37381206198991a41c8eddc02cdcbbd54bd91914f5c883 | .glb |
| cmu-batch2/out/cmu_82_12_walk.glb | 1358036 | 1.30 MiB | 997e9c00d58fb400d5d87da4c26bb684f181e212f9816d7f9c1cd1f076214575 | .glb |
| cmu-batch2/out/cmu_82_13_walk.glb | 1363240 | 1.30 MiB | 03b20ea2a22daf54fe17f6fc6abe20316a76045bb34b1550c6831c78a81704ca | .glb |
| cmu-batch2/out/cmu_82_14_walk.glb | 1686136 | 1.61 MiB | 7dfc8ea1ded56a2513cd77930eff3d38a0e95cdfa202f633eb717e5196c0b322 | .glb |
| cmu-batch2/out/cmu_82_15_walk.glb | 1561144 | 1.49 MiB | 79851309a20162320f905a77c5bcbc45752b2ae5a75b5bcf13ec79ddf191912e | .glb |
| cmu-batch2/out/cmu_82_16_misc.glb | 1962148 | 1.87 MiB | bd19b98f535e738073ecc89f1d768cb351def4d75350f3d6ef33cc6c34f2dd21 | .glb |
| cmu-batch2/out/cmu_82_17_misc.glb | 2123612 | 2.03 MiB | fa7e36a5c7014fe6bd0ad3e50a7cffaceff1b4301908f1876e6fded9c11b8cc5 | .glb |
| cmu-batch2/out/cmu_82_18_misc.glb | 1102044 | 1.05 MiB | 895856f0729141ed42913a9bbf225a356b53b04f6c5276d152a7fd64d30b095d | .glb |
| cmu-batch2/out/cmu_83_01_misc.glb | 1506460 | 1.44 MiB | cc148c9f18454db6d6eb0235b1b6772524fa7446f568a1242f3ab76b324e57f4 | .glb |
| cmu-batch2/out/cmu_83_02_misc.glb | 1331796 | 1.27 MiB | d21424ddc615e4192b96c3e5716b4003de17bf79c796f7942fffb9cf43ed3616 | .glb |
| cmu-batch2/out/cmu_83_03_misc.glb | 1529896 | 1.46 MiB | 14de1206a58a14cbc4d4c46aa0cc1fa30f27d7d0d70010c2f598b7e20c6df0e1 | .glb |
| cmu-batch2/out/cmu_83_04_misc.glb | 1399684 | 1.33 MiB | 51ed05a27bf5b56c2c5ca4e9b56a10a199b4bf690a4cc068a1bd993b647d327d | .glb |
| cmu-batch2/out/cmu_83_05_misc.glb | 1412716 | 1.35 MiB | 35f060f61382aae8d650692df886f54ec60ed8d1aa2f841aab6867375567925e | .glb |
| cmu-batch2/out/cmu_83_06_misc.glb | 1355432 | 1.29 MiB | b7aa54516235fbe6a54b96f6dac6de7168139f62b6ed84584948f981fa473188 | .glb |
| cmu-batch2/out/cmu_83_07_misc.glb | 1371052 | 1.31 MiB | 226e0dba3da10be7142ebc225b92f73ef123574adca3b4599374242e24976c3a | .glb |
| cmu-batch2/out/cmu_83_08_misc.glb | 1397096 | 1.33 MiB | 45af4567fa33b71b449c599d1ded43fcaec704b1480429602344fee2a1ca2083 | .glb |
| cmu-batch2/out/cmu_83_09_misc.glb | 1389284 | 1.32 MiB | 1f6baf1e2bd0b075732a21bd312e3b15a272b067f52053bd6880cfd1ac96be3e | .glb |
| cmu-batch2/out/cmu_83_10_misc.glb | 1407492 | 1.34 MiB | f4b412cf4ef097dcfbd65a58267c2e5b91c83ad73b0f3fcf11efe9431019c6e6 | .glb |
| cmu-batch2/out/cmu_83_11_misc.glb | 1159740 | 1.11 MiB | ec89ec7f9257b8d5d38a24270bc7e0a50e7e56bde12ada9b48d9d518b6e5eb55 | .glb |
| cmu-batch2/out/cmu_83_12_misc.glb | 1425736 | 1.36 MiB | 5c695c1d5e3f6f92d621d276d4c9602f65a0c15b4fe2741a57085b5e2dbb1e63 | .glb |
| cmu-batch2/out/cmu_83_13_misc.glb | 1425736 | 1.36 MiB | 4602d4b13e36bcef3da20a49267f4455397eae3749bb76395ee087c47ae64a9e | .glb |
| cmu-batch2/out/cmu_83_14_misc.glb | 1373656 | 1.31 MiB | 99bf43375244333cecefa72257c834ffd27a8be2db6c04f17764df0386a4fca1 | .glb |
| cmu-batch2/out/cmu_83_15_misc.glb | 1436152 | 1.37 MiB | ea08f6d7495bd01ec46657c79acddbac160cd2a094a2e09e30e2ddf54179dd2f | .glb |
| cmu-batch2/out/cmu_83_16_misc.glb | 1428340 | 1.36 MiB | 03410358287694f1fc9ccfb92764c11ef2069e4c784bd27dd66d27f089a3dfc2 | .glb |
| cmu-batch2/out/cmu_83_17_misc.glb | 1436152 | 1.37 MiB | 8d99e46953c7f23ef50b4bd639f1c951a6bfef828dd5d4d2f197447603863ec8 | .glb |
| cmu-batch2/out/cmu_83_18_misc.glb | 1399684 | 1.33 MiB | fa1d204f22e4828fd25458e675bad576b369aea55d5d88dd104ca0d5088995e5 | .glb |
| cmu-batch2/out/cmu_83_19_misc.glb | 1425736 | 1.36 MiB | 4bbc8565c756d47391ede4f6c231c77137fe16a1a3314ca16d8ecee642c7d71a | .glb |
| cmu-batch2/out/cmu_83_20_misc.glb | 1436152 | 1.37 MiB | bf27fd3b3f48232f8cdf5e0fb32961d7c1097b05b42b4d87bc50db9cee767fb0 | .glb |
| cmu-batch2/out/cmu_83_21_misc.glb | 1433548 | 1.37 MiB | 022922a695afb67065947084577b22b2d9981dd9ffd053b306ff0e45ca1c3848 | .glb |
| cmu-batch2/out/cmu_83_22_misc.glb | 2261624 | 2.16 MiB | f13f65f07a1d81f7543340aec89cd46d8ca11d8c14eb42ca55a5f6aaf1eaab41 | .glb |
| cmu-batch2/out/cmu_83_23_misc.glb | 1449172 | 1.38 MiB | b989fff3fe4f5afaeeec4f68868076348e7936a5f5e61c535d6a58af4658b60c | .glb |
| cmu-batch2/out/cmu_83_24_misc.glb | 1441360 | 1.37 MiB | 3e2be73c113022b46c9014425b921043a689ec4b7513f703a09eb2f5e98bb2b1 | .glb |
| cmu-batch2/out/cmu_83_25_misc.glb | 1446556 | 1.38 MiB | ba7fbd92d502bf6e21e4daef164f1c41e429ecb2086d7435f75f3d60db3a0151 | .glb |
| cmu-batch2/out/cmu_83_26_misc.glb | 1436152 | 1.37 MiB | dd5afdc700bf1e6d33baa0cd1edeacc6b4da049121f573a7d4a50d132c530a4f | .glb |
| cmu-batch2/out/cmu_83_27_walk.glb | 1735600 | 1.66 MiB | 0e74627b85c27b70d53987dc846981fed46461734bd7d74b016a10eed9b8600b | .glb |
| cmu-batch2/out/cmu_83_28_walk.glb | 1701760 | 1.62 MiB | a8cef6a44e99fa9619461409a4ede35e3d7c170d91ce63779f6e654b205cb7f4 | .glb |
| cmu-batch2/out/cmu_83_29_walk.glb | 1712164 | 1.63 MiB | 82449525eab2d089cb59696fd970a0483373eddf78df2fd6c646f596ca4c3403 | .glb |
| cmu-batch2/out/cmu_83_30_walk.glb | 1751224 | 1.67 MiB | 64576aacae2d72561755ad04552d5834eb6528239b60a8d58d8e0f9faa7d21cf | .glb |
| cmu-batch2/out/cmu_83_31_walk.glb | 1704352 | 1.63 MiB | 1e7af652b92e8dced420d0550da3bc5331f467d21dae00098044ee6092070791 | .glb |
| cmu-batch2/out/cmu_83_32_walk.glb | 1772072 | 1.69 MiB | 2ff7e37ba205c8e1241bbc72e9eeda23d71d088806486218d4c1fc8ff0327fad | .glb |
| cmu-batch2/out/cmu_83_33_misc.glb | 1936124 | 1.85 MiB | 1a1c04d4207a2653e1ba802b6f7b59800f53a5c3b80011cccf12125b7a80cbe0 | .glb |
| cmu-batch2/out/cmu_83_34_walk.glb | 1725196 | 1.65 MiB | 804ae81c8c7ba5219eb7a051c197908c56a3bf437e2ecf4eea6da8d824a2118d | .glb |
| cmu-batch2/out/cmu_83_35_walk.glb | 1777280 | 1.69 MiB | 33b85241d7635f7e1b722218bf133cc0edac2406efc29f9967356743920e5eb4 | .glb |
| cmu-batch2/out/cmu_83_36_walk.glb | 1787696 | 1.70 MiB | bf2d5d78ba123b92b33900a1313f52a9255dbb0975d895070adead74d16d1f09 | .glb |
| cmu-batch2/out/cmu_83_37_walk.glb | 1719972 | 1.64 MiB | 9115503e330b48d4a68f6a3936503c61d3bcd78e0e48b6b50c535cb7460d5287 | .glb |
| cmu-batch2/out/cmu_83_38_walk.glb | 1751224 | 1.67 MiB | f0c79759694fca2a417363d7c66a5ea2c9e26b7a67c6f0876474a894b4ba3886 | .glb |
| cmu-batch2/out/cmu_83_39_walk.glb | 1727788 | 1.65 MiB | 3650acfcfe53d33b4320eeebd456da2fafc753402f3952b49127779cef123928 | .glb |
| cmu-batch2/out/cmu_83_40_jump.glb | 1441360 | 1.37 MiB | c14ecafb2e64b34b9a25101e05c7737e3fbdcd49263e2e61cdd540a2f3c2fd69 | .glb |
| cmu-batch2/out/cmu_83_41_jump.glb | 1402300 | 1.34 MiB | b8219751e329cb015d942da5443f75d5843855a5e7f4a8715c523bba26e0ef8c | .glb |
| cmu-batch2/out/cmu_83_42_jump.glb | 1446556 | 1.38 MiB | 1d39b0096c615596dbf8fe059b8f943031384be63e7540aa54ef77f375434121 | .glb |
| cmu-batch2/out/cmu_83_43_jump.glb | 1483024 | 1.41 MiB | 7b991282823ae0ef98c2ddedd62666151b60e26badff333aa4be893db54409dc | .glb |
| cmu-batch2/out/cmu_83_44_misc.glb | 1524676 | 1.45 MiB | 9dcddfbd23aa08130729fed8add134b121831bffe3bf4ef84da72109d2d78122 | .glb |
| cmu-batch2/out/cmu_83_45_jump.glb | 1417924 | 1.35 MiB | 1a663401b761005fe0653e39b84ec79cb0e916ace9bd8e2ecd0a4e34a0cca39b | .glb |
| cmu-batch2/out/cmu_83_46_jump.glb | 1420528 | 1.35 MiB | d55e843a576dc9af373a2cd4fb99a13a5ff142d6e65e02434bede329e4e4bbf4 | .glb |
| cmu-batch2/out/cmu_83_47_jump.glb | 1501240 | 1.43 MiB | ba222399314308e6aa1d32fd3fec2ba92f2779e128e2db9c92210cdb75543188 | .glb |
| cmu-batch2/out/cmu_83_48_jump.glb | 1384060 | 1.32 MiB | cc472157b1c017e2f6283f1b24e7a9c1a60123cdbc81f8ac108876f10cdca14d | .glb |
| cmu-batch2/out/cmu_83_49_jump.glb | 1391872 | 1.33 MiB | 3dc50fb66d45e173ebed889d6a31781e9771fdc0bc585275a6277921c11fa981 | .glb |
| cmu-batch2/out/cmu_83_50_jump.glb | 1438744 | 1.37 MiB | 010295a899fc21ababa8c5fc85490f7944e4fea463ae815da9fd3695be6c94a3 | .glb |
| cmu-batch2/out/cmu_83_51_jump.glb | 1480420 | 1.41 MiB | 2e8b0cbd728bbea9e43ad8ab191bd1d214e0bc79b74793b2e6b5cbcabc1ffe08 | .glb |
| cmu-batch2/out/cmu_83_52_jump.glb | 1425736 | 1.36 MiB | f5f6bec623b98f21a44672d3c36f9bb69bdfa13ef7ff7181628263f996187c32 | .glb |
| cmu-batch2/out/cmu_83_53_jump.glb | 1446556 | 1.38 MiB | 8441669014cfa78c414532aad1925bb203f66538a7aadac30b495a7fbe101565 | .glb |
| cmu-batch2/out/cmu_83_54_jump.glb | 1368436 | 1.31 MiB | 34745b09f62a3cac6a355e4eee56e0bb2e141730539818f18d45c1e4a5f75c7e | .glb |
| cmu-batch2/out/cmu_83_55_misc.glb | 1574164 | 1.50 MiB | 4b21b080123c8f407016e574107e522709a80c299251484100049b3150241abe | .glb |
| cmu-batch2/out/cmu_83_56_jump.glb | 1420528 | 1.35 MiB | 63853500c9b0400bde70a48511d5511463fb6865569e70591d92234aae89bc7e | .glb |
| cmu-batch2/out/cmu_83_57_jump.glb | 1360624 | 1.30 MiB | 6a2cbd0c0cbacc4120754c185f3079125f4b1c2461c46235c5c5a230106b05ba | .glb |
| cmu-batch2/out/cmu_83_58_jump.glb | 1331796 | 1.27 MiB | b7d91233da79d946227263edcb1124a036f18f198e41ff4f2a68ce80dbebf55a | .glb |
| cmu-batch2/out/cmu_83_59_jump.glb | 1488232 | 1.42 MiB | 9543b31e0079bf78c199ea80a0840071b1380cead070802b2519a2f1161e18bf | .glb |
| cmu-batch2/out/cmu_83_60_jump.glb | 1360624 | 1.30 MiB | fc16fc2e59b93d3973ad73215f51975c79765a8fc6e2bf9d66acdc5488d3e722 | .glb |
| cmu-batch2/out/cmu_83_61_jump.glb | 1423120 | 1.36 MiB | e061b22eff3eb4049bb78006727ea6818ebc17733769b1bf49a88502ea6b93b8 | .glb |
| cmu-batch2/out/cmu_83_62_jump.glb | 1404904 | 1.34 MiB | 42f8a27c95845332c1b4b373587598b4006ac15c53f9891a315018cf18c87561 | .glb |
| cmu-batch2/out/cmu_83_63_misc.glb | 1540300 | 1.47 MiB | 54893117b2aa949a0c09f796cf68733adcff168f09933772d210dc0259507414 | .glb |
| cmu-batch2/out/cmu_83_64_jump.glb | 1472608 | 1.40 MiB | e8e9cd8696baad4a215d91cb65e6d12530ad5524229eafad393e9ca00e145cba | .glb |
| cmu-batch2/out/cmu_83_65_jump.glb | 1355432 | 1.29 MiB | 2bc3f7d4e29b30c3c099a466dbcdf5019ed973246fef508c86ec1d96851b0156 | .glb |
| cmu-batch2/out/cmu_83_66_misc.glb | 1532488 | 1.46 MiB | a9c055af35c1a04c6b480bbcc8039072b29127c1551ef1db69ae9631cc82d2c9 | .glb |
| cmu-batch2/out/cmu_83_67_misc.glb | 1535104 | 1.46 MiB | 254ddbb65d1fb694e8544e772ccf8b45b50e312375f570952da730dcde4b3d57 | .glb |
| cmu-batch2/out/cmu_83_68_misc.glb | 1524676 | 1.45 MiB | 2ecf6d7c29b332ff957f472916bcc4ed2085c6b31b7d99d6a95133ecf8a1e521 | .glb |
| cmu-batch2/out/cmu_84_01_misc.glb | 1397096 | 1.33 MiB | 02ed54274b728b291d6135c2bc9c0554332a04bc6995075dedd2588ba1a0af60 | .glb |
| cmu-batch2/out/cmu_84_02_misc.glb | 1266552 | 1.21 MiB | f1434644d5aa4887ae5e3c2596402819a2f9acf5cf5723f22cf07a8c13d1a675 | .glb |
| cmu-batch2/out/cmu_84_03_misc.glb | 1352812 | 1.29 MiB | ec53539d4fdd005a0f6d9dfea776fb0947bb9249c21ca47e11c028b72686ec23 | .glb |
| cmu-batch2/out/cmu_84_04_misc.glb | 1300420 | 1.24 MiB | 31efe6583548579bc9990d71fdcb22a836ad1fd34ccf978025c5327ba5457461 | .glb |
| cmu-batch2/out/cmu_84_05_misc.glb | 1305612 | 1.25 MiB | 74d308caaab07a951f42ca6f2606ba5a0a2a10eb215a130f3af05260d276ce5b | .glb |
| cmu-batch2/out/cmu_84_06_misc.glb | 1305612 | 1.25 MiB | d0aa91308fb6e2e906863a9cec6bd2653053b1f00971831920df89a8db2f70de | .glb |
| cmu-batch2/out/cmu_84_07_misc.glb | 1297800 | 1.24 MiB | 03ca4e64051d61252f0a67586411de328d5a565c3476e8a213006cbb32b64af9 | .glb |
| cmu-batch2/out/cmu_84_08_misc.glb | 1203992 | 1.15 MiB | 8abfa059c6b1da8dc637f7fc5a66a50742cf0b326dfed74cae5476f0d5885e01 | .glb |
| cmu-batch2/out/cmu_84_09_misc.glb | 1224840 | 1.17 MiB | d81819d150176a7fce9a7b09cf623f67221bc77a2698da5f0de8bef2f90d2e17 | .glb |
| cmu-batch2/out/cmu_84_10_misc.glb | 1313556 | 1.25 MiB | bad877f160f55b42bc8489ab6abb2eebd1ad8008654f3c5924426f9e212516f7 | .glb |
| cmu-batch2/out/cmu_84_11_misc.glb | 1321368 | 1.26 MiB | 65c11c56069c0b4c4eba7624669996ec53bbbe47e3569525e502fadb409651a3 | .glb |
| cmu-batch2/out/cmu_84_12_misc.glb | 1292608 | 1.23 MiB | c5c29cb94cddc16779ea3283ffb244452ce36a9603498ee77bcfae6a9b6f0c1a | .glb |
| cmu-batch2/out/cmu_84_13_misc.glb | 2191316 | 2.09 MiB | 6de98fa1a407130f521a9578bc614d743ef647b027342ed4998b12ed0ca8436d | .glb |
| cmu-batch2/out/cmu_84_14_misc.glb | 1386680 | 1.32 MiB | f112a9b5bb46e4fbae5e2fca5352c6da507cd423f2927321e864dddd9b7335ee | .glb |
| cmu-batch2/out/cmu_84_15_misc.glb | 1381472 | 1.32 MiB | cbd1b977996c2f1bdb830f7e4c6c31c719ceedd0baa9fbe5e0e13355eed45129 | .glb |
| cmu-batch2/out/cmu_84_16_misc.glb | 1415308 | 1.35 MiB | 2f953b4e42ca3bbe4fe7cad6211074661b6b732193ca25e38bc80a1ad977b185 | .glb |
| cmu-batch2/out/cmu_84_17_misc.glb | 1433548 | 1.37 MiB | a98c4adc3891f9fd25d2e742ae226ddb3dd053140479b268b21ca869f1750e41 | .glb |
| cmu-batch2/out/cmu_84_18_misc.glb | 1415308 | 1.35 MiB | e14fb161ad4286fa9ab11b5242fb311597197c6fbb2b83325c5894240c920b4d | .glb |
| cmu-batch2/out/cmu_84_19_misc.glb | 1412716 | 1.35 MiB | a68a447ac8d41bc8e5fd3bb10e870ab969518f0b920c3a1a65f127a830d7abcc | .glb |
| cmu-batch2/out/cmu_84_20_misc.glb | 1469992 | 1.40 MiB | 76fec5c967640d3ddb35b853a9ea02ca1c8e772dfa489268284e3605024c6b55 | .glb |
| cmu-batch2/out/cmu_85_01_jump.glb | 1746032 | 1.67 MiB | b892255176ba8182ebfccb723caef07a66495a192f5edb56f6acbd1a93f0585f | .glb |
| cmu-batch2/out/cmu_85_02_jump.glb | 1623640 | 1.55 MiB | 62c7f5c887a1497ea8ccd2754e43b96af31ff0acb59e9c8c0bdc3acd943b8823 | .glb |
| cmu-batch2/out/cmu_85_03_misc.glb | 2303288 | 2.20 MiB | 5e388ad86eb484607e9b6d7cbdc4c78c1a196fbf6ffd7d3b933c66025b0f0b8c | .glb |
| cmu-batch2/out/cmu_85_04_misc.glb | 2204320 | 2.10 MiB | 565f4b9e3fa41afac1b7129a23e7d2886db704eb5b3b363b21ad0bf7d1ea6b06 | .glb |
| cmu-batch2/out/cmu_85_05_kick.glb | 2160068 | 2.06 MiB | 6b676dfde9246f4efb4c838ed48c83662bfd83399972df030dab5081c9aaf383 | .glb |
| cmu-batch2/out/cmu_85_06_kick.glb | 1714780 | 1.64 MiB | f532a9616a7c9678d95ab9b46e19563080d9b9b854091b3f8d2fa02b1e80924f | .glb |
| cmu-batch2/out/cmu_85_08_misc.glb | 1756448 | 1.68 MiB | 55ef28f7dd74dfdcb860da5aa2d0c2518ea6c134f4215d5e08273902f11f24fd | .glb |
| cmu-batch2/out/cmu_85_09_misc.glb | 1258740 | 1.20 MiB | 26181062070cfe4119041ad9cc853a69d1154bc3cbc53bbe6896168b74d9a414 | .glb |
| cmu-batch2/out/cmu_85_10_dance.glb | 1600204 | 1.53 MiB | f7d13ebfce156f79a19936efb6032f7f4c0ad80c487d96abcef6a7ed7b6220c1 | .glb |
| cmu-batch2/out/cmu_85_11_misc.glb | 2269436 | 2.16 MiB | 506b2c5fcacbe08eb7403964e6520247cdb39c03836f52723e9cc998cdf650e1 | .glb |
| cmu-batch2/out/cmu_85_12_misc.glb | 2266816 | 2.16 MiB | 80a241aa27d0789cedfc5aa41fefacef0bec854d6095a5381b4ab84b6f97477c | .glb |
| cmu-batch2/out/cmu_85_13_misc.glb | 2037680 | 1.94 MiB | 598ec14da8e382ef2eda160ba14c4dd4062a7f035a684e3911dd28ffd47aec4e | .glb |
| cmu-batch2/out/cmu_85_14_misc.glb | 2199128 | 2.10 MiB | b6dffa2aad30c8d6635a90b1397ae067ebe4e877ef1f4ca70d778b9f77ea79bf | .glb |
| cmu-batch2/out/cmu_85_15_fall.glb | 1956956 | 1.87 MiB | c6a9bdd44f58cbc596b9cfdb2e32d80d0bd4fd4754ef5ec1b849f55538598e9c | .glb |
| cmu-batch2/out/cmu_86_02_punch.glb | 2298064 | 2.19 MiB | 01765031883ab7d1efdef0760a0a222a5c9ffc80b450b823a8c6219181ebbc46 | .glb |
| cmu-batch2/out/cmu_86_03_kick.glb | 2311100 | 2.20 MiB | 9a72625afd5af06dc73b526c41d643a987f126d9bcc8c167707de841ac0a7c9c | .glb |
| cmu-batch2/out/cmu_86_04_punch.glb | 2344936 | 2.24 MiB | b155411fccc7eeb57d7ec4395a9d0ca839d5f127c0584e1e514f957a65083425 | .glb |
| cmu-batch2/out/cmu_86_05_punch.glb | 2303288 | 2.20 MiB | d7de5bd12be2c429d58f68fe6886c515c72e41f6abd2e7630e4642fdd6577523 | .glb |
| cmu-batch2/out/cmu_86_06_punch.glb | 2329312 | 2.22 MiB | 36ecf62444c694ad31d79959402a08a276d811b9a58b4200a7a09d5e52e9bf44 | .glb |
| cmu-batch2/out/cmu_86_07_jump.glb | 2287664 | 2.18 MiB | 0f0bf964c2c46807f140bf322b75980972c6ad66f4a5bed3fb78c928e6054f03 | .glb |
| cmu-batch2/out/cmu_86_08_punch.glb | 2295476 | 2.19 MiB | adef6d3f017e0ea7aefff7adc6a9ddf16f64bb3a29d73ddf0e51f12c81ec0a75 | .glb |
| cmu-batch2/out/cmu_86_09_getup.glb | 2344936 | 2.24 MiB | c0d4db296cf47a847da8897ed26bf116dd3d99dd93118ca53a8f00a529eab7b1 | .glb |
| cmu-batch2/out/cmu_86_10_getup.glb | 2329312 | 2.22 MiB | 2881a83c303b50f0a3374cfde7b0587a455a38673bc8ff3abf58d4df072bc396 | .glb |
| cmu-batch2/out/cmu_86_11_walk.glb | 2326724 | 2.22 MiB | 8e3b2b490961fb0ab9a66a59b7b0938b6b21c049f6fb9ae0a9e3c0e5c7a045a9 | .glb |
| cmu-batch2/out/cmu_86_12_walk.glb | 2311100 | 2.20 MiB | 5a03754869271fd77d2b766996ae1f8a9447c3cc2de3b82b9e42f133c574b24b | .glb |
| cmu-batch2/out/cmu_86_13_walk.glb | 2342348 | 2.23 MiB | d9d1cb99d6b9bfc70d22db047ea2f24556ea1fde3fa68d259b7de86870f76585 | .glb |
| cmu-batch2/out/cmu_86_14_sport.glb | 2308496 | 2.20 MiB | 4000cc472fa8a927fb25ff3be29546f9cb3ad47973df219f1b9de7b6a776f715 | .glb |
| cmu-batch2/out/cmu_86_15_walk.glb | 2326724 | 2.22 MiB | 908c14f9a21f98925aa2ae7f11af21cc80844ed63226057c639bdeba2d4e3ea4 | .glb |
| cmu-batch2/out/cmu_87_02_misc.glb | 1318780 | 1.26 MiB | 03c5db20539da8a06aeefa13d055e59161acae5fb97f7e18cc5a3a0464c1a841 | .glb |
| cmu-batch2/out/cmu_87_03_misc.glb | 1256152 | 1.20 MiB | 3880baa472ab505a49b536743fd5040ae0a10018e7bf4ba95f3edb33508ee257 | .glb |
| cmu-batch2/out/cmu_87_04_misc.glb | 1235240 | 1.18 MiB | 845b9dee8317b4516ce67828fb8e6ff0a0e2c630205a2ee4c5c6fd2e833e6f42 | .glb |
| cmu-batch2/out/cmu_87_05_misc.glb | 1428340 | 1.36 MiB | 6a7ce0cfa015323cf9efe5d56a7d0145772d0655a7e7d4ef461e312c6bc6b1ab | .glb |
| cmu-batch2/out/cmu_88_01_misc.glb | 1227428 | 1.17 MiB | 4c10856bd27f52e473aefef118473967ddc28099dd5933c0e096217815a29452 | .glb |
| cmu-batch2/out/cmu_88_02_contact.glb | 2334536 | 2.23 MiB | a6f594c56e23305a8f5a4229f7b8b9db22140e2de3781f9e8ba157442e7aa2e3 | .glb |
| cmu-batch2/out/cmu_88_03_misc.glb | 1326588 | 1.27 MiB | 056802cddcfcb16e7fa9b6ef435e19bdba20be799cb2c0184a09e6997cd967ab | .glb |
| cmu-batch2/out/cmu_88_05_misc.glb | 1190988 | 1.14 MiB | 7017b41afa5e68c219abd378d4a46a9be2c47fa88e88cb90ba3cf5f61eaa2e04 | .glb |
| cmu-batch2/out/cmu_88_07_misc.glb | 1196180 | 1.14 MiB | 19fa4ba0e90f998ded610d8bfdd1029d336ebbdbbabfb17b038d11637eaac1d6 | .glb |
| cmu-batch2/out/cmu_88_08_misc.glb | 1282176 | 1.22 MiB | c32e4e8c8fef1ed4512cb7006dada5b5a0c5095ce1c1fd21fcc4d4843452b02b | .glb |
| cmu-batch2/out/cmu_88_09_misc.glb | 1339612 | 1.28 MiB | 1a927bb5a7ef2b74d44bc0853f03ae9bb36e165c4189b096d5a33fb61b285a9d | .glb |
| cmu-batch2/out/cmu_88_10_misc.glb | 1399684 | 1.33 MiB | bf7a11d04e150f61bdc9e1e4cd8b9f1c64ae44bf5a31d47fb91932b37e619ef3 | .glb |
| cmu-batch2/out/cmu_88_11_jump.glb | 2152256 | 2.05 MiB | 84071eb80372b16de845fb85b590ee3143cc9289bffd47af06c2163d41dd94c9 | .glb |
| cmu-batch2/out/cmu_89_01_misc.glb | 2290252 | 2.18 MiB | af199288fdfaa659d9ecbb927a8af1c73998a5411e44ccdfe37e6ddaffe6e0ec | .glb |
| cmu-batch2/out/cmu_89_02_misc.glb | 1248276 | 1.19 MiB | b85b198c73fa26dab5c3dcb0a0a673111fab514daf433db280f0ebb7afa721f8 | .glb |
| cmu-batch2/out/cmu_89_03_misc.glb | 1271776 | 1.21 MiB | 0a8420df8c0a7ff00705bbc158b5848604c85965644451231da7c4a5e956684c | .glb |
| cmu-batch2/out/cmu_89_04_misc.glb | 2342348 | 2.23 MiB | 82558d004bb112b24600e6ae79eaa776aa2127d3a43ca87d2ea6689071f7546a | .glb |
| cmu-batch2/out/cmu_89_06_misc.glb | 2282440 | 2.18 MiB | 5d4eb9bcd9e632ba05425f6be6d7055b8b2a7ae1d21edbb2227777d1210b31fb | .glb |
| cmu-batch2/out/cmu_90_01_misc.glb | 1608016 | 1.53 MiB | b7d6f7b7546384e5cedce89b61d90f5a7b9384aad393c834aee5bbf6f28404d0 | .glb |
| cmu-batch2/out/cmu_90_02_misc.glb | 1602796 | 1.53 MiB | 77c85207dfa2ef2d76c5a9918188956cc5c7e87fb9ec3f76e7afe3048ccccde3 | .glb |
| cmu-batch2/out/cmu_90_03_misc.glb | 1670512 | 1.59 MiB | 9ce5ac3b0f7c91403fbdd9da4113baa438a9662707a761e2042fc6b9638aa156 | .glb |
| cmu-batch2/out/cmu_90_04_misc.glb | 1550728 | 1.48 MiB | b7720a60105f6f77a138e468f4bde8e258eaa88c2d612e05c85e2170448af4a0 | .glb |
| cmu-batch2/out/cmu_90_06_kick.glb | 1501240 | 1.43 MiB | 53f55c2a1061ef3541671aa02d82bc0abac8ae6bdb553b081f60daf45826b1fc | .glb |
| cmu-batch2/out/cmu_90_07_kick.glb | 1678324 | 1.60 MiB | 726e5e9017e6b36fe0638e7cd31556915ddad2a00027d25864f6cfe901329c2f | .glb |
| cmu-batch2/out/cmu_90_08_misc.glb | 1313556 | 1.25 MiB | c0d81b8059946abfea94752a0db447c8361bfb3ed910132eb365f8f28504d9a3 | .glb |
| cmu-batch2/out/cmu_90_09_misc.glb | 1292608 | 1.23 MiB | 33cc9eb3783dc24221decbca5d1f060e320675bc03b7f26edd7bc24689f3943d | .glb |
| cmu-batch2/out/cmu_90_10_misc.glb | 1096564 | 1.05 MiB | 763d01c73b438dad43ef49cff791a9d047721a1e51bfd86054a959497851bde3 | .glb |
| cmu-batch2/out/cmu_90_11_misc.glb | 1211804 | 1.16 MiB | 41e436471828f70715156a0f7ef38634ae82f9fbad6cc287b95becb9f21d2469 | .glb |
| cmu-batch2/out/cmu_90_14_misc.glb | 1641852 | 1.57 MiB | 23a70467753dcb368a087ea260e616ff269b656172ad9e80cc86996d4deeb2ea | .glb |
| cmu-batch2/out/cmu_90_15_misc.glb | 1868404 | 1.78 MiB | 5638f35721ae6680c43a27a52129b4b66a979a4ce2dac163857b8aa432beff24 | .glb |
| cmu-batch2/out/cmu_90_17_fall.glb | 1488232 | 1.42 MiB | 80617944dd63a57ac39be50b2f4930fb2c7b15151f23377b0eb3f54a3fd55988 | .glb |
| cmu-batch2/out/cmu_90_18_fall.glb | 1352812 | 1.29 MiB | ad2637071d949d0d280c42f9db4d812314a97a8d594a2c6eafb6546fe4a754d9 | .glb |
| cmu-batch2/out/cmu_90_19_misc.glb | 1772072 | 1.69 MiB | 875e645164f33bff43dac98e41365b48604180177e0cbfbbbb6fbef8ee6c678a | .glb |
| cmu-batch2/out/cmu_90_20_misc.glb | 2253812 | 2.15 MiB | 53beac803764bfe7bef9c178001b91431b9e4de9803817e4b04d8427f743acd3 | .glb |
| cmu-batch2/out/cmu_90_21_misc.glb | 1977772 | 1.89 MiB | 38239de32b7be2c5f1c17781e3da5f8f60780ac5a48a4465e501f3f260ae08ba | .glb |
| cmu-batch2/out/cmu_90_22_walk.glb | 1545520 | 1.47 MiB | 1ba29df46c902eaaf6ec0878ae1d1813deae511739a31056707a328f3d36bf1d | .glb |
| cmu-batch2/out/cmu_90_23_walk.glb | 1868404 | 1.78 MiB | b4f24a07d19967dace2ddcba2850baf7aee176cbc24b36cbf7efb791579cacae | .glb |
| cmu-batch2/out/cmu_90_24_misc.glb | 1608016 | 1.53 MiB | 7fd6b4b7d4b443fb1bb2a9ddccb6abf533b49205761b16d71f9d34649f6ce336 | .glb |
| cmu-batch2/out/cmu_90_25_walk.glb | 1920500 | 1.83 MiB | 764b807a2c34cbe1f74112061ba5fd0629ba4dfcaf29041a00c3f8006f707c91 | .glb |
| cmu-batch2/out/cmu_90_26_walk.glb | 2027264 | 1.93 MiB | 5dc89d69fc0cbcdddea4c7e15cd7191ec04979882d25b7d6d832a8a0739400c1 | .glb |
| cmu-batch2/out/cmu_90_27_walk.glb | 1891840 | 1.80 MiB | 7ecfa646a66885ad5ee4b35ae1e09d35bbb669ffc935065549b8c370ea24452e | .glb |
| cmu-batch2/out/cmu_90_28_dance.glb | 1597600 | 1.52 MiB | 99e331bb1f569e91cd2d2e20615559b6397d864a94ebdf6e717039ed881c2ee6 | .glb |
| cmu-batch2/out/cmu_90_29_misc.glb | 2061116 | 1.97 MiB | d3abd3cae23c3aed08b0901a0930152ca355c0f50a58a031f4213f1919ecbe7e | .glb |
| cmu-batch2/out/cmu_90_30_dance.glb | 2027264 | 1.93 MiB | 478eda097230e1c0b7d6ed842907e1d14cc5f46254f71dbf78ed3bf7c2215fd7 | .glb |
| cmu-batch2/out/cmu_90_31_dance.glb | 1733008 | 1.65 MiB | 8d619391a4a9301ab59948a61b38fc901cab0b4179665f0002852304a21bf396 | .glb |
| cmu-batch2/out/cmu_90_32_walk.glb | 1566352 | 1.49 MiB | 9ed55b98491d9a23f7aef0e7855e5a799149b240a7545bd4c3bdf840ac34532e | .glb |
| cmu-batch2/out/cmu_90_33_misc.glb | 1678324 | 1.60 MiB | 015d0c0758cc2913b89276e46564cc4e4eb9167cb7543d366901e2d22db20aff | .glb |
| cmu-batch2/out/cmu_90_34_misc.glb | 1641852 | 1.57 MiB | f8b11603e53ab879ec91d9f10a40f746dd38dd54435ddac160042dc55d0aa19e | .glb |
| cmu-batch2/out/cmu_90_35_misc.glb | 1548112 | 1.48 MiB | 97077ea0691feaba0d7ace324f0f0f1dd829a56ca337132a70c05d31f65365f3 | .glb |
| cmu-batch2/out/cmu_90_36_misc.glb | 1522084 | 1.45 MiB | d8fcd16d0d4b1e6ae4b0ff1388ffddc8267e9ccf6de88655cbfcac62ad84f196 | .glb |
| cmu-batch2/out/cmu_91_01_walk.glb | 2282440 | 2.18 MiB | 95d6fa98da9a09158424bed2378f702db92d2908c20e4a993d7dd2dbe691842d | .glb |
| cmu-batch2/out/cmu_91_02_walk.glb | 2232980 | 2.13 MiB | 652190984107aedf76bf1b043199008602871103b21c3cd5855ae421668f60e3 | .glb |
| cmu-batch2/out/cmu_91_03_walk.glb | 2308496 | 2.20 MiB | 5412c4e665f0014382bd5c807cd64c1639a5ec8e688582beb1f551c101f847ca | .glb |
| cmu-batch2/out/cmu_91_04_walk.glb | 2222564 | 2.12 MiB | ff9de528d8580da04c8fc34d9f67564c4bc5ff3c1f5df2e2bb347981a3d2fc99 | .glb |
| cmu-batch2/out/cmu_91_05_walk.glb | 2266816 | 2.16 MiB | 89c7ff0eddf3a6f45de6c53fa6b543bb298e37bc1b884079f8be46197ca39228 | .glb |
| cmu-batch2/out/cmu_91_06_misc.glb | 1183176 | 1.13 MiB | 95fafa6fa1e3f70f9f3d2532d186f5ef7f724fdb5a72ce67e4b4cb3d2c5ae97a | .glb |
| cmu-batch2/out/cmu_91_07_misc.glb | 2217356 | 2.11 MiB | 7b11bb3f8c651593f05724a26a3ffebecd66790132be9c14ddbb354c0da17f01 | .glb |
| cmu-batch2/out/cmu_91_08_misc.glb | 2246000 | 2.14 MiB | c832b131c09a3671b337c806a19fc644c3f6d40ad2b011534f74891ae134aaef | .glb |
| cmu-batch2/out/cmu_91_09_walk.glb | 2269436 | 2.16 MiB | 1e5b7138c31dce25df3fb961eb04d2be26efe1c44820661eb385cecb679351b8 | .glb |
| cmu-batch2/out/cmu_91_10_walk.glb | 2277248 | 2.17 MiB | ad30166ad79a4e7af27b115da2d21d6f03011b2dbc9d0910cf1788d72b2feaa2 | .glb |
| cmu-batch2/out/cmu_91_11_walk.glb | 2308496 | 2.20 MiB | f555f0422e83fa98a9c6ed01b769e6c0c67f3bb4873d4cc269251bf86d615a9f | .glb |
| cmu-batch2/out/cmu_91_12_walk.glb | 2253812 | 2.15 MiB | 710fd0f05aa6197710315c8d663d547bf5e68d6576c9c5e508ed8903e397fb2a | .glb |
| cmu-batch2/out/cmu_91_13_walk.glb | 2196508 | 2.09 MiB | 780133c6a874e15ab97e501a8e9339959a0c5f92e28035799d63d5bd62335121 | .glb |
| cmu-batch2/out/cmu_91_14_walk.glb | 2298064 | 2.19 MiB | 89376d5694c86a074c3fbcdebbb3ed0c6cddfe06bc34b1990759fad2d7661490 | .glb |
| cmu-batch2/out/cmu_91_15_walk.glb | 2246000 | 2.14 MiB | 1168e143366741f55fbd6a8864cea9009699ab8ba58e247e76ce16fd7d171e36 | .glb |
| cmu-batch2/out/cmu_91_16_misc.glb | 2326724 | 2.22 MiB | 296711410b26988de738fdb53dea649d647f6668553dd82ed810703b6d255d96 | .glb |
| cmu-batch2/out/cmu_91_17_walk.glb | 2084552 | 1.99 MiB | 5360a5c0fd5664b903e4decc7d7c3e9083e3f494a1be16aae21535ff704947ab | .glb |
| cmu-batch2/out/cmu_91_18_walk.glb | 2191316 | 2.09 MiB | 3d0b9211035dc0b3de583b81fe9bc531912b3026363639ef8547ef2e2f39fd7c | .glb |
| cmu-batch2/out/cmu_91_19_walk.glb | 2321500 | 2.21 MiB | b99861f6232d50f21f5a21007eb51fd88f8304752f63f81518e6d9d031d5fa74 | .glb |
| cmu-batch2/out/cmu_91_20_walk.glb | 2300684 | 2.19 MiB | 41aa5202fbadd206ab7449a1415f9100eaea5fad76f76f5ce2a83703b107cc51 | .glb |
| cmu-batch2/out/cmu_91_21_walk.glb | 2214752 | 2.11 MiB | 2c1a97bad950fd7ddf0929c01bd5d29cbf520fa2001c1529a9a6f003f1aea0c0 | .glb |
| cmu-batch2/out/cmu_91_22_walk.glb | 2191316 | 2.09 MiB | 84b281f8a0ddf6b79201f2f1bb3f5fd07f572f45980317a2ad7d7105b107630a | .glb |
| cmu-batch2/out/cmu_91_23_walk.glb | 2253812 | 2.15 MiB | ec285c0b969af3f8be6fe333ba1a8333afb61e1ef0cee11f5bc50275c5ebe55b | .glb |
| cmu-batch2/out/cmu_91_24_walk.glb | 2334536 | 2.23 MiB | 716aa3b573733142da8ad4b0018087daffdc0f70de5ad0d998011998691bf8fa | .glb |
| cmu-batch2/out/cmu_91_25_walk.glb | 2261624 | 2.16 MiB | 940fb70eb72ad303aa170e836b60c4247d6c8d91a4630bfa4d5322759a28379b | .glb |
| cmu-batch2/out/cmu_91_26_walk.glb | 2180884 | 2.08 MiB | bbec7fc01275d02005315cca81e6e59758829bc566e1cef60dd45ca8cce14c2b | .glb |
| cmu-batch2/out/cmu_91_27_walk.glb | 2173072 | 2.07 MiB | 42cea834fb46bf27b7400198c09796fd5528f8d063bc6aec3ac42d70098158bb | .glb |
| cmu-batch2/out/cmu_91_28_walk.glb | 2326724 | 2.22 MiB | 6e0612b70733b7083912f61358f79d46b99447ef93df2b67eb859f97724e7ee9 | .glb |
| cmu-batch2/out/cmu_91_29_walk.glb | 2230376 | 2.13 MiB | 21080a11080a562e0f7f8ff0cc25301f72b59cf25e6899314de5222107f8ac86 | .glb |
| cmu-batch2/out/cmu_91_30_walk.glb | 2264228 | 2.16 MiB | ebb381436f56bbce0122bf32ea1ae7d98bcb0e6c0fca427ca7294a7d918b4b92 | .glb |
| cmu-batch2/out/cmu_91_31_walk.glb | 2134012 | 2.04 MiB | 4d2d9577c14fda7cfeb331e76c46aeadf5a00bf388497c6f977da65cb9736384 | .glb |
| cmu-batch2/out/cmu_91_32_walk.glb | 2308496 | 2.20 MiB | 09c2fcee1dd985ddab4dade9c415e7977ed8d2dceef156bef43b549ecc673437 | .glb |
| cmu-batch2/out/cmu_91_33_walk.glb | 2266816 | 2.16 MiB | 47ce3b36623bc1acb89d55354bfd4904ec6cad6549829bb18267e4f1104cfce3 | .glb |
| cmu-batch2/out/cmu_91_34_walk.glb | 2246000 | 2.14 MiB | 79a37340d7272f5229392b52b24c4fe0caaf4cc46e88f6ed89c018bf7f32e4f9 | .glb |
| cmu-batch2/out/cmu_91_35_walk.glb | 2230376 | 2.13 MiB | 0346f1e3b48b5410c1d245a3329273af46f8ffb60741319ca08fe97fc9355132 | .glb |
| cmu-batch2/out/cmu_91_36_walk.glb | 1673104 | 1.60 MiB | 6928ed5d045210110ea9e12ec0871b3da962b132088427a14594c09f3868d774 | .glb |
| cmu-batch2/out/cmu_91_37_misc.glb | 1300420 | 1.24 MiB | cf81c7a3714f8e10e1c58c1bcecacce813458b3b54836ca728b61c8d74891c37 | .glb |
| cmu-batch2/out/cmu_91_38_misc.glb | 1394492 | 1.33 MiB | 3506ff0dcfb636cc4298de9121fbf0f7bd46bbe573ce28ba5193705a286cd877 | .glb |
| cmu-batch2/out/cmu_91_39_jump.glb | 1386680 | 1.32 MiB | 9b5598d0ef00a868248bc2c0290b66493a165b59a582527720b39caf80482976 | .glb |
| cmu-batch2/out/cmu_91_40_jump.glb | 1399684 | 1.33 MiB | abf1208bfd0d953005aee868d409d79004777182980d9482a4cdd3da140441ad | .glb |
| cmu-batch2/out/cmu_91_41_jump.glb | 1423120 | 1.36 MiB | 9e0650b441a084b609f51db45882c637bda5f57c938b51bbecdfc48a0cb8a8f2 | .glb |
| cmu-batch2/out/cmu_91_42_jump.glb | 1459588 | 1.39 MiB | 2e3989227fe9d2d9745da307699e563791cc49bb6c0d8a0eb0078ce2a994fc11 | .glb |
| cmu-batch2/out/cmu_91_43_jump.glb | 1243052 | 1.19 MiB | 8d16d4c03bb9682ae8d8477123b6ea768c22ef194346b54c8731b2e0a2042b9a | .glb |
| cmu-batch2/out/cmu_91_44_jump.glb | 1316176 | 1.26 MiB | caa3d3eae73227464ef5b25a1e2f75bbda23c125744bf7733b391d7ff424e0d2 | .glb |
| cmu-batch2/out/cmu_91_45_jump.glb | 1336992 | 1.28 MiB | baebc19412310ecf93eb6ca22b2630532218a4b4856536cd0233a60c88473716 | .glb |
| cmu-batch2/out/cmu_91_46_jump.glb | 1305612 | 1.25 MiB | 64c17b666d8785c2cc6d24a13f872b9703931a48baca9e1067075694c6c59acf | .glb |
| cmu-batch2/out/cmu_91_47_jump.glb | 1399684 | 1.33 MiB | 732b9b7cb858a095172a07b1d792c4dc3a5cd6e3011d8bc735fe1c6f79914f68 | .glb |
| cmu-batch2/out/cmu_91_48_jump.glb | 1381472 | 1.32 MiB | b463219730ba3a6af9285060a8a3b7e8feb02cf813da114fdd00f736e697208e | .glb |
| cmu-batch2/out/cmu_91_49_jump.glb | 1410112 | 1.34 MiB | c71e9e9bc85bf4dac7bc736566f451f6b4358694c5b63156f4c9aa8314c4ea6f | .glb |
| cmu-batch2/out/cmu_91_50_jump.glb | 1527292 | 1.46 MiB | fa8a2e534861dea4fe8ef0f6846e8586d4082b40231ae5d01278a777a6b6ef59 | .glb |
| cmu-batch2/out/cmu_91_51_jump.glb | 1410112 | 1.34 MiB | f77e08ed980f58782fcf7c3356143852fc89992de7267a494ef901f67a7f70bf | .glb |
| cmu-batch2/out/cmu_91_52_jump.glb | 1425736 | 1.36 MiB | 451f632c4e879f7ad60115843795cbcbc48f5aa77602ba1950493e5b73e20304 | .glb |
| cmu-batch2/out/cmu_91_53_jump.glb | 1456984 | 1.39 MiB | 409f08aa56a7faf4655bd976bba9aa3a19c1eccf68f891ad8dd0dd21eed01f98 | .glb |
| cmu-batch2/out/cmu_91_54_misc.glb | 1537708 | 1.47 MiB | 9c29beca62ed8efdbec9e1b8cd982173405744c6d004a82931ea8aa96792490e | .glb |
| cmu-batch2/out/cmu_91_55_misc.glb | 1399684 | 1.33 MiB | 96db3fad4041cc3d828d976d3a8fb66acc2f665f76d3840bd43bea36bd622b9b | .glb |
| cmu-batch2/out/cmu_91_56_misc.glb | 1420528 | 1.35 MiB | ebbdb58e493ffe0c012687a17591dfe05214595807265a402add3305c664426c | .glb |
| cmu-batch2/out/cmu_91_57_walk.glb | 1860592 | 1.77 MiB | c9d476a0ebd7c0d5b577eeb1f8f8f8753dd16a3a80e8ddcc3c31fbeefdc29b1e | .glb |
| cmu-batch2/out/cmu_91_58_misc.glb | 1415308 | 1.35 MiB | 5b8c8fb1b3e67ef63ca7edca7adbd04c5998bcdf57ed20ea77557b052e01f4ed | .glb |
| cmu-batch2/out/cmu_91_60_misc.glb | 1334400 | 1.27 MiB | ad1bb770aea6668c6dd614bfee004866ee6d19a63f7517a1e0d3a1423904ec2f | .glb |
| cmu-batch2/out/cmu_91_61_misc.glb | 1331796 | 1.27 MiB | 2299154a6e3a4f49f88f19ba9a721b3f8e612799f507962e16d949071e14bc53 | .glb |
| cmu-batch2/out/cmu_91_62_walk.glb | 2298064 | 2.19 MiB | 314532822a2ef5f9f9f6ee8742e42e4d82ea3b2407789c8d260d2da9b8d6b6ff | .glb |
| cmu-batch2/out/cmu_93_01_misc.glb | 1107268 | 1.06 MiB | d413ec72ee906677b606d5ae5a87a930f457f4d656ed93d704f1221f9f411118 | .glb |
| cmu-batch2/out/cmu_93_02_misc.glb | 2066324 | 1.97 MiB | d971edd888d11ccf8b1ce75f10d0bdb9eb62672ec7f8abe7598d156cca905bf8 | .glb |
| cmu-batch2/out/cmu_93_03_dance.glb | 1384060 | 1.32 MiB | 29aeb6b6aafb532d53b5c73374aa3b328a3118afba6fd7484253e232883a4ed5 | .glb |
| cmu-batch2/out/cmu_93_04_dance.glb | 1425736 | 1.36 MiB | fe25ba31c440ecc37fac93b7301db297b422d72a2b75e2c3cbeceeec11984fab | .glb |
| cmu-batch2/out/cmu_93_05_dance.glb | 1451776 | 1.38 MiB | 7e13d4c53e8fd49e09f859ac0754b685d8694267130e98b40f1b5d3c2c144d00 | .glb |
| cmu-batch2/out/cmu_93_06_jump.glb | 1358036 | 1.30 MiB | a11740922e0b76656e9d8b07c888049c055c1aea9b42f316d6fbf61577e8ef01 | .glb |
| cmu-batch2/out/cmu_93_07_walk.glb | 1248276 | 1.19 MiB | 259f56fe246ee360d26dc7d4d2a647a363972554161198e4539b46348b833e2c | .glb |
| cmu-batch2/out/cmu_93_08_dance.glb | 1456984 | 1.39 MiB | 1a85c97a100feec4a460a35e7f3d4ca2067d62bbad3baa4f6f80d745ae165600 | .glb |
| cmu-batch2/out/cmu_94_01_dance.glb | 2269436 | 2.16 MiB | 7064d437fe9f7318ed258c2bf566bcbcaff27c5fef68dc73cd60bb36407f207e | .glb |
| cmu-batch2/out/cmu_94_02_dance.glb | 2339744 | 2.23 MiB | 69866f87f2817044111dd8536d34c228f31adcdf4719dd52a8e48e8a7a3c24e2 | .glb |
| cmu-batch2/out/cmu_94_03_dance.glb | 2311100 | 2.20 MiB | 62cdbfa0729c8f515485af15c6a19b33530769d2ea35b7109872ab15c37c0e05 | .glb |
| cmu-batch2/out/cmu_94_04_dance.glb | 2264228 | 2.16 MiB | 08989f61ca6f089e4c749dbfb5bf0d9fdc49f01fc6395492d77c217c19c6f9e0 | .glb |
| cmu-batch2/out/cmu_94_05_dance.glb | 2344936 | 2.24 MiB | 568b2c1e1798c3d3766f8df351f3c5c220e89d22d39c21f713dfab05df890262 | .glb |
| cmu-batch2/out/cmu_94_06_dance.glb | 2186108 | 2.08 MiB | 17ac1eac666805193830473567e958699bf5032843d48c40acbd31f7334256ea | .glb |
| cmu-batch2/out/cmu_94_07_dance.glb | 2300684 | 2.19 MiB | 9cda3ad85caf9262bf5d891e3a9e1a10eb7f1eb7768ad2612cb0adb36b915089 | .glb |
| cmu-batch2/out/cmu_94_08_dance.glb | 2287664 | 2.18 MiB | a6d3b3d148d2e3e4f1961a52a44a96d6df72b57a54570824a42d5ba1db45ecda | .glb |
| cmu-batch2/out/cmu_94_09_dance.glb | 2246000 | 2.14 MiB | 03c947a09cbc2100ff6d2375479290df064a4bbf5090503b0d8402f6a7b82ff1 | .glb |
| cmu-batch2/out/cmu_94_10_dance.glb | 2219944 | 2.12 MiB | 1174e14dac4e20df71804d5f17a94aff030f4f55db5306a09e07407e6e2a6478 | .glb |
| cmu-batch2/out/cmu_94_11_dance.glb | 2235568 | 2.13 MiB | 17f6edd4f05aa07fad749d714e66e1d298bc706e9a3dd579859db67d43d87248 | .glb |
| cmu-batch2/out/cmu_94_12_dance.glb | 2266816 | 2.16 MiB | ac7561f21317dba445e9658c725f2078661cb71c6b96a65be560c97f04c45f29 | .glb |
| cmu-batch2/out/cmu_94_13_dance.glb | 2134012 | 2.04 MiB | 01bdb86be4537526b4a49969a2f63116653c340b8fe270458c3808781ba0f12a | .glb |
| cmu-batch2/out/cmu_94_14_dance.glb | 2209544 | 2.11 MiB | 6e85e3a0bab7334adc3f2649b9edb7a4f59d52d65c86b8a00bc080d28ebca468 | .glb |
| cmu-batch2/out/cmu_94_15_dance.glb | 2246000 | 2.14 MiB | 1edc6bbe2e33384108a8e183a1743c036c67f9f6c085b235dbd371f5176c089f | .glb |
| cmu-batch2/out/cmu_94_16_dance.glb | 2152256 | 2.05 MiB | 13ec62ec9aa89454fe8a32cd0c8d8aa19e6143d275d0520cdeb63634b52e56d6 | .glb |

### 1.4 cmu-batch1/ — 364 files, 277485972 bytes (264.63 MiB)

Largest 15 files:

| path | size (bytes) | size | sha256 | notes |
|---|---:|---|---|---|
| cmu-batch1/bvh/135_01.bvh | 4676830 | 4.46 MiB |  |  |
| cmu-batch1/bvh/14_01.bvh | 4227101 | 4.03 MiB |  |  |
| cmu-batch1/bvh/144_33.bvh | 3773531 | 3.60 MiB |  |  |
| cmu-batch1/bvh/13_17.bvh | 3675245 | 3.50 MiB |  |  |
| cmu-batch1/bvh/144_34.bvh | 3523295 | 3.36 MiB |  |  |
| cmu-batch1/bvh/86_01.bvh | 3483160 | 3.32 MiB |  |  |
| cmu-batch1/cmu_135_01_contact.glb | 2321504 | 2.21 MiB | 2b4accf8085e7c77af1578d082c6729d799eead0a7ed3856e241991039a2ab22 | hashed (archive/model type) |
| cmu-batch1/cmu_144_34_walk.glb | 2316308 | 2.21 MiB | 45150356af3b3dce1c5c90b9a49a788e79990ee7522a0058273a8ebef0876db6 | hashed (archive/model type) |
| cmu-batch1/cmu_14_01_contact.glb | 2311100 | 2.20 MiB | 3e199284ae8f54a81ecbdb4e0c9a312a2f06130316d4e8a9edf5a383e9c88524 | hashed (archive/model type) |
| cmu-batch1/cmu_86_01_punch.glb | 2287664 | 2.18 MiB | b4818551281b2dd7dc007dcbc5a4d15be657e931b8dd682320a2717e3e5698b4 | hashed (archive/model type) |
| cmu-batch1/cmu_144_33_walk.glb | 2282444 | 2.18 MiB | 8878bd8c5048e5d3fab6cc999bc15c4db026f266f30af0058e46409cdf9f7684 | hashed (archive/model type) |
| cmu-batch1/cmu_144_20_punch.glb | 2277248 | 2.17 MiB | d6cea545c85735c7646c7b81ab8a70a881491fb79d2e690786f379001a2be7ff | hashed (archive/model type) |
| cmu-batch1/cmu_13_17_punch.glb | 2240792 | 2.14 MiB | d1b17e1e98c13133e187580f9894865225c42d512a76efc4cee85dfa7f4ceef5 | hashed (archive/model type) |
| cmu-batch1/bvh/139_28.bvh | 2235587 | 2.13 MiB |  |  |
| cmu-batch1/cmu_135_09_contact.glb | 2214752 | 2.11 MiB | 56ed965cd57fea69483f799bfe3863adfeb91c1c0785490deb261d90f9492b1b | hashed (archive/model type) |

BVH: **114 files, 89742539 bytes (85.59 MiB) total**. Sample hashes (first 3 sorted):

| path | size (bytes) | size | sha256 | notes |
|---|---:|---|---|---|
| cmu-batch1/bvh/02_01.bvh | 260091 | 254.00 KiB | cf56db43157acc3d200b3d4215523f54d354a8926bea67e1f6c8031bd335ba7e | BVH sample (of 114) |
| cmu-batch1/bvh/102_11.bvh | 137861 | 134.63 KiB | 7aebb0abe9f64efebc1afafa5a5c97f184e886bfaa5f9e8c42aaa4407615bb2d | BVH sample (of 114) |
| cmu-batch1/bvh/102_22.bvh | 191463 | 186.98 KiB | 95b5e412ce55e1d729233ac2f1d0f265cfefee083c1d2dfd99bddef490bdf853 | BVH sample (of 114) |

All archive/model-type files (.zip/.rar/.7z/.blend/.glb/.fbx): **114 files** hashed:

| path | size (bytes) | size | sha256 | notes |
|---|---:|---|---|---|
| cmu-batch1/cmu_02_01_walk.glb | 1318780 | 1.26 MiB | e573971c2a8be73348d42f8d780387bc922432949b48d2cea9af422b5440ddc9 | .glb |
| cmu-batch1/cmu_102_11_sport.glb | 1209216 | 1.15 MiB | 468483de197ab4cd80bab31126c830be90351d5d3d2b262101691f309605036c | .glb |
| cmu-batch1/cmu_102_22_sport.glb | 1256152 | 1.20 MiB | 5be845bf257edf7a65920b1ef3c5a997087b06dc131756ab8319a698197abb14 | .glb |
| cmu-batch1/cmu_102_29_sport.glb | 1615832 | 1.54 MiB | 29ff7428c4d2b06d30b55f6ec1a4d9f939369cfce5e745139445d2e8ec597855 | .glb |
| cmu-batch1/cmu_103_03_dance.glb | 1384060 | 1.32 MiB | f0bcc784384e85daebb8cbaa93d6d3896b0b04a1f9b1c3682619fbc864e2ff67 | .glb |
| cmu-batch1/cmu_103_08_dance.glb | 1456988 | 1.39 MiB | 49fd2ec6dab01115ef2a047cedbdb376a2412cf5c737f0f2d2e0f314ff1cd213 | .glb |
| cmu-batch1/cmu_104_13_fall.glb | 1454368 | 1.39 MiB | 61f0f976f96d96c1a19c99cbd3d2deb86a15cedc5c5a383b221673104a18819a | .glb |
| cmu-batch1/cmu_105_59_fall.glb | 1297804 | 1.24 MiB | a6c96e3c216eda6ae5078e55fb009878c303de77264cdb8b64a795089bede6ab | .glb |
| cmu-batch1/cmu_10_01_kick.glb | 1615828 | 1.54 MiB | 39be63616617dac414e55d9d0562ede3cf4f6dd0f67c40cf9b9c153a722dc408 | .glb |
| cmu-batch1/cmu_10_02_kick.glb | 1480420 | 1.41 MiB | 05b8ad2a377b4fc58cf9e691d626e7bb0f8f5f842c854351ffba4dd3f74c081d | .glb |
| cmu-batch1/cmu_10_03_kick.glb | 1331796 | 1.27 MiB | c2c4813741feff7357a221638d3ecb62d9d4386f49fc4c68c7069a997d4337d8 | .glb |
| cmu-batch1/cmu_10_05_kick.glb | 1378868 | 1.31 MiB | 90a60f9fd62363f84a7c62c2306fd45c8ccbcaa3301dc2561f9597be9db9772e | .glb |
| cmu-batch1/cmu_10_06_kick.glb | 1467400 | 1.40 MiB | 0ebacfac4cc16ea982099c955605b3badf3798e84d8f97f2fbc62fd7751eca3b | .glb |
| cmu-batch1/cmu_111_05_dance.glb | 1699160 | 1.62 MiB | cc29349ecf91daa3c42be85795c8b97b44eb2fc33e1a38ae7ce739fd77143309 | .glb |
| cmu-batch1/cmu_111_19_punch.glb | 1761656 | 1.68 MiB | 2e1398903014faedbbaf519237c877bd22cfc04b80414fea382d937d8ce6b315 | .glb |
| cmu-batch1/cmu_111_33_throw.glb | 2173076 | 2.07 MiB | 3e67e1b1fd5c284cf04de2e38738b867a23f8c2fd979b55fe1d8d26a7239e13a | .glb |
| cmu-batch1/cmu_113_04_dance.glb | 1727788 | 1.65 MiB | acf0488da9bb22f36b843cd3dc32812cc8415eebee734a832152c10f5b160e51 | .glb |
| cmu-batch1/cmu_113_13_punch.glb | 1969964 | 1.88 MiB | 702c07698aca28c335d980d74e0ad2a5adf2d61b1472660c748ae43b83d21bcd | .glb |
| cmu-batch1/cmu_113_24_throw.glb | 1813720 | 1.73 MiB | a0015be0eb79ff7de3026f7205506e07749eeff5abb1c93d1801f8dd1ec0bb99 | .glb |
| cmu-batch1/cmu_118_01_jump.glb | 1561148 | 1.49 MiB | c0e66f61ad8aa9ed86dfeaa42461c226cc35e442f74876e00868117f87a3abe8 | .glb |
| cmu-batch1/cmu_118_02_jump.glb | 1540300 | 1.47 MiB | 91da52c64bcf1282b377db1bf65099b9d22c876c8444d6425a9c0d2d2435620e | .glb |
| cmu-batch1/cmu_120_05_dance.glb | 1975184 | 1.88 MiB | 183526bd1c0972b54e37d843f05c4b7c85e3dfddcfdc00ddd51329300091a6ef | .glb |
| cmu-batch1/cmu_120_06_dance.glb | 2027264 | 1.93 MiB | 8a2376767bb098a39ce020a44afe0f3e3928fa7afa52580fc1919d53f9f567a6 | .glb |
| cmu-batch1/cmu_120_07_dance.glb | 1818944 | 1.73 MiB | 39988b1235b7fefd3e5e7bf3989e4020fc561307a942db779ea6e15242674c9d | .glb |
| cmu-batch1/cmu_124_01_throw.glb | 1514276 | 1.44 MiB | cb10ba298fd91fe768d1b2a84168e1a53afd8f91d031d1732de18a365632a812 | .glb |
| cmu-batch1/cmu_124_03_sport.glb | 1719976 | 1.64 MiB | de262982e2836d476a582ac5dd146b3ac8e1d5e1b70074820b8c89a1ee04af62 | .glb |
| cmu-batch1/cmu_124_04_throw.glb | 1568960 | 1.50 MiB | 96c2215e8708aed375803c17f04e536eabae81e2476c7c21f23aed66d0d1e7ed | .glb |
| cmu-batch1/cmu_124_05_sport.glb | 1608020 | 1.53 MiB | a71cbb0558779629287c1403d1fd5d70a08f9fabf17854a5b77aa74b7c350a09 | .glb |
| cmu-batch1/cmu_124_06_sport.glb | 1548112 | 1.48 MiB | b41a06cd771128c3e91169ac2c4c1fa9d1d747f9aab83865c3256b8f5b96c0ad | .glb |
| cmu-batch1/cmu_124_12_throw.glb | 2061116 | 1.97 MiB | ab49bedb2ff5506a0200a91b20cb6d7c79afe31d4ca1b12fe15e61e1fce8706d | .glb |
| cmu-batch1/cmu_127_03_run.glb | 1310968 | 1.25 MiB | 876b9bae738d3585a04551211c972af1f2eec36eed536eec5d16bb0b73ba44d3 | .glb |
| cmu-batch1/cmu_127_06_run.glb | 1206612 | 1.15 MiB | 708ffcfc00dbee1471332d1428dae6c825e6ce000a4fc166f23cab8bee1d61c8 | .glb |
| cmu-batch1/cmu_128_02_run.glb | 1203992 | 1.15 MiB | b89d9e2eb7d846c467deb02d575acf97da2ef4741586c995efff1a4187917340 | .glb |
| cmu-batch1/cmu_128_03_run.glb | 1201404 | 1.15 MiB | f4bc668e94e0bb3bfbad84922c4e50b6a0fc2ae1acfd60aef585320703d62be8 | .glb |
| cmu-batch1/cmu_128_05_run.glb | 1230048 | 1.17 MiB | ca3d97970ed984ae70e1882ebe0c9ad24067db5077ff0ba74a8cec09566cecab | .glb |
| cmu-batch1/cmu_133_03_jump.glb | 1915280 | 1.83 MiB | 3fe1c5fe0a9e21203a0af074c99bd067f9a87ae83a9b16c7db4b2a538c78b264 | .glb |
| cmu-batch1/cmu_133_04_jump.glb | 1605416 | 1.53 MiB | cc6cbb0c75af3f6881c6358198e0c19f2ccd1ff8cc15d7e2af8b5ffa8fe13c51 | .glb |
| cmu-batch1/cmu_133_05_jump.glb | 1730408 | 1.65 MiB | 1e8172866bba535ce5a833071e8d37fb5e053122235250decca64ef3482eeb6c | .glb |
| cmu-batch1/cmu_134_05_jump.glb | 1305616 | 1.25 MiB | 01800eb3242aef6cbb649433e650e93a42eb43807a6b0a9a9da3de9b4f282c34 | .glb |
| cmu-batch1/cmu_134_06_contact.glb | 1289992 | 1.23 MiB | 85a11d3e7017b5b94216596f5d8816fc9370dba01b03981429ae43d63a72bdd0 | .glb |
| cmu-batch1/cmu_135_01_contact.glb | 2321504 | 2.21 MiB | 2b4accf8085e7c77af1578d082c6729d799eead0a7ed3856e241991039a2ab22 | .glb |
| cmu-batch1/cmu_135_04_kick.glb | 1951748 | 1.86 MiB | 070394f6b3f53c18f9ec5345b4fc7a7f09ce053aeb118f49dceeec223e34fded | .glb |
| cmu-batch1/cmu_135_09_contact.glb | 2214752 | 2.11 MiB | 56ed965cd57fea69483f799bfe3863adfeb91c1c0785490deb261d90f9492b1b | .glb |
| cmu-batch1/cmu_137_04_walk.glb | 2105384 | 2.01 MiB | 05a5b7bfdcf8385d444a10749b152696cb7ef6bd707e46e0801b4660d0502eec | .glb |
| cmu-batch1/cmu_137_16_walk.glb | 2092364 | 2.00 MiB | b8280ec4129869c46bc0d4930d242788c842f83a10709ada51f44c2870920d8b | .glb |
| cmu-batch1/cmu_137_29_walk.glb | 1829344 | 1.74 MiB | 57d16d89b4091439d078df720f54b485fd671d73288c315b6bc94fe9b1fd8d3e | .glb |
| cmu-batch1/cmu_139_10_run.glb | 1545524 | 1.47 MiB | 864496dcca839e4a5b0212122f8705410a4cb16e9467e64bc35abd1a2dd5498a | .glb |
| cmu-batch1/cmu_139_11_run.glb | 1303024 | 1.24 MiB | e89857e9ec8417d3f52e4f549b990a96bbe495b82095d181741599df83d28851 | .glb |
| cmu-batch1/cmu_139_12_run.glb | 1733012 | 1.65 MiB | 59c5d307974411a02135962717776150d9cb522faed8aabc8fc0d4f78dba4998 | .glb |
| cmu-batch1/cmu_139_16_getup.glb | 1519484 | 1.45 MiB | 46049bbfa3a54a976a1ab79dc94396979be2dfd2e0b102e3673f41d120fb7d68 | .glb |
| cmu-batch1/cmu_139_17_getup.glb | 1563736 | 1.49 MiB | 71bbf6b065e257a3922e8a6ab231effbf6294b27ff0a780173100c995c92acd9 | .glb |
| cmu-batch1/cmu_139_18_getup.glb | 1652288 | 1.58 MiB | 892ec652da9267cf2add30c138c490a5de2beab3187866e825da1ffbd3f803fc | .glb |
| cmu-batch1/cmu_139_19_walk.glb | 1746032 | 1.67 MiB | 10481ae435f198e8e968a1d0a387d426bb46c4edf14a75dca32a68ab6d6fadcb | .glb |
| cmu-batch1/cmu_139_28_walk.glb | 2201732 | 2.10 MiB | a07e7633a106da71c668d55f1582f9119df409275b964c4b31934ba61c2d7314 | .glb |
| cmu-batch1/cmu_139_30_walk.glb | 1915280 | 1.83 MiB | 0fcff591138e16bbd4f0097cfb3a5b8dd081f5297efb7d467d7831accc8836f7 | .glb |
| cmu-batch1/cmu_13_17_punch.glb | 2240792 | 2.14 MiB | d1b17e1e98c13133e187580f9894865225c42d512a76efc4cee85dfa7f4ceef5 | .glb |
| cmu-batch1/cmu_140_01_getup.glb | 1636664 | 1.56 MiB | 9008d6f31c2cb2a52d56adbf2d61cb226b23896bd08c9d9a6bccb609481cd601 | .glb |
| cmu-batch1/cmu_140_02_getup.glb | 1704352 | 1.63 MiB | d33df2227d2bbb2388bce390aee8c8dfe8c51a3088d9bba573e4fb63d6876e7f | .glb |
| cmu-batch1/cmu_140_03_getup.glb | 1761656 | 1.68 MiB | 21e276665cdb6b923105f4b44a317291554987115b9d643087e35bb4c4dea461 | .glb |
| cmu-batch1/cmu_141_01_run.glb | 1144116 | 1.09 MiB | 36840738b2cbe4222ef0b76e899264e6bb6fbbe483ce5767cb49ac1a9dc46f91 | .glb |
| cmu-batch1/cmu_141_02_run.glb | 1167552 | 1.11 MiB | 42e59ed0fe8bec49a0cecdc69ce04f5254e1f4c7ea0ffb2cacaf093899140d8e | .glb |
| cmu-batch1/cmu_141_03_run.glb | 1245672 | 1.19 MiB | df298f04f8a3d96567a48c63fa484fdbc3316b1705e4e8bf5914f22fc3fdcd2f | .glb |
| cmu-batch1/cmu_141_04_jump.glb | 1451780 | 1.38 MiB | c93669b2fa893b4f98ca654c652bb6af7a136280f5f545e2fbf97735c54fc318 | .glb |
| cmu-batch1/cmu_141_05_jump.glb | 1245672 | 1.19 MiB | 0fb7d856db119d4a7f6688a4f3831f03bf523b78b970130060f3c8dedbf4186e | .glb |
| cmu-batch1/cmu_141_06_jump.glb | 1519484 | 1.45 MiB | f3ae81fd29f1f4352a8d34417f415b615ab456ddbfc04edf21d5b44a54462ebb | .glb |
| cmu-batch1/cmu_141_10_throw.glb | 1425740 | 1.36 MiB | 87deac968009d4f53bf561df3b70e8595b3cd67de3fc76158fd7b747d00764a9 | .glb |
| cmu-batch1/cmu_141_11_throw.glb | 1542920 | 1.47 MiB | 8f040b2cfdbfb993e8f86af372adfdb6f675e0a45d404f4c2d29294c9964e0c2 | .glb |
| cmu-batch1/cmu_141_12_dance.glb | 1464800 | 1.40 MiB | f50cd372525a611a894b4c9cc881f5325f10cf9776146a3b9f54cd5b7db3a247 | .glb |
| cmu-batch1/cmu_141_14_punch.glb | 1469992 | 1.40 MiB | 291759bb3ac11e5e01d950f5a5743fb2f9b85478db13bb0b52f5cea84ff632d3 | .glb |
| cmu-batch1/cmu_141_19_walk.glb | 1871024 | 1.78 MiB | 0b7a8f3350b73feae1a241261b546d5f7077b83e4eb2d6481b3e8bb198370bf5 | .glb |
| cmu-batch1/cmu_141_25_walk.glb | 1496048 | 1.43 MiB | ed81fdb7ce3bc14e4cf36c1326742909c07e0985e56dafd53b03d1fbe83fc36b | .glb |
| cmu-batch1/cmu_141_28_throw.glb | 1326592 | 1.27 MiB | 205cdfb7b13b567635a1c0cef3fd5b46d767518052328fbe4b6d34523b31daa2 | .glb |
| cmu-batch1/cmu_141_29_walk.glb | 1855400 | 1.77 MiB | b79b0b9ea19e8ca0ec027e21c3cea7ecb4815d59bfbf6d5a1fe71cc3fe052e8c | .glb |
| cmu-batch1/cmu_142_20_jump.glb | 2094956 | 2.00 MiB | 1933a76f8c2cf8d1d4d1512ce1237fc450d3267ae0e3b95f0242f5a97b6a5f61 | .glb |
| cmu-batch1/cmu_143_01_run.glb | 1159740 | 1.11 MiB | 8d07fd76a474828c2d052b26de0f1b2d2c74a6563b19f434c4e2bf5731057a68 | .glb |
| cmu-batch1/cmu_143_02_run.glb | 1230048 | 1.17 MiB | ca57876b0e08e5af77205df4f0fdc80534c44c99c4fd5771abcb717b30105199 | .glb |
| cmu-batch1/cmu_143_08_jump.glb | 1347424 | 1.29 MiB | 14ed62fe9512f3970d3b64d84353ee1d31c2d73b6d0838b8b2fe5cdc8ebaaa27 | .glb |
| cmu-batch1/cmu_143_09_jump.glb | 1449176 | 1.38 MiB | fc1c8b3fde261c38cc9b98fd023bba016a97066f2c067789c068788ef7ff3185 | .glb |
| cmu-batch1/cmu_143_18_getup.glb | 1584584 | 1.51 MiB | aad65a62b461cbda54b68f3e583ba185f00553c972a8bb87f168e9937d772251 | .glb |
| cmu-batch1/cmu_143_19_getup.glb | 1641856 | 1.57 MiB | c02d13df17618549d3587b34820ae86b1b832f746ca4ecb74f3fb10670892700 | .glb |
| cmu-batch1/cmu_143_20_throw.glb | 1519484 | 1.45 MiB | bbdfb26851fdcf75039e876647071cc16d5c390eda362524e6b4a5b0541e52b2 | .glb |
| cmu-batch1/cmu_143_22_throw.glb | 1805908 | 1.72 MiB | 4bf4f0f5d1f90565bcab088602a1f83a31d2a588f90ae3e6106faeba4553b824 | .glb |
| cmu-batch1/cmu_143_23_punch.glb | 1626232 | 1.55 MiB | b7f45219181e0b58e7d043971bca66414d601098bf328b287b316b107566c422 | .glb |
| cmu-batch1/cmu_143_24_kick.glb | 1748636 | 1.67 MiB | 2cc488d596a27a8936acc4864dd235052f16b4826d06f65433cf1b4d21900657 | .glb |
| cmu-batch1/cmu_143_31_jump.glb | 1371056 | 1.31 MiB | cee1f17220265e1ffab4eadc17b66f47b4dbf4be70b3d223e026b21e8f6854eb | .glb |
| cmu-batch1/cmu_143_32_walk.glb | 1602796 | 1.53 MiB | 807cf791dd624ba7eb953711498e6bebb3031fde322872b20a9f85a2c8dc5056 | .glb |
| cmu-batch1/cmu_143_34_dance.glb | 1605416 | 1.53 MiB | dc899d6ad8604b12dbcb350b5a8e756ca67685900bf019a14511a31416ea2490 | .glb |
| cmu-batch1/cmu_143_35_dance.glb | 1928312 | 1.84 MiB | 4d2450d06c9dc689470ba591103991faec116c1f4ff4a35ed2a1a9aca858a398 | .glb |
| cmu-batch1/cmu_143_38_walk.glb | 1951748 | 1.86 MiB | f24c9847dff985f3008640536aae9b116d1d323a893cc95a0f57380d0c10b57a | .glb |
| cmu-batch1/cmu_143_40_walk.glb | 1725200 | 1.65 MiB | e6d9c9700a34dda36ebbddf1dd00a5b1f5252f6654d3d41ffebf5768abff5bbe | .glb |
| cmu-batch1/cmu_143_42_run.glb | 1443968 | 1.38 MiB | 6f52065a0f73aa54a2dab46221baa92e59e1c3d945b6130791c499b4067fe1f9 | .glb |
| cmu-batch1/cmu_144_20_punch.glb | 2277248 | 2.17 MiB | d6cea545c85735c7646c7b81ab8a70a881491fb79d2e690786f379001a2be7ff | .glb |
| cmu-batch1/cmu_144_21_punch.glb | 2100176 | 2.00 MiB | c3b4705905edcdaf0cbcc6632e8f562bd6117203505c5a6f64804564145be536 | .glb |
| cmu-batch1/cmu_144_33_walk.glb | 2282444 | 2.18 MiB | 8878bd8c5048e5d3fab6cc999bc15c4db026f266f30af0058e46409cdf9f7684 | .glb |
| cmu-batch1/cmu_144_34_walk.glb | 2316308 | 2.21 MiB | 45150356af3b3dce1c5c90b9a49a788e79990ee7522a0058273a8ebef0876db6 | .glb |
| cmu-batch1/cmu_14_01_contact.glb | 2311100 | 2.20 MiB | 3e199284ae8f54a81ecbdb4e0c9a312a2f06130316d4e8a9edf5a383e9c88524 | .glb |
| cmu-batch1/cmu_22_12_fall.glb | 1292608 | 1.23 MiB | 071846a8847ab4d5f1fb944306c6d928df8c96d2f961b89ce8faf162058882ca | .glb |
| cmu-batch1/cmu_22_17_contact.glb | 1636660 | 1.56 MiB | 8bff1e7ba706bd218837c7aecfa81a07c3cd28b3735e169dcf2d13e64b1f5638 | .glb |
| cmu-batch1/cmu_23_12_fall.glb | 1292608 | 1.23 MiB | 5300955b848111c3f8b83da20a2e2d72034a0486703b0d64d4f08d8894d28a92 | .glb |
| cmu-batch1/cmu_23_17_contact.glb | 1636660 | 1.56 MiB | 83921a7e6c158a3a55e2f9e7dfd8eb5d8f07290cacaa0ec16bc971f0b3cbcc8a | .glb |
| cmu-batch1/cmu_79_08_contact.glb | 1384060 | 1.32 MiB | 716c9015ef65e58b72aff8a03ac8d4cc57e479058832d5da5c4d569d32a66684 | .glb |
| cmu-batch1/cmu_80_10_punch.glb | 1597600 | 1.52 MiB | addcfe23e4101a5ecbfaa0640ac5ba7e0e1e4441ca595965b0829b819bc0a054 | .glb |
| cmu-batch1/cmu_81_06_contact.glb | 1925708 | 1.84 MiB | 3a7e2330fb4991db46d3b1bdbeb04a4eb934186b92a5e6237b1ca098d6aaad72 | .glb |
| cmu-batch1/cmu_82_06_contact.glb | 1805908 | 1.72 MiB | a363f7528f14eb12aeae0b4ecbbcd88dcfcfaf9a46ff3fcde11f7a174934ae0b | .glb |
| cmu-batch1/cmu_85_07_fall.glb | 1719972 | 1.64 MiB | 4383d89133d08f924e19656415314e87d4cd8fdc1f96d49173f243baaa25e2da | .glb |
| cmu-batch1/cmu_86_01_punch.glb | 2287664 | 2.18 MiB | b4818551281b2dd7dc007dcbc5a4d15be657e931b8dd682320a2717e3e5698b4 | .glb |
| cmu-batch1/cmu_87_01_kick.glb | 1496044 | 1.43 MiB | 74062cbff0edfb1db73e77d4ee2fd1d25eefe7280ad8a82a8286768d0f8bf034 | .glb |
| cmu-batch1/cmu_88_04_fall.glb | 1902272 | 1.81 MiB | 10156f2effa3ddb951c2a6bd2b9d32bc4536bbbea16c6564850d012729103bf8 | .glb |
| cmu-batch1/cmu_88_06_kick.glb | 1245672 | 1.19 MiB | d17d82a36ebb75844f897ee3b707d4248c868cb42b6c424740abae6ad4980d4d | .glb |
| cmu-batch1/cmu_90_05_kick.glb | 1428340 | 1.36 MiB | bd79894618c4d3f36e66c75fbf6ec87d68b1ed2e3a3adb7f1c3ff1e4e4bb753d | .glb |
| cmu-batch1/cmu_90_12_fall.glb | 1634044 | 1.56 MiB | 6db4f50894ac39b5e7ec4e418f3ed254e7e0b9deeeecb4bc1a94e4dec8bd7785 | .glb |
| cmu-batch1/cmu_90_13_fall.glb | 1699156 | 1.62 MiB | 509269fb3028c656aae9c14bcd9a38baf0170510241913d54b4f38d46b69dc6f | .glb |
| cmu-batch1/cmu_90_16_fall.glb | 1566352 | 1.49 MiB | f6d8e74b7db0bc02d180e1b69f442091985a3e39e164a01e82389593527e2df4 | .glb |
| cmu-batch1/cmu_91_59_fall.glb | 1297800 | 1.24 MiB | 3971701909465cad0f1f6e2c5a62ec3c7c19958e8cfd30fe4d20a44fc51994e6 | .glb |

### 1.5 per-girl-bake/ — 32 files, 249111812 bytes (237.57 MiB)

Largest 15 files:

| path | size (bytes) | size | sha256 | notes |
|---|---:|---|---|---|
| per-girl-bake/katarin/control_roundtrip.glb | 233085724 | 222.29 MiB | 3eee23c746ded4f5098626c88f1643b1d4700093ee895aa325e98f413cc2d4c6 | hashed (archive/model type) |
| per-girl-bake/frieren/control_roundtrip.glb | 15662816 | 14.94 MiB | f0231cba616fbac77e813653017b85b65b097b73ba112e146f86a8ded495a7a0 | hashed (archive/model type) |
| per-girl-bake/logs/godot_import.log | 54269 | 53.00 KiB |  |  |
| per-girl-bake/frieren/baseline_blender.json | 48328 | 47.20 KiB |  |  |
| per-girl-bake/logs/playback_girls_test.log | 26624 | 26.00 KiB |  |  |
| per-girl-bake/logs/playback_girls_test_final.log | 26155 | 25.54 KiB |  |  |
| per-girl-bake/katarin/baseline_blender.json | 25653 | 25.05 KiB |  |  |
| per-girl-bake/__pycache__/bake_girl_anims.cpython-312.pyc | 24727 | 24.15 KiB |  |  |
| per-girl-bake/__pycache__/retarget_cmu_girl.cpython-312.pyc | 23670 | 23.12 KiB |  |  |
| per-girl-bake/retarget_cmu_girl.py | 15984 | 15.61 KiB |  |  |
| per-girl-bake/bake_girl_anims.py | 15519 | 15.16 KiB |  |  |
| per-girl-bake/logs/playback_original_test.log | 15316 | 14.96 KiB |  |  |
| per-girl-bake/logs/bake_frieren2.log | 11396 | 11.13 KiB |  |  |
| per-girl-bake/logs/bake_katarin.log | 11313 | 11.05 KiB |  |  |
| per-girl-bake/katarin/bake_log.json | 11139 | 10.88 KiB |  |  |

All archive/model-type files (.zip/.rar/.7z/.blend/.glb/.fbx): **2 files** hashed:

| path | size (bytes) | size | sha256 | notes |
|---|---:|---|---|---|
| per-girl-bake/frieren/control_roundtrip.glb | 15662816 | 14.94 MiB | f0231cba616fbac77e813653017b85b65b097b73ba112e146f86a8ded495a7a0 | .glb |
| per-girl-bake/katarin/control_roundtrip.glb | 233085724 | 222.29 MiB | 3eee23c746ded4f5098626c88f1643b1d4700093ee895aa325e98f413cc2d4c6 | .glb |

### 1.6 sources/ — 147 files, 158439988 bytes (151.10 MiB)

Largest 15 files:

| path | size (bytes) | size | sha256 | notes |
|---|---:|---|---|---|
| sources/megami-default/roses-bows-stockings.glb | 15813048 | 15.08 MiB | 80b86fc4bb90a0cd1fe6e4c25aaa056791cd4d934c6843fdbe68c11f6df80a67 | hashed (archive/model type) |
| sources/megami-default/roses-bows-garter-belt.glb | 14450468 | 13.78 MiB | 09dcf1a67abd995e8032a94c5e01881cd6d374d5cb1210012e9c477ba52bca8b | hashed (archive/model type) |
| sources/onedesigntool-boxer-petra/boxer.glb | 8588288 | 8.19 MiB | 43bceed9727b48ce285128a66d5a2388799429af02cec6521e9f14767a4ee4e5 | hashed (archive/model type) |
| sources/onedesigntool-queen/queen.glb | 6128888 | 5.84 MiB | 0ef1f72ac91b5b8b2d923844b72fa2a20d269df3d32874ee87019dce453242ce | hashed (archive/model type) |
| sources/megami-default/roses-bows-pantie.glb | 5285784 | 5.04 MiB | a326d086c5b6d2a57dccfc0e8e5a244d0c87927e07fcbe62ee271dc569db3e49 | hashed (archive/model type) |
| sources/megami-default/sugar-choker.glb | 4089292 | 3.90 MiB | e6ee55522b7c59d4e5b0da7a694ecc1ad83c611ceb5968878fb5073d42dbb209 | hashed (archive/model type) |
| sources/mint/pair-of-socks.glb | 3964564 | 3.78 MiB | e43c97fe71419e6296418380bac9d50ee04c847c4068e316c9a0b46a356e61bb | hashed (archive/model type) |
| sources/kaykit-character-pack-adventures/Knight.glb | 3659532 | 3.49 MiB | 60428e3abc09ba83e595d256e3af8c5c976b46cdae599f0802fc82b4a3445168 | hashed (archive/model type) |
| sources/kaykit-character-pack-adventures/Rogue.glb | 3616284 | 3.45 MiB | e825437cd4d2ee9c1960b517a74a69101e33eb409ae7fa8cedc7134a998fbb7d | hashed (archive/model type) |
| sources/kaykit-character-pack-adventures/Barbarian.glb | 3613268 | 3.45 MiB | cefc311a0e10c7858b6141f5ada7e33268727564fb8ac1347aab97d000669cc6 | hashed (archive/model type) |
| sources/kaykit-character-pack-adventures/Mage.glb | 3589240 | 3.42 MiB | cf898585da33fab50c724d31605fb931eb2912e6d2280092141e98ca81ad507d | hashed (archive/model type) |
| sources/vinish-boots-and-heels/combat-boot.glb | 3582544 | 3.42 MiB | 9ac6714226a14e9d4d6c7796bb0167bd13563e7a7424d9a1a32a0e59c35608fc | hashed (archive/model type) |
| sources/vinish-boots-and-heels/western-boot.glb | 3463832 | 3.30 MiB | 1496a4f1c927a58cbed650181136167ed51110f8e603099e757e47f06aa4e1cb | hashed (archive/model type) |
| sources/vinish-boots-and-heels/hiking-boot.glb | 3225624 | 3.08 MiB | 1236d3f71afed0ebc1f13502a7a871b44252c77124c760c144147a3f3a97d25b | hashed (archive/model type) |
| sources/vinish-boots-and-heels/chelsea-boot.glb | 2805636 | 2.68 MiB | 4cc0eb299923f0dc790fd42d081f9cc133249e0233aafffb830da5e33c0d9fc7 | hashed (archive/model type) |

All archive/model-type files (.zip/.rar/.7z/.blend/.glb/.fbx): **147 files** hashed:

This is also the full GLB filename list for sources/ (see §1.6 note: 147 found, 149 expected).

| path | size (bytes) | size | sha256 | notes |
|---|---:|---|---|---|
| sources/3dassets-cleats/american-football-stadium-kit-cleat-pair-bc704c39.glb | 60116 | 58.71 KiB | 87130df8761281936b46530f1d571f7a3acf0f63acc894efe6e3a501cc2caa45 | .glb |
| sources/3dassets-hockey-gloves/ice-hockey-arena-and-locker-room-hockey-gloves-fad8a99c.glb | 77384 | 75.57 KiB | 07c55e68e60a6ccf5dd3d47724e48a20f8726ac2131b0ec8188dcdc93478196a | .glb |
| sources/3dassets-knee-elbow-pads/skate-park-and-street-sports-knee-and-elbow-pad-set-c9198881.glb | 28740 | 28.07 KiB | 1d445fbd24def1b5a3019fee7c3cc804fb3a703fd68a6def4567af7e1ac55099 | .glb |
| sources/3dassets-mouthguard/american-football-stadium-kit-mouthguard-182ce637.glb | 11588 | 11.32 KiB | 9cb49065e5b4d9b1eb48fd5b6c07d7b15c6584f472655961c3bf9e90c941cd1d | .glb |
| sources/3dassets-receiver-gloves/american-football-stadium-kit-receiver-gloves-6fdd5a07.glb | 8732 | 8.53 KiB | 74acff10e73dd6dc34c2751ddad7ab16f190404309482dd6802f5d701796df0b | .glb |
| sources/3dassets-shin-guards/ice-hockey-arena-and-locker-room-shin-guards-0fd9a962.glb | 48604 | 47.46 KiB | c0a53c6611cb9705213cf3514aa57be5591ce9b26177144ebe60fcf3e30bf350 | .glb |
| sources/3dassets-shoulder-pads/american-football-stadium-kit-shoulder-pads-077313c6.glb | 31732 | 30.99 KiB | 268eb6c000d5fd395ab2e89f80e41d3476513e2c74e59ba4a9d28845f6d3d3c4 | .glb |
| sources/3dassets-stadium-helmet/american-football-stadium-kit-helmet-9a499427.glb | 32884 | 32.11 KiB | 68859d6ec61f6ac77588916b89bdc68f5846675354ba781b6952c0596969af38 | .glb |
| sources/ashlane-footwear/sneaker_high_L.glb | 53636 | 52.38 KiB | a5366a8e1050db624c21d11fa8dd8a3df01a59a8faee9ac6dc0377603b07a83f | .glb |
| sources/ashlane-footwear/sneaker_high_R.glb | 53604 | 52.35 KiB | 0543256b524ab6824df9d2c57efc3a1ff7d213ef39b97fa806df4507597bbe7b | .glb |
| sources/ashlane-footwear/sneaker_low_L.glb | 50612 | 49.43 KiB | 7a9042b9c4436ac29063ed982d66e342c26fa1c0b07d9e6ef8aa07e5fbd99de7 | .glb |
| sources/ashlane-footwear/sneaker_low_R.glb | 50580 | 49.39 KiB | 011b1a92822d86a5ab6f96441250ba13ab2836ba78fa4aca0dc04735604c67f0 | .glb |
| sources/ashlane-footwear/theory_boot_L.glb | 27556 | 26.91 KiB | db7436bf5cbf2607b54fd6fa9856ddae81eeb2683b3bc39cc5d12be09d2f3628 | .glb |
| sources/ashlane-footwear/theory_boot_R.glb | 27524 | 26.88 KiB | 319005b9ecd45990eda1db94fb62744dcc7eee173d1743a8b00d72e98ccf45cc | .glb |
| sources/ashlane-footwear/wrestling_boot_L.glb | 44044 | 43.01 KiB | 0e7c149f76d70afb216195ecb080c918a5ffedf57748fa7e2150a12a1f9bf06c | .glb |
| sources/ashlane-footwear/wrestling_boot_R.glb | 44016 | 42.98 KiB | 8cafe26170951b2af8e551216624ba8e64de263fdb6af0d09b29774a8628eac6 | .glb |
| sources/ashlane-gloves/boxing_L.glb | 14964 | 14.61 KiB | 921635baf11bcf0fb8424f68c1bea13d8e955cce75b03a3b3ba79d623cf9d0b2 | .glb |
| sources/ashlane-gloves/boxing_R.glb | 14968 | 14.62 KiB | 3edc3a1bcd94446a46c35ebbeefc5b3f9793dee391ddce6dc76cd7f8939cd78b | .glb |
| sources/ashlane-gloves/mma_L.glb | 24816 | 24.23 KiB | 64a864c67093ee01ce335ad63b5ad32154e22361ad7da60efe67972ce4185daa | .glb |
| sources/ashlane-gloves/mma_R.glb | 24816 | 24.23 KiB | 07af307b518a9ae0d46d3274ffdb22fc494e496206338e9a7dcf1d5723bb7fb9 | .glb |
| sources/ashlane-gloves/opera_theory_L.glb | 40056 | 39.12 KiB | d218e3da1e826bd29fc140d37971a2ac844bee160a2398a18838bbbdebbf4774 | .glb |
| sources/ashlane-gloves/opera_theory_R.glb | 40088 | 39.15 KiB | 14a14274c79ae471332f84ef23ce28b1c3c4216a1cacced15368975e16cece27 | .glb |
| sources/ashlane-gloves/street_L.glb | 23712 | 23.16 KiB | 9a0e3c5a911ceb39b7a3f079f61ed5d252ddc8321088badcb21dd56015bcf8d9 | .glb |
| sources/ashlane-gloves/street_R.glb | 23712 | 23.16 KiB | 94210dde582589a5aec38093e144ec24c4974b848014756a127ae02e6443c9a2 | .glb |
| sources/ashlane-hair/hair_echo_long_green.glb | 179964 | 175.75 KiB | 82f6141d0f2c628caabeebb332a77d3a4c72170af47156c5d96b14ff814f7a75 | .glb |
| sources/ashlane-hair/hair_hollow_long_black.glb | 179984 | 175.77 KiB | ac479d2a3b6877dfc82bff860d462c07a12662ea4be612bb911ed000bb4a5e0c | .glb |
| sources/ashlane-hair/hair_static_blond_beard.glb | 218480 | 213.36 KiB | 65626da4bd693e5001b6f6a56641a5bd4a3a1496cb049f6de3d517c443df19a9 | .glb |
| sources/ashlane-hair/hair_theory_locs_pinned.glb | 67768 | 66.18 KiB | 23f49ed4c3f490aeeda228e4ec423a3993183132472d6112a5241a85c9ef517e | .glb |
| sources/ashlane-hoods/hood_purple_robe.glb | 406232 | 396.71 KiB | 6d997f345550064009cba3a6b5586ccdbea1d737b855ecda71ea5bcabeec3bcd | .glb |
| sources/ashlane-hoods/hood_purple_robe_dark.glb | 406260 | 396.74 KiB | fd7710fba36862c167b387e6f02a0b1708cfa0ad472630453553ddae59935380 | .glb |
| sources/ashlane-masks/mask_bandana_black.glb | 113956 | 111.29 KiB | fa37746de5291207fad82aab01c5a63d6fc3fe264bac61fad236422f1e19f7f8 | .glb |
| sources/ashlane-masks/mask_bandana_camo.glb | 146140 | 142.71 KiB | 575e005b729c9810d74a00451ff3ffd79b86fd6c437c783e95dca1575f406ce5 | .glb |
| sources/ashlane-masks/mask_bandana_red.glb | 113952 | 111.28 KiB | d771fa995e27008dddabb0f300462347827233597cc433416e6d60e3c48bec79 | .glb |
| sources/ashlane-masks/mask_hollow_superdragon.glb | 691864 | 675.65 KiB | 66a94b2c208ae7c29cb48cca1dba8aebc36dac68d1f44df19c822e0e3097df61 | .glb |
| sources/ashlane-masks/mask_luchador_azul.glb | 569740 | 556.39 KiB | d556f9a3f7386f65095ac901b9c9717f9de668aaf6518bc30e23337ea8e17f89 | .glb |
| sources/ashlane-masks/mask_luchador_crimson.glb | 569760 | 556.41 KiB | a4fd44e330200a6edfd828b801ab6a8b87a40c7e9d03cbf0a57e8e056c9f244d | .glb |
| sources/ashlane-masks/mask_luchador_sombra.glb | 571964 | 558.56 KiB | 3f5edab78f7b81acb17c82fd2e25c9d17871ceca432fc39da21d0da5a07f5ded | .glb |
| sources/ashlane-wristbands/pad_L.glb | 9084 | 8.87 KiB | c2ad27200f2d25e5ab07712491a723fdf9ac0ef45f8dae24e5d677542a3e5298 | .glb |
| sources/ashlane-wristbands/pad_R.glb | 9100 | 8.89 KiB | adb783ae492aed747ee862a48b5362c6a577b1db5a2c60d731d6a420331f7771 | .glb |
| sources/ashlane-wristbands/sweatband_L.glb | 4200 | 4.10 KiB | 22ffd196370c8bf2bff20a059a76a77cf7f01e35ae89ac68c55e9a7fa008a0ca | .glb |
| sources/ashlane-wristbands/sweatband_R.glb | 4216 | 4.12 KiB | e00c40e8d59440c5c8be595d138f9030eca7cd025085ef24887dbb388cb22a5c | .glb |
| sources/ashlane-wristbands/wrap_L.glb | 19636 | 19.18 KiB | 05ea11b5c2890c6a4f6a77895b7cb814cd027ecb9088f0dc6d98d3b472924609 | .glb |
| sources/ashlane-wristbands/wrap_R.glb | 19652 | 19.19 KiB | 6022ebdd3e373e20aeb71c1cff1471c8265e6a6e5254a6a6e1c10c3ef1b74213 | .glb |
| sources/bannon-bodies-box-storage/onyxcholafacepaintans spiked bodysuit.glb | 1724980 | 1.65 MiB | 896e469b33a17ba1d596e6e0b4d54807e08980a683ef4d4028ee52f899cb68af | .glb |
| sources/bannon-bodies-box-storage/onyxcorsetandvamppaint.glb | 1920420 | 1.83 MiB | ea80acf3227e14c19f66a64c273370e0e14777a7cba4d910252f8adc7271d517 | .glb |
| sources/bannon-bodies/ONYX.glb | 717232 | 700.42 KiB | a6ab8b733e2e45c1a2f8cc0a43763d1a48ca3c1c9a0b7d8421e4baa644a1a581 | .glb |
| sources/bannon-bodies/ONYX_corset.glb | 661256 | 645.76 KiB | 5577028ff63b024624e2cadf20bbd5a0009b2f1f8e5675bda7599d86e2606ff3 | .glb |
| sources/bannon-bodies/ONYX_corset_repaired.glb | 1114208 | 1.06 MiB | 5b5bf6b493de5a79cf7a0321f9130c8cf27d366b1619e7484308b1cb69bbdfae | .glb |
| sources/bannon-bodies/ONYX_corset_rig28.glb | 513956 | 501.91 KiB | ca2d085f7087c48d4917e0cae2eab3d77274281ab98d779feefb21a084de748f | .glb |
| sources/bannon-bodies/ONYX_corset_rigready.glb | 741320 | 723.95 KiB | cb48772a049044b1e859caf2c1b65a00942edd8e6b0a03860d8c057557ea9a15 | .glb |
| sources/bannon-bodies/ONYX_corset_skinned.glb | 522964 | 510.71 KiB | 6e081f16b3639a88d71b8de7d1d283b1b5468ed689a8010c07d6b98e3ded8230 | .glb |
| sources/bannon-bodies/ONYX_rig28.glb | 568156 | 554.84 KiB | c547883751b28b0743a7d5dfa103938728d16ab33e8aafecae7529e01693c622 | .glb |
| sources/bannon-bodies/ONYX_rigready.glb | 804300 | 785.45 KiB | f49c0e0548bd36ff359e1b7fd84633d5b3d977b21b4afbf68d68f756dbc1c570 | .glb |
| sources/bannon-bodies/ONYX_skinned.glb | 1166216 | 1.11 MiB | 039f7bda547f17b3da150925ae8538abd35d7f586511714d07144c23f8f7e970 | .glb |
| sources/bannon-bodies/ONYX_straightjacket.glb | 634796 | 619.92 KiB | 2f194f10deb3f1acb845698be2e2103f3384aad39b0b4b60a0664c8d59423e9b | .glb |
| sources/bannon-bodies/ONYX_straightjacket_repaired.glb | 980764 | 957.78 KiB | ad2426ba700b1724e2d9f2289ab8daa556f2604dd743708a6c806d90d070dfd4 | .glb |
| sources/bannon-bodies/ONYX_street.glb | 657372 | 641.96 KiB | 9b9ffae453ba1ad75cb6390d6aa6edfb439a869ec3ad24b04861a6199c24ea22 | .glb |
| sources/bannon-bodies/ONYX_street_repaired.glb | 1010820 | 987.13 KiB | 854e2ee918ff39739d6577577605ca107df665ea05c43e9bc88fb0de2997986b | .glb |
| sources/bannon-bodies/WRECK_PATTERSON_attire2.glb | 620516 | 605.97 KiB | 947200ec1db9297cb59b8ac682530d03956442f69126e2becb94ca1ecfc8e12f | .glb |
| sources/bannon-bodies/WRECK_PATTERSON_attire3.glb | 623364 | 608.75 KiB | 3f74af1357fa757406c8a0eafb2b1d48a2d984917c0421e3f16f7481af4caab8 | .glb |
| sources/bannon-bodies/onyxcholafacepaintans spiked bodysuit.glb | 1724980 | 1.65 MiB | 896e469b33a17ba1d596e6e0b4d54807e08980a683ef4d4028ee52f899cb68af | .glb |
| sources/bannon-bodies/onyxcorsetandvamppaint.glb | 1920420 | 1.83 MiB | ea80acf3227e14c19f66a64c273370e0e14777a7cba4d910252f8adc7271d517 | .glb |
| sources/bannon-chains/chain_bannon_piece_rigged.glb | 764384 | 746.47 KiB | 3f8cf5bb1b7f2161f3cba17d0e28032e94b5c487eac20d671cb21dbab25ec9a9 | .glb |
| sources/bannon-chains/chain_diamond_ice_rigged.glb | 428536 | 418.49 KiB | 5bd175b0ce2e673d8dc15a43e5ecb6baff3ff048331e5892db5209dadf5a5d12 | .glb |
| sources/bannon-chains/chain_gold_ashlane_rigged.glb | 286652 | 279.93 KiB | 3169ed139ce2d2afbec7b431b18a305093dc6799e724e7f0a550e0473d4651f3 | .glb |
| sources/bannon-chains/chain_wizard_gang_rigged.glb | 431532 | 421.42 KiB | b5cd40aa5a7648a0b1b207b1c754405bde396fb570780fb24497c768a59bafe7 | .glb |
| sources/kaykit-character-pack-adventures/Barbarian.glb | 3613268 | 3.45 MiB | cefc311a0e10c7858b6141f5ada7e33268727564fb8ac1347aab97d000669cc6 | .glb |
| sources/kaykit-character-pack-adventures/Knight.glb | 3659532 | 3.49 MiB | 60428e3abc09ba83e595d256e3af8c5c976b46cdae599f0802fc82b4a3445168 | .glb |
| sources/kaykit-character-pack-adventures/Mage.glb | 3589240 | 3.42 MiB | cf898585da33fab50c724d31605fb931eb2912e6d2280092141e98ca81ad507d | .glb |
| sources/kaykit-character-pack-adventures/Rogue.glb | 3616284 | 3.45 MiB | e825437cd4d2ee9c1960b517a74a69101e33eb409ae7fa8cedc7134a998fbb7d | .glb |
| sources/kaykit-split/barbarian-bottom.glb | 73804 | 72.07 KiB | 5039e30a7c161199d2eff3a9857d16d3e76f5685d8453463c83fb11a3bedb46c | .glb |
| sources/kaykit-split/barbarian-cape.glb | 30480 | 29.77 KiB | 364e9c9ecdce9a871b4b43170d6d9878c590e74b373b86ba41895f278a577520 | .glb |
| sources/kaykit-split/barbarian-top.glb | 139700 | 136.43 KiB | 2c8c7de8902c458dbb041a6015bdea872d8ff4ddcd56030f2963b0a37b7e302f | .glb |
| sources/kaykit-split/knight-bottom.glb | 80120 | 78.24 KiB | 019e1a902bb01c1a63d5e8ea47fd4405935a28bb09b491673b5f082335c8a824 | .glb |
| sources/kaykit-split/knight-cape.glb | 29684 | 28.99 KiB | e5e7bdaeaf0c4e70244ae3062694b2bee812f82d63d0bbdf49e2adc858162538 | .glb |
| sources/kaykit-split/knight-helmet.glb | 46480 | 45.39 KiB | 471b312f7bcfb9acd75719b5a5eece64113d36f9baa8d29f4884893d37bf2140 | .glb |
| sources/kaykit-split/knight-top.glb | 153812 | 150.21 KiB | 738bed7b5a7eba6b573def7c94b9826abcd8617171dc0ca4705f3021be5f240b | .glb |
| sources/kaykit-split/mage-bottom.glb | 70168 | 68.52 KiB | 3d24da16ef0b880fbfb80b7afd3e4a3cb99c4a0f5eea81f6b1dbda74d812030a | .glb |
| sources/kaykit-split/mage-cape.glb | 31816 | 31.07 KiB | 28208e881a8c405252119d45531eaf8160b14dbfbbdf00228cb9bf83cf2f6380 | .glb |
| sources/kaykit-split/mage-top.glb | 145968 | 142.55 KiB | e5abc1a2722a5c6038563a421e62f95ca66100d9120e9138c76708dafed9fa8e | .glb |
| sources/kaykit-split/rogue-bottom.glb | 67292 | 65.71 KiB | 9d3f48dc40dd9f82b02b27a347554c7bcd09c1cf0ced38c9cf6264c3c986b054 | .glb |
| sources/kaykit-split/rogue-cape.glb | 32180 | 31.43 KiB | 6c287fdf638ecad73638a1524a3b8ed5dc462d2d6dafa41256b3db7795085b57 | .glb |
| sources/kaykit-split/rogue-top.glb | 150988 | 147.45 KiB | 9c01631e22025a471941fcc47e35ea4be27227ec1f70d945b613f781eac0fa73 | .glb |
| sources/megami-default/gauntlets-black.glb | 2187804 | 2.09 MiB | 6f3ceb29a087ef5feb01a2539b3ea58a886e4dc7dd76c02244fd6334e355ba13 | .glb |
| sources/megami-default/roses-bows-garter-belt.glb | 14450468 | 13.78 MiB | 09dcf1a67abd995e8032a94c5e01881cd6d374d5cb1210012e9c477ba52bca8b | .glb |
| sources/megami-default/roses-bows-pantie.glb | 5285784 | 5.04 MiB | a326d086c5b6d2a57dccfc0e8e5a244d0c87927e07fcbe62ee271dc569db3e49 | .glb |
| sources/megami-default/roses-bows-stockings.glb | 15813048 | 15.08 MiB | 80b86fc4bb90a0cd1fe6e4c25aaa056791cd4d934c6843fdbe68c11f6df80a67 | .glb |
| sources/megami-default/sugar-choker.glb | 4089292 | 3.90 MiB | e6ee55522b7c59d4e5b0da7a694ecc1ad83c611ceb5968878fb5073d42dbb209 | .glb |
| sources/mint/knee-brace-support.glb | 1313132 | 1.25 MiB | 10f5dbe8364f7b69f6e87738428c89fd2b0252c621c21b117c95df8f9037a0ba | .glb |
| sources/mint/pair-of-socks.glb | 3964564 | 3.78 MiB | e43c97fe71419e6296418380bac9d50ee04c847c4068e316c9a0b46a356e61bb | .glb |
| sources/onedesigntool-boxer-petra/boxer.glb | 8588288 | 8.19 MiB | 43bceed9727b48ce285128a66d5a2388799429af02cec6521e9f14767a4ee4e5 | .glb |
| sources/onedesigntool-queen/queen.glb | 6128888 | 5.84 MiB | 0ef1f72ac91b5b8b2d923844b72fa2a20d269df3d32874ee87019dce453242ce | .glb |
| sources/quaternius-base-characters/quaternius-standard-female.glb | 1012184 | 988.46 KiB | d3c96c2af4423580cf8ebf07595a60f816c92280743a785e101acdfb943ebf39 | .glb |
| sources/quaternius-base-characters/quaternius-standard-male.glb | 740952 | 723.59 KiB | 96d4cac60b335184d623b4217cf1dfeb6113c785a1a9e8ae4684799970dc2ec0 | .glb |
| sources/vinish-athletes/gymnast.glb | 686280 | 670.20 KiB | c5fd3390863f561c0065d75de5eeaa51d433909ecd8a8e282eca33762c432287 | .glb |
| sources/vinish-athletic-shorts/athletic-shorts.glb | 860580 | 840.41 KiB | 2833cf59979bd62985083e4ec3d434c8b49387e5161da7c2579921ed77405806 | .glb |
| sources/vinish-athletic-shorts/denim-shorts.glb | 1144224 | 1.09 MiB | c5a4892a0105a01a2a127723cae1292cd1a5bffff8fc8e3acc38c1194abab989 | .glb |
| sources/vinish-bannon-set/football-cleat.glb | 233812 | 228.33 KiB | 5b6fed08b1a100abf7f1fb4f899f28f2cd45c103d0b039f57dbaaa004acbabb7 | .glb |
| sources/vinish-bannon-set/football-shoulder-pads.glb | 347536 | 339.39 KiB | 41f0c97d594bdc857fd1291e005d932d38bdfb7550692f15fd306624fe2535b5 | .glb |
| sources/vinish-bannon-set/sports-jersey.glb | 1521892 | 1.45 MiB | 48e3d086deef10e6eb1a210621ad6d0cb0ee15da418186132e28d4cf3377c0ec | .glb |
| sources/vinish-boots-and-heels/block-heel-sandal.glb | 614972 | 600.56 KiB | 978aada2a1851cc9161cd9be80cc70be59f0c31a1d7818692de479502a408689 | .glb |
| sources/vinish-boots-and-heels/chelsea-boot.glb | 2805636 | 2.68 MiB | 4cc0eb299923f0dc790fd42d081f9cc133249e0233aafffb830da5e33c0d9fc7 | .glb |
| sources/vinish-boots-and-heels/combat-boot.glb | 3582544 | 3.42 MiB | 9ac6714226a14e9d4d6c7796bb0167bd13563e7a7424d9a1a32a0e59c35608fc | .glb |
| sources/vinish-boots-and-heels/heeled-ankle-boot.glb | 1583932 | 1.51 MiB | 1d3581b5047b116e77ac83ea89c30b35a5420770586166a57221227ed03464ae | .glb |
| sources/vinish-boots-and-heels/hiking-boot.glb | 3225624 | 3.08 MiB | 1236d3f71afed0ebc1f13502a7a871b44252c77124c760c144147a3f3a97d25b | .glb |
| sources/vinish-boots-and-heels/kitten-heel-slingback.glb | 1556344 | 1.48 MiB | 389b7eb552717c29474e6e32817178996ad2c98b9a6d1ecd407429863e67be4f | .glb |
| sources/vinish-boots-and-heels/knee-high-boot.glb | 2457960 | 2.34 MiB | 9d33f23f314aea91827eea05f22beee771a5ff8c75768c00c9254de07d44a623 | .glb |
| sources/vinish-boots-and-heels/platform-heels.glb | 1361660 | 1.30 MiB | 81fa8c8d2f6abdece4a128bdb74dece43a904f7e7b9aefeee58d38c21138ba38 | .glb |
| sources/vinish-boots-and-heels/rain-boot.glb | 1840368 | 1.76 MiB | 43646216a15cb01385a680ba71a04d4f94295d22e1ae0c76a2104cffc210b656 | .glb |
| sources/vinish-boots-and-heels/stiletto-pump.glb | 1578964 | 1.51 MiB | 9c7d2e95e42651eb75e23173cba136338b51136d8895ebbe21149c2c29e440f9 | .glb |
| sources/vinish-boots-and-heels/wedge-espadrille.glb | 2360436 | 2.25 MiB | e01cab5d4245b54cca84a0625ef69ff80a36bb7d638424adca925a8ce725e836 | .glb |
| sources/vinish-boots-and-heels/western-boot.glb | 3463832 | 3.30 MiB | 1496a4f1c927a58cbed650181136167ed51110f8e603099e757e47f06aa4e1cb | .glb |
| sources/vinish-fall-arrest-harness/fall-arrest-harness.glb | 241792 | 236.12 KiB | cca8a9061232bf64a9ea3786555122714f9ee7ee309144b7af038e43752470d8 | .glb |
| sources/vinish-football-helmet/football-helmet.glb | 1027024 | 1002.95 KiB | af333c0e8cec3fba7d8dfd51b0d3b5b8990ab6c4a76778e070cdaeb0ca548282 | .glb |
| sources/vinish-gloves-scarves-and-belts/braided-stretch-belt.glb | 91364 | 89.22 KiB | 615969bdf51606b8ab04a2006c59a7a1334027aed4d812d036f533f0287a6ea6 | .glb |
| sources/vinish-gloves-scarves-and-belts/fingerless-wool-gloves.glb | 117580 | 114.82 KiB | 8569184cf76ae9b491bdaa594e48a93fb6c224bf3d41518e8bce0761d9ce817c | .glb |
| sources/vinish-gloves-scarves-and-belts/folded-plaid-wool-scarf.glb | 187248 | 182.86 KiB | 1bd25b38843fd2462c1d603d51689f2a4402cdc9f1bc18bdf5d8f9fe87fb76fb | .glb |
| sources/vinish-gloves-scarves-and-belts/knitted-mittens-on-a-cord.glb | 154400 | 150.78 KiB | 8410baf7994f9e943b41506c7ea2baf53572ba44bcad6db01d7e30a9922c1e9c | .glb |
| sources/vinish-gloves-scarves-and-belts/leather-work-gloves.glb | 139420 | 136.15 KiB | 3c77168ce2034607190594b8f8fce8ef1bf4bccce94f604f8b796b8990b4fdac | .glb |
| sources/vinish-gloves-scarves-and-belts/padded-ski-gloves.glb | 398588 | 389.25 KiB | e7b21e6d779ed2f36b8a740c75ad5850165d64d0929fcc942394e283366e5213 | .glb |
| sources/vinish-gloves-scarves-and-belts/rolled-leather-belt.glb | 297468 | 290.50 KiB | aa604680d026ac5264703245f42b47b5eedcf70a273ac8e756de76c1c87a654c | .glb |
| sources/vinish-gloves-scarves-and-belts/silk-bow-tie.glb | 77788 | 75.96 KiB | cb282c6f8492979379df3f120355e826dbefb8e6b3157b8f75925e402c7b53c7 | .glb |
| sources/vinish-gloves-scarves-and-belts/striped-knit-scarf.glb | 289912 | 283.12 KiB | feb49a82c37dc5577b323d2ac80b5ec6864c3a18e97a3ac62bc231262cfc8b0c | .glb |
| sources/vinish-gloves-scarves-and-belts/striped-necktie.glb | 68228 | 66.63 KiB | ea7f304b1ae1522ec9b87610d0c76a80093076175ae532d800883a34fa550fd2 | .glb |
| sources/vinish-jewelry/diamond-solitaire-ring.glb | 139812 | 136.54 KiB | 109aaeaf59d715817129fed24e65bcb79c03056cdb82e7bb598d2fa0598b2930 | .glb |
| sources/vinish-jewelry/diamond-tennis-bracelet.glb | 865552 | 845.27 KiB | 3db0635c7c93f768462669c827153c422b1cee0ae0f860b504086be60784fadb | .glb |
| sources/vinish-jewelry/gold-hoop-earrings.glb | 82752 | 80.81 KiB | 45230b9837005718013601bc2da27d70fa3259a0f4d3198d211678058c25282b | .glb |
| sources/vinish-jewelry/onyx-signet-ring.glb | 125148 | 122.21 KiB | 3a31de2f78296d76002f6e977f4e4e0b5eee8b4974b5c101736b32a8e4758886 | .glb |
| sources/vinish-jewelry/pearl-drop-earrings.glb | 72204 | 70.51 KiB | 03aa5f0c2073e91205bc180d21711cd38e041157af1d0758167260c52017fe31 | .glb |
| sources/vinish-jewelry/pearl-necklace.glb | 527724 | 515.36 KiB | a95adc4a000467a06b24338b3b8a32497eab77a1f0914931e17330b8e2759c44 | .glb |
| sources/vinish-jewelry/sapphire-halo-ring.glb | 240792 | 235.15 KiB | 1b1a1f2d2f5f6855f596e99faad2e288f362b477db09b069be39debf404edfcd | .glb |
| sources/vinish-jewelry/silver-charm-bracelet.glb | 358116 | 349.72 KiB | 99d89b4cf6fa54dac88128334c06cbff1fece86e14c691ef1f4d7332f86f6058 | .glb |
| sources/vinish-jewelry/wedding-bands.glb | 174940 | 170.84 KiB | 7577be90da9b146f1fd8e8373873eac2a08c6e9a7154ef62bdfba7ebcf342fb9 | .glb |
| sources/vinish-roman-and-greek-warriors/amazon-warrior.glb | 1847600 | 1.76 MiB | cae7edf1525bbbfda3b18c1e9dd901b5899846ad65bf7ab68348422e9cf4a99f | .glb |
| sources/vinish-smartwatch/round-smartwatch.glb | 594776 | 580.84 KiB | eaf43890f2444c758d8441d364eb966780c7b02d11d68482d53f36ff05b236f2 | .glb |
| sources/vinish-smartwatch/rugged-outdoor-smartwatch.glb | 548964 | 536.10 KiB | ed381c978134c39cba89f817212a03036ceb1ec1a8c82d91f5b6bf2ffc5086a3 | .glb |
| sources/vinish-smartwatch/smart-ring.glb | 268468 | 262.18 KiB | ece0077d824d0157c3e319b3e5b751560a741219b37e058626995b51590ad552 | .glb |
| sources/vinish-smartwatch/square-smartwatch.glb | 479948 | 468.70 KiB | 4123e02292df438e111a05947cc17d11a3901c9d4216685e25ceb30e58578e47 | .glb |
| sources/vinish-vampires-and-werewolves/vampire-countess.glb | 1323580 | 1.26 MiB | ca5a61bf33b015e26a3cc5bb191d89ea13dffc0f5805361af22fae437db72721 | .glb |
| sources/vinish-vampires-and-werewolves/vampire-maiden.glb | 1139492 | 1.09 MiB | 2ba2404e276619cc6d561ef8338cad3382dd3a217d884d7546de79d9c2c2c5ce | .glb |
| sources/vinish-wizards-and-witches/crystal-seer.glb | 1285092 | 1.23 MiB | 9905b8fcd42737f6ae727acb37cf8a2479d53ce67f9eee0cb6072be65f41964b | .glb |
| sources/vinish-wizards-and-witches/frost-mage.glb | 1298752 | 1.24 MiB | df5b8775cf1b24289791d75579eb149edca766e1d012c78d91e9f74b50eec427 | .glb |
| sources/vinish-wizards-and-witches/hedge-witch.glb | 1638908 | 1.56 MiB | 0643e5ac715effed843146b3e27c6ae57e03305c6580c94ecf3542fb6b9de3c8 | .glb |
| sources/vinish-wizards-and-witches/potion-witch.glb | 1625580 | 1.55 MiB | 090e3a37c52e5bf2a11537ef503ffa6f5796dc74440a0f5e742da09329dec9b1 | .glb |
| sources/vinish-wizards-and-witches/sea-witch.glb | 1332520 | 1.27 MiB | 1d862d4d4a3882d22c32f337880a67bad719091b627b0b4cb56ba13cff471ffc | .glb |
| sources/vinish-wizards-and-witches/swamp-witch.glb | 2085132 | 1.99 MiB | 012af7e7a3a62baab6792491076b0c6586609b48cd8e0043051423fb16879ff6 | .glb |
| sources/vinish-wizards-and-witches/wizard-apprentice.glb | 1261928 | 1.20 MiB | bf39868c3c7b2f958f4642c4c6fa5d1cf101c8b1d7a84d899736836d2bbc3aac | .glb |

### 1.7 pilot/ — 21 files, 12494446 bytes (11.92 MiB)

Largest 15 files:

| path | size (bytes) | size | sha256 | notes |
|---|---:|---|---|---|
| pilot/ual_jponzo.zip | 3488339 | 3.33 MiB | 813d53f689f90dbef64645c06feb48f9cbf78ffe758cf68fc04a2a720868debd | hashed (archive/model type) |
| pilot/ual_standard_gltf/glTF/AnimationLibrary_Godot_Standard.gltf | 2459987 | 2.35 MiB |  |  |
| pilot/ual_standard_gltf/Preview.png | 2424027 | 2.31 MiB |  |  |
| pilot/ual_standard_gltf/glTF/AnimationLibrary_Godot_Standard.bin | 1587224 | 1.51 MiB |  |  |
| pilot/pilot_female_walkloop.glb | 1177972 | 1.12 MiB | f04d112662f9419ca506e4f87af39d8bafabe1665af0bcd4fd0cf8f079c3ebad | hashed (archive/model type) |
| pilot/work/base_copy.glb | 1012184 | 988.46 KiB | d3c96c2af4423580cf8ebf07595a60f816c92280743a785e101acdfb943ebf39 | hashed (archive/model type) |
| pilot/work/rest_before_front.png | 44201 | 43.17 KiB |  |  |
| pilot/work/rest_after_front.png | 44197 | 43.16 KiB |  |  |
| pilot/work/anim_frame09.png | 44110 | 43.08 KiB |  |  |
| pilot/work/anim_frame17.png | 43968 | 42.94 KiB |  |  |
| pilot/work/rest_after_threequarter.png | 43930 | 42.90 KiB |  |  |
| pilot/work/rest_before_threequarter.png | 43911 | 42.88 KiB |  |  |
| pilot/work/anim_frame01.png | 43807 | 42.78 KiB |  |  |
| pilot/retarget_pilot.py | 13421 | 13.11 KiB |  |  |
| pilot/PILOT_REPORT.md | 8774 | 8.57 KiB |  |  |

All archive/model-type files (.zip/.rar/.7z/.blend/.glb/.fbx): **3 files** hashed:

| path | size (bytes) | size | sha256 | notes |
|---|---:|---|---|---|
| pilot/pilot_female_walkloop.glb | 1177972 | 1.12 MiB | f04d112662f9419ca506e4f87af39d8bafabe1665af0bcd4fd0cf8f079c3ebad | .glb |
| pilot/ual_jponzo.zip | 3488339 | 3.33 MiB | 813d53f689f90dbef64645c06feb48f9cbf78ffe758cf68fc04a2a720868debd | original archive |
| pilot/work/base_copy.glb | 1012184 | 988.46 KiB | d3c96c2af4423580cf8ebf07595a60f816c92280743a785e101acdfb943ebf39 | .glb |

### 1.8 morph-layer/ — 2 files, 5509931 bytes (5.25 MiB)

Largest 15 files:

| path | size (bytes) | size | sha256 | notes |
|---|---:|---|---|---|
| morph-layer/SY200-Free-Morphs-Genesis8_SickleYield.zip | 5494543 | 5.24 MiB | 716a52307b7d645bfb363e7377d6b5f9c165ebab12744f80ebf1950b813b8ab1 | hashed (archive/model type) |
| morph-layer/MORPH_RECOVERY_LEDGER.md | 15388 | 15.03 KiB |  |  |

All archive/model-type files (.zip/.rar/.7z/.blend/.glb/.fbx): **1 files** hashed:

| path | size (bytes) | size | sha256 | notes |
|---|---:|---|---|---|
| morph-layer/SY200-Free-Morphs-Genesis8_SickleYield.zip | 5494543 | 5.24 MiB | 716a52307b7d645bfb363e7377d6b5f9c165ebab12744f80ebf1950b813b8ab1 | original archive |

### 1.9 intake-2026-12-06 — per-model main files

Model subfolders present: `ext-lucia-hobossy/`, `ext-mandy/`, `ext-vicki/` (extracted trees) and `gif-study/` (frames/previews, no model file). All other models are loose files at the intake root, grouped below by model.

| model | path | size (bytes) | size | sha256 | notes |
|---|---|---:|---|---|---|
| Mandy | intake-2026-12-06/mandy.rar | 496893944 | 473.87 MiB | 2870fd4f71b3ccc538dcd5e6f9210ef85e86cb8877b2d6448a2c747e12dba35e | original archive |
| Mandy | intake-2026-12-06/ext-mandy/mandy.blend | 716045448 | 682.87 MiB | d8cb726ce94830a23a51c1ebe462e6a9a5388bffe8842e6a3540d0df0d23535f | .blend (extracted tree) |
| Mandy | intake-2026-12-06/ext-mandy/slim_mandy.blend | 595133809 | 567.56 MiB | b96d457e2fb9f301a7d2bbf4e9d5ef441c7e363ebf8222348813c81530386645 | .blend (extracted tree) |
| Vicki | intake-2026-12-06/vicki.rar | 523652238 | 499.39 MiB | f5b865b388f7dd66d872087c6ce6b95a8a61f57ef43c523cf17f76f07b1ce996 | original archive |
| Vicki | intake-2026-12-06/ext-vicki/vicki.blend | 744555608 | 710.06 MiB | 461efb0a0455a9f21e57f6e9f138d938802858d02af389a83ce7d7addc195a86 | .blend (extracted tree) |
| Lucia (Hobossy) | intake-2026-12-06/lucia-hobossy.rar | 562672552 | 536.61 MiB | c275401f081797f900ae65033529586eb39d20a98e55fc19af5bbaec12bcfe8a | original archive |
| Lucia (Hobossy) | intake-2026-12-06/ext-lucia-hobossy/Lucia.blend | 1000816501 | 954.45 MiB | 402d1f245f8ec775d4a570443773b5aaa184b99662f4cce971087f8966332c12 | .blend (extracted tree) |
| Lucia (Sk1p) | intake-2026-12-06/lucia-sk1p.blend | 99954794 | 95.32 MiB | 9d282418678ab366f24ce6dc1d70173a29b0e288bf3241d76c8f04c61735645f | .blend |
| Lucia (Sk1p) | intake-2026-12-06/lucia-sk1p-textures.zip | 53460092 | 50.98 MiB | 54a696a8061b4b5746930706706f73248bf16712ba9a6b35ad99e24b18694400 | texture archive |
| Roku (gifdoozer) | intake-2026-12-06/roku-gifdoozer.blend | 662500365 | 631.81 MiB | e3b9195254d49a3283fbd5b0b0bb5402416aa0c4d4e97c2bd6bafb9e7d54346d | .blend |
| Roku (gifdoozer) | intake-2026-12-06/roku-gifdoozer-unpacked.blend | 1238262865 | 1.15 GiB | 774e17880e7c9d216c9834566f832fa44eb61f8c1adab367d48609f12f876062 | .blend |
| Roku (Cabot v2) | intake-2026-12-06/roku-cabot-v2.blend | 145954540 | 139.19 MiB | 2ca4b410a585bd711cb5fe022af33625e9ba622bc03b9059c3803774d3729a9e | .blend |
| Roku (Cabot v2) | intake-2026-12-06/roku-cabot-v2-unpacked.blend | 223669487 | 213.31 MiB | fdb1634c5d0c7dd64a322a5cadf2d972bb9b3f50be3c861dfbcb8a4cdfc82b7b | .blend |
| Valentina | intake-2026-12-06/valentina.blend | 102237992 | 97.50 MiB | 03ec5b9cf318130857999fa344648977dcbc7ac761cd0de1baf36a9416421749 | .blend |
| Valentina | intake-2026-12-06/valentina-unpacked.blend | 356217889 | 339.72 MiB | d765324377eeeeda2ed52ebbc2c3f304e553ce7e1e804288501fe2b5fd1aa240 | .blend |
| Valentina | intake-2026-12-06/valentina-textures.zip | 176820857 | 168.63 MiB | 402009be090dd2a46848d621ceca95feaf998505cd85be354987282e1b78e421 | texture archive |

- `intake-2026-12-06/ext-lucia-hobossy/`: 1 files, 1000816501 bytes (954.45 MiB)
- `intake-2026-12-06/ext-mandy/`: 2 files, 1311179257 bytes (1.22 GiB)
- `intake-2026-12-06/ext-vicki/`: 1 files, 744555608 bytes (710.06 MiB)
- `intake-2026-12-06/gif-study/`: 133 files, 54745103 bytes (52.21 MiB)

## 2. ~/workspace/xxxsl-acquisition/

Scope: the 28 per-girl folders named in the brief. The acquisition root also contains many loose report .md files and other working directories not in that list; they are not inventoried here.

### 2.0 Summary

| path | file count | total size (bytes) | total size | sha256 (main archive / main .blend) | notes |
|---|---:|---:|---|---|---|
| ~/workspace/xxxsl-acquisition/lilith-rework/ | 165 | 4715760740 | 4.39 GiB | 9bdf9bfdc8ecda46e9dd6554a268af441f04c2a24fe75d73f2affc2e5260ffd7 | extracted tree with .blend (4), NO original archive; main .blend: Lilith futa.blend |
| ~/workspace/xxxsl-acquisition/she-hulk/ | 1 | 1972628932 | 1.84 GiB | 4f7f011644e6d5658bef484063ec9e5eda468df45cc0734e27d08b3509187792 | blend only (single file, no archive); main .blend: shehulk.blend |
| ~/workspace/xxxsl-acquisition/marisa/ | 35 | 1380510475 | 1.29 GiB | e1d1193a50d88d9398146e30f45bdd07b36dc78c2731b2be8452f4fdac22f532 | extracted tree with .blend (1), NO original archive; main .blend: SF6_Marisa_v1.0.blend |
| ~/workspace/xxxsl-acquisition/shadowheart/ | 106 | 800857071 | 763.76 MiB | 0e1a064559aee05d39fce89495363fb5fc62832db40f0c2bf7c3d937430fc2bc | extracted tree with .blend (1), NO original archive; main .blend: Shadowheart_model.blend |
| ~/workspace/xxxsl-acquisition/tsukushi/ | 1 | 722289412 | 688.83 MiB | ecd70b2b75decc8f4b953a6fb552480758ed2ff637821365eed8a90791f5d0b9 | blend only (single file, no archive); main .blend: tsukushi_v1a.blend |
| ~/workspace/xxxsl-acquisition/menat/ | 60 | 567382936 | 541.10 MiB | af317f3c324c80a044cc538f6485db1aa9e7c0861b098f63feafcc9409240411 | extracted tree with .blend (1), NO original archive; main .blend: Menatsf5.blend |
| ~/workspace/xxxsl-acquisition/yennefer/ | 1 | 566644503 | 540.39 MiB | 54104d5bed54a28e94656ab586d4a9a9ea3e1d9e1c3b095e8952719c32bff21c | blend only (single file, no archive); main .blend: yennefer_v5.blend |
| ~/workspace/xxxsl-acquisition/katarin/ | 49 | 482772396 | 460.41 MiB | 5c340824fc9e67334bee59fafa812a65b58d40d17bbbe562c2a5732d923310aa | extracted tree with .blend (1), NO original archive; main .blend: Katarin.blend |
| ~/workspace/xxxsl-acquisition/helen-parr/ | 107 | 468823369 | 447.10 MiB | 2a9a24a1866aec608ecbdedac29b337119355a53f82f00cc36539c5210581c59 | ORIGINAL archive present (8) + extracted tree (no .blend); main archive: Helen_Parr_Elastigirl_v1.3.rar |
| ~/workspace/xxxsl-acquisition/mei/ | 1 | 443563044 | 423.01 MiB | 35acc41308287e5dfe4363abc9c1618e8e266959b3a025f280899911e8b14c35 | blend only (single file, no archive); main .blend: Mei_definitive.blend |
| ~/workspace/xxxsl-acquisition/female-draenei/ | 18 | 306170190 | 291.99 MiB | 5ab5f00f334e4d17e08f2d601d4b4a0fb632a784b96ae8ff3a5f852304e75fcb | ORIGINAL archive present (1) + extracted tree with .blend (1); main archive: rig_tools.zip |
| ~/workspace/xxxsl-acquisition/eirie/ | 80 | 260436604 | 248.37 MiB | c1252a250be3a5fc39f7de108f7e050ef04480a15cb9738e1ecf65a863ea007c | ORIGINAL archive present (2) + extracted tree (no .blend); main archive: eirie_kimotahla_for_genesis_8_female.zip |
| ~/workspace/xxxsl-acquisition/caldreth/ | 77 | 229852184 | 219.20 MiB |  | extracted tree ONLY — NO original archive, NO .blend; — |
| ~/workspace/xxxsl-acquisition/laura/ | 1 | 209575878 | 199.87 MiB | c5aaaa7d5482f7eaa925dc986bbbb1c1c73ba84de28a28021d3a2664f3de307b | blend only (single file, no archive); main .blend: SFV_LAURA_BIKINI1.blend |
| ~/workspace/xxxsl-acquisition/components/ | 405 | 196060611 | 186.98 MiB | 73f1baf23ca3de6998df32a276bb64cb6c9b594174fb011d9b58d0f0208b2bba | extracted tree with .blend (1), NO original archive; main .blend: katarin_components_pilot.blend |
| ~/workspace/xxxsl-acquisition/midna/ | 23 | 186519026 | 177.88 MiB | 37515c7d5f45d5a7621f0c83ae1361cdcb8a8df6ede4d7c7dd849fd29d7461b5 | extracted tree with .blend (1), NO original archive; main .blend: Midna-2.3.blend |
| ~/workspace/xxxsl-acquisition/elastigirl-definitive/ | 1 | 135489196 | 129.21 MiB | 98ec56d03795bc8a6e3cd91f1849e5adb6629920f744aa9308b7168e9b97d021 | blend only (single file, no archive); main .blend: SKD_HELEN_DEFINITIVE_V1.blend |
| ~/workspace/xxxsl-acquisition/meena/ | 224 | 122063473 | 116.41 MiB |  | extracted tree ONLY — NO original archive, NO .blend; — |
| ~/workspace/xxxsl-acquisition/frieren/ | 25 | 114632385 | 109.32 MiB | f1f5b9da9fcfbb68fb6e2ef16d39e6111355c8cce68013d862759546404afcd5 | extracted tree with .blend (1), NO original archive; main .blend: Frieren rig.blend |
| ~/workspace/xxxsl-acquisition/lilith/ | 1 | 107796896 | 102.80 MiB | b72a60d8361b77078acb5b8397aa139a06b599a0a55ee195e7c46f0155098318 | blend only (single file, no archive); main .blend: Lilith_V2.0.blend |
| ~/workspace/xxxsl-acquisition/nanami/ | 87 | 94556417 | 90.18 MiB |  | extracted tree ONLY — NO original archive, NO .blend; — |
| ~/workspace/xxxsl-acquisition/arzu/ | 86 | 75245069 | 71.76 MiB |  | extracted tree ONLY — NO original archive, NO .blend; — |
| ~/workspace/xxxsl-acquisition/gymbo-female-bodybuilder/ | 3 | 45712220 | 43.59 MiB |  | extracted tree ONLY — NO original archive, NO .blend; — |
| ~/workspace/xxxsl-acquisition/gymbo-fantasy-fbb/ | 3 | 45680672 | 43.56 MiB |  | extracted tree ONLY — NO original archive, NO .blend; — |
| ~/workspace/xxxsl-acquisition/master-raven-shinteo/ | 116 | 42364595 | 40.40 MiB | 041871e6b6a690fed148ccfc10222874ed6b5d53b79f65a4f4028cad3fccfe84 | ORIGINAL archive present (1) + extracted tree (no .blend); main archive: master-raven-shinteo.zip |
| ~/workspace/xxxsl-acquisition/thicc-spooky/ | 7 | 33446659 | 31.90 MiB | f6a7f581d8f356acc18821f459a16bfee61474e75c2739d0076adfeaaaf3ecfb | extracted tree with .blend (1), NO original archive; main .blend: SpookyFinal.blend |
| ~/workspace/xxxsl-acquisition/urbosa-shinteo/ | 134 | 26830107 | 25.59 MiB | c5b0d278bc71886d6cc798ffe2e1c1d73b6f5aa97c5f6ce4b467e159b278d335 | ORIGINAL archive present (1) + extracted tree (no .blend); main archive: urbosa-shinteo.zip |
| ~/workspace/xxxsl-acquisition/work/ | 24 | 741805 | 724.42 KiB |  | extracted tree ONLY — NO original archive, NO .blend; — |

### 2.1 Per-folder archive / .blend detail (every archive and every .blend, hashed)

#### lilith-rework/ — 165 files, 4715760740 bytes (4.39 GiB)

| path | size (bytes) | size | sha256 | notes |
|---|---:|---|---|---|
| lilith-rework/lilith_rework_d0.blend | 26540964 | 25.31 MiB | c8c53e8aa58455af0b377e5231f8235cfd3289159d9e4a8c1698dfdef3d668fc | .blend |
| lilith-rework/main/Lilith futa.blend | 1436393924 | 1.34 GiB | 9bdf9bfdc8ecda46e9dd6554a268af441f04c2a24fe75d73f2affc2e5260ffd7 | .blend |
| lilith-rework/main/Lilith.blend | 1415747472 | 1.32 GiB | 6df099b4cbd9a4850b4d13c3f16d1d92d8c8cb9857575dc357c672300585843a | .blend |
| lilith-rework/toe-claws/Lilith.blend | 1076046856 | 1.00 GiB | 381c5105cb75df6c499e46df8c6bba320a01d0bbd1f96dfc1932547db9c863e7 | .blend |

#### she-hulk/ — 1 files, 1972628932 bytes (1.84 GiB)

| path | size (bytes) | size | sha256 | notes |
|---|---:|---|---|---|
| she-hulk/shehulk.blend | 1972628932 | 1.84 GiB | 4f7f011644e6d5658bef484063ec9e5eda468df45cc0734e27d08b3509187792 | .blend |

#### marisa/ — 35 files, 1380510475 bytes (1.29 GiB)

| path | size (bytes) | size | sha256 | notes |
|---|---:|---|---|---|
| marisa/SF6_Marisa_v1.0.blend | 79381953 | 75.70 MiB | e1d1193a50d88d9398146e30f45bdd07b36dc78c2731b2be8452f4fdac22f532 | .blend |

#### shadowheart/ — 106 files, 800857071 bytes (763.76 MiB)

| path | size (bytes) | size | sha256 | notes |
|---|---:|---|---|---|
| shadowheart/Shadowheart_model.blend | 308028471 | 293.76 MiB | 0e1a064559aee05d39fce89495363fb5fc62832db40f0c2bf7c3d937430fc2bc | .blend |

#### tsukushi/ — 1 files, 722289412 bytes (688.83 MiB)

| path | size (bytes) | size | sha256 | notes |
|---|---:|---|---|---|
| tsukushi/tsukushi_v1a.blend | 722289412 | 688.83 MiB | ecd70b2b75decc8f4b953a6fb552480758ed2ff637821365eed8a90791f5d0b9 | .blend |

#### menat/ — 60 files, 567382936 bytes (541.10 MiB)

| path | size (bytes) | size | sha256 | notes |
|---|---:|---|---|---|
| menat/Menatsf5.blend | 120784102 | 115.19 MiB | af317f3c324c80a044cc538f6485db1aa9e7c0861b098f63feafcc9409240411 | .blend |

#### yennefer/ — 1 files, 566644503 bytes (540.39 MiB)

| path | size (bytes) | size | sha256 | notes |
|---|---:|---|---|---|
| yennefer/yennefer_v5.blend | 566644503 | 540.39 MiB | 54104d5bed54a28e94656ab586d4a9a9ea3e1d9e1c3b095e8952719c32bff21c | .blend |

#### katarin/ — 49 files, 482772396 bytes (460.41 MiB)

| path | size (bytes) | size | sha256 | notes |
|---|---:|---|---|---|
| katarin/Katarin-Full/Katarin.blend | 198745899 | 189.54 MiB | 5c340824fc9e67334bee59fafa812a65b58d40d17bbbe562c2a5732d923310aa | .blend |

#### helen-parr/ — 107 files, 468823369 bytes (447.10 MiB)

| path | size (bytes) | size | sha256 | notes |
|---|---:|---|---|---|
| helen-parr/Helen_Parr_Elastigirl_V1.0.rar | 24957384 | 23.80 MiB | f174e9c6be4bc72a006a8ea797e19b02177e41067b738f1ac2ee41cfa147931b | ORIGINAL archive |
| helen-parr/Helen_Parr_Elastigirl_v1.1.rar | 24933685 | 23.78 MiB | f46448987802a7422f06618c73d141e1cc326243f0ba6d2005a5e4e38520ae37 | ORIGINAL archive |
| helen-parr/Helen_Parr_Elastigirl_v1.2.rar | 25039685 | 23.88 MiB | 5c9e86e25d9baf1103a54fcaa94072227d4209cae1d6690627dd4f1f86042c11 | ORIGINAL archive |
| helen-parr/Helen_Parr_Elastigirl_v1.3.rar | 25041410 | 23.88 MiB | 2a9a24a1866aec608ecbdedac29b337119355a53f82f00cc36539c5210581c59 | ORIGINAL archive |
| helen-parr/Helen_Parr_Elastigirl_v1.4.rar | 24891572 | 23.74 MiB | 26c6255eaf249b564a0694f8109e5258b52dc053e323b576c49a5da95aac9d4b | ORIGINAL archive |
| helen-parr/Helen_Parr_Elastigirl_v1.5.rar | 10757248 | 10.26 MiB | 8f245071d1980c4c3a886f46f097d6bd52a65a821ca0f26ecefe9e3e589715a9 | ORIGINAL archive |
| helen-parr/Helen_Parr_Elastigirl_v1.5b.rar | 10758679 | 10.26 MiB | b1958d92e3732b4ab7eb5eeb00ea64f59cbeefcfa54daae3a24ee83796bec0de | ORIGINAL archive |
| helen-parr/Helen_Parr_GMod_port.rar | 10780038 | 10.28 MiB | a11133b0e4a1397152fd6c4691d3b6df3f72feebe84fdb5fd2da7033fc9686f8 | ORIGINAL archive |

#### mei/ — 1 files, 443563044 bytes (423.01 MiB)

| path | size (bytes) | size | sha256 | notes |
|---|---:|---|---|---|
| mei/Mei_definitive.blend | 443563044 | 423.01 MiB | 35acc41308287e5dfe4363abc9c1618e8e266959b3a025f280899911e8b14c35 | .blend |

#### female-draenei/ — 18 files, 306170190 bytes (291.99 MiB)

| path | size (bytes) | size | sha256 | notes |
|---|---:|---|---|---|
| female-draenei/female_draenei_v7.blend | 305856824 | 291.69 MiB | 122ef0f8c1538a5215c5cdc943ef7fecdf0791a3f3e83ecb005f27d66512cded | .blend |
| female-draenei/rig_tools.zip | 17436 | 17.03 KiB | 5ab5f00f334e4d17e08f2d601d4b4a0fb632a784b96ae8ff3a5f852304e75fcb | ORIGINAL archive |

#### eirie/ — 80 files, 260436604 bytes (248.37 MiB)

| path | size (bytes) | size | sha256 | notes |
|---|---:|---|---|---|
| eirie/eirie_kimotahla_for_genesis_8_female.zip | 51443640 | 49.06 MiB | c1252a250be3a5fc39f7de108f7e050ef04480a15cb9738e1ecf65a863ea007c | ORIGINAL archive |
| eirie/repo-read-check/reassembled.zip | 51443640 | 49.06 MiB | c1252a250be3a5fc39f7de108f7e050ef04480a15cb9738e1ecf65a863ea007c | ORIGINAL archive |

#### caldreth/ — 77 files, 229852184 bytes (219.20 MiB)

No .zip/.rar/.7z archive and no .blend in this folder: extracted asset tree only.

Largest file (not hashed, not archive/blend type): `caldreth/caldreth_dazv4/usermod/materials/models/lordaardvark/fallenthrone/caldreth/outfit_panties_d.vtf` — 16777440 bytes (16.00 MiB).

#### laura/ — 1 files, 209575878 bytes (199.87 MiB)

| path | size (bytes) | size | sha256 | notes |
|---|---:|---|---|---|
| laura/SFV_LAURA_BIKINI1.blend | 209575878 | 199.87 MiB | c5aaaa7d5482f7eaa925dc986bbbb1c1c73ba84de28a28021d3a2664f3de307b | .blend |

#### components/ — 405 files, 196060611 bytes (186.98 MiB)

| path | size (bytes) | size | sha256 | notes |
|---|---:|---|---|---|
| components/pilot/katarin_components_pilot.blend | 190546413 | 181.72 MiB | 73f1baf23ca3de6998df32a276bb64cb6c9b594174fb011d9b58d0f0208b2bba | .blend |

#### midna/ — 23 files, 186519026 bytes (177.88 MiB)

| path | size (bytes) | size | sha256 | notes |
|---|---:|---|---|---|
| midna/3D/Midna-2.3.blend | 22908592 | 21.85 MiB | 37515c7d5f45d5a7621f0c83ae1361cdcb8a8df6ede4d7c7dd849fd29d7461b5 | .blend |

#### elastigirl-definitive/ — 1 files, 135489196 bytes (129.21 MiB)

| path | size (bytes) | size | sha256 | notes |
|---|---:|---|---|---|
| elastigirl-definitive/SKD_HELEN_DEFINITIVE_V1.blend | 135489196 | 129.21 MiB | 98ec56d03795bc8a6e3cd91f1849e5adb6629920f744aa9308b7168e9b97d021 | .blend |

#### meena/ — 224 files, 122063473 bytes (116.41 MiB)

No .zip/.rar/.7z archive and no .blend in this folder: extracted asset tree only.

Largest file (not hashed, not archive/blend type): `meena/data/ZaapZone/Meena/Meena G8 Brows/Meena Brows.dsf` — 30417159 bytes (29.01 MiB).

#### frieren/ — 25 files, 114632385 bytes (109.32 MiB)

| path | size (bytes) | size | sha256 | notes |
|---|---:|---|---|---|
| frieren/Frieren rig.blend | 50758921 | 48.41 MiB | f1f5b9da9fcfbb68fb6e2ef16d39e6111355c8cce68013d862759546404afcd5 | .blend |

#### lilith/ — 1 files, 107796896 bytes (102.80 MiB)

| path | size (bytes) | size | sha256 | notes |
|---|---:|---|---|---|
| lilith/Lilith_V2.0.blend | 107796896 | 102.80 MiB | b72a60d8361b77078acb5b8397aa139a06b599a0a55ee195e7c46f0155098318 | .blend |

#### nanami/ — 87 files, 94556417 bytes (90.18 MiB)

No .zip/.rar/.7z archive and no .blend in this folder: extracted asset tree only.

Largest file (not hashed, not archive/blend type): `nanami/Nanami G8F/Nanami For Genesis 8 Female/data/Voyage/Nanami/Nanami Eyebrows/Nanami Eyebrows_221429.dsf` — 11110731 bytes (10.60 MiB).

#### arzu/ — 86 files, 75245069 bytes (71.76 MiB)

No .zip/.rar/.7z archive and no .blend in this folder: extracted asset tree only.

Largest file (not hashed, not archive/blend type): `arzu/Arzu G8F/Arzu For Genesis 8 Female/Runtime/Textures/GordoElcorado/Arzu/Arzu FaceS_1001.jpg` — 5494452 bytes (5.24 MiB).

#### gymbo-female-bodybuilder/ — 3 files, 45712220 bytes (43.59 MiB)

No .zip/.rar/.7z archive and no .blend in this folder: extracted asset tree only.

Largest file (not hashed, not archive/blend type): `gymbo-female-bodybuilder/Female Bodybuilder Body Morph/data/Daz 3D/Genesis 8/Female/Morphs/Gymbo/Female Bodybuilder Morph.dhdm` — 44571934 bytes (42.51 MiB).

#### gymbo-fantasy-fbb/ — 3 files, 45680672 bytes (43.56 MiB)

No .zip/.rar/.7z archive and no .blend in this folder: extracted asset tree only.

Largest file (not hashed, not archive/blend type): `gymbo-fantasy-fbb/Fantasy Female Bodybuilder Morph/data/Daz 3D/Genesis 8/Female/Morphs/Gymbo/Fantasy Female Bodybuilder Morph.dhdm` — 44556928 bytes (42.49 MiB).

#### master-raven-shinteo/ — 116 files, 42364595 bytes (40.40 MiB)

| path | size (bytes) | size | sha256 | notes |
|---|---:|---|---|---|
| master-raven-shinteo/master-raven-shinteo.zip | 20358288 | 19.42 MiB | 041871e6b6a690fed148ccfc10222874ed6b5d53b79f65a4f4028cad3fccfe84 | ORIGINAL archive |

#### thicc-spooky/ — 7 files, 33446659 bytes (31.90 MiB)

| path | size (bytes) | size | sha256 | notes |
|---|---:|---|---|---|
| thicc-spooky/SpookyFinal.blend | 25395844 | 24.22 MiB | f6a7f581d8f356acc18821f459a16bfee61474e75c2739d0076adfeaaaf3ecfb | .blend |

#### urbosa-shinteo/ — 134 files, 26830107 bytes (25.59 MiB)

| path | size (bytes) | size | sha256 | notes |
|---|---:|---|---|---|
| urbosa-shinteo/urbosa-shinteo.zip | 12831180 | 12.24 MiB | c5b0d278bc71886d6cc798ffe2e1c1d73b6f5aa97c5f6ce4b467e159b278d335 | ORIGINAL archive |

#### work/ — 24 files, 741805 bytes (724.42 KiB)

No .zip/.rar/.7z archive and no .blend in this folder: extracted asset tree only.

Largest file (not hashed, not archive/blend type): `work/yennefer_inspect.json` — 231535 bytes (226.11 KiB).

## 3. Method / limits

- Counts and sizes from a full recursive walk of both trees in this session; hashes are SHA-256 computed in this session (hashing every .bvh was excluded by the brief: BVH trees are counted, sized, and 3 samples hashed).
- No .fbx or .7z files exist in either tree, so no rows for those types appear.
- Classification words: 'original archive' means a .zip/.rar/.7z file present on disk in that folder; it is not a claim about provenance beyond presence. 'Extracted tree' means loose asset files alongside / instead of an archive.

