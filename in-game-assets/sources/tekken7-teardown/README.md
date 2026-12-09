# Tekken 7 teardown — per-character clothing + body meshes

Source: `mhvnsnt/western-heart` (public), `teardown/tekken7/`.
Landed Dec 8, 2026 on Jay's direct order (Dec 8 ~18:57 CST, repeated 3x):
go get the Tekken and WWE 2K parts from his other repos and anywhere with
access — "not in this repo" is not an excuse.

## What is here

72 GLBs, 40,466,252 bytes, all SHA-verified on landing. Raw `SK_CH_*`
skeletal-mesh exports (umodel from the game paks), one file per body part.

9 characters:

- Female (5): asuka-kazama, josie-rizal, julia-chang, lili-rochefort,
  ling-xiaoyu
- Male (4): eddy-gordo, king, negan, steve-fox

Slots per character (where the source has them): upper (tops/outfits),
lower (bottoms), hair, face, head, extra.

## How this differs from `../tekken7/`

`../tekken7/` holds the 34 converted customization parts from
CATALOG.json (assembled item GLBs + textures + spring-bone physics).
This folder holds the RAW teardown meshes the parts came from —
per-character, per-slot, including the upper/lower clothing pieces the
catalog does not cover. Same source game, different packaging.

## Reference docs (landed here, from the same source tree)

- TEKKEN7-ROSTER-COVERAGE.md, TEKKEN7-ROSTER-MAPPING.md — which
  characters are covered and how their parts map.
- tekken-model-catalog.md, tekken-missing4-catalog.md — model catalog
  and the 4 missing characters.

## What is NOT here

- WWE 2K parts — separate fetch, same order (Bannon superstar GLBs,
  2K19 packs, 2K26 .cak extraction via AuroraForge).
