# Binary Push Ledger — mhvnsnt/XXXSL main, binaries-chunks/

Reassembly per slug: see manifest.json in each slug directory.

Method (repo precedent): the repo already stores `UAL1_Standard.glb` as base64
`source_chunks` and reassembles it. Binaries follow that exact pattern: base64
(RFC 4648, no line breaks) split into ~45,000-char text chunk files under
`binaries-chunks/<slug>/`, plus a `manifest.json` per slug (original filename,
size, sha256, chunk count/size, reassembly instructions). Text-only pushes via
the GitHub connector; nothing binary is left only on one machine.

Reassembly: `cat chunk-*.txt | base64 -d > <original_filename>`, then
`sha256sum` must equal the manifest's sha256.

## Stage 1 — small files, ~45,000-char chunks — PUSHED AND VERIFIED (2026-12-06)

Base commit before stage 1: `5bc04e4`. Three push commits, 203 files total.

| Slug | Original file | Size (bytes) | SHA-256 | Chunks | Commit | Read-back verified |
|---|---|---|---|---|---|---|
| pilot-female-walkloop | pilot_female_walkloop.glb | 1,177,972 | f04d112662f9419ca506e4f87af39d8bafabe1665af0bcd4fd0cf8f079c3ebad | 35 | 1583e372a88bc0ecfdefa1a6acf49816a80a407b | manifest ✓, chunk-0000 ✓ |
| preview-lucia-hobossy | preview-lucia-hobossy.png | 317,391 | d8956e89dd3d02d800b66c0fdb4307730af2ece431d38bae69c42ff35f70e730 | 10 | 5e1300b4e56d8e9aac10910a5d96988e5c8b9a3f | manifest ✓, chunk-0000 ✓ |
| preview-lucia-sk1p | preview-lucia-sk1p.png | 570,284 | 938650b8b12535badf4453abe7c5628cacef954bb14a7f12c8833240672fe918 | 17 | 5e1300b4e56d8e9aac10910a5d96988e5c8b9a3f | manifest ✓, chunk-0000 ✓ |
| preview-mandy | preview-mandy.png | 307,150 | 32926c294787734e24265723d9440511a8b31ce3ba6b582f0e38e5c842940357 | 10 | 5e1300b4e56d8e9aac10910a5d96988e5c8b9a3f | manifest ✓, chunk-0000 ✓ |
| preview-roku-cabot-v2 | preview-roku-cabot-v2.png | 666,991 | dec94025f97c391e3ec0d40e35f661fead12ecf321795c9a5e192a073a09fe4e | 20 | 5e1300b4e56d8e9aac10910a5d96988e5c8b9a3f | manifest ✓, chunk-0000 ✓ |
| preview-roku-gifdoozer | preview-roku-gifdoozer.png | 805,751 | 74d4222ecdd2f542f045e90d82f420cb8cdc07c001b50f2433041fa86901f5ba | 24 | 5e1300b4e56d8e9aac10910a5d96988e5c8b9a3f | manifest ✓, chunk-0000 ✓ |
| preview-valentina | preview-valentina.png | 656,686 | e469c53e58b9dc6a08e63d5ce81d4e84a0ae29449c65255ca8d96fcf203a3af0 | 20 | 5e1300b4e56d8e9aac10910a5d96988e5c8b9a3f | manifest ✓, chunk-0000 ✓ |
| preview-vicki | preview-vicki.png | 304,754 | 881882192cdeb8490764e81ba1674d669e7f6cad87c4f6a6b4e3a2a6da6e8979 | 10 | 5e1300b4e56d8e9aac10910a5d96988e5c8b9a3f | manifest ✓, chunk-0000 ✓, **full reassembly from repo reads reproduces exact sha256 + size** |
| onyx-front-base | ONYX_front_base.png | 475,375 | b4f491a48f4c9f5754a88ba18e6ada439f99411adf0cea99d9baa6c88b2d91b4 | 15 | aeb26d0656a5b4958661f8f3001061fe0b3cf0c4 | manifest ✓, chunk-0000 ✓ |
| onyx-face-corset | ONYX_face_corset.png | 523,785 | a0324d1428f8c51457c33b615940e2315f876eabeec83259c876b284c32d4aa0 | 16 | aeb26d0656a5b4958661f8f3001061fe0b3cf0c4 | manifest ✓, chunk-0000 ✓ |
| onyx-front-street | ONYX_front_street.png | 476,352 | 970e491fd30f3fbd072eb60a911bd7b51de65d7a2d0a64b42575775357fbf370 | 15 | aeb26d0656a5b4958661f8f3001061fe0b3cf0c4 | manifest ✓, chunk-0000 ✓, **full reassembly from repo reads reproduces exact sha256 + size** |

Verification method: every slug's `manifest.json` and `chunk-0000.txt` were read
back from main via `get_file_contents` and byte-compared to the staged local
copies (11/11 match). Two files (preview-vicki, onyx-front-street) were fully
reassembled using only repo reads; both reproduce the manifest sha256 and size
exactly. The pilot GLB was also round-tripped locally before pushing.

### Stage 1 follow-ups queued (same chunk method, small files)
- roku-gifdoozer.gif (9,438,192 B, the GIF-study source) — small enough for
  the chunk route.
- The other 9 Onyx front-study renders in `~/workspace/xxxsl-review/onyx/`.
- GIF-study frame sheets in `~/workspace/xxxsl-recovery/intake-2026-12-06/gif-study/`.

### Recovery library — queued for chunked batches
- `~/workspace/xxxsl-recovery/sources/`: 147 files, ~152 MB (the recovered
  lost-set .glb library, incl. KayKit 13-piece split, Megami-default x5,
  Bannon bodies, Onyx variants). Wider recovery tree totals 152 .glb /
  ~6.8 GB including intake and morph-layer material (SY200 G8 pack).
- Morph layer: `~/workspace/xxxsl-recovery/morph-layer/` (SY 200 G8 zip +
  ledgers) — queued with the library.

### Intake source packages — queued (too large for the 45k-chunk route)
Local home: `~/workspace/xxxsl-recovery/intake-2026-12-06/`, all hash-verified
on download. These go via the stage-2 8 MiB-piece route below, or a real git
push route.

| File | Size (bytes) | Note |
|---|---|---|
| roku-gifdoozer.blend | 662,500,365 | Tier S donor; ND licence, permission ask owed before shipping in game |
| lucia-hobossy.rar | 562,672,552 | |
| vicki.rar | 523,652,238 | |
| mandy.rar | 496,893,944 | |
| roku-cabot-v2.blend | 145,954,540 | partial default (anatomy layer needed) |
| valentina.blend | 102,237,992 | texture pack still pending (separate download) |
| lucia-sk1p.blend | 99,954,794 | texture pack still pending (separate download) |

Unpacked working copies also exist on disk (roku-gifdoozer-unpacked.blend
1,238,262,865 B; valentina-unpacked.blend 356,217,889 B;
roku-cabot-v2-unpacked.blend 223,669,487 B) — working copies only; the
hash-verified originals above are the canonical ones to push.

## Stage 2 — big files, 8 MiB pieces, one .b64 per piece
- roku-gifdoozer-gif: PIECE piece-0000.b64 PUSH FAILED after retry- roku-gifdoozer-gif: PIECE piece-0000.b64 PUSH FAILED after retry- roku-gifdoozer-gif: PIECE piece-0000.b64 PUSH FAILED after retry- **Recovery library: 3dassets-cleats (1 files)** (`recovery-3dassets-cleats`): 1 pieces, 60116 bytes total. Commits: fdc9bf06ee92, 418d2318c3ab. Verified: YES — all 2 files size-match; manifest sha verified- **Recovery library: 3dassets-hockey-gloves (1 files)** (`recovery-3dassets-hockey-gloves`): 1 pieces, 77384 bytes total. Commits: 470bff6bbc3c, 7241ea7cb5dd. Verified: YES — all 2 files size-match; manifest sha verified- **Recovery library: 3dassets-knee-elbow-pads (1 files)** (`recovery-3dassets-knee-elbow-pads`): 1 pieces, 28740 bytes total. Commits: 47e315af628e, 8be52b9b9113. Verified: YES — all 2 files size-match; manifest sha verified- **Recovery library: 3dassets-mouthguard (1 files)** (`recovery-3dassets-mouthguard`): 1 pieces, 11588 bytes total. Commits: 0aa22b799722, fffeeef8e9c0. Verified: YES — all 2 files size-match; manifest sha verified- **Recovery library: 3dassets-receiver-gloves (1 files)** (`recovery-3dassets-receiver-gloves`): 1 pieces, 8732 bytes total. Commits: c775070dc3eb, e390aa3603cf. Verified: YES — all 2 files size-match; manifest sha verified- **Recovery library: 3dassets-shin-guards (1 files)** (`recovery-3dassets-shin-guards`): MANIFEST FAILED- **Recovery library: 3dassets-shin-guards (1 files)** (`recovery-3dassets-shin-guards`): MANIFEST FAILED- **Recovery library: 3dassets-shoulder-pads (1 files)** (`recovery-3dassets-shoulder-pads`): MANIFEST FAILED- **Recovery library: 3dassets-stadium-helmet (1 files)** (`recovery-3dassets-stadium-helmet`): MANIFEST FAILED- **Recovery library: ashlane-footwear (8 files)** (`recovery-ashlane-footwear`): MANIFEST FAILED- **Recovery library: ashlane-gloves (8 files)** (`recovery-ashlane-gloves`): MANIFEST FAILED- **Recovery library: ashlane-hair (4 files)** (`recovery-ashlane-hair`): MANIFEST FAILED
## Git route — plain git + LFS (2026-12-07, boss go-ahead in plain words, clean-merge condition)

