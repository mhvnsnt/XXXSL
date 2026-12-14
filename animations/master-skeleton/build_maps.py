#!/usr/bin/env python3
"""Build mapping table B (master skeleton -> girl rig) for each girl.

Master skeleton = the Quaternius UAL rig (Rigify DEF- names, the rig every
UAL clip and every CMU batch-2 clip is stored on). Each girl keeps her own
full rig; this table only says which of HER bones follow which master bone.
Bones not in the table are left exactly as they are (rest / their own
physics). Nothing is renamed, merged or deleted.

Usage: python3 build_maps.py <girl.glb> <girl_id> <family> <out.json>
"""
import json, struct, sys

def joints(path):
    with open(path, 'rb') as f:
        f.read(12); ln, _ = struct.unpack('<II', f.read(8)); j = json.loads(f.read(ln))
    s = set()
    for sk in j.get('skins', []):
        s |= {j['nodes'][i].get('name', '') for i in sk['joints']}
    return s

FINGERS = (("f_index", "Index"), ("f_middle", "Mid"), ("f_ring", "Ring"),
           ("f_pinky", "Pinky"), ("thumb", "Thumb"))

def rigify(have):
    m = {"DEF-hips": ["DEF-spine"], "DEF-spine.001": ["DEF-spine.001"],
         "DEF-spine.002": ["DEF-spine.002"],
         "DEF-spine.003": ["DEF-spine.003"]}
    m["DEF-neck"] = ["DEF-spine.004", "DEF-spine.005"] if "DEF-spine.004" in have else ["neck"]
    m["DEF-head"] = ["DEF-spine.006"] if "DEF-spine.006" in have else ["head"]
    for s in "LR":
        m[f"DEF-shoulder.{s}"] = [f"DEF-shoulder.{s}"]
        m[f"DEF-upper_arm.{s}"] = [f"DEF-upper_arm.{s}", f"DEF-upper_arm.{s}.001"]
        m[f"DEF-forearm.{s}"] = [f"DEF-forearm.{s}", f"DEF-forearm.{s}.001"]
        m[f"DEF-hand.{s}"] = [f"DEF-hand.{s}"]
        for f, _ in FINGERS:
            for seg in ("01", "02", "03"):
                m[f"DEF-{f}.{seg}.{s}"] = [f"DEF-{f}.{seg}.{s}"]
        m[f"DEF-thigh.{s}"] = [f"DEF-thigh.{s}", f"DEF-thigh.{s}.001"]
        m[f"DEF-shin.{s}"] = [f"DEF-shin.{s}", f"DEF-shin.{s}.001"]
        m[f"DEF-foot.{s}"] = [f"DEF-foot.{s}"]
        m[f"DEF-toe.{s}"] = [f"DEF-toe.{s}"]
    return m, "DEF-spine", "DEF-thigh.L", "DEF-shin.L"

def daz(have, name):
    # name(side_letter, part) -> bone name in this DAZ flavour
    m = {"DEF-hips": ["hip"], "DEF-spine.001": ["abdomenLower"],
         "DEF-spine.002": ["abdomenUpper"],
         "DEF-spine.003": ["chestLower", "chestUpper"],
         "DEF-neck": ["neckLower", "neckUpper"], "DEF-head": ["head"]}
    for s in "LR":
        n = lambda part: name(s, part)
        m[f"DEF-shoulder.{s}"] = [n("Collar")]
        m[f"DEF-upper_arm.{s}"] = [n("ShldrBend"), n("ShldrTwist")]
        m[f"DEF-forearm.{s}"] = [n("ForearmBend"), n("ForearmTwist")]
        m[f"DEF-hand.{s}"] = [n("Hand")]
        for f, pf in FINGERS:
            for seg in ("1", "2", "3"):
                m[f"DEF-{f}.0{seg}.{s}"] = [n(f"{pf}{seg}")]
        m[f"DEF-thigh.{s}"] = [n("ThighBend"), n("ThighTwist")]
        m[f"DEF-shin.{s}"] = [n("Shin")]
        m[f"DEF-foot.{s}"] = [n("Foot"), n("Metatarsals")]
        m[f"DEF-toe.{s}"] = [n("Toe")]
    return m, "hip", name("L", "ThighBend"), name("L", "Shin")

