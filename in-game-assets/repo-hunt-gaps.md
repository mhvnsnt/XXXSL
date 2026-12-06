# XXXSL gap parts — repo hunt under the 2K26 / WWE 2k / Tekken 6 / 7 labels (this pass)

Date: Dec 6, 2026.
Task: hunt Marquis's own repos FIRST for the XXXSL "gap" parts before anything is hand-built.
Marquis correction, Dec 6, 2026: a file labeled "Tekken 7" or "WWE 2k26" is NOT automatically a
commercial rip — if it is fan-made / Marquis-made and labeled that way to show what game it goes
to, it COUNTS as usable and reskinnable. Only the actual commercial game files themselves are NOT
usable. Every verdict below is file-by-file, with the evidence quoted.

Method: GitHub connector (read-only, no clones — WWE-2k-repo is ~119 GB, Bannon is large).
Repo census re-run this pass: **176 repos under `mhvnsnt`** (was 175 in the first hunt).
Code search across `user:mhvnsnt` for: sleeve, sock, tape, wrist, decal, pad, shoulder, helmet,
visor, facemask, jersey, uniform, clothing, accessory, belt, harness, garter, strap, lingerie,
boot, cleat, glove, bra, bikini, thong, pasty, mouthguard, chin strap, spiked, 2k26, Tekken 6,
Tekken 7 — plus repo-scoped searches in western-heart, Bannon, XXXSL, cape-jones,
wwe-wrestler-models, Wrestli6game-3, Brutal-Fist, 3d-toolkit-archive, TRIPPEDD-Production-studios-.
Directory listings + file reads for every leaf dir the first hunt left unverified
(WMXIX leaf dirs, No Mercy `glb/`, Tekken 6/7 dirs, decal-library, superhero, Bannon
per-fighter dirs, XXXSL physics donors, Megami/KayKit dirs).

Relation to the parallel pass: `~/workspace/xxxsl/repo-hunt-gap-parts-2026-12-06.md` (a parallel
worker, same day) found the Megami and KayKit sets. I re-verified its key finds directly in this
pass (every Megami GLB size, KayKit README + LICENSE-CC0 + all 14 GLBs, WMXIX catalog numbers,
No Mercy tattoo dir) and I agree with them — they are carried into the verdict table below as
VERIFIED, not taken on trust. My own new findings in this pass: the decal-library system
(Pantera + Baek), Bannon per-fighter attire GLBs enumerated (michiko / kiko_tanaka / pantera /
theory), BikerChic/Janet physics donors corrected to placeholder-only, WMXIX CATALOG.json parsed
in full (2,690 parts), and the code-search sweep across all 176 repos.

Nothing written to GitHub. No files downloaded except small text/JSON reads through the connector.

## Headline — the correction holds up in part, and fails in part

**Real usable labeled files DO exist — but none of them are labeled Tekken or 2K26.**
The parts the first hunt missed are in two dirs it listed but never opened:
- **Megami-default** (owner-held SmutBase commission, Parvati source — NOT a commercial game
  rip): garter belt, pantie, stockings, choker, gauntlets, hair. Closes socks, garters, and
  part of lingerie / jewelry / arm pieces without hand-building.
- **KayKit Adventurers** (CC0-1.0, separated by Blender mesh extraction from the KayKit
  character pack): knight helmet, 4 tops, 4 bottoms, cape, round + spike shields. A real
  helmet file and real top/bottom files — fantasy low-poly style, rework needed for league use.

**But every file actually labeled "2k26" / "WWE 2k" / "Tekken 6" / "Tekken 7" checked file by
file is exactly what the first hunt said:** Bannon `assets/models/2k26/` is converted commercial
2K26 CAK meshes (README says so: "119 GLBs … converted from 157 `.mcd` files pulled from 6
extracted 2K26 CAKs"); Tekken 7 `SK_CH_*` GLBs are commercial Bandai Namco skeletal meshes;
Tekken 6 is item NAMES only (9,440 names, meshes walled behind an undecodable custom DEFLATE —
no meshes exist); Tekken 5 GLBs live in a Release, extracted from `TK5DATA1.BIN` (commercial
disc); Def Jam has zero geometry (1,201 "glb" catalog entries, all `geometry_pending: true`).
**No fan-made "2k26"-labeled or "Tekken"-labeled clothing piece was found anywhere.**

## Headline counts (35 gap parts in the verdict table, §1)

- **15 of 35 gap parts now have some usable file in Marquis's repos** — 6 as the part itself
  (knee-high socks, garter belt, belt, gloves, choker/jewelry, masks), 9 as a partial or
  substitute (wrist tape→wrist wraps, helmet→medieval knight helmet, jersey/tops→KayKit
  fantasy tops, shorts→KayKit bottoms, boots→wrestling boots not cleats, lingerie/bikini
  bottom→Megami pantie, eye black→face-paint texture, tattoos→tiny No Mercy PNGs).
  Separately, the decal *mechanism* is proven usable (Pantera library) but no league decal
  content exists yet, so decals still count among the 20 with nothing.
- **20 of 35 still have genuinely nothing usable in any repo:** arm sleeves, numbers/name
  decals, team badge decals (as repo content), shoulder pads plain + spiked, visor, football
  facemask, chin strap, mouthguard, football-cut jersey master, harness, leg straps, arm
  straps, bra / bikini top, thong, pasties / c-string, cleats, elbow pads, knee pads,
  uniform / casual separates.
- **Newly closed by this hunt vs the first hunt's §2:** 9 parts (socks, garter belt, choker,
  helmet-partial, tops-partial, bottoms-partial, lingerie-partial, decal system, tattoos-partial).

## 1. Per-part verdict table

