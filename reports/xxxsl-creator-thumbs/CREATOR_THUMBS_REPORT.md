# XXXSL creator part thumbnails rendered (2026-12-14)

User order: tiles must show an image/game render of the part like WWE 2K26,
not a square with a text box; click goes into the next menu.

## Built
- Thumbnail renderer `tests/part_thumb_render.gd`: loads each girl's attire
  GLB (Lilith textured GLB first), isolates the catalogue part's exact
  object mesh(es) by normalized name, frames AABB, renders 320x320 PNG.
- **257 parts rendered** from actual held meshes + **10 held pictures**
  (CGT knee pads, 8 Genesis 9 outfit pieces from worn captures, cartoon
  hair contact sheet) = **267 picture tiles** in
  `league/data/part_thumbs/` (5.0 MB), manifest
  `part_thumbs_manifest.json` (355 entries with state per part).
- Creator tiles are now picture tiles (render + name under it, gold when
  selected). Click equips instantly and scrolls into the equipped
  preview + RECOLOUR swatch menu (11 swatches + reskin/team-kit
  colourways); recolour tints preview and selected tile and records in
  the recipe. CONFIRM ▶ NEXT SLOT advances to the next slot/phase.
- Installed into local game tree: `league/creation/player_creator.gd`,
  `league/data/part_thumbs/*.png`, tests. No repo push (parent lands).

## Proof
- `CREATOR_THUMBS_CAPTURE PASS` (capture.log): thumb rendered checks,
  click equips, recolour recorded, confirm advances, save/load
  colourway round-trip. Captures inspected by eye: attire grid picture
  tiles, equipped preview + swatches + confirm, crimson recolour
  (red-pixel count 1,992 -> 11,587 in panel crop), underwear next slot,
  gear footwear grid, extras head grid.
- Video: `videos/creator-thumbs-flow.mp4` (48 frames, SHA-256
  432829b4e52bc10d33aa4de833a268e1051f5555a17930e6ac4d4786e477c673).

## Honest gaps
- 88 catalogue parts have no picture tile yet, shown as an explicit
  "NO RENDER / mesh not in game tree yet" tile, never faked:
  59 attire pieces whose girl has no attire GLB in the game tree
  (Master Raven 29, Menat 13, Roku 12, Caldreth 5) and 29 component/
  material pieces with no mesh (morphs, skin sets, Kathy materials,
  cycling helmet, soccer kit template). Fetch/build queue: land those
  girls' attire GLBs, then rerun the renderer (it skips existing).
- Attire GLBs are geometry-only (no embedded textures), so most renders
  are clay-white/grey like a CAS mannequin part; Lilith pieces render
  textured. Texture rebinding from the external maps is the next tier.
- Transparent/alpha pieces (e.g. Gerudo seethrough) and very small
  pieces frame poorly; alpha-aware framing owed.
- Recolour tints the preview/tile and records the colourway; mesh-on-
  pilot wearing still only where a fitted GLB exists (fitting lanes).
