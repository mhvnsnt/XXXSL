# XXXSL — Attire System Build Report (2026-12-08)

Scope executed: attire sets for every girl whose file is in hand — the 5 fixed intake girls (Mandy, Lucia-hobossy, Vicki, Lucia-Sk1p, Valentina), the pilot, the 12 newly landed (Mei, Frieren, Midna, Laura, Marisa, Menat, Katarin, Yennefer, Gerudo ×5, Master Raven, Caldreth, Lilith), plus **Roku (gifdoozer)** added as the exemplar of the 2026-12-08 piece-library rule. **23 girls total.**

Deliverables landed on repo main (`mhvnsnt/XXXSL`):
- `builds/siren_league_game/league/data/attires/<slug>.json` — one attire set per girl, committed per girl (series 1: attire data; series 2: piece library + reskins), plus `index.json`.
- `builds/siren_league_game/league/data/attires/renders/` — proof sheets for Mei, Laura, Frieren.
- Verified all-layers attire GLBs live in the local project `models/attires/<slug>_attires.glb` (geometry + rig; textures stay in the repo source packages — the GLBs run 1.3–88 MB and go up via the binaries-pieces route, not text pushes).

## The piece-library rule (boss, 2026-12-08) — how it is encoded

A model's OWN wardrobe pieces are first-class bases: every piece in her file already fits her, so each is registered in her `piece_library` in two forms:

1. **ORIGINAL** — `original: {source: "original", selectable: true}`, kept exactly as authored, never modified. Her attires also carry `"source": "original"`.
2. **RESKINS** — for every reskin-eligible piece (source/bikini kinds; accessory-set metals/jewellery stay original-only) on a team-assigned girl, two variants:
   - `<piece>__reskin_team` — `source: "reskin-of-<piece>"`, kind `team_kit_reskin`, with the full kit reference (kit dir, primary/numbers/trim): same fitted mesh, materials reskinned to team colours with wordmark/number decals per the kits-logos piece library.
   - `<piece>__reskin_alt` — second version in the kit alt colourway (Florida's P2 blue `#2456C8` where defined; palette swap elsewhere).
   Attire-level twins are in `reskin_attires[]` (`source: "reskin-of-<attire>"`, listing the reskinned piece ids), so a whole original set can be selected in team form in one pick.

Everything stays selectable: her originals, her reskins, the shared team uniform set (with her PER_PLAYER_IDENTITY variation), and accessories. Unassigned girls carry `reskin_status: "pending team assignment"` — originals selectable now; reskins generate from the library on assignment. Totals across the 23 girls: **59 original attires, 304 original pieces, 406 reskin variants, 40 reskin attires.**

**Roku (exemplar).** Her accessory wardrobe (choker, earrings, heels, piercings, thigh/wrist pieces — SURFACE_DEFORM-driven so they track her 1,144 body dials) is registered as originals. The boss-named wardrobe sets (bikini, bunny, sailor, shibari, pants) are **not meshes in the gifdoozer file in hand** — verified against the file's 64-object inventory (INTAKE_INSPECTION.md §6); they are registered as `pending_*` piece-library entries with status `named_by_boss_not_in_file`, so each drops in as original + reskins the moment the wardrobe package lands. Roku is CC BY-NC-ND → data only, and her team assignment is an open boss call, so her reskins are doubly pending (licence + assignment).

## Method

- **Inspections**: every source blend dumped headless (Blender 5.0.1) — object inventory + body measurements (horizontal section hulls of her own body mesh; sanity-filtered, implausible tapes nulled with a note). Every object name in every layer set is asserted against the dump at generation time. Roku's dump was converted from the verified 2026-12-06 intake inspection (her 1.24 GB unpacked blend OOM-kills a live load on this box; the intake note documents the same limit).
- **D0 default** = bare body + hair (+ tattoos where present), everything else off — per the league rule; no girl in this pass is on Carolina Clothed's (the clothed-default exception). Bikini is its own attire from her own bikini layer where she has one, else flagged `missing_from_source` for the kit build.
- **Uniform**: team kit reference + her deterministic variation (sha256-seeded by slug, unique within team) across the PER_PLAYER_IDENTITY axes (top/bottom style, pads, arm sleeve, gloves, wrist tape, elbow pads, helmet, visor, mouthpiece, accessories, face paint). Kit geometry is fitted per girl — lofted from her own mesh cross-sections, never uniform scaling. San Antonio Stars v2 noted as style reference only (boss found it oversized/over-covered; these fits are body-fitted).
- **Exports**: per-girl all-layers GLB (widgets/props/orphans/alternate bodies/physics cages stripped, unreferenced armatures dropped), morphs embedded when her body carries ≤150 shape keys, otherwise geometry+rig only with the dial layer preserved in her source package. Each GLB verified by re-import: node names diffed against the attire JSON layer lists.
- **Proof renders**: Cycles, one panel per process (the box OOMs otherwise), textures downscaled in-session only. Uniform panel = the lofted proof build in her team colours + her variation. Known proof-build limits: loft follows her file's saved pose (Laura's raised-arms pose widens the jersey shoulders); Frieren's MMD toon material chains evaluate black in Cycles, so her panels use an in-session flat override with her own diffuse textures (her hair texture file is external to the package and missing, so her hair renders in the fallback tone); production kit meshes come from the kit pipeline, not this loft.

