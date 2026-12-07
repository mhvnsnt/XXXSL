# ANIMATION UNIVERSAL RETARGET SYSTEM — XXXSL

Status: SPEC, clean-room. Goal in one sentence: **every clip plays on every model, and no model loses anything to get there** — no bones deleted, no shape keys dropped, no morphs flattened, no physics or special physics stripped.
Baseline: Animations 30%. Quaternius UAL 46 clips play via the shared bone-name bridge (proven, hub idles on screen). CMU shelf: **2,514 clips, 0 retargeted**. Paired throw clips: 0. KayKit not landed. No per-girl signature finishers. FiveM `.ycd` celebrations: 0.

## 1. Non-destructive law (no exceptions)

1. **Animation is transferred, geometry is never touched.** Retargeting writes new Actions/F-Curves only. A retarget job that changes vertex count, shape key count, morph targets, materials, or physics bodies has failed by definition — roll it back.
2. **Originals are read-only** (PERFECT_BASE_RULE). Source `.blend`/`.glb`, source rigs, and source clips are never edited in place. All work happens on copies; outputs get new files and new manifest entries (ADD_NOT_REPLACE_RULE).
3. **No bone is ever deleted, merged, or renamed on a target rig to make a clip fit.** Missing capability is solved in the mapping layer (§2), not by surgery on the girl. Extra bones a girl arrives with (extension sets) are preserved and, where the clip has no data for them, left at rest or driven procedurally — never removed.
4. **Shape keys / morphs live on the mesh, clips live on the armature.** A clip may *drive* shape keys only through an explicit, listed driver mapping (e.g. facial visemes). Absent that mapping, a retarget must produce zero change to shape key values at rest.
5. **Physics is a separate layer.** Ragdoll bodies, soft-body/special physics, cloth and hair physics are configured per girl in her physics profile and are **not** part of a clip. Clips end, physics profiles persist. A clip is never "fixed" by removing a physics body.

## 2. Three-rig pipeline (source → canonical → target)

```
SOURCE RIG (CMU ASF, UAL, KayKit, per-girl capture)
   │  mapping table A: source bone → canonical bone, rest-pose delta, scale factor
   ▼
CANONICAL RIG — Quaternius 65-joint skeleton, canonical bone names,
   canonical rest pose (T-pose), canonical clip library (the only clip format stored)
   │  mapping table B: canonical bone → target bone, rest-pose delta,
   │  proportion compensation, extension-bone policy
   ▼
TARGET RIG (each girl, untouched) + her physics profile + her shape keys
```

