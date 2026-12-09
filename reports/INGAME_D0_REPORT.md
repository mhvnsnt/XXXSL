# XXXSL — In-Game D0 Renders Report (2026-12-08)

Boss's order: "Show all rendered from in game at default attire" (10:50), plus adds
She-Hulk #18, Power Girl #19, Anemi #20, Mukta #21, Helen Parr #22.

Method: Godot 4.7.2 (project `~/workspace/xxxsl-game/siren_league_game/`), each girl's
BODY GLB loaded as-is into a neutral stage (dark backdrop, key + fill light, floor),
camera framed on her own AABB, front-on capture at 800×1200. Body GLBs carry body +
hair only (clothing lives in the separate `models/attires/` GLBs), so as-loaded ==
D0 default attire (bare body + hair + tattoos). Runner: `shoot_d0.gd` in the project
root (kept alongside `shoot_showcase.gd`). One Godot process per girl — combined runs
and editor imports of the big GLBs OOM-kill on this 6 GB box, which is itself one of
the findings below.

Captures: `~/workspace/xxxsl-review/signings2/ingame-d0-<slug>.png`
Contact sheet: `~/workspace/xxxsl-review/signings2/ingame-d0-contact-sheet.png` (9 girls)

## CAPTURED — D0 correct (2)

| Girl | File | Notes |
|---|---|---|
| Frieren | ingame-d0-frieren.png | Bare body, full hair set, clean. Skin pale/flat as exported. |
| Lucia (Sk1p) | ingame-d0-lucia-sk1p.png | Bare body, ponytail hair, textured skin. Slight wet sheen in-engine. |

## CAPTURED — with DEFECTS (7) — captured as she is; defects are the wiring lane's punch list

| Girl | File | Defect |
|---|---|---|
| Midna (imp) | ingame-d0-midna.png | Materials broken: body renders saturated red / white split instead of her grey-blue imp skin; hair renders yellow instead of orange; eyes white/closed. Shape, bare state and hair pieces are right; the texture/material mapping is not. (Her GLB also shipped without its external textures in `models/` — the missing `midna_*.png` files + import artifacts were recovered from a scratch import and copied into the project as part of this run.) |
| Laura Matsuda | ingame-d0-laura.png | SEVERE: torso does not render at all — floating head, arms and legs only, all in a glossy dark-red material instead of skin; hair renders untextured white. Her in-engine D0 is broken, not just unpolished. |
| Marisa | ingame-d0-marisa.png | Head/face renders black with glowing red/blue eyes and red lips; hair untextured white. Originally attributed to a file gap (~30 missing `esf017_*.tga` maps) — **that attribution is withdrawn 2026-12-08: all 26 esf017 maps are present in her download and resolve on disk (verified), so the black-face defect is an export/import-side texture-carrying problem, not missing source maps. Re-diagnosis owed by the wiring lane.** Body renders bare and muscular as expected. (Capture note: her skinned-mesh AABBs are degenerate, ~0.01 units; the capture used a human-scale fallback frame — the skeleton renders her at full size.) |
| Katarin | ingame-d0-katarin.png | Skin renders chalk-white, effectively untextured in-engine; gens area renders as a flat black triangle. Hair present and dark. |
| Lucia (hobossy) | ingame-d0-lucia-hobossy.png | Skin covered in dark speckle/pockmark artifacts (the shared hobossy DAZ base — a droplet normal map in her imports is the prime suspect); gens renders as a flat pink untextured triangle; framing loose (hair-card AABB). |
| Mandy | ingame-d0-mandy.png | Same shared-base defects as Lucia (hobossy): speckle/pockmark skin artifacts, flat pink gens triangle. Hair renders (long, black). |
| Vicki | ingame-d0-vicki.png | Same shared-base defects: speckle artifacts, flat pink gens triangle. Tattoos ARE present and correct (chest, abdomen, thighs) — D0 tattoo rule satisfied. |

Pattern worth the wiring lane's attention: every DAZ-base girl's gens mesh renders as
a flat untextured triangle (pink on the hobossy base, black on Katarin), and the whole
hobossy base family shares the speckle artifact. One material fix likely clears several girls.

