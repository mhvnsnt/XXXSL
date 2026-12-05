#!/usr/bin/env python3
"""Retarget bridge profile generator.

Reads each fighter character's model file (GLB / glTF) straight from disk and
writes a mapping profile: every model bone -> a canonical role (the UAL clip
skeleton's bone names) or a procedural class (tail/hair/cloth spring, face,
helper, rest). Neither the model nor the clips are ever edited; the bridge
translates between the two sides at runtime using these profiles.

Run: python3 tools/gen_retarget_profiles.py
Output: data/retarget/profiles/<character>.json + data/retarget/ual_profile.json
"""
import json, os, re, struct, sys

BASE = os.path.join(os.path.dirname(__file__), "..")
CHAR_DIR = os.path.join(BASE, "data", "characters")
OUT_DIR = os.path.join(BASE, "data", "retarget", "profiles")

UAL_BONES = ["root", "pelvis", "spine_01", "spine_02", "spine_03", "neck_01", "Head",
    "clavicle_l", "upperarm_l", "lowerarm_l", "hand_l",
    "index_01_l", "index_02_l", "index_03_l", "index_04_leaf_l",
    "middle_01_l", "middle_02_l", "middle_03_l", "middle_04_leaf_l",
    "pinky_01_l", "pinky_02_l", "pinky_03_l", "pinky_04_leaf_l",
    "ring_01_l", "ring_02_l", "ring_03_l", "ring_04_leaf_l",
    "thumb_01_l", "thumb_02_l", "thumb_03_l", "thumb_04_leaf_l",
    "clavicle_r", "upperarm_r", "lowerarm_r", "hand_r",
    "index_01_r", "index_02_r", "index_03_r", "index_04_leaf_r",
    "middle_01_r", "middle_02_r", "middle_03_r", "middle_04_leaf_r",
    "pinky_01_r", "pinky_02_r", "pinky_03_r", "pinky_04_leaf_r",
    "ring_01_r", "ring_02_r", "ring_03_r", "ring_04_leaf_r",
    "thumb_01_r", "thumb_02_r", "thumb_03_r", "thumb_04_leaf_r",
    "thigh_l", "calf_l", "foot_l", "ball_l", "ball_leaf_l",
    "thigh_r", "calf_r", "foot_r", "ball_r", "ball_leaf_r"]
UAL_SET = set(UAL_BONES)
CORE_ROLES = [b for b in UAL_BONES if not b.endswith(("_leaf_l", "_leaf_r")) and b != "root"]

# Explicit name maps for common source rigs (checked after prefix stripping).
NAME_MAP = {
    # Rigify DEF spine chain (5 links onto UAL's 3 + neck): .003/.004 stay unmapped
    # on purpose (rigid followers) rather than taking a wrong role.
    "spine": "spine_01", "spine.001": "spine_02", "spine.002": "spine_03",
    "neck": "neck_01", "head": "Head", "pelvis": "pelvis",
    # Mixamo
    "hips": "pelvis", "spine1": "spine_02", "spine2": "spine_03",
    "leftshoulder": "clavicle_l", "rightshoulder": "clavicle_r",
    "leftarm": "upperarm_l", "rightarm": "upperarm_r",
    "leftforearm": "lowerarm_l", "rightforearm": "lowerarm_r",
    "lefthand": "hand_l", "righthand": "hand_r",
    "leftupleg": "thigh_l", "rightupleg": "thigh_r",
    "leftleg": "calf_l", "rightleg": "calf_r",
    "leftfoot": "foot_l", "rightfoot": "foot_r",
    "lefttoebase": "ball_l", "righttoebase": "ball_r",
    # DAZ Genesis core (hip handled contextually in classify())
    "abdomenlower": "spine_01", "abdomenupper": "spine_02", "chestlower": "spine_03",
    "chestupper": None, "lshldr": "clavicle_l", "rshldr": "clavicle_r",
    "lforearm": "lowerarm_l", "rforearm": "lowerarm_r",
    "lthigh": "thigh_l", "rthigh": "thigh_r", "lshin": "calf_l", "rshin": "calf_r",
    "lfoot": "foot_l", "rfoot": "foot_r", "ltoe": "ball_l", "rtoe": "ball_r",
}
FINGER_WORDS = {"index": "index", "middle": "middle", "ring": "ring", "pinky": "pinky", "thumb": "thumb"}
FACE_TOKENS = ["eye", "lid", "brow", "lip", "jaw", "tongue", "teeth", "tooth", "cheek",
               "nose", "nostril", "ear", "chin", "forehead", "temple", "squint",
               "nasolabial", "mouth", "glasses", "head_top", "skull"]