Fresh shallow clone at ~/workspace/xxxsl-git; every batch fetched current main
first and fast-forwarded/rebased cleanly; no force-pushes; no conflicts.
Commits landed on top of 87d421e (CMU batch 1 clips).

### Batch A1a/A1b — recovery library .glb, plain git — PUSHED + VERIFIED
Commits: 3b702a2 (35 files), dd45006 (43 files). Destination: in-game-assets/sources/<original relative path>.
78 files, 136,234,696 bytes. The other 69 library files were already in main
(verified by git blob hash, incl. the bannon-westernheart/ path set) and were NOT re-pushed.

| Repo path | SHA-256 |
|---|---|
| in-game-assets/sources/vinish-wizards-and-witches/sea-witch.glb | 1d862d4d4a3882d22c32f337880a67bad719091b627b0b4cb56ba13cff471ffc |
| in-game-assets/sources/vinish-wizards-and-witches/frost-mage.glb | df5b8775cf1b24289791d75579eb149edca766e1d012c78d91e9f74b50eec427 |
| in-game-assets/sources/vinish-wizards-and-witches/crystal-seer.glb | 9905b8fcd42737f6ae727acb37cf8a2479d53ce67f9eee0cb6072be65f41964b |
| in-game-assets/sources/vinish-wizards-and-witches/hedge-witch.glb | 0643e5ac715effed843146b3e27c6ae57e03305c6580c94ecf3542fb6b9de3c8 |
| in-game-assets/sources/vinish-wizards-and-witches/potion-witch.glb | 090e3a37c52e5bf2a11537ef503ffa6f5796dc74440a0f5e742da09329dec9b1 |
| in-game-assets/sources/vinish-wizards-and-witches/swamp-witch.glb | 012af7e7a3a62baab6792491076b0c6586609b48cd8e0043051423fb16879ff6 |
| in-game-assets/sources/vinish-wizards-and-witches/wizard-apprentice.glb | bf39868c3c7b2f958f4642c4c6fa5d1cf101c8b1d7a84d899736836d2bbc3aac |
| in-game-assets/sources/vinish-vampires-and-werewolves/vampire-countess.glb | ca5a61bf33b015e26a3cc5bb191d89ea13dffc0f5805361af22fae437db72721 |
| in-game-assets/sources/vinish-vampires-and-werewolves/vampire-maiden.glb | 2ba2404e276619cc6d561ef8338cad3382dd3a217d884d7546de79d9c2c2c5ce |
| in-game-assets/sources/vinish-roman-and-greek-warriors/amazon-warrior.glb | cae7edf1525bbbfda3b18c1e9dd901b5899846ad65bf7ab68348422e9cf4a99f |
| in-game-assets/sources/vinish-athletes/gymnast.glb | c5fd3390863f561c0065d75de5eeaa51d433909ecd8a8e282eca33762c432287 |
| in-game-assets/sources/vinish-boots-and-heels/chelsea-boot.glb | 4cc0eb299923f0dc790fd42d081f9cc133249e0233aafffb830da5e33c0d9fc7 |
| in-game-assets/sources/vinish-boots-and-heels/stiletto-pump.glb | 9c7d2e95e42651eb75e23173cba136338b51136d8895ebbe21149c2c29e440f9 |
| in-game-assets/sources/vinish-boots-and-heels/combat-boot.glb | 9ac6714226a14e9d4d6c7796bb0167bd13563e7a7424d9a1a32a0e59c35608fc |
| in-game-assets/sources/vinish-boots-and-heels/hiking-boot.glb | 1236d3f71afed0ebc1f13502a7a871b44252c77124c760c144147a3f3a97d25b |
| in-game-assets/sources/vinish-boots-and-heels/western-boot.glb | 1496a4f1c927a58cbed650181136167ed51110f8e603099e757e47f06aa4e1cb |
| in-game-assets/sources/vinish-boots-and-heels/rain-boot.glb | 43646216a15cb01385a680ba71a04d4f94295d22e1ae0c76a2104cffc210b656 |
| in-game-assets/sources/vinish-boots-and-heels/knee-high-boot.glb | 9d33f23f314aea91827eea05f22beee771a5ff8c75768c00c9254de07d44a623 |
| in-game-assets/sources/vinish-boots-and-heels/heeled-ankle-boot.glb | 1d3581b5047b116e77ac83ea89c30b35a5420770586166a57221227ed03464ae |
| in-game-assets/sources/vinish-boots-and-heels/block-heel-sandal.glb | 978aada2a1851cc9161cd9be80cc70be59f0c31a1d7818692de479502a408689 |
| in-game-assets/sources/vinish-boots-and-heels/wedge-espadrille.glb | e01cab5d4245b54cca84a0625ef69ff80a36bb7d638424adca925a8ce725e836 |
| in-game-assets/sources/vinish-boots-and-heels/platform-heels.glb | 81fa8c8d2f6abdece4a128bdb74dece43a904f7e7b9aefeee58d38c21138ba38 |
| in-game-assets/sources/vinish-boots-and-heels/kitten-heel-slingback.glb | 389b7eb552717c29474e6e32817178996ad2c98b9a6d1ecd407429863e67be4f |
| in-game-assets/sources/vinish-gloves-scarves-and-belts/leather-work-gloves.glb | 3c77168ce2034607190594b8f8fce8ef1bf4bccce94f604f8b796b8990b4fdac |
| in-game-assets/sources/vinish-gloves-scarves-and-belts/knitted-mittens-on-a-cord.glb | 8410baf7994f9e943b41506c7ea2baf53572ba44bcad6db01d7e30a9922c1e9c |
| in-game-assets/sources/vinish-gloves-scarves-and-belts/fingerless-wool-gloves.glb | 8569184cf76ae9b491bdaa594e48a93fb6c224bf3d41518e8bce0761d9ce817c |
| in-game-assets/sources/vinish-gloves-scarves-and-belts/padded-ski-gloves.glb | e7b21e6d779ed2f36b8a740c75ad5850165d64d0929fcc942394e283366e5213 |
| in-game-assets/sources/vinish-gloves-scarves-and-belts/striped-knit-scarf.glb | feb49a82c37dc5577b323d2ac80b5ec6864c3a18e97a3ac62bc231262cfc8b0c |
| in-game-assets/sources/vinish-gloves-scarves-and-belts/folded-plaid-wool-scarf.glb | 1bd25b38843fd2462c1d603d51689f2a4402cdc9f1bc18bdf5d8f9fe87fb76fb |
| in-game-assets/sources/vinish-gloves-scarves-and-belts/rolled-leather-belt.glb | aa604680d026ac5264703245f42b47b5eedcf70a273ac8e756de76c1c87a654c |
| in-game-assets/sources/vinish-gloves-scarves-and-belts/braided-stretch-belt.glb | 615969bdf51606b8ab04a2006c59a7a1334027aed4d812d036f533f0287a6ea6 |
| in-game-assets/sources/vinish-gloves-scarves-and-belts/striped-necktie.glb | ea7f304b1ae1522ec9b87610d0c76a80093076175ae532d800883a34fa550fd2 |
| in-game-assets/sources/vinish-gloves-scarves-and-belts/silk-bow-tie.glb | cb282c6f8492979379df3f120355e826dbefb8e6b3157b8f75925e402c7b53c7 |
| in-game-assets/sources/quaternius-base-characters/quaternius-standard-female.glb | d3c96c2af4423580cf8ebf07595a60f816c92280743a785e101acdfb943ebf39 |
| in-game-assets/sources/quaternius-base-characters/quaternius-standard-male.glb | 96d4cac60b335184d623b4217cf1dfeb6113c785a1a9e8ae4684799970dc2ec0 |
| in-game-assets/sources/onedesigntool-queen/queen.glb | 0ef1f72ac91b5b8b2d923844b72fa2a20d269df3d32874ee87019dce453242ce |
| in-game-assets/sources/onedesigntool-boxer-petra/boxer.glb | 43bceed9727b48ce285128a66d5a2388799429af02cec6521e9f14767a4ee4e5 |
| in-game-assets/sources/kaykit-character-pack-adventures/Knight.glb | 60428e3abc09ba83e595d256e3af8c5c976b46cdae599f0802fc82b4a3445168 |
| in-game-assets/sources/kaykit-character-pack-adventures/Barbarian.glb | cefc311a0e10c7858b6141f5ada7e33268727564fb8ac1347aab97d000669cc6 |
| in-game-assets/sources/kaykit-character-pack-adventures/Mage.glb | cf898585da33fab50c724d31605fb931eb2912e6d2280092141e98ca81ad507d |
| in-game-assets/sources/kaykit-character-pack-adventures/Rogue.glb | e825437cd4d2ee9c1960b517a74a69101e33eb409ae7fa8cedc7134a998fbb7d |
| in-game-assets/sources/bannon-bodies-box-storage/onyxcorsetandvamppaint.glb | ea80acf3227e14c19f66a64c273370e0e14777a7cba4d910252f8adc7271d517 |
| in-game-assets/sources/bannon-bodies-box-storage/onyxcholafacepaintans spiked bodysuit.glb | 896e469b33a17ba1d596e6e0b4d54807e08980a683ef4d4028ee52f899cb68af |
| in-game-assets/sources/megami-default/roses-bows-garter-belt.glb | 09dcf1a67abd995e8032a94c5e01881cd6d374d5cb1210012e9c477ba52bca8b |
| in-game-assets/sources/megami-default/roses-bows-stockings.glb | 80b86fc4bb90a0cd1fe6e4c25aaa056791cd4d934c6843fdbe68c11f6df80a67 |
| in-game-assets/sources/megami-default/roses-bows-pantie.glb | a326d086c5b6d2a57dccfc0e8e5a244d0c87927e07fcbe62ee271dc569db3e49 |
| in-game-assets/sources/megami-default/sugar-choker.glb | e6ee55522b7c59d4e5b0da7a694ecc1ad83c611ceb5968878fb5073d42dbb209 |
| in-game-assets/sources/megami-default/gauntlets-black.glb | 6f3ceb29a087ef5feb01a2539b3ea58a886e4dc7dd76c02244fd6334e355ba13 |
| in-game-assets/sources/bannon-bodies/ONYX.glb | a6ab8b733e2e45c1a2f8cc0a43763d1a48ca3c1c9a0b7d8421e4baa644a1a581 |
| in-game-assets/sources/bannon-bodies/ONYX_corset.glb | 5577028ff63b024624e2cadf20bbd5a0009b2f1f8e5675bda7599d86e2606ff3 |
| in-game-assets/sources/bannon-bodies/WRECK_PATTERSON_attire2.glb | 947200ec1db9297cb59b8ac682530d03956442f69126e2becb94ca1ecfc8e12f |
| in-game-assets/sources/bannon-bodies/WRECK_PATTERSON_attire3.glb | 3f74af1357fa757406c8a0eafb2b1d48a2d984917c0421e3f16f7481af4caab8 |
| in-game-assets/sources/bannon-bodies/onyxcholafacepaintans spiked bodysuit.glb | 896e469b33a17ba1d596e6e0b4d54807e08980a683ef4d4028ee52f899cb68af |
| in-game-assets/sources/bannon-bodies/onyxcorsetandvamppaint.glb | ea80acf3227e14c19f66a64c273370e0e14777a7cba4d910252f8adc7271d517 |
| in-game-assets/sources/bannon-bodies/ONYX_corset_rig28.glb | ca2d085f7087c48d4917e0cae2eab3d77274281ab98d779feefb21a084de748f |
| in-game-assets/sources/bannon-bodies/ONYX_corset_rigready.glb | cb48772a049044b1e859caf2c1b65a00942edd8e6b0a03860d8c057557ea9a15 |
| in-game-assets/sources/bannon-bodies/ONYX_corset_skinned.glb | 6e081f16b3639a88d71b8de7d1d283b1b5468ed689a8010c07d6b98e3ded8230 |
| in-game-assets/sources/bannon-bodies/ONYX_rig28.glb | c547883751b28b0743a7d5dfa103938728d16ab33e8aafecae7529e01693c622 |
| in-game-assets/sources/bannon-bodies/ONYX_rigready.glb | f49c0e0548bd36ff359e1b7fd84633d5b3d977b21b4afbf68d68f756dbc1c570 |
| in-game-assets/sources/bannon-bodies/ONYX_straightjacket.glb | 2f194f10deb3f1acb845698be2e2103f3384aad39b0b4b60a0664c8d59423e9b |
| in-game-assets/sources/bannon-bodies/ONYX_corset_repaired.glb | 5b5bf6b493de5a79cf7a0321f9130c8cf27d366b1619e7484308b1cb69bbdfae |
| in-game-assets/sources/bannon-bodies/ONYX_skinned.glb | 039f7bda547f17b3da150925ae8538abd35d7f586511714d07144c23f8f7e970 |
| in-game-assets/sources/bannon-bodies/ONYX_straightjacket_repaired.glb | ad2426ba700b1724e2d9f2289ab8daa556f2604dd743708a6c806d90d070dfd4 |
| in-game-assets/sources/bannon-bodies/ONYX_street.glb | 9b9ffae453ba1ad75cb6390d6aa6edfb439a869ec3ad24b04861a6199c24ea22 |
| in-game-assets/sources/bannon-bodies/ONYX_street_repaired.glb | 854e2ee918ff39739d6577577605ca107df665ea05c43e9bc88fb0de2997986b |
| in-game-assets/sources/kaykit-split/knight-top.glb | 738bed7b5a7eba6b573def7c94b9826abcd8617171dc0ca4705f3021be5f240b |
| in-game-assets/sources/kaykit-split/knight-bottom.glb | 019e1a902bb01c1a63d5e8ea47fd4405935a28bb09b491673b5f082335c8a824 |
| in-game-assets/sources/kaykit-split/knight-cape.glb | e5e7bdaeaf0c4e70244ae3062694b2bee812f82d63d0bbdf49e2adc858162538 |
| in-game-assets/sources/kaykit-split/knight-helmet.glb | 471b312f7bcfb9acd75719b5a5eece64113d36f9baa8d29f4884893d37bf2140 |
| in-game-assets/sources/kaykit-split/barbarian-top.glb | 2c8c7de8902c458dbb041a6015bdea872d8ff4ddcd56030f2963b0a37b7e302f |
| in-game-assets/sources/kaykit-split/barbarian-bottom.glb | 5039e30a7c161199d2eff3a9857d16d3e76f5685d8453463c83fb11a3bedb46c |
| in-game-assets/sources/kaykit-split/barbarian-cape.glb | 364e9c9ecdce9a871b4b43170d6d9878c590e74b373b86ba41895f278a577520 |
| in-game-assets/sources/kaykit-split/mage-top.glb | e5abc1a2722a5c6038563a421e62f95ca66100d9120e9138c76708dafed9fa8e |
| in-game-assets/sources/kaykit-split/mage-bottom.glb | 3d24da16ef0b880fbfb80b7afd3e4a3cb99c4a0f5eea81f6b1dbda74d812030a |
| in-game-assets/sources/kaykit-split/mage-cape.glb | 28208e881a8c405252119d45531eaf8160b14dbfbbdf00228cb9bf83cf2f6380 |
| in-game-assets/sources/kaykit-split/rogue-top.glb | 9c01631e22025a471941fcc47e35ea4be27227ec1f70d945b613f781eac0fa73 |
| in-game-assets/sources/kaykit-split/rogue-bottom.glb | 9d3f48dc40dd9f82b02b27a347554c7bcd09c1cf0ced38c9cf6264c3c986b054 |
| in-game-assets/sources/kaykit-split/rogue-cape.glb | 6c287fdf638ecad73638a1524a3b8ed5dc462d2d6dafa41256b3db7795085b57 |