USABLE = a real file of that part, owner-made / CC0 / commissioned, reskinnable (needs fit /
retexture only). PARTIAL = a real file that substitutes or covers only part of the part.
COMMERCIAL-RIP = geometry exists but is the commercial game's file — NOT usable.
NAME-ONLY = catalog row / name only, no geometry. NOT FOUND = nothing in any repo.

| # | Gap part | Verdict | What closes it / what is still missing |
|---|---|---|---|
| 1 | Arm sleeves | NOT FOUND | No sleeve mesh anywhere. T6 names: 0 sleeve mentions. Nearest: Batgirl + Megami gauntlets (forearm only, §2). |
| 2 | Knee-high socks | USABLE | Megami `roses-bows-stockings.glb` (15,813,048 B, commission). Stocking pattern — shorten to knee-high + retexture per team. |
| 3 | Wrist tape | PARTIAL | No tape mesh. Substitute: AshLane wrist wraps/pads/sweatbands, 6 GLBs, owner-made (§2). Tape itself still hand-build. |
| 4 | Numbers / name decals | NOT FOUND | 0 produced league-wide, 0 mentions in repos. In-house PNGs stand. |
| 5 | Team badge decals (repo content) | NOT FOUND | Decal *system* is proven usable (Pantera library, §3) but no league badge decal files exist in any repo. 2D logos live in `workspace/xxxsl/logos-generated/`, not in repos. |
| 6 | Shoulder pads, plain | NOT FOUND | No shoulder-pad file anywhere. WMXIX catalog: 0 "shoulder" hits. T6 names mention shoulder (7) but no meshes. |
| 7 | Shoulder pads, spiked (HellHounds) | NOT FOUND | Same. Nearest theme reference only: KayKit `spike-shield.glb` — a shield, not a pad. |
| 8 | Helmet | PARTIAL | KayKit `knight-helmet.glb` (3,225,996 B, CC0) — a real helmet, medieval full helm, rework needed. No football helmet in any repo. |
| 9 | Visor (clear, LFL-style) | NOT FOUND | 0 hits. No visor mesh in any repo. |
| 10 | Football facemask | NOT FOUND | 0 hits. (Masks exist — luchador / domino / cowl — but no football face mask.) |
| 11 | Chin strap | NOT FOUND | 0 hits. |
| 12 | Mouthguard | NOT FOUND | 0 hits anywhere in all 176 repos. |
| 13 | Eye black | PARTIAL | No eye-black decal. Substitute: Bannon facepaint `eye-band.png` + 11 more PNGs (§2) — face-paint texture route. |
| 14 | Football-cut jersey master | NOT FOUND | No football-cut jersey mesh/texture in any repo. (Basketball-cut master exists only as `.ytd` checksums, files not in repo.) |
| 15 | Belt | USABLE | Cape Jones `CJ_A2_Belt` + 4 pouches in `cj_attire2_pieces.blend` (owner-built, §2). Utility belt blank — refit + reskin for women. Baek belt-band/tips PNGs are Tekken-derived textures only, NOT a belt mesh. |
| 16 | Harness | NOT FOUND | 0 hits in repos (T6 names: 0 harness mentions). |
| 17 | Garter / garter belt | USABLE | Megami `roses-bows-garter-belt.glb` (14,450,468 B, commission). |
| 18 | Leg straps | NOT FOUND | No strap mesh. Garter + stockings are the base to build from. |
| 19 | Arm straps | NOT FOUND | No strap mesh. Gauntlets are the nearest arm piece, not straps. |
| 20 | Lingerie (mesh set) | PARTIAL | Megami pantie only (bottom). No lingerie top / set mesh in any repo. |
| 21 | Bra / bikini top (mesh) | NOT FOUND | No separate top mesh. No Mercy manifest lists 7 "bra" labels — commercial AKI rip, tiny OBJs, NOT usable. |
| 22 | Bikini bottom | PARTIAL | Megami `roses-bows-pantie.glb` (5,285,784 B, commission) — full-coverage pantie pattern; needs micro-bikini rework for L2. |
| 23 | Thong / G-string | NOT FOUND | No thong mesh. (Pantie above is not a thong.) |
| 24 | Pasties / c-string | NOT FOUND | 0 hits anywhere. |
| 25 | Cleats | NOT FOUND | 0 hits for "cleat" anywhere. Wrestling boots are not cleats. |
| 26 | Boots (league) | PARTIAL | AshLane wrestling boots L/R + theory boots + sneakers (owner-made GLBs). One wrestling-boot style; no cleats, no knee-high football boots. |
| 27 | Gloves (league / football) | USABLE | AshLane boxing / MMA / opera / street, 8 GLBs, owner-made + Batgirl + Megami gauntlets. No football receiver glove mesh, but real glove files exist. |
| 28 | Elbow pads | NOT FOUND (usable) | WMXIX woman's elbow accessories exist — 5 styles, raw commercial `.ymg`, `blocked_ymg_decode`, `glb: null`. NOT usable as-is. |
| 29 | Knee pads | NOT FOUND (usable) | WMXIX woman's knee accessories exist — 6 styles, same commercial `.ymg`, blocked. NOT usable as-is. |
| 30 | Tattoos | PARTIAL | No Mercy tattoo textures exist on disk: `teardown/wwf-no-mercy/textures/rom/tattoo/Tattoo_2B18.png` etc. (40 shown in listing, 120–951 B each) — tiny, commercial AKI ROM-derived. Reference / pattern only, not clean. Catalog lists 0 tattoo entries in the parts catalogs. |
| 31 | Jewelry: choker / necklace / earrings / rings / watch | USABLE (choker + chains) | Megami `sugar-choker.glb` (4,089,292 B, commission) + AshLane 4 rigged chains. Earrings / rings / watch: NOT FOUND. |
| 32 | Masks / headwear | USABLE | AshLane 7 masks + 2 hoods (owner-made) + superhero domino mask / cowl / eye lenses (original geometry). |
| 33 | Jersey / crop top / tank (mesh) | PARTIAL | KayKit 4 tops (CC0, fantasy: barbarian wrap, knight armor, mage robe, rogue tunic) — pattern/fallback only, not a sports jersey. |
| 34 | Shorts / pants (mesh) | PARTIAL | KayKit 4 bottoms (CC0) + Megami pantie. No sports shorts mesh in repos. |
| 35 | Uniform / casual clothes (separate meshes) | NOT FOUND | No separate uniform/casual meshes. Nearest: Bannon whole-body attire GLBs (baked in, must be separated) + WMXIX upper/lower `.ymg` (commercial, undecoded). |

