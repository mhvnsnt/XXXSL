# XXXSL gap parts — repo hunt under the 2K26 / WWE 2k / Tekken 6 / 7 labels

Date: Dec 6, 2026. Correction from Marquis, Dec 6, 2026: do NOT treat the
"hand-build" gaps as hand-build yet. A file labeled "Tekken 7" or "WWE 2k26"
is NOT automatically a commercial rip — check what it actually is, file by
file. Only the actual commercial game files themselves are NOT usable.
This file records exactly which repo paths were checked in this pass, so the
parallel repo-hunt worker does not double-count them.

## Paths checked in THIS pass (do not re-check)

- `mhvnsnt/western-heart` — `customization/creation-suite-ui/data/parts-catalog.json`
  (7,744 entries, downloaded + grepped locally) and
  `customization/create-fighter/data/PARTS-INDEX.json` (8,002 entries)
- `mhvnsnt/western-heart` — `customization/parts/` full directory listing, plus
  `megami-default/`, `megami-hair/` (angel-afro, angel-straight), `megami-eyes/`,
  `mariposa-default/`, `mariposa-monarch/`, `silvertongue-default/`,
  `dxmmii-patchwork/`, `base/`, `superhero/`, `accessories/`, `kaykit-adventurers/`,
  `tekken5/`, `tekken6/` (incl. `item-definitions.json`, 9,440 names, grepped)
- `mhvnsnt/western-heart` — `customization/parts/tekken5/GLB-MANIFEST.json`
  (80 costume GLBs) + `T5-COSTUME-CONVERSION-2026-10-21.md`
- `mhvnsnt/western-heart` — `customization/PARTS-STATUS-2026-11-02.md` (no
  "megami" mention — predates the megami additions)
- `mhvnsnt/Bannon` — `assets/models/2k26/` (README + `aj_styles/` sample),
  `assets/characters/` (root listing only)
- `mhvnsnt/WWE-2k-repo` — `assets/reference/wwe2k26/` (listing)
- `mhvnsnt/XXXSL` — `builds/gta_batch_1/physics_donors/` (listing)
- `mhvnsnt/physics-playground-pwa` — `docs/build-a-bitch/models/megami/SOURCE.md`
  (Megami / Parvati provenance). Note: the `megami-default-attire-20261108.md`
  doc named inside SOURCE.md was NOT found at
  `docs/build-a-bitch/models/megami/megami-default-attire-20261108.md` — it
  lives in the redress workdir, not the repo.

## NEW usable finds (owner-made / CC0 / commissioned — NOT commercial rips)

### 1. KayKit Adventurers — CC0, 14 separated parts (NEW, was only dir-listed before)
`western-heart/customization/parts/kaykit-adventurers/` — README + MANIFEST
confirm CC0-1.0, separated from the 5 KayKit character GLBs by Blender mesh
extraction, each a self-contained GLB (~3.2 MB, texture embedded):
- **Knight helmet** (`knight-helmet.glb`) — a real helmet part (medieval full
  helm, not a football helmet — reskin/rework needed for league use)
- **Tops x4:** barbarian wrap, knight armor torso, mage robe torso, rogue tunic
- **Bottoms x4:** barbarian leg wraps, knight armored legs, mage robe legs,
  rogue trousers
- **Accessories:** cape, round shield, **spike shield** (HellHounds spiked theme)
- **Hats:** barbarian fur hat, mage wizard hat
- Rogue's hood is fused to the head — NOT separable, not shipped.
- Style is low-poly KayKit house style, not sports kit — tops/bottoms are a
  pattern + fallback, not a jersey/shorts replacement.