### Batch A2 — intake gif + gif-study, plain git — PUSHED + VERIFIED
Commit: de707a6. Destination: in-game-assets/intake-2026-12-06/.

| Repo path | Size (bytes) | SHA-256 |
|---|---|---|
| in-game-assets/intake-2026-12-06/roku-gifdoozer.gif | 9438192 | 13bac16de1e57d5a375fc56984a4d88e24fce1dfc9514d06a449c01e71c89cea |
| in-game-assets/intake-2026-12-06/gif-study/roku-gifdoozer.gif | 9438192 | 13bac16de1e57d5a375fc56984a4d88e24fce1dfc9514d06a449c01e71c89cea |
| in-game-assets/intake-2026-12-06/gif-study/roku-frames/f001.png | 805751 | 74d4222ecdd2f542f045e90d82f420cb8cdc07c001b50f2433041fa86901f5ba |
| in-game-assets/intake-2026-12-06/gif-study/roku-frames/f002.png | 791807 | 14c04d7eaef49017091b9a53220fc677450b396d87fe962c122f0d1274c5a6f0 |
| in-game-assets/intake-2026-12-06/gif-study/roku-frames/f003.png | 783194 | c64f59fe04759d992f0c500cda83d50eac6288e52d1d4702146f0ceceb683db5 |
| in-game-assets/intake-2026-12-06/gif-study/roku-frames/f004.png | 772497 | c4ecde897affc5fb29bbcda297a67a9d7361f407154cda12f5d757bf96430168 |
| in-game-assets/intake-2026-12-06/gif-study/roku-frames/f005.png | 768215 | c466598ab8fa14db4d76037e1d369e6f245468f09c9a20c6e4632ecce1bada09 |
| in-game-assets/intake-2026-12-06/gif-study/roku-frames/f006.png | 763888 | 77ee8796116d53abef90fea2dc6138df69f7715fc6c2a8073d9333f16892c983 |
| in-game-assets/intake-2026-12-06/gif-study/roku-frames/f007.png | 759512 | 121a1207de2c0a27cc89569a1c8004bbd1b8e7cd67f99bd4f1e980b6476b4bd5 |
| in-game-assets/intake-2026-12-06/gif-study/roku-frames/f008.png | 757640 | b5b228a29fb6f0ecf3af8acbbbf1e6f6e9f8f600bb07779708c3cd203ef6f929 |
| in-game-assets/intake-2026-12-06/gif-study/roku-frames/f009.png | 752318 | 0756f9c581bdefa946634eeab143225e3c9572bd7445abacd9014bac1236dbe3 |
| in-game-assets/intake-2026-12-06/gif-study/roku-frames/f010.png | 746417 | 84317076ccd48bfb47507a4a879f3af242f7ff6b0bebbfa50adb19b7ca0e92dc |
| in-game-assets/intake-2026-12-06/gif-study/roku-frames/f011.png | 756532 | 8151f99f4cd727c1e4a12b40df715cd7edd6d17633f3db72659ea54b910b89fe |
| in-game-assets/intake-2026-12-06/gif-study/roku-frames/f012.png | 753512 | 4fb656bc9143a66b0de3f8ef6c455b2efe3be33fbd3581ef3ff8e6817a9e2307 |
| in-game-assets/intake-2026-12-06/gif-study/roku-frames/f013.png | 751867 | 9e921fe529f21e95702bc9d03043d008e17ed4339c40348854ec4a8ae68b21d7 |
| in-game-assets/intake-2026-12-06/gif-study/roku-frames/f014.png | 754038 | 2591976a82ccb60b92ca6a65d7d8bdd8d56f18241cf0640a0c7c41eea3ff6623 |
| in-game-assets/intake-2026-12-06/gif-study/roku-frames/f015.png | 757633 | 3dba1749762aa90f488c8e0d8ca732df51f301dc62fdd3f9caf0aa5612769d7a |
| in-game-assets/intake-2026-12-06/gif-study/roku-frames/f016.png | 753183 | 8ecfab0d89132a42fb56c7e7389514cc736e33dfafefafd441e93df22b364f44 |
| in-game-assets/intake-2026-12-06/gif-study/roku-frames/f017.png | 764474 | d4788f25272b106890412068fb9a8903988ad9d0a1d81e858aa6ae280c84e1b0 |
| in-game-assets/intake-2026-12-06/gif-study/roku-frames/f018.png | 763321 | 70fdb021b174f70230d91ded8b67ca115da7456eeb238daf60908f139d389a10 |
| in-game-assets/intake-2026-12-06/gif-study/roku-frames/f019.png | 769053 | c605e84fec6c00c9c46b3ad3a37ac6d4593f2875811396fd497ebf9690493259 |
| in-game-assets/intake-2026-12-06/gif-study/roku-frames/f020.png | 764292 | 37620a86778f580686764b41028b579d311b8c8a2461dd86988ce18cef64f5e9 |
| in-game-assets/intake-2026-12-06/gif-study/roku-frames/f021.png | 759900 | 1ea913d1f4cad4460348c07ff4361327d8be22592b47041efed2137a3e5959d9 |
| in-game-assets/intake-2026-12-06/gif-study/roku-frames/f022.png | 755423 | 6b2a250c3bf501078d1106b904a958501a46895ec0686edb8e517b033ecd2d6d |
| in-game-assets/intake-2026-12-06/gif-study/roku-frames/f023.png | 757117 | 3ea8a907a361b2a681768723f858e43b28260f1c37c63fc5457d3fbcac907745 |
| in-game-assets/intake-2026-12-06/gif-study/roku-frames/f024.png | 747750 | 263e44898f432580368cb4e8ae62d3550ea3c00062ac796947002e62e79ef8a9 |
| in-game-assets/intake-2026-12-06/gif-study/roku-frames/f025.png | 746637 | b51e43b17bbf38f46afd4c59c6dae5663e3e89caa15285295416c2aad5df1e05 |
| in-game-assets/intake-2026-12-06/gif-study/roku-frames/f026.png | 742560 | 9744bf111c32e7a9628d66da20033022f798acca175ebe9cde951cca737a4d04 |
| in-game-assets/intake-2026-12-06/gif-study/roku-frames/f027.png | 739475 | 2d07e0f31f34a1390b64437c44e75d342b5a691ff58166a9141f9b916365e55f |
| in-game-assets/intake-2026-12-06/gif-study/roku-frames/f028.png | 742654 | d43923d4f907cd55c3b8323faa74fed5e7c7759c4d82f73503d68384b6ab9555 |
| in-game-assets/intake-2026-12-06/gif-study/roku-frames/f029.png | 743967 | 0cad896ea96e11296fe43a31d275605e6ffad1af671ebac225102f104d16a74e |
| in-game-assets/intake-2026-12-06/gif-study/roku-frames/f030.png | 741463 | 2f1865345ae63ac56cfe858e2b32be9ffa1ba3b06449dde77fa1992229a24038 |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-lucia-preview.webm | 319109 | 8a5671ad57ef931f6af3d894d6d67a2813c04ec1a771a131b0192e2e6250a059 |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f001.png | 213884 | b65903329d83e523725a0356bcd8923a83f957c4fdbd4040ae5af4db9795e048 |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f002.png | 217335 | 8a375dc65eb6fe448b53aff3099fb91c9ce7763c8f7e2404675055145507c148 |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f003.png | 219444 | dd2f98c9eb0faaccd4b8de86354ccdb814a89f60b265087adf4e343ae2e4c738 |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f004.png | 221930 | 88aeefe77b93190c0ef4a7d92a3dcbf4abdcd018def482e8dabea2915bd8e155 |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f005.png | 222266 | 08b4b0d12a0623e1a15354e2f23cce35e354247be38459e7db864da90831a55c |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f006.png | 222489 | 40f32571669364285db07d0daae2260b165289cbe78b00286c32267b3f16d1db |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f007.png | 222622 | 7d67aac13c1928487733b88eb65fae7e37be02429f0aa17ab639cd8b99e11b02 |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f008.png | 223520 | d7a299c4d614c931930182954b62ad4d854ff22c8fc129702e996a0253bfd859 |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f009.png | 222627 | 625a3ad76735c9a904530b82ba4989cb243d264b740d12443cc44cb5e1fc78e7 |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f010.png | 223038 | e4dcccc61710b2a151579ff9e85e3f16f1103c32c620d0001a182aac621b1b1d |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f011.png | 224415 | 0e60b030473a4bbf42191f3d41664c5223f9788cfe873686fcac89e3d999c382 |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f012.png | 224679 | 2a44a2ea84bcea01de27acb1451ef01dd95bf174932d72b2a196c1fbd79ea215 |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f013.png | 225269 | 8bc2ca00c62dc69be3c915eea0b7a833b8024360bfe4c072805f3e43ed6de474 |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f014.png | 225792 | 5014d6e95ad53043cd2613b7d4a43d90b28bec050b408c4ad2d2c5c5b1e14cfb |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f015.png | 223829 | 51f5381d7874d0906422a1d804c3a993a257f57aa0803b4c0def7b03fe5892ce |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f016.png | 223656 | 36c51ff4e8824096b51e8d547ae0c8d041d215a3d2c693273d6ec5cd109d892b |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f017.png | 223159 | 15e825083c274cdcf9509591541ef40aa92240e775f58c5747e552ab8433f809 |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f018.png | 222535 | 4cef6b1d7d8d321acc29088b37a8011255c34afee902ae71edfb7dcfea76cdd5 |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f019.png | 223135 | 76c057869af25cc618c7ea424281b2d4f86cbd77a3ec53e539ad0825e9dacc88 |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f020.png | 222223 | d0e736896382ea943ec811de6b6851786cd70717b548697084b06a122983fdff |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f021.png | 216289 | e0c60da31bb04a6807c9923cd8f6fb099978273c45ecc5e7f046b3ac1953759d |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f022.png | 216358 | 53016ca89bcea90133cff1b7676af98fc1170c7d3f3723c109d84a9964a600c9 |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f023.png | 216017 | 6d20dd24cbf123c16df85746f15c1a265cb66b567538c1ba53d08ce539897fea |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f024.png | 215349 | 1630421aa10e1fd33e9b4995511ad46c8521f3bd9f5df88e33d81d5b7e3f9937 |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f025.png | 215162 | 206fa449efb88bf8bcc5e8c5b1a803b6a39ffcacb7a90a8ab9ef50bbc12d4134 |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f026.png | 215147 | b06e0176850775a7b5a32300d1dc74c03ea2ba9c7e8b94cc2f7ca2d1114d224b |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f027.png | 215586 | 7c25bd2fad7be00276768f61952ee95ab95e9b4844ded4850f5ad305d20fc982 |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f028.png | 216693 | 68a60aed713f8e0dbf6b98529c19b625c1fc5b39ac2fc128912350a9305ea55e |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f029.png | 217333 | f11d686c391c1ea8f8592981e6354fc72d3a57a2bf2766b844681c342e7e9da4 |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f030.png | 218194 | 5371a969eeb176015a309aa02cc5cc8832833d6090c98274ec1539c85afaa1ea |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f031.png | 216403 | a8b84d9dc27370cd3d8a6bf533429a4a4752e648805959ef5d36e53f56e39e09 |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f032.png | 218062 | 5edcf5ab4313b7cefd8fb5ec7a72a61a3bf7e0ea838460a2480c94306feb5cc2 |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f033.png | 220293 | 733bd378b3c12c7872b5dccaf369a0ed38c347934b47bd3da7d9f3d5436df845 |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f034.png | 220660 | a3d129210133123dccbabde8aeae29d903ea2295ac2cb751c389eac4df608b18 |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f035.png | 221817 | 79b9612c19d02cdca7ab3d97cf6360a105cac8ba36d346e47fe99d476b890900 |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f036.png | 222498 | 0ebff7e53da6842b32db68eaac8e60bae2378631d8c537681c84a061a19edf97 |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f037.png | 224303 | 840c6a572261bf5f0ec2f4154a2164a93c8b36c1523eb7931f15d6045e3e2085 |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f038.png | 224407 | 186fa7b1b94bc3cd3d7609d586de583f114cc696c4b3ef6d076dfdd16e87ebd1 |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f039.png | 224702 | 808b6c83a2be5ccbc2072f759477c6c3ffc2a4614607ff5ac195ba469269acec |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f040.png | 225440 | 6d4af311ea621b899bf8fe77c1c373357fbada975ef704619a82dbae51c27bf6 |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f041.png | 221702 | 3ee86c09281423c761c2141e9f4b8cbf079b66d3099e1491a0955a78fed124fc |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f042.png | 222910 | 66a7b1a12d8a4e30f29e6fe757ccbfc1da414c64da72a3ebcfca2b5829a36db7 |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f043.png | 223591 | cbad3ebe78465b5f412d5c330d813438389ba16206e5be50135a9731294da154 |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f044.png | 224661 | 07189d599f91747e3007103d364ed549262b0c54bdc3d9ff7ddb48f048281091 |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f045.png | 224967 | 1c29d5127b555fff1c22637cc4c498e85086d5858ef3433a64bca86a874e192e |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f046.png | 225537 | 966cd0b59a9a95e7c7b8c5a3e10af59efea15b1cf6b2a15eee381d1de689ff0d |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f047.png | 226425 | 9fb49e56afbfd9e57c39f0b477804ab57db8600cb6e3015633c9bd05cd332a91 |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f048.png | 226549 | 8f224f80d3970c8a38c512d171bf883da2e98555d98697d5408c4022218d54c6 |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f049.png | 227225 | 80a174556c52c1de4a52b6d6dbb30ff6ee206665811ba518f7a0564323dedbff |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f050.png | 226276 | efa4842e5823acac5132e98d7d5749c5d351ab34c02e0f0fb063f7e49448d763 |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f051.png | 220757 | e2b543cd4ccf488ec68558c6800b3828dba9ac0ee3251dbf639ce9a3b5a76570 |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f052.png | 220912 | 3c60061811b59a11d517547ac8e7e5f192b5c56d58996c6427ba68181a4772f1 |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f053.png | 219687 | 0e252bd791dd10460bd65ccceade4fd4db59e1e1cb3f9e64e8b77ea15462faf1 |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f054.png | 221062 | a2d6c27e7aed3c40d351776862bd24cfddbd7d093c726f8f90bb5764c187fc3c |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f055.png | 220556 | e79385b59eff9b83f01ad911e120a99d1d5234636a4a7738a837113b89ce8d04 |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f056.png | 221674 | 7c918d7377bdac2cacbde40693673ce0b9db0af7cf0bb28f0a3308920f88059a |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f057.png | 221665 | af2cfa7a18b436aaadeeb1d59a92c0d97e3cc3b1bda5fa0de9b58fc2d4c30aea |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f058.png | 222651 | f624ed20e1ee145e994fcb57df56ddc53108055e3952f20be227fcab1840e168 |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f059.png | 222693 | 65cb6a28253e0ff8016a9cc4af0647f8b6c0f0b9374661ded247c60b65172d72 |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f060.png | 222871 | 3d4a0786ec2211f0684c97537c28632062b70a1409d65ea3514d734fdbc29f65 |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f061.png | 219215 | 3f3d09060a99212d50b3497824af3c76f6a667a23c76a0e6154c1b47b9ea281b |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f062.png | 219838 | be07190f5ef92774fa40164942020632c1d34d6fc2bd31852e91844d40de325a |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f063.png | 220437 | 8d6e90f4e75dced456a7ad9a8d01f0d2f031e994cf568b9aa9f4844d1ab5323a |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f064.png | 221329 | 2338fc3cdf408eba0274124024acb8385c74ac677f9eca1a02b68147bc710571 |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f065.png | 219821 | b7d73678b21044d95ee992625075a00c2241c6c6f396b878a8d6db1140024d73 |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f066.png | 219529 | 2ea0b3b42a920e5889db1fa515032da81c551b513f44d79b9f02a63ccb35213f |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f067.png | 220239 | 3d4f540254c3fc9dccd1d2e3cac6636e81f38defa728364268c14d33132c8d89 |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f068.png | 219618 | 44727260809c68b62541a25632fa694aca492b605b07716504ad0de7a1ac93fa |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f069.png | 219992 | b6f8af4f2e786001f37ffe4c6a43bf3fb7742cb00ebf3552a2d11951238602e4 |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f070.png | 220054 | 8c8974e7a472b991cf808f77e0bc1c4ab67908c470c0dd0ded827879adecfef7 |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f071.png | 216329 | 5a61017a9bac71b90eaab90c8eb8fad95838e8eb77aa5fcaeb075210617c3f05 |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f072.png | 216477 | 9af8c841332e1408f114bfb8e157662d2e8754e6fbcee3956b4a2911dd790602 |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f073.png | 216308 | d44c69c165ff1cb40c0adb757a6a39eff100ef8b32564cb4aea6d704a6643a0f |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f074.png | 216070 | 77119212525c2cef51ef906f4265099dacb2287699b8187377a60842c9cc1778 |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f075.png | 215532 | 96aafde7dd87a55f3b8b5460784819d68128362cb9ab6f172d01a4295ab50afd |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f076.png | 215993 | bab7e8188b1bc8cbea6cfa069df015bfd267632e7a6b8428c9f394b66ed1cd04 |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f077.png | 216271 | 12ccbb8e899fca8a1c7b3780c2dffe2ef57380ffca36f4fa539414ac8f8a2af8 |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f078.png | 218391 | e516b36f8f5a23a4bff8f1195011bd7d43edb893be152b7e9bcc1f0e7d11237c |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f079.png | 219720 | 2ca206b4b9794207e452772b82f6ef3d3e9a44e8d92790a7c17be320e4bcc271 |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f080.png | 220629 | fab3323df8d64aba62d2ba3a2a3f35a65595e9b4afcc50ec9cccae8bed8bfc54 |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f081.png | 218816 | 69e6f126e4285dbbe3601901f859947c05d6986f1a541f806115809d69095bc1 |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f082.png | 220492 | c68afaf37718555943d46116c59a9f3b87301bf874b54e53219092b4666ba1f2 |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f083.png | 223114 | 3d869837080e915685cfeb668a52f0428494f38bead59512f70ee9d16d6808f3 |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f084.png | 225931 | 9154e2e1d27b50123ebefab8cf4c866c075c875bae9665cb0efa3317cc773b53 |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f085.png | 227380 | 36119e3d7a3a23bfeedac3cc3d8b6957646ce08dcd22c67f5230afbde305f7df |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f086.png | 229989 | 724e2ff85acb20bbdc264abcac83e1f23a06237750ce08805c597eadc42fa292 |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f087.png | 230418 | e41633ee5e6d0696c27eafe0a73a4ef66863f45ef73108d90530b05a981ea0e3 |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f088.png | 231669 | 9760a7800a3de002691083a6dca14a47db3f2b7a11429ba29a9b31ee8c3767c4 |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f089.png | 232910 | 53dddd821979138ef33c564038e89cdb2266d732540a3da73b030f0303c9ab6b |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f090.png | 232961 | 3fd54cf03340f40aea4f7077a5024bd1d0a0dd3a3240604203a985d5190ade10 |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f091.png | 227419 | 37199e43606f006f7e4f521c4373786219690ce7c71c5d2aa8507600e7034d0d |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f092.png | 228180 | b435748bcf489d5cfe7a4a1c4693914bbe1f3ca9bf3ffcdd64e1b3e3a94163ec |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f093.png | 228818 | 06951dc7d17fe787bb508c59e1c6aabaf0c912d02ecd3eb31358eb495b5a1e08 |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f094.png | 229685 | b53dbd0b9aa076889bee5359c9bad632a84c29d36d7bcb8e0397ff0f7142a3ee |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f095.png | 231836 | d596ecf94843e62395a621e26050bfdb8141b347721f73c8939637d56e8dabeb |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f096.png | 232379 | addf9aa153deae9739797396e0e75d0948880c3b4bf27eb6f273b35a16fb16ea |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f097.png | 232645 | 011005a331e1c9ee732e4d28de2f28ab9df9020164d5d6a3868f9c71f48b9c36 |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f098.png | 229492 | 76123c71e15a4c608ef7d9387d4a8e3b338064aaa4d5ce1fe9201b72fa057ddb |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f099.png | 224324 | c0edbc575512d47c4813dd6f08e7a2c1c12dd94ab65119bfda42f6923b9126ca |
| in-game-assets/intake-2026-12-06/gif-study/sk1p-frames/f100.png | 214035 | 78a79a9e01599044b7ebbfcceb350198fe4146404e21136cd02bf4c575075701 |
| in-game-assets/intake-2026-12-06/gif-study/TIMING_SHEET.md | 4496 | 481ed706c531cde3a6a7b62e262c7c6b58d14158af69a5e502e7e3add3644688 |