def marisa(have):
    m = {"DEF-hips": ["C_Spine1"], "DEF-spine.001": ["C_Hip"],
         "DEF-spine.002": ["C_Spine2"], "DEF-spine.003": ["C_Chest"],
         "DEF-neck": ["C_Neck", "C_Neck1"], "DEF-head": ["C_Head"]}
    for s in "LR":
        m[f"DEF-shoulder.{s}"] = [f"{s}_Shoulder"]
        m[f"DEF-upper_arm.{s}"] = [f"{s}_UpperArm"]
        m[f"DEF-forearm.{s}"] = [f"{s}_ForeArm"]
        m[f"DEF-hand.{s}"] = [f"{s}_Hand"]
        m[f"DEF-thigh.{s}"] = [f"{s}_Thigh"]
        m[f"DEF-shin.{s}"] = [f"{s}_Knee"]
        m[f"DEF-foot.{s}"] = [f"{s}_Foot"]
        m[f"DEF-toe.{s}"] = [f"{s}_Toe"]
    return m, "C_Spine1", "L_Thigh", "L_Knee"

def lucia_sk1p(have):
    m = {"DEF-hips": ["hip"], "DEF-spine.001": ["DEF-spine"],
         "DEF-spine.002": ["DEF-spine-1"],
         "DEF-spine.003": ["DEF-chest", "DEF-chest-1"],
         "DEF-neck": ["neck", "neck-1"], "DEF-head": ["head"]}
    for s in "LR":
        m[f"DEF-shoulder.{s}"] = [f"shoulder.{s}"]
        m[f"DEF-upper_arm.{s}"] = [f"upper_arm.{s}"]
        m[f"DEF-forearm.{s}"] = [f"forearm.{s}"]
        m[f"DEF-hand.{s}"] = [f"hand.{s}"]
        m[f"DEF-thigh.{s}"] = [f"thigh.{s}"]
        m[f"DEF-shin.{s}"] = [f"shin.{s}"]
        m[f"DEF-foot.{s}"] = [f"foot.{s}"]
        m[f"DEF-toe.{s}"] = [f"toe.{s}"]
    return m, "hip", "thigh.L", "shin.L"

FAM = {
    "rigify": rigify,
    "daz_g8": lambda h: daz(h, lambda s, p: s.lower() + p),
    "daz_suffix": lambda h: daz(h, lambda s, p: f"{p}.{s.lower()}"),
    "marisa": marisa,
    "lucia_sk1p": lucia_sk1p,
}

glb, girl, fam, out = sys.argv[1:5]
have = joints(glb)
m, trans, leg_a, leg_b = FAM[fam](have)
kept, dropped = {}, []
for src, tgts in m.items():
    t = [x for x in tgts if x in have]
    dropped += [x for x in tgts if x not in have]
    if t:
        kept[src] = t
for need in (trans, leg_a, leg_b):
    if need not in have:
        raise SystemExit(f"{girl}: core bone {need} not in her rig")
json.dump({"girl": girl, "family": fam, "master": "Quaternius UAL (Rigify DEF-)",
           "translation_target": trans, "leg_a": leg_a, "leg_b": leg_b,
           "map": kept, "not_in_rig_left_unmapped": dropped,
           "girl_bones_total": len(have),
           "girl_bones_driven": sum(len(v) for v in kept.values())},
          open(out, "w"), indent=1)
print(girl, fam, "driven", sum(len(v) for v in kept.values()), "of", len(have),
      "| master bones used", len(kept), "| missing", dropped[:12])
