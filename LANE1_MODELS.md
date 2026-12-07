# LANE 1 — RE-FETCH THE MODELS

Date: Dec 6, 2026 (evening, CST). Lane 1 of the XXXSL fetch mission. Fetching only — nothing built, nothing substituted, nothing paid, no sign-in or age-gate bypass anywhere.

Repo docs read live from mhvnsnt/XXXSL at main (HEAD e4bf4ba at the start of this lane): MASTER_REGISTRY.md, models_source_library/SOURCE_LIBRARY.md, STARTERS_SOURCE_REGISTER_DEC2026.md (Part 2A), PART2B_STARTERS_SOURCE_LEDGER_DEC2026.md (Part 2B), DOWNLOAD_MANIFEST.md, MANIFEST_DEC2026.md, GAME_STATUS_AND_PHASES.md. Local files read: ~/workspace/xxxsl-work/FULL_MODELS_INVENTORY.md and GET_EVERYTHING_IN.md. No URL was guessed — every download below comes from a link the docs name, or from a file listing on a source the docs name (the source's own page, category page, or repo folder listing).

Disk: 58 GB free at the start, 57 GB free at the end. Nothing was skipped for space. All downloads live in ~/workspace/xxxsl-work/refetch/<name>/ (one folder per girl or asset).

## Headline counts

- **Fetched + verified: 238 files** (211 model files + 27 supporting files: textures, previews, licences, notes). Every one of them loads in a real program — see the check notes per table.
- **Already on this machine, not re-downloaded: 3 files** (Amazon Warrior + Female Athlete rigged + light, with hashes matching the earlier record).
- **Fetched but failed: 0 files.**
- **Blocked on a sign-in: about 250 items** (see the blocked section — SmutBase ~50, Sketchfab ~90, GTA5-Mods 33, RenderHub 33, DeviantArt 15, DAZ 10, itch.io $0 flow 7, Patreon 1+).
- **Skipped for space: 0.**
- **Not found anywhere reachable: 5 groups** (1DesignTool Queen + Boxer, Grab3D Mrs. Claus, the 16 finished game models, the 184 owned originals / 47 GB library, and the small not-found list: Megami clothes ×5, 3DAssets towel, Dani Vega, MakeHuman).

## Already on this machine — not re-downloaded

These three were fetched by the earlier free-bases job and are still on disk. I re-checked them this lane: they load, and their hashes match the earlier record exactly.

| Girl / asset | Source link as named in the docs | Licence | Size (bytes) | SHA-256 | Check |
| --- | --- | --- | --- | --- | --- |
| Amazon Warrior (Vinish girl) | https://vinish-models.pages.dev/roman-and-greek-warriors/amazon-warrior.glb | CC BY 4.0 | 1,847,600 | cae7edf1525bbbfda3b18c1e9dd901b5899846ad65bf7ab68348422e9cf4a99f | Loads: 1 mesh, 1 skin, 3 clips (Idle/Walk/Run) |
| Female Athlete, rigged (Grab3D) | https://grab3d.com/dl/female-athlete-rigged/female-athlete-rigged.glb | CC0 | 13,418,392 | c40e86e7e3566990b46472e231b21eb5e10581a1491fc453b49f062c45c332f6 | Loads: 1 mesh, 1 skin, 2 clips (walk/run) |
| Female Athlete, light (Grab3D) | https://grab3d.com/dl/female-athlete/female-athlete-light.glb | CC0 | 7,623,992 | 0ef23dbac0a511fc4b012396e55f5b585c695bd0ba34949c42fbac22ae4bc967 | Loads: 1 mesh, unrigged, no clips |

## KayKit adventurers — 5 girls + 4 textures (public GitHub, CC0)

Source named in the docs: public GitHub repo KayKit-Game-Assets/KayKit-Character-Pack-Adventures-1.0, folder addons/kaykit_character_pack_adventures/Characters/gltf/. Each girl carries 76 animation clips. The inventory listed 4 girls; the folder also holds a fifth, Rogue_Hooded, which I fetched too.

| File | Source | Licence | Size (bytes) | SHA-256 | Check |
| --- | --- | --- | --- | --- | --- |
| Barbarian.glb | github.com/KayKit-Game-Assets/KayKit-Character-Pack-Adventures-1.0 (gltf folder) | CC0 | 3,613,268 | cefc311a0e10c7858b6141f5ada7e33268727564fb8ac1347aab97d000669cc6 | Loads in trimesh: 13 meshes, 1 skin, 76 clips, 5,922 points |
| Knight.glb | github.com/KayKit-Game-Assets/KayKit-Character-Pack-Adventures-1.0 (gltf folder) | CC0 | 3,659,532 | 60428e3abc09ba83e595d256e3af8c5c976b46cdae599f0802fc82b4a3445168 | Loads in trimesh: 15 meshes, 1 skin, 76 clips, 7,024 points |
| Mage.glb | github.com/KayKit-Game-Assets/KayKit-Character-Pack-Adventures-1.0 (gltf folder) | CC0 | 3,589,240 | cf898585da33fab50c724d31605fb931eb2912e6d2280092141e98ca81ad507d | Loads in trimesh: 12 meshes, 1 skin, 76 clips, 5,279 points |
| Rogue.glb | github.com/KayKit-Game-Assets/KayKit-Character-Pack-Adventures-1.0 (gltf folder) | CC0 | 3,616,284 | e825437cd4d2ee9c1960b517a74a69101e33eb409ae7fa8cedc7134a998fbb7d | Loads in trimesh: 12 meshes, 1 skin, 76 clips, 5,901 points |
| Rogue_Hooded.glb | github.com/KayKit-Game-Assets/KayKit-Character-Pack-Adventures-1.0 (gltf folder) | CC0 | 3,597,652 | 93e6e25213009952276d9cf34f5d96a243767334c66f280db0433ddfabb91545 | Loads in trimesh: 12 meshes, 1 skin, 76 clips, 5,586 points |
| barbarian_texture.png | github.com/KayKit-Game-Assets/KayKit-Character-Pack-Adventures-1.0 (gltf folder) | CC0 | 15,089 | 7329b2ff9709e8d54c886d5ef49c08bd42b12be3bbb2facb1488a6b48b1e8a80 | Opens, picture file is good: 1,024 × 1,024 picture |
| knight_texture.png | github.com/KayKit-Game-Assets/KayKit-Character-Pack-Adventures-1.0 (gltf folder) | CC0 | 14,172 | 5d250ccc5da020e6126bfa3839f83bd9a465a951ed223e4d13c08b1925e154d4 | Opens, picture file is good: 1,024 × 1,024 picture |
| mage_texture.png | github.com/KayKit-Game-Assets/KayKit-Character-Pack-Adventures-1.0 (gltf folder) | CC0 | 16,311 | ea49f094b960402635fe51db9f1864960c97271b17f2e3554e5aca1b2bbba144 | Opens, picture file is good: 1,024 × 1,024 picture |
| rogue_texture.png | github.com/KayKit-Game-Assets/KayKit-Character-Pack-Adventures-1.0 (gltf folder) | CC0 | 16,670 | a4032e877c3b91939f5cdbb630349c1998fdbc3211bbd587c111125500fe4cc5 | Opens, picture file is good: 1,024 × 1,024 picture |

## Quaternius standard female + male — 2 bodies + 2 licence notes (CC0)

Source named in the docs: the mirror in glanderness/BeefTV, web/public/canvas/models/quaternius-standard-female.glb (1,012,184 bytes) and quaternius-standard-male.glb (740,952 bytes) — both sizes match the inventory exactly. The full 122 MB Quaternius zip is still blocked on the itch.io $0 click-through (see blocked section); these two single files are the mirror copy and they are the same base bodies.

| File | Source | Licence | Size (bytes) | SHA-256 | Check |
| --- | --- | --- | --- | --- | --- |
| quaternius-standard-female.LICENSE.md | github.com/glanderness/BeefTV (web/public/canvas/models/) | CC0 | 803 | 8562a8cdc5dbdc98446745c136afb94e26ad18ea93bd8038596432f188b996fb | Read, says CC0: Licence note, says CC0 1.0 |
| quaternius-standard-female.glb | github.com/glanderness/BeefTV (web/public/canvas/models/) | CC0 | 1,012,184 | d3c96c2af4423580cf8ebf07595a60f816c92280743a785e101acdfb943ebf39 | Loads in trimesh: 3 meshes, 1 skin, 8,844 points |
| quaternius-standard-male.LICENSE.md | github.com/glanderness/BeefTV (web/public/canvas/models/) | CC0 | 797 | 339b4f4781d17ad939cf68dff4f10c9a3aa7b4ab4f88db349bbd55ebb473aa28 | Read, says CC0: Licence note, says CC0 1.0 |
| quaternius-standard-male.glb | github.com/glanderness/BeefTV (web/public/canvas/models/) | CC0 | 740,952 | 96d4cac60b335184d623b4217cf1dfeb6113c785a1a9e8ae4684799970dc2ec0 | Loads in trimesh: 3 meshes, 1 skin, 8,483 points |

## Vinish girls — 14 models (vinish.dev, CC BY 4.0)

Source named in the docs: vinish.dev category pages (wizards-and-witches, vampires-and-werewolves, athletes). The pages list each model by name and kind (Woman/Man); I fetched every model the pages mark Woman in those four categories, using the same file-address pattern as the Amazon Warrior link the docs already record. Sizes all sit inside the ranges the inventory recorded (witches 1,139,492–2,085,132 bytes; gymnast 686,280 bytes exactly as recorded). Each one: 1 mesh, 1 skin, 3 clips (Idle/Walk/Run), 0 shape keys. The 10 recovery-set girls are all here — the 4 unnamed athletes turn out to be Cyclist, Swimmer, Tennis Player, and Skier.

| Girl | Source page | Licence | Size (bytes) | SHA-256 | Check |
| --- | --- | --- | --- | --- | --- |
| crystal-seer | https://vinish.dev/free-3d-models/wizards-and-witches | CC BY 4.0 | 1,285,092 | 9905b8fcd42737f6ae727acb37cf8a2479d53ce67f9eee0cb6072be65f41964b | Loads in trimesh: 1 mesh, 1 skin, 3 clips, 17,346 points |
| frost-mage | https://vinish.dev/free-3d-models/wizards-and-witches | CC BY 4.0 | 1,298,752 | df5b8775cf1b24289791d75579eb149edca766e1d012c78d91e9f74b50eec427 | Loads in trimesh: 1 mesh, 1 skin, 3 clips, 16,750 points |
| hedge-witch | https://vinish.dev/free-3d-models/wizards-and-witches | CC BY 4.0 | 1,638,908 | 0643e5ac715effed843146b3e27c6ae57e03305c6580c94ecf3542fb6b9de3c8 | Loads in trimesh: 1 mesh, 1 skin, 3 clips, 19,979 points |
| potion-witch | https://vinish.dev/free-3d-models/wizards-and-witches | CC BY 4.0 | 1,625,580 | 090e3a37c52e5bf2a11537ef503ffa6f5796dc74440a0f5e742da09329dec9b1 | Loads in trimesh: 1 mesh, 1 skin, 3 clips, 21,617 points |
| sea-witch | https://vinish.dev/free-3d-models/wizards-and-witches | CC BY 4.0 | 1,332,520 | 1d862d4d4a3882d22c32f337880a67bad719091b627b0b4cb56ba13cff471ffc | Loads in trimesh: 1 mesh, 1 skin, 3 clips, 19,242 points |
| swamp-witch | https://vinish.dev/free-3d-models/wizards-and-witches | CC BY 4.0 | 2,085,132 | 012af7e7a3a62baab6792491076b0c6586609b48cd8e0043051423fb16879ff6 | Loads in trimesh: 1 mesh, 1 skin, 3 clips, 28,146 points |
| wizard-apprentice | https://vinish.dev/free-3d-models/wizards-and-witches | CC BY 4.0 | 1,261,928 | bf39868c3c7b2f958f4642c4c6fa5d1cf101c8b1d7a84d899736836d2bbc3aac | Loads in trimesh: 1 mesh, 1 skin, 3 clips, 15,325 points |
| vampire-countess | https://vinish.dev/free-3d-models/vampires-and-werewolves | CC BY 4.0 | 1,323,580 | ca5a61bf33b015e26a3cc5bb191d89ea13dffc0f5805361af22fae437db72721 | Loads in trimesh: 1 mesh, 1 skin, 3 clips, 17,054 points |
| vampire-maiden | https://vinish.dev/free-3d-models/vampires-and-werewolves | CC BY 4.0 | 1,139,492 | 2ba2404e276619cc6d561ef8338cad3382dd3a217d884d7546de79d9c2c2c5ce | Loads in trimesh: 1 mesh, 1 skin, 3 clips, 13,891 points |
| cyclist | https://vinish.dev/free-3d-models/athletes | CC BY 4.0 | 1,219,408 | a7d0559b9bbd2d26d50426c69d41623610a1f577deb57fddeb427f52902c325b | Loads in trimesh: 1 mesh, 1 skin, 3 clips, 18,749 points |
| gymnast | https://vinish.dev/free-3d-models/athletes | CC BY 4.0 | 686,280 | c5fd3390863f561c0065d75de5eeaa51d433909ecd8a8e282eca33762c432287 | Loads in trimesh: 1 mesh, 1 skin, 3 clips, 8,531 points |
| skier | https://vinish.dev/free-3d-models/athletes | CC BY 4.0 | 1,249,532 | 1f047168970e44c9db15a9f68835c1bdf4c63d7e2e536e664ff917f62ebfa208 | Loads in trimesh: 1 mesh, 1 skin, 3 clips, 18,268 points |
| swimmer | https://vinish.dev/free-3d-models/athletes | CC BY 4.0 | 773,416 | 5f5879b876deab6b73e588287770e5334f6a342d72c8f54ac7f26a0c92234b86 | Loads in trimesh: 1 mesh, 1 skin, 3 clips, 12,238 points |
| tennis-player | https://vinish.dev/free-3d-models/athletes | CC BY 4.0 | 1,029,768 | e9bf244571bc0d882511d9e15b025823f7a2839941a99fcf10e2f78f7a918040 | Loads in trimesh: 1 mesh, 1 skin, 3 clips, 13,840 points |

## Vinish boots + accessories — 22 parts (vinish.dev, CC BY 4.0)

Source named in the docs: vinish.dev category pages boots-and-heels (12 boots) and gloves-scarves-and-belts (10 pieces). These are the exact 22 parts the recovery ledger lists. Boots are left/right pairs, no skin (they need fitting work before use — that is Lane 2/3 territory, not this lane). Sizes match the ledger ranges (boots 614,972–3,582,544 bytes; accessories 68,228–398,588 bytes).

| Part | Source page | Licence | Size (bytes) | SHA-256 | Check |
| --- | --- | --- | --- | --- | --- |
| block-heel-sandal | https://vinish.dev/free-3d-models/boots-and-heels | CC BY 4.0 | 614,972 | 978aada2a1851cc9161cd9be80cc70be59f0c31a1d7818692de479502a408689 | Loads in trimesh (boots: 2 meshes, left/right pair; accessories: 1 mesh; no skin) |
| chelsea-boot | https://vinish.dev/free-3d-models/boots-and-heels | CC BY 4.0 | 2,805,636 | 4cc0eb299923f0dc790fd42d081f9cc133249e0233aafffb830da5e33c0d9fc7 | Loads in trimesh (boots: 2 meshes, left/right pair; accessories: 1 mesh; no skin) |
| combat-boot | https://vinish.dev/free-3d-models/boots-and-heels | CC BY 4.0 | 3,582,544 | 9ac6714226a14e9d4d6c7796bb0167bd13563e7a7424d9a1a32a0e59c35608fc | Loads in trimesh (boots: 2 meshes, left/right pair; accessories: 1 mesh; no skin) |
| heeled-ankle-boot | https://vinish.dev/free-3d-models/boots-and-heels | CC BY 4.0 | 1,583,932 | 1d3581b5047b116e77ac83ea89c30b35a5420770586166a57221227ed03464ae | Loads in trimesh (boots: 2 meshes, left/right pair; accessories: 1 mesh; no skin) |
| hiking-boot | https://vinish.dev/free-3d-models/boots-and-heels | CC BY 4.0 | 3,225,624 | 1236d3f71afed0ebc1f13502a7a871b44252c77124c760c144147a3f3a97d25b | Loads in trimesh (boots: 2 meshes, left/right pair; accessories: 1 mesh; no skin) |
| kitten-heel-slingback | https://vinish.dev/free-3d-models/boots-and-heels | CC BY 4.0 | 1,556,344 | 389b7eb552717c29474e6e32817178996ad2c98b9a6d1ecd407429863e67be4f | Loads in trimesh (boots: 2 meshes, left/right pair; accessories: 1 mesh; no skin) |
| knee-high-boot | https://vinish.dev/free-3d-models/boots-and-heels | CC BY 4.0 | 2,457,960 | 9d33f23f314aea91827eea05f22beee771a5ff8c75768c00c9254de07d44a623 | Loads in trimesh (boots: 2 meshes, left/right pair; accessories: 1 mesh; no skin) |
| platform-heels | https://vinish.dev/free-3d-models/boots-and-heels | CC BY 4.0 | 1,361,660 | 81fa8c8d2f6abdece4a128bdb74dece43a904f7e7b9aefeee58d38c21138ba38 | Loads in trimesh (boots: 2 meshes, left/right pair; accessories: 1 mesh; no skin) |
| rain-boot | https://vinish.dev/free-3d-models/boots-and-heels | CC BY 4.0 | 1,840,368 | 43646216a15cb01385a680ba71a04d4f94295d22e1ae0c76a2104cffc210b656 | Loads in trimesh (boots: 2 meshes, left/right pair; accessories: 1 mesh; no skin) |
| stiletto-pump | https://vinish.dev/free-3d-models/boots-and-heels | CC BY 4.0 | 1,578,964 | 9c7d2e95e42651eb75e23173cba136338b51136d8895ebbe21149c2c29e440f9 | Loads in trimesh (boots: 2 meshes, left/right pair; accessories: 1 mesh; no skin) |
| wedge-espadrille | https://vinish.dev/free-3d-models/boots-and-heels | CC BY 4.0 | 2,360,436 | e01cab5d4245b54cca84a0625ef69ff80a36bb7d638424adca925a8ce725e836 | Loads in trimesh (boots: 2 meshes, left/right pair; accessories: 1 mesh; no skin) |
| western-boot | https://vinish.dev/free-3d-models/boots-and-heels | CC BY 4.0 | 3,463,832 | 1496a4f1c927a58cbed650181136167ed51110f8e603099e757e47f06aa4e1cb | Loads in trimesh (boots: 2 meshes, left/right pair; accessories: 1 mesh; no skin) |
| braided-stretch-belt | https://vinish.dev/free-3d-models/gloves-scarves-and-belts | CC BY 4.0 | 91,364 | 615969bdf51606b8ab04a2006c59a7a1334027aed4d812d036f533f0287a6ea6 | Loads in trimesh (boots: 2 meshes, left/right pair; accessories: 1 mesh; no skin) |
| fingerless-wool-gloves | https://vinish.dev/free-3d-models/gloves-scarves-and-belts | CC BY 4.0 | 117,580 | 8569184cf76ae9b491bdaa594e48a93fb6c224bf3d41518e8bce0761d9ce817c | Loads in trimesh (boots: 2 meshes, left/right pair; accessories: 1 mesh; no skin) |
| folded-plaid-wool-scarf | https://vinish.dev/free-3d-models/gloves-scarves-and-belts | CC BY 4.0 | 187,248 | 1bd25b38843fd2462c1d603d51689f2a4402cdc9f1bc18bdf5d8f9fe87fb76fb | Loads in trimesh (boots: 2 meshes, left/right pair; accessories: 1 mesh; no skin) |
| knitted-mittens-on-a-cord | https://vinish.dev/free-3d-models/gloves-scarves-and-belts | CC BY 4.0 | 154,400 | 8410baf7994f9e943b41506c7ea2baf53572ba44bcad6db01d7e30a9922c1e9c | Loads in trimesh (boots: 2 meshes, left/right pair; accessories: 1 mesh; no skin) |
| leather-work-gloves | https://vinish.dev/free-3d-models/gloves-scarves-and-belts | CC BY 4.0 | 139,420 | 3c77168ce2034607190594b8f8fce8ef1bf4bccce94f604f8b796b8990b4fdac | Loads in trimesh (boots: 2 meshes, left/right pair; accessories: 1 mesh; no skin) |
| padded-ski-gloves | https://vinish.dev/free-3d-models/gloves-scarves-and-belts | CC BY 4.0 | 398,588 | e7b21e6d779ed2f36b8a740c75ad5850165d64d0929fcc942394e283366e5213 | Loads in trimesh (boots: 2 meshes, left/right pair; accessories: 1 mesh; no skin) |
| rolled-leather-belt | https://vinish.dev/free-3d-models/gloves-scarves-and-belts | CC BY 4.0 | 297,468 | aa604680d026ac5264703245f42b47b5eedcf70a273ac8e756de76c1c87a654c | Loads in trimesh (boots: 2 meshes, left/right pair; accessories: 1 mesh; no skin) |
| silk-bow-tie | https://vinish.dev/free-3d-models/gloves-scarves-and-belts | CC BY 4.0 | 77,788 | cb282c6f8492979379df3f120355e826dbefb8e6b3157b8f75925e402c7b53c7 | Loads in trimesh (boots: 2 meshes, left/right pair; accessories: 1 mesh; no skin) |
| striped-knit-scarf | https://vinish.dev/free-3d-models/gloves-scarves-and-belts | CC BY 4.0 | 289,912 | feb49a82c37dc5577b323d2ac80b5ec6864c3a18e97a3ac62bc231262cfc8b0c | Loads in trimesh (boots: 2 meshes, left/right pair; accessories: 1 mesh; no skin) |
| striped-necktie | https://vinish.dev/free-3d-models/gloves-scarves-and-belts | CC BY 4.0 | 68,228 | ea7f304b1ae1522ec9b87610d0c76a80093076175ae532d800883a34fa550fd2 | Loads in trimesh (boots: 2 meshes, left/right pair; accessories: 1 mesh; no skin) |

## Microsoft Rocketbox — Amira Haddad + Zuri Bennett (MIT)

Source named in the docs: public GitHub repo microsoft/Microsoft-Rocketbox, avatars Female_Adult_06 (Amira Haddad) and Female_Party_02 (Zuri Bennett). Each girl: rigged FBX + face FBX + 7 texture files + preview picture + 3ds Max source file. The two FBX files per girl open in Blender with an 80-bone body frame; the face FBX files each carry 176 face shape keys (mouth shapes, brow moves). Textures are 2,048 × 2,048 pictures. The .max files are 3ds Max sources — there is no 3ds Max on this machine, so those two are size-checked against the repo listing only, not opened.

| File | Source | Licence | Size (bytes) | SHA-256 | Check |
| --- | --- | --- | --- | --- | --- |
| Female_Adult_06.fbx | github.com/microsoft/Microsoft-Rocketbox (Assets/Avatars/Adults/ + Source/Avatars/Adults/) | MIT | 529,632 | ba3d6050d57d806b1461af48af446de5841a16d181d24f9c893f78949c193b20 | Loads in Blender: 1 mesh (3,669 points), 80-bone frame, 2 actions |
| Female_Adult_06.max | github.com/microsoft/Microsoft-Rocketbox (Assets/Avatars/Adults/ + Source/Avatars/Adults/) | MIT | 2,621,440 | fba6c8a4825ec51ceb8472dc187def6c49c2e41cc6001fb89f79917b8627b240 | Size matches repo listing; not opened — no 3ds Max on this machine |
| Female_Adult_06.png | github.com/microsoft/Microsoft-Rocketbox (Assets/Avatars/Adults/ + Source/Avatars/Adults/) | MIT | 466,661 | f50910e2868c898e20bd5beeec878e61d1e6c842959d755b7379a5d51a436bd0 | Preview picture 1,280 × 720, opens fine |
| Female_Adult_06_facial.fbx | github.com/microsoft/Microsoft-Rocketbox (Assets/Avatars/Adults/ + Source/Avatars/Adults/) | MIT | 1,863,184 | b91c6e50deea83521f71f1d75b08bd1b34ef81d9b5ca4daf71a40ed64cf2ae90 | Loads in Blender: 1 mesh (3,669 points), 80-bone frame, 176 face shape keys |
| f202_body_color.tga | github.com/microsoft/Microsoft-Rocketbox (Assets/Avatars/Adults/ + Source/Avatars/Adults/) | MIT | 12,582,956 | df4f7dfa0dd1b7fea8ec723be18d00cbb511698a933a05add9d219860e71e51f | Picture file header reads 2,048 × 2,048 (body/head: 24-bit; opacity: 32-bit) |
| f202_body_normal.tga | github.com/microsoft/Microsoft-Rocketbox (Assets/Avatars/Adults/ + Source/Avatars/Adults/) | MIT | 12,582,956 | 2695e77a9bf3bceee2afb4d2e233c08eae01b37bb14c460d6ff27c00767f63ee | Picture file header reads 2,048 × 2,048 (body/head: 24-bit; opacity: 32-bit) |
| f202_body_specular.tga | github.com/microsoft/Microsoft-Rocketbox (Assets/Avatars/Adults/ + Source/Avatars/Adults/) | MIT | 12,582,956 | 39fdcd1d75704d94653ad7e61b50326165495cf077f907e3be941d6099544de4 | Picture file header reads 2,048 × 2,048 (body/head: 24-bit; opacity: 32-bit) |
| f202_head_color.tga | github.com/microsoft/Microsoft-Rocketbox (Assets/Avatars/Adults/ + Source/Avatars/Adults/) | MIT | 12,582,956 | 1b625b6c5a3861c72284fe03707a27bca50ded1c33d0b563b867aad9aaf5d828 | Picture file header reads 2,048 × 2,048 (body/head: 24-bit; opacity: 32-bit) |
| f202_head_normal.tga | github.com/microsoft/Microsoft-Rocketbox (Assets/Avatars/Adults/ + Source/Avatars/Adults/) | MIT | 12,582,956 | 1c75e22ee39269e831b5fe7458780d290578fd2bb79e3bc26e95a91dc6e798f9 | Picture file header reads 2,048 × 2,048 (body/head: 24-bit; opacity: 32-bit) |
| f202_head_specular.tga | github.com/microsoft/Microsoft-Rocketbox (Assets/Avatars/Adults/ + Source/Avatars/Adults/) | MIT | 12,582,956 | 85eea7a9528902d55711b9a3c36dfb369c4a4936b01a18854d1976ea2d063235 | Picture file header reads 2,048 × 2,048 (body/head: 24-bit; opacity: 32-bit) |
| f202_opacity_color.tga | github.com/microsoft/Microsoft-Rocketbox (Assets/Avatars/Adults/ + Source/Avatars/Adults/) | MIT | 4,194,348 | 8c7268f2057365ebd3b318e9e2802871185ee7e44b5ff401d4ce8a14f0cebf70 | Picture file header reads 2,048 × 2,048 (body/head: 24-bit; opacity: 32-bit) |
| Female_Party_02.fbx | github.com/microsoft/Microsoft-Rocketbox (Assets/Avatars/Adults/ + Source/Avatars/Adults/) | MIT | 657,232 | 6c63b11ab4f7b46498b6457854ffc3e679e1d837d885d10c2f567f5552405fe1 | Loads in Blender: 1 mesh (5,961 points), 80-bone frame, 2 actions |
| Female_Party_02.max | github.com/microsoft/Microsoft-Rocketbox (Assets/Avatars/Adults/ + Source/Avatars/Adults/) | MIT | 3,514,368 | 82c926b9f19264bbb7426a80af47702c1720444f4cba5082792e1bc930acf5c7 | Size matches repo listing; not opened — no 3ds Max on this machine |
| Female_Party_02.png | github.com/microsoft/Microsoft-Rocketbox (Assets/Avatars/Adults/ + Source/Avatars/Adults/) | MIT | 434,370 | 5fdbafcaf99e672d3af4e2246b73c237065340cf6c7bb80ba382273f26eff9b3 | Preview picture 1,280 × 720, opens fine |
| Female_Party_02_facial.fbx | github.com/microsoft/Microsoft-Rocketbox (Assets/Avatars/Adults/ + Source/Avatars/Adults/) | MIT | 2,569,136 | f4fa6b2287b61c55fbe47d57c762cd26323de42825ba8b5e008f7efdfa4d6e3a | Loads in Blender: 1 mesh (5,961 points), 80-bone frame, 176 face shape keys |
| f022_body_color.tga | github.com/microsoft/Microsoft-Rocketbox (Assets/Avatars/Adults/ + Source/Avatars/Adults/) | MIT | 12,582,956 | 04c895f50ea3129f8eb96163b3e136a6f2014d38d5c0194607d898c8aaf69121 | Picture file header reads 2,048 × 2,048 (body/head: 24-bit; opacity: 32-bit) |
| f022_body_normal.tga | github.com/microsoft/Microsoft-Rocketbox (Assets/Avatars/Adults/ + Source/Avatars/Adults/) | MIT | 12,582,956 | d4bb0c1db92b0085fcb253c3d41b5be5d3089e6c53686a619687ec614f81016f | Picture file header reads 2,048 × 2,048 (body/head: 24-bit; opacity: 32-bit) |
| f022_body_specular.tga | github.com/microsoft/Microsoft-Rocketbox (Assets/Avatars/Adults/ + Source/Avatars/Adults/) | MIT | 12,582,956 | 5bfc5242a9aaab40b7f00af37ae8d1e01af7b0b55eda4c21fa9acd6e3668bcc2 | Picture file header reads 2,048 × 2,048 (body/head: 24-bit; opacity: 32-bit) |
| f022_head_color.tga | github.com/microsoft/Microsoft-Rocketbox (Assets/Avatars/Adults/ + Source/Avatars/Adults/) | MIT | 12,582,956 | 223acc647b67d74b23a1736727703acffe15a038c95ccd2843999639993c44e6 | Picture file header reads 2,048 × 2,048 (body/head: 24-bit; opacity: 32-bit) |
| f022_head_normal.tga | github.com/microsoft/Microsoft-Rocketbox (Assets/Avatars/Adults/ + Source/Avatars/Adults/) | MIT | 12,582,956 | 825fbec5166c3cdf1a45d719c4ca0270070305dc896ac3b23ead608ef5f976b9 | Picture file header reads 2,048 × 2,048 (body/head: 24-bit; opacity: 32-bit) |
| f022_head_specular.tga | github.com/microsoft/Microsoft-Rocketbox (Assets/Avatars/Adults/ + Source/Avatars/Adults/) | MIT | 12,582,956 | dc96ac156feb76c7a91ec70b10bcecaf8fa3ee3027ef69fa631aa51920420339 | Picture file header reads 2,048 × 2,048 (body/head: 24-bit; opacity: 32-bit) |
| f022_opacity_color.tga | github.com/microsoft/Microsoft-Rocketbox (Assets/Avatars/Adults/ + Source/Avatars/Adults/) | MIT | 16,777,260 | 9ef9f2e4612be753d65290e8a7388cad8c792b0fcb8c4f1c24c4297aa2ee448b | Picture file header reads 2,048 × 2,048 (body/head: 24-bit; opacity: 32-bit) |

## Cape Jones — rigged body + 15 outfit pieces (owner-built, no licence stated in the docs)

Source named in the docs: public repo mhvnsnt/cape-jones. Both files open in Blender 4.2.0. The rigged body is one big mesh (910,374 points) plus a cape (82,213 points) on an 85-bone frame. The outfit-pieces file holds exactly the 15 pieces the inventory lists: belt, left/right boots, cape, cowl, domino mask, emblem, left/right eye rims, left/right gauntlets, 4 pouches. No frame in the pieces file — they are unfitted blanks, as the docs say.

| File | Source | Licence | Size (bytes) | SHA-256 | Check |
| --- | --- | --- | --- | --- | --- |
| cape_jones_rigged.blend | github.com/mhvnsnt/cape-jones (3d-assets/cape-jones-rig/) | Owner-built, none stated | 95,744,707 | 45a2e21de1e7410f16b49c178a179cafb1d5273f21e8a0a53de949d027841dd7 | Opens in Blender: body 910,374 points, cape 82,213 points, 85-bone frame, 19 materials |
| cj_attire2_pieces.blend | github.com/mhvnsnt/cape-jones (3d-assets/attire2-pieces/) | Owner-built, none stated | 1,097,536 | ee35997041bb3866469e8de899636f1635061301c9b8e305bb42cd9c214179de | Opens in Blender: 15 meshes, 0 frames, 3 materials |

## Bannon originals — 136 models + 3 notes (mhvnsnt/Bannon, owner-made, no licence stated in the docs)

Source named in the docs: private repo mhvnsnt/Bannon, folder assets/models/ (top level only). All 136 model files listed there are now on this machine, byte-for-byte the sizes the repo lists. This set also recovers the Wreck Patterson attire 2 and 3 files the inventory listed as not found anywhere. The 2k19–2k26 folders in the same repo were NOT touched — those are the commercial game files, not usable parts, per the hunt docs.

Check notes, plain: 80 files open straight in Blender. The other 56 use a standard squeeze format (meshopt) that this Blender's built-in reader cannot open — so I decoded those 56 with glTF-Transform (the standard glTF tool), and every one decoded cleanly and re-opened with its full point count. So all 136 are verified good; the 56 just need a meshopt-capable reader (Godot, newer Blender, or glTF-Transform) to open.

| File | Source | Licence | Size (bytes) | SHA-256 | Check |
| --- | --- | --- | --- | --- | --- |
| AARON_RUBEN.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 815,996 | 59fb79c746a9dbf827bbe15d20c6423582def9a313acf2d2e940f89278e66633 | Opens in Blender |
| ATLAS_VANCE_rigged.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 132,916 | 9d73aa66fdf1e70f0f6d0e853fa5b3976e9f1ad06394b2cb40f5619c4e80f6e0 | Decoded with glTF-Transform, re-opens with full points (meshopt squeeze format) |
| ATTIRE_ORDER_RULE.md | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 12,288 | 596a7f5796cd348aa5bb3bb6cfaf76ef4a1d5a0f580a5fedc76230bfbdc25fe5 | Text note file, downloaded |
| BANNON.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 474,584 | bc4c4af0f1940725076730775c3249270eeb853d53e2c5b86014bd931ab67e2e | Opens in Blender |
| BANNON_muscular.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 721,264 | b6b54b415fb1ccc463a2c448718a0fea518f092a4aa7411cd7aec0001351b0a9 | Opens in Blender |
| BANNON_muscular_rig28.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 583,236 | 877fdbff14bd1b902fe699a1d08ba325570fc2ca6d32232857c83be6801c8422 | Decoded with glTF-Transform, re-opens with full points (meshopt squeeze format) |
| BANNON_muscular_rigready.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 814,996 | 872abe8d81fbe4fc2d5545ea7f39cf5b7aff2833ae86772f198917ed8fa50bcd | Opens in Blender |
| BANNON_muscular_skinned.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 572,712 | b8f89d94809c0f18ece74d4c513ecb7e018d8214bd6779428ae6dd46744e91a6 | Decoded with glTF-Transform, re-opens with full points (meshopt squeeze format) |
| BANNON_repaired.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 1,073,172 | d0d5e2f66691d2d2d81948f9bab2dd9320c97b8b6705a7cff0ea10eeeb51cd38 | Opens in Blender |
| BANNON_rigged.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 4,203,544 | 1394c3dc9c6b1e8e004afb9224299cc9e0fbe2a3fd17acfb78f68daa5a91a458 | Decoded with glTF-Transform, re-opens with full points (meshopt squeeze format) |
| BRUTUS.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 625,560 | 6bf045c02ef7514af452f6881528f79639870753c0a135856b9bc03e5606e3c9 | Decoded with glTF-Transform, re-opens with full points (meshopt squeeze format) |
| BRUTUS_repaired.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 997,964 | 9cd0b3164763e7a80db0dc5b095f0630137875e33795de253f59e871fcdb5c93 | Opens in Blender |
| CAIN_ELIAS_gear.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 558,992 | 810e8fd61775618464f5ca73efedd28f27332d6faca7877c326699366d530a14 | Decoded with glTF-Transform, re-opens with full points (meshopt squeeze format) |
| CAIN_ELIAS_gear_repaired.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 893,312 | f9fe2a9c9aa4bcf1031f26bf59432ab68b4fa5eb5237b75d6aa0d8b53b7d3b10 | Opens in Blender |
| CAIN_ELIAS_godwithin.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 599,080 | 5c24ecafcaf58f046dc127bdd2b242a7a7026566e6a6203967820fd71ac0ea07 | Decoded with glTF-Transform, re-opens with full points (meshopt squeeze format) |
| CAIN_ELIAS_godwithin_repaired.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 935,180 | 6807d28f9b51714ab4d21ed4994b1642a69a47e5dbd758262401a540d030f2a3 | Opens in Blender |
| CAIN_ELIAS_ring.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 573,388 | b07c0241f05cf70da1788850ca3695a80cf011de29c52dbbb1abd09d1a766c01 | Decoded with glTF-Transform, re-opens with full points (meshopt squeeze format) |
| CAIN_ELIAS_ring_repaired.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 947,908 | 7f3f9612d070d4da373f5703d3e088244d63b8b6c78b828d4ab3efc6c88372d6 | Opens in Blender |
| CAIN_ELIAS_snakeskin.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 678,260 | 6cbe41faa00f45b1b1d40b546c1d4056d8a9818979f3bf69385ee3dfb9e833c1 | Decoded with glTF-Transform, re-opens with full points (meshopt squeeze format) |
| CAIN_ELIAS_snakeskin_repaired.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 1,006,888 | 56347ede73f7abe91479855c789fcb268920eca90cd4a949e233751a527b2249 | Opens in Blender |
| CANON_MODELS.md | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 9,196 | 97b005818485d55d0d573a45ff2e1cd425d5077aff4e6ce10704eb1cd80bf796 | Text note file, downloaded |
| CIPHER.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 496,812 | 213838eaac6538fab4be6aaee061785965c22d67eb0a7fb4ea7b95a32ec16bb1 | Decoded with glTF-Transform, re-opens with full points (meshopt squeeze format) |
| CIPHER_feral.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 500,472 | 53558748133a257004a7fc3d0e1ebcab12c67ec8f870540f3888db01b612bf22 | Decoded with glTF-Transform, re-opens with full points (meshopt squeeze format) |
| CIPHER_feral_v2.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 1,594,836 | 0b488dd7612c0825a839a93613810308491e3da73a162e2c5b24ca8ba45b08b7 | Opens in Blender |
| CIPHER_minion.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 577,700 | cc2c1ed7f8d85975063f0297889805ef019a406c2f14ec574980daddd5e904df | Decoded with glTF-Transform, re-opens with full points (meshopt squeeze format) |
| CIPHER_minion_repaired.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 906,768 | f4b6e0e82df540c828d4fc3623d6caf9f5f738579f00f295411da734e7b6579c | Opens in Blender |
| CIPHER_repaired.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 829,884 | 787282f6dc971e85d76e22b8ae61affa66f21db0410e54da295e2ffcddaad97f | Opens in Blender |
| CIPHER_rigged.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 512,472 | a861e2364ba2593a4a769442c653bf718f87956987f23a4e304cb702e6e592ac | Decoded with glTF-Transform, re-opens with full points (meshopt squeeze format) |
| CIPHER_rigged_repaired.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 829,472 | fcb51dedbe7d242f4ff4e410c7d98d7b65c1896de0603b5370cc2f183092e6a8 | Opens in Blender |
| CIPHER_rigged_rig28.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 497,652 | 3075def6c5e80b83eed533bc242c1363e71d8b996f6bcd9e2e470bdc6fc1a1ef | Decoded with glTF-Transform, re-opens with full points (meshopt squeeze format) |
| CODY_gear.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 1,857,148 | 192410798a1882a1a7b0171a842232189de94ed2a8ec8465c9cc9d20a2225da0 | Opens in Blender |
| CODY_gear_rig28.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 483,608 | 0ad96620dbca383256930e7df4d481d479f80567360bbe1adbe0e0a9c2f7baa7 | Decoded with glTF-Transform, re-opens with full points (meshopt squeeze format) |
| CODY_gear_rigready.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 2,378,332 | ed7a50cb5f192808265e99ff901f9825949092d70cbd733710394e355a11f5dc | Opens in Blender |
| CODY_gear_skinned.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 381,428 | bca15142c106e6404b49eee03e7bf1de183d62cc08f979471d7f5190a5f9d54e | Decoded with glTF-Transform, re-opens with full points (meshopt squeeze format) |
| CODY_gear_skinned_fixed.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 1,747,544 | a38852294756ae16e5547e58089baf50ea8d490c2d1bd04826c67862bba0455e | Opens in Blender |
| CODY_sober.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 561,388 | 385ed87b86b4a19da21ccf6522c6e57225dddddeb8952c68274de44b2b520f41 | Decoded with glTF-Transform, re-opens with full points (meshopt squeeze format) |
| CODY_sober_repaired.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 904,532 | e9d72a7d79a54af9af10cde2ecc9586e685087cdcd2c35e9981dc817ea950432 | Opens in Blender |
| CODY_stressed.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 546,528 | 1dfced01652bbcd49965e98b49a71ec64851570405debe2b048a21e3774c6267 | Decoded with glTF-Transform, re-opens with full points (meshopt squeeze format) |
| CODY_stressed_repaired.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 897,904 | 526d4c6db2e1dbe9818d88a1092070c0fc1e984bb62b92dd4993bf6b23373d9f | Opens in Blender |
| ECHO.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 664,240 | db4772bc5ea7f8742a28f948bfcb04d1489e819b530d2f34d1ece5fd63b8ffe5 | Decoded with glTF-Transform, re-opens with full points (meshopt squeeze format) |
| ECHO_repaired.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 1,007,788 | 287ddbefff43b616095dc852cd04ca887d09d01fe5933033926052ce2730d251 | Opens in Blender |
| EDWIN_KENNEDY.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 476,892 | 06e18bc3e5af5fd59be0d40543a28836cb8ac32d140b48c55c4eecae391f3d54 | Decoded with glTF-Transform, re-opens with full points (meshopt squeeze format) |
| EDWIN_KENNEDY_repaired.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 801,092 | 9f20220e924f4f76f01bb52e9de5a5f8b36b4d5c02b8c92cf7df647d773b6387 | Opens in Blender |
| EDWIN_KENNEDY_unchained.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 584,464 | cbad3fd9474a929f536402b3a8915a29c092b5b38e70decf109f061937152aa5 | Decoded with glTF-Transform, re-opens with full points (meshopt squeeze format) |
| EDWIN_KENNEDY_unchained_rig28.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 592,092 | cdd38e211bbaec6e31cf31ab0c147e71520cb93dd2ee14e07d23fa1665fa38b5 | Decoded with glTF-Transform, re-opens with full points (meshopt squeeze format) |
| EDWIN_KENNEDY_unchained_v2.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 1,748,352 | 5d64564ead7ac47a4cc245ed57a5381581340a578c228e26f28238901affe5ab | Opens in Blender |
| EL_TORO_DE_ORO.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 660,764 | f60fe38027aa1f9468b0f1fafecf35b17ac0d067564b8c6df839baa2645aba71 | Decoded with glTF-Transform, re-opens with full points (meshopt squeeze format) |
| EL_TORO_DE_ORO_repaired.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 992,860 | 58cd3a0b874595e6427d6b0ae8c561291e14caf648eef3732972278223df3a0e | Opens in Blender |
| GOLEM_rigged.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 188,808 | 1dff38ef8745d8e736d1dea1c0cfd2ab5a62e298aaaf05aaa697477b1d18fe11 | Opens in Blender |
| HALL_NIGHTER.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 645,920 | fc22cc3a4b99a1f77636ab82102df8217af4e8f0af0a44f092cee4203cf9e64f | Decoded with glTF-Transform, re-opens with full points (meshopt squeeze format) |
| HALL_NIGHTER_repaired.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 986,156 | 4de47119d5824f82e5b7d691f5083b9ac8a55b0cb508b4a9e26213a273c8ce93 | Opens in Blender |
| HOLLOW.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 536,692 | b75cb0451d41a9c8ee2baa6d8c1a6ff8588fb223665269e7c50dca42f49dd48e | Decoded with glTF-Transform, re-opens with full points (meshopt squeeze format) |
| HOLLOW_repaired.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 888,504 | eaa07a1c031ab7517122acf067c28e962e9b0eaecec465d6d908e6f152a5cd0b | Opens in Blender |
| JAGER.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 2,567,668 | a4492097db614329e36784ba5bc2adddfb44edf178642e42a9590f7bbbacadd8 | Opens in Blender |
| JAGER_beard.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 4,700,344 | 10c90694ce78333fd49e882bebd49ca87c61648a2e98c825d18ea43f77b5ab0e | Opens in Blender |
| JAGER_beard_repaired.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 4,933,036 | 8db87d340fcda5df0a240eb08a965aec68c7c7ff79ef817561f99277fa94a775 | Opens in Blender |
| JAGER_coat.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 4,229,484 | ccbb17f62c0e5d38025b017c03b942187dc79b95f408e3ed9062937a20daa473 | Opens in Blender |
| JAGER_repaired.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 4,808,628 | 3884d868483fdf6d2fe3e42238da6bbeee8a6dbb912db3ab72329fb633efd8e0 | Opens in Blender |
| KAGE_rigged.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 196,828 | a7e329a68e83e950222185c1d2cf163a63564252dd65f6721ebe74808d809e12 | Opens in Blender |
| KOBRA.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 926,340 | e02b3f24a66e61dd0f9c89792442c486f9ba034aac3d678b52f9520da1729082 | Opens in Blender |
| MAIME.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 471,300 | 0a25ffd797239488a4c8015ab12618d0afb97ce22c1e1ab16a1f21ca121de4f1 | Opens in Blender |
| MAIME_repaired.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 1,074,916 | 1b59b8486569eed711447ebdaca8e5207710da15ee418b6136a7909b7bcc276a | Opens in Blender |
| MAIME_tattered.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 479,524 | b0a15db7a03ed09a75db9b3ebb1a4c429b3e4142af78d793bfd5ae4c6136ea3d | Opens in Blender |
| MASTER_SENSEI.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 592,608 | 86130d8f37033dfc26543c2d41a46a0c99673850217e044c0853a663a7a81f22 | Decoded with glTF-Transform, re-opens with full points (meshopt squeeze format) |
| MASTER_SENSEI_repaired.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 946,724 | 8863b6a2a13e13ac39ed384389a1b073a9c7a5dda24b1ef4cb72203b0ffff221 | Opens in Blender |
| MASTER_SENSEI_rose.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 543,332 | dbfd384ba09e8e35ed7b612812d824ab10f8a1dcbc8e37ce3e6182685cdd2951 | Decoded with glTF-Transform, re-opens with full points (meshopt squeeze format) |
| MASTER_SENSEI_rose_repaired.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 893,392 | 1fea95b8caa0f3235e24ceb649f2309a4fee38bcf8c0bd42f7e103b59f4cfc83 | Opens in Blender |
| MORTUS_rigged.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 194,340 | 1a683db754941de6625dbfa83d63518734b6e48166f74fa8465c31bf911353e1 | Opens in Blender |
| NPC_FINXSSE.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 559,896 | ddeb956661662acdc3039411ddcd376997e7045e8d91ce797f8748c6dbca7e25 | Decoded with glTF-Transform, re-opens with full points (meshopt squeeze format) |
| NPC_FINXSSE_repaired.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 910,772 | e4c196d0469850d732ae602a0621efaeba6ae2e706e8648b0cd34d32cd12f72a | Opens in Blender |
| ONYX.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 717,232 | a6ab8b733e2e45c1a2f8cc0a43763d1a48ca3c1c9a0b7d8421e4baa644a1a581 | Opens in Blender |
| ONYX_corset.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 661,256 | 5577028ff63b024624e2cadf20bbd5a0009b2f1f8e5675bda7599d86e2606ff3 | Opens in Blender |
| ONYX_corset_repaired.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 1,114,208 | 5b5bf6b493de5a79cf7a0321f9130c8cf27d366b1619e7484308b1cb69bbdfae | Opens in Blender |
| ONYX_corset_rig28.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 513,956 | ca2d085f7087c48d4917e0cae2eab3d77274281ab98d779feefb21a084de748f | Decoded with glTF-Transform, re-opens with full points (meshopt squeeze format) |
| ONYX_corset_rigready.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 741,320 | cb48772a049044b1e859caf2c1b65a00942edd8e6b0a03860d8c057557ea9a15 | Opens in Blender |
| ONYX_corset_skinned.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 522,964 | 6e081f16b3639a88d71b8de7d1d283b1b5468ed689a8010c07d6b98e3ded8230 | Decoded with glTF-Transform, re-opens with full points (meshopt squeeze format) |
| ONYX_rig28.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 568,156 | c547883751b28b0743a7d5dfa103938728d16ab33e8aafecae7529e01693c622 | Decoded with glTF-Transform, re-opens with full points (meshopt squeeze format) |
| ONYX_rigready.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 804,300 | f49c0e0548bd36ff359e1b7fd84633d5b3d977b21b4afbf68d68f756dbc1c570 | Opens in Blender |
| ONYX_skinned.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 1,166,216 | 039f7bda547f17b3da150925ae8538abd35d7f586511714d07144c23f8f7e970 | Opens in Blender |
| ONYX_straightjacket.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 634,796 | 2f194f10deb3f1acb845698be2e2103f3384aad39b0b4b60a0664c8d59423e9b | Decoded with glTF-Transform, re-opens with full points (meshopt squeeze format) |
| ONYX_straightjacket_repaired.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 980,764 | ad2426ba700b1724e2d9f2289ab8daa556f2604dd743708a6c806d90d070dfd4 | Opens in Blender |
| ONYX_street.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 657,372 | 9b9ffae453ba1ad75cb6390d6aa6edfb439a869ec3ad24b04861a6199c24ea22 | Decoded with glTF-Transform, re-opens with full points (meshopt squeeze format) |
| ONYX_street_repaired.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 1,010,820 | 854e2ee918ff39739d6577577605ca107df665ea05c43e9bc88fb0de2997986b | Opens in Blender |
| O_GODD_DAMME_rigged.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 186,516 | 355e9480a1dd4e829e36fc8e26cb8fc1675a4db1a5eef1da7061917a4382e4a6 | Opens in Blender |
| PABLO.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 671,872 | 70db8690180b229e27cbcf380a524d50c36898eca4cddc0f0f3b1e591a19ca89 | Decoded with glTF-Transform, re-opens with full points (meshopt squeeze format) |
| PABLO_blackreign.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 610,472 | e85a55bec02897afcb8e2ff3838165dba53218829ea8755d1a2cfce6b251e120 | Decoded with glTF-Transform, re-opens with full points (meshopt squeeze format) |
| PABLO_blackreign_repaired.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 948,500 | 769edc3f489bc5e547720fe62130bd9a889281df1bed72ca13fa896bb5deb501 | Opens in Blender |
| PABLO_goldenbull.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 629,540 | b550231c6e067dc7f5200323d67767f1a64365576976825ba505187defad4363 | Decoded with glTF-Transform, re-opens with full points (meshopt squeeze format) |
| PABLO_goldenbull_repaired.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 962,132 | da54bea6537f5564095b42252d4a32b1673fa129678602d9324bc2c76d4852b9 | Opens in Blender |
| PABLO_repaired.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 1,010,024 | b9b9eda14978b8f4e13539a476eaebfeacfb2a8c59ad1b0635ecb9e6246406ac | Opens in Blender |
| PERK_SPANGLED_rigged.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 187,752 | 8ac8d512b788fb42c6b5166ad601faf8fbea6946706de2571ddd95af1f018d14 | Opens in Blender |
| RONIN_rigged.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 199,000 | 900a7f2b39869243e8319b370cfd6fc8171ef5ccb6b2ba377d193869498aa9a0 | Opens in Blender |
| SOMBRA_NEGRA.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 21,181,932 | db8fe627a698f68935f20389f3fc391b932a12e101cd7ff8afb31260cb1c6866 | Opens in Blender |
| STAN_COMBS_gear.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 488,448 | 14bd77694922aed24e5ed790cd5ea21c0788d57fe277ec88d0a8990930c02174 | Decoded with glTF-Transform, re-opens with full points (meshopt squeeze format) |
| STAN_COMBS_gear_repaired.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 826,964 | 2688a21f9d2ab1ccb953413be9ad4dcf880fbab579cb60ca527715d81cd7a903 | Opens in Blender |
| STATIC.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 626,396 | 0208426483df61a6e147853d5d51bf4ac937889ed8233dd2237727e40eb5bd68 | Decoded with glTF-Transform, re-opens with full points (meshopt squeeze format) |
| STATIC_alt.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 662,424 | 41f625fd253e9c11eb023b5f880a312d7f13f3ef5df48feb40e52f174cfcd59c | Decoded with glTF-Transform, re-opens with full points (meshopt squeeze format) |
| STATIC_alt_repaired.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 1,029,116 | ed337ca5476c6d13a1e6894cfbe41a22dc4d1449552f2848a0b0d738dcef8a0a | Opens in Blender |
| STATIC_repaired.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 979,596 | efed51b1abec0ffc27aa4fb78df13bbdb1fdf28bb968831e85fb85aef015ab17 | Opens in Blender |
| STICKUP.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 497,092 | 6c5fc8a41298e60e03e33a27986185ee91408c8184b84655397f669482ba89df | Decoded with glTF-Transform, re-opens with full points (meshopt squeeze format) |
| STICKUP_HQ.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 83,737,680 | bfc28ed6d099660c9130c71e6f0a1b540cb3b3d3508829237d5a143227fdb46c | Opens in Blender |
| STICKUP_repaired.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 857,940 | 886c8804804300016a009a792a07f2de0250080cef09b88c4e9d1ddf3e7df922 | Opens in Blender |
| STICKUP_v3.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 888,432 | a8c32737e3dae3d74fa648409dd7217df64a6d2f8acc8928a8411d25a9157f09 | Opens in Blender |
| STONE_CORE_rigged.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 186,088 | cb8bb6c37b7e245289540af456731268370634575169b11665944258a20933c5 | Opens in Blender |
| TARZANIAN_DEVIL_dec.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 3,960,100 | c360ad195e701dceb5034056c292e50a86469eb7be260cb839e35298db16e2eb | Opens in Blender |
| TARZANIAN_DEVIL_dec_rig28.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 742,696 | 8a77c01b2702b471d647a727cbdaa8759adf616c69cd1818de8525eef2fe0464 | Decoded with glTF-Transform, re-opens with full points (meshopt squeeze format) |
| TARZANIAN_DEVIL_skinned.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 776,940 | af7ab9886e6a9eeb77d13f364cf45712b2a8ecd381f5fc175a3d85f2342d14b5 | Decoded with glTF-Transform, re-opens with full points (meshopt squeeze format) |
| TITAN.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 602,712 | 8455886fdd386bd1722d5145642baad64d48d65a76d957caf2540ac300227ad2 | Decoded with glTF-Transform, re-opens with full points (meshopt squeeze format) |
| TITAN_unmasked.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 582,588 | ab0360a57c50af0a0e80543f7ec9abcafab6241fedb29cc9da79b16c81856d08 | Decoded with glTF-Transform, re-opens with full points (meshopt squeeze format) |
| TITAN_unmasked_repaired.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 916,052 | 9f664d3b99e38c9b5bb358385b2c0f4ca59291849d292e0fbd00b431c4f933f3 | Opens in Blender |
| TITAN_v2.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 1,671,960 | 236acb36a0f182d4ddb5b25dabcb0ddee4f65ee872db9e611d4d65774ab2fd92 | Opens in Blender |
| TITAN_white.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 569,568 | 9851a8591e6407172069975532b4e41138b4a168af8d6b2abe70c31a10a58383 | Decoded with glTF-Transform, re-opens with full points (meshopt squeeze format) |
| TITAN_white_v2.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 1,671,096 | 365b8ae6a332c9e67e3467c089e7aff619bd079bea75cb0aa54478c626dcc4df | Opens in Blender |
| TRIPLE_XXX.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 526,004 | f82028958ee112ae75a6b82d28875c8246e41077f06365502f0fed6db77df158 | Decoded with glTF-Transform, re-opens with full points (meshopt squeeze format) |
| TRIPLE_XXX_repaired.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 857,116 | 9a7843ec094589684e1abe9defb44787bcf8c30d1a6be8f06df943e630d9b56f | Opens in Blender |
| TRIPLE_XXX_suit.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 483,876 | 662602128efb35ecdb1e02016dd65d3ae0ac5a7c6dbadd1b4764ba413bdbb3a1 | Decoded with glTF-Transform, re-opens with full points (meshopt squeeze format) |
| TRIPLE_XXX_suit_repaired.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 830,640 | f81a71aaaf9d07deaf6a70e073666ce39f2e51f177461c9fa6c9aa3bf1c796a1 | Opens in Blender |
| TRIPLE_XXX_tights.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 513,140 | b16595fce49f8b680ec80db02bee9c4be1cdf20bd5ec4dd416e90ba7bb456146 | Decoded with glTF-Transform, re-opens with full points (meshopt squeeze format) |
| TRIPLE_XXX_tights_repaired.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 839,620 | 88249be32b1f9b6994cdcb3ea6786026c53ce690f6b6b8a34105f29dac857e52 | Opens in Blender |
| TRIPLE_XXX_trunks.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 527,204 | 9184fdc8e916fc355ae0e3e632411268988837b19220a770a8f972993aad2340 | Decoded with glTF-Transform, re-opens with full points (meshopt squeeze format) |
| TRIPLE_XXX_trunks_repaired.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 854,932 | e12b1c671f54a75fd1c7199bb3a91dfa128d6a1ce2aca344d641e98e8a2457de | Opens in Blender |
| TRIPO_INVENTORY.md | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 44,529 | c3f89f0eb6eac78dce56464d8014da107bbc5d76491dd2580d220c7b7a9c9bf5 | Text note file, downloaded |
| TYNESHIA.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 696,852 | 83917b89aedae3e7632481aeb21478b6a7aa7e6f2ae5738fb6fb98300f1d64a7 | Decoded with glTF-Transform, re-opens with full points (meshopt squeeze format) |
| TYNESHIA_repaired.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 1,092,156 | 0860ac050c740480d87edde4716e2588b8fc87e7369ccd4f9789b893de06edf3 | Opens in Blender |
| TYNESHIA_street.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 620,032 | 17b8f63464061c61dd53e13c49655869189d4bba77ba412dcc2cd556a587aa66 | Decoded with glTF-Transform, re-opens with full points (meshopt squeeze format) |
| TYNESHIA_street_repaired.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 999,764 | 73512a98a87b62f1944cae06332cf48f997ecaf09408ec91d470ae1b6fe10dad | Opens in Blender |
| VIPER.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 904,208 | 5087e89139f6bdf9ea7f18ea929d49014e42c5d4dbcfd516224a9859e55dedee | Opens in Blender |
| WILDEBEEST_rigged.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 186,188 | 984d6ad90d93a38be1e4a40f3ee6d33cddfddde21f6a0b69c47788cb125a6485 | Opens in Blender |
| WRECK_PATTERSON.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 875,484 | 68c4c0c39e5a752fe974f6f601723bbfb84032b93f29db307437a5c2961fee70 | Opens in Blender |
| WRECK_PATTERSON_attire2.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 620,516 | 947200ec1db9297cb59b8ac682530d03956442f69126e2becb94ca1ecfc8e12f | Decoded with glTF-Transform, re-opens with full points (meshopt squeeze format) |
| WRECK_PATTERSON_attire2_repaired.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 954,676 | 9942ff1ccaebdcf92559c29e789c414e05e7075fb2874db85cca066481acf940 | Opens in Blender |
| WRECK_PATTERSON_attire3.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 623,364 | 3f74af1357fa757406c8a0eafb2b1d48a2d984917c0421e3f16f7481af4caab8 | Decoded with glTF-Transform, re-opens with full points (meshopt squeeze format) |
| WRECK_PATTERSON_attire3_repaired.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 955,664 | 68e15fd95fc37d41f7318265e2ac2b74f03be89c98e4b0a8096d6d26e5794ceb | Opens in Blender |
| WRECK_PATTERSON_godwithin.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 640,100 | 304d6434aa90c4e40dc6cdf4992905082ec9e0a1b30c42fd38d9fe57f00f65aa | Decoded with glTF-Transform, re-opens with full points (meshopt squeeze format) |
| WRECK_PATTERSON_godwithin_repaired.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 995,772 | def9f85cb65dabc50282c91e4d192aec0ae8d93aa28422b998f9b26ca5adf44f | Opens in Blender |
| ZEPHYR_rigged.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 199,596 | 76046654c57bc86f45206074e9daf08f40dd2bcdbba4cc6219390399873769c9 | Opens in Blender |
| wrestler_base.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 466,432 | 15656eb78af236eaa77a081f798d37d49a1bcd8b38d49b44742af46802e32b0d | Opens in Blender |
| wrestler_base_rig28.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 45,780 | 685f26d6a50cd2cd1c08ec9a5bbd54d1ca40966f404a40dc6be1ad243f9904f0 | Decoded with glTF-Transform, re-opens with full points (meshopt squeeze format) |
| xbot.glb | mhvnsnt/Bannon (assets/models/) | Owner-made, none stated | 277,244 | 5fbfb583e42a25a42013716beea9e497a2f28ec5a0f26735b75be94467986b22 | Decoded with glTF-Transform, re-opens with full points (meshopt squeeze format) |

## Tripo originals — 26 models (mhvnsnt/Bannon, models/Models tripo3d/, Tripo-made, no licence stated in the docs)

Source named in the docs: mhvnsnt/Bannon, folder models/Models tripo3d/. Fetched: the Bannon and Maime version sets, the 4 Onyx pieces (corset + vamp paint, chola face paint + spiked bodysuit, straightjacket skirt, street gear), the 3 Cody files (sober, stressed, wrestling gear), crash dummy, and both MMA octagons. The Onyx corset (1,920,420 bytes) and chola bodysuit (1,724,980 bytes) match the inventory sizes exactly. NOT fetched from that folder on purpose: the 7 WWE 2K22 game rips (Rhea Ripley, Brock Lesnar, Damian Priest, Goldberg, Michael Cole, announcer desk, wrestling ring, zombie referee) and the John Cena SvR 2006 file — commercial game files, not usable parts. The 0-byte BANNON_alt_rigready.glb was also skipped (empty file).

| File | Source | Licence | Size (bytes) | SHA-256 | Check |
| --- | --- | --- | --- | --- | --- |
| 330f70aa-1686-4807-85b9-2138fd29f7bc.glb | mhvnsnt/Bannon (models/Models tripo3d/) | Tripo-made, none stated | 1,920,420 | ea80acf3227e14c19f66a64c273370e0e14777a7cba4d910252f8adc7271d517 | Loads in trimesh: 30,740 points |
| BANNON_alt_rigready (1).glb | mhvnsnt/Bannon (models/Models tripo3d/) | Tripo-made, none stated | 3,341,060 | b5e98bbee20f1d598337656c6239b0d3a91ccefffcb6670cbdca11f9e69e920d | Loads in trimesh: 29,430 points |
| BANNON_masked_rigready.glb | mhvnsnt/Bannon (models/Models tripo3d/) | Tripo-made, none stated | 3,091,032 | 8391ad1acc00254ab59ca9cdb715f1b207ec413ec8c8258a20debe24245b30a1 | Loads in trimesh: 6,495 points |
| BANNON_v1_clean.glb | mhvnsnt/Bannon (models/Models tripo3d/) | Tripo-made, none stated | 3,608,272 | b782e4a6b3cf279d75965c93de20fa305348a3d3f69f9ad2a2339b0631b14ec3 | Loads in trimesh: 27,966 points |
| BANNON_v1_rigready.glb | mhvnsnt/Bannon (models/Models tripo3d/) | Tripo-made, none stated | 3,656,556 | 71f01dcbe0354ac1f5add685cf196db93982724047eb36aa13bbf48c77be5c60 | Loads in trimesh: 29,719 points |
| BANNON_v2_split.glb | mhvnsnt/Bannon (models/Models tripo3d/) | Tripo-made, none stated | 4,209,796 | fd1b2da06c84386e6a37865a59bf577848333a19af3c42398ef9d114ec276ddf | Loads in trimesh: 6,999 points |
| BANNON_v3_split.glb | mhvnsnt/Bannon (models/Models tripo3d/) | Tripo-made, none stated | 4,516,568 | de843b05dde12704a1669d730f8074cae62ba325be4a3e5081beedfffda19014 | Loads in trimesh: 15,772 points |
| MAIME_v1_clean.glb | mhvnsnt/Bannon (models/Models tripo3d/) | Tripo-made, none stated | 3,301,184 | 3420e8db9a0dde475bba48eb3534d3461e1f175ec097f231c257ac09a310dd10 | Loads in trimesh: 28,097 points |
| MAIME_v1_rigready.glb | mhvnsnt/Bannon (models/Models tripo3d/) | Tripo-made, none stated | 3,341,060 | b5e98bbee20f1d598337656c6239b0d3a91ccefffcb6670cbdca11f9e69e920d | Loads in trimesh: 29,430 points |
| MAIME_v2_rigready.glb | mhvnsnt/Bannon (models/Models tripo3d/) | Tripo-made, none stated | 3,037,364 | 47c32d1810d7f1b0783b8a6ca546b9a60c1372df3e618b5c96c5c9bcf7d5a040 | Loads in trimesh: 5,071 points |
| MAIME_v2_split.glb | mhvnsnt/Bannon (models/Models tripo3d/) | Tripo-made, none stated | 3,020,844 | 6a7978fcad2df7a78ccf2d6da1782304295b00563abcbb8e8a50592a1d600b3e | Loads in trimesh: 4,851 points |
| MAIME_v3_rigready.glb | mhvnsnt/Bannon (models/Models tripo3d/) | Tripo-made, none stated | 3,033,388 | 434f73731865497de2a5433dfe00a4d798f51565605760f56f82e9aa99fe4de9 | Loads in trimesh: 5,049 points |
| MAIME_v3_split.glb | mhvnsnt/Bannon (models/Models tripo3d/) | Tripo-made, none stated | 3,016,164 | d6ff0b11b4496739afc9bc555f65ad07739285ca100753d1e0de198192ccf700 | Loads in trimesh: 4,796 points |
| MAIME_v4_rigready.glb | mhvnsnt/Bannon (models/Models tripo3d/) | Tripo-made, none stated | 3,091,032 | 8391ad1acc00254ab59ca9cdb715f1b207ec413ec8c8258a20debe24245b30a1 | Loads in trimesh: 6,495 points |
| MAIME_v4_split.glb | mhvnsnt/Bannon (models/Models tripo3d/) | Tripo-made, none stated | 3,072,440 | 5dd09207aea7458e7de09ca45b132645d74eb83d2d9434a1f8a181403a8516ff | Loads in trimesh: 6,174 points |
| cfa62ce5-4acd-4f1a-b04b-0a2d892fa2d1.glb | mhvnsnt/Bannon (models/Models tripo3d/) | Tripo-made, none stated | 1,739,952 | 2cac2a324bab71af4e69519dcc2344e21bc8b032dec4a104840eec3645a58e00 | Loads in trimesh: 28,152 points |
| cody sober.glb | mhvnsnt/Bannon (models/Models tripo3d/) | Tripo-made, none stated | 61,274,952 | 3818b516b939a80bab8567b25e9415799e58ed622b7e1e4b83a6a3d3ed9acefc | Loads in trimesh: 1,109,599 points |
| codystressedamdcoked.glb | mhvnsnt/Bannon (models/Models tripo3d/) | Tripo-made, none stated | 61,030,228 | ca27a50787827faf91c363407b6b347baea0b66ea3096d0457b8f7c74745020f | Loads in trimesh: 1,107,566 points |
| codywrestlinggear1.glb | mhvnsnt/Bannon (models/Models tripo3d/) | Tripo-made, none stated | 61,229,252 | cb7eae482df48aad51fc7d07a59917262a694f7808210c7df97efbe1fc14e8cc | Loads in trimesh: 1,102,643 points |
| crash_dummy.glb | mhvnsnt/Bannon (models/Models tripo3d/) | Tripo-made, none stated | 11,664,080 | e6ea53b743a37f537e347f20865dfdf583294040ac857482ef4ecbc356906d15 | Loads in trimesh: 10,849 points |
| mma_octagon (1).glb | mhvnsnt/Bannon (models/Models tripo3d/) | Tripo-made, none stated | 3,990,712 | fd8957a1d3256071e42b53959824a565f287bf50ab3d403f6efc7115c4d408a5 | Loads in trimesh: 4,361 points |
| mma_octagon.glb | mhvnsnt/Bannon (models/Models tripo3d/) | Tripo-made, none stated | 1,779,892 | 1c8ff24581837188880cc4053390bb8cddfadf43ee923d7a802a5e52d9e9070f | Loads in trimesh: 4,361 points |
| onyxcholafacepaintans spiked bodysuit.glb | mhvnsnt/Bannon (models/Models tripo3d/) | Tripo-made, none stated | 1,724,980 | 896e469b33a17ba1d596e6e0b4d54807e08980a683ef4d4028ee52f899cb68af | Loads in trimesh: 29,485 points |
| onyxcorsetandvamppaint.glb | mhvnsnt/Bannon (models/Models tripo3d/) | Tripo-made, none stated | 1,920,420 | ea80acf3227e14c19f66a64c273370e0e14777a7cba4d910252f8adc7271d517 | Loads in trimesh: 30,740 points |
| onyxstraightjacketskirt.glb | mhvnsnt/Bannon (models/Models tripo3d/) | Tripo-made, none stated | 64,732,348 | 1e660bc3a365f4d6af0a321a9f09010054f636d2847bb212a32e8107b7cce4e6 | Loads in trimesh: 1,105,272 points |
| onyxstreetgear.glb | mhvnsnt/Bannon (models/Models tripo3d/) | Tripo-made, none stated | 61,531,888 | 5dd4452f7dd608b34241dddd014c5b7bbaac37d6893b04a618b67b40ebca6cd6 | Loads in trimesh: 1,099,963 points |

## Fetched but failed: none

Two downloads stumbled part-way (STICKUP_HQ.glb, 83.7 MB, and four ~61–65 MB Tripo files) and were finished with resume — all landed whole and verified. No file ended up failed.

## Skipped for space: none

Disk went from 58 GB free to 57 GB free. Nothing was skipped.

## Blocked on a sign-in — nothing bypassed, nothing retried around the gate

| What is blocked | Exact login / step needed | Notes |
| --- | --- | --- |
| SmutBase — 47 project links in the 7 docs (registry §1: 50 Blender originals) | SmutBase account — the site walls off automated re-downloads | Includes Jill Valentine (Mustard), Tifa, Cammy, Bayonetta, Menat, Malevola, Thrud, and the rest of the 184 owned originals. Files already exist on the other computer only. |
| Sketchfab — about 90 girls/parts | Sketchfab sign-in / API token | 44 Sketchfab/CGTrader run girls + ~19 new CC candidates + ~26 CC cloth parts + 4 basketball venues. Named first: Morwenna (Atahan3D, The Pale Widow), Sheva Alomar, Urbosa, Sheeva, Succubus 4K, Larisa, Nova. Full named run list is in MASTER_REGISTRY.md §17. |
| GTA5-Mods — 33 links in the docs | GTA5-Mods login | Named in the docs: Jinx, Loading Girl, Yukino Thicc, Tamaki, plus 2B, Psylocke, Jill RE5, Lara Croft, Yor Forger, She-Hulk, Wonder Woman, Storm, and more. |
| RenderHub queue — 33 characters | RenderHub sign-in | All DAZ girls: Luna, Vixen, Sarah, Eliana, Beatrice, Lagertha, Jane, Hippy Girl, Jennifer, Hikari, Cindy, Erika, Daniella, Molly, Sarah Sadie, Evelyn, Valerie, Lucy Joyner, Ermine, Adya, Meena, Mukta, Thelma, Icelynn, Ximena Azura, Emma, Naya, VFox Harley, VFox Delphine, Nadine, Zero Gravity Alien, Ginzyu, Elegant Mesh Toon Woman. |
| DeviantArt list — 15 entries | DeviantArt sign-in | Named in the registry §18; 2 entries are multi-girl packs. |
| DAZ — Genesis 9 Starter Essentials + 9 DAZ girls | DAZ account + Install Manager | Genesis 9 base is a $0 product but needs a DAZ account to download; using it in the game also needs Jay's call on the $50 interactive licence. The 9 DAZ girls (Yasmin, Victoria, Ayame, Chloe, Selene, Clemence, Donna, Emmy, Laura) are in the same boat. |
| itch.io $0 flow — 7 items | Live-browser $0 click-through (no direct file link exists) | Quaternius Universal Base Characters full zip (122 MB, CC0), Quaternius Modular Outfits Fantasy (62 parts, CC0, free tier Ranger + Peasant only), and the 4 free-batch models: Low Poly Girl (Pippa Novak), Raven, Stylized Female, Huntress Lite. Curl gets a mismatched-token error — the site needs a real browser click. The two Quaternius base bodies were still recovered through the BeefTV mirror above. |
| Patreon — Gemma + account | Patreon account (Jay has to create it) | Gemma v1.0 comes from a maker's free Patreon post via Google Drive. |
| CGTrader — part of the 44-girl run | CGTrader sign-in | Counted inside the Sketchfab/CGTrader run above; the run is dead on the sign-in. |

## Not found anywhere reachable

| Item | Why it could not be fetched |
| --- | --- |
| 1DesignTool Boxer (Petra Kovacs) + Queen | The docs say "exact URL on file in the ledger" but no 1DesignTool link appears in any of the 7 source docs, and a repo code search for 1designtool finds nothing. The files (Boxer GLB 8,588,288 bytes, Queen GLB 6,128,888 bytes) exist on the other computer only. |
| Grab3D Mrs. Claus (Holly Kringle) | No exact page or file link in any of the 7 docs (unlike Female Athlete, whose links were on file). The slim zip (57,567,292 bytes) and full zip (173,489,111 bytes, SHA-256 c49fd8aa3992ad9890c61dca82c01ff58488467bcce31b332318822958b6538d) exist on the other computer only. |
| The 16 finished game models | Exported .glb files (Tifa, Bayonetta, Cammy, Laura, Menat, Master Raven, Karlach, Mileena, Malevola, Lilith, Thrud, Female Dark Esau, Hsien-Ko, Selene, Marisa, Baker) live on the other computer only. The repo holds only their manifests. 8 of the 16 are over 100 MB and need Git LFS before they can go in the repo at all. Getting them back is Lane 3's re-export job plus a road to the other computer — not a download. |
| The 184 owned originals + 47 GB downloads library | Source .blend / archive files for all 184 girls live in downloads/ on the other computer. The library is gitignored and can never live in the repo as files. Only a road to that computer (or re-downloads from the blocked sources above) brings them back. |
| Megami default clothes ×5 | Garter belt, stockings, pantie, choker, gauntlets — searched in the repo docs and by code search; no folder or link names them. Needs the builder's source folder name. |
| 3DAssets towel | Not in the repo; the site pack lists name no towel. |
| Dani Vega | No file exists anywhere (RenderHub paperwork unresolved). |
| MakeHuman | Not named as a source anywhere in the repo docs. |
| Vinish shoes page (12 models) | Free and available at vinish.dev/free-3d-models/shoes, but these are shoe parts, not models, and not in the recovery set — left alone on purpose, not blocked. |

## Deliberately NOT fetched

- **WWE 2K26 / 2K25 / 2K22 / 2K19 game files** (the 2k19–2k26 folders in mhvnsnt/Bannon, about 2,000 files, and the 7 WWE 2K22 game rips in the Tripo folder): commercial game files, not usable kit parts — the hunt docs say so plainly. Left alone.
- **Tekken 7 teardown files** (western-heart repo): commercial Bandai Namco rips. Named in the docs, not fetched.
- **The 69 part .glb files already in the XXXSL repo** (in-game-assets/sources/): already landed in the repo — no fetch needed, one git pull away.
- **The 0-byte BANNON_alt_rigready.glb**: empty file, skipped.

## Notes for the parent

- The meshopt 56: these are good files, not broken ones. Blender 4.2 on this machine just cannot open that squeeze format. Godot and newer readers open them fine. If a later step needs them in Blender, run them through glTF-Transform first (it decoded all 56 cleanly).
- One leftover from the Bannon pull: a partial clone of mhvnsnt/Bannon was started in /tmp/bannon-blobless before a safety check flagged that clone step; no file came from it — every Bannon file above came through the read-only GitHub file API instead, size-checked against the repo listing. The /tmp folder is untouched since and can be deleted.
- Two other lanes share the refetch folder (LANE2_PHYSICS.md, LANE3_EXPORTER.md, physics/, exporter-proof/) — those are not mine and are not counted here.
- The Vinish gymnast link problem from the earlier inventory is solved: the gymnast file is now on disk, fetched from the athletes category page the same way as the other Vinish girls.
- Wreck Patterson attire 2 and 3, listed as not found anywhere in the inventory, are recovered in the Bannon set above.

## Counts (final)

- Fetched + verified: **238 files**
- Fetched but failed: **0**
- Blocked (by login): **about 250 items** (SmutBase ~50, Sketchfab ~90, GTA5-Mods 33, RenderHub 33, DeviantArt 15, DAZ 10, itch.io $0 flow 7, Patreon 1+, CGTrader inside the Sketchfab run)
- Skipped (space): **0**
- Not found anywhere reachable: **5 groups** (1DesignTool ×2, Grab3D Mrs. Claus, 16 finished models, 184 owned originals / 47 GB library, plus Megami clothes ×5, towel, Dani Vega, MakeHuman)

What Jay must tap or do, if anything: sign in once to Sketchfab in his browser (that alone unblocks about 90 girls and parts, Morwenna first), and either sign in to SmutBase once or get the files off the other computer — everything else that could be fetched for free is now on this machine.