### Batch A3 — Onyx front-study renders, plain git — PUSHED + VERIFIED
Commit: 35c5afd. Destination: onyx-front-study/. 11 of 14 renders; the other 3
(ONYX_face_corset.png, ONYX_front_base.png, ONYX_front_street.png) are already in
main via stage-1 chunks (slugs onyx-face-corset, onyx-front-base, onyx-front-street).

| Repo path | SHA-256 |
|---|---|
| onyx-front-study/ONYX_corset_profile_render.png | 896b2d8c94e39b1b37c23b67a598c55f98182ee486a9e298d5761c29fcedf035 |
| onyx-front-study/ONYX_face_base.png | c76997beec4687ff3b891641e3bcd731c591e752ef20c1757e9e2cb8a776dc7b |
| onyx-front-study/ONYX_face_chola.png | 7b6c00fd6b4ced94d11698139f8ed070c0a93559792d910d2d5ff697e899b311 |
| onyx-front-study/ONYX_face_straightjacket.png | 99f40a9025f23d69ac03667b6ffecce7cd522fdb54ce850889ce031d3fa51cb7 |
| onyx-front-study/ONYX_face_street.png | d357bd5e1154dc8bcd57d1e62b97a76ac4c76b3b54a97cba4d2efc223432847b |
| onyx-front-study/ONYX_face_vamppaint.png | 61129f1f18ef12957d9d67519d68171d1a2c185e84897e5eeffa849277ccbf6d |
| onyx-front-study/ONYX_front_chola.png | d53561d8457312664f7c557474180b4678afddc2d5bdfa17627eb3acdc1837a0 |
| onyx-front-study/ONYX_front_corset.png | 9d627c26accfa46a73dff131f54d9b06280c4c718339ff4f279bd9718cc2c7e3 |
| onyx-front-study/ONYX_front_straightjacket.png | dac1832f55222f7018b7a11549805298567f0638b61daf9f1c7ba6745b82c95a |
| onyx-front-study/ONYX_front_vamppaint.png | 1709c5e1c2b6d0fac824161e7031333ba2f04936da7b238b442c2e6123fd2a46 |
| onyx-front-study/ONYX_profile_render.png | e196d4eedee4de2fb00822192af4476a1374e9574bf159758d68b7a34580fce9 |

