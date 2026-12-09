# Tekken 7 parts — landed in XXXSL

Source: `mhvnsnt/western-heart` (public), `customization/parts/tekken7/`.
Landed Dec 8, 2026 on Jay's direct order (Dec 8 ~18:57 CST, repeated 3x):
go get the Tekken and WWE 2K parts from his other repos and anywhere with
access — "not in this repo" is not an excuse. Anything he mentions, go get it.

## What is here

34 catalogued parts from `CATALOG.json` (same file, landed here):

- 31 HAIR — one per Tekken 7 character (Asuka, Xiaoyu, Lili, Nina, Jin,
  Heihachi, Lars, Lee, Paul, Law, Steve, Hwoarang, Miguel, Leo, Julia
  Chang, and more — see CATALOG.json for the full list).
- 2 FACE_HAIR — arb-fah-1p, hei-fah-1p.
- 1 FULL_HEAD — skull-mask (generic).

Files: 63 GLBs + 33 texture maps (WebP) = 96 files, 30,684,706 bytes.
Each item keeps its source layout: `<slot>/<item-slug>/<item-slug>.glb`,
plus its raw `SK_CH_*` component GLBs and a `textures/` folder where the
source held maps. Some items have a noted texture gap in the catalog
(the GRE teardown held no diffuse map for that item) — logged in
CATALOG.json per item, not filled in here.

## How they were made (from the catalog)

Umodel PSK + TGA export from the game paks, then Blender PSK import to
GLB, textures bound. Conversion tool and source format are recorded per
item in CATALOG.json. Nothing here was built procedurally or recolored —
these are the converted game parts as they exist in western-heart.

## Hair physics

Each hair item carries spring-bone metadata in CATALOG.json (bone chains,
stiffness, drag, gravity). The driver is `hair-spring.js` (landed here,
from `western-heart/game/js/hair-spring.js`) — gravity + wind + inertia.

## Path note

In western-heart these live at `customization/parts/tekken7/<slot>/...`.
Here they live at `in-game-assets/sources/tekken7/<slot>/...` — same
relative layout below the root, so CATALOG.json's `file` fields map by
swapping the root prefix.

## What is NOT here yet

- The per-character clothing meshes in western-heart `teardown/tekken7/`
  (upper / lower / full-body SK_CH_* GLBs) — separate fetch, same order.
- WWE 2K parts — separate fetch, same order (Bannon superstar GLBs,
  2K19 packs, 2K26 .cak extraction via AuroraForge).