### 2. Megami-default — owner-held SmutBase COMMISSION parts (NEW, was not enumerated)
`western-heart/customization/parts/megami-default/` — 6 GLBs, all
`geometry_pending: False` in the parts catalog:
- `roses-bows-garter-belt/roses-bows-garter-belt.glb` (14,450,468 B) — **GARTER BELT**
- `roses-bows-pantie/roses-bows-pantie.glb` (5,285,784 B) — **PANTIE / bikini-bottom pattern**
- `roses-bows-stockings/roses-bows-stockings.glb` (15,813,048 B) — **STOCKINGS (knee/thigh-high sock pattern)**
- `sugar-choker/sugar-choker.glb` (4,089,292 B) — **CHOKER**
- `gauntlets-black/gauntlets-black.glb` (2,187,804 B) — **GAUNTLETS (arm pieces)**
- `flora-hair/flora-hair.glb` (13,456,256 B) — hair
- `customization/parts/megami-hair/megami-hair-angel-afro/megami-hair-angel-afro.glb`
  (81,320,784 B) + `megami-hair-angel-straight/megami-hair-angel-straight.glb`
  (11,606,864 B), with Blender build scripts (`build_afro.py` etc.) that open
  the Parvati commission blend — project-built hair.
- **Provenance (verified in SOURCE.md):** Megami is built from "Parvati
  (SmutBase commission)", landed 2026-10-22, Western Heart `roster/parvati`
  intake; 469-bone GZM rig, clothing as separate modeled geometry. Licence as
  logged in SOURCE.md: "SmutBase intake via Western Heart — see western-heart
  intake records. Licence logged honestly; licence never gates (owner law)."
  So: owner-held commissioned parts, NOT a commercial game rip — usable for
  XXXSL per Marquis's direction, but the licence is "commission", NOT CC0/CC BY.
  Record that honestly in any credits file. Sizes are large (5–15 MB per part)
  — decimate / retopologise before game use.

### 3. Superhero pieces — project-original geometry (NEW, was only dir-listed before)
`western-heart/customization/parts/superhero/` — README states all four pieces
are "original geometry modeled for this project (Blender 4.0, script:
`_superhero-pull/build_pieces.py`) — no third-party mesh data":
- `batgirl/batgirl-domino-mask.glb` (111,304 B) — domino eye mask
- `batgirl/batgirl-gauntlets.glb` (16,600 B) — finned forearm gauntlets
- `spaceghost/spaceghost-cowl-no-ears.glb` (225,824 B) — skull-cap cowl
- `spidergirl/spidergirl-eyes.glb` (3,596 B) — white eye lenses
- Modeled in place at Alisa Bosconovitch / Cyborg X coordinates; re-fit needed
  for other bodies.

## MIXED provenance — derived from commercial game meshes (Marquis to decide)
- **Mariposa-default** (`western-heart/customization/parts/mariposa-default/`):
  MANIFEST says "proprietary; wired Tekken 6 base". `mariposa-hair-original-opt.glb`
  is a reshaped **real T6 hair part** (ponytail + headroses removed); the
  skirt-flare morph reshapes a **real T6 shorts part**; `top-pink-original.png`
  is the original T6 pink butterfly top texture. NOT clean — T6-derived.
- **Silvertongue-default** (`western-heart/customization/parts/silvertongue-default/`):
  `drill-hair-tiara-corsage.glb` (2,600,776 B) + clothing TEXTURES only
  (blouse / jacket / pants / glove / boots / lace PNGs) — no clothing meshes.
  Same T6-derived family as Mariposa (do not assume clean; verify intake).
- **Mariposa-monarch**: texture-only reskin of the T6-derived Mariposa model
  (gold ring belt mentioned in README is texture, not a mesh).

## Checked file by file — CONFIRMED commercial rips, NOT usable
- **Bannon `assets/models/2k26/`**: README states it plainly — "119 GLBs: 80
  character attires across 57 characters + 39 arena pieces, converted from 157
  `.mcd` files pulled from 6 extracted 2K26 CAKs (bakedfile01/02/03/52)".
  Sample `aj_styles/` holds `aj_styles_default.glb` (6,576,148 B) etc. The
  "2k26" label here IS the actual commercial game. NOT usable.