### Verification (regular git)
gh api contents checks — blob sha + size match local exactly (3/3):
in-game-assets/sources/vinish-wizards-and-witches/sea-witch.glb (d9bb73c2..., 1,332,520 B),
in-game-assets/intake-2026-12-06/roku-gifdoozer.gif (4a206457..., 9,438,192 B),
onyx-front-study/ONYX_front_chola.png (29dd89d3..., 480,080 B).

### Batch B — LFS intake blends — OBJECTS PENDING ONE APPROVAL TAP
.gitattributes (tracks *.blend, *.rar as LFS) + pointer files for the 3 blends below
are committed LOCALLY in the clone as a380f93 (not yet on main: GitHub's pre-receive
hook declines pointer pushes until the LFS objects exist server-side).
Objects are staged in the clone's .git/lfs/objects cache. Both upload attempts
(curl PUT to the LFS signed URL; git lfs push origin main) are parked on platform
approval cards — one allow tap on the git lfs push card finishes the upload, then
git push origin main lands a380f93 and this section gets its VERIFIED mark.
LFS bytes queued here: 348,147,326 of the ~1 GB free quota.

| Repo path (pointer) | Size (bytes) | SHA-256 (LFS oid) | Verified |
|---|---|---|---|
| in-game-assets/intake-2026-12-06/lucia-sk1p.blend | 99954794 | 9d282418678ab366f24ce6dc1d70173a29b0e288bf3241d76c8f04c61735645f | PENDING upload |
| in-game-assets/intake-2026-12-06/valentina.blend | 102237992 | 03ec5b9cf318130857999fa344648977dcbc7ac761cd0de1baf36a9416421749 | PENDING upload |
| in-game-assets/intake-2026-12-06/roku-cabot-v2.blend | 145954540 | 2ca4b410a585bd711cb5fe022af33625e9ba622bc03b9059c3803774d3729a9e | PENDING upload |

