# Batch C physics-playground inventory — summary (2026-12-15)

Scope: 16 physics-playground-pwa Tier 4 characters (Astra → Juniper Actias) + western-heart
Pantera, Mariposa, Silvertongue (+ Silvertongue parts GLB) = 19 characters, 20 GLBs.
Quaternius/KayKit excluded. Every GLB was downloaded fresh from the user's repos
(GitHub API raw, gh-authenticated), glTF JSON chunk parsed (morphs, animations, meshes/parts,
attire, hair, bones/skins, textures, materials, physics extensions/bones, layers/visibility),
then the GLB was deleted locally. Per-character sheets: `sheets/<slug>.md`; machine data:
`inventory.json`; scripts: `inventory.py`, `make_sheets.py`; provenance docs fetched: `docs/`.
Mariposa download truncated at 24,293,376/25,177,360 B (curl rc23, process killed) — its glTF
JSON chunk was complete and parsed; byte count/sha256 taken from the earlier shoot-manifest.

Morph count note: repo notes' totals (Astra 1,449, Vielra 1,965, Mae 969, Hara 4,403, Juniper 400…)
are primitive-summed targets. Table below uses **unique named shape keys**, the usable count.

| Character | Bytes | Meshes | Morphs (unique) | Anims | Skins / max joints | Mats / Imgs | Base-default? / statue |
|---|---|---|---|---|---|---|---|
| Astra | 7,319,652 | 21 | 242 | 4 short (0.08–1s) | 1 / 1,099 | 4 / **0** | Unproven — untextured, opaque CS_Rift parts |
| Rahkasa | 3,371,816 | 2 | 98 | 0 | 2 / 975 | 4 / 6 | Bare body base only, no attire/hair meshes |
| Conduit | 6,180,488 | 10 | **0** | 0 | 3 / 663 | 25 / 44 | Likely (G8 body + suit/kit/hair), keys missing |
| Melanie Hazelton | 19,897,096 | 41 | **0** | 1 (4.25s) | 33 / 436 | 68 / 64 | Likely (coat/pants/tee/hair separate), keys missing |
| Kasumi | 19,534,936 | 68 | **0** | 0 | 64 / 875 | 84 / 110 | Candidate — all wardrobe layers on at once, keys missing |
| Chun-li Summer | 9,007,236 | 13 | **0** | 2 (idle/walk) | 12 / 670 | 56 / 26 | Likely (G8 + suit/hair), keys missing; Summer only |
| Vielra | 20,993,740 | 8 | 219 | 0 | 8 / 920 | 13 / 26 | Unproven — duplicate bodies, opaque attire names |
| Mae Okyra | 6,563,484 | 26 | 341 | 0 | 2 / 1,506 | 9 / 8 | Likely (base+inner+face, suit/undie/hair separate) |
| Da'ree | 14,465,956 | 53 | 23 | 1 static (0s) | 1 / 1,400 | 33 / 28 | Unproven — opaque part names |
| Reptilian/Alien woman | 3,125,400 | 3 | **0** | 0 | 1 / 706 | 2 / 2 | **No** as served — fused, no attire/hair separation |
| Grussy | 3,505,608 | 27 | 2 | 1 static | 21 / 536 | 8 / 9 | Unproven — opaque mesh.* parts |
| Desert Gobbo | 4,458,544 | 21 | 2 | 2 (pose + camera) | 20 / 1,061 | 3 / 8 | Unproven — opaque parts, set planes retained |
| Lizzy | 3,806,016 | 12 | 47 | 0 | 12 / 686 | 14 / 18 | Likely (jacket/skirt/shirt separate) |
| Hara | 21,631,352 | 7 | 321 | 0 | 6 / 402 | 20 / 24 | Likely (G8 + top/sockings/hair/mask); backdrop plane in file |
| Matara Kan | 18,754,540 | 20 | 21 | 0 | 18 / 1,131 | 36 / 38 | Likely (G8 parts + jacket/jeans/shirt) |
| Juniper Actias | 23,667,392 | 40 | 43 | 0 | 38 / 1,476 | 60 / 49 | Candidate — outfit layers all present at once |
| Pantera (western) | 7,625,912 | 18 | 0 | 4 (Idle/Run/Walk/TPose) | 1 / 49 | 18 / 54 | **Excluded from XXXSL** (task statue/Tripo flag) |
| Mariposa (western) | 25,177,360 | 1 | 0 | 0 | 1 / 49 | 1 / 3 | **Excluded — Tripo statue** (1 fused mesh, k-NN weight transfer per MODEL-STATUS.md) |
| Silvertongue (western) | 14,971,672 | 30 | 0 | 0 | **0 skins** | 30 / 52 | **Excluded — static statue** (30 unskinned meshes, Tekken-derived parts) |
| Silvertongue parts | 2,600,776 | 7 | 0 | 0 | 0 | 7 / 9 | Parts only (drill hair/tiara/corsage), no body |

