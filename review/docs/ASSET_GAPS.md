# ASSET GAPS — full audit (asset-completion job, 2026-12-03)

Every team × every layer × gear × venues, marked **ON DISK** / **BUILDABLE** (from on-disk sources, pipeline proven) / **GETTABLE** (free CC0/open, route proven) / **MISSING** (named — nothing silently skipped).
Specs: UNIFORM_WARDROBE.md (12 teams × 4 layers), UNIFORMS_FULL.md (144 kit designs), DISPLAY_AND_DEFAULTS.md (layer stack; Carolina Clothed's exception).

## Counts — before → after this job

| Thing | Before | After |
|---|---|---|
| Teams with a produced HOME sports kit (texture set) | 2 of 12 (Alphas, HellHounds) | **12 of 12** |
| Teams with a produced bikini base layer (b) | 2 of 12 | **11 of 12** (Carolina = team rule, see below) |
| Kit designs produced of the 144 specced | 12 (2 teams × 6 roles were specced-produced as home only — effectively 2 home sets) | **12 home basketball sets** (1 per team) |
| Kenney CC0 venue packs on disk | 0 | **1** (City Kit Roads — 95 GLB models, wired into the Godot project) |
| Venue asset folders wired | 0 | **3** (Godot assets/, builds/venue_assets/, league_venue note in FiveM pack + game disk) |
| Teams with an approved alpha logo | 9 of 12 | 9 of 12 (unchanged — 4 franchise teams still have none) |

## 1. Kits by team × layer

Legend: ✅ ON DISK (produced) · 🔨 BUILDABLE · ⬇ GETTABLE · ❌ MISSING

| Team (slot) | (a) Sports HOME | (a) Away/Alt/Throwback/Rush/Special | (a) Football-cut set | (b) Bikini base | (c) Casual/lingerie set | (d) Nude-default accessories |
|---|---|---|---|---|---|---|
| Atlanta Alphas (a) | ✅ batch 1 | 🔨 same masters, same pipeline | ❌ no football master | ✅ batch 1 | 🔨 sources on disk | 🔨 accs slots on disk |
| HellHounds (b) | ✅ batch 1 | 🔨 | ❌ | ✅ batch 1 | 🔨 | 🔨 |
| Sleepy Hollow Mythics (c) | ✅ batch 2 | 🔨 | ❌ | ✅ batch 2 | 🔨 | 🔨 |
| Carolina Clothed's (d) | ✅ batch 2 (jersey only) | 🔨 (their 6 roles = warm-up/sideline sets) | ❌ | ❌ **full-coverage swim set — no mesh exists** | 🔨 (pajamas/casual are their home layer) | ⛔ team rule: NO nude layer |
| The Cutters (e) | ✅ batch 2 | 🔨 | ❌ | ✅ batch 2 | 🔨 | 🔨 |
| Portland Goths (f) | ✅ batch 2 | 🔨 | ❌ | ✅ batch 2 | 🔨 | 🔨 |
| Salem Witches (g) | ✅ batch 2 | 🔨 | ❌ | ✅ batch 2 | 🔨 | 🔨 |
| Jersey Cheerleaders (h) | ✅ batch 2 | 🔨 | ❌ | ✅ batch 2 | 🔨 (+ 2 owned cheerleader outfits as sources) | 🔨 |
| Overwatch (i) | ✅ batch 2 | 🔨 | ❌ | ✅ batch 2 | 🔨 | 🔨 |
| DOA (j) | ✅ batch 2 | 🔨 | ❌ | ✅ batch 2 | 🔨 | 🔨 |
| Resident Evil (k) | ✅ batch 2 | 🔨 | ❌ | ✅ batch 2 | 🔨 | 🔨 |
| Fighting-Game (l) | ✅ batch 2 | 🔨 | ❌ | ✅ batch 2 | 🔨 | 🔨 |

Notes on the non-✅ cells:
- **Away/Alt/Throwback/Color Rush/Special (60 basketball designs):** BUILDABLE — the batch-1/2 pipeline recolors the same two masters into any palette in UNIFORMS_FULL.md; not yet produced because home sets were the gap the boss named. One production run per role closes them.
- **Football-cut sets (72 designs):** the owned jersey master is a **basketball-cut** jersey. No football-cut master texture exists on disk → football kits stay spec-only until a football master is sourced. Named MISSING source: *football-cut jersey master texture*.
- **Layer (c) casual/lingerie:** per-team recolor sets not yet produced; sources ON DISK for every team — Recolored_Lingerie_MP_Female.zip, Sports_Tracksuit_MP_Female.rar, Tracksuit_Adidas_MP_Female.rar, Gymnastic_MP_Female_Aurora.rar, Tip_Garter_MP_Female.zip, Cheerleader_Outfit_Jazlyn13.zip, Cheerleader_ViperCouture.rar, Weazel_News_Clothing.zip, SCDressy packs, Mai-Shiranui-V-Dress_addon.rar. Same recolor pipeline applies (texture-level). BUILDABLE.
- **Layer (d) nude-default accessory sets:** specced per team in UNIFORM_WARDROBE.md (spiked collar/pads for HellHounds, moon pendant + hat for Salem, etc.). The bikini pack ships accessory (accs) texture slots — team-colored recolors of those slots are BUILDABLE; the sets are not yet produced as per-team files.
- **Carolina (b):** the owned bikini pack contains **only bikini tops + accessories — no one-piece/full-coverage swimsuit mesh anywhere on disk.** Carolina's full-coverage swim set is MISSING by name; per the team rule it is NOT substituted with the bikini.

## 2. Gear (per team identity)

Filename-verified across downloads/ and the GTA batch on 2026-12-03:

| Gear | Status |
|---|---|
| Helmets (incl. the clear-visor LFL-style helmet in the design spec) | ❌ **MISSING — no helmet or visor model/texture file exists on disk.** Design specced (UNIFORMS_FULL.md); no source asset owned. |
| Shoulder pads (incl. HellHounds spiked pads) | ❌ **MISSING as models** — design language specced (spikes + bones); no pad mesh on disk. |
| Gloves (incl. studded-knuckle) | ❌ **MISSING** — no glove file on disk. |
| Boots / cleats | ❌ **MISSING as league assets** — no team boot file on disk (stock in-game footwear only). |

Gear is the biggest honest hole in the wardrobe: the kit *textures* are done, the hard gear has no owned source models yet. First routes to close it: a free/CC0 helmet+pad model hunt (same standard as the model hunts), or FiveM-ready gear packs from the usual mod sources — neither pulled yet, so all four stay MISSING here, named, not papered over.

## 3. Venues

| Venue | Godot game | FiveM |
|---|---|---|
| Street football field | ✅ Kenney City Kit (Roads) ON DISK + wired (assets/venue_kenney/) — roads, barriers, cones, lamps | ✅ Rooftop Eclipse Tower MLO owned — files extracted on the boss's PC (OpenIV, by design) |
| Basketball court / arena | ⬇ GETTABLE — Kenney Building Kit (shell) + Furniture Kit (interiors) | ❌ MISSING dedicated court interior set |
| Wrestling ring / arena | ⬇ GETTABLE — Kenney Mini Arena (bowl + banners); ring itself ❌ no model on disk | ❌ MISSING ring model set |
| Pool (swimming) | ❌ MISSING — no Kenney 3D pool pack exists; deck buildable from Building/Furniture pieces + engine water (partial) | ❌ MISSING |
| Track | ⬇ GETTABLE — Kenney Racing Kit (track pieces) | ❌ MISSING |
| Themed dressing | ⬇ GETTABLE — Graveyard Kit (Salem/Mythics), Nature Kit, City Kit Commercial/Suburban/Industrial, Prototype Kit | — |

Kenney route (proven with Roads): pack page at kenney.nl/assets/<slug>; the zip is hotlink-protected and downloads when the asset page is sent as Referer. All packs CC0.

## 4. Other named gaps (carried, not hidden)

- **Logos — Overwatch, DOA, Resident Evil, Fighting-Game:** no primary logo and no alpha cutout exist for these 4 teams (the other 8 + HellHounds variants = 9 alpha files, logos/ALPHA_LOG.md). Their kits ship without a decal mock for this reason.
- **Per-girl names/numbers on jerseys:** wait on the boss's stats decisions (STATS_SYSTEM open items) — the decal/art pass that replaces the masters' baked placeholder art (Clippers-style script, "LEONARD", number 2, brand marks) does wordmarks + names + numbers in one pass.
- **Celebration .ycd clips:** not produced — the retarget pipeline (wh-mocap-viewer throw pairs + CMU shelf) is the named route; AnimMap drop-in points already exist in the FiveM pack.
- **Ped packs:** only Rosa Delgado's pack is built (builds/rosa_ped/); the other girls' add-on ped packs are not built yet.
- **Dani Vega:** NOT OWNED (fan-made model, no source landed) — roster gap, unchanged by this job.

## Final MISSING list (by name)

1. Football-cut jersey master texture (blocks all 72 football kit designs)
2. Carolina Clothed's full-coverage one-piece swim set (no mesh in any owned pack)
3. Helmet models incl. clear-visor variant (all teams)
4. Shoulder pad models incl. HellHounds spiked pads
5. Glove models incl. studded-knuckle variant
6. League boot/cleat models
7. Wrestling ring model (Godot + FiveM)
8. Pool model set (Godot + FiveM)
9. Basketball-court interior set (FiveM form)
10. Track set (FiveM form)
11. Primary logos + alpha cutouts: Overwatch, DOA, Resident Evil, Fighting-Game
12. Per-girl jersey names/numbers (blocked on the boss's stats decisions, not on assets)
13. Celebration animation clips (.ycd retarget pass)
14. Add-on ped packs for every girl except Rosa Delgado
15. Dani Vega (model not owned)