### Remaining queue — base64 chunk route (stage 2)
LFS free quota (~1 GB) cannot hold these after batch B; they stay on the chunk route.

| File | Size (bytes) | SHA-256 |
|---|---|---|
| mandy.rar (intake) | 496893944 | 2870fd4f71b3ccc538dcd5e6f9210ef85e86cb8877b2d6448a2c747e12dba35e |
| vicki.rar (intake) | 523652238 | f5b865b388f7dd66d872087c6ce6b95a8a61f57ef43c523cf17f76f07b1ce996 |
| lucia-hobossy.rar (intake) | 562672552 | c275401f081797f900ae65033529586eb39d20a98e55fc19af5bbaec12bcfe8a |
| roku-gifdoozer.blend (intake) | 662500365 | e3b9195254d49a3283fbd5b0b0bb5402416aa0c4d4e97c2bd6bafb9e7d54346d |
| lucia_hobossy.glb (game export) | 363169384 | 35184b692adf0a8b438b74c13e22accfe5b7d80fa216e6cc5ffd4a91bba66a0e |
| lucia_sk1p.glb (game export) | 34766724 | a6ee50810b7658aa334980c3d26da5fd3aee2a722223df443cc713315c73422a |
| mandy.glb (game export) | 268763116 | 49161e945ba1864814ad7c6fda86ca26bca4a2070eab155b977ce4c504fa63a2 |
| valentina.glb (game export) | 176988476 | dff01f0ac45176eed96d8d98e11eaadf7e0f82867ddc8c09d3025717b153ad63 |
| vicki.glb (game export) | 302047052 | e96c3d3d8c45aa581692c507d32a85c54c7c69696164681d8e57e183dfebd50c |

Chunk queue total: 3,391,449,367 bytes (4 intake giants 2,245,714,615 + 5 game exports 1,145,734,752).

## Acquisition audit — 2026-12-07 (evening)

Full per-girl truth table landed: `ACQUISITION_INVENTORY.md` (commit 9c60bae)
+ `fetch-queues/` (commit 51b8421). States for all 289 tracked girls,
cross-checked against the actual repo filesystem and this machine:

| State | Count |
|---|---|
| IN_REPO (file physically in this repo) | 6 — Karlach + Mileena + Sindel (source .blend pieces in source_chunks/models/), Petra (GLB in in-game-assets/sources/), Amira + Zuri (FBX sets in refetch/rocketbox-*/) |
| LOCAL_HERE (on this VM, outside repo) | 0 registry girls (intake 7 + 5 game exports are supplementary, not registry girls) |
| BOSS_DISK_ONLY | 179 — the Dec 2–4 downloads sit in downloads/ on the boss's machine only |
| NOT_FETCHED | 97 — every one behind a verified gate: Sketchfab sign-in 37 (UIDs resolved, queue ready), SmutBase Anubis/live-browser 10, RenderHub account 33 + Dani Vega, DeviantArt sign-in 16 |
| DENIED (in-registry) | 7 (+3 struck candidates never in the registry — Morrigan Aensland, Lilith Aensland, Aiwen) |

