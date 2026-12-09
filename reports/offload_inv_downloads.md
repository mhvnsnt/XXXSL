# XXXSL Offload Inventory — Downloads / Pieces / Staging (inventory only)

Generated: 2026-12-09 (America/Chicago date in task handoff). Method: `ls`/`du`/`find` + `sha256sum` on archive/original files only (zip, rar, 7z, blend, glb, fbx, tar, gz). No git commands were run. No files were deleted, moved, or modified (except this report). Sizes are exact bytes unless noted as du human size.

## Highlights / confirmations requested

- **sess-2733032449 — TDA Onryou Luka CONFIRMED:** `browser-download-20261208T154007.814835290Z-4-model_dl_tda_onryou_luka_by_elina002_dbrbm7o.zip`, 23,086,628 bytes, sha256 in Table 1 below.
- **sess-3001141979:** 17 files, 2,514,281,703 bytes total (~2.4G du). Dominated by shehulk.7z (693,209,679), Lilith.rar (687,299,010), PowerGirl.blend (417,957,793), female_draenei_v7.blend (305,856,824), plus 8 Helen Parr / helen .rar versions — see detail table.
- **sess-3291736581:** 10 files, 3,486,056,999 bytes total (~3.3G du). Katarin, Yennefer + Yennefer textures, Menat textures (marisa-textures rar), Lilith V2 blend + textures_v2.0, Caldreth, Gerudo pack blend, Master Raven AD-8 zip — see detail table.
- **Gerudo pack:** exactly `sess-3291736581/browser-download-20261208T073027.596137187Z-5-Gerudo_pack_JTFrLZu.blend` (29,149,191 bytes). No other Gerudo-named archive found in browser_downloads.
- **Master Raven AD-8:** exactly `sess-3291736581/browser-download-20261208T073140.752783674Z-6-Tekken_7_Master_Raven_Blender_Model_Ported_by_AD-8_Renders.zip` (215,203,943 bytes). Distinct from the DAZ Master_Raven.zip in sess-2733032449 and the Master Raven preview PNGs in node-session-b8b0c51b.
- **Duplicate hashes (same content, multiple sessions):** Eirie zip identical in sess-2930997473 and sess-875491158; Urbosa, Noctheria, Elena, Vida, Monstergirl, Succubus, Succubus-Boss, Morwenna, Serana, Jeanette, Shalltear, Arzu each appear 2-3x across sessions with identical sha256 (see tables — hash equality is the proof). rig_tools.zip duplicates within sess-3001141979 itself.

## 1. ~/workspace/browser_downloads/ — 18 folders, 8.5G du total

### node-session-207bbb00-cbda-4916-90ed-734883a5255f — 1 files, 319,109 bytes

| path | size (bytes) | sha256 | notes |
|---|---:|---|---|
| browser_downloads/node-session-207bbb00-cbda-4916-90ed-734883a5255f/browser-download-20261207T010746.365236436Z-0-0001-0100_sTvpJ44.webm | 319,109 | — (not archive type; not hashed) | download suffix: 0-0001-0100_sTvpJ44.webm |

### node-session-2283d39f-6f9f-4bf6-a6c3-656897f8cd64 — 2 files, 33,411,537 bytes

| path | size (bytes) | sha256 | notes |
|---|---:|---|---|
| browser_downloads/node-session-2283d39f-6f9f-4bf6-a6c3-656897f8cd64/browser-download-20261208T163434.327359911Z-16-nocturna.zip | 8,779,982 | 23690e11cfa54208fa7aee11d75b729db6eac52d86efaacb0469fe229007cd87 | download suffix: 16-nocturna.zip |
| browser_downloads/node-session-2283d39f-6f9f-4bf6-a6c3-656897f8cd64/browser-download-20261208T163731.684783826Z-20-shortstack-goblin-girl.zip | 24,631,555 | 304c9027ca82aeb14e7c5b863a076f80ba52af33b9b249c5c602595f5fe556fc | download suffix: 20-shortstack-goblin-girl.zip |

### node-session-242283cc-61ab-4686-a569-c939f93b9788 — 2 files, 21,250,205 bytes

| path | size (bytes) | sha256 | notes |
|---|---:|---|---|
| browser_downloads/node-session-242283cc-61ab-4686-a569-c939f93b9788/browser-download-20261208T154846.888088010Z-5-elenastreet-fighter.zip | 13,705,297 | b7464ed3a19add154cb0e9754541302a70c95e33a83c8c2bf28ee1fe496653f4 | download suffix: 5-elenastreet-fighter.zip |
| browser_downloads/node-session-242283cc-61ab-4686-a569-c939f93b9788/browser-download-20261208T154951.002102023Z-6-vida.zip | 7,544,908 | 466703fe5dad5fa6e13761f84c844fb1294181d363f03720ddc8223644ad5282 | download suffix: 6-vida.zip |

### node-session-25b97f1d-a016-4d30-9a36-85cb9335dc94 — 15 files, 282,800,591 bytes

| path | size (bytes) | sha256 | notes |
|---|---:|---|---|
| browser_downloads/node-session-25b97f1d-a016-4d30-9a36-85cb9335dc94/browser-download-20261208T155925.666652458Z-0-monstergirl.zip | 12,078,321 | 0f7b93c47aa2fe0c2ad63a36467be4409e497eb81eee74a8d27b975e2ff40562 | download suffix: 0-monstergirl.zip |
| browser_downloads/node-session-25b97f1d-a016-4d30-9a36-85cb9335dc94/browser-download-20261208T160003.771807230Z-1-succubus.zip | 4,566,701 | 2bf1000e43b66de351f64cf63844dbf6057f6e92a5d07cfe20bb2701b5810d55 | download suffix: 1-succubus.zip |
| browser_downloads/node-session-25b97f1d-a016-4d30-9a36-85cb9335dc94/browser-download-20261208T160052.800497716Z-2-succubus-boss-for-model-engine.zip | 929,518 | 61b65d4b855cb12eada6ad6d748204611170cf2165376e10075c57611814c1dc | download suffix: 2-succubus-boss-for-model-engine.zip |
| browser_downloads/node-session-25b97f1d-a016-4d30-9a36-85cb9335dc94/browser-download-20261208T160307.733849741Z-3-revised-sheeva-mk9.zip | 37,209,969 | df4324f27986b8d50084a9ee5513c72031f57d5047f1487de57b9b055d9fdec4 | download suffix: 3-revised-sheeva-mk9.zip |
| browser_downloads/node-session-25b97f1d-a016-4d30-9a36-85cb9335dc94/browser-download-20261208T160435.318601825Z-4-breath-of-the-wild-urbosa.zip | 10,467,416 | bd29f12407ba47f32fd27dd4e5bc93ef2d2bbcc4878885fcaa5544c53aaf040d | download suffix: 4-breath-of-the-wild-urbosa.zip |
| browser_downloads/node-session-25b97f1d-a016-4d30-9a36-85cb9335dc94/browser-download-20261208T161841.418404908Z-5-noctheria-the-faceless-sovereign.zip | 50,114,157 | 5729c3697667bda67400ba92cc5ae56e7665ea46f8d7700d3309f168981d72dc | download suffix: 5-noctheria-the-faceless-sovereign.zip |
| browser_downloads/node-session-25b97f1d-a016-4d30-9a36-85cb9335dc94/browser-download-20261208T162009.244362558Z-6-sheva-alomar-re5.zip | 16,175,091 | 6406682599498c9212fb061c44facb54be645bdb48ebd6bf5cb83dae79532dcb | download suffix: 6-sheva-alomar-re5.zip |
| browser_downloads/node-session-25b97f1d-a016-4d30-9a36-85cb9335dc94/browser-download-20261208T162141.733929336Z-7-morwenna-the-pale-widow.zip | 26,358,648 | 4e1dd6ed699d9000fc4bfe01417f2be67b599e9c32796821a14b8d37816a9ac9 | download suffix: 7-morwenna-the-pale-widow.zip |
| browser_downloads/node-session-25b97f1d-a016-4d30-9a36-85cb9335dc94/browser-download-20261208T162302.717907748Z-8-serana-the-vampire.zip | 5,732,170 | a4e50ccb5081790710f03d27c4239af60f5eac8a6e1fe5bed65a108246405174 | download suffix: 8-serana-the-vampire.zip |
| browser_downloads/node-session-25b97f1d-a016-4d30-9a36-85cb9335dc94/browser-download-20261208T162507.718319908Z-9-jeanette-voerman.zip | 42,091,342 | ef394f45640a4f47a38ff3137156b4b5703cd68f0f5e3ba7935f768e37f45cbb | download suffix: 9-jeanette-voerman.zip |
| browser_downloads/node-session-25b97f1d-a016-4d30-9a36-85cb9335dc94/browser-download-20261208T162549.122012834Z-10-shalltear-bloodfallen.zip | 3,784,486 | acf4194ce4a99787884f19acd18a9fd8607a84d7216899fb1d25cdd1cf7eed8f | download suffix: 10-shalltear-bloodfallen.zip |
| browser_downloads/node-session-25b97f1d-a016-4d30-9a36-85cb9335dc94/browser-download-20261208T162644.029570177Z-11-vampire-remade.zip | 6,413,149 | cb85c870755c5f888f6c4584a826a429feb1d53c034a94d0e5b397be49060f12 | download suffix: 11-vampire-remade.zip |
| browser_downloads/node-session-25b97f1d-a016-4d30-9a36-85cb9335dc94/browser-download-20261208T162829.419405509Z-12-ninja-vampire-girl.zip | 23,584,667 | 83274ffd58e194c906341737c443fc790ec2d4465d1b5c485a50f89739d8393f | download suffix: 12-ninja-vampire-girl.zip |
| browser_downloads/node-session-25b97f1d-a016-4d30-9a36-85cb9335dc94/browser-download-20261208T163032.332876646Z-13-velixia-the-pink-skull-siren.zip | 31,288,497 | 632f9180755cd49bab5a4ddcb18930f89f3ad8b1832ad990d17f61d76f69fc80 | download suffix: 13-velixia-the-pink-skull-siren.zip |
| browser_downloads/node-session-25b97f1d-a016-4d30-9a36-85cb9335dc94/browser-download-20261208T163129.232156935Z-14-stylized-spectral-goth-punk-3d-character.zip | 12,006,459 | dc8e3b35834b2662610dd170c33a10fbfb1af7fb6976352b018ce2827f523961 | download suffix: 14-stylized-spectral-goth-punk-3d-character.zip |

### node-session-650b85a5-05d2-4ab4-b29b-ac27f7248722 — 12 files, 66,271,783 bytes

| path | size (bytes) | sha256 | notes |
|---|---:|---|---|
| browser_downloads/node-session-650b85a5-05d2-4ab4-b29b-ac27f7248722/browser-download-20261208T172422.341222660Z-48-beautiful-athletic-woman-with-paddle-01.jpg | 37,324 | — (not archive type; not hashed) | download suffix: 48-beautiful-athletic-woman-with-paddle-01.jpg |
| browser_downloads/node-session-650b85a5-05d2-4ab4-b29b-ac27f7248722/browser-download-20261208T172513.127547087Z-49-breath-of-the-wild-urbosa.zip | 10,467,416 | bd29f12407ba47f32fd27dd4e5bc93ef2d2bbcc4878885fcaa5544c53aaf040d | download suffix: 49-breath-of-the-wild-urbosa.zip |
| browser_downloads/node-session-650b85a5-05d2-4ab4-b29b-ac27f7248722/browser-download-20261208T172613.934728810Z-51-smutbase-cover_GTj0sn8.png | 153,693 | — (not archive type; not hashed) | download suffix: 51-smutbase-cover_GTj0sn8.png |
| browser_downloads/node-session-650b85a5-05d2-4ab4-b29b-ac27f7248722/browser-download-20261208T172718.253361200Z-52-Salute_-_OW2_VjhysVp.png | 753,643 | — (not archive type; not hashed) | download suffix: 52-Salute_-_OW2_VjhysVp.png |
| browser_downloads/node-session-650b85a5-05d2-4ab4-b29b-ac27f7248722/browser-download-20261208T172730.920839987Z-53-the-beautiful-women-01.jpg | 22,221 | — (not archive type; not hashed) | download suffix: 53-the-beautiful-women-01.jpg |
| browser_downloads/node-session-650b85a5-05d2-4ab4-b29b-ac27f7248722/browser-download-20261208T172832.432607073Z-54-portraitcropped400.png | 162,719 | — (not archive type; not hashed) | download suffix: 54-portraitcropped400.png |
| browser_downloads/node-session-650b85a5-05d2-4ab4-b29b-ac27f7248722/browser-download-20261208T172952.520192052Z-55-Elsa_thumb.png | 3,541,448 | — (not archive type; not hashed) | download suffix: 55-Elsa_thumb.png |
| browser_downloads/node-session-650b85a5-05d2-4ab4-b29b-ac27f7248722/browser-download-20261208T173203.856101415Z-56-mei_costumes_thumb.png | 367,585 | — (not archive type; not hashed) | download suffix: 56-mei_costumes_thumb.png |
| browser_downloads/node-session-650b85a5-05d2-4ab4-b29b-ac27f7248722/browser-download-20261208T173322.768430393Z-57-free-realistic-female-korean-naked-01.jpg | 168,515 | — (not archive type; not hashed) | download suffix: 57-free-realistic-female-korean-naked-01.jpg |
| browser_downloads/node-session-650b85a5-05d2-4ab4-b29b-ac27f7248722/browser-download-20261208T173515.162250558Z-58-noctheria-the-faceless-sovereign.zip | 50,114,157 | 5729c3697667bda67400ba92cc5ae56e7665ea46f8d7700d3309f168981d72dc | download suffix: 58-noctheria-the-faceless-sovereign.zip |
| browser_downloads/node-session-650b85a5-05d2-4ab4-b29b-ac27f7248722/browser-download-20261208T173526.420772579Z-59-beautiful-asian-girl-01.jpg | 130,369 | — (not archive type; not hashed) | download suffix: 59-beautiful-asian-girl-01.jpg |
| browser_downloads/node-session-650b85a5-05d2-4ab4-b29b-ac27f7248722/browser-download-20261208T173636.650432888Z-60-Preview_mK5WI4V_thumb.png | 352,693 | — (not archive type; not hashed) | download suffix: 60-Preview_mK5WI4V_thumb.png |

