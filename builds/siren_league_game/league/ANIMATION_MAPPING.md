# Animation mapping — how our girls use the pulled games' movement

The bridge is the **UAL bone-name standard**. Every model-wave export renames
the girl's core bones to the Universal Animation Library names at export
time (`models/manifests/<girl>.json` records the exact rename map per girl)
and names her armature node `Armature`, so UAL animation tracks
(`Armature/Skeleton3D:<bone>`) resolve on her skeleton in Godot with no
per-girl code. The 22 core bones: pelvis, spine_01/02/03, neck_01, Head,
clavicle/upperarm/lowerarm/hand ×2, thigh/calf/foot/ball ×2.

## Usable on our girls NOW (proven in-engine)

| Animation / movement set | Source | Status |
|---|---|---|
| Quaternius UAL clip library (46 clips) | `anim_shelf/quaternius_ual/` (CC0) | **Live.** Hub idles play on Laura/Malevola/Cammy (`screenshots/hub_idle_final.png`); the load test asserts Laura's GLB carries all 22 UAL core bones. |
| 3d-fighter fight animations | `modules/fighter3d/assets/animations/` (UAL1/UAL2 GLBs + `fight_anims.res`, built from UAL clips by the game's own `build_fight_animations.gd`) | **Live.** Because the fighter's clips are UAL-track clips, a girl with UAL bones fights with them: Laura fights clip-driven, no bind pose (`screenshots/laura_fight_proof.png`). Every wave girl has a fighter entry (`modules/fighter3d/data/characters/<girl>.tres`) with a moveset built on the stock archetype templates. |
| 3d-fighter movesets as data | `modules/fighter3d/data/moves/` (12 shared normals + per-archetype signatures + two-part supers) | **Live as data.** Moves are data, not per-model code — assigning a girl an archetype gives her that fighting style. Stock archetypes: Aelia knight, Brutus power, Jin kicker, Kenji balanced, Lian counter, Mira brawler, Rhea rushdown, Valka grappler (see `modules/fighter3d/STOCK_FIGHTERS_REFERENCE.md`). |
| Active ragdoll (procedural) | `addons/active_ragdoll/` | **Live.** Bone-driven procedural motion — works on any rig with a physical skeleton, no clips needed. The contact/knockdown layer. |
| Haymaker boxing patterns | `modules/haymaker/` | **Live inside its module.** Its opponents are pattern data (tell/impact/recover); the module's own boxer rig animates procedurally from those patterns. League girls enter this module as data (a pattern book + stats), not as imported models — model import into haymaker's rig is a separate build step, not a retarget problem. |

Per-girl UAL coverage — **verified in the shipped GLBs** by
`tests/verify_ual_bones.py` (literal joint-name scan of the GLB skins; this
is the test that matters, because Godot animation tracks address bones by
exact name):

- **22/22 literal** — Laura, Karlach, Malevola, Marisa, Menat, Female
  Dark Esau. UAL clips fully address these skeletons today.
- **Partial literal** — Mileena 20/22 (ball_l/r only), Hsien-Ko 18/22
  (hands/lowerarms), Cammy 17/22 (spine_02, clavicles, balls), Master
  Raven 12/22, Thrud 8/22, Tifa 5/22, Bayonetta 5/22, Lilith 5/22.
  Partial coverage = partial clip fidelity: tracks for the missing names
  simply don't move those bones (Cammy still idles on the hub — the idle
  clips mostly use bones she has).
- **0/22** — Day of the Dead Baker (25-bone stylized rig; cannot take UAL
  clips — she animates only via her own rig's poses or the procedural
  ragdoll).

**Why partial:** the model-wave manifests record higher coverage than the
GLBs carry. Those girls' rigs are ARP/tweak rigs whose deform bones kept
source names the rename map didn't cover — `pelvis.twk`, `spine.twk`,
`thigh.bend.twk.L/R`, `DEF-spine.002`, `spine_02.x`, and friends are all
present in the files under those names. The bones exist; the names don't
match. Closing this is a rename-map extension in the exporter (ARP .twk /
DEF / .x patterns) plus re-export — listed in the retarget table below as
an owed pass for those 8 girls. In-engine clip proof today covers Laura
(fight) and Laura/Malevola/Cammy (hub idles); the other girls' fighter
entries exist as data but their clip playback is NOT yet verified bone by
bone.

## Needs a retarget pass (named, not wired yet)

| Set | Where it sits | What the pass is |
|---|---|---|
| CMU mocap library (2,514 .amc + 112 .asf) | `downloads/` shelf | Convert .amc/.asf → BVH (vid2anim tooling, `from_repos/vid2anim/`, MIT — sweep-proven: 64 tests pass), then retarget BVH onto UAL bone names per girl. This is the signature-finisher source (per-girl slams, celebrations). |
| wh-mocap-viewer throw pairs | `from_repos/wh-mocap-viewer/` (boss's own) | Paired thrower/victim clips (Suplex 2+4, King's Winding Nut 1+3). FiveM route: retarget to .ycd on the league skeleton via Sollumz (PC step, documented in `league_contact`'s README). Godot route: same BVH path as CMU. |
| KayKit animation packs (CC0) | **Not landed** — itch $0 claim needs the boss's email tap (see `anim_shelf/README.md`) | On arrival: extract to `anim_shelf/kaykit/`, add to the load test. KayKit rigs are UAL-compatible in naming, so clips should land on the same bridge with at most a light rename pass. |
| ice-riot generated animations | `from_repos/ice-riot/` (Unreal 5.9) | Its animations are Blender-Python-generated on its own shared skeleton, stored for UE. Retarget = re-run its generators against our skeleton or BVH-convert in Blender on the boss's PC route (UE host). Not a Godot-side task. |
| Throw Hands' bundled clips | `from_repos/study_only/` | Already Quaternius CC0 clips — they come from Quaternius directly and are the same UAL set already wired. Nothing to retarget. |
| ARP/tweak bone names on 8 wave girls (Tifa, Bayonetta, Lilith, Thrud, Master Raven, Cammy, Hsien-Ko, Mileena) | their shipped GLBs (`tests/verify_ual_bones.py` output) | Rename-map extension in the exporter for ARP patterns (`*.twk`, `*.bend.twk.L/R`, `DEF-*`, `*.x`, dual-skeleton body rig for Hsien-Ko), then re-export. Until then those girls take UAL clips only on the bones listed as literal-covered above. |

## The rule this enforces

A girl is "animated" when her skeleton carries the UAL core names — then
every UAL-track set (shelf clips, fighter clips, future mocap retargets)
plays on her unchanged. Sets that arrive on foreign skeletons enter through
exactly one retarget pass each (above), never per-girl hand work.
