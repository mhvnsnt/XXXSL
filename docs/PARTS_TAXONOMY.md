# PARTS TAXONOMY — XXXSL parts & customization system

Status: STANDING SPEC, ordered by the user 2026-12-09. Repo home: `docs/PARTS_TAXONOMY.md` (mhvnsnt/XXXSL, main).
This is the game's parts and customization system: the full category tree in the style of the big
sports/wrestling/fighting game customizers, built clean-room. The categories and mechanics are the
system. The assets that fill them come only from our own library: models and packs we own, free
downloads, and licensed sources already in this repo. No commercial game assets are copied; the
taxonomy is a category system, not an asset source.

Every lane files parts and pieces against this taxonomy. A piece that does not name its slot from
this tree is not registered. Gaps named here are fetch targets for the claim lanes ($0 only without
the user's explicit buy word for an item).

## Quality floor and style ban (standing rule, user 2026-12-09)

Every part, piece, model, and asset in this system meets the user's quality floor: **Street League
football level or better — high-quality stylized-realistic.** Nothing below that floor is registered,
fitted, or presented, in any slot, for any purpose.

**Banned outright: the blocky low-poly toy art style** (Lego / Roblox / Minecraft-looking models),
including all KayKit packs. The user, 2026-12-09: "We don't want those in the repo. We don't want
anything built with them. We don't want that style anywhere near the game at all." No agent suggests,
claims, lands, registers, or builds with any asset in that style — not as parts, props, scenery,
placeholders, or stand-ins. The only exception is the user himself explicitly asking for a game in
that art style. All KayKit material was removed from this repo on 2026-12-09 (see AGENT_COMMS.md).

## How the parts system ties into what already exists

- **Components (body dials)** — `components/` records + the single feed `league/data/components.json`.
  Components are additive dials, never overwrites. Pilot-proven on Menat: a GlutesSize dial applied
  with all 238 pre-existing keys byte-identical, dial left at 0.
- **Attires (per-girl piece libraries)** — `league/data/attires/<slug>.json`. Each girl's own wardrobe
  is her personal piece library: every piece stays selectable as its exact original and also gets a
  second and a third reskinned version; originals are never overwritten. Built state: 23 girls,
  59 source attires, 304 original pieces, 406 reskin variants, 40 reskin attires.
- **Fitting** — `docs/FITTING_SYSTEM.md` is the fitting standard (DAZ Auto-Follow, wrap transfer via
  Surface Deform / Mesh Data Transfer, per-physique authored variants; preservation hard gate).
  Clothing is fitted to each individual model's body, size and physique, never by one uniform
  overall scale. Fitted variants register as additional attire entries.
- **Menus** — one data feed. LeagueData loads the components feed and the per-girl attire files
  (boot check: `components=25`, `attire_files=25`). The Locker Components tab already consumes the
  feed; customization, parts-selection and character-creation menus read the same feeds. A part that
  is not in the feed is not in any menu.
- **Base body rule** — the league default attire is the bare body alone (D0 = bare body + hair +
  tattoos where applicable). The bikini is its own separate part set and attire, swapped in or out
  like any other attire. Exception: Carolina Clothed's default is with clothes, bikini secondary.
  A piece counts only when it is a separate, swappable mesh: nothing fused, nothing painted-on-only.

## Layering order (fixed)

1. Base body (D0)
2. Components (additive body dials) — always UNDER attires; attires refit over dialed bodies
3. Underwear / bras
4. Torso and lower-body pieces
5. Outfits / team kits
6. Accessories (neck, arms, hands)
7. Head slots (headwear, helmets, masks, head accessories; hairstyle under headwear/helmet unless
   the piece is authored as a combined set)

## Category tree

### HEAD

- **Hairstyles** — swap per girl; fitted to each model's own head, never uniform-scale.
  HELD: Cartoon Hair 50+ library (ThisisACTING, CGTrader Royalty Free, landed 2026-12-09:
  210 style groups in one OBJ, split out per group at fitting time) — `components/cartoon-hair-50plus.json`.
  Plus the hair each girl ships inside her own attire library.
  GAP: more styles across hair textures and ethnicities; long/loose and braided styles at game
  standard. Fetch targets in `reports/FREE_CLAIM_SWEEP_LIST.md` (Renderosity Candy Braids, EA Sidecut).
- **Head accessories** — HELD: only as pieces inside per-girl attire libraries so far.
  GAP: a dedicated head-accessory set (bands, clips, ribbons) as standalone registered pieces.
- **Masks** — GAP: no standalone mask pieces in the library yet. Fetch target.
- **Helmets** — HELD (first hard gear, landed 2026-12-09): Sport Cycling Helmet (neofigurelab,
  CGTrader Royalty Free) — `binaries-pieces/binaries-pieces/sport-cycling-helmet-neofigurelab/`.
  GAP: football helmets and visors. Six CGTrader football-helmet claim targets are catalogued in
  `reports/FREE_CLAIM_SWEEP_LIST.md` (not yet claimed). Helmet type and visor-or-none are per-player
  identity choices inside team kits.
- **Headwear** — GAP: caps, bandanas, headbands as standalone pieces. Fetch target.
- **Face paint** — HELD: face paint is a per-player identity variation in the kit system, and
  individual girls ship authored paints (catalogued per girl in `model-inventory/`).
  GAP: a dedicated makeup/face-paint/tattoo pass is owed (least-recorded category in the model
  inventory); paints register as texture-layer pieces on the head slot, swappable per player.

### NECK

- **Neck accessories** — GAP: chokers, collars, necklaces, pendants exist only inside some girls'
  outfit pieces. Standalone registered neck pieces are a fetch target.

### ARMS

- **Upper arm bands** — GAP: standalone armbands are a fetch target.
- **Elbow pads** — GAP: no elbow pads in the library yet. Hard-gear fetch target (kits/logos row).
- **Arm sleeves** — HELD as a per-player identity variation in the kit system (arm sleeve or none).
  GAP: standalone sleeve pieces in multiple team colourways.
- **Wrist accessories** — GAP: wristbands, tape, bracelets as standalone pieces. Fetch target.
- **Hand / finger accessories** — GAP: rings and nail sets as swappable pieces. (Authored nails on a
  model, e.g. Laura's green polish, are part of that model's D0, not a registered piece, until a
  nail set is registered separately.)
- **Gloves** — HELD as a per-player identity variation in the kit system (gloves or none).
  GAP: standalone glove pieces (receiver gloves, lineman gloves) as hard gear. Fetch target.

### TORSO

- **Upper body accessories** — GAP: chest straps, harnesses, shoulder pieces as standalone
  accessories (distinct from tops). Fetch target.
- **Back accessories** — GAP: back pieces/protectors as standalone accessories. Fetch target.
- **Torso accessories** — GAP: waist chains, belts, sashes as standalone pieces. Fetch target.
- **Bras / tops** — HELD: every girl's own tops are pieces in her attire library (original + 2
  reskins each). Bikini tops belong to the bikini attire set (the OctoStash Mandy Bikini is the
  user's pick as the bikini-uniform base pattern), never to the D0 default.

### LOWER

- **Underwear** — HELD: per-girl pieces inside attire libraries. The bikini bottom belongs to the
  bikini attire set, not the default.
- **Pants** — HELD: per-girl pieces inside attire libraries. Note: Roku's named "pants" set is a
  pending entry only — no such mesh is in the gifdoozer file held; it registers when a wardrobe
  package containing it lands.
- **Shorts** — HELD: per-girl pieces inside attire libraries. The zeryab-shahid Soccer Jersey and
  Shorts OBJ (landed 2026-12-09) is a TEMPLATE ONLY pattern reference for kit making (modelled on a
  child character; never fitted to a roster girl).
- **Tights** — HELD as a per-player identity variation in the kit system (shorts vs short tights).
  GAP: standalone tights/leggings pieces in team colourways.
- **Knee pads** — HELD (hard gear, landed 2026-12-09): Generic Protective Knee Pads (neofigurelab,
  CGTrader Royalty Free) — `binaries-pieces/binaries-pieces/knee-pads-neofigurelab/`.
- **Socks** — GAP: standalone sock pieces. Fetch target.
- **Footwear** — GAP: no standalone footwear pieces registered yet (a paid CGTrader cleats listing
  was skipped under the free-only rule). Cleats/boots are a hard-gear fetch target.

### FULL

- **Outfits** — HELD: 59 source attires across 23 girls in the attire system; each outfit is a set
  of slot pieces from this tree, selectable whole or piece by piece, with reskin variants.
- **Team kits** — HELD: 13 of 13 teams have primary sets (home and away layered kit textures,
  decal sheets, `kit.json`, preview sheet under `kits-logos/<slug>/`). Colourway sets: 13 of 52
  (alt/throwback/colour-rush owed). Hard gear started 2026-12-09 (helmet, knee pads above);
  football-cut sets still owed. Seven of 13 logos are monogram-shield placeholders.
  Inside a kit, per-player identity is mandatory: same team colours and jersey family, but every
  player varies her look — tied shirt, crop top, pads-only, long sleeve, shorts vs short tights,
  arm sleeve, gloves or none, helmet type, visor or none, mouthpiece or none, accessories,
  face paint (spec: repo `PER_PLAYER_IDENTITY.md`).

## Mechanics (apply to every slot)

- **Per-slot swap**: one active piece per slot unless a piece is authored as a combined set.
  Swapping never touches the base body, the rig, shape keys or morphs.
- **Texture / colourway reskin per piece**: each piece keeps its exact original plus a second and a
  third reskinned version (colourway/texture variants). Originals are never overwritten; variants
  register as additional entries in the same feed.
- **Per-body refit**: a piece fitted to a new body follows `docs/FITTING_SYSTEM.md` and registers
  as that body's fitted variant; the unfitted original stays as-is. Preservation check before and
  after: an unexplained delta in bones, keys or morphs is a fail and rolls back.
- **Components under attires**: body dials apply first; every attire piece refits over the dialed
  body. Components are recorded in each girl's manifest.
- **Menu wiring**: one feed (`league/data/components.json` + `league/data/attires/`) drives the
  Locker, customization, parts-selection and character-creation menus. Registering a piece means
  writing its feed entry; a file sitting in the repo without a feed entry is not yet a usable part.
- **How a new piece enters**: claim/download ($0 without the user's buy word) → land in the repo
  with manifest and hashes → slot assignment from this tree → fit/D0 check → feed registration →
  menu-visible. Pieces that cannot be separated or swapped (fused, statue, painted-on only) do not
  register as parts.

## Fetch targets summary (for the claim lanes)

Football helmets + visors; elbow pads; gloves; masks; headwear; standalone head, neck, wrist and
hand/finger accessories; upper-arm bands; torso/back/upper-body accessories; socks; footwear
(cleats); more hairstyles across textures and ethnicities. Working list with sources:
`reports/FREE_CLAIM_SWEEP_LIST.md`. Every target is $0/free unless the user gives a buy word for
that item.
