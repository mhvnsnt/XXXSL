# XXXSL Template Picture Pack + Not-In-Repo Inventory (2026-12-11)

Source: `~/workspace/xxxsl-templates/TEMPLATE_REGISTRY.json` — 780 templates, 363 pictured.
Sheets built by `build_sheets.py`, inspected by eye. Name + slot + FREE/PAID? + in-repo/local-only under every picture.
No repo push by this lane; `pairs.txt`/`msg.txt` staged for parent landing.

## Sheets (363 pictured entries shown)
- Bodies 28 — `sheets/bodies.jpg`
- Faces 15 — `sheets/faces.jpg`
- Clothing 12 — `sheets/clothing.jpg`
- Parts 72 — `sheets/parts_01.jpg`, `sheets/parts_02.jpg`
- Hair 43 — `sheets/hair_01.jpg`, `sheets/hair_02.jpg`
- Makeup/Nails/Face Paint 77 — `sheets/makeup_nails_facepaint_01..03.jpg`
- Accessories 49 — `sheets/accessories_01.jpg`, `sheets/accessories_02.jpg`
- Footwear/Pads/Gloves 49 — `sheets/footwear_pads_gloves_01.jpg`, `sheets/footwear_pads_gloves_02.jpg`
- Bonus: Components 14 `sheets/components.jpg`, Extras/Tattoos 4 `sheets/extras_tattoos.jpg`

417 templates have no picture in the registry (parts 283, footwear 38, clothing 36, bodies 20, components 11, hair 11, accessories 7, extras 7, makeup 4) — they cannot be shown until pictured.

## Picture honesty (inspected, do not oversell)
- Registry pictures are often NOT portraits of the named thing: bodies mostly eyelash/texture maps, Dani parts/clothing an eye texture, faces 13 morph profiles share one Mandy face crop, Master Raven parts share one full-body shot (25 uses), She-Hulk boots shot reused 12x, Dani eye 10x.
- Sheets flag these `PIC=texture/shared` / `PIC=shared crop` in orange. 11 entries swapped to real captures (Genesis seven live fronts, Eirie live, Dani D0, Dani+Alexa attire, G9 morphlib dial).
- Roku clothing source preview is explicit; sheet shows a withheld placeholder, registry path retained in JSON.
- Hair sheet includes struck below-floor MakeHuman/cartoon styles (quality gate Dec 11) because they are in the registry; they are labelled local only and must not be presented as quality/in-game.
- Accessories/footwear pictures are real product shots and read correctly.

## Everything still NOT in repo (local only), with sizes
Registry snapshot head 07efb1f5, updated for today's parent landings (hub/env/G9 178fcb92, template+everything registries 2b533a4e):
**315 registry templates not in repo at their game-tree path.**

### 1. Bodies — 26 GLBs, 3,034,934,477 B (~3.03 GB) in `xxxsl-game/siren_league_game/models/`
Vicki Std 332,086,356 · Lucia Hobossy 301,023,904 · Valentina 300,838,384 · Vicki 273,325,144 · Mandy 271,370,932 · Katarin Baked 261,036,256 · Katarin 252,814,668 · Shadowheart 214,150,157 · Menat 142,720,284 · Creator Pilot Eirie 91,510,964 · Eirie Baked 71,895,360 · Mukta Baked 63,002,564 · Meena Baked 62,035,564 · Eirie 56,021,736 · Mukta 47,954,652 · Meena 46,987,664 · Nanami Baked 46,000,404 · Arzu Baked 37,858,532 · Nanami 30,952,504 · Anemi Baked 26,229,972 · Gymbo-Bodybuilder Baked 25,305,400 · Gymbo-Fantasy Baked 25,305,384 · Arzu 22,810,628 · Anemi 11,182,092 · Gymbo-Bodybuilder 10,257,488 · Gymbo-Fantasy 10,257,484.
Caution: baked/base duplicates of live versions already in repo; some may already exist chunked under `binaries-pieces/` (registry only checked game-tree path). Land selectively via plumb_big, not blindly raw. Pairs staged: `xxxsl-templates/pairs-big.txt` (30 incl. now-landed G9 four).
Already landed today, no longer missing: Adya/Gina/Yasmin G9 + Genesis9 Morphlib (53,299,488 B), hub_world 3 files, env PBR/models 123 files / 122,533,559 B, G9 attire JSONs + genesis9_dials.json, template registry + 5 everything registries.

### 2. Everything-collection files — 289 entries, registry JSONs in repo, files local only (~346 MB)
Hair 54 entries / 270 MB (`xxxsl-everything/hair/`) · Accessories 56 / 31 MB · Footwear/Pads/Gloves 87 / 34 MB · Makeup/Nails 81 / 11 MB · Extras/Tattoos 11 / ~12 KB registry only.
These are the pictured hair/makeup/accessories/footwear sheets above — pictures exist, model files do not yet sit in repo.

### 3. Browser pulls Dec 11 — 9 files, 70 MB, unregistered
`xxxsl-everything/browser-pulls/`: SK_SummerGirl.zip 725K, SK_Celestia.zip 724K, Hair_Textures.zip 8.0M, heart necklace FBX 1.2M + textures.rar 8.3M, Dark Lolita heels.rar 44M, bloody earrings.zip 552K, chain rings.zip 4.4M, bracelets.zip 1.9M. Need register + land; nothing in browser_downloads counts as done.

### 4. Lane work staged local, reports landed, files/captures not
- Fix lane in progress: `xxxsl-fixlane/` 7.1 MB (attire fit captures/scripts, hub proof logs) — land when fix proof final.
- Hair physics: `xxxsl-hair-physics/` 4.2 MB (`hair_spring.gd`, hair_bones.json, swing captures).
- Base-default law: `xxxsl-base-default-law/` 69 MB (captures, registry.json; report landed).
- This picture pack: `xxxsl-template-picture-pack/` ~8 MB (16 sheets + report; pairs staged).
- Hair variations / Tekken hair pieces / attire fitting / env-idle / hub-world captures+scripts: reports landed Dec 11, capture sets local (2.1 MB / 416 KB / 7.6 MB / 354 MB incl. env assets now landed / 29 MB).
- Source libraries local by design until chunked: `xxxsl-acquisition/` 1.4 GB (incl. Genesis 9 starter zip 974,839,265 B), `xxxsl-g9build/` 2.8 GB, `xxxsl-g8build/` 1.9 GB, `xxxsl-recovery/` 6.8 GB, `xxxsl-game/` 24 GB working tree, `xxxsl-git/` 53 GB clone+blob cache. These are working/source trees, not single missing items; finished outputs from them are items 1–3 above.

### 5. Known gaps, not files
face_paint/elbow_pads slots 0 in parts catalogue (makeup held in 81-entry registry, creator wiring owed); 417 unpictured templates; Tekken HAIR_ACC pieces zero held; WWE/Tekken customization hair pieces not yet pulled; CGTrader/RenderHub/DeviantArt daily caps spent, queues for reset.