- Clips are stored **once**, on the canonical rig. There is no per-girl clip library; there is one library and N mapping tables.
- Each target gets exactly one mapping table B, versioned in her manifest. Fix a girl's retarget = fix her table, never edit clips or her rig.
- Bones present in canonical but missing in target (e.g. Hsien-Ko 18/22 core bones, Master Raven missing spine_02/03): map to the nearest parent/child with a **stiffness note** in the table (motion will be rigid across that segment — a known, logged limitation, not a hidden one). Never invent a bone by splitting the mesh.
- Bones present in target but not canonical (Lilith's counts have shown 289 vs 698 in conflicting audits — settle by direct count on the landed file, §5): they stay, unmapped, rest/procedural.
- Baker exception, logged: 25-bone stylised rig cannot take shared clips. She is procedural/clip-authored-on-her-own-rig only until/unless she is re-based to canonical. Do not force the bridge onto her.
- Proportion compensation: translation is scaled by limb-length ratios (target ÷ canonical) per chain; rotation is transferred as rotation. Root motion is extracted, scaled by leg-length ratio, and re-applied — never copy raw root translation between different-sized girls.

## 3. IK layer (runs on top of retargeted FK, per girl, toggleable)

IK corrects what retargeting cannot: different proportions making hands/feet miss their targets. IK is a runtime/solver layer — it modifies **no** stored clip and **no** rig.

| Solver | Use | Settings that matter |
|---|---|---|
| Two-bone IK (arm) | Hand must reach ball, opponent, ground, hip | Pole vector per girl (elbow direction from her rest pose), chain = upper arm/forearm/hand |
| Two-bone IK (leg) | Foot planting, stance, tackles | Pole = knee forward from rest pose |
| Foot IK | Ground contact on slopes/steps, no foot sliding/floating | Raycast ground, blend by foot height + velocity; locks during airborne frames |
| Hand / contact IK | Grapples, paired throws, ball carry, push-offs | Both participants driven to shared contact points (§6 paired clips); contact points are data in the clip, not hand-tuned per pair |
| Look-at IK | Head/eyes track ball, opponent, camera | Clamp to per-girl neck limits; eyes only if eye bones exist |
| Full-body IK (optional, Godot) | Tackle/slam adjustments | Only where two-bone + contact IK demonstrably fails; log why |

IK targets and pole vectors are stored in the girl's mapping table B, measured from **her** rest pose. Copying another girl's IK setup is the same error as uniform scaling a kit.

## 4. CMU 2,514-clip pipeline (the big shelf)

Licence (verified): CMU Graphics Lab Mocap Database — "free for all uses"; data may be included in commercially sold products, may **not be resold directly, even converted**. Attribution line required in acknowledgements: data obtained from mocap.cs.cmu.edu, funded by NSF EIA-0196217. Shelf count in repo docs is 2,514 (database total is 2,605 trials; use the repo's 2,514 as the work list and reconcile in the catalog step).

Pipeline per clip — batch, headless, logged, no hand steps inside the batch:
1. **Catalog**: clip ID, subject, category (walk/run/jump/sport/interaction/etc.), duration, source skeleton. Output: `cmu_catalog.csv`. This is also where the 2,514 vs 2,605 count is reconciled.
2. **Convert**: ASF/AMC → BVH (existing vid2anim route, already test-proven per repo audit) → import to Blender.
3. **Clean**: fix root drift, foot sliding (flag, don't silently fix), frame-rate normalise to 30 fps, trim dead head/tail frames. Log every clip that fails conversion by name — no silent drops.
4. **Retarget to canonical**: mapping table A (one per CMU subject skeleton — subjects differ, so ~144 tables, generated from each subject's ASF, not hand-made).
5. **Classify & tag**: locomotion / sport action / grapple-throw candidate / celebration / idle / interaction, plus contact points where applicable.
6. **QA on canonical pilot** (§5): plays clean, feet plant, no limb flips. Fail → quarantine list with reason.
7. **Store canonical**: one Action per clip, canonical naming `cmu_<subject>_<trial>_<tag>`.
8. **Universal proof**: the clip is only "done" when it passes the §5 checklist on the pilot **and** the stress-test model **and** a batch spot-check across the exported set.

Priority order inside the shelf (stabilisation-first): locomotion set → Route Battle actions (run, tackle, score, celebrate) → grapple/throw candidates → sport-specific (throw, kick, jump) → the long tail. Do not process alphabetically.

**UAL (46 clips, CC0, Quaternius):** already canonical-adjacent (same rig family). They are the pilot library — universal proof starts here, not with CMU.
**KayKit:** blocked on the itch.io $0 claim (account step). KayKit rigs have hand-slot bones but **no finger bones** — KayKit-sourced clips carry no finger data; finger channels stay at rest on targets. Log it, don't fake it.

## 5. Pilot-first order and the preservation checklist

**Pilot 1 — canonical base (Quaternius/MakeHuman girl on the canonical rig).** Mapping B is identity, so any failure here is a clip/canonical problem, isolated from per-girl problems. All 46 UAL clips + the first 50 CMU priority clips must pass here first.

**Pilot 2 (stress test) — Tifa Lockhart.** Chosen because she is the hardest preservation case in the set: ~5,300 shape keys inventoried but **not exported** (the 747 MB write died on the builder's machine — she needs a bigger-RAM export before she can even be a pilot; that export is step zero for her). If retargeting preserves Tifa's shape keys, bone set, and 12+ outfit meshes, the method is safe for everyone easier. Do not pick an easy girl as the proof.

**Then:** the remaining exported 15 in defect order (Master Raven — spine gap, Hsien-Ko — dual skeletons/18-of-22, Cammy — dual pelvis bones + pale material, Lilith v2 — unsettled bone/size counts, Selene — 55-part body, no hair mesh, rig from Poser data), then the long tail of 184 owned as their models land.

### Preservation checklist — run BEFORE and AFTER every model's retarget pass

Record both columns in the manifest. **Any unexplained delta = FAIL, roll back.**

- [ ] File hashes (source `.blend` + `.glb`) unchanged for originals; new outputs are new files
- [ ] Bone count and bone-name list identical (hash the sorted name list)
- [ ] Bone hierarchy (parent map) identical
- [ ] Shape key count, names, and rest values identical (Tifa: full ~5,300 once exported)
- [ ] Morph/dial settings identical
- [ ] Mesh count, vertex counts per mesh identical (incl. hair and each outfit mesh)
- [ ] Material/texture assignments identical (Cammy's pale-material defect is fixed as a *material* job, separately logged — never as a side effect of animation work)
- [ ] Physics bodies: count, type (ragdoll/soft/cloth/hair), and parameters identical; physics profile loads and simulates
- [ ] Extension/extra bones present and at rest or procedurally driven, per her table
- [ ] Hair/outfit slot toggles still hide/show correctly in Godot after the pass
- [ ] Rest pose renders (front/three-quarter) pixel-comparable before/after with no clip applied

### Playback acceptance per clip per model

- [ ] No foot sliding beyond threshold in locomotion; foot IK engages on ground contact
- [ ] No limb flips / gimbal pops; spine stiffness only where the mapping table already declares it
- [ ] Contacts land (paired clips: hands meet target points on **both** participants)
- [ ] Hair/cloth physics still simulate during the clip (not frozen, not exploding)
- [ ] Clip blends in/out of idle and locomotion without a pose snap (0.15–0.25 s crossfade default)

## 6. Paired clips (throws, suplexes, synced slams, celebrations)

Paired motion is **two canonical clips + a contact sheet**: thrower clip, victim clip, shared timeline, named contact points with frame ranges. Both sides retarget through their own mapping table B; contact IK (§3) closes the proportion gap at runtime. Never retarget a pair as a single baked scene, and never adjust one participant's rig to fit the other. Current count: 0 — this starts only after single clips pass on both pilots.

## 7. Host delivery

- **Godot (primary)**: canonical clips → per-girl AnimationTree via mapping B at import; IK as AnimationTree nodes / SkeletonIK3D (or FABRIK) post-process. One import script, batch, no per-girl hand setup.
- **FiveM**: clips delivered as `.ycd` exports for the GTA ped route (11 GTA roster peds + `mp_f_freemode_01` family) — a separate export from the canonical library, GTA skeleton mapping table maintained alongside B tables. Current `.ycd` count: 0.
- **Per-girl signature finishers**: authored or selected per girl **after** the universal library passes — signatures are an additive layer (override/additive Action on top), never a fork of the base library.

## 8. Definition of 100% for animation

Every clip in the shipped library (UAL 46 + the classified CMU priority set + paired set + signatures) passes §5 playback acceptance on **every exported model**, with the preservation checklist green on every model, and the same clips play in a live Godot match and (as `.ycd`) in FiveM. "Plays on the canonical base" alone is Pilot-1 done, roughly the halfway mark — report it as such.