## 2. USABLE inventory — file by file (owner-made / CC0 / commissioned)

### 2a. Megami-default — owner-held SmutBase commission (Parvati source). NEW this hunt.
`mhvnsnt/western-heart`, `customization/parts/megami-default/` — 6 subdirs, one GLB each.
All sizes verified directly in this pass. Provenance:
`mhvnsnt/physics-playground-pwa`, `docs/build-a-bitch/models/megami/SOURCE.md` — "Model: MEGAMI
(The Shrine Soul) · Source model: Parvati (SmutBase commission)", landed 2026-10-22, Western
Heart `roster/parvati` intake; full source on Release `megami-source-parvati-20261116`
(`ParvatiCommission.blend.part-00/01`, 596 MB total, 469-bone GZM rig, 474 morphs).
Licence as logged in SOURCE.md: "SmutBase intake via Western Heart — see western-heart intake
records. Licence logged honestly; licence never gates (owner law)." So: **commission, NOT
CC0 / CC BY** — record that honestly in any credits file. NOT a commercial game rip.
Sizes are large (4–16 MB per part) — decimate / retopologise before game use. Reskinnable:
each GLB is a self-contained separated part with its own materials/textures (same pattern as
the KayKit separation); fit + retexture per team still needed — these were built for Megami's
body, not the XXXSL base.