No new girl binaries were fetched in this pass: every remaining source was
re-verified as gated from this VM (Sketchfab download API 401 anonymous;
SmutBase project pages serve the Anubis challenge to curl). Fetch queues
with exact URLs/UIDs are in fetch-queues/ so the signed-in runs execute
without re-research. Landing rhythm from here is per-girl: verify → hash →
push → update ACQUISITION_INVENTORY + this ledger → next.

### Mei — landed 2026-12-08 (browser download batch)

| Slug | Original file | Size (bytes) | SHA-256 | Pieces | Source | Licence |
|---|---|---|---|---|---|---|
| mei | MEI_DEFINITIVE.rar | 78542644 | 8d05c61d2370eed83414b6d0042f472b370f60c4a3a1d1db51c4c5cf5080389e | 4 | https://smutba.se/project/c46e5ac2-fe7f-4e9b-bdd8-e97cd1729743/ (gorodork) | Not stated in listing records on hand — verify on the SmutBase project page before shipping |

D0: PASS at file level: complete G8F body incl. Genitals material + pubic hair mesh; 5 outfit sets as separate objects/collections (Default, Gym, Micro Bikini, Pajamas, Sexy Dress); Rigify rig 710 bones. No body-type variant meshes — morphs are anatomy/cleavage keys only.

### Frieren — landed 2026-12-08 (browser download batch)

| Slug | Original file | Size (bytes) | SHA-256 | Pieces | Source | Licence |
|---|---|---|---|---|---|---|
| frieren | Frieren_xmXanim.rar | 26240197 | 842933268639c8c2302c8af7484acfcf93828a1c1e76533f0be61caa2b8a0f40 | 2 | https://smutba.se/project/d6dbdd92-f39e-4ddf-a0bc-ee48971a32f8/ (CatDreamer) | Not stated in listing records on hand — verify on the SmutBase project page before shipping |

D0: PASS at file level: single complete body mesh with genital shape keys (vag open / anus open); outfit (dress/shirt/pants/boots) and hair as separate objects; Rigify rig 712 bones; full expression/viseme key set.

### Midna — landed 2026-12-08 (browser download batch)

| Slug | Original file | Size (bytes) | SHA-256 | Pieces | Source | Licence |
|---|---|---|---|---|---|---|
| midna | Midna2.3.rar | 184499624 | e0dd0e8994c3aade1016b3662bb03ec3398a00b3107b0d13e5ed3b737c9de4da | 9 | https://smutba.se/project/e4bff253-4a43-43b9-9f4b-67da186bec1c/ (Uncle_Lu91) | Not stated in listing records on hand — verify on the SmutBase project page before shipping |

D0: PASS at file level (imp form): complete body with GenitalsAdjust/VagOpeness keys + genital control widgets; Shirt/Panties/TubeTop separate objects; 1,208-bone rig with baked float-idle actions. Twili true form not in this package.

### Laura Matsuda — landed 2026-12-08 (browser download batch)

| Slug | Original file | Size (bytes) | SHA-256 | Pieces | Source | Licence |
|---|---|---|---|---|---|---|
| laura | SFV_LAURA_BIKINI1.blend | 209575878 | c5aaaa7d5482f7eaa925dc986bbbb1c1c73ba84de28a28021d3a2664f3de307b | 10 | https://smutba.se/project/c8eba649-c940-449a-838a-15d41cebbb67/ (Darber) | Not stated in listing records on hand — verify on the SmutBase project page before shipping |

D0: PASS at file level: complete body with Vagina Shape/Open + AnusOpen keys and ~40 named body-type morphs (Bodybuilder, Fitness, Voluptuous, Petite, Mommy, Pear, Heavy, Chubby...); Original/Alternative/Beach-Bikini/Sport outfits all separate objects; Rig_2.0 949 bones.

### Marisa — landed 2026-12-08 (browser download batch)

| Slug | Original file | Size (bytes) | SHA-256 | Pieces | Source | Licence |
|---|---|---|---|---|---|---|
| marisa | SF6_Marisa_v1.0.blend | 79381953 | e1d1193a50d88d9398146e30f45bdd07b36dc78c2731b2be8452f4fdac22f532 | 4 | https://smutba.se/project/34a90aa7-5f2b-403f-84a7-760d547df4e7/ (Vana3d) | Not stated in listing records on hand — verify on the SmutBase project page before shipping |

D0: PASS at file level: 0.Body.Female complete with VaginaOpen/AnusOpen keys; Costume 1 and Costume 2 fully separate objects; Rig.Body 877 bones. Texture gap: esf017_* maps referenced by the blend are absent from the downloaded texture rar. — **CORRECTED 2026-12-08: there is no texture gap. All 26 esf017_* maps the blend references are in the rar and resolve on disk (verified by headless datablock dump + archive listing); the gap claim was a misread of the archive listing. See the Marisa entry in D0_CHECKS.md.**

### Marisa (textures) — landed 2026-12-08 (browser download batch)

| Slug | Original file | Size (bytes) | SHA-256 | Pieces | Source | Licence |
|---|---|---|---|---|---|---|
| marisa-textures | textures_pE7zcYu.rar | 235617820 | d2cd3877882d082b9fa233e5693a8cd4e5d8d12eaf0df09c9d2ba9e3e739aea6 | 12 | https://smutba.se/project/34a90aa7-5f2b-403f-84a7-760d547df4e7/ (Vana3d) | Not stated in listing records on hand — verify on the SmutBase project page before shipping |

D0: Companion texture rar for Marisa: 33 files, UDIM PNG tiles (Marisa_1 + FUTA body diffuse/glossiness/normal, 1.3 GB uncompressed). Does NOT contain the esf017_* TGA set the blend references — see marisa D0 entry. — **CORRECTED 2026-12-08: the rar DOES contain the esf017_* TGA set — all 26 maps, alongside the UDIM tiles and the cayley HDR (33 files total). The sentence above was wrong; see the correction in D0_CHECKS.md.**

### Menat — landed 2026-12-08 (browser download batch)

| Slug | Original file | Size (bytes) | SHA-256 | Pieces | Source | Licence |
|---|---|---|---|---|---|---|
| menat | menatsf5.rar | 389152495 | 906d770bab2dae5aad2fab0b82012a33978945facf8397d8a2940d017760f2f4 | 19 | https://smutba.se/project/a92deda0-e54d-445c-9241-60f195e47b44/ (hobossy) | CC BY-NC-ND 4.0 — ND FLAG: cannot ship in game without maker permission (same status as the Rokus) |

D0: PASS at file level: G8F body with Genitalia slots + full PBM genital morph set (~200 FACS/JCM keys); suit/belt/collar/crowns/glove/legging all separate objects; CP_Menat rig 719 bones. SHIP-BLOCKED on ND licence.

### Katarin — landed 2026-12-08 (browser download batch)

| Slug | Original file | Size (bytes) | SHA-256 | Pieces | Source | Licence |
|---|---|---|---|---|---|---|
| katarin | Katarin-Full.zip | 347542427 | c85380ccbd90db284a28650e898f47510cde130c4ed975ce9bd671bac0baf4f6 | 17 | https://smutba.se/project/b454e4e6-07df-41f9-bc26-4a6b9afa3232/ (Keoming (listing: Eteeming)) | Not stated in listing records on hand — verify on the SmutBase project page before shipping |

D0: PASS at file level: G8F body (in-file name Morrigan) with new_gens_V8 Genitalia slots + full genital morph set, full face FACS/visemes; Ice Outfit and Sexy Outfit fully separate objects; Katarin-Arm rig 308 bones.

### Yennefer — landed 2026-12-08 (browser download batch)

| Slug | Original file | Size (bytes) | SHA-256 | Pieces | Source | Licence |
|---|---|---|---|---|---|---|
| yennefer | yennefer_v5_EPLJYDq.zip | 564789189 | 5bc755b9ea49e1c228eae543661a2e7ecc104c2c1a75e5af9e73dc478fa960e4 | 27 | https://smutba.se/project/2874beed-2951-4cbf-af18-4c4c2e299191/ (coderestricted) | CC0 |

D0: PASS at file level: body mesh carries the complete genital morph system in-body (383 shape keys) + FBM body-type dials (Bodybuilder/Fitness/Heavy/Pear/Thin/Voluptuous/Emaciated/Height); 15 outfit sets as separate objects; MHX rig 528 bones; CC0.

### Yennefer (textures) — landed 2026-12-08 (browser download batch)

| Slug | Original file | Size (bytes) | SHA-256 | Pieces | Source | Licence |
|---|---|---|---|---|---|---|
| yennefer-textures | textures_1R4yQEv.zip | 735609787 | 4d61f515af68178f04e763df62b881dfc9288d66037e8eb3702ab1d0f2bffa5e | 36 | https://smutba.se/project/2874beed-2951-4cbf-af18-4c4c2e299191/ (coderestricted) | CC0 |

