# THE RETARGET BRIDGE — how every model fights with the same clips

Boss's architecture ruling, 2026-12-04. This is the industry pattern
(Unreal's IK Rig / Retargeter, Unity's Avatar): **neither side is edited**.

- **Models keep their source bone names.** A girl's skeleton ships exactly
  as her source file names it — every bone, including tail, hair, horns,
  face rig and helpers. (The old exporter practice of renaming a model's
  deform bones to match the clips is stopped for the fighter path; that
  renaming is what wrecked the hair/tail/horns in the first bout shots.)
- **Clips keep their authored names.** The UAL1 / UAL2 / fight clip
  libraries stay exactly as authored on the UAL skeleton.
- **The bridge translates.** Clips play on a hidden UAL "source rig"
  inside the fighter. Every frame, `RetargetBridge`
  (`scripts/fighter/retarget_bridge.gd`) reads the source rig's pose and
  writes the model's pose through **canonical roles**:
  - for each role, the source bone's motion **delta from its own rest
    pose** is applied to the model bone the model's profile assigns to
    that role. Deltas — never absolute clip values — cross the bridge,
    so every girl keeps her own proportions and rest pose.
  - **A bone the clip doesn't drive** (tail, hair, cloth, face, helpers)
    gets procedural treatment from its profile class: spring sway for
    tail / hair / cloth chains (they trail the body's motion with lag,
    like real secondary motion), a soft spring for breast/butt-class
    bones, rigid rest-follow for face and helper bones. Nothing is ever
    left holding a foreign pose, so nothing can snap or stretch.
  - **A clip bone the model doesn't have** (e.g. `spine_03` on a
    two-spine rig) becomes a **virtual bone**: its delta folds into the
    next mapped bone down the canonical chain, so the clip still plays
    fully and the motion isn't lost.

## Mapping profiles

`data/retarget/profiles/<character>.json` — one per fighter, generated
straight from the model files by `tools/gen_retarget_profiles.py`
(rerun it whenever a model changes; it never edits the model). Each entry
is one of:

- `{"role": "<UAL bone name>"}` — this model bone plays that clip role.
- `{"class": "tail" | "hair" | "cloth"}` — procedural spring chain.
- `{"class": "sway"}` — soft spring (breast/butt class).
- `{"class": "face" | "helper" | "rest"}` — rigid rest-follow.

`data/retarget/ual_profile.json` is the clip-side profile (identity: the
UAL skeleton's bone names ARE the canonical roles).

The generator understands the rig families on the roster: plain UAL
names, Rigify (DEF-/f_finger/shoulder/spine.NNN), ARP tweak chains
(spine.twk / *.bend.twk segments), Valve Biped (SFM), Mixamo, DAZ
Genesis, Rigify stretch segments, and exporter suffix variants
(spine_02.x). A bone it can't place confidently is left `rest` — a wrong
role is worse than none.

## Rig honesty

Each profile records the rig's hierarchy (`hierarchy.head_parent`) and a
`rig_flag` when the export itself is broken. Four current exports —
**Bayonetta, Tifa, Lilith, Thrud** — lost their bone hierarchy in export
(every bone hangs directly off the root; Head's parent is the pelvis).
No name-based system can pose a flat skeleton; the bridge detects this
at build time, **refuses to pose the rig** (the model holds its rest
pose instead of exploding), and names it. Those four need a re-export
with hierarchy intact (the v2 exporter's job), then the bridge poses
them with no further changes. **Master Raven** is a partial case: her
export carries 288 of her source's 595 bones, so some roles stay
unmapped until her re-export lands.

## Audit (2026-12-04, per-girl, in the fighter)

Screenshot-proven in a real bout (bridge on, Hard AI):
**Laura** (hair rides her head, no blades), **Karlach** (tail drapes and
trails, horns sit right), **Baker** (Mixamo rig — needed the profile keys
to use Godot's sanitized `mixamorig_` names), **Selene** (poses cleanly;
her in-game file's textures are unwired — a materials gap, not bones),
**Hsien-Ko** (Valve Biped/SFM rig, full fight pose), **Master Raven**
(body clean; her strand hair holds its authored fan shape — the
procedural layer has no gravity term yet), **Malevola** (tail hangs
naturally between her legs), **Cammy** (clean; her pale material/cache
issue is the finish list's, not bones), **Menat** (clean).

Separate handling — NOT forced through the bridge:
- **Bayonetta, Tifa, Lilith** — flat exports (see Rig honesty). The
  bridge detects them and holds rest pose (Lilith screenshot-proven:
  statue-still, wings in authored rest, nothing explodes).
- **Esau** — her shipped GLB's leg vertices bind to bones missing from
  her shipped skeleton: she has no legs in Godot even at rest with the
  bridge switched off. Re-export fixes her; the bridge side is ready
  (46 roles mapped, her split hair armature follows the head via the
  bridge's follower pass).
- **Mileena, Marisa, Thrud** — their GLB files on disk are TRUNCATED
  (header promises more bytes than the file holds: 106/64 MB, 190/163 MB,
  313/266 MB — cut off during the quota-full model wave). They cannot
  import anywhere until re-exported. Thrud is also a flat export.
- The 8 stock fighters use the UAL rig itself (identity profiles);
  their model files are not imported in this project, so they were
  profile-audited only.

## Proof

- `screenshots/laura_vs_karlach_bridge_*.png` and
  `videos/laura_vs_karlach_bridge.mp4` — the headline bout with the
  bridge on: Karlach's tail and horns, Laura's hair move as part of her.
- `screenshots/audit_<girl>_*.png` — per-girl audit shots (see the audit
  table in the job report; girls whose model files are not yet imported
  in this project are profile-audited and named).