## NOT CAPTURED — body GLB is in the project but could not be loaded/imported on this box (3)

| Girl | State |
|---|---|
| Mei | `models/mei.glb` (57 MB) was never imported (no `.glb.import`, no `.scn`). Editor import OOM-killed twice (exit 137), including in a minimal scratch project. NOT IN ENGINE in practice. |
| Menat | `models/menat.glb` (143 MB) has a stale `.glb.import` but no imported scene. Editor import OOM-killed, same as Mei. ND flag on her stands. |
| Valentina | Imported `.scn` exists, but the runtime capture OOM-killed in 5 separate attempts (300 MB GLB + 8 K wet-skin textures vs the 6 GB box, worse under parallel-lane load). An older showcase capture exists (`showcase_shots/valentina.png`, 2026-12-08 00:13) but predates today's GLB state and was NOT re-verified — not passed off as current. She needs the GLB optimization already owed (texture downsizing) before she can be captured or played on this hardware. |

## NOT IN ENGINE YET — no body GLB in the project (5 of the original 17)

| Girl | State |
|---|---|
| Yennefer | Attires GLB + attire data only; no body GLB. |
| Caldreth | No body GLB in project (SFM→Blender conversion also still owed). |
| Shadowheart | No body GLB in project (her file is in the repo/acquisition, not the game project). |
| Tsukushi | No body GLB in project. |
| Roku (gifdoozer) | No body GLB in project. ND flag: wires/plays locally, ship-blocked pending maker permission. |

## ADDS #18–#22

| # | Girl | State |
|---|---|---|
| 18 | She-Hulk | FILE IN HAND: `shehulk.7z` (693 MB) landed and extracted to `~/workspace/xxxsl-acquisition/she-hulk/shehulk.blend` (1.97 GB). First-pass inventory from the file itself: a DAZ Genesis 8 Female build (Diffeomorphic import; source `.duf` paths inside), with outfit suit/gloves/boots, bikini and accessories as separate objects over the G8F body. Full Blender D0 inspection (2 GB blend) + engine import still owed → NOT IN ENGINE YET, no capture. |
| 19 | Power Girl | FILE IN HAND + INSPECTED: `PowerGirl.blend` (418 MB) in `~/workspace/browser_downloads/sess-3001141979/`. Blender inventory: body mesh `JessieBod` (18.5 k verts, 11 shape keys) fully separate from every outfit piece (leotard, bikini set, workout set, cape, boots all own objects); a genital rig is present (Pussy / PussyHole / PussyMajor control bones on the `Karen` armature) → bare body + anatomy PASS at inventory level. Engine import owed → NOT IN ENGINE YET, no capture. |
| 20 | Anemi | AWAITING FILE — RenderHub download had not landed by the final check (12:53). |
| 21 | Mukta | AWAITING FILE — same RenderHub run, not landed by the final check. |
| 22 | Helen Parr | FILE IN HAND: SFMLab item 96828, seven RAR versions landed; v1.5b extracted to `~/workspace/xxxsl-acquisition/helen-parr/`. SFM pack (MDL/VVD/VTX + VTF) with a dedicated body texture (`Helen_Body_dif.vtf`) and body MDL separate from suit/lingerie/swimsuit materials — a nude body material exists in the pack. SFM→Blender conversion NOT run (no MDL decompiler in the toolbox; Crowbar is Windows-only, no Wine on this box) → D0 geometry check + import owed → NOT IN ENGINE YET, no capture. |

## Counts

- Original 17: **9 captured** (2 clean, 7 with defects), **3 blocked** on import/load OOM, **5 not in engine**.
- Adds: 2 files in hand + inspected at inventory level (She-Hulk, Power Girl), 1 file in hand pending conversion (Helen Parr), 2 awaiting file (Anemi, Mukta).
- Side effects in the project from this run: `shoot_d0.gd` capture runner added;
  Midna's missing external textures and import artifacts recovered into `models/` +
  `.godot/imported/` (her GLB now loads in-engine — proven by her capture).
