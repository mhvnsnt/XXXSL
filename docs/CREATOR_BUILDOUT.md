# XXXSL Creator Build-Out — phased 2K-style creator (2026-12-10)

User direction: feel like creating a character in WWE 2K26 (menu layouts,
phases, steps, clean layout) as the base, then systems added on top for
more depth than 2K26. Everything swappable. More menus and sub-menus.
Zero slots (face paint, elbow pads, swimming/golf/fighting gear, football
helmet/visor) are priority fill, organised the way WWE 2K and Tekken
organise theirs, as the starting base to build and tweak on top of.
Eirie (kept body, Nanami face, red hair, blue iris) is the main testing
model; a clone under a different name is the second testing character
for skin-tone variations, facial features across phenotypes, and parts
swapping. Standing rule: go pull it, top level, decoded — anything not
held gets searched for and pulled, decoded/extracted/decrypted, landed
in the repo.

## Plain source rule

Studied: the held 2K catalogue structure below, Tekken organisation,
DAZ/Genesis 8 dials already driving the pilot, MakeHuman/MPFB phenotype
organisation, Google GNM identity/expression organisation.
Implemented: XXXSL's own creator code matching that system structure.
No straight file pull is claimed or implied. Commercial meshes/code are
not copied into the game.

## Hunt findings — exact held 2K/Tekken material

- `in-game-assets/sources/wwe2k-cak/` — bakedfile02 catalogue: 197
  entries, 27,436,104 expanded bytes, 190 Oodle-compressed / 7 raw.
  53 CAS entries: CorrelationControl, SampleData, SuperstarDataTable,
  and 50 `CAS/jtables/` part tables: ARM_ACCESSORY, BELT,
  BODY_HAIR_ARM/BACK/FRONT/LEG, BODY_PAINT_ARM/BACK/FRONT/LEG,
  BODY_VEIN, BOTTOMS, BRASSIERE, CAP_HATS, COMBINATION, ELBOW_PADS,
  EYE, EYEBROW, EYELASHE, FACE_PAINT, GLASSES, GOATEE, HAIR,
  HAIR_SHAVE_DESIGNS, HEADWRINKLE, HEAD_BLEMISHES, HEAD_OTHER, HORN,
  JACKETS, KICKPADS, KNEE_PADS, LIP, MAKE_UP, MARKS_SCARS, MASK,
  MASK_DESIGN, MUSTACHE, OUTFITS, PIERCE, SCARS, SHOES, SIDEBURNS,
  SOCKS, TEETH, TIGHTS, TOPS, UNDERWEAR, UNDERWEAR_DESIGN,
  UPPER_ACCESSORY, WRIST. Plus 4 Orion CASPartsRegistry tables
  (Available/DLC/Purchasable/Rewards), `UI/Screens/CAS/CAS_Screens.jsfb`,
  CharacterMapping/CostumesTable. bakedfile50 catalogue: 89
  `sound/*.pck` external references, no payload bytes. `bf02-raw/`:
  7 uncompressed payloads. Payload contents are not decoded yet
  (Oodle + obfuscated .jsfb); no meshes in bf02/bf50. Full extraction
  and decoder on the Oracle VM (`/data/2k/extracted/`); source repo
  `mhvnsnt/WWE-2k-repo` `2k26-raw/extracted/2k26/`, mirrored in
  `mhvnsnt/Bannon` `2k26-raw/`.
- `in-game-assets/sources/wwe2k/` — 7 women, 10 default-attire GLBs,
  90,831,176 B, from Bannon `assets/models/2k26/`. Other 258 superstar
  dirs (~480 GLBs, ~2.33 GB) catalogued, not landed.
- `in-game-assets/sources/tekken7/` — 34 catalogued parts (31 HAIR,
  2 FACE_HAIR, 1 FULL_HEAD skull-mask), 63 GLBs + 33 WebP,
  30,684,706 B, from western-heart `customization/parts/tekken7/`,
  with spring-bone metadata and `hair-spring.js`.
- Repo research: `review/wwe-tekken-extraction-research.md` (2K layer
  pools Body 40 / Attire 60x4, 40+ body templates, per-part morphing,
  two-tone hair; Tekken 7 slot IDs incl. MAKE_UP texture slot),
  `parts-assets-hunt-repos.md`, `in-game-assets/repo-hunt-gaps.md`.
