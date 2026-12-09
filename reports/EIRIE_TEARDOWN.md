# EIRIE TEARDOWN — working file

Boss's order (2026-12-08 11:39 CST): Eirie is "GTA 6 level detail"; document
EVERYTHING that comes in her file and how it was made, reverse-engineered,
because the league needs to be able to make models at that level one day.
Starting point: get her and fully understand her.

## STATUS

- 2026-12-08 ~11:40 CST: teardown lane started. Product package NOT yet on
  this machine. Only artefact landed so far: her listing gallery image #01
  (1200×1200 promo JPEG) in
  `~/workspace/browser_downloads/node-session-b3b441db-3a10-4240-b925-2b997d3fe636/`.
  Purchase is completing through the RenderHub browser lane (checkout held at
  $6.00, boss setting up payment). A watcher is polling
  `~/workspace/browser_downloads/`, `~/workspace/xxxsl-acquisition/` and
  `~/Downloads/` for the product archive; teardown executes the moment it
  lands.

## WHAT IS ALREADY KNOWN (from listing research, EIRIE_FREE_CHECK.md)

- **Product:** Eirie Kimotahla for Genesis 8 Female, by **GrimmSpring**,
  RenderHub, **$6.00**, RenderHub **Extended Use** licence.
- **Class:** true BBW / fat-soft, marketed "massive 240 lbs," over-40 mature
  face, nude in her own promo.
- **Stated build:** ZBrush-sculpted head morph + body morph + her own skin,
  one-click load (a complete DAZ character preset, not a morph-only pack).
- **Cellulite:** present in the skin texture per listing research — the
  teardown must determine the exact mechanism (diffuse mottling vs bump vs
  normal vs geometry) from the actual maps.
- **Maker context:** GrimmSpring specialises in large-female morphs and
  characters — Body Morphs 05 ($3), Gut Morphs ($4), Olivia Rawenna ($6,
  same price/class as Eirie). No free GrimmSpring items exist.
- **Licence caveat on file:** the DAZ Interactive Licence (§4) question
  applies to her as to every G8F girl in the league; not a point of
  difference. Teardown documents the asset; it does not settle licensing.

## TEARDOWN PLAN (executes on file landing)

1. **Package inventory.** Extract the archive to
   `~/workspace/xxxsl-acquisition/eirie/` (working copy; original archive kept
   untouched). Full file tree with sizes + SHA-256 per file. Map the DAZ
   content structure: `data/` (morph .dsf geometry), `People/Genesis 8
   Female/Characters/` (preset .duf), `Runtime/Textures/` (maps).
2. **Composition recipe.** Parse the character preset .duf (DAZ JSON,
   gzip-aware) and extract every modifier channel value: each morph dial,
   its asset URL (which pack/maker it comes from — her own custom morphs vs
   DAZ base morphs vs third-party), and its exact value. Dial-by-dial recipe
   for body and face, separated.
3. **Morph geometry analysis.** For her custom .dsf morphs: vertex count
   affected, delta magnitude distribution, and WHERE the deltas concentrate
   (belly, thighs, butt, breasts, face) — this separates geometry-sculpted
   mass from dial-stacked mass.
4. **Skin / material setup.** From the material preset(s): shader (Iray Uber
   expected), every surface (Face, Torso, Legs, Arms, etc.) and every map
   channel per surface — diffuse, SSS/translucency, bump, normal, specular/
   roughness, dual-lobe — with each map's pixel resolution and file size.
5. **THE CELLULITE QUESTION.** Inspect the maps themselves: is the cellulite
   (a) painted into the diffuse, (b) carried by bump/normal micro-detail,
   (c) geometric (morph deltas at dimple scale), or (d) a combination. Name
   the maps, the body regions, and the mechanism with evidence (map crops /
   statistics, not vibes).
6. **What she does NOT come with.** Stated plainly: rig is the stock G8F
   figure's, no Blender file, no game-ready mesh, no separate gens claim
   unless the package shows one, etc. — only what the package proves.
7. **"How she was made" reconstruction.** A step-by-step production method a
   modeler would follow to reach this level, derived from the evidence:
   sculpt source (ZBrush-class), morph authoring, skin map authoring
   (resolution, channels, detail painting), preset packaging. Written as the
   league's level target for future in-house modelling.
8. **Repo landing.** Final doc to repo `docs/EIRIE_TEARDOWN.md`
   (mhvnsnt/XXXSL, main, clean commit), this working file kept in sync.

## FINDINGS

_(populated when the package lands)_

## PREP DONE (2026-12-08 ~11:52 CST, while purchase completes)

- Toolkit built and VALIDATED on the Shinteo Urbosa G8F pack (same DAZ
  structure Eirie will use): `~/workspace/xxxsl-wiring/eirie_teardown_tools.py`
  extracts (1) full inventory + SHA-256, (2) the dial-by-dial recipe from any
  .duf (recovered Urbosa's stack exactly: custom Head/Body morphs at 1.0 +
  DAZ stock dials), (3) per-morph delta statistics (count, magnitude
  distribution, concentration, ERC formula counts — Urbosa Body: 11,014
  deltas, 532 bone-drive formulas), (4) per-surface material channel dump
  (shader channels + texture refs), (5) texture resolutions + RGB stats.
- Machine note: home disk has ~90 GB free; /tmp is a full 512 MB tmpfs —
  all teardown work stays under ~/workspace.
- Watcher running: polls every 45 s for the Eirie product archive in the
  download/acquisition folders; teardown fires the moment it lands.

## STATUS UPDATE (2026-12-08 14:10 CST)

- Two watcher loops polled the download/acquisition folders continuously
  from ~11:44 to 14:10 CST (both eventually reaped by the runtime, ~2 h
  each). Final full-disk check at 14:10 CST: **the Eirie product archive
  has NOT landed on this machine.** Only her promo images exist
  (`fe-eirie.jpg`, the listing gallery JPEG) plus her model-inventory
  sheet. The purchase/download is still pending in the browser lane.
- Teardown is fully prepped and fires immediately when the file appears:
  run `eirie_teardown_tools.py` on the extracted package, then sections
  2–7 of the plan above, then repo landing. No further prep is owed.
