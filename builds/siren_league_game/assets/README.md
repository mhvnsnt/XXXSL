# Assets dropped in by the asset-completion job (2026-12-03)

This folder holds art assets staged for the game by the asset-completion job. Nothing here restructures the project's scenes — the wiring job owns scene layout; these are drop-in model files plus notes on what each pack is for.

## venue_kenney/city-kit-roads/ — Kenney City Kit (Roads) v2.2, CC0

- 95 GLB models (+ the pack's `License.txt`, CC0) from Kenney's City Kit (Roads): road straights/curves/intersections, bridges + pillars, traffic lights, street lamps, barriers, cones, fences, dumpsters and other street dressing.
- **Job in the game:** the street football field's surroundings — the Route Battle street venue is a closed-off street: roads as the ground plane, barriers/cones/fences as the field boundary, lamps + traffic lights as night-match dressing.
- Original zip (all formats — FBX/OBJ too): `downloads/kenney/kenney_city-kit-roads.zip`, SHA-256 in `downloads/CHECKSUMS_SHA256.md`, entry in `DOWNLOAD_MANIFEST.md`. Full extracted pack also staged at `builds/venue_assets/kenney_city-kit-roads/`.

## Still GETTABLE (same CC0 source, same proven download route — see ASSET_GAPS.md)

Kenney packs not yet pulled: City Kit (Commercial) — arena-district towers; City Kit (Suburban) — houses/fences for the street venue's neighborhood; City Kit (Industrial); Building Kit — indoor arena shell pieces; Furniture Kit — locker-room/interior props; Mini Arena — arena bowl + banners (wrestling venue); Racing Kit — track pieces; Nature Kit — outdoor/pool-deck dressing; Graveyard Kit — Salem/Mythics venue dressing; Prototype Kit — test-arena pieces. Each pack page is at kenney.nl/assets/<slug>; the zip URL sits in the page's media path and the site's hotlink protection needs the asset page sent as Referer (proven with Roads).

## FiveM side

The FiveM venue is a different stack: `league_venue` (in the FiveM pack + game disk) plays on the owned Rooftop Eclipse Tower MLO, whose files are extracted on the boss's PC with OpenIV by design (see that resource's PLACE_FILES_HERE.md). Kenney GLBs do not convert to FiveM props in this pass — the Godot game is their home.
