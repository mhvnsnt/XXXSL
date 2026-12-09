#!/usr/bin/env python3
"""Laura retarget profile: regenerate + audit-correct.

Base pass = the module's own generator code (gen_retarget_profiles.py:
skeleton_of + classify), run directly on her in-game GLB because the
fighter3d .tres layer that normally drives it is missing from this
machine (SYSTEMS_MODES_GAPFILL_REPORT §3).

Audit correction (the reason this script exists): Laura's GLB carries
TWO skins. Skin 0 (174 joints, Capcom-style names: spine, upper_arm.L,
...) skins ONLY the eyebrows mesh; skin 1 (949 joints, full Rigify)
skins the Body and every other mesh. The stock classify() walks skin 0
first, so every body role lands on bones that deform nothing but the
eyebrows. The correction moves every role to the Rigify DEF- deform
bone of skin 1 that actually carries the body weights, following the
generator's own conflict-note convention for the demoted bones.
Rigify spine convention: DEF-spine = pelvis, .001/.002/.003 =
spine_01/02/03, .004/.005 = neck segments (neck_01 -> .004, .005 stays
a rigid follower), .006 = head.
"""
import json, os, struct, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
import gen_retarget_profiles as G

GLB = os.path.normpath(os.path.join(HERE, "..", "..", "..", "..", "models",
                                    "laura_matsuda.glb"))
OUT = os.path.join(HERE, "profiles", "laura.json")

# role -> the DEF- deform bone that carries it (skin 1)
CORRECTIONS = {
    "pelvis": "DEF-spine",
    "spine_01": "DEF-spine.001", "spine_02": "DEF-spine.002",
    "spine_03": "DEF-spine.003",
    "neck_01": "DEF-spine.004", "Head": "DEF-spine.006",
    "clavicle_l": "DEF-shoulder.L", "clavicle_r": "DEF-shoulder.R",
    "upperarm_l": "DEF-upper_arm.L", "upperarm_r": "DEF-upper_arm.R",
    "lowerarm_l": "DEF-forearm.L", "lowerarm_r": "DEF-forearm.R",
    "hand_l": "DEF-hand.L", "hand_r": "DEF-hand.R",
    "thigh_l": "DEF-thigh.L", "thigh_r": "DEF-thigh.R",
    "calf_l": "DEF-shin.L", "calf_r": "DEF-shin.R",
    "foot_l": "DEF-foot.L", "foot_r": "DEF-foot.R",
    "ball_l": "DEF-toe.L", "ball_r": "DEF-toe.R",
}
for side, S in (("l", "L"), ("r", "R")):
    for fing, src in (("index", "f_index"), ("middle", "f_middle"),
                      ("ring", "f_ring"), ("pinky", "f_pinky"),
                      ("thumb", "thumb")):
        for seg in (1, 2, 3):
            CORRECTIONS["%s_0%d_%s" % (fing, seg, side)] = \
                "DEF-%s.0%d.%s" % (src, seg, S)


def main():
    gltf = G.read_gltf_json(GLB)
    bones = G.skeleton_of(gltf)
    names = [b[0] for b in bones]
    parents = {b[0]: b[1] for b in bones}
    claimed = {n for n in names if n in G.UAL_SET}
    prof, roles_used = {}, {}
    for name in names:
        kind, val = G.classify(name, names, claimed)
        if kind == "role":
            if val in roles_used:
                prof[name] = {"class": "rest",
                              "note": "role %s also claimed by %s"
                                      % (val, roles_used[val])}
            else:
                roles_used[val] = name
                prof[name] = {"role": val}
        else:
            entry = {"class": val}
            if val in ("tail", "hair", "cloth"):
                root = name
                p = parents.get(name)
                seen = set()
                while p and p not in seen:
                    seen.add(p)
                    pk, pv = G.classify(p, names, claimed)
                    if pk == "class" and pv == val:
                        root = p
                        p = parents.get(p)
                    else:
                        break
                entry["chain"] = root
            prof[name] = entry
    stock_missing = [r for r in G.CORE_ROLES if r not in roles_used]
    print("stock generator pass: roles=%d missing_core=%s"
          % (len(roles_used), stock_missing))
    print("stock body-core holders (skin0 trap):",
          {r: roles_used.get(r) for r in
           ("pelvis", "spine_01", "upperarm_l", "thigh_l", "Head")})

    # ---- audit correction: roles -> DEF- deform bones of skin 1
    name_set = set(names)
    for role, target in sorted(CORRECTIONS.items()):
        assert target in name_set, "correction target missing: " + target
        holder = roles_used.get(role)
        if holder == target:
            continue
        if holder is not None:
            prof[holder] = {"class": "rest",
                            "note": "role %s also claimed by %s"
                                    % (role, target)}
        prof[target] = {"role": role}
        roles_used[role] = target
    missing = [r for r in G.CORE_ROLES if r not in roles_used]
    head_parent = parents.get(CORRECTIONS["Head"])
    root_name = names[0] if names else ""
    root_kids = sum(1 for b in names if parents.get(b) == root_name)
    data = {"character": "laura",
            "model": "../../models/laura_matsuda.glb",
            "bone_count": len(names),
            "bones": prof,
            "unmapped_core_roles": missing,
            "hierarchy": {"head_parent": head_parent,
                          "root_name": root_name,
                          "root_children": root_kids},
            "rig_flag": "",
            "audit_note": "Regenerated 2026-12-08 from the in-game GLB "
                          "with gen_retarget_profiles.py's own classify() "
                          "plus an audit correction: the stock pass puts "
                          "body roles on skin 0 (eyebrows-only rig); all "
                          "roles were moved to the Rigify DEF- deform "
                          "bones of skin 1, which skins the Body mesh."}
    with open(OUT, "w") as f:
        json.dump(data, f, indent=1, sort_keys=True)
    print("corrected: roles=%d missing_core=%s" % (len(roles_used), missing))
    print("22-core:", {r: roles_used.get(r) for r in
                       ['pelvis', 'spine_01', 'spine_02', 'spine_03',
                        'neck_01', 'Head', 'clavicle_l', 'upperarm_l',
                        'lowerarm_l', 'hand_l', 'clavicle_r', 'upperarm_r',
                        'lowerarm_r', 'hand_r', 'thigh_l', 'calf_l',
                        'foot_l', 'ball_l', 'thigh_r', 'calf_r', 'foot_r',
                        'ball_r']})


if __name__ == "__main__":
    main()