SPRING_TOKENS = [("tail", "tail"), ("pony", "hair"), ("braid", "hair"), ("hair", "hair"),
                 ("skirt", "cloth"), ("ribbon", "cloth"), ("cape", "cloth"),
                 ("cloth", "cloth"), ("sash", "cloth"), ("jacket", "cloth"),
                 ("zipper", "cloth"), ("belt", "cloth")]


def strip_prefix(name):
    n = name
    for p in ("DEF-", "ORG-", "MCH-", "DEF_", "mixamorig:", "mixamorig"):
        if n.startswith(p):
            n = n[len(p):]
            break
    return n


def classify(name, all_names, claimed=None):
    """-> ('role', role) | ('class', cls) | ('class', 'rest')
    `claimed` = roles already taken by an exact-name bone (pattern maps then
    pick the next free role in their chain instead of colliding)."""
    if name in UAL_SET:
        return ("role", name)
    low = name.lower()
    # spring appendages first (a 'hair' bone must never take a body role)
    for tok, cls in SPRING_TOKENS:
        if tok in low:
            return ("class", cls)
    if "breast" in low or "pectoral" in low or "boob" in low or low.startswith("butt."):
        return ("class", "sway")
    if "horn" in low or "wing" in low or "antenna" in low:
        return ("class", "rest")
    if low.startswith("mch.") or "facerig" in low:
        return ("class", "helper")
    n = strip_prefix(name)
    nl = n.lower()
    if nl.endswith(".x"):  # exporter suffix variant (spine_02.x)
        return classify(n[:-2], all_names, claimed)
    # ARP tweak-chain segment bones ARE the limb/spine segments on ARP rigs
    m = re.match(r"^(spine|spine-1|chest|neck)\.twk$", nl)
    if m:
        role = {"spine": "spine_01", "spine-1": "spine_02", "chest": "spine_03",
                "neck": "neck_01"}[m.group(1)]
        if claimed is None or role not in claimed:
            return ("role", role)
        return ("class", "helper")
    m = re.match(r"^(upper_arm|forearm|thigh|shin)\.bend\.twk\.([lr])$", nl)
    if m:
        base = {"upper_arm": "upperarm", "forearm": "lowerarm",
                "thigh": "thigh", "shin": "calf"}[m.group(1)]
        return ("role", "%s_%s" % (base, m.group(2)))
    m = re.match(r"^(hand|foot)\.twk\.([lr])$", nl)
    if m:
        return ("role", "%s_%s" % (m.group(1), m.group(2)))
    if ".twk" in low:
        return ("class", "helper")
    # Rigify stretch segments (Master Raven style)
    m = re.match(r"^(arm|forearm)_stretch\.([lr])$", nl)
    if m:
        return ("role", "%s_%s" % ("upperarm" if m.group(1) == "arm" else "lowerarm", m.group(2)))
    # Valve Biped (Source/SFM rigs)
    m = re.match(r"^valvebiped\.bip01_([lr])_(clavicle|upperarm|forearm|hand|thigh|calf|foot|toe0)$", nl)
    if m:
        base = {"clavicle": "clavicle", "upperarm": "upperarm", "forearm": "lowerarm",
                "hand": "hand", "thigh": "thigh", "calf": "calf", "foot": "foot",
                "toe0": "ball"}[m.group(2)]
        return ("role", "%s_%s" % (base, m.group(1)))
    m = re.match(r"^valvebiped\.bip01_(hips|pelvis|spine|spine1|spine2|neck|head)$", nl)
    if m:
        return ("role", {"hips": "root", "pelvis": "pelvis", "spine": "spine_01",
                         "spine1": "spine_02", "spine2": "spine_03",
                         "neck": "neck_01", "head": "Head"}[m.group(1)])
    m = re.match(r"^valvebiped\.bip01_([lr])_finger(\d)(\d?)$", nl)
    if m:
        fing = {"0": "thumb", "1": "index", "2": "middle", "3": "ring", "4": "pinky"}[m.group(2)]
        seg = int(m.group(3)) + 1 if m.group(3) else 1
        role = "%s_0%d_%s" % (fing, seg, m.group(1))
        if role in UAL_SET:
            return ("role", role)
        return ("class", "rest")
    if "_helper" in nl or "__offset" in nl or "__null" in nl or "__swing" in nl:
        return ("class", "helper")
    # Rigify finger chains: f_index.01.L style, and plain thumb.01.L
    m = re.match(r"^(thumb|index|middle|ring|pinky)\.0(\d)\.([lr])$", nl)
    if m:
        role = "%s_0%s_%s" % (m.group(1), m.group(2), m.group(3))
        if role in UAL_SET:
            return ("role", role)
    m = re.match(r"^f_(index|middle|ring|pinky|thumb)\.0(\d)\.([lr])$", nl)
    if m:
        role = "%s_0%s_%s" % (m.group(1), m.group(2), m.group(3))
        if role in UAL_SET:
            return ("role", role)
    # Rigify shoulder = clavicle
    m = re.match(r"^shoulder\.([lr])$", nl)
    if m:
        return ("role", "clavicle_" + m.group(1))
    # Rigify dotted spine: pick the first unclaimed role along the chain
    m = re.match(r"^spine\.(\d+)$", nl)
    if m:
        prefs = ["spine_01", "spine_02", "spine_03"]
        idx = int(m.group(1))
        order = prefs[idx:] + prefs[:idx] if idx < 3 else []
        for role in order:
            if claimed is None or role not in claimed:
                return ("role", role)
        return ("class", "rest")
    if nl == "spine":
        for role in ("spine_01", "spine_02", "spine_03"):
            if claimed is None or role not in claimed:
                return ("role", role)
        return ("class", "rest")
    # finger chains: <finger>_0X_<side> variants and Mixamo LeftHand<Finger>N
    m = re.match(r"^(index|middle|ring|pinky|thumb)_0(\d)_(l|r)$", nl)
    if m:
        role = "%s_0%s_%s" % (m.group(1), m.group(2), m.group(3))
        if role in UAL_SET:
            return ("role", role)
    m = re.match(r"^(left|right)hand(index|middle|ring|pinky|thumb)(\d)$", nl)
    if m:
        side = "l" if m.group(1) == "left" else "r"
        role = "%s_0%s_%s" % (m.group(2), m.group(3), side)
        if role in UAL_SET:
            return ("role", role)
    # DAZ / generic hip: root if a separate pelvis exists, else the pelvis itself
    if nl in ("hip", "hips"):
        has_pelvis = any(strip_prefix(x).lower() == "pelvis" for x in all_names)
        return ("role", "root" if has_pelvis else "pelvis")
    if nl in NAME_MAP:
        role = NAME_MAP[nl]
        return ("role", role) if role else ("class", "rest")
    # side-suffixed basics: thigh.L / thigh_l handled by exact match already;
    # Rigify dotted: thigh.l, upper_arm.l.001 (twist companions -> helper)
    m = re.match(r"^(thigh|shin|foot|toe|upper_arm|forearm|hand|clavicle)\.([lr])(\.\d+)?$", nl)
    if m and not m.group(3):
        base = {"thigh": "thigh", "shin": "calf", "foot": "foot", "toe": "ball",
                "upper_arm": "upperarm", "forearm": "lowerarm", "hand": "hand",
                "clavicle": "clavicle"}[m.group(1)]
        role = "%s_%s" % (base, m.group(2))
        if role in UAL_SET:
            return ("role", role)
    if "twist" in nl or ".001" in nl or ".002" in nl:
        return ("class", "helper")
    for tok in FACE_TOKENS:
        if tok in low:
            return ("class", "face")
    if "toe" in low or "palm" in low or "genital" in low or "anus" in low or "vag" in low:
        return ("class", "rest")
    return ("class", "rest")


