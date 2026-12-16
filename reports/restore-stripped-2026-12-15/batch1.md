# Restore stripped physics-playground characters — Batch 1 (2026-12-15)

Method: originals recovered from the user's own repos / free source page, parsed with
Blender 5.3.1 headless (`--disable-autoexec`, no downloaded code run), landed into
mhvnsnt/XXXSL main as base64 chunk parts (<20 MB each) + manifest.json with sha256,
via GitHub git-data API. GLB re-export was attempted (Build-A-Bod) and did not finish
under shared-CPU load; glTF also drops drivers/corrective-key wiring, so the original
blend/archive is landed as the lossless restored source for Adri/Kiriko/Daldri/Build-A-Bod.
Qhala was landed as a morph GLB by a parallel lane (see below) and not duplicated.

Reassemble any file: `cat <name>.part*.b64 | base64 -d > <name>` then check sha256 vs manifest.json.

| Character | Served GLB keys | Restored source | Keys in restored source | Hair / attire / anims | XXXSL commit |
|---|---:|---|---:|---|---|
| Adri | 0 | `adri_bare.blend` 355,690,613 B sha256 b84e56904317… from mhvnsnt/physics-playground-pwa release `adri-source-20261126` (bare variant of Adrii_v5.2.blend) | 1,458 named (Adri Mesh 556, Pastie 556, Dress 150, Bottom 70, Eyelashes 66, Necklace 60; inventory original 1,464 blocks) | Hair 1 + Hair 2 rigs (89/57 bones); Dress/Bottom/Bra/Top/Pantie/Pastie/Necklace present (hidden in bare variant); 0 actions in blend (AdriIdle/AdriWalk/AUTHORED_idle_60 live in served GLB) | d1fec04a2a230927bb99f56edc26374a0e9b3569 |
| Kiriko/Kimiko | 0 | `kiriko_bare.blend` 28,457,777 B + `kiriko-bare-textures.zip` 176,346,449 B from mhvnsnt/clouddog-storage release `ppw-work-bare-base-work-20261115` (bare variant of Kiriko Blacked.blend, SultryRenders, licence unrecorded) | 707 blocks / 703 named (Kiriko Mesh 415, PS Panty 268, lashes 12, brows 12) — Blender census | Kiriko Hair Mesh, Mask, PS Panty Mesh present; rigs Genesis 246 + Rigify 624; 68 images (textures in zip); 0 actions | 60a128c5234e518252e39e752242c7e892867681 |
| Build-A-Bod Female | 0 | `BuildABod_Female_1_3.7z` 4,386,706 B from Blender Artists thread 1146338 attachment (CC BY 4.0, Neroticus); extracted blend 108,989,536 B matches repo record exactly | 277 blocks / 276 named on G3F — Blender census | No hair/attire/materials by design; armature 174; 0 actions | 634e2217124c2976b31ee472ee01949a3a81d2d8 |
| Qhala complete | 71 unique | `Qhala_restored.glb` 41,709,568 B from Qhala_Upgrade_Version_1.1.blend (physics-playground-pwa release model-intake-20261108, SmutBase AnnoAD CC BY-NC-SA 4.0) — landed by parallel lane, verified here | Source blend census: 136 blocks / 130 named; restored GLB 128 morph entries / 86 unique, both rigs (1463+774), 8 meshes incl. brows/lashes/tiny-eye missing from Qhala_complete | No hair/attire (cobra hood/body texture); 0 actions in source | f50bd98ba42fda9f64f4fae63149707b30611bd3 |
| Daldri | 28 unique, 0 anims | `daldri_likeness.blend` 116,872,909 B from mhvnsnt/clouddog-storage release `ppw-work-likeness-pilot1-20261115`, derived from Daldri_Final_2.02 (SmutBase project 4c4e873f-ffe1-4322-bd23-b671b06ac848, CC BY-NC-ND 4.0). The untouched original blend was not found in any mhvnsnt repo release searched (physics-playground-pwa, western-heart, clouddog-storage, drive/box/wizard-gang-storage asset scan); SmutBase page is bot-walled to curl. This is the best recovered full-key file. | 107 blocks / 84 named (original recorded 106 keys) — Blender census | Hair Back/Front meshes, Apron/Bra/Shirt/Skirt/Stockings/Shoes/Leather gloves; rig 1046 + metarig 174; 2 actions (Daldri RigAction authored + Plane.004Action) vs 0 in served GLB | 013b82bed70ab2274c9684e4951f25c50979ca34 |

Paths: `binaries-pieces/<slug>-restored/` (adri, kiriko, build-a-bod-female, qhala, daldri).
Verified: manifest.json read back from origin/main for all five; main head at verification
d1fec04a2a230927bb99f56edc26374a0e9b3569. Local intermediates deleted after landing.

Searches done: physics-playground-pwa releases (model-intake-20261108, adri-source-20261126),
western-heart releases, clouddog/drive/box/wizard-gang storage release asset scans for
adri/kiriko/daldri/buildabod/qhala, Blender Artists Build-A-Bod thread, SmutBase Qhala/Daldri
project pages, web search for Adrii_v5.2 / Kiriko Blacked / Daldri (no free public original
found for Adri/Kiriko; licence unrecorded, not assumed paid).