### node-session-72ee9b55-8c40-47e3-b25d-1bfb2c51d9d6 — 4 files, 145,743,782 bytes

| path | size (bytes) | sha256 | notes |
|---|---:|---|---|
| browser_downloads/node-session-72ee9b55-8c40-47e3-b25d-1bfb2c51d9d6/browser-download-20261208T164421.035435892Z-24-duskrella-the-ashen-whisper.zip | 22,013,952 | 4ccf4bc897e504b220e016890d16da4a338fa88aa3075b01d799974d79f5cba8 | download suffix: 24-duskrella-the-ashen-whisper.zip |
| browser_downloads/node-session-72ee9b55-8c40-47e3-b25d-1bfb2c51d9d6/browser-download-20261208T164558.444470634Z-26-arzu_20for_20genesis_208_20female.zip | 64,355,616 | ca8a1c8098d41a30e44734897832526bb5d079fb9853f538f440e9111312227e | download suffix: 26-arzu_20for_20genesis_208_20female.zip |
| browser_downloads/node-session-72ee9b55-8c40-47e3-b25d-1bfb2c51d9d6/browser-download-20261208T164708.023921369Z-27-scarlet-witch-seaside-sorceress.zip | 40,203,416 | 5a61c08cdf10d7c7f5ca26a6d77808fe41957400cb681ef941af89ee1ec4979e | download suffix: 27-scarlet-witch-seaside-sorceress.zip |
| browser_downloads/node-session-72ee9b55-8c40-47e3-b25d-1bfb2c51d9d6/browser-download-20261208T165037.121236602Z-30-ice-witch.zip | 19,170,798 | cb6a8745cb476057931880f19b72e1f14f213386fec77f577637ec17d92743b0 | download suffix: 30-ice-witch.zip |

### node-session-84717e3b-6d94-45e4-b065-88fa4ebc9d39 — 11 files, 41,042,645 bytes

| path | size (bytes) | sha256 | notes |
|---|---:|---|---|
| browser_downloads/node-session-84717e3b-6d94-45e4-b065-88fa4ebc9d39/browser-download-20261208T170313.837434608Z-35-elenastreet-fighter.zip | 13,705,297 | b7464ed3a19add154cb0e9754541302a70c95e33a83c8c2bf28ee1fe496653f4 | download suffix: 35-elenastreet-fighter.zip |
| browser_downloads/node-session-84717e3b-6d94-45e4-b065-88fa4ebc9d39/browser-download-20261208T170514.556026041Z-36-vida.zip | 7,544,908 | 466703fe5dad5fa6e13761f84c844fb1294181d363f03720ddc8223644ad5282 | download suffix: 36-vida.zip |
| browser_downloads/node-session-84717e3b-6d94-45e4-b065-88fa4ebc9d39/browser-download-20261208T170934.118788568Z-37-aliyah-004-4d-volumetric-casual-dancing-woman-01.jpg | 67,927 | — (not archive type; not hashed) | download suffix: 37-aliyah-004-4d-volumetric-casual-dancing-woman-01.jpg |
| browser_downloads/node-session-84717e3b-6d94-45e4-b065-88fa4ebc9d39/browser-download-20261208T171109.358022430Z-39-monstergirl.zip | 12,078,321 | 0f7b93c47aa2fe0c2ad63a36467be4409e497eb81eee74a8d27b975e2ff40562 | download suffix: 39-monstergirl.zip |
| browser_downloads/node-session-84717e3b-6d94-45e4-b065-88fa4ebc9d39/browser-download-20261208T171252.958076280Z-40-carla-rigged-001-rigged-3d-office-woman-01.jpg | 16,294 | — (not archive type; not hashed) | download suffix: 40-carla-rigged-001-rigged-3d-office-woman-01.jpg |
| browser_downloads/node-session-84717e3b-6d94-45e4-b065-88fa4ebc9d39/browser-download-20261208T171415.929901698Z-41-succubus.zip | 4,566,701 | 2bf1000e43b66de351f64cf63844dbf6057f6e92a5d07cfe20bb2701b5810d55 | download suffix: 41-succubus.zip |
| browser_downloads/node-session-84717e3b-6d94-45e4-b065-88fa4ebc9d39/browser-download-20261208T171514.542557027Z-42-renders.jpg | 431,469 | — (not archive type; not hashed) | download suffix: 42-renders.jpg |
| browser_downloads/node-session-84717e3b-6d94-45e4-b065-88fa4ebc9d39/browser-download-20261208T171520.253125833Z-43-alison-rigged-001-01.jpg | 50,781 | — (not archive type; not hashed) | download suffix: 43-alison-rigged-001-01.jpg |
| browser_downloads/node-session-84717e3b-6d94-45e4-b065-88fa4ebc9d39/browser-download-20261208T171627.718416644Z-44-succubus-boss-for-model-engine.zip | 929,518 | 61b65d4b855cb12eada6ad6d748204611170cf2165376e10075c57611814c1dc | download suffix: 44-succubus-boss-for-model-engine.zip |
| browser_downloads/node-session-84717e3b-6d94-45e4-b065-88fa4ebc9d39/browser-download-20261208T171751.748374272Z-45-Red0.33x_SFW.png | 1,636,222 | — (not archive type; not hashed) | download suffix: 45-Red0.33x_SFW.png |
| browser_downloads/node-session-84717e3b-6d94-45e4-b065-88fa4ebc9d39/browser-download-20261208T171810.128896114Z-46-mei-posed-001-01.jpg | 15,207 | — (not archive type; not hashed) | download suffix: 46-mei-posed-001-01.jpg |

### node-session-b3b441db-3a10-4240-b925-2b997d3fe636 — 26 files, 109,181,019 bytes

| path | size (bytes) | sha256 | notes |
|---|---:|---|---|
| browser_downloads/node-session-b3b441db-3a10-4240-b925-2b997d3fe636/browser-download-20261208T173822.363349247Z-61-eirie-kimotahla-for-genesis-8-female-01.jpg | 129,266 | — (not archive type; not hashed) | download suffix: 61-eirie-kimotahla-for-genesis-8-female-01.jpg |
| browser_downloads/node-session-b3b441db-3a10-4240-b925-2b997d3fe636/browser-download-20261208T173900.157997246Z-62-cloe_2_thumb.png | 3,432,924 | — (not archive type; not hashed) | download suffix: 62-cloe_2_thumb.png |
| browser_downloads/node-session-b3b441db-3a10-4240-b925-2b997d3fe636/browser-download-20261208T173956.461759133Z-63-morwenna-the-pale-widow.zip | 26,358,648 | 4e1dd6ed699d9000fc4bfe01417f2be67b599e9c32796821a14b8d37816a9ac9 | download suffix: 63-morwenna-the-pale-widow.zip |
| browser_downloads/node-session-b3b441db-3a10-4240-b925-2b997d3fe636/browser-download-20261208T173957.735410055Z-64-rose-for-genesis-8-female-01.jpg | 135,861 | — (not archive type; not hashed) | download suffix: 64-rose-for-genesis-8-female-01.jpg |
| browser_downloads/node-session-b3b441db-3a10-4240-b925-2b997d3fe636/browser-download-20261208T174015.453029783Z-65-olga_2_thumb.png | 1,035,571 | — (not archive type; not hashed) | download suffix: 65-olga_2_thumb.png |
| browser_downloads/node-session-b3b441db-3a10-4240-b925-2b997d3fe636/browser-download-20261208T174146.427752221Z-66-miamy-for-genesis-8-female-01.jpg | 55,166 | — (not archive type; not hashed) | download suffix: 66-miamy-for-genesis-8-female-01.jpg |
| browser_downloads/node-session-b3b441db-3a10-4240-b925-2b997d3fe636/browser-download-20261208T174246.854069278Z-67-serana-the-vampire.zip | 5,732,170 | a4e50ccb5081790710f03d27c4239af60f5eac8a6e1fe5bed65a108246405174 | download suffix: 67-serana-the-vampire.zip |
| browser_downloads/node-session-b3b441db-3a10-4240-b925-2b997d3fe636/browser-download-20261208T174409.047250381Z-68-connie-montberry-for-genesis-8-female-01.jpg | 139,269 | — (not archive type; not hashed) | download suffix: 68-connie-montberry-for-genesis-8-female-01.jpg |
| browser_downloads/node-session-b3b441db-3a10-4240-b925-2b997d3fe636/browser-download-20261208T174600.134254066Z-69-jeanette-voerman.zip | 42,091,342 | ef394f45640a4f47a38ff3137156b4b5703cd68f0f5e3ba7935f768e37f45cbb | download suffix: 69-jeanette-voerman.zip |
| browser_downloads/node-session-b3b441db-3a10-4240-b925-2b997d3fe636/browser-download-20261208T174642.262850971Z-70-olivia-rawenna-for-genesis-8-female-01.jpg | 118,013 | — (not archive type; not hashed) | download suffix: 70-olivia-rawenna-for-genesis-8-female-01.jpg |
| browser_downloads/node-session-b3b441db-3a10-4240-b925-2b997d3fe636/browser-download-20261208T174718.871588673Z-71-untitled_thumb_J3lifX3.png | 414,039 | — (not archive type; not hashed) | download suffix: 71-untitled_thumb_J3lifX3.png |
| browser_downloads/node-session-b3b441db-3a10-4240-b925-2b997d3fe636/browser-download-20261208T174824.743287302Z-72-shalltear-bloodfallen.zip | 3,784,486 | acf4194ce4a99787884f19acd18a9fd8607a84d7216899fb1d25cdd1cf7eed8f | download suffix: 72-shalltear-bloodfallen.zip |
| browser_downloads/node-session-b3b441db-3a10-4240-b925-2b997d3fe636/browser-download-20261208T174914.945914772Z-73-preview_00_thumb.png | 148,633 | — (not archive type; not hashed) | download suffix: 73-preview_00_thumb.png |
| browser_downloads/node-session-b3b441db-3a10-4240-b925-2b997d3fe636/browser-download-20261208T174915.258900833Z-74-sienna-thornbrook-for-genesis-8-female-01.jpg | 133,765 | — (not archive type; not hashed) | download suffix: 74-sienna-thornbrook-for-genesis-8-female-01.jpg |
| browser_downloads/node-session-b3b441db-3a10-4240-b925-2b997d3fe636/browser-download-20261208T175023.623491586Z-76-rachel-roseglow-for-g8f-01.jpg | 131,808 | — (not archive type; not hashed) | download suffix: 76-rachel-roseglow-for-g8f-01.jpg |
| browser_downloads/node-session-b3b441db-3a10-4240-b925-2b997d3fe636/browser-download-20261208T175035.036447190Z-77-mf1_4_ruinedpants_thumb.png | 422,729 | — (not archive type; not hashed) | download suffix: 77-mf1_4_ruinedpants_thumb.png |
| browser_downloads/node-session-b3b441db-3a10-4240-b925-2b997d3fe636/browser-download-20261208T175233.923641254Z-78-Kassandra_promo_CqJn4a1_thumb.png | 7,663,192 | — (not archive type; not hashed) | download suffix: 78-Kassandra_promo_CqJn4a1_thumb.png |
| browser_downloads/node-session-b3b441db-3a10-4240-b925-2b997d3fe636/browser-download-20261208T175549.517674254Z-79-Utimate_thumb.png | 8,043,216 | — (not archive type; not hashed) | download suffix: 79-Utimate_thumb.png |
| browser_downloads/node-session-b3b441db-3a10-4240-b925-2b997d3fe636/browser-download-20261208T175747.659982670Z-80-Cammy_sf6_default_thumb.png | 1,867,874 | — (not archive type; not hashed) | download suffix: 80-Cammy_sf6_default_thumb.png |
| browser_downloads/node-session-b3b441db-3a10-4240-b925-2b997d3fe636/browser-download-20261208T175853.425064601Z-81-Chun_Li_3_thumb.png | 2,878,963 | — (not archive type; not hashed) | download suffix: 81-Chun_Li_3_thumb.png |
| browser_downloads/node-session-b3b441db-3a10-4240-b925-2b997d3fe636/browser-download-20261208T180026.821975332Z-82-Twilek_Pink_thumb.png | 1,304,979 | — (not archive type; not hashed) | download suffix: 82-Twilek_Pink_thumb.png |
| browser_downloads/node-session-b3b441db-3a10-4240-b925-2b997d3fe636/browser-download-20261208T180125.323486665Z-83-Twilek_Violet_thumb.png | 1,277,262 | — (not archive type; not hashed) | download suffix: 83-Twilek_Violet_thumb.png |
| browser_downloads/node-session-b3b441db-3a10-4240-b925-2b997d3fe636/browser-download-20261208T180324.561110042Z-84-TinaAVA_bPQlzIZ.jpg | 41,552 | — (not archive type; not hashed) | download suffix: 84-TinaAVA_bPQlzIZ.jpg |
| browser_downloads/node-session-b3b441db-3a10-4240-b925-2b997d3fe636/browser-download-20261208T180453.926055291Z-85-ElsaSuit_thumb.png | 409,937 | — (not archive type; not hashed) | download suffix: 85-ElsaSuit_thumb.png |
| browser_downloads/node-session-b3b441db-3a10-4240-b925-2b997d3fe636/browser-download-20261208T180652.098081185Z-86-eve000000_thumb.png | 255,039 | — (not archive type; not hashed) | download suffix: 86-eve000000_thumb.png |
| browser_downloads/node-session-b3b441db-3a10-4240-b925-2b997d3fe636/browser-download-20261208T180843.580209388Z-87-Blender_Render_12_1_2026_11_17_26_PM_thumb.png | 1,175,315 | — (not archive type; not hashed) | download suffix: 87-Blender_Render_12_1_2026_11_17_26_PM_thumb.png |