| Repo + path | File | Size | Gap part | Reskinnable? |
|---|---|---|---|---|
| western-heart `customization/parts/megami-default/roses-bows-garter-belt/` | `roses-bows-garter-belt.glb` | 14,450,468 B | Garter belt (#17) | Yes — own material/texture, recolor per team |
| western-heart `customization/parts/megami-default/roses-bows-stockings/` | `roses-bows-stockings.glb` | 15,813,048 B | Knee-high socks (#2) | Yes — shorten to knee-high + retexture |
| western-heart `customization/parts/megami-default/roses-bows-pantie/` | `roses-bows-pantie.glb` | 5,285,784 B | Bikini bottom / lingerie (#20, #22) | Yes — rework to micro-bikini / thong base |
| western-heart `customization/parts/megami-default/sugar-choker/` | `sugar-choker.glb` | 4,089,292 B | Jewelry: choker (#31) | Yes |
| western-heart `customization/parts/megami-default/gauntlets-black/` | `gauntlets-black.glb` | 2,187,804 B | Arm pieces / gloves-adjacent (#1, #27) | Yes — forearm covering, not a sleeve |
| western-heart `customization/parts/megami-default/flora-hair/` | `flora-hair.glb` | 13,456,256 B | Hair (not a gap part) | Yes |
| western-heart `customization/parts/megami-hair/megami-hair-angel-afro/` | `megami-hair-angel-afro.glb` | 81,320,784 B | Hair | Yes — build scripts (`build_afro.py` etc.) open the Parvati blend |
| western-heart `customization/parts/megami-hair/megami-hair-angel-straight/` | `megami-hair-angel-straight.glb` | 11,606,864 B | Hair | Yes |

### 2b. KayKit Adventurers — CC0-1.0, 14 separated parts. NEW this hunt.
`mhvnsnt/western-heart`, `customization/parts/kaykit-adventurers/` — `README.md` (1,568 B) +
`LICENSE-CC0.txt` (501 B) + `MANIFEST.json` (4,049 B) + 14 GLBs (~3.2 MB each, texture
embedded). README: "14 separated, named parts from the KayKit Character Pack: Adventurers 1.0
(Kay Lousberg, kaykit.com), **CC0-1.0** — free for personal, educational and commercial
projects, no attribution required." Provenance: "Separated from the 5 character GLBs via
Blender mesh extraction (2026-10-08 pull). Materials and textures preserved per part."
Style flag (README, honest): "Stylized low-poly house style — not photorealistic WWE 2K
rips." Rogue's hood is fused to the head — NOT separable, not shipped. Attach: static meshes
in KayKit character space (origin at feet, ~2 units tall); auto-scale to fit non-standard
bodies. Reskinnable: yes — each GLB embeds its own material/texture; recolor freely, but the
low-poly look stays unless remodeled.

| Repo + path | File | Size | Gap part |
|---|---|---|---|
| western-heart `customization/parts/kaykit-adventurers/` | `knight-helmet.glb` | 3,225,996 B | Helmet (#8, partial — medieval full helm) |
| same | `barbarian-top.glb` / `knight-top.glb` / `mage-robe-top.glb` / `rogue-top.glb` | ~3.27 MB each | Jersey/tops (#33, partial — fantasy) |
| same | `barbarian-bottoms.glb` / `knight-bottoms.glb` / `mage-bottoms.glb` / `rogue-bottoms.glb` | ~3.25 MB each | Shorts/pants (#34, partial — fantasy) |
| same | `cape.glb` | 3,208,840 B | Cape / accessory (not a gap part, usable) |
| same | `spike-shield.glb` | 3,228,692 B | Spiked theme reference only (#7 — a shield, NOT a shoulder pad) |
| same | `round-shield.glb` | 3,219,740 B | Shield (not a gap part) |
| same | `barbarian-hat.glb` / `mage-wizard-hat.glb` | ~3.23 MB each | Hats / headwear |

### 2c. AshLane set — owner-made (already credited in the first hunt; re-confirmed, not re-derived)
`mhvnsnt/western-heart`, `customization/parts/ashlane/` (mirrored at `mhvnsnt/Bannon`,
`assets/customizer/`). README: "Owner's own assemblies. Hair parts derived from Quaternius
CC0 packs (recolored); chains/masks/boots are owner-made." Attach bones in each `manifest.json`.
- Hair 5 GLBs, gloves 8 (boxing/MMA/opera/street L/R), footwear 8 (sneaker high/low,
  theory boots, **wrestling boots** L/R), masks 7 (bandana ×3, superdragon, luchador ×3),
  hoods 2, wristbands 6 (pad/sweatband/wrap L/R), rigged chains 4. Closes: gloves (#27),
  boots-partial (#26), wrist-tape substitute (#3), masks (#32), jewelry-chains (#31).
  Reskinnable: yes — GLB + manifest scale/attach; chains ship ~8× oversize, rebind + bake
  the manifest `scale`.
- Plus CC0 hair: 8 Quaternius glTF styles in `customization/parts/hair/cc0/` +
  `quaternius/` and `assets/characters/quaternius/` (+ `QUATERNIUS_LICENSE_CC0.txt`).

### 2d. Superhero pieces — project-original geometry (verified in full this pass)
`mhvnsnt/western-heart`, `customization/parts/superhero/` — `README.md` + `MANIFEST.json`
(2026-10-18). README: "All four pieces are **original geometry modeled for this project**
(Blender 4.0, script: `_superhero-pull/build_pieces.py`) — no third-party mesh data. Treat as
project-original, free for our game builds. Recolor freely in the reskin lane." Modeled in
place at Alisa Bosconovitch / Cyborg X coordinates — re-fit needed for other bodies.
Reskinnable: yes — tint/roughness/metalness editable per MANIFEST.

| Repo + path | File | Size | Gap part |
|---|---|---|---|
| western-heart `customization/parts/superhero/batgirl/` | `batgirl-domino-mask.glb` | 111,304 B | Mask (#32) |
| western-heart `customization/parts/superhero/batgirl/` | `batgirl-gauntlets.glb` | 16,600 B | Forearm gauntlets (#1-adjacent, #27) |
| western-heart `customization/parts/superhero/spaceghost/` | `spaceghost-cowl-no-ears.glb` | 225,824 B | Cowl / headwear (#32) |
| western-heart `customization/parts/superhero/spidergirl/` | `spidergirl-eyes.glb` | 3,596 B | White eye lenses (eye accessory) |

### 2e. Cape Jones attire-2 — owner-built (already credited; the belt is the new mapping)
`mhvnsnt/cape-jones`, `3d-assets/attire2-pieces/cj_attire2_pieces.blend` (1,097,536 B) —
15 owner-built pieces, builder `build_attire2_pieces.py`: `CJ_A2_DominoMask`, `CJ_A2_Cowl`,
`CJ_A2_Cape`, `CJ_A2_Gauntlet_L/R`, `CJ_A2_Boot_L/R`, **`CJ_A2_Belt` + 4× `CJ_A2_Pouch_*`
(utility belt)**, `CJ_A2_Emblem`. Unfitted blanks at approximate CJ head scale, placeholder
colors. Closes: belt (#15, needs refit/reskin for women), gauntlets/boots as further
substitutes. Reskinnable: yes — procedural owner geometry, recolor freely.

### 2f. Bannon originals — whole-body models, parts must be separated (new detail this pass)
`mhvnsnt/Bannon`, `assets/models/` — 136 GLBs, ~30 baked attire variants (Cain Elias
gear/ring/snakeskin, Onyx corset/street/straightjacket, Triple XXX suit/tights/trunks, Wreck
Patterson attire2/3, Cody wrestling gear). Per-fighter dirs enumerated this pass
(`assets/characters/`, 40 entries): e.g. `michiko/michiko_attire01.glb` (40,537,940 B),
`michiko_attire02.glb` (23,291,332 B); `kiko_tanaka/kiko_tanaka_attire01.glb`
(23,670,744 B), `attire02.glb` (26,889,304 B); `pantera/pantera_attire01.glb`
(23,645,536 B), `attire02.glb` (4,249,888 B), `attire03.glb` (32,615,156 B),
`pantera_tail.glb` (28,360 B, separate tail part); `theory/theory_attire01.glb`
(22,369,448 B) through `attire04.glb` (21,511,628 B) + rigged variants. These are
**whole-body exports — the clothing is baked in, not separate parts**. Verdict for every
uniform/lingerie gap part: NOT a separable file; separation work is still owed before any
of these count. The one separable piece found is `pantera_tail.glb` (not a gap part).
Reskinnable in principle (own meshes, own materials) once separated. Plus 28 Tripo
originals in `models/Models tripo3d/` (Onyx outfits, Cody wrestling gear) — same baked-in caveat.
Plus `assets/ring/bannon_ring.glb` (817,952 B) — wrestling ring, venue not kit.

### 2g. Face paint — eye-black substitute (already credited; mapped to #13 here)
`mhvnsnt/Bannon`, `assets/customizer/facepaint/` — 12 PNGs: `base-soft.png`,
`brow-slash.png`, `cracks.png`, `dots.png`, `eye-band.png`, `eye-sockets.png`, `grin.png`,
`jaw-shade.png`, `skull-nose.png`, `stitches.png`, `stripes.png`, `teardrop.png`.
Owner-made textures. `eye-band.png` / `eye-sockets.png` are the eye-black route (texture, not
a decal mesh). Reskinnable: yes — PNGs, recolor freely.

## 3. Decals — the system is proven usable; league content is still zero (NEW this pass)

`mhvnsnt/western-heart`, `customization/decal-library/` — per-fighter texture-swap libraries
with `MANIFEST.json` + `README.md` + placement data. This is the first time the decal system
itself has been verified as a working mechanism (not just a spec).

- **Pantera** (`customization/decal-library/pantera/`, 9 files): `MANIFEST.json` (4,562 B) +
  `README.md` (2,242 B) + 3 logo PNGs + 3 tights/pants PNGs. README: "Owner-ordered
  (2026-10-17) interchangeable customization set … WWE/Tekken-style: every piece is a saved
  option that can be swapped back in at any time — at the EXACT original placement, or
  repositioned." MANIFEST gives `canonical_logo_placement` (pixel rect x=176, y=34, w=186,
  h=390; UV rect u=0.34375, v=0.06640625, w=0.36328125, h=0.76171875; texture
  `King_PantsLower_D`, 512×512) — parameterized placement (pixel_rect + uv_rect + scale /
  rotation) so the game UI can move/resize/rotate a logo or snap it back. **This is the
  decal mechanism the league numbers/badges need — proven, owner-built, reusable.**
  Provenance warning, stated plainly: the white/red scratch logos were "extracted from the
  Attire 3 tights texture" whose base texture is `King_PantsLower_D` — i.e. derived from a
  Tekken King texture — so those two logo PNGs are MIXED / commercial-derived, not clean.
  The snow-leopard logo is "Owner-supplied snow leopard artwork (2026-10-17), blue background
  keyed to transparent" — that one IS owner-supplied. `tights-blue-clean.png` (371,622 B) is
  the neutral base for compositing any logo. Files: `pantera-logo-white-scratches.png`
  (150,918 B), `pantera-logo-red-scratches.png` (150,254 B),
  `pantera-logo-snow-leopard.png` (3,661,784 B), `pantera-logo-snow-leopard-owner.png`
  (3,455,866 B), `tights-blue-snow-leopard.png` (402,035 B), `tights-blue-clean.png`,
  `pants-black-trunks.png` (104,624 B).
- **Baek** (`customization/decal-library/baek/`, 40 files): dobok texture-swap library —
  fabric / collar / trim / back-logo / belt-band / belt-tips PNGs in three variants
  (Master's White — currently applied on `roster/baek/attires/master-white/baek-master-white.glb`;
  Fallen Master; Original restore set). README: the belt textures were identified by
  diagnostic render (`pek1u_3` = belt band, `pek1u_28` = belt tips) and deliberately kept
  black. Provenance: these are **recolors of Tekken Baek's dobok textures** (`pek1u_*` from
  `game/assets/models/baek.glb`) — commercial-derived. The belt-band/tips PNGs
  (`dobok-original-belt-band.png` 6,878 B, `dobok-original-belt-tips.png` 7,259 B) are the
  closest thing to a "belt" file in any repo besides the Cape Jones belt — but they are flat
  texture strips of a Tekken belt, NOT a belt mesh. Verdict: MIXED / commercial-derived —
  pattern reference only.
- **Lili / Mariposa / Zafina** (`customization/decal-library/lili|mariposa|zafina/`):
  dirs exist, same pattern per the Baek README ("same pattern as `decal-library/lili/`").
  Contents NOT enumerated in this pass — same Tekken-derived texture-swap family; do not
  assume clean. Open item, low priority (no gap part depends on them).
- **Mariposa-default / Silvertongue-default** (MIXED, from the parallel pass, agreed):
  `western-heart/customization/parts/mariposa-default/` — MANIFEST says "proprietary; wired
  Tekken 6 base"; hair is a reshaped real T6 hair part; skirt-flare reshapes a real T6
  shorts part; `top-pink-original.png` is the original T6 pink butterfly top texture.
  `silvertongue-default/` — `drill-hair-tiara-corsage.glb` (2,600,776 B) + clothing TEXTURES
  only (blouse/jacket/pants/glove/boots/lace PNGs), no clothing meshes. T6-derived family —
  do NOT count as clean usable parts. Mariposa-monarch is a texture-only reskin (its "gold
  ring belt" is texture, not a mesh).

## 4. COMMERCIAL-RIP inventory — geometry exists, NOT usable (file by file)

### 4a. WrestleMania XIX — the big one, now fully parsed (NEW detail this pass)
`mhvnsnt/western-heart`, `customization/parts/wmxix/` — `CATALOG.json` (879,695 B) parsed in
full this pass: **2,690 parts, `source_game: "wmxix"` for all 2,690, `glb: null` for all
2,690** (zero converted GLBs). Statuses: converted 1,477 (these are TEXTURES only —
`.tex` → `.png` in `customization/parts-converted/wmxix-textures/`), `blocked_ymg_decode`
998, `blocked_dumy_placeholder` 202, `palette_only` 8, `not_converted` 5. Categories:
textures 1,478 / upper_body 476 / hair 156 / faces 154 / gears 140 / lower_body 120 /
accessories 60 / shoes 50 / gloves 48 / colors 8. Woman's entries: 534 (upper 238, hair 80,
faces 77, lower 57, accessories 30, shoes 28, gloves 24). Woman's accessories: Elbow 10
entries (5 styles `me0_000`–`me0_004`), Knee 12 (6 styles `mn0_000`–`mn0_005`), Wrist 8
(4 styles `mr0_000`–`mr0_003`) — **all `blocked_ymg_decode`**. Woman's gloves: 24 entries
(12 styles `mg0_000`–`mg0_012`, 22 blocked + 2 placeholder). Woman's upper: 238 (62 styles
`mp0_000`–`mp0_016` + `mu0_000`–`mu0_043`); lower: 57 (23 styles `mc0_000`–`mc0_023`);
shoes: 28 (28 styles `ms0_000`–`ms0_027`). Leaf dirs verified directly: each style holds
1–3 raw `.ymg` files, ~6–13 KB each (e.g. `accessories/woman/Elbow/me0_000/l0.ymg`
7,004 B + `r0.ymg` 6,940 B; `gloves/woman/Gloves/mg0_000/l2.ymg` 8,708 B;
`upper_body/woman/Upper_Body/mp0_000/c5.ymg` 6,836 B; `shoes/woman/Shoes/ms0_000/c8.ymg`
10,036 B). Keyword scan of all 2,690 IDs/names: helmet 0, shoulder 0, pad 0, belt 0, boot 0,
sock 0, sleeve 0, bra 0, bikini 0, jersey 0, mask 0, chain 0, strap 0 — **there is no
helmet / shoulder-pad / belt / sock / sleeve entry at all, even as a name**. The `.ymg`
files are raw GameCube Yuke's model files from WWE WrestleMania XIX (THQ, 2003) — the
commercial game files, undecoded (the catalog itself says the YOBJ assembly is unsolved).
Verdict: COMMERCIAL-RIP + UNDECODED. They are the closest thing to real elbow/knee/wrist/
glove geometry in any repo — and still NOT usable. (Count note: the parallel pass cites
4,160 WMXIX index entries; `CATALOG.json` as parsed here holds 2,690 parts — the difference
is unresolved, likely `PARTS-INDEX.jsonl` counting differently. It does not change any
verdict: `glb` is null for every catalog part either way.)
Also: `customization/parts/wmxix/gears/` holds only `man/` (140 gears, slot EXTRA, men's
only) — no woman's gears.

### 4b. WWF No Mercy — tiny CAW parts, commercial AKI rip
`mhvnsnt/wwe-wrestler-models` + `mhvnsnt/western-heart/customization/parts/no-mercy/`:
- `no-mercy/glb/attire_parts/` holds exactly ONE file: `model_12BA.glb` (7,736 B) — the only
  attire mesh. `no-mercy/glb/body_parts/` holds 220 GLBs, 2,560–9,212 B each
  (`model_10F6.glb` 3,664 B … `model_1145.glb` 5,508 B) — tiny CAW body parts.
  `no-mercy/glb/face/` 48 face/hair meshes, `weapon/` dir. Manifest
  (`no-mercy/models/manifest.json`, 3,570 entries): 2,421 UNLABELED, mostly arena/stage;
  attire-keyword hits: belt 11 (all "(belt over shoulder)"), bra 7, shirt 7, short 14,
  pad 3. README's "2,431 attire meshes" claim is NOT supported by the manifest labels.
  Source: WWF No Mercy (N64, 2000, AKI/THQ) — commercial rip, NOT usable. The 11 "belt"
  and 7 "bra" labels are the only belt/bra file-level hits in any repo — and they are
  commercial, tiny, and unlabeled-geometry-adjacent. Do not count them.
- Tattoo textures: `teardown/wwf-no-mercy/textures/rom/tattoo/Tattoo_2B18.png` (951 B),
  `Tattoo_2B1C.png` (732 B) … 40 files shown in the listing (120–951 B each) — tiny
  ROM-extracted tattoo textures, commercial-derived, reference only (§1 #30).

### 4c. WWE 2K26 / 2K25 / 2K22 / 2K19 — commercial, file by file
- `mhvnsnt/WWE-2k-repo` (~119 GB): FitGirl bins `fg-01/02/03.bin` (61.9 / 27.9 / 25.6 GB),
  extracted `.cak` (`bakedfile02.cak` 5,298,173 B, `bakedfile50.cak` 6,408 B),
  `WWE2K26_x64.exe` split in 25 MB parts, CAK toolchain (AuroraForge). README's own words:
  "Mars's WWE 2K26 / 2K25 raw source files … This repo is ~119 GB." NOT usable.
  `assets/reference/wwe2k26/` holds bakedfile catalogs (`.json.gz` indexes of the commercial
  archives) only — no meshes. `assets/2k19-packs/` = 2K19 `.pac` sources, 2.05 GB, PR #1 NOT
  merged — commercial.
- `mhvnsnt/Bannon`, `assets/models/2k26/` (per-superstar dirs, e.g. `2k26/aj_styles/`):
  README states "119 GLBs: 80 character attires across 57 characters + 39 arena pieces,
  converted from 157 `.mcd` files pulled from 6 extracted 2K26 CAKs (bakedfile01/02/03/52)".
  Sample `aj_styles_default.glb` (6,576,148 B). The "2k26" label here IS the commercial game.
  NOT usable. Same for `Bannon/2k26-raw/` (mirror of the WWE-2k-repo layout) and
  `assets/2k19-packs/entrance-orig.zip.part00…` (25 MB each).
- `mhvnsnt/Bannon`, `models/Models tripo3d/`: `wwe-rhea_ripley_2k22.glb` (19,290,360 B),
  `wwe_brock_lesnar_2k22.glb`, `wwe_damian_priest_2k22.glb` (24,722,844 B),
  `wwe_goldberg_2k22.glb`, `wwe_michael_cole_2k22.glb`, `wwe_zombie__referee_2k22.glb`,
  `wwe2k22_announcer_desk.glb`, `wwe_wrestling_ring.glb`, `john_cena_svr_2006_-_ps2.glb`
  (464,812 B) — WWE 2K22 / SvR 2006 rips. NOT usable. (Note: `wwe_wrestling_ring.glb`
  here is a commercial ring rip — do not confuse with Bannon's own `assets/ring/bannon_ring.glb`.)
- `mhvnsnt/Bannon`, `assets/retargeted-2k26rig/cain_elias_2k26rig.glb.part00` … `.part24`
  (2,097,152 B each) — own Cain Elias mesh retargeted ONTO the commercial 2K26 rig. MIXED
  provenance — not a clean kit part.

### 4d. Tekken 6 / 7 / 5 — commercial, no usable gap meshes
- **Tekken 7**: `western-heart/customization/parts/tekken7/` — per-character `har`/`fah`
  GLBs only (33 catalog entries, hair + facial hair). Sample verified this pass:
  `hair/jin-har-1p/SK_CH_jin_har_1p_E.glb` (214,040 B), `SK_CH_jin_har_1p_F.glb`
  (327,872 B), `jin-har-1p.glb` (301,176 B). `SK_CH_*` = commercial Bandai Namco
  skeletal meshes. Also `teardown/tekken7/asuka-kazama/upper/SK_CH_ask_bdu_1p.glb`
  (1,642,812 B) etc. NOT usable. No gap part (no helmet/pad/jersey/glove) in T7 at all.
- **Tekken 6**: `western-heart/customization/parts/tekken6/` — NO meshes in the dir:
  `CATALOG.json` (9,208 B), `README.md`, surveys, `item-definitions.json` (1,761,653 B,
  9,440 item NAMES only — helmet 8, shoulder 7, sock 8, glove 13, boot 15, belt 3, visor 2
  mentions; sleeve 0, harness 0, garter 0, cleat 0, mouthguard 0), `embedded-sample.json`.
  README: T6 PSP is the lead source; meshes are walled behind an undecodable custom-DEFLATE
  variant. NAME-ONLY. NOT usable.
- **Tekken 5**: `customization/parts/tekken5/GLB-MANIFEST.json` — 80 costume GLBs extracted
  from `TK5DATA1.BIN` (GitHub Release `tekken5-costume-glbs-v1`, repo
  `mhvnsnt/game-reverse-engineering`). Commercial disc extraction, GLBs in the Release not
  the repo tree. NOT usable.
- **Tekken 3 / TTT2 / Tekken 8**: teardown dirs + slot catalogs (`tekken7-slot-catalog.json`,
  `ttt2-slot-catalog.json`, `TEKKEN6-ITEM-TABLE-SEARCH-2026-10-20.md`) — indexes, not meshes.

### 4e. Def Jam / DOA4 — name-only / commercial full bodies
- **Def Jam**: `western-heart/customization/parts/defjam/CATALOG.json` (1,141,534 B) +
  `PARTS-INDEX.json` (884,429 B); PARTS-STATUS: 2,624 entries, 100% pending POINTS-topology
  conversions, no meshes. `customization/parts-converted/defjam/` holds ONLY `CATALOG.json`
  — zero mesh files. The PS2 ISO is a GitHub Release only (`defjam-ps2-iso-v1` in
  `mhvnsnt/def-jam-fight-for-ny`, whose tree holds only AGENTS/HANDOFF/WORKING-METHOD docs).
  NAME-ONLY. NOT usable.
- **DOA4**: the 272 fullbody GLBs claimed in PARTS-STATUS DO exist
  (`teardown/dead-or-alive-4/models/bass-armstrong/converted/` + `triangulated/chrone/`,
  e.g. `bass_cos01_bandana_glasses.glb`; plus verified
  `teardown/dead-or-alive-4/models/chrone-pkg00-assembled-v1.glb`, 1,794,028 B) — commercial
  Koei Tecmo full bodies, not separable kit parts. NOT usable. `customization/parts/doa/`
  manifest still says "No part files extracted yet", `parts: []`.

## 5. NAME-ONLY inventory (catalog rows, no geometry — do NOT count as parts)

- Western Heart suite catalog `customization/creation-suite-ui/data/parts-catalog.json` =
  7,424 entries (re-counted by the parallel pass from a local download: 7,744 — the two
  counts differ by catalog version; either way most rows are pending); create-fighter index
  `customization/create-fighter/data/PARTS-INDEX.json` = 7,960 entries (parallel re-count:
  8,002). Per PARTS-STATUS-2026-11-02: hair 332 entries (only 17 with a `.glb`); clothing
  2,345 (755 with a `.glb`, mostly textures; upper body 1,174/1,175 pending, lower body
  330/330 pending, shoes 50/50 pending, gloves 48/48 pending); accessories 2,891 (976 with
  a `.glb`, "almost entirely pending Def Jam POINTS-topology conversions"); tattoos 0;
  scars 0; eyes 16 (only 3 real meshes); glasses/eyewear 0; Def Jam conversion pass owed:
  2,624 entries, 100% pending. **Do not cite 7,424 / 7,960 as usable parts.**
- Bannon `assets/creation/` catalogs (`wwe2k26-caw-catalog.json`, `wwe2k26-cas-screens.json`,
  `2k19-cnct-slots.json`, `nm-2k19-caw-parts.json`, `wmxix-caw-catalog.tsv`,
  `bannon-creation-parts-other-games.json`, …) — indexes of commercial parts, catalogs only.
- XXXSL `wardrobe/wardrobe_catalog.json` (269,489 B) — 202 girls, 446 attires: catalog only,
  references source packages, not meshes. `builds/kits/<team>_home/` folders contain ONLY
  `KIT_README.md` — the `.ytd`/`.ydd` files (checksums listed) are NOT in the repo.
  `builds/siren_league_game/models/` — 16 export manifests + `.glb.import` sidecars only, no
  `.glb` files in the repo.

## 6. NOT FOUND, confirmed by search (code search across all 176 repos)

Code search (`search_code`, content-indexed; does NOT index filenames/binaries, so this is a
mentions check, backed by the directory listings above): `cleat` 0 hits, `mouthguard` 0,
`pasties` 0, `2k26` 0 (content — the label lives in filenames/paths, not file contents).
`helmet` 50 hits, `shoulder pad` 57, `garter` 16, `harness` 337, `lingerie` 48, `bikini` 68,
`thong` 27, `sock` 291, `belt` 213, `sleeve` 95, `visor` 22, `facemask` 9, `jersey` 12 —
**essentially all in `mhvnsnt/physics-playground-pwa` docs** (build-a-bitch / video-mocap
reports: mentions in prose, not files) plus TRIPPEDD-Production-studios- Toon Boom rig maps
(2D cartoon sleeves: `Mom_sleeve_L`, `M_sleeve_L` drawings — not 3D parts). Repo-scoped
searches in western-heart, Bannon, XXXSL and cape-jones for helmet / shoulder / garter /
harness / sleeve / sock / belt returned **0 hits each**. The gap terms live in docs about the
work, not in files that ARE the parts.
Other repos checked and cleared (no kit parts): `Wrestli6game-3` (root: docs + `src/`, no asset
dirs), `3d-toolkit-archive` (pipeline code + docs, no assets), `scarlett-work-archive`
(AGENTS/HANDOFF only), `Brutal-Fist` (PNG screenshots only in `attachments/`), `wrestling-game`
(No Mercy / WMXIX rips), `chimera-rom-nomercy` (N64 ROM), `teardown-tekken7` (6 docs files),
`Tekken3Recompiled-private` (code), `def-jam-fight-for-ny` (docs only), `dream-girl` (show
rigs only), `God-Molecule-Show-Studio` / `God-molecule-production-stage` (no kit parts),
`physics-playground-pwa` (docs hub — where nearly all the keyword hits live).

## 7. Corrections to the first hunt (what changed in this pass)

1. **Physics donors are placeholder-only in the repo.** XXXSL
   `builds/gta_batch_1/physics_donors/bikerchic_v1.0/BikerChic/Model/` and `…/yed/` each
   contain ONLY `New Text Document.txt` (78 B / 53 B) — no `.ydd`/`.ytd` model files.
   `physics_donors/janet/YEDs/` holds only two `.rpf` dirs
   (`modsupdateupdate.rpfx64patchanimexpressions.rpf`, `mods…animexpressions.rpf`) — contents
   not enumerated (would need a clone/extract). The first hunt called these "donor packs —
   verify contents per dir": verified now — **no model files in the repo**. The real files
   live in `downloads/` / the game disk, not GitHub. Do not count BikerChic/Janet as in-repo
   cloth assets.
2. **WMXIX leaf dirs ARE real files — but raw commercial `.ymg`, not GLBs.** First hunt left
   them unverified ("leaf file contents NOT verified"); verified now (§4a). Still NOT usable.
3. **Megami + KayKit were missed by the first hunt** (dirs listed, never opened). They are the
   only new usable pools (§2a/§2b).
4. **XXXSL `fonts/`**: `FONT_LIBRARY.md` (13,206 B) is the only file in `fonts/library/` —
   no font files there. (`fonts/hellhounds/` not enumerated; no gap part depends on it.)
5. **Superhero pieces verified original** (§2d) — first hunt had only the batgirl two verified
   and spaceghost/spidergirl "contents not verified". All four now verified with sizes.
6. **Decal-library system verified** (§3) — new. The league decal mechanism exists and works;
   only the league decal CONTENT is missing.

## 8. Open items / where a full clone would be needed to verify

- `customization/decal-library/lili|mariposa|zafina/` contents (same Tekken-derived family
  as Baek — presumed, not read).
- `Bannon/assets/characters/<fighter>/` — 40 fighter dirs; only michiko, kiko_tanaka,
  pantera, theory enumerated. Others are the same whole-body pattern, but a separable
  clothing piece in one of them cannot be ruled out without listing them. Low value: all
  four checked are baked whole-body GLBs.
- `XXXSL/builds/gta_batch_1/physics_donors/janet/YEDs/` `.rpf` contents (needs clone +
  RPF extraction, not a connector listing).
- `WWE-2k-repo/assets/reference/wwe2k26/` — catalogs only per the parallel pass; not
  re-listed here.
- WMXIX count discrepancy: `CATALOG.json` = 2,690 parts vs parallel pass "4,160 index
  entries" (likely `PARTS-INDEX.jsonl`). Reconcile by parsing `PARTS-INDEX.jsonl` if the
  exact count ever matters; it does not change any verdict.
- No Mercy tattoo dir: 40 files shown in the listing; the parallel pass cites 99 — full
  count unverified (listing may cap). Either way they are tiny commercial-derived PNGs.
- `western-heart/customization/parts/tekken5/` GLBs live in a GitHub Release, not the tree —
  listed as commercial regardless; no clone needed.

## 9. Bottom line for the build

- The correction holds up in part: **real usable labeled files DO exist** — KayKit CC0 parts
  and the Megami/Parvati commission set — and they close socks, garters, and part of
  lingerie/jewelry/gloves/helmet/tops/bottoms without hand-building. Neither set is labeled
  Tekken or 2K26.
- The "2k26 / Tekken 7" labels, checked file by file, are the actual commercial games in
  every place checked. No fan-made "2k26"-labeled clothing piece was found.
- **Still genuinely nothing in any repo:** arm sleeves, numbers/name decals, team badge
  decals (content), shoulder pads (plain + spiked), visor, football facemask, chin strap,
  mouthguard, football-cut jersey master, harness, leg straps, arm straps, bra/bikini top,
  thong, pasties/c-string, cleats, elbow pads, knee pads (usable), uniform/casual separates.
  Those are the true hand-build / open-source-pull list — see
  `have-vs-need-corrected.md`.