- **Tekken 7** (`western-heart/customization/parts/tekken7/` + catalog): 33
  entries, **hair + facial hair ONLY** (per-character `har`/`fah` GLBs, e.g.
  `ask-har-1p`). Commercial Bandai Namco. No gap parts at all.
- **Tekken 5**: `GLB-MANIFEST.json` lists 80 costume GLBs extracted from
  `TK5DATA1.BIN` (GitHub release `tekken5-costume-glbs-v1`,
  `mhvnsnt/game-reverse-engineering`). Commercial disc extraction. The GLBs
  are in the RELEASE, not the repo tree. NOT usable.
- **Tekken 6**: `item-definitions.json` = 9,440 item NAMES only (helmet 8,
  shoulder 7, sock 8, glove 13, boot 15, belt 3, visor 2 mentions; sleeve 0,
  harness 0, garter 0, cleat 0, mouthguard 0). README: meshes are walled
  behind an undecodable custom-DEFLATE variant — no meshes exist. NOT usable.
- **Def Jam**: catalog claims 1,201 "glb" entries but ALL have
  `geometry_pending: true`; `customization/parts-converted/defjam/` holds ONLY
  `CATALOG.json` — zero mesh files on disk. Confirmed no geometry.
- **DOA4**: the 272 fullbody GLBs claimed in PARTS-STATUS DO exist
  (`teardown/dead-or-alive-4/models/bass-armstrong/converted/` +
  `triangulated/chrone/`, e.g. `bass_cos01_bandana_glasses.glb`) — commercial
  Koei Tecmo full bodies, not separable kit parts. NOT usable.
- **No Mercy**: 303 converted `.obj`/`.glb` body parts exist
  (`customization/parts-converted/no-mercy/body_parts/model_10F6.glb` etc.)
  with manifest labels like "[Body Parts] (Skinny) Chest Front" — commercial
  AKI/N64 rip, tiny meshes (sample 17 verts / 19 faces). NOT usable.
- **WMXIX**: 4,160 index entries; women's parts DO exist as raw game files —
  woman's upper_body 238, lower_body 57, gloves 24, shoes 28, accessories 30
  (incl. Elbow pads), hair 80 — but as raw `.ymg` Yuke's model files
  (e.g. `customization/parts/wmxix/accessories/woman/Elbow/me0_000/l0.ymg`),
  NOT converted GLBs. These ARE the commercial game files. NOT usable as-is.
- **WWE-2k-repo `assets/reference/wwe2k26/`**: bakedfile catalogs
  (`.json.gz` indexes of the commercial archives) only — no meshes.
- **Bannon `assets/characters/`**: per-fighter whole-character dirs
  (root listing only checked) — no separable kit parts identified there.

## Updated HAVE vs NEED per gap part (repos only — open-source pull is separate)