### node-session-b8b0c51b-f756-4822-b126-21c2dadb10c3 — 9 files, 12,884,681 bytes

| path | size (bytes) | sha256 | notes |
|---|---:|---|---|
| browser_downloads/node-session-b8b0c51b-f756-4822-b126-21c2dadb10c3/browser-download-20261208T052457.899352970Z-6-2untitled_kX8mUwh_thumb.png | 6,374,790 | — (not archive type; not hashed) | download suffix: 6-2untitled_kX8mUwh_thumb.png |
| browser_downloads/node-session-b8b0c51b-f756-4822-b126-21c2dadb10c3/browser-download-20261208T052542.657589212Z-7-p2_HdWzl4x_thumb.png | 880,663 | — (not archive type; not hashed) | download suffix: 7-p2_HdWzl4x_thumb.png |
| browser_downloads/node-session-b8b0c51b-f756-4822-b126-21c2dadb10c3/browser-download-20261208T052630.163327582Z-8-T7_Master_Raven_Preview_1_thumb.png | 1,508,931 | — (not archive type; not hashed) | download suffix: 8-T7_Master_Raven_Preview_1_thumb.png |
| browser_downloads/node-session-b8b0c51b-f756-4822-b126-21c2dadb10c3/browser-download-20261208T052750.311934786Z-9-Caldreth_SFMLab_Big_03_thumb.png | 307,981 | — (not archive type; not hashed) | download suffix: 9-Caldreth_SFMLab_Big_03_thumb.png |
| browser_downloads/node-session-b8b0c51b-f756-4822-b126-21c2dadb10c3/browser-download-20261208T052827.453833422Z-10-da80hy6-8fbf46c9-4a86-4818-8dd8-dadb2e589135.jpg | 165,574 | — (not archive type; not hashed) | download suffix: 10-da80hy6-8fbf46c9-4a86-4818-8dd8-dadb2e589135.jpg |
| browser_downloads/node-session-b8b0c51b-f756-4822-b126-21c2dadb10c3/browser-download-20261208T052905.194638290Z-11-_e_girl_vamp_2_0__by_anavamprince_dhx9kvf-fullview.png | 1,610,977 | — (not archive type; not hashed) | download suffix: 11-_e_girl_vamp_2_0__by_anavamprince_dhx9kvf-fullview.png |
| browser_downloads/node-session-b8b0c51b-f756-4822-b126-21c2dadb10c3/browser-download-20261208T052931.963814025Z-12-_bloody_queen__by_anavamprince_dizlhva-fullview.jpg | 163,391 | — (not archive type; not hashed) | download suffix: 12-_bloody_queen__by_anavamprince_dizlhva-fullview.jpg |
| browser_downloads/node-session-b8b0c51b-f756-4822-b126-21c2dadb10c3/browser-download-20261208T052957.968869742Z-13-dasd550-9c09042c-b663-4604-a715-175f2c0f1197.png | 153,012 | — (not archive type; not hashed) | download suffix: 13-dasd550-9c09042c-b663-4604-a715-175f2c0f1197.png |
| browser_downloads/node-session-b8b0c51b-f756-4822-b126-21c2dadb10c3/browser-download-20261208T053029.819331015Z-14-mmd_model_werewolf_zombie_and_vampire_by_shuriisa_dfg3i12-fullview.png | 1,719,362 | — (not archive type; not hashed) | download suffix: 14-mmd_model_werewolf_zombie_and_vampire_by_shuriisa_dfg3i12-fullview.png |

### node-session-bf9924e4-42b8-48b1-a6c1-bb993066b3cb — 1 files, 37,969 bytes

| path | size (bytes) | sha256 | notes |
|---|---:|---|---|
| browser_downloads/node-session-bf9924e4-42b8-48b1-a6c1-bb993066b3cb/browser-download-20261208T172111.529993926Z-47-hikari-hot-and-beautiful-anime-girl-3d-model-01.jpg | 37,969 | — (not archive type; not hashed) | download suffix: 47-hikari-hot-and-beautiful-anime-girl-3d-model-01.jpg |

### sess-1924753369 — 4 files, 1,298,859,677 bytes

| path | size (bytes) | sha256 | notes |
|---|---:|---|---|
| browser_downloads/sess-1924753369/browser-download-20261208T181118.012009365Z-0-SpookyV1.7z | 9,018,222 | 410f7c667812605add2a0b71c1a58864b2791059489d7879b926b5bc4052b9f0 | download suffix: 0-SpookyV1.7z |
| browser_downloads/sess-1924753369/browser-download-20261208T181209.974148386Z-1-SKD_HELEN_DEFINITIVE_V1.rar | 91,654,567 | 3f73a07bdaa283498728c8572bc1ad75bfdaa44d392fca634069def1aed9e6a9 | download suffix: 1-SKD_HELEN_DEFINITIVE_V1.rar |
| browser_downloads/sess-1924753369/browser-download-20261208T191648.464556849Z-2-tsukushi_v1a.blend | 722,289,412 | ecd70b2b75decc8f4b953a6fb552480758ed2ff637821365eed8a90791f5d0b9 | download suffix: 2-tsukushi_v1a.blend |
| browser_downloads/sess-1924753369/browser-download-20261208T195047.412734282Z-3-shadowheart_textures_alpha1_TSiglvk.zip | 475,897,476 | 82b78c2541167a3148a2a30c2915ad1d1838722438994d2e3786e076fab90f9c | download suffix: 3-shadowheart_textures_alpha1_TSiglvk.zip |

### sess-2733032449 — 5 files, 63,749,085 bytes

| path | size (bytes) | sha256 | notes |
|---|---:|---|---|
| browser_downloads/sess-2733032449/browser-download-20261208T153715.274885432Z-0-master_raven_for_g8f_and_g8_1f_by_shinteo_dfh9a1j.png | 7,307,415 | — (not archive type; not hashed) | download suffix: 0-master_raven_for_g8f_and_g8_1f_by_shinteo_dfh9a1j.png |
| browser_downloads/sess-2733032449/browser-download-20261208T153742.476674387Z-1-Master_Raven.zip | 20,358,288 | 041871e6b6a690fed148ccfc10222874ed6b5d53b79f65a4f4028cad3fccfe84 | download suffix: 1-Master_Raven.zip |
| browser_downloads/sess-2733032449/browser-download-20261208T153816.816551995Z-2-Urbosa.zip | 12,831,180 | c5b0d278bc71886d6cc798ffe2e1c1d73b6f5aa97c5f6ce4b467e159b278d335 | download suffix: 2-Urbosa.zip |
| browser_downloads/sess-2733032449/browser-download-20261208T153852.997530251Z-3-model_45_vampire_girl_claudia_mmd_by_nekasan_da80hy6.jpg | 165,574 | — (not archive type; not hashed) | download suffix: 3-model_45_vampire_girl_claudia_mmd_by_nekasan_da80hy6.jpg |
| browser_downloads/sess-2733032449/browser-download-20261208T154007.814835290Z-4-model_dl_tda_onryou_luka_by_elina002_dbrbm7o.zip | 23,086,628 | 014d0bd9177b34d2ced1a9164b74691b0a3c1c39f6271b3afe4bc78d0411271c | download suffix: 4-model_dl_tda_onryou_luka_by_elina002_dbrbm7o.zip |

### sess-2930997473 — 1 files, 51,443,640 bytes

| path | size (bytes) | sha256 | notes |
|---|---:|---|---|
| browser_downloads/sess-2930997473/browser-download-20261209T045122.541971692Z-0-eirie_kimotahla_for_genesis_8_female.zip | 51,443,640 | c1252a250be3a5fc39f7de108f7e050ef04480a15cb9738e1ecf65a863ea007c | download suffix: 0-eirie_kimotahla_for_genesis_8_female.zip |

### sess-3001141979 — 17 files, 2,514,281,703 bytes

| path | size (bytes) | sha256 | notes |
|---|---:|---|---|
| browser_downloads/sess-3001141979/browser-download-20261208T163323.258841615Z-15-shehulk.7z | 693,209,679 | b882a056473b9e730ff286e545dcc94ef913b24b12ba69d920756c8ffc8ba5a0 | download suffix: 15-shehulk.7z |
| browser_downloads/sess-3001141979/browser-download-20261208T163614.545225906Z-17-Helen_Parr_Elastigirl_v1.5b.rar | 10,758,679 | b1958d92e3732b4ab7eb5eeb00ea64f59cbeefcfa54daae3a24ee83796bec0de | download suffix: 17-Helen_Parr_Elastigirl_v1.5b.rar |
| browser_downloads/sess-3001141979/browser-download-20261208T163625.302058099Z-18-rig_tools.zip | 17,436 | 5ab5f00f334e4d17e08f2d601d4b4a0fb632a784b96ae8ff3a5f852304e75fcb | download suffix: 18-rig_tools.zip |
| browser_downloads/sess-3001141979/browser-download-20261208T163708.238754532Z-19-female_draenei_v7.blend | 305,856,824 | 122ef0f8c1538a5215c5cdc943ef7fecdf0791a3f3e83ecb005f27d66512cded | download suffix: 19-female_draenei_v7.blend |
| browser_downloads/sess-3001141979/browser-download-20261208T163841.175434387Z-21-Helen_Parr_Elastigirl_v1.5.rar | 10,757,248 | 8f245071d1980c4c3a886f46f097d6bd52a65a821ca0f26ecefe9e3e589715a9 | download suffix: 21-Helen_Parr_Elastigirl_v1.5.rar |
| browser_downloads/sess-3001141979/browser-download-20261208T164021.442742033Z-22-Helen_Parr_Elastigirl_v1.4.rar | 24,891,572 | 26c6255eaf249b564a0694f8109e5258b52dc053e323b576c49a5da95aac9d4b | download suffix: 22-Helen_Parr_Elastigirl_v1.4.rar |
| browser_downloads/sess-3001141979/browser-download-20261208T164247.719367283Z-23-Helen_Parr_Elastigirl_v1.3.rar | 25,041,410 | 2a9a24a1866aec608ecbdedac29b337119355a53f82f00cc36539c5210581c59 | download suffix: 23-Helen_Parr_Elastigirl_v1.3.rar |
| browser_downloads/sess-3001141979/browser-download-20261208T164513.849115501Z-25-Helen_Parr_Elastigirl_v1.2.rar | 25,039,685 | 5c9e86e25d9baf1103a54fcaa94072227d4209cae1d6690627dd4f1f86042c11 | download suffix: 25-Helen_Parr_Elastigirl_v1.2.rar |
| browser_downloads/sess-3001141979/browser-download-20261208T164741.436685279Z-28-Helen_Parr_Elastigirl_v1.1.rar | 24,933,685 | f46448987802a7422f06618c73d141e1cc326243f0ba6d2005a5e4e38520ae37 | download suffix: 28-Helen_Parr_Elastigirl_v1.1.rar |
| browser_downloads/sess-3001141979/browser-download-20261208T164942.750191559Z-29-Helen_Parr_Elastigirl_V1.0.rar | 24,957,384 | f174e9c6be4bc72a006a8ea797e19b02177e41067b738f1ac2ee41cfa147931b | download suffix: 29-Helen_Parr_Elastigirl_V1.0.rar |
| browser_downloads/sess-3001141979/browser-download-20261208T165441.020662949Z-31-helen.rar | 10,780,038 | a11133b0e4a1397152fd6c4691d3b6df3f72feebe84fdb5fd2da7033fc9686f8 | download suffix: 31-helen.rar |
| browser_downloads/sess-3001141979/browser-download-20261208T165739.644498031Z-32-assumi_v2.blend | 137,058,080 | cd3ca3ba060a3e9a6d5a0278bf8be26ba288a5ef6c2f6124eafd11c120827a66 | download suffix: 32-assumi_v2.blend |
| browser_downloads/sess-3001141979/browser-download-20261208T165813.820325485Z-33-PowerGirl.blend | 417,957,793 | 97bf30483c7320ef44a50c6758ae77b05a512e17fa34aec7de9bc015e9937de8 | download suffix: 33-PowerGirl.blend |
| browser_downloads/sess-3001141979/browser-download-20261208T165953.519516264Z-34-Liara_T_soni_V3.zip | 25,323,077 | a661e8a71822c6b9c091d9569a34ca48784da128e7bb9aa094e553577fdb4453 | download suffix: 34-Liara_T_soni_V3.zip |
| browser_downloads/sess-3001141979/browser-download-20261208T170956.432135925Z-38-rig_tools_6cWLWbw.zip | 17,436 | 5ab5f00f334e4d17e08f2d601d4b4a0fb632a784b96ae8ff3a5f852304e75fcb | download suffix: 38-rig_tools_6cWLWbw.zip |
| browser_downloads/sess-3001141979/browser-download-20261208T172529.034135492Z-50-Lilith.rar | 687,299,010 | d98321302d782c9c0d42b45ffee17870a6377933c2b41e981c156996dfc513af | download suffix: 50-Lilith.rar |
| browser_downloads/sess-3001141979/browser-download-20261208T174955.543561558Z-75-Lilith_toe_claws.rar | 90,382,667 | 59dbaabfbcbe55746c666b48245ff1c530d8ca47a013a82e07a1391e88fa1e68 | download suffix: 75-Lilith_toe_claws.rar |