def read_gltf_json(path):
    with open(path, "rb") as f:
        data = f.read()
    if data[:4] == b"glTF":
        ln = struct.unpack("<I", data[12:16])[0]
        return json.loads(data[20:20 + ln])
    return json.loads(data.decode("utf-8"))


def skeleton_of(gltf):
    """First skin's joints as (bone_name, parent_name) using node hierarchy."""
    nodes = gltf["nodes"]
    parent = {}
    for i, nd in enumerate(nodes):
        for c in nd.get("children", []):
            parent[c] = i
    skins = gltf.get("skins", [])
    if not skins:
        return []
    joints = []
    for s in skins:  # union of every skin: some exports split the rig per mesh
        for j in s["joints"]:
            if j not in joints:
                joints.append(j)
    out = []
    for j in joints:
        pname = None
        p = parent.get(j)
        while p is not None:
            if p in joints:
                pname = nodes[p].get("name", "")
                break
            p = parent.get(p)
        # Godot sanitizes ':' to '_' in imported bone names; profiles key on
        # the names the runtime will actually see.
        out.append(((nodes[j].get("name", "")).replace(":", "_"),
                    pname.replace(":", "_") if pname else pname))
    return out


def model_path_of_tres(tres_path):
    text = open(tres_path).read()
    ext = dict(re.findall(r'\[ext_resource type="[^"]*" path="([^"]+)" id="([^"]+)"\]', text))
    by_id = {i: p for p, i in ext.items()}
    m = re.search(r'model_scene = ExtResource\("([^"]+)"\)', text)
    if not m:
        return None
    p = by_id.get(m.group(1), "")
    return p.replace("res://modules/fighter3d/", "").replace("res://", "../../")


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    chars = sorted(f[:-5] for f in os.listdir(CHAR_DIR) if f.endswith(".tres"))
    summary = {}
    for cid in chars:
        rel = model_path_of_tres(os.path.join(CHAR_DIR, cid + ".tres"))
        if not rel:
            summary[cid] = {"error": "no model_scene"}
            continue
        path = os.path.normpath(os.path.join(BASE, rel))
        if not os.path.exists(path):
            summary[cid] = {"error": "model file missing: " + rel}
            continue
        if rel.endswith(".scn"):
            # Godot scene models (the stock UAL rigs): identity profile.
            prof = {b: {"role": b} for b in UAL_BONES}
            data = {"character": cid, "model": rel, "bone_count": len(UAL_BONES),
                    "bones": prof, "unmapped_core_roles": [],
                    "note": "stock UAL rig shipped as a Godot scene; identity mapping"}
            with open(os.path.join(OUT_DIR, cid + ".json"), "w") as f:
                json.dump(data, f, indent=1, sort_keys=True)
            summary[cid] = {"bones": len(UAL_BONES), "mapped": len(UAL_BONES),
                            "missing_core": [], "springs": [], "note": "identity (scene)"}
            continue
        try:
            bones = skeleton_of(read_gltf_json(path))
        except Exception as e:
            summary[cid] = {"error": "parse failed: %s" % e}
            continue
        names = [b[0] for b in bones]
        parents = {b[0]: b[1] for b in bones}
        claimed = {n for n in names if n in UAL_SET}
        prof = {}
        roles_used = {}
        for name in names:
            kind, val = classify(name, names, claimed)
            if kind == "role":
                if val in roles_used:  # two bones claim one role: first wins, other rests
                    prof[name] = {"class": "rest", "note": "role %s also claimed by %s" % (val, roles_used[val])}
                else:
                    roles_used[val] = name
                    prof[name] = {"role": val}
            else:
                entry = {"class": val}
                # chain root: highest ancestor (incl. self) with the same spring class
                if val in ("tail", "hair", "cloth"):
                    root = name
                    p = parents.get(name)
                    seen = set()
                    while p and p not in seen:
                        seen.add(p)
                        pk, pv = classify(p, names, claimed)
                        if pk == "class" and pv == val:
                            root = p
                            p = parents.get(p)
                        else:
                            break
                    entry["chain"] = root
                prof[name] = entry
        missing = [r for r in CORE_ROLES if r not in roles_used]
        # Hierarchy sanity: a posable rig nests Head under a neck-class bone.
        # Flat exports (Head hung on the pelvis/root) cannot be animated by
        # ANY name-based system until re-exported with hierarchy intact.
        head_parent = parents.get("Head")
        root_name = names[0] if names else ""
        root_kids = sum(1 for b in names if parents.get(b) == root_name)
        rig_flag = ""
        if head_parent is not None and not any(
                t in head_parent.lower() for t in ("neck", "spine", "chest", "c_neck")):
            rig_flag = "FLAT_OR_BROKEN_HIERARCHY: Head hangs off '%s'; re-export with hierarchy before the bridge can pose this rig" % head_parent
        data = {"character": cid, "model": rel, "bone_count": len(names),
                "bones": prof, "unmapped_core_roles": missing,
                "hierarchy": {"head_parent": head_parent, "root_name": root_name,
                              "root_children": root_kids},
                "rig_flag": rig_flag}
        with open(os.path.join(OUT_DIR, cid + ".json"), "w") as f:
            json.dump(data, f, indent=1, sort_keys=True)
        summary[cid] = {"bones": len(names), "mapped": len(roles_used),
                        "missing_core": missing, "rig_flag": rig_flag,
                        "springs": sorted({v.get("chain") for v in prof.values() if "chain" in v})}
    with open(os.path.join(BASE, "data", "retarget", "ual_profile.json"), "w") as f:
        json.dump({"clip_set": "UAL1 + UAL2 + fight_anims (all authored on the UAL skeleton)",
                   "bones": {b: {"role": b} for b in UAL_BONES}}, f, indent=1, sort_keys=True)
    print(json.dumps(summary, indent=1, sort_keys=True))


if __name__ == "__main__":
    main()
