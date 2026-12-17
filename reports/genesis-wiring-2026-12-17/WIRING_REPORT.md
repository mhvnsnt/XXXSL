# Genesis packs wired 100% — Dec 17, 2026

User order Dec 17 15:11 CST: "get all those wired up 100%". Scope: every
Genesis pack claimed Dec 15-17, 2026, plus Art Theory (queue 59, file now
actually in hand and hash-identical to the Dec 10 landing). Queue 60-79 not
yet claimed; each wires the day it lands.

## What was built

- **Genesis 9 morph library v2** (`binaries-pieces/genesis9-morphlib-v2/`,
  15,044,788 B, sha256 825ed673…): 195 live dials = prior 168 (Adya/Gina/
  Yasmin/Art Theory 158/Alternative Genders) + 27 new pack dials: Amana,
  Kemel fem saria + boobs + thick booty, Clothed Chest 14, Breast Implants
  00-05 + IMPLANTS (06), Samantha G9 body/head. Built in Blender via
  Diffeomorphic Easy Import + DSF delta shape keys (same pipeline as v1),
  Base Feminine baked, textures 1024. Dial list:
  `builds/siren_league_game/league/data/genesis_packs/genesis9_dials_v2.json`.
- **Genesis 8 creator pilot pack dials**: 9 new blendshape targets injected
  into the creator pilot GLB (Fitness base/HD addon/Fake Boobs/Fake Butts,
  Ginzyu body/head, Samantha G8 body/head, ITF Explode Eyes and Teeth).
  Pilot body verts are exact neutral G8F (NN mapping max error 0.01 cm,
  16,556/16,556 distinct). Injector + dial list in repo
  (`league/tools/inject_genesis_packs_g8.py`,
  `league/data/genesis_packs/g8_pack_dials.json`); creator sliders added to
  `player_creator.json` (body 22→28, face 26→28, group "Genesis Packs G8").
  Pilot GLB itself (37.9 MB compact) is not chunked into the repo — quota
  warning; regenerate with the injector, proof below was shot on it.
- **AC Breast Animation G8**: exact spline extracted
  (`league/data/genesis_packs/ac_breast_animation.json`), drives
  lPectoral/rPectoral rotation/x in Godot proof video
  (`ac_breast_animation_proof.mp4`, 21 frames). Formula-only pack, no deltas.
- **TopA2 G9 clothing piece** (`binaries-pieces/genesis9-topa2-piece/`):
  OBJ fitted shell on G9 body, weights transferred from nearest body verts,
  solidify thickness, body whole underneath (no hide). Clearance measured:
  min 1.0 mm, p5 3.7 mm, median 14.4 mm, max 83.5 mm, 0 verts under 1 mm.
  Cutout top by design. Colorways/material duf in canonical pack chunks.
- **Poses**: Bride Pose 02 + Fashion Poses Darkshade bone data extracted to
  `league/data/genesis_packs/poses.json` (rotations/translations/root/morph
  channels). Not yet a creator pose menu — data ready, menu wiring is the
  named next step.
- **Dev kits**: ITF G8F + G9 inventory (UV sets, DFormers, morphs, scripts,
  duf categories) in `league/data/genesis_packs/dev_kits.json`; Explode
  Eyes/Teeth is a live G8 dial; UV sets are the texturing route for G8 cast
  and G9 creation.
- **Generation Bridge**: bone-role/conversion data in
  `league/data/genesis_packs/generation_bridge.json`; the tool itself needs
  Daz Studio 6 to run — it is the named G9→G8 pose/expression route for
  so-real's G8 cast, not silently skipped.
- **Art Theory queue 59**: file downloaded Dec 17 15:11 CST from My
  Downloads (8,206,538 B, sha256 298814a7…), byte-identical to the pack
  already landed Dec 10 (queue 18, same slug/manifest). Its 158 dials are
  live in morphlib v2. Queue marked DONE with hash; local duplicate cleared
  after verification. Never marked owned without the file — it is in hand.

## Per repo

- **XXXSL**: above. Creator sliders + morphlib v2 + data + proof.
- **so-real**: cast is all G8-family (Kiriko/Adri/Megami), so Fitness,
  Ginzyu, Samantha G8, AC curve, ITF G8F dial directly on the cast pipeline;
  G9 packs blocked by no G9 body — Generation Bridge is the route, named.
  Registry + preset data landed there.
- **Physics-sandbox-playground-**: morph preset JSON with every dial
  min/max/default + AC curve + mammary patterns incl. lPectoral/rPectoral
  landed; app already has morph sliders (0..1 only — negative dials clip,
  named gap), no shipped body (upload morphlib v2 GLB to dial it).
- **blend-physics-playground**: Diffeomorphic is the pack-opening route;
  registry + library-layout notes landed. No DAZ library in repo (canonical
  chunks reassemble into it).
- **chimera-female-models**: crosswalk JSON (dial → slider/measurement
  equivalents) landed. DAZ morphs do NOT transfer into a GTA save; only
  measurements/dial equivalents do. Stated plainly, no fake wiring.

## Proof (eye-checked, defects named)

Godot in-engine captures in this folder: G8 pilot dials off / Fitness on
front+side / Ginzyu on / Samantha on; G9 morphlib off / Amana on / Implants+
Clothed Chest front+side / Samantha on / Kemel front+side; TopA2 worn
front+side; AC breast animation video.
Defects: dial stacking at full 1.0 on top of template bodies reads extreme
(Fitness on Eirie template, Implants+Big 3 together) — dials themselves are
exact DSF deltas; Amana full dial shows dark material-tile patches on
torso/thigh (skin tile seams at extreme morph); G8 proof hair is untinted
blonde (creator applies red tint, proof loader does not); TopA2 material
blows out white under proof light; G9 morphlib body is bald (no hair pack in
scope); AC video is side closeup, pectoral rotation only, no soft-body
follow-through yet.

## Board

Overall ~45%, models in game ~4% — unchanged. This wires dials/data/proof;
percentages move when creator/spawn/match play proof uses them. GAME_STATUS
file board (~40%/35%, Dec 4) disagrees with AGENT_COMMS (~45%/~4%); flagged,
not silently rewritten.

## Ranked next

1. Queue 60-79 claims wire daily as they land (FaceShifter expressions first).
2. Creator pose menu from poses.json; G9 pilot in creator beside G8 Eirie.
3. AC curve + soft-body follow-through in physics; spawn/hub/match dial proof
   to move the board.
4. so-real G9 body or Generation Bridge run for G9 packs on G8 cast.