| Gap part | Updated verdict | What closes it / what is still missing |
|---|---|---|
| Arm sleeves | STILL GAP | No sleeve mesh anywhere; T6 names have 0 sleeve mentions. Hand-build tube stands. |
| Knee-high socks | CLOSED (owner-held) | Megami Roses & Bows stockings GLB (Parvati commission). Needs fit + retexture per team. |
| Wrist tape | STILL GAP (as tape) | Wristbands covered (AshLane sweatband/wrap/pad, already known). Tape itself: hand-build. |
| Shoulder pads (spiked + non-spiked) | STILL GAP in repos | T6 names mention shoulder (7) but no meshes. Covered by open-source pull (3DAssets CC0, downloaded). |
| Helmets (all types) | PARTLY CLOSED | KayKit knight helmet (CC0, medieval — rework needed). Football helmet only from open-source pull (Vinish + 3DAssets, downloaded). |
| Jersey / crop top / tank | PARTLY | KayKit 4 tops (CC0, fantasy — pattern/fallback only). No sports jersey mesh in repos. |
| Shorts / pants | PARTLY | KayKit 4 bottoms (CC0) + Megami pantie. No sports shorts mesh in repos; Vinish shorts downloaded. |
| Belts | STILL GAP in repos | T6 names mention belt (3), no meshes. Mariposa "gold ring belt" is texture-only. DeepDown hips belt not downloadable + Standard licence. |
| Harnesses | STILL GAP in repos | T6 names: 0 harness mentions. DeepDown harness set not downloadable + Standard licence. |
| Garters / garter belts | CLOSED (owner-held) | Megami Roses & Bows garter belt GLB (Parvati commission). |
| Leg straps / arm straps | PARTLY | Arm: Megami gauntlets-black + Batgirl gauntlets. Leg straps: still gap (use garter/stockings as base). |
| Lingerie / bikini | PARTLY CLOSED | Megami pantie (bottom) + stockings. Bra/top still gap in repos (Atraxium blocked on Sketchfab auth). |
| Jewelry (choker/necklace/etc.) | CLOSED further | Sugar choker (Megami/Parvati) + 4 AshLane rigged chains + superhero eye lenses. Vinish jewelry downloaded (CC BY 4.0). |
| Gloves | HAVE | AshLane boxing/MMA/opera/street + Batgirl gauntlets + Megami gauntlets-black. WMXIX gloves exist only as raw .ymg (commercial). |
| Boots / cleats | HAVE (one style) | AshLane wrestling boots. Silvertongue boots texture-only. Cleats from open-source pull. |
| Knee / elbow pads | STILL GAP in repos | WMXIX woman's Elbow accessories exist only as raw .ymg (commercial). Covered by open-source pull (3DAssets CC0 pad set, downloaded). |
| Mouthguard | STILL GAP in repos | Covered by open-source pull (3DAssets CC0 mouthguard, downloaded). AlphaGrade not downloadable + no licence. |
| Chin strap | STILL GAP in repos | Covered by open-source pull (Vinish helmet Chin_Strap node, downloaded). |
| Numbers / name decals | STILL GAP | 0 mentions anywhere in repos. In-house PNGs stand. |
| Team badge decals | OWN WORK | Workspace logos stand. |
| Eye black | STILL GAP (mesh) | Face-paint texture route stands (Bannon 12 PNGs). |
| Tattoos | STILL GAP (mesh) | Texture/decal route stands. Catalog lists 99 No Mercy tattoo textures — NOT verified on disk in this pass, commercial ROM source, reference only. |

## Bottom line
- The correction holds up in part: **real usable labeled files DO exist** —
  KayKit CC0 parts (knight helmet, tops, bottoms, spike shield) and the
  Megami/Parvati commission set (garter belt, pantie, stockings, choker,
  gauntlets) were missed by the first hunt because their dirs were listed but
  never opened. Those close socks, garters, and part of lingerie/jewelry/gloves
  without hand-building.
- But the "2k26 / Tekken 7" labels checked file by file are, in the places
  checked, **exactly what the first hunt said**: Bannon `2k26/` is converted
  commercial CAK meshes, Tekken 7 is hair-only commercial rips, Tekken 5/6
  have no usable meshes, Def Jam has no geometry at all. No fan-made
  "2k26"-labeled clothing pieces were found in the paths checked.
- Remaining true hand-build gaps in repos: arm sleeves, wrist tape, belts,
  harnesses, leg straps, numbers/name decals, eye black, tattoos (all as
  meshes); football helmet / shoulder pads / mouthguard / chin strap / knee &
  elbow pads are covered by the open-source pull, not by repos.
- Open item for the parallel worker / follow-up: verify the 99 No Mercy tattoo
  textures (`teardown/wwf-no-mercy/textures/rom/tattoo`) on disk; enumerate
  Bannon `assets/characters/<fighter>/` per-fighter dirs for separable clothing;
  check `XXXSL/fonts/` contents (not enumerated in either hunt).
