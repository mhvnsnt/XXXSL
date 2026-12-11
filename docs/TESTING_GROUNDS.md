# Eirie Testing Grounds — workflow and pipeline

User order 2026-12-10: Eirie's new look (kept body, Nanami face, red
Toulouse hair, blue iris, dramatic lashes — "much hotter than the
mature old woman face she started with") is the main testing model for
morph/face/body variations, skin tones and textures. A clone copy
under a different name is the second test character for skin-tone
variations and facial features across races/ethnicities/phenotypes and
parts swapping, similar body unless parts/textures are switched.
Deeper customization sources (Tekken, WWE 2K, DAZ/Genesis 8, Google
GNM, MPFB, MakeHuman) get pulled and wired in, landed in repo main,
working cleanly with everything. Every message the user sends gets
documented and broadcast so all agents stay on the same page.

## Characters

- **Eirie** — main testing model. Authored recipe unchanged: body
  template Eirie full strength, face template Nanami full strength,
  hair `toulouse_red`, iris blue, lashes dramatic. Original face kept
  as named template piece `eirie_original_face`.
- **Mira — Eirie clone (testing grounds, working name)** — cloned
  from Eirie's current recipe, similar body by default. Working name
  is the user's rename call. Clone work never overwrites Eirie;
  switching character loads that character's recipe.

Both live in `league/data/player_creator.json` under `characters`;
the creator Templates tab has the Character picker.

## Testing tab (create-a-player screen)

- **Skin tone** — 7 tones (Porcelain, Fair authored, Light tan,
  Golden, Amber brown, Deep brown, Rich deep). Tones are albedo
  multipliers over the same skin maps, so pores/freckles/texture
  detail are kept while tone shifts.
- **Skin texture set** — held Genesis 8 diffuse sets swapped per zone
  (face/torso/legs/arms, same UV layout): Eirie authored, Arzu,
  Nanami, Anemi, Meena, Mukta. Authored restores Eirie's own maps.
- **Phenotype features** — 7 feature-slider presets (Northern
  European, Mediterranean, Middle Eastern, South Asian, East Asian,
  West African, Latina/mixed) riding on a template face with a
  suggested skin tone. Every value stays editable in the Face tab.
- **Parts swapping** — hair/iris/lashes in the Swaps tab, template
  body/face in Templates, body/face sliders on top. Recipes save/load
  with character + skin tone + skin set + phenotype fields.

## Proof

`tests/testing_grounds_capture.tscn` — TESTING_GROUNDS_CAPTURE PASS
(dials=69): clone identity asserted, 6-tone ladder, 4 skin sets,
7 phenotype presets, parts swap, save/load round-trip, Eirie's
authored recipe asserted untouched after clone work. Captures
`review/signings2/testing-*.png` (24), inspected at full size.

## Deeper customization sources — exact state

Full research: `docs/TESTING_GROUNDS_RESEARCH.md`. Plain headline:
nothing external drops straight onto the Genesis 8 base as extra
dials — morphs need identical topology, skins need matching UVs.
Only DAZ Genesis 8 content wires in natively.

- **Google GNM** (Generative aNthropometric Model, Apache-2.0):
  head-only parametric model, 253 identity + 383 expression basis
  vectors, no skin texture. Pulled + load-verified; checksum mismatch
  vs upstream flagged — re-pull before production use. Fit: face-dial
  taxonomy / donor-bake candidate, not a base swap.
- **MPFB** (user said "MFPB"; the tool is MPFB, MakeHuman Plugin For
  Blender): 1,258 morph targets, code GPL-3.0, core assets CC0.
  Fit: slider/macro taxonomy + CC0 donor. CC0 system-assets skin pack
  (280.7 MB) is the first fetch when clone skin testing deepens.
- **MakeHuman**: base mesh + slider taxonomy pulled (assets CC0);
  MPFB supersedes it for work.
- **DAZ Genesis 8**: free morph/skin packs sit behind store sign-ins;
  Diffeomorphic importer pulled as the Blender bridge. Next native
  dials route: claim free G8F packs via the saved-login browser lane.
- **Tekken / WWE 2K**: structure/organisation studied only
  (`docs/TESTING_GROUNDS_RESEARCH.md` + research folders); no
  commercial meshes/code copied into the game. 2K layer budgets and
  Tekken accessory-slot rules feed the creator build-out lane.

Pulled binaries land as pieces + manifests under
`binaries-pieces/binaries-pieces/` (`google-gnm-head`,
`mpfb-2-0-18`); small research files under
`research/testing-grounds/`.

## Pipeline for the next variation

1. Pick character (Eirie main / Mira clone) in Templates.
2. Apply phenotype preset or template face; tune Face sliders.
3. Set skin tone and/or skin texture set in Testing.
4. Swap parts (hair/iris/lashes, attire/gear as build-out lands).
5. Save recipe under a name; originals stay selectable pieces.
6. Prove with captures (front/face/angles, inspected full size)
   before calling any variation done; land + post AGENT_COMMS.
