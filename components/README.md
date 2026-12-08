# XXXSL Component Library

Swappable body/face/skin component packs (morph dial systems, gens sets,
jiggle sets, skin component sets) that can be applied additively onto the
girls' models. One manifest per component: `<id>.json` in this directory.

- **Generator:** `builds/siren_league_game/league/tools/gen_components.py`
  (writes these manifests + the menu data feed
  `builds/siren_league_game/league/data/components.json`).
- **Full report:** `COMPONENT_SYSTEM_REPORT.md` (repo root docs / wiring
  reports) — acquisition state, the apply pipeline, pilot proof, and the
  Caroline-vs-free-stack comparison.

## The swappable method (industry standard, non-destructive)

1. **DAZ-native route (G8F/G9 packs):** component DSF dial files load onto
   the base figure at the DAZ→Blender port; dials stay live sliders.
2. **Blender route (.blend-native girls):** each DSF morph becomes ONE
   additive shape key named `COMP_<Pack>_<Dial>` on the girl's body mesh.
   The basis and every existing key are never touched (verified by per-key
   sha256 before/after in the pilot).
3. **Vertex-order gate:** DSF deltas are indexed to the DAZ base vertex
   order. A port that reordered the vertex buffer (measured: Katarin)
   scatters placement and FAILS the gate; a DAZ-order port (measured:
   Menat, 75% hip-band concentration vs 33% random) passes. Girls who
   fail the gate get components at DAZ-port time or via donor shape-key
   transfer, never by blind index application.
4. **PHYSIQUE LOCK:** a component joins a girl's build only as a
   deliberate, recorded dial setting in `components.json` `applications`
   (girl, component, dial, value, provenance, licence). No silent mesh
   changes, ever. Pilot dials ship at 0.0.

## Menu wiring

`league/data/components.json` is loaded by `LeagueData`
(`league/league_data.gd`: `components` + `component_applications`). It is
structured for the Locker customization / parts-selection UI and the
character-creation flow, alongside `morph_map.json` (a girl's own keys)
and `morph_packs.json` (role-space presets). Components sit UNDER
attires: attires refit over the dialed body per the per-body fitting rule.

## Files in hand

- `sy200-g8` — SY 200 Free Morphs Genesis 8: 400 DSF dials in hand,
  landed at `binaries-pieces/sy200-g8-morphs/` (sha256 in its README.json).
- Everything else is registered with its source URL, licence, price and
  pull status (`in_hand` / `incoming` / `queued_browser` / `catalogued` /
  `owned_user_disk` / `side_note_paid`) in its manifest.