- Deeper sources researched 2026-12-10: MakeHuman/MPFB macro phenotype
  sliders (gender, age, muscle, weight, height, proportions, cupsize,
  firmness, ancestry mix; CC0 base/targets, GPL code not used);
  Google GNM parametric head (identity/expression/pose spaces,
  Apache 2.0 per HF release). "MFPB" read as MPFB; if another MFPB was
  meant, name it and it gets pulled.

## Creator structure built

Phase rail: 1 Template (testing characters, body+face templates with
strength, phenotype presets) → 2 Face (8 sub-menus, 26 sliders) →
3 Body (7 sub-menus, 22 sliders) → 4 Hair & Eyes (hair, iris, lashes,
brows gap, face-paint gap, skin tone + skin sets) → 5 Attire
(catalogue slots + per-player identity) → 6 Gear (sport context +
defaults, catalogue slots, sport-gap fetch queues) → 7 Accessories
(catalogue slots) → 8 Depth (component dial sets, swap-out library,
deeper sources) → 9 Finish (name/save/load/delete, full summary,
coverage audit). Camera framing per phase; back/next flow.

Rules wired: template flavour under player offsets (switching templates
preserves slider work, asserted); swapped-out originals stay named
selectable pieces (Eirie original face/hair/iris/lashes/authored skin);
bare body league default, None always available; per-sport defaults
(cycling helmet cycling-only, never football); cross-sport shelf is
player choice; honest fitted state per piece, mesh-on-pilot only where
a fitted GLB exists; recipe v2 saves templates, offsets, swaps, parts
with colourways, identity, sport context, component strengths.

## Zero slots — organisation + fetch queues (in-UI, named)

Face paint (2K FACE_PAINT/MAKE_UP/BODY_PAINT_* layered by region;
Tekken MAKE_UP texture slot), elbow pads (2K ELBOW_PADS, paired L/R),
swimming (cap/goggles/strap/racing suit), golf (polo/skirt/visor/
single glove/spikes), fighting (boxing/MMA gloves, wraps, mouthpiece,
headgear, guards; BJJ gi owed), football helmet/visor (shell, facemask,
visor, chinstrap, pads, decals as separate pieces). Best free/top-level
sources per slot are listed in `player_creator.json` gap_slots and shown
in the creator menus. Free/$0 priority; paid items need explicit buy
words; browser claims go through parent delegation. Nothing in these
slots is faked as held.

## Phase record

- Lane start + go-pull-it rule: AGENT_COMMS/HANDOFF_INDEX, commit fe6aad9.
- Phase 1 (phased flow/layout, testing characters, phenotype presets,
  skin-tone testing): capture driver `tests/creator_buildout_capture.tscn`,
  captures `review/signings2/creator2-phase1-*.png` +
  `creator2-clone-testing.png`, inspected.
- Phase 1 landed commit 1caa8df, verified from origin/main.
- Phase 2 (catalogue attire/gear/accessories, colourways, identity
  toggles, sport context + per-sport defaults): captures
  `review/signings2/creator2-phase2-{attire,gear,accessories}.png`,
  inspected; cycling default helmet asserted, football does not claim
  it as a default.
- Phase 2 landed commit 6add980, verified from origin/main.
- Phase 3 (coverage audit in Finish, zero-slot cards with organisation
  + fetch queues for face paint / elbow pads / swimming / golf /
  fighting / football helmet-visor / brows): captures
  `review/signings2/creator2-phase3-{face-paint-gap,sport-gaps,coverage,summary}.png`,
  inspected.
- Phase 3 landed commit 42af19e, verified from origin/main.
- Phase 4 (depth: component additive dial sets with recipe strengths,
  swap-out library, deeper sources; recipe v2 round-trip incl. parts/
  identity/sport/components asserted): captures
  `review/signings2/creator2-phase4-{depth,sources}.png` +
  `creator2-final-{front,face}.png`, inspected.
- Build-out complete. Remaining fetch/build jobs, named: zero-slot
  claims (browser delegation), per-body fitting + mesh-on-pilot for
  catalogue pieces, more hair styles fitted, skin-set map swaps,
  Captivating Gaze iris textures + Art Theory/Alternative Genders dials
  + Adya/Gina templates once RenderHub packs are consumed, MakeHuman
  CC0 targets + GNM fetch, created-player entry into roster/team builder.