D0: Companion texture zip for Yennefer v5: 355 files, 847 MB uncompressed (outfit/body texture sets for the 15 clothing sets).

### Gerudo pack (Savera/Tamira) — landed 2026-12-08 (browser download batch)

| Slug | Original file | Size (bytes) | SHA-256 | Pieces | Source | Licence |
|---|---|---|---|---|---|---|
| gerudo-pack | Gerudo_pack_JTFrLZu.blend | 29149191 | 262de9b96eb2c192d57d90db1d3eb637b4ec0d29487e8765347c1abe7521b2b7 | 2 | https://open3dlab.com/project/3044ff80-c967-4bbc-b64f-6864eba79843/ (deadvnytri) | CC0 |

D0: CONDITIONAL: 5 complete girls, clothing fully separate objects, each with own armature + full rig (688-733 bones); bodies have NO genital geometry/morphs (smooth) — bare yes, nude-detailed no; gens component build needed. File names none of them — Savera/Tamira map to gerudo 1/gerudo 2 by adoption record only.

### Master Raven — landed 2026-12-08 (browser download batch)

| Slug | Original file | Size (bytes) | SHA-256 | Pieces | Source | Licence |
|---|---|---|---|---|---|---|
| master-raven | Tekken_7_Master_Raven_Blender_Model_Ported_by_AD-8_Renders.zip | 215203943 | 266f8f9ea34155d76db62e78cac784c97c274f4d9989c07c670dd2794a58cfc2 | 11 | https://open3dlab.com/project/267c45d4-2125-40fc-b3f2-90f2251f859d/ (AD-8 Renders) | CC BY-NC-ND 4.0 — ND FLAG: cannot ship in game without maker permission (same status as the Rokus) |

D0: PARTIAL: T7 retail port — Main/Suit/Futuristic/Bikini outfits fully separate objects, ARP rig 595 bones + game armature 260; NO nude body mesh or genital geometry (retail game model) — gens component build needed. SHIP-BLOCKED on ND licence.

### Caldreth — landed 2026-12-08 (browser download batch)

| Slug | Original file | Size (bytes) | SHA-256 | Pieces | Source | Licence |
|---|---|---|---|---|---|---|
| caldreth | Caldreth_DazV4_v1-0-0.7z | 66845918 | 00e6ed926b1c00db9b107752a9623ea70f531df25f99da32142c55bee794a8eb | 4 | https://sfmlab.com/project/37f82c83-f19e-4829-b697-e495cdc41c8c/ (LordAardvark) | CC0 |

D0: PASS on package-level evidence (SFM format): nude reference mesh ref_caldreth_nude_dazv4.smd is the base; genitals modeled with interior/exterior texture sets + flex controllers (anus_open, legs_*_genitals); outfit material-separated; 230-bone ValveBiped rig incl. breast jiggle; 2 skin variants. Needs SFM-to-Blender conversion for league use.

### Lilith (Vana3D) — landed 2026-12-08 (browser download batch)

| Slug | Original file | Size (bytes) | SHA-256 | Pieces | Source | Licence |
|---|---|---|---|---|---|---|
| lilith | Lilith_V2.0.blend | 107796896 | b72a60d8361b77078acb5b8397aa139a06b599a0a55ee195e7c46f0155098318 | 6 | https://smutba.se/project/b7d254c8-4704-4a3d-a103-4287a9ad4c63/ (Vana3D) | CC BY 4.0 |

D0: CONDITIONAL: outfit (corset/gown/loincloth/top/sleeves/shoulderpads/veils) + wings/tail/spine fully separate objects over complete Lilith_Body_Fem; Lilith_RIG 697 bones; Fem body has NO genital slot/keys/geometry (smooth) — bare yes, nude-detailed no; gens component build needed. She is the Vana3D alternative, not the registry's broken-URL pinned Lilith.

### Lilith (textures) — landed 2026-12-08 (browser download batch)

| Slug | Original file | Size (bytes) | SHA-256 | Pieces | Source | Licence |
|---|---|---|---|---|---|---|
| lilith-textures | textures_v2.0_q1ffTxj.zip | 794349333 | 5336024a8d4ca46097c9ac56d0cd8df5904d64c769d0ba65e8fd52bf78e3d1e9 | 38 | https://smutba.se/project/b7d254c8-4704-4a3d-a103-4287a9ad4c63/ (Vana3D) | CC BY 4.0 |

D0: Companion texture zip for Lilith v2.0: 57 files, 815 MB uncompressed UDIM PNG tiles (body/head/outfit maps).

### Master Raven (Shinteo G8F version) — landed 2026-12-08 (DeviantArt download, alt-version hunt)

| Slug | Original file | Size (bytes) | SHA-256 | Pieces | Source | Licence |
|---|---|---|---|---|---|---|
| master-raven-shinteo | Master_Raven.zip | 20358288 | 041871e6b6a690fed148ccfc10222874ed6b5d53b79f65a4f4028cad3fccfe84 | 1 | https://www.deviantart.com/shinteo/art/Master-Raven-for-G8F-and-G8-1F-935979031 (Shinteo) | Maker's free-download terms ("All models are free to download") — no ND clause; DAZ G8F base content carries the open §4 Interactive Licence question |

D0: DAZ character pack (115 files): presets load Genesis 8 Female / 8.1 Female base + Shinteo Body/Head Morph DSFs; T7 outfit as separate wardrobe DUFs (Suit/Cape/Glove/Mask/Scabbard/Sword) + hair/katana. Bare base YES (G8F base is a complete nude figure), rig = G8F skeleton via DAZ→Blender port. Anatomy stated plainly: NO genital morphs included in the pack and none referenced anywhere in it — anatomy leg rests on the separate DAZ G8F gens add-on, not this file. Replaces the ND-blocked AD-8 retail port (binaries-pieces/master-raven) as the league version.

### Urbosa (Shinteo G8F version) — landed 2026-12-08 (DeviantArt download, alt-version hunt)

| Slug | Original file | Size (bytes) | SHA-256 | Pieces | Source | Licence |
|---|---|---|---|---|---|---|
| urbosa-shinteo | Urbosa.zip | 12831180 | c5b0d278bc71886d6cc798ffe2e1c1d73b6f5aa97c5f6ce4b467e159b278d335 | 1 | https://www.deviantart.com/shinteo/art/Urbosa-for-G8F-and-G8-1F-891663970 (Shinteo) | Maker's free-download terms ("All models are free to download") — no ND clause; DAZ G8F base content carries the open §4 Interactive Licence question |

D0: DAZ character pack (133 files): presets load Genesis 8 Female / 8.1 Female base + Shinteo Body/Head Morph DSFs; BOTW outfit as 11 separate clothing DUFs (Top/Skirt/Panty/Shoes/Shoulder Pads/Bracelet/Earring/Headband/Necklace/Rings/Sheath) + hair + 4 weapons. Bare base YES (G8F base is a complete nude figure), rig = G8F skeleton via DAZ→Blender port. Anatomy stated plainly: NO genital morphs included in the pack and none referenced anywhere in it — anatomy leg rests on the separate DAZ G8F gens add-on, not this file. Supersedes the smooth-bodied CC0 Gerudo pack as the Gerudo champion; the registry's Sketchfab Urbosa is the retail BOTW mesh (no nude body) and stays unfetched for league purposes.

### Eirie Kimotahla — landed 2026-12-08 (RenderHub purchase, Order 430601)

| Slug | Original file | Size (bytes) | SHA-256 | Pieces | Source | Licence |
|---|---|---|---|---|---|---|
| eirie | eirie_kimotahla_for_genesis_8_female.zip | 51443640 | c1252a250be3a5fc39f7de108f7e050ef04480a15cb9738e1ecf65a863ea007c | 3 | RenderHub Order 430601 (GrimmSpring), purchased 2026-12-08 via Shop Pay, $6.00 — sole paid purchase sanctioned | RenderHub Extended Use; DAZ G8F base content carries the open §4 Interactive Licence question |

D0: BLOCKED on Genesis 8 Starter Essentials (Genesis8Female.dsf not on this machine; download lane bca63bd0 still running). DAZ character pack (33 files): own Head + Body morph .dsf (recipe = both @1.0 + 3 stock lash dials, no third-party/DAZ base dials), character + skin + 3 pose .duf, 4x4096^2 skin maps + eye/mouth maps. Bare base YES (G8F base is a complete nude figure), rig = G8F skeleton via DAZ→Blender port. Anatomy stated plainly: NO genital morphs included in the pack and none referenced anywhere in it — anatomy leg rests on the separate DAZ G8F gens add-on, not this file. Cellulite is diffuse-painted (soft thigh mottling); bump is DAZ stock base bump, no normal map, no SSS. Skin.duf binds no textures (anomaly — full skin lives in the main character .duf). Teardown: docs/EIRIE_TEARDOWN.md. D0 owed when the base lands: Diffeomorphic import → morphs @1.0 → Principled rewire → GLB → shoot_d0.gd.