## Physics
No GLB in this batch carries a physics/spring-bone/cloth extension (no VRMC_springBone,
KHR_physics, etc.). Physics-candidate bones (hair/skirt/cloth/jiggle/tail/wing names) exist in
most rigs (e.g. Da'ree 445, Juniper 264, Matara 222, Mae 218, Rahkasa 154, Desert Gobbo 143;
Hara/Pantera/Mariposa/Silvertongue 0) — physics must be wired at runtime/profile, not shipped.
Extensions are otherwise meshopt/quantization/WebP + material extensions (clearcoat, specular,
ior, transmission, sheen, anisotropy). Reptilian/Pantera/Silvertongue are uncompressed Blender/pygltflib exports.

## Missing keys / attires / textures
- **0 morphs in served GLB:** Conduit, Melanie, Kasumi, Chun-li Summer, Reptilian (+ all 3 western).
  Repo notes confirm Conduit + Chun-li: "source shape keys not baked; finished 100% version still owed."
  Melanie/Kasumi lossless rebuilds still parse at 0 morphs. Reptilian source had 0 morphs/no clip.
- **Textures missing:** Astra 0 images (untextured served build; original 29,632,116 B phone file).
  Reptilian only 2/7 source textures survived export (repo note). Rahkasa 6 images/4 mats, thin.
- **Attire/layers:** Kasumi + Juniper ship every wardrobe layer visible at once (no hidden-node
  flags anywhere in batch — KHR_node_visibility absent). Rahkasa/Reptilian ship no attire meshes.
  Da'ree dress/speedo/choker pose actions not exported; Juniper's 9 source actions are single-frame poses.
- **Animations:** only Astra (4 short), Melanie (1), Chun-li (2), Da'ree/Grussy/Desert Gobbo (static/pose)
  and Pantera (4 game clips) have any; 12 of 19 characters have no usable clip in the served GLB.
- **Leaked set/widget meshes:** Mae 3 Rigify cs_ widgets, Hara backdrop Plane, Desert Gobbo set planes.

## Re-downloaded / originals / paid-only
- Re-downloaded this run: all 20 served GLBs (parsed, then deleted locally; hashes in sheets).
- Free originals already held in-repo, NOT re-downloaded: physics-playground-pwa release
  `model-intake-20261108` holds the batch-3 source .blends — Vielra (+.zip), MaeOkyra, Daree,
  ReptilianAlienWoman, Grussy, DesertGobbo, Lizzy, Hara, MataraKan, JuniperActias.
- Free originals NOT located in that release (next fetch owed, no paid route taken):
  Astra/Rahkasa phone GLBs, Conduit/Melanie/Kasumi/Chun-li intake sources (repo notes say
  "intake source unchanged" but name no release/path; bios point at old local paths
  hold-none-work/phone-glbs, favorites-lane1). These are the files needed to recover the
  missing morph keys (Conduit/Chun-li/Melanie/Kasumi) and Astra textures.
- Paid-only: **none found.** Licenses per models.json are CC0/CC BY/CC BY-NC(-ND/-SA) SmutBase
  (Conduit/Chun-li lacoux3d CC BY; Vielra/Lizzy CC0; Mae/Da'ree/Hara/Matara/Juniper/Grussy/
  Desert Gobbo/Reptilian CC via SmutBase; Melanie CC BY-NC-ND; Kasumi CC BY-NC);
  Astra + Rahkasa license not recorded in repo — do not assume. Western three are
  proprietary/Tekken-derived + Tripo (Mariposa), excluded from XXXSL per task.
- Western provenance gaps: Mariposa manifest's roster/mariposa/attires/butterfly-default/ path
  404s on main; Silvertongue body is at roster/silvertongue/attires/spy-debut/ (found + parsed),
  contrary to the earlier "parts only" report.

## Counts
19 characters / 20 GLBs parsed, 0 parse failures. Morphs present: 11/19. Usable anim clip: 4/19
(Astra short, Melanie, Chun-li, Pantera-excluded). Likely base-default: 8 (Conduit, Melanie,
Chun-li, Mae, Lizzy, Hara, Matara + Kasumi/Juniper as layer-fix candidates = 10 candidates).
Unproven: Astra, Vielra, Da'ree, Grussy, Desert Gobbo. Not base-default/excluded: Rahkasa
(bare base, attire owed), Reptilian, Pantera, Mariposa, Silvertongue.