## Per-girl results

| Girl | Team | Source attires | Bikini | Pieces | Reskins | Reskin sets | Export | Uniform variation |
|---|---|---|---|---|---|---|---|---|
| Mei | Cairo Sphinxes | 5 | own layer | 31 | 62 | 5 | verified 40/40 | tied-up shirt/short tights, full pads, speed helmet |
| Laura Matsuda | Florida Fighters | 6 | own layer | 28 | 44 | 5 | verified 36/36 | long sleeve/shorts, lineman helmet |
| Yennefer | Salem Witches | 15 | missing (lingerie sets only) | 71 | 126 | 14 | verified 78/78 | short sleeve/leggings, full pads |
| Marisa | Florida Fighters | 2 | missing | 13 | 26 | 2 | verified 23/23 | short sleeve/shorts |
| Menat | Florida Fighters | 2 | missing | 13 | 22 | 1 | **data-only (ND)** | long sleeve/shorts |
| Master Raven | Florida Fighters | 7 | own layer | 29 | 40 | 5 | **data-only (ND)** | short sleeve/shorts, speed helmet |
| Frieren | Sleepy Hollow Mythics | 2 | missing | 7 | 10 | 1 | verified 14/14 | pads only/short tights |
| Midna (imp) | Sleepy Hollow Mythics | 1 | missing | 4 | 8 | 1 | verified 15/15 | crop top/leggings |
| Savera (Gerudo 1) | Sleepy Hollow Mythics | 1 | missing | 12 | 24 | 1 | verified 18/18 | standard jersey/short tights, full pads |
| Tamira (Gerudo 2) | Sleepy Hollow Mythics | 1 | missing | 5 | 10 | 1 | verified 11/11 | tied-up shirt/shorts, full pads |
| Gerudo 3 | Sleepy Hollow Mythics | 1 | missing | 4 | 8 | 1 | verified 10/10 | pads only/leggings |
| Gerudo 4 | Sleepy Hollow Mythics | 1 | missing | 4 | 8 | 1 | verified 10/10 | crop top/shorts |
| Gerudo 5 | Sleepy Hollow Mythics | 1 | missing | 4 | 8 | 1 | verified 10/10 | long sleeve/short tights |
| Caldreth | Sleepy Hollow Mythics | 1 | missing | 5 | 10 | 1 | **data-only (SFM)** | long sleeve/leggings |
| Mandy | unassigned | 2 | own layer | 12 | pending | 0 | verified 18/18 | on assignment |
| Vicki | unassigned | 2 | own layer | 14 | pending | 0 | verified 20/20 | on assignment |
| Lucia (hobossy) | unassigned | 1 | missing | 6 | pending | 0 | verified 20/20 | on assignment |
| Lucia (Sk1p) | unassigned | 2 | own layer | 7 | pending | 0 | verified 11/11 | on assignment |
| Valentina | unassigned | 2 | missing | 5 | pending | 0 | verified 11/16* | on assignment |
| Katarin | unassigned | 2 | missing | 15 | pending | 0 | verified 17/17 | on assignment |
| Lilith (Vana3D) | unassigned | 1 | missing | 8 | pending | 0 | verified 15/15 | on assignment |
| Roku (gifdoozer) | unassigned | 1 (accessory wardrobe) | missing | 7 + 5 pending | pending | 0 | **data-only (ND)** | on assignment |
| Pilot | unassigned | 0 | missing (painted-on) | 0 | pending | 0 | GLB verified by import | on assignment |

