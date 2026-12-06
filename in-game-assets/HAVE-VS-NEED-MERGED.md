# XXXSL in-game assets — HAVE vs NEED, merged (Dec 6, 2026)

Merges three verified passes: the open-source pull (25 GLBs on disk), the
repo hunt (all 176 mhvnsnt repos, read-only), and the variation table
(1,755 variations). Nothing here is claimed that is not on disk or in a
verified repo listing. Marquis's correction applied: a "Tekken 7" / "WWE 2k26"
label does NOT by itself mean commercial rip — but file-by-file, every file
actually carrying those labels turned out to be the commercial game itself.
The usable repo finds are NOT labeled Tekken/2K26 (Megami commission,
KayKit CC0, Cape Jones owner-built, AshLane owner-made).

## DOWNLOADED — real files on disk, in `sources/`

| Part | File | Licence | Tris |
|---|---|---|---|
| Football helmet (+ Face_Mask + Chin_Strap nodes) | `sources/vinish-football-helmet/football-helmet.glb` | CC BY 4.0 (Vinish) | — |
| Stadium helmet | `sources/3dassets-stadium-helmet/*.glb` | CC0 (3DAssets.dev API record) | 648 |
| Shoulder pads | `sources/3dassets-shoulder-pads/*.glb` | CC0 | 624 |
| Knee + elbow pad set | `sources/3dassets-knee-elbow-pads/*.glb` | CC0 | 544 |
| Receiver gloves | `sources/3dassets-receiver-gloves/*.glb` | CC0 | 144 |
| Hockey gloves (football-glove pattern base) | `sources/3dassets-hockey-gloves/*.glb` | CC0 | 1,920 |
| Cleats (pair) | `sources/3dassets-cleats/*.glb` | CC0 | 1,200 |
| Mouthguard | `sources/3dassets-mouthguard/*.glb` | CC0 | 204 |
| Shin guards | `sources/3dassets-shin-guards/*.glb` | CC0 | 1,184 |
| Athletic + denim shorts | `sources/vinish-athletic-shorts/*.glb` (2) | CC BY 4.0 | — |
| Jewelry (9 pieces: hoops, pearl drops/necklace, solitaire, sapphire halo, wedding bands, onyx signet, tennis + charm bracelets) | `sources/vinish-jewelry/*.glb` | CC BY 4.0 | — |
| Smartwatches + smart ring | `sources/vinish-smartwatch/*.glb` (4) | CC BY 4.0 | — |
| Fall-arrest harness (strap-routing reference only) | `sources/vinish-fall-arrest-harness/*.glb` | CC BY 4.0 | — |

## USABLE IN MARQUIS'S REPOS (verified paths, not downloaded — clone/pull needed to use)

- **Megami-default** (owner-held SmutBase commission, Parvati source, licence
  "commission" NOT CC — record honestly): garter belt GLB (14.4 MB),
  stockings GLB (15.8 MB → knee-high socks), pantie GLB (5.3 MB),
  Sugar choker GLB (4.1 MB), gauntlets-black GLB (2.2 MB). All need
  fit / retexture / decimation. Provenance:
  `physics-playground-pwa/docs/build-a-bitch/models/megami/SOURCE.md`.
- **KayKit Adventurers, CC0-1.0** (`western-heart/customization/parts/kaykit-adventurers/`):
  14 GLBs — knight helmet, 4 tops, 4 bottoms, cape, round shield, spike
  shield. Fantasy style, not sports kit — rework needed.
- **Cape Jones attire-2** (`cape-jones/3d-assets/attire2-pieces/cj_attire2_pieces.blend`):
  CJ_A2_Belt + 4 pouches, domino mask, cowl, cape, gauntlets, boots, emblem.
  Owner-built, needs refit.
- **AshLane set** (`western-heart/customization/parts/ashlane/`): 5 hair,
  8 gloves, 8 footwear incl. wrestling boots, 7 masks, 2 hoods,
  6 wristbands, 4 rigged chains. Owner-made.
- **Bannon originals** (`Bannon/assets/models/`, 136 GLBs + 28 Tripo):
  whole-body models — parts must be separated before they are kit pieces.
