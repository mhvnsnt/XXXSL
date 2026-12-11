# XXXSL quality uplift + repo audit (user order 2026-12-11 17:06 CST)

User words (verbatim gist): hub world good parts stay; broken/untextured
models and broken arms fixed; procedural shapes replaced with good
assets/textures; everything brought to quality then improved more; more
added to game; more proven visually working; read repo, see other
agents' work, integrate/fix what they owe into repo and game.

## Repo state read fresh (origin/main, fetched 2026-12-11 ~17:07 CST)
- Head: 80211ce3 (Dec 11 reports). Board GAME_STATUS_AND_PHASES.md:
  Overall ~45%, Rosters 45% (106/234, HellHounds 18/18), Route Battle
  100% feature, Stats 100%, FiveM code 60%, Downloads 70%, Combat 35%,
  Mascot 85%, FiveM server 35%, Models in game ~4% (9 clean, 1
  battle-proven), Pipeline 45%, Kits/logos 40%, Physics 70%,
  Presentation 30%, Animations 65%, Sports modes 50%, CI ~0%.
- AGENT_COMMS.md on main: last posts Dec 11 (collection standard,
  Oracle unlock, data catch-up, RenderHub finish). Dec 11 afternoon
  lanes (hub, env-idle, hair, everything, attire fitting, G9) have
  REPORTS landed in reports/ (80211ce3) but no comms posts and, key
  finding below, their game code/assets are NOT in the repo game tree.

## Landed vs staged (measured, game_tree_vs_repo.json)
LANDED on origin/main:
- Genesis eight live GLBs (8 files, 4725ae70), Dani Vega registration
  (7d32eb33), RenderHub Dec 11 five (e0639f57), Yasmin+Lucia gear
  (1cdc7484), all Dec 11 research/collection reports (80211ce3).
STAGED locally, NOT in repo game tree (parent landing owed):
- league/hub_world/ 3 files, 28,011 B — hub code itself not in repo.
  NOTE: fix lane actively editing hub_world.gd 17:06 CST (arm fix);
  snapshot at land time, do not land stale copy.
- assets/env_pbr + assets/env_models: 123 files, 122,533,559 B —
  PBR textures + pulled env models. Chunked landing required.
- G9 models adya/gina/yasmin/genesis9_morphlib: 4 GLBs, 53,299,488 B.
  Landing already staged+hash-verified in
  ~/workspace/xxxsl-g9build/landing/ (30 files, LANDING_MANIFEST.json).
- league/data/attires/{adya,gina,yasmin}_g9.json + genesis9_dials.json:
  4 small files, direct landing (pairs file prepared).
- xxxsl-everything/browser-pulls: 9 verified free piece files, not yet
  registered/landed. xxxsl-everything total 414 MB staged.
- Hair physics spring wiring, base-default attires: reports landed,
  code/pieces staged only.

## Visual gate (captures inspected by eye this lane)
- hubworld_pbr_idle.png: paving/grass/asphalt PBR + benches/trees read
  good (keep). Girls pale/washed at distance; white snow cone pyramid,
  torus fountain, dark-blue procedural walls foreground, lamp poles
  with slab heads, tiny signs = procedural remainder user named.
- idle-eirie-idle.png: skin textured up close (not untextured), but
  forearms pulled into torso, legs over-bent wide, feet float. Bald D0.
- Arm root cause (fix lane, measured, in hub_world.gd): baked clips
  carry UAL T-pose delta on top of Genesis A-pose rest; arms overshoot
  49.5 deg into torso; L/R not swapped. Constant shoulder correction
  staged in code; proper fix = re-bake with rest-pose compensation.
  Alexa/Bianca attire texture+fit fix is the same concurrent fix lane;
  this lane did not collide with its files.

## Quality uplift queue (ranked, next actions)
1. Land staged game tree (above) batched, verify origin/main — game in
   repo, not just on this machine (user order).
2. Fix-lane proof: textured+fitted Alexa/Bianca on Dani, arms correct
   in hub idle/walk, captures inspected, then land.
3. Replace procedural remainder: snow cone -> pulled rock/mountain
   model + snow PBR; torus fountain -> pulled fountain/planter set;
   slab walls/doors -> PBR building shells; lamp slabs -> lamp models.
   CGTrader free arena pieces when daily cap resets (browser, parent).
4. Skin wash-out: lower ambient/sun or AgX tonemap test + saturation,
   A/B captures; hair on hub girls (D0 bald reads broken to user).
5. Re-bake baked girls with rest-pose compensation (kills arm hack),
   merge live-morph dials + clips, spawn switch to _live GLBs.
6. Arena shells + court markings per district; NPC roster girls;
   minimap; gate mode-select (hub design already staged).
7. Register+land everything/browser-pulls pieces; RenderHub/CGTrader
   tomorrow queues (makeup, elbow pads, arm sleeves, receiver gloves).

## Landing prepared for parent (no push by this lane)
- pairs-small.txt: attires x3, genesis9_dials, this audit + json.
  plumb.py <msg> pairs-small.txt (add hub_world 3 files at land time
  after fix lane finishes, from live game tree).
- Big: G9 landing dir ready; env assets 122 MB chunked via
  plumb_big.py / binaries-pieces precedent with manifest+hashes.
- agent_comms_draft.md: append-only post for AGENT_COMMS.md on freshest
  head (never stale snapshot — recurring fault).