\* Valentina 11/16: the 5 missing layers are her curve-hair objects — glTF cannot carry curves; card-twin hair already exists in her verified D0 export from the defect-study lane.

## What's missing / held, per cause

- **No bikini layer in source** (kit build owed): Lucia-hobossy, Valentina, Katarin, Frieren, Midna, Marisa, Menat, Yennefer (15 sets, none swim), Gerudo ×5, Caldreth, Lilith, Roku, Pilot. Mandy's own bikini is the league bikini-uniform base pattern (OctoStash), so the kit-build bikini pattern already has its fitted exemplar.
- **ND licence — data only, ship-blocked** (Menat, Master Raven, Roku): attire data + reskin data built; no exports, no renders; maker permission required before any ship use.
- **Caldreth — SFM format**: layer sets are material groups on the MDL; Crowbar/SMD → Blender conversion required before exports/renders. Two skin variants (pale/dark) recorded in her data.
- **Class B anatomy** (Gerudo ×5, Lilith): clothes separate over complete bodies but no genital anatomy in file — gens component build required before nude use; D0 data stands.
- **Midna**: imp form only — Twili true form is a separate source still owed.
- **Marisa texture gap**: ~30 referenced `esf017_*.tga` maps missing from her texture pack — re-pull owed (her renders use base-material colours until then). — **CORRECTED 2026-12-08: no gap. All 26 esf017 maps are in her texture pack and resolve on disk (verified by headless datablock dump + archive listing); no re-pull owed. See D0_CHECKS.md.**
- **Unassigned girls** (Mandy, Vicki, Lucia ×2, Valentina, Katarin, Lilith, Roku, Pilot): D0 + source attires + bikini (where present) built; uniform + reskins generate on assignment — the data model makes that a pure generation step, no re-inspection needed.
- **Heavy GLBs**: Yennefer 88 MB, Lucia-hobossy 52 MB, Lucia-Sk1p 35 MB (morphs-off exports still carry dense geometry) — the known optimization pass (decimation/LOD) is owed before engine load targets are met; the 5 fixed intake girls' GLBs from the defect-study lane remain the in-engine set.

## Plan for girls whose files are not in hand yet

Same pipeline, no new tooling: (1) on file arrival, run `inspect_girl.py` → dump; (2) add her curated config (body/hair/attire layers from the dump) to `gen_attires.py`; (3) generator emits D0 + source attires + bikini status + piece library + originals/reskins + uniform variation, with all names asserted; (4) export + verify GLB; (5) per-girl commit. Queues this feeds from: the 179 boss-disk girls (one copy run from the boss's machine unblocks the bulk), the Sketchfab 37 queue, SmutBase Batch D (10), RenderHub (33 + Dani Vega), DeviantArt (16) — see ACQUISITION_INVENTORY.md and `fetch-queues/`. Girls already signed but not yet in hand (e.g. Tsukushi — a foreign-lane `tsukushi.json` stub already sits in the local attires dir) slot into the same flow when their files land.

## Ranked next steps

1. **Boss decisions that unlock generation**: team assignments for the 8 unassigned girls (uniforms + 100+ reskins are one command away each) and Roku's team + ND permission asks (Roku, Menat, Master Raven).
2. **Kit-build bikinis** for the 15 flagged girls, patterned on the OctoStash Mandy bikini base — closes the last missing attire class for girls already in hand.
3. **Reskin materialization**: turn the 406 reskin data entries into actual reskinned materials (team colourways + wordmark/number decals from the kits-logos library) on the verified GLBs, Mei and Laura first (both have full proof sheets).
4. **GLB optimization pass** (Yennefer/Lucia-hobossy/Lucia-Sk1p first) so attire GLBs meet engine load targets, then wire `attires/*.json` into the game's locker/attire picker (data format is final).
5. **Caldreth SFM conversion** (Crowbar/SMD) and **Marisa texture re-pull** — two small unblocks that complete the landed-12 set.