- **Superhero originals** (README: "original geometry modeled for this
  project"): Batgirl domino mask + finned gauntlets, Space Ghost cowl,
  Spider-Girl eye lenses.
- **Decal system mechanism**: Pantera decal library with MANIFEST placement
  data — the mechanism league numbers/badges need. League decal CONTENT
  is still 0 produced.
- **Mixed provenance — Marquis to decide**: Mariposa-default is "wired
  Tekken 6 base" (hair/shorts are reshaped real T6 parts); Silvertongue
  drill-hair/tiara is the same T6-derived family, clothing textures only.

## BLOCKED — needs a live browser / sign-in (all free, none paid)

- **Quaternius Universal Base Characters CC0 + Modular Outfits CC0** —
  itch.io $0 download needs a JS purchase-flow POST; curl gets
  `{"errors":["mismatched token"]}`. Needs a live-browser click.
  **This is the biggest blocker — the kit template depends on this base.**
- **Sketchfab, all 10 CC BY models** — licence + tri counts verified via
  Sketchfab API v3 (Saidrax helmet 34,918; Atraxium Top06 8,326;
  Lingerie01 14,022; Necklace02 330,116 — decimate; Choker02 41,264;
  Celestial Leg Garter; Virtual Pandora sport bra 10,436; danigamer bikini
  3,712; Evan Schimming cleats 50,000; oscarherry3d socks 3,000).
  Download API returns `Authentication credentials were not provided` —
  needs a Sketchfab account / API token in a live browser session.

## NOT FOUND / NOT downloadable — do not use

- DeepDown hips belt + 5-colour harness set: Sketchfab Standard licence
  (not CC), `isDownloadable=false`. AlphaGrade MouthGuard: no licence
  stated, not downloadable (covered instead by the CC0 3DAssets
  mouthguard). Punk Bracelet: Sketchfab Standard, not downloadable.
  ownband wristband: no licence stated, not downloadable (wristbands
  already exist owner-made in AshLane).

## COMMERCIAL — verified file by file, NOT usable

WWE 2K26 game (~119 GB, FitGirl bins, extracted `.cak`, `WWE2K26_x64.exe`);
Bannon `assets/models/2k26/` README: 119 GLBs "converted from 157 .mcd files
pulled from 6 extracted 2K26 CAKs"; Tekken 7 `SK_CH_*` Bandai Namco skeletal
meshes (hair/facial-hair only, 33 entries); Tekken 5: 80 costume GLBs from
TK5DATA1.BIN disc; Tekken 6: 9,440 item NAMES only, meshes walled behind
undecodable DEFLATE; Def Jam: 2,624 entries, 100% pending, zero meshes;
DOA4: 272 fullbody GLBs, commercial; No Mercy: 303 converted parts, tiny AKI
rips; WMXIX: 2,690-part catalog, `glb: null` for all, women's parts exist
only as raw commercial `.ymg` files (`blocked_ymg_decode`).
**No fan-made "2k26"-labeled clothing piece was found in any repo.**

## STILL GENUINELY GAP (nothing in repos, nothing downloadable yet)

Arm sleeves, wrist tape, harness (usable source), leg straps, arm straps,
numbers / name / badge decal CONTENT (mechanism exists via Pantera, content
is 0), eye black, tattoos, football-cut jersey master, bra / bikini top
(Sketchfab blocked), thong, pasties / c-string, uniform + casual separates.
Chin strap + visor / facemask are covered by the downloaded Vinish helmet
(Face_Mask + Chin_Strap nodes) and the 3DAssets stadium helmet.
Knee-high socks, garters, lingerie bottoms, choker: CLOSED by Megami repo
files (need fit/decimation, not hand-build from zero).

## Per-part verdict counts (repo hunt, 35 gap parts)

15 of 35 have some usable file in Marquis's repos (6 as the part itself,
9 partial/substitute); 20 still have genuinely nothing. Of the 429
variation-table rows marked REPO-HUNT PENDING, the hunt closes: knee-high
socks, garters, lingerie bottoms, choker (Megami); belt (Cape Jones);
helmets / tops / bottoms partly (KayKit, fantasy style). Still pending
after the hunt: arm sleeves, wrist tape, decals content, eye black,
tattoos, harness, leg/arm straps, thong, pasties, c-string.

## Build order (updated)

1. **San Antonio Stars proof (Jill Valentine)** — DONE as a parts assembly
   (see `san-antonio-stars/`): real downloaded parts, Stars colors, .glb
   export, Godot import test. Fitting to a body waits on the Quaternius
   base (blocked, live browser needed); the proof uses a grey stand-in
   mannequin for scale/placement only, labeled as such.
2. Cairo Sphinxes next (Ana Amari), same template.
3. Then the rest, team by team — recolour materials/textures only where
   the part is the same, new mesh only where the style actually differs.
4. Decal pass (numbers/names/badges) once the Pantera mechanism is
   adapted to league content — content is 0, this is in-house texture work.
5. Lingerie levels L1–L4 are being made in parallel as 2D references by
   another job; the 3D versions of those parts follow the same pull order
   (Megami pantie/garter/stockings are the repo base for them).