### sess-3291736581 — 10 files, 3,486,056,999 bytes

| path | size (bytes) | sha256 | notes |
|---|---:|---|---|
| browser_downloads/sess-3291736581/browser-download-20261208T061316.109832376Z-0-textures_pE7zcYu.rar | 235,617,820 | d2cd3877882d082b9fa233e5693a8cd4e5d8d12eaf0df09c9d2ba9e3e739aea6 | download suffix: 0-textures_pE7zcYu.rar |
| browser_downloads/sess-3291736581/browser-download-20261208T062122.013137476Z-1-menatsf5.rar | 389,152,495 | 906d770bab2dae5aad2fab0b82012a33978945facf8397d8a2940d017760f2f4 | download suffix: 1-menatsf5.rar |
| browser_downloads/sess-3291736581/browser-download-20261208T063430.094762592Z-2-Katarin-Full.zip | 347,542,427 | c85380ccbd90db284a28650e898f47510cde130c4ed975ce9bd671bac0baf4f6 | download suffix: 2-Katarin-Full.zip |
| browser_downloads/sess-3291736581/browser-download-20261208T064635.120105239Z-3-yennefer_v5_EPLJYDq.zip | 564,789,189 | 5bc755b9ea49e1c228eae543661a2e7ecc104c2c1a75e5af9e73dc478fa960e4 | download suffix: 3-yennefer_v5_EPLJYDq.zip |
| browser_downloads/sess-3291736581/browser-download-20261208T070535.679421740Z-4-textures_1R4yQEv.zip | 735,609,787 | 4d61f515af68178f04e763df62b881dfc9288d66037e8eb3702ab1d0f2bffa5e | download suffix: 4-textures_1R4yQEv.zip |
| browser_downloads/sess-3291736581/browser-download-20261208T073027.596137187Z-5-Gerudo_pack_JTFrLZu.blend | 29,149,191 | 262de9b96eb2c192d57d90db1d3eb637b4ec0d29487e8765347c1abe7521b2b7 | download suffix: 5-Gerudo_pack_JTFrLZu.blend |
| browser_downloads/sess-3291736581/browser-download-20261208T073140.752783674Z-6-Tekken_7_Master_Raven_Blender_Model_Ported_by_AD-8_Renders.zip | 215,203,943 | 266f8f9ea34155d76db62e78cac784c97c274f4d9989c07c670dd2794a58cfc2 | download suffix: 6-Tekken_7_Master_Raven_Blender_Model_Ported_by_AD-8_Renders.zip |
| browser_downloads/sess-3291736581/browser-download-20261208T073949.407555693Z-7-Caldreth_DazV4_v1-0-0.7z | 66,845,918 | 00e6ed926b1c00db9b107752a9623ea70f531df25f99da32142c55bee794a8eb | download suffix: 7-Caldreth_DazV4_v1-0-0.7z |
| browser_downloads/sess-3291736581/browser-download-20261208T074224.078303314Z-8-Lilith_V2.0.blend | 107,796,896 | b72a60d8361b77078acb5b8397aa139a06b599a0a55ee195e7c46f0155098318 | download suffix: 8-Lilith_V2.0.blend |
| browser_downloads/sess-3291736581/browser-download-20261208T074617.170349891Z-9-textures_v2.0_q1ffTxj.zip | 794,349,333 | 5336024a8d4ca46097c9ac56d0cd8df5904d64c769d0ba65e8fd52bf78e3d1e9 | download suffix: 9-textures_v2.0_q1ffTxj.zip |

### sess-3590570284 — 5 files, 315,128,552 bytes

| path | size (bytes) | sha256 | notes |
|---|---:|---|---|
| browser_downloads/sess-3590570284/browser-download-20261209T014454.806292460Z-0-female_bodybuilder_body_hd_morph_for_genesis_881_female.zip | 38,771,703 | a9650b6a855005560a247e7cf1c62a8154fd0431a65ac8f1eddd2ee2da00985e | download suffix: 0-female_bodybuilder_body_hd_morph_for_genesis_881_female.zip |
| browser_downloads/sess-3590570284/browser-download-20261209T014519.304555229Z-1-fantasy_sized_bodybuilder_body_hd_morph_for_genesis_881.zip | 38,800,656 | 655bc6b1e4c991f8ef45ef057323bb31af1253c0bc46749acb4e7d5fcf3fa148 | download suffix: 1-fantasy_sized_bodybuilder_body_hd_morph_for_genesis_881.zip |
| browser_downloads/sess-3590570284/browser-download-20261209T014542.289726526Z-2-meena_for_genesis_8_female.zip | 82,991,990 | 4f7404b0da21989c87faa14527af211dffc715a70d2079a739d3e82730bcc47e | download suffix: 2-meena_for_genesis_8_female.zip |
| browser_downloads/sess-3590570284/browser-download-20261209T014628.313351772Z-3-nanami_for_genesis_8_female.zip | 90,208,587 | 325572b23da6a375e26eaea16a74cbbc1927ea5923a9fd80ce0483b2e6cba524 | download suffix: 3-nanami_for_genesis_8_female.zip |
| browser_downloads/sess-3590570284/browser-download-20261209T014651.175832609Z-4-arzu_for_genesis_8_female.zip | 64,355,616 | ca8a1c8098d41a30e44734897832526bb5d079fb9853f538f440e9111312227e | download suffix: 4-arzu_for_genesis_8_female.zip |

### sess-3692063322 — 5 files, 578,240,296 bytes

| path | size (bytes) | sha256 | notes |
|---|---:|---|---|
| browser_downloads/sess-3692063322/browser-download-20261208T055059.183959120Z-16-MEI_DEFINITIVE.rar | 78,542,644 | 8d05c61d2370eed83414b6d0042f472b370f60c4a3a1d1db51c4c5cf5080389e | download suffix: 16-MEI_DEFINITIVE.rar |
| browser_downloads/sess-3692063322/browser-download-20261208T055429.986046785Z-17-Frieren_xmXanim.rar | 26,240,197 | 842933268639c8c2302c8af7484acfcf93828a1c1e76533f0be61caa2b8a0f40 | download suffix: 17-Frieren_xmXanim.rar |
| browser_downloads/sess-3692063322/browser-download-20261208T055537.108629800Z-18-Midna2.3.rar | 184,499,624 | e0dd0e8994c3aade1016b3662bb03ec3398a00b3107b0d13e5ed3b737c9de4da | download suffix: 18-Midna2.3.rar |
| browser_downloads/sess-3692063322/browser-download-20261208T060158.658216299Z-19-SFV_LAURA_BIKINI1.blend | 209,575,878 | c5aaaa7d5482f7eaa925dc986bbbb1c1c73ba84de28a28021d3a2664f3de307b | download suffix: 19-SFV_LAURA_BIKINI1.blend |
| browser_downloads/sess-3692063322/browser-download-20261208T060909.590901141Z-20-SF6_Marisa_v1.0_sCYBPtW.blend | 79,381,953 | e1d1193a50d88d9398146e30f45bdd07b36dc78c2731b2be8452f4fdac22f532 | download suffix: 20-SF6_Marisa_v1.0_sCYBPtW.blend |

### sess-875491158 — 1 files, 51,443,640 bytes

| path | size (bytes) | sha256 | notes |
|---|---:|---|---|
| browser_downloads/sess-875491158/browser-download-20261209T052054.673476105Z-1-eirie_kimotahla_for_genesis_8_female.zip | 51,443,640 | c1252a250be3a5fc39f7de108f7e050ef04480a15cb9738e1ecf65a863ea007c | download suffix: 1-eirie_kimotahla_for_genesis_8_female.zip |

## 2. ~/workspace/xxxsl-pieces/ — split-piece staging + loose originals

Summary: 16 subfolders. Only 3 are split-piece staging (lucia-sk1p, roku-cabot-v2, valentina: `piece-###` files, no extension, 20,971,520-byte pieces + manifest.json). All others are a single loose original archive/blend file, no manifest, no pieces — they duplicate browser_downloads originals by filename/size (Katarin, Frieren, Mei, Midna, Laura, Marisa, Menat, Caldreth, Lilith blend, Lilith textures zip, Marisa textures rar, Yennefer zip, Yennefer textures zip).

| path | size (bytes) | sha256 | notes |
|---|---:|---|---|
| xxxsl-pieces/caldreth/ (folder total) | 66,845,918 | — | 1 files; loose single file, no manifest |
| xxxsl-pieces/caldreth/Caldreth_DazV4_v1-0-0.7z | 66,845,918 | — (piece/manifest, not individually sha256summed here; manifest carries per-piece sha256 where present) |  |
| xxxsl-pieces/frieren/ (folder total) | 26,240,197 | — | 1 files; loose single file, no manifest |
| xxxsl-pieces/frieren/Frieren_xmXanim.rar | 26,240,197 | — (piece/manifest, not individually sha256summed here; manifest carries per-piece sha256 where present) |  |
| xxxsl-pieces/katarin/ (folder total) | 347,542,427 | — | 1 files; loose single file, no manifest |
| xxxsl-pieces/katarin/Katarin-Full.zip | 347,542,427 | — (piece/manifest, not individually sha256summed here; manifest carries per-piece sha256 where present) |  |
| xxxsl-pieces/laura/ (folder total) | 209,575,878 | — | 1 files; loose single file, no manifest |
| xxxsl-pieces/laura/SFV_LAURA_BIKINI1.blend | 209,575,878 | — (piece/manifest, not individually sha256summed here; manifest carries per-piece sha256 where present) |  |
| xxxsl-pieces/lilith/ (folder total) | 107,796,896 | — | 1 files; loose single file, no manifest |
| xxxsl-pieces/lilith/Lilith_V2.0.blend | 107,796,896 | — (piece/manifest, not individually sha256summed here; manifest carries per-piece sha256 where present) |  |
| xxxsl-pieces/lilith-textures/ (folder total) | 794,349,333 | — | 1 files; loose single file, no manifest |
| xxxsl-pieces/lilith-textures/textures_v2.0_q1ffTxj.zip | 794,349,333 | — (piece/manifest, not individually sha256summed here; manifest carries per-piece sha256 where present) |  |
| xxxsl-pieces/lucia-sk1p/ (folder total) | 99,955,917 | — | 6 files; split-piece staging (piece-### + manifest.json) |
| xxxsl-pieces/lucia-sk1p/manifest.json | 1,123 | — (piece/manifest, not individually sha256summed here; manifest carries per-piece sha256 where present) | manifest: original_filename=lucia-sk1p.blend, total_size_bytes=99954794, sha256=9d282418678ab366f24ce6dc1d70173a29b0e288bf3241d76c8f04c61735645f, piece_size_bytes=20971520, piece_count=5 |
| xxxsl-pieces/lucia-sk1p/piece-000 | 20,971,520 | — (piece/manifest, not individually sha256summed here; manifest carries per-piece sha256 where present) |  |
| xxxsl-pieces/lucia-sk1p/piece-001 | 20,971,520 | — (piece/manifest, not individually sha256summed here; manifest carries per-piece sha256 where present) |  |
| xxxsl-pieces/lucia-sk1p/piece-002 | 20,971,520 | — (piece/manifest, not individually sha256summed here; manifest carries per-piece sha256 where present) |  |
| xxxsl-pieces/lucia-sk1p/piece-003 | 20,971,520 | — (piece/manifest, not individually sha256summed here; manifest carries per-piece sha256 where present) |  |
| xxxsl-pieces/lucia-sk1p/piece-004 | 16,068,714 | — (piece/manifest, not individually sha256summed here; manifest carries per-piece sha256 where present) |  |
| xxxsl-pieces/marisa/ (folder total) | 79,381,953 | — | 1 files; loose single file, no manifest |
| xxxsl-pieces/marisa/SF6_Marisa_v1.0.blend | 79,381,953 | — (piece/manifest, not individually sha256summed here; manifest carries per-piece sha256 where present) |  |
| xxxsl-pieces/marisa-textures/ (folder total) | 235,617,820 | — | 1 files; loose single file, no manifest |
| xxxsl-pieces/marisa-textures/textures_pE7zcYu.rar | 235,617,820 | — (piece/manifest, not individually sha256summed here; manifest carries per-piece sha256 where present) |  |
| xxxsl-pieces/mei/ (folder total) | 78,542,644 | — | 1 files; loose single file, no manifest |
| xxxsl-pieces/mei/MEI_DEFINITIVE.rar | 78,542,644 | — (piece/manifest, not individually sha256summed here; manifest carries per-piece sha256 where present) |  |
| xxxsl-pieces/menat/ (folder total) | 389,152,495 | — | 1 files; loose single file, no manifest |
| xxxsl-pieces/menat/menatsf5.rar | 389,152,495 | — (piece/manifest, not individually sha256summed here; manifest carries per-piece sha256 where present) |  |
| xxxsl-pieces/midna/ (folder total) | 184,499,624 | — | 1 files; loose single file, no manifest |
| xxxsl-pieces/midna/Midna2.3.rar | 184,499,624 | — (piece/manifest, not individually sha256summed here; manifest carries per-piece sha256 where present) |  |
| xxxsl-pieces/roku-cabot-v2/ (folder total) | 145,955,967 | — | 8 files; split-piece staging (piece-### + manifest.json) |
| xxxsl-pieces/roku-cabot-v2/manifest.json | 1,427 | — (piece/manifest, not individually sha256summed here; manifest carries per-piece sha256 where present) | manifest: original_filename=roku-cabot-v2.blend, total_size_bytes=145954540, sha256=2ca4b410a585bd711cb5fe022af33625e9ba622bc03b9059c3803774d3729a9e, piece_size_bytes=20971520, piece_count=7 |
| xxxsl-pieces/roku-cabot-v2/piece-000 | 20,971,520 | — (piece/manifest, not individually sha256summed here; manifest carries per-piece sha256 where present) |  |
| xxxsl-pieces/roku-cabot-v2/piece-001 | 20,971,520 | — (piece/manifest, not individually sha256summed here; manifest carries per-piece sha256 where present) |  |
| xxxsl-pieces/roku-cabot-v2/piece-002 | 20,971,520 | — (piece/manifest, not individually sha256summed here; manifest carries per-piece sha256 where present) |  |
| xxxsl-pieces/roku-cabot-v2/piece-003 | 20,971,520 | — (piece/manifest, not individually sha256summed here; manifest carries per-piece sha256 where present) |  |
| xxxsl-pieces/roku-cabot-v2/piece-004 | 20,971,520 | — (piece/manifest, not individually sha256summed here; manifest carries per-piece sha256 where present) |  |
| xxxsl-pieces/roku-cabot-v2/piece-005 | 20,971,520 | — (piece/manifest, not individually sha256summed here; manifest carries per-piece sha256 where present) |  |
| xxxsl-pieces/roku-cabot-v2/piece-006 | 20,125,420 | — (piece/manifest, not individually sha256summed here; manifest carries per-piece sha256 where present) |  |
| xxxsl-pieces/valentina/ (folder total) | 102,239,113 | — | 6 files; split-piece staging (piece-### + manifest.json) |
| xxxsl-pieces/valentina/manifest.json | 1,121 | — (piece/manifest, not individually sha256summed here; manifest carries per-piece sha256 where present) | manifest: original_filename=valentina.blend, total_size_bytes=102237992, sha256=03ec5b9cf318130857999fa344648977dcbc7ac761cd0de1baf36a9416421749, piece_size_bytes=20971520, piece_count=5 |
| xxxsl-pieces/valentina/piece-000 | 20,971,520 | — (piece/manifest, not individually sha256summed here; manifest carries per-piece sha256 where present) |  |
| xxxsl-pieces/valentina/piece-001 | 20,971,520 | — (piece/manifest, not individually sha256summed here; manifest carries per-piece sha256 where present) |  |
| xxxsl-pieces/valentina/piece-002 | 20,971,520 | — (piece/manifest, not individually sha256summed here; manifest carries per-piece sha256 where present) |  |
| xxxsl-pieces/valentina/piece-003 | 20,971,520 | — (piece/manifest, not individually sha256summed here; manifest carries per-piece sha256 where present) |  |
| xxxsl-pieces/valentina/piece-004 | 18,351,912 | — (piece/manifest, not individually sha256summed here; manifest carries per-piece sha256 where present) |  |
| xxxsl-pieces/yennefer/ (folder total) | 564,789,189 | — | 1 files; loose single file, no manifest |
| xxxsl-pieces/yennefer/yennefer_v5_EPLJYDq.zip | 564,789,189 | — (piece/manifest, not individually sha256summed here; manifest carries per-piece sha256 where present) |  |
| xxxsl-pieces/yennefer-textures/ (folder total) | 735,609,787 | — | 1 files; loose single file, no manifest |
| xxxsl-pieces/yennefer-textures/textures_1R4yQEv.zip | 735,609,787 | — (piece/manifest, not individually sha256summed here; manifest carries per-piece sha256 where present) |  |

Manifest key fields (verbatim from manifest.json):

- **lucia-sk1p**: original_filename=`lucia-sk1p.blend`, total_size_bytes=99954794, sha256=`9d282418678ab366f24ce6dc1d70173a29b0e288bf3241d76c8f04c61735645f`, piece_size_bytes=20971520, piece_count=5
- **roku-cabot-v2**: original_filename=`roku-cabot-v2.blend`, total_size_bytes=145954540, sha256=`2ca4b410a585bd711cb5fe022af33625e9ba622bc03b9059c3803774d3729a9e`, piece_size_bytes=20971520, piece_count=7
- **valentina**: original_filename=`valentina.blend`, total_size_bytes=102237992, sha256=`03ec5b9cf318130857999fa344648977dcbc7ac761cd0de1baf36a9416421749`, piece_size_bytes=20971520, piece_count=5

## 3. ~/workspace/xxxsl-binpush/

Total: 195 files, 223,726,313 bytes on disk (du: see notes). Structure: binaries-chunks/<slug>/ with f##-piece-####.b64 + manifest.json, plus work/ scripts. This IS split-piece staging, not loose models.

| path | size (bytes) | sha256 (from manifest.json, = original file hash) | notes |
|---|---:|---|---|
| xxxsl-binpush/binaries-chunks/recovery-3dassets-cleats/ | 954 | — | 1 files. binaries-chunks/recovery-3dassets-cleats | slug=recovery-3dassets-cleats file_count=1 total_size=60116 | american-football-stadium-kit-cleat-pair-bc704c39.glb size=60116 sha256=87130df8761281936b46530f1d571f7a3acf0f63acc894efe6e3a501cc2caa45 |
| xxxsl-binpush/binaries-chunks/recovery-3dassets-hockey-gloves/ | 995 | — | 1 files. binaries-chunks/recovery-3dassets-hockey-gloves | slug=recovery-3dassets-hockey-gloves file_count=1 total_size=77384 | ice-hockey-arena-and-locker-room-hockey-gloves-fad8a99c.glb size=77384 sha256=07c55e68e60a6ccf5dd3d47724e48a20f8726ac2131b0ec8188dcdc93478196a |
| xxxsl-binpush/binaries-chunks/recovery-3dassets-knee-elbow-pads/ | 1,012 | — | 1 files. binaries-chunks/recovery-3dassets-knee-elbow-pads | slug=recovery-3dassets-knee-elbow-pads file_count=1 total_size=28740 | skate-park-and-street-sports-knee-and-elbow-pad-set-c9198881.glb size=28740 sha256=1d445fbd24def1b5a3019fee7c3cc804fb3a703fd68a6def4567af7e1ac55099 |
| xxxsl-binpush/binaries-chunks/recovery-3dassets-mouthguard/ | 970 | — | 1 files. binaries-chunks/recovery-3dassets-mouthguard | slug=recovery-3dassets-mouthguard file_count=1 total_size=11588 | american-football-stadium-kit-mouthguard-182ce637.glb size=11588 sha256=9cb49065e5b4d9b1eb48fd5b6c07d7b15c6584f472655961c3bf9e90c941cd1d |
| xxxsl-binpush/binaries-chunks/recovery-3dassets-receiver-gloves/ | 997 | — | 1 files. binaries-chunks/recovery-3dassets-receiver-gloves | slug=recovery-3dassets-receiver-gloves file_count=1 total_size=8732 | american-football-stadium-kit-receiver-gloves-6fdd5a07.glb size=8732 sha256=74acff10e73dd6dc34c2751ddad7ab16f190404309482dd6802f5d701796df0b |
| xxxsl-binpush/binaries-chunks/recovery-3dassets-shin-guards/ | 65,790 | — | 2 files. binaries-chunks/recovery-3dassets-shin-guards | slug=recovery-3dassets-shin-guards file_count=1 total_size=48604 | ice-hockey-arena-and-locker-room-shin-guards-0fd9a962.glb size=48604 sha256=c0a53c6611cb9705213cf3514aa57be5591ce9b26177144ebe60fcf3e30bf350 |
| xxxsl-binpush/binaries-chunks/recovery-3dassets-shoulder-pads/ | 43,300 | — | 2 files. binaries-chunks/recovery-3dassets-shoulder-pads | slug=recovery-3dassets-shoulder-pads file_count=1 total_size=31732 | american-football-stadium-kit-shoulder-pads-077313c6.glb size=31732 sha256=268eb6c000d5fd395ab2e89f80e41d3476513e2c74e59ba4a9d28845f6d3d3c4 |
| xxxsl-binpush/binaries-chunks/recovery-3dassets-stadium-helmet/ | 44,826 | — | 2 files. binaries-chunks/recovery-3dassets-stadium-helmet | slug=recovery-3dassets-stadium-helmet file_count=1 total_size=32884 | american-football-stadium-kit-helmet-9a499427.glb size=32884 sha256=68859d6ec61f6ac77588916b89bdc68f5846675354ba781b6952c0596969af38 |
| xxxsl-binpush/binaries-chunks/recovery-ashlane-footwear/ | 473,049 | — | 9 files. binaries-chunks/recovery-ashlane-footwear | slug=recovery-ashlane-footwear file_count=8 total_size=351572 | sneaker_high_L.glb size=53636 sha256=a5366a8e1050db624c21d11fa8dd8a3df01a59a8faee9ac6dc0377603b07a83f; sneaker_high_R.glb size=53604 sha256=0543256b524ab6824df9d2c57efc3a1ff7d213ef39b97fa806df4507597bbe7b; sneaker_low_L.glb size=50612 sha256=7a9042b9c4436ac29063ed982d66e342c26fa1c0b07d9e6ef8aa07e5fbd99de7; sneaker_low_R.glb size=50580 sha256=011b1a92822d86a5ab6f96441250ba13ab2836ba78fa4aca0dc04735604c67f0; theory_boot_L.glb size=27556 sha256=db7436bf5cbf2607b54fd6fa9856ddae81eeb2683b3bc39cc5d12be09d2f3628; theory_boot_R.glb size=27524 sha256=319005b9ecd45990eda1db94fb62744dcc7eee173d1743a8b00d72e98ccf45cc; wrestling_boot_L.glb size=44044 sha256=0e7c149f76d70afb216195ecb080c918a5ffedf57748fa7e2150a12a1f9bf06c; wrestling_boot_R.glb size=44016 sha256=8cafe26170951b2af8e551216624ba8e64de263fdb6af0d09b29774a8628eac6 |
| xxxsl-binpush/binaries-chunks/recovery-ashlane-gloves/ | 280,351 | — | 9 files. binaries-chunks/recovery-ashlane-gloves | slug=recovery-ashlane-gloves file_count=8 total_size=207132 | boxing_L.glb size=14964 sha256=921635baf11bcf0fb8424f68c1bea13d8e955cce75b03a3b3ba79d623cf9d0b2; boxing_R.glb size=14968 sha256=3edc3a1bcd94446a46c35ebbeefc5b3f9793dee391ddce6dc76cd7f8939cd78b; mma_L.glb size=24816 sha256=64a864c67093ee01ce335ad63b5ad32154e22361ad7da60efe67972ce4185daa; mma_R.glb size=24816 sha256=07af307b518a9ae0d46d3274ffdb22fc494e496206338e9a7dcf1d5723bb7fb9; opera_theory_L.glb size=40056 sha256=d218e3da1e826bd29fc140d37971a2ac844bee160a2398a18838bbbdebbf4774; opera_theory_R.glb size=40088 sha256=14a14274c79ae471332f84ef23ce28b1c3c4216a1cacced15368975e16cece27; street_L.glb size=23712 sha256=9a0e3c5a911ceb39b7a3f079f61ed5d252ddc8321088badcb21dd56015bcf8d9; street_R.glb size=23712 sha256=94210dde582589a5aec38093e144ec24c4974b848014756a127ae02e6443c9a2 |
| xxxsl-binpush/binaries-chunks/recovery-ashlane-hair/ | 863,986 | — | 5 files. binaries-chunks/recovery-ashlane-hair | slug=recovery-ashlane-hair file_count=4 total_size=646196 | hair_echo_long_green.glb size=179964 sha256=82f6141d0f2c628caabeebb332a77d3a4c72170af47156c5d96b14ff814f7a75; hair_hollow_long_black.glb size=179984 sha256=ac479d2a3b6877dfc82bff860d462c07a12662ea4be612bb911ed000bb4a5e0c; hair_static_blond_beard.glb size=218480 sha256=65626da4bd693e5001b6f6a56641a5bd4a3a1496cb049f6de3d517c443df19a9; hair_theory_locs_pinned.glb size=67768 sha256=23f49ed4c3f490aeeda228e4ec423a3993183132472d6112a5241a85c9ef517e |
| xxxsl-binpush/binaries-chunks/recovery-ashlane-hoods/ | 1,084,706 | — | 3 files. binaries-chunks/recovery-ashlane-hoods | slug=recovery-ashlane-hoods file_count=2 total_size=812492 | hood_purple_robe.glb size=406232 sha256=6d997f345550064009cba3a6b5586ccdbea1d737b855ecda71ea5bcabeec3bcd; hood_purple_robe_dark.glb size=406260 sha256=fd7710fba36862c167b387e6f02a0b1708cfa0ad472630453553ddae59935380 |
| xxxsl-binpush/binaries-chunks/recovery-ashlane-masks/ | 3,707,035 | — | 8 files. binaries-chunks/recovery-ashlane-masks | slug=recovery-ashlane-masks file_count=7 total_size=2777376 | mask_bandana_black.glb size=113956 sha256=fa37746de5291207fad82aab01c5a63d6fc3fe264bac61fad236422f1e19f7f8; mask_bandana_camo.glb size=146140 sha256=575e005b729c9810d74a00451ff3ffd79b86fd6c437c783e95dca1575f406ce5; mask_bandana_red.glb size=113952 sha256=d771fa995e27008dddabb0f300462347827233597cc433416e6d60e3c48bec79; mask_hollow_superdragon.glb size=691864 sha256=66a94b2c208ae7c29cb48cca1dba8aebc36dac68d1f44df19c822e0e3097df61; mask_luchador_azul.glb size=569740 sha256=d556f9a3f7386f65095ac901b9c9717f9de668aaf6518bc30e23337ea8e17f89; mask_luchador_crimson.glb size=569760 sha256=a4fd44e330200a6edfd828b801ab6a8b87a40c7e9d03cbf0a57e8e056c9f244d; mask_luchador_sombra.glb size=571964 sha256=3f5edab78f7b81acb17c82fd2e25c9d17871ceca432fc39da21d0da5a07f5ded |
| xxxsl-binpush/binaries-chunks/recovery-ashlane-wristbands/ | 91,096 | — | 7 files. binaries-chunks/recovery-ashlane-wristbands | slug=recovery-ashlane-wristbands file_count=6 total_size=65888 | pad_L.glb size=9084 sha256=c2ad27200f2d25e5ab07712491a723fdf9ac0ef45f8dae24e5d677542a3e5298; pad_R.glb size=9100 sha256=adb783ae492aed747ee862a48b5362c6a577b1db5a2c60d731d6a420331f7771; sweatband_L.glb size=4200 sha256=22ffd196370c8bf2bff20a059a76a77cf7f01e35ae89ac68c55e9a7fa008a0ca; sweatband_R.glb size=4216 sha256=e00c40e8d59440c5c8be595d138f9030eca7cd025085ef24887dbb388cb22a5c; wrap_L.glb size=19636 sha256=05ea11b5c2890c6a4f6a77895b7cb814cd027ecb9088f0dc6d98d3b472924609; wrap_R.glb size=19652 sha256=6022ebdd3e373e20aeb71c1cff1471c8265e6a6e5254a6a6e1c10c3ef1b74213 |
| xxxsl-binpush/binaries-chunks/recovery-bannon-bodies/ | 19,985,662 | — | 18 files. binaries-chunks/recovery-bannon-bodies | slug=recovery-bannon-bodies file_count=17 total_size=14982640 | ONYX.glb size=717232 sha256=a6ab8b733e2e45c1a2f8cc0a43763d1a48ca3c1c9a0b7d8421e4baa644a1a581; ONYX_corset.glb size=661256 sha256=5577028ff63b024624e2cadf20bbd5a0009b2f1f8e5675bda7599d86e2606ff3; ONYX_corset_repaired.glb size=1114208 sha256=5b5bf6b493de5a79cf7a0321f9130c8cf27d366b1619e7484308b1cb69bbdfae; ONYX_corset_rig28.glb size=513956 sha256=ca2d085f7087c48d4917e0cae2eab3d77274281ab98d779feefb21a084de748f; ONYX_corset_rigready.glb size=741320 sha256=cb48772a049044b1e859caf2c1b65a00942edd8e6b0a03860d8c057557ea9a15; ONYX_corset_skinned.glb size=522964 sha256=6e081f16b3639a88d71b8de7d1d283b1b5468ed689a8010c07d6b98e3ded8230; ONYX_rig28.glb size=568156 sha256=c547883751b28b0743a7d5dfa103938728d16ab33e8aafecae7529e01693c622; ONYX_rigready.glb size=804300 sha256=f49c0e0548bd36ff359e1b7fd84633d5b3d977b21b4afbf68d68f756dbc1c570; ONYX_skinned.glb size=1166216 sha256=039f7bda547f17b3da150925ae8538abd35d7f586511714d07144c23f8f7e970; ONYX_straightjacket.glb size=634796 sha256=2f194f10deb3f1acb845698be2e2103f3384aad39b0b4b60a0664c8d59423e9b; ONYX_straightjacket_repaired.glb size=980764 sha256=ad2426ba700b1724e2d9f2289ab8daa556f2604dd743708a6c806d90d070dfd4; ONYX_street.glb size=657372 sha256=9b9ffae453ba1ad75cb6390d6aa6edfb439a869ec3ad24b04861a6199c24ea22; ONYX_street_repaired.glb size=1010820 sha256=854e2ee918ff39739d6577577605ca107df665ea05c43e9bc88fb0de2997986b; WRECK_PATTERSON_attire2.glb size=620516 sha256=947200ec1db9297cb59b8ac682530d03956442f69126e2becb94ca1ecfc8e12f; WRECK_PATTERSON_attire3.glb size=623364 sha256=3f74af1357fa757406c8a0eafb2b1d48a2d984917c0421e3f16f7481af4caab8; onyxcholafacepaintans spiked bodysuit.glb size=1724980 sha256=896e469b33a17ba1d596e6e0b4d54807e08980a683ef4d4028ee52f899cb68af; onyxcorsetandvamppaint.glb size=1920420 sha256=ea80acf3227e14c19f66a64c273370e0e14777a7cba4d910252f8adc7271d517 |
| xxxsl-binpush/binaries-chunks/recovery-bannon-bodies-box-storage/ | 4,862,029 | — | 3 files. binaries-chunks/recovery-bannon-bodies-box-storage | slug=recovery-bannon-bodies-box-storage file_count=2 total_size=3645400 | onyxcholafacepaintans spiked bodysuit.glb size=1724980 sha256=896e469b33a17ba1d596e6e0b4d54807e08980a683ef4d4028ee52f899cb68af; onyxcorsetandvamppaint.glb size=1920420 sha256=ea80acf3227e14c19f66a64c273370e0e14777a7cba4d910252f8adc7271d517 |
| xxxsl-binpush/binaries-chunks/recovery-bannon-chains/ | 2,550,562 | — | 5 files. binaries-chunks/recovery-bannon-chains | slug=recovery-bannon-chains file_count=4 total_size=1911104 | chain_bannon_piece_rigged.glb size=764384 sha256=3f8cf5bb1b7f2161f3cba17d0e28032e94b5c487eac20d671cb21dbab25ec9a9; chain_diamond_ice_rigged.glb size=428536 sha256=5bd175b0ce2e673d8dc15a43e5ecb6baff3ff048331e5892db5209dadf5a5d12; chain_gold_ashlane_rigged.glb size=286652 sha256=3169ed139ce2d2afbec7b431b18a305093dc6799e724e7f0a550e0473d4651f3; chain_wizard_gang_rigged.glb size=431532 sha256=b5cd40aa5a7648a0b1b207b1c754405bde396fb570780fb24497c768a59bafe7 |
| xxxsl-binpush/binaries-chunks/recovery-kaykit-character-pack-adventures/ | 19,306,851 | — | 5 files. binaries-chunks/recovery-kaykit-character-pack-adventures | slug=recovery-kaykit-character-pack-adventures file_count=4 total_size=14478324 | Barbarian.glb size=3613268 sha256=cefc311a0e10c7858b6141f5ada7e33268727564fb8ac1347aab97d000669cc6; Knight.glb size=3659532 sha256=60428e3abc09ba83e595d256e3af8c5c976b46cdae599f0802fc82b4a3445168; Mage.glb size=3589240 sha256=cf898585da33fab50c724d31605fb931eb2912e6d2280092141e98ca81ad507d; Rogue.glb size=3616284 sha256=e825437cd4d2ee9c1960b517a74a69101e33eb409ae7fa8cedc7134a998fbb7d |
| xxxsl-binpush/binaries-chunks/recovery-kaykit-split/ | 1,409,926 | — | 14 files. binaries-chunks/recovery-kaykit-split | slug=recovery-kaykit-split file_count=13 total_size=1052492 | barbarian-bottom.glb size=73804 sha256=5039e30a7c161199d2eff3a9857d16d3e76f5685d8453463c83fb11a3bedb46c; barbarian-cape.glb size=30480 sha256=364e9c9ecdce9a871b4b43170d6d9878c590e74b373b86ba41895f278a577520; barbarian-top.glb size=139700 sha256=2c8c7de8902c458dbb041a6015bdea872d8ff4ddcd56030f2963b0a37b7e302f; knight-bottom.glb size=80120 sha256=019e1a902bb01c1a63d5e8ea47fd4405935a28bb09b491673b5f082335c8a824; knight-cape.glb size=29684 sha256=e5e7bdaeaf0c4e70244ae3062694b2bee812f82d63d0bbdf49e2adc858162538; knight-helmet.glb size=46480 sha256=471b312f7bcfb9acd75719b5a5eece64113d36f9baa8d29f4884893d37bf2140; knight-top.glb size=153812 sha256=738bed7b5a7eba6b573def7c94b9826abcd8617171dc0ca4705f3021be5f240b; mage-bottom.glb size=70168 sha256=3d24da16ef0b880fbfb80b7afd3e4a3cb99c4a0f5eea81f6b1dbda74d812030a; mage-cape.glb size=31816 sha256=28208e881a8c405252119d45531eaf8160b14dbfbbdf00228cb9bf83cf2f6380; mage-top.glb size=145968 sha256=e5abc1a2722a5c6038563a421e62f95ca66100d9120e9138c76708dafed9fa8e; rogue-bottom.glb size=67292 sha256=9d3f48dc40dd9f82b02b27a347554c7bcd09c1cf0ced38c9cf6264c3c986b054; rogue-cape.glb size=32180 sha256=6c287fdf638ecad73638a1524a3b8ed5dc462d2d6dafa41256b3db7795085b57; rogue-top.glb size=150988 sha256=9c01631e22025a471941fcc47e35ea4be27227ec1f70d945b613f781eac0fa73 |
| xxxsl-binpush/binaries-chunks/recovery-megami-default/ | 55,771,785 | — | 8 files. binaries-chunks/recovery-megami-default | slug=recovery-megami-default file_count=5 total_size=41826396 | gauntlets-black.glb size=2187804 sha256=6f3ceb29a087ef5feb01a2539b3ea58a886e4dc7dd76c02244fd6334e355ba13; roses-bows-garter-belt.glb size=14450468 sha256=09dcf1a67abd995e8032a94c5e01881cd6d374d5cb1210012e9c477ba52bca8b; roses-bows-pantie.glb size=5285784 sha256=a326d086c5b6d2a57dccfc0e8e5a244d0c87927e07fcbe62ee271dc569db3e49; roses-bows-stockings.glb size=15813048 sha256=80b86fc4bb90a0cd1fe6e4c25aaa056791cd4d934c6843fdbe68c11f6df80a67; sugar-choker.glb size=4089292 sha256=e6ee55522b7c59d4e5b0da7a694ecc1ad83c611ceb5968878fb5073d42dbb209 |
| xxxsl-binpush/binaries-chunks/recovery-mint/ | 7,038,264 | — | 3 files. binaries-chunks/recovery-mint | slug=recovery-mint file_count=2 total_size=5277696 | knee-brace-support.glb size=1313132 sha256=10f5dbe8364f7b69f6e87738428c89fd2b0252c621c21b117c95df8f9037a0ba; pair-of-socks.glb size=3964564 sha256=e43c97fe71419e6296418380bac9d50ee04c847c4068e316c9a0b46a356e61bb |
| xxxsl-binpush/binaries-chunks/recovery-onedesigntool-boxer-petra/ | 11,452,151 | — | 3 files. binaries-chunks/recovery-onedesigntool-boxer-petra | slug=recovery-onedesigntool-boxer-petra file_count=1 total_size=8588288 | boxer.glb size=8588288 sha256=43bceed9727b48ce285128a66d5a2388799429af02cec6521e9f14767a4ee4e5 |
| xxxsl-binpush/binaries-chunks/recovery-onedesigntool-queen/ | 8,172,742 | — | 2 files. binaries-chunks/recovery-onedesigntool-queen | slug=recovery-onedesigntool-queen file_count=1 total_size=6128888 | queen.glb size=6128888 sha256=0ef1f72ac91b5b8b2d923844b72fa2a20d269df3d32874ee87019dce453242ce |
| xxxsl-binpush/binaries-chunks/recovery-quaternius-base-characters/ | 2,338,993 | — | 3 files. binaries-chunks/recovery-quaternius-base-characters | slug=recovery-quaternius-base-characters file_count=2 total_size=1753136 | quaternius-standard-female.glb size=1012184 sha256=d3c96c2af4423580cf8ebf07595a60f816c92280743a785e101acdfb943ebf39; quaternius-standard-male.glb size=740952 sha256=96d4cac60b335184d623b4217cf1dfeb6113c785a1a9e8ae4684799970dc2ec0 |
| xxxsl-binpush/binaries-chunks/recovery-vinish-athletes/ | 915,914 | — | 2 files. binaries-chunks/recovery-vinish-athletes | slug=recovery-vinish-athletes file_count=1 total_size=686280 | gymnast.glb size=686280 sha256=c5fd3390863f561c0065d75de5eeaa51d433909ecd8a8e282eca33762c432287 |
| xxxsl-binpush/binaries-chunks/recovery-vinish-athletic-shorts/ | 2,674,484 | — | 3 files. binaries-chunks/recovery-vinish-athletic-shorts | slug=recovery-vinish-athletic-shorts file_count=2 total_size=2004804 | athletic-shorts.glb size=860580 sha256=2833cf59979bd62985083e4ec3d434c8b49387e5161da7c2579921ed77405806; denim-shorts.glb size=1144224 sha256=c5a4892a0105a01a2a127723cae1292cd1a5bffff8fc8e3acc38c1194abab989 |
| xxxsl-binpush/binaries-chunks/recovery-vinish-bannon-set/ | 2,806,218 | — | 4 files. binaries-chunks/recovery-vinish-bannon-set | slug=recovery-vinish-bannon-set file_count=3 total_size=2103240 | football-cleat.glb size=233812 sha256=5b6fed08b1a100abf7f1fb4f899f28f2cd45c103d0b039f57dbaaa004acbabb7; football-shoulder-pads.glb size=347536 sha256=41f0c97d594bdc857fd1291e005d932d38bdfb7550692f15fd306624fe2535b5; sports-jersey.glb size=1521892 sha256=48e3d086deef10e6eb1a210621ad6d0cb0ee15da418186132e28d4cf3377c0ec |
| xxxsl-binpush/binaries-chunks/recovery-vinish-boots-and-heels/ | 35,249,417 | — | 13 files. binaries-chunks/recovery-vinish-boots-and-heels | slug=recovery-vinish-boots-and-heels file_count=12 total_size=26432272 | block-heel-sandal.glb size=614972 sha256=978aada2a1851cc9161cd9be80cc70be59f0c31a1d7818692de479502a408689; chelsea-boot.glb size=2805636 sha256=4cc0eb299923f0dc790fd42d081f9cc133249e0233aafffb830da5e33c0d9fc7; combat-boot.glb size=3582544 sha256=9ac6714226a14e9d4d6c7796bb0167bd13563e7a7424d9a1a32a0e59c35608fc; heeled-ankle-boot.glb size=1583932 sha256=1d3581b5047b116e77ac83ea89c30b35a5420770586166a57221227ed03464ae; hiking-boot.glb size=3225624 sha256=1236d3f71afed0ebc1f13502a7a871b44252c77124c760c144147a3f3a97d25b; kitten-heel-slingback.glb size=1556344 sha256=389b7eb552717c29474e6e32817178996ad2c98b9a6d1ecd407429863e67be4f; knee-high-boot.glb size=2457960 sha256=9d33f23f314aea91827eea05f22beee771a5ff8c75768c00c9254de07d44a623; platform-heels.glb size=1361660 sha256=81fa8c8d2f6abdece4a128bdb74dece43a904f7e7b9aefeee58d38c21138ba38; rain-boot.glb size=1840368 sha256=43646216a15cb01385a680ba71a04d4f94295d22e1ae0c76a2104cffc210b656; stiletto-pump.glb size=1578964 sha256=9c7d2e95e42651eb75e23173cba136338b51136d8895ebbe21149c2c29e440f9; wedge-espadrille.glb size=2360436 sha256=e01cab5d4245b54cca84a0625ef69ff80a36bb7d638424adca925a8ce725e836; western-boot.glb size=3463832 sha256=1496a4f1c927a58cbed650181136167ed51110f8e603099e757e47f06aa4e1cb |
| xxxsl-binpush/binaries-chunks/recovery-vinish-fall-arrest-harness/ | 323,334 | — | 2 files. binaries-chunks/recovery-vinish-fall-arrest-harness | slug=recovery-vinish-fall-arrest-harness file_count=1 total_size=241792 | fall-arrest-harness.glb size=241792 sha256=cca8a9061232bf64a9ea3786555122714f9ee7ee309144b7af038e43752470d8 |
| xxxsl-binpush/binaries-chunks/recovery-vinish-football-helmet/ | 1,370,290 | — | 2 files. binaries-chunks/recovery-vinish-football-helmet | slug=recovery-vinish-football-helmet file_count=1 total_size=1027024 | football-helmet.glb size=1027024 sha256=af333c0e8cec3fba7d8dfd51b0d3b5b8990ab6c4a76778e070cdaeb0ca548282 |
| xxxsl-binpush/binaries-chunks/recovery-vinish-gloves-scarves-and-belts/ | 2,434,909 | — | 11 files. binaries-chunks/recovery-vinish-gloves-scarves-and-belts | slug=recovery-vinish-gloves-scarves-and-belts file_count=10 total_size=1821996 | braided-stretch-belt.glb size=91364 sha256=615969bdf51606b8ab04a2006c59a7a1334027aed4d812d036f533f0287a6ea6; fingerless-wool-gloves.glb size=117580 sha256=8569184cf76ae9b491bdaa594e48a93fb6c224bf3d41518e8bce0761d9ce817c; folded-plaid-wool-scarf.glb size=187248 sha256=1bd25b38843fd2462c1d603d51689f2a4402cdc9f1bc18bdf5d8f9fe87fb76fb; knitted-mittens-on-a-cord.glb size=154400 sha256=8410baf7994f9e943b41506c7ea2baf53572ba44bcad6db01d7e30a9922c1e9c; leather-work-gloves.glb size=139420 sha256=3c77168ce2034607190594b8f8fce8ef1bf4bccce94f604f8b796b8990b4fdac; padded-ski-gloves.glb size=398588 sha256=e7b21e6d779ed2f36b8a740c75ad5850165d64d0929fcc942394e283366e5213; rolled-leather-belt.glb size=297468 sha256=aa604680d026ac5264703245f42b47b5eedcf70a273ac8e756de76c1c87a654c; silk-bow-tie.glb size=77788 sha256=cb282c6f8492979379df3f120355e826dbefb8e6b3157b8f75925e402c7b53c7; striped-knit-scarf.glb size=289912 sha256=feb49a82c37dc5577b323d2ac80b5ec6864c3a18e97a3ac62bc231262cfc8b0c; striped-necktie.glb size=68228 sha256=ea7f304b1ae1522ec9b87610d0c76a80093076175ae532d800883a34fa550fd2 |
| xxxsl-binpush/binaries-chunks/recovery-vinish-jewelry/ | 3,454,229 | — | 10 files. binaries-chunks/recovery-vinish-jewelry | slug=recovery-vinish-jewelry file_count=9 total_size=2587040 | diamond-solitaire-ring.glb size=139812 sha256=109aaeaf59d715817129fed24e65bcb79c03056cdb82e7bb598d2fa0598b2930; diamond-tennis-bracelet.glb size=865552 sha256=3db0635c7c93f768462669c827153c422b1cee0ae0f860b504086be60784fadb; gold-hoop-earrings.glb size=82752 sha256=45230b9837005718013601bc2da27d70fa3259a0f4d3198d211678058c25282b; onyx-signet-ring.glb size=125148 sha256=3a31de2f78296d76002f6e977f4e4e0b5eee8b4974b5c101736b32a8e4758886; pearl-drop-earrings.glb size=72204 sha256=03aa5f0c2073e91205bc180d21711cd38e041157af1d0758167260c52017fe31; pearl-necklace.glb size=527724 sha256=a95adc4a000467a06b24338b3b8a32497eab77a1f0914931e17330b8e2759c44; sapphire-halo-ring.glb size=240792 sha256=1b1a1f2d2f5f6855f596e99faad2e288f362b477db09b069be39debf404edfcd; silver-charm-bracelet.glb size=358116 sha256=99d89b4cf6fa54dac88128334c06cbff1fece86e14c691ef1f4d7332f86f6058; wedding-bands.glb size=174940 sha256=7577be90da9b146f1fd8e8373873eac2a08c6e9a7154ef62bdfba7ebcf342fb9 |
| xxxsl-binpush/binaries-chunks/recovery-vinish-roman-and-greek-warriors/ | 2,464,424 | — | 2 files. binaries-chunks/recovery-vinish-roman-and-greek-warriors | slug=recovery-vinish-roman-and-greek-warriors file_count=1 total_size=1847600 | amazon-warrior.glb size=1847600 sha256=cae7edf1525bbbfda3b18c1e9dd901b5899846ad65bf7ab68348422e9cf4a99f |
| xxxsl-binpush/binaries-chunks/recovery-vinish-smartwatch/ | 2,525,265 | — | 5 files. binaries-chunks/recovery-vinish-smartwatch | slug=recovery-vinish-smartwatch file_count=4 total_size=1892156 | round-smartwatch.glb size=594776 sha256=eaf43890f2444c758d8441d364eb966780c7b02d11d68482d53f36ff05b236f2; rugged-outdoor-smartwatch.glb size=548964 sha256=ed381c978134c39cba89f817212a03036ceb1ec1a8c82d91f5b6bf2ffc5086a3; smart-ring.glb size=268468 sha256=ece0077d824d0157c3e319b3e5b751560a741219b37e058626995b51590ad552; square-smartwatch.glb size=479948 sha256=4123e02292df438e111a05947cc17d11a3901c9d4216685e25ceb30e58578e47 |
| xxxsl-binpush/binaries-chunks/recovery-vinish-vampires-and-werewolves/ | 3,285,560 | — | 3 files. binaries-chunks/recovery-vinish-vampires-and-werewolves | slug=recovery-vinish-vampires-and-werewolves file_count=2 total_size=2463072 | vampire-countess.glb size=1323580 sha256=ca5a61bf33b015e26a3cc5bb191d89ea13dffc0f5805361af22fae437db72721; vampire-maiden.glb size=1139492 sha256=2ba2404e276619cc6d561ef8338cad3382dd3a217d884d7546de79d9c2c2c5ce |
| xxxsl-binpush/binaries-chunks/recovery-vinish-wizards-and-witches/ | 14,041,129 | — | 8 files. binaries-chunks/recovery-vinish-wizards-and-witches | slug=recovery-vinish-wizards-and-witches file_count=7 total_size=10527912 | crystal-seer.glb size=1285092 sha256=9905b8fcd42737f6ae727acb37cf8a2479d53ce67f9eee0cb6072be65f41964b; frost-mage.glb size=1298752 sha256=df5b8775cf1b24289791d75579eb149edca766e1d012c78d91e9f74b50eec427; hedge-witch.glb size=1638908 sha256=0643e5ac715effed843146b3e27c6ae57e03305c6580c94ecf3542fb6b9de3c8; potion-witch.glb size=1625580 sha256=090e3a37c52e5bf2a11537ef503ffa6f5796dc74440a0f5e742da09329dec9b1; sea-witch.glb size=1332520 sha256=1d862d4d4a3882d22c32f337880a67bad719091b627b0b4cb56ba13cff471ffc; swamp-witch.glb size=2085132 sha256=012af7e7a3a62baab6792491076b0c6586609b48cd8e0043051423fb16879ff6; wizard-apprentice.glb size=1261928 sha256=bf39868c3c7b2f958f4642c4c6fa5d1cf101c8b1d7a84d899736836d2bbc3aac |
| xxxsl-binpush/binaries-chunks/roku-gifdoozer-gif/ | 12,585,622 | — | 6 files. binaries-chunks/roku-gifdoozer-gif | original_filename=roku-gifdoozer.gif total_size_bytes=None sha256=13bac16de1e57d5a375fc56984a4d88e24fce1dfc9514d06a449c01e71c89cea piece_count=5 chunk_count=None |
| xxxsl-binpush/work/ | 29,165 | — | 6 files.  |
| xxxsl-binpush/work/__pycache__/ | 18,321 | — | 2 files.  |
| xxxsl-binpush/work/__pycache__/drive.cpython-312.pyc | 11,532 | — | work script/log, not a model piece |
| xxxsl-binpush/work/__pycache__/prep.cpython-312.pyc | 6,789 | — | work script/log, not a model piece |
| xxxsl-binpush/work/drive.py | 6,417 | — | work script/log, not a model piece |
| xxxsl-binpush/work/driver.log | 5,599 | — | work script/log, not a model piece |
| xxxsl-binpush/work/paths.bin | 53 | — | work script/log, not a model piece |
| xxxsl-binpush/work/prep.py | 4,106 | — | work script/log, not a model piece |
| xxxsl-binpush/work/run_all.py | 11,110 | — | work script/log, not a model piece |
| xxxsl-binpush/work/state.json | 1,880 | — | work script/log, not a model piece |

## 3. ~/workspace/xxxsl-binaries-stage1/

Total: 203 files, 8,388,359 bytes on disk (du: see notes). Structure: binaries-chunks/<slug>/ with chunk-####.txt (45,000 chars each, base64) + manifest.json. This IS split-piece staging, not loose models.

| path | size (bytes) | sha256 (from manifest.json, = original file hash) | notes |
|---|---:|---|---|
| xxxsl-binaries-stage1/binaries-chunks/onyx-face-corset/ | 699,395 | — | 17 files. binaries-chunks/onyx-face-corset | original_filename=ONYX_face_corset.png total_size_bytes=None sha256=a0324d1428f8c51457c33b615940e2315f876eabeec83259c876b284c32d4aa0 piece_count=None chunk_count=16 |
| xxxsl-binaries-stage1/binaries-chunks/onyx-front-base/ | 634,840 | — | 16 files. binaries-chunks/onyx-front-base | original_filename=ONYX_front_base.png total_size_bytes=None sha256=b4f491a48f4c9f5754a88ba18e6ada439f99411adf0cea99d9baa6c88b2d91b4 piece_count=None chunk_count=15 |
| xxxsl-binaries-stage1/binaries-chunks/onyx-front-street/ | 636,128 | — | 16 files. binaries-chunks/onyx-front-street | original_filename=ONYX_front_street.png total_size_bytes=None sha256=970e491fd30f3fbd072eb60a911bd7b51de65d7a2d0a64b42575775357fbf370 piece_count=None chunk_count=15 |
| xxxsl-binaries-stage1/binaries-chunks/pilot-female-walkloop/ | 1,572,117 | — | 36 files. binaries-chunks/pilot-female-walkloop | original_filename=pilot_female_walkloop.glb total_size_bytes=None sha256=f04d112662f9419ca506e4f87af39d8bafabe1665af0bcd4fd0cf8f079c3ebad piece_count=None chunk_count=35 |
| xxxsl-binaries-stage1/binaries-chunks/preview-lucia-hobossy/ | 424,091 | — | 11 files. binaries-chunks/preview-lucia-hobossy | original_filename=preview-lucia-hobossy.png total_size_bytes=None sha256=d8956e89dd3d02d800b66c0fdb4307730af2ece431d38bae69c42ff35f70e730 piece_count=None chunk_count=10 |
| xxxsl-binaries-stage1/binaries-chunks/preview-lucia-sk1p/ | 761,431 | — | 18 files. binaries-chunks/preview-lucia-sk1p | original_filename=preview-lucia-sk1p.png total_size_bytes=None sha256=938650b8b12535badf4453abe7c5628cacef954bb14a7f12c8833240672fe918 piece_count=None chunk_count=17 |
| xxxsl-binaries-stage1/binaries-chunks/preview-mandy/ | 410,423 | — | 11 files. binaries-chunks/preview-mandy | original_filename=preview-mandy.png total_size_bytes=None sha256=32926c294787734e24265723d9440511a8b31ce3ba6b582f0e38e5c842940357 piece_count=None chunk_count=10 |
| xxxsl-binaries-stage1/binaries-chunks/preview-roku-cabot-v2/ | 890,447 | — | 21 files. binaries-chunks/preview-roku-cabot-v2 | original_filename=preview-roku-cabot-v2.png total_size_bytes=None sha256=dec94025f97c391e3ec0d40e35f661fead12ecf321795c9a5e192a073a09fe4e piece_count=None chunk_count=20 |
| xxxsl-binaries-stage1/binaries-chunks/preview-roku-gifdoozer/ | 1,075,555 | — | 25 files. binaries-chunks/preview-roku-gifdoozer | original_filename=preview-roku-gifdoozer.png total_size_bytes=None sha256=74d4222ecdd2f542f045e90d82f420cb8cdc07c001b50f2433041fa86901f5ba piece_count=None chunk_count=24 |
| xxxsl-binaries-stage1/binaries-chunks/preview-valentina/ | 876,705 | — | 21 files. binaries-chunks/preview-valentina | original_filename=preview-valentina.png total_size_bytes=None sha256=e469c53e58b9dc6a08e63d5ce81d4e84a0ae29449c65255ca8d96fcf203a3af0 piece_count=None chunk_count=20 |
| xxxsl-binaries-stage1/binaries-chunks/preview-vicki/ | 407,227 | — | 11 files. binaries-chunks/preview-vicki | original_filename=preview-vicki.png total_size_bytes=None sha256=881882192cdeb8490764e81ba1674d669e7f6cad87c4f6a6b4e3a2a6da6e8979 piece_count=None chunk_count=10 |

## 4. ~/workspace/lilith-tex/ and ~/workspace/lilith-tex-small/

Both folders contain the SAME 34 filenames: Lilith V1.0 texture set. 21 hex-named maps (00000163… / 00000278… / 00000279…, .png/.jpg) + 12 UDIM tiles `Lilith_V1.0_DefaultMaterial_{Diffuse,Glossiness,Normal}.1001-1004.png` + `bodyold.png`. lilith-tex/ is full-res, lilith-tex-small/ is the downscaled copy of the identical set (same names, ~18-30x smaller on the large PNGs).

| path | size (bytes) | sha256 | notes |
|---|---:|---|---|
| lilith-tex/ (folder total) | 492,476,433 | — | 34 files, Lilith V1.0 textures |
| lilith-tex/0000016303493AD0.png | 4,982,937 | — (texture png/jpg, not hashed per task scope) | sample/full listing |
| lilith-tex/0000016303495CD0.png | 33,780,011 | — (texture png/jpg, not hashed per task scope) | sample/full listing |
| lilith-tex/00000163034968D0.png | 12,609,890 | — (texture png/jpg, not hashed per task scope) | sample/full listing |
| lilith-tex/00000163034976D0.png | 27,148,003 | — (texture png/jpg, not hashed per task scope) | sample/full listing |
| lilith-tex/00000163034980D0.png | 1,682,201 | — (texture png/jpg, not hashed per task scope) | sample/full listing |
| lilith-tex/00000163034982D0.png | 47,891 | — (texture png/jpg, not hashed per task scope) | sample/full listing |
| lilith-tex/00000163034996D0.png | 5,155,272 | — (texture png/jpg, not hashed per task scope) | sample/full listing |
| lilith-tex/0000016303499CD0.png | 1,257,926 | — (texture png/jpg, not hashed per task scope) | sample/full listing |
| lilith-tex/0000016303499ED0.png | 1,855,931 | — (texture png/jpg, not hashed per task scope) | sample/full listing |
| lilith-tex/000001630349A4D0.png | 6,213,289 | — (texture png/jpg, not hashed per task scope) | sample/full listing |
| lilith-tex/0000027845AC3DD0.jpg | 1,140,534 | — (texture png/jpg, not hashed per task scope) | sample/full listing |
| lilith-tex/0000027845AF8480.jpg | 510,793 | — (texture png/jpg, not hashed per task scope) | sample/full listing |
| lilith-tex/0000027845B76A60.jpg | 453,946 | — (texture png/jpg, not hashed per task scope) | sample/full listing |
| lilith-tex/000002789F42DB50.jpg | 273,844 | — (texture png/jpg, not hashed per task scope) | sample/full listing |
| lilith-tex/000002789F6A5FB0.jpg | 769,530 | — (texture png/jpg, not hashed per task scope) | sample/full listing |
| lilith-tex/00000279A5AECDD0.jpg | 1,406,723 | — (texture png/jpg, not hashed per task scope) | sample/full listing |
| lilith-tex/00000279A5AF4A10.jpg | 3,708,963 | — (texture png/jpg, not hashed per task scope) | sample/full listing |
| lilith-tex/00000279A5AFE560.jpg | 2,370,638 | — (texture png/jpg, not hashed per task scope) | sample/full listing |
| lilith-tex/00000279A5B02380.png | 16,410,194 | — (texture png/jpg, not hashed per task scope) | sample/full listing |
| lilith-tex/00000279A5B061A0.jpg | 1,478,635 | — (texture png/jpg, not hashed per task scope) | sample/full listing |
| lilith-tex/00000279A5B11C00.jpg | 1,610,171 | — (texture png/jpg, not hashed per task scope) | sample/full listing |
| lilith-tex/Lilith_V1.0_DefaultMaterial_Diffuse.1001.png | 51,516,908 | — (texture png/jpg, not hashed per task scope) | sample/full listing |
| lilith-tex/Lilith_V1.0_DefaultMaterial_Diffuse.1002.png | 15,701,111 | — (texture png/jpg, not hashed per task scope) | sample/full listing |
| lilith-tex/Lilith_V1.0_DefaultMaterial_Diffuse.1003.png | 15,281,798 | — (texture png/jpg, not hashed per task scope) | sample/full listing |
| lilith-tex/Lilith_V1.0_DefaultMaterial_Diffuse.1004.png | 28,506,331 | — (texture png/jpg, not hashed per task scope) | sample/full listing |
| lilith-tex/Lilith_V1.0_DefaultMaterial_Glossiness.1001.png | 15,532,987 | — (texture png/jpg, not hashed per task scope) | sample/full listing |
| lilith-tex/Lilith_V1.0_DefaultMaterial_Glossiness.1002.png | 7,918,396 | — (texture png/jpg, not hashed per task scope) | sample/full listing |
| lilith-tex/Lilith_V1.0_DefaultMaterial_Glossiness.1003.png | 10,510,221 | — (texture png/jpg, not hashed per task scope) | sample/full listing |
| lilith-tex/Lilith_V1.0_DefaultMaterial_Glossiness.1004.png | 13,233,846 | — (texture png/jpg, not hashed per task scope) | sample/full listing |
| lilith-tex/Lilith_V1.0_DefaultMaterial_Normal.1001.png | 66,662,847 | — (texture png/jpg, not hashed per task scope) | sample/full listing |
| lilith-tex/Lilith_V1.0_DefaultMaterial_Normal.1002.png | 33,332,338 | — (texture png/jpg, not hashed per task scope) | sample/full listing |
| lilith-tex/Lilith_V1.0_DefaultMaterial_Normal.1003.png | 34,761,027 | — (texture png/jpg, not hashed per task scope) | sample/full listing |
| lilith-tex/Lilith_V1.0_DefaultMaterial_Normal.1004.png | 52,052,712 | — (texture png/jpg, not hashed per task scope) | sample/full listing |
| lilith-tex/bodyold.png | 22,598,589 | — (texture png/jpg, not hashed per task scope) | sample/full listing |
| lilith-tex-small/ (folder total) | 26,913,600 | — | 34 files, Lilith V1.0 textures |
| lilith-tex-small/0000016303493AD0.png | 520,266 | — (texture png/jpg, not hashed per task scope) | sample/full listing |
| lilith-tex-small/0000016303495CD0.png | 1,205,658 | — (texture png/jpg, not hashed per task scope) | sample/full listing |
| lilith-tex-small/00000163034968D0.png | 863,961 | — (texture png/jpg, not hashed per task scope) | sample/full listing |
| lilith-tex-small/00000163034976D0.png | 1,443,796 | — (texture png/jpg, not hashed per task scope) | sample/full listing |
| lilith-tex-small/00000163034980D0.png | 984,121 | — (texture png/jpg, not hashed per task scope) | sample/full listing |
| lilith-tex-small/00000163034982D0.png | 32,607 | — (texture png/jpg, not hashed per task scope) | sample/full listing |
| lilith-tex-small/00000163034996D0.png | 579,047 | — (texture png/jpg, not hashed per task scope) | sample/full listing |
| lilith-tex-small/0000016303499CD0.png | 158,810 | — (texture png/jpg, not hashed per task scope) | sample/full listing |
| lilith-tex-small/0000016303499ED0.png | 399,572 | — (texture png/jpg, not hashed per task scope) | sample/full listing |
| lilith-tex-small/000001630349A4D0.png | 1,583,298 | — (texture png/jpg, not hashed per task scope) | sample/full listing |
| lilith-tex-small/0000027845AC3DD0.jpg | 65,924 | — (texture png/jpg, not hashed per task scope) | sample/full listing |
| lilith-tex-small/0000027845AF8480.jpg | 37,442 | — (texture png/jpg, not hashed per task scope) | sample/full listing |
| lilith-tex-small/0000027845B76A60.jpg | 84,598 | — (texture png/jpg, not hashed per task scope) | sample/full listing |
| lilith-tex-small/000002789F42DB50.jpg | 52,086 | — (texture png/jpg, not hashed per task scope) | sample/full listing |
| lilith-tex-small/000002789F6A5FB0.jpg | 58,150 | — (texture png/jpg, not hashed per task scope) | sample/full listing |
| lilith-tex-small/00000279A5AECDD0.jpg | 75,324 | — (texture png/jpg, not hashed per task scope) | sample/full listing |
| lilith-tex-small/00000279A5AF4A10.jpg | 134,707 | — (texture png/jpg, not hashed per task scope) | sample/full listing |
| lilith-tex-small/00000279A5AFE560.jpg | 135,457 | — (texture png/jpg, not hashed per task scope) | sample/full listing |
| lilith-tex-small/00000279A5B02380.png | 1,433,307 | — (texture png/jpg, not hashed per task scope) | sample/full listing |
| lilith-tex-small/00000279A5B061A0.jpg | 79,325 | — (texture png/jpg, not hashed per task scope) | sample/full listing |
| lilith-tex-small/00000279A5B11C00.jpg | 59,972 | — (texture png/jpg, not hashed per task scope) | sample/full listing |
| lilith-tex-small/Lilith_V1.0_DefaultMaterial_Diffuse.1001.png | 1,721,755 | — (texture png/jpg, not hashed per task scope) | sample/full listing |
| lilith-tex-small/Lilith_V1.0_DefaultMaterial_Diffuse.1002.png | 722,147 | — (texture png/jpg, not hashed per task scope) | sample/full listing |
| lilith-tex-small/Lilith_V1.0_DefaultMaterial_Diffuse.1003.png | 805,075 | — (texture png/jpg, not hashed per task scope) | sample/full listing |
| lilith-tex-small/Lilith_V1.0_DefaultMaterial_Diffuse.1004.png | 1,070,339 | — (texture png/jpg, not hashed per task scope) | sample/full listing |
| lilith-tex-small/Lilith_V1.0_DefaultMaterial_Glossiness.1001.png | 1,779,152 | — (texture png/jpg, not hashed per task scope) | sample/full listing |
| lilith-tex-small/Lilith_V1.0_DefaultMaterial_Glossiness.1002.png | 1,258,705 | — (texture png/jpg, not hashed per task scope) | sample/full listing |
| lilith-tex-small/Lilith_V1.0_DefaultMaterial_Glossiness.1003.png | 1,529,266 | — (texture png/jpg, not hashed per task scope) | sample/full listing |
| lilith-tex-small/Lilith_V1.0_DefaultMaterial_Glossiness.1004.png | 1,608,103 | — (texture png/jpg, not hashed per task scope) | sample/full listing |
| lilith-tex-small/Lilith_V1.0_DefaultMaterial_Normal.1001.png | 1,833,358 | — (texture png/jpg, not hashed per task scope) | sample/full listing |
| lilith-tex-small/Lilith_V1.0_DefaultMaterial_Normal.1002.png | 897,702 | — (texture png/jpg, not hashed per task scope) | sample/full listing |
| lilith-tex-small/Lilith_V1.0_DefaultMaterial_Normal.1003.png | 1,009,458 | — (texture png/jpg, not hashed per task scope) | sample/full listing |
| lilith-tex-small/Lilith_V1.0_DefaultMaterial_Normal.1004.png | 1,083,951 | — (texture png/jpg, not hashed per task scope) | sample/full listing |
| lilith-tex-small/bodyold.png | 1,607,161 | — (texture png/jpg, not hashed per task scope) | sample/full listing |

Sample filenames (identical in both): `Lilith_V1.0_DefaultMaterial_Diffuse.1001.png`, `Lilith_V1.0_DefaultMaterial_Normal.1001.png`, `0000016303495CD0.png`, `00000279A5B02380.png`, `bodyold.png`.
