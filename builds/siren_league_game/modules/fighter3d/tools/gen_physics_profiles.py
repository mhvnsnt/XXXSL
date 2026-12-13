#!/usr/bin/env python3
"""Secondary-physics profile generator.

Reads each fighter's retarget profile (data/retarget/profiles/<id>.json) and
her own model file (the GLB named by model_scene in
data/characters/<id>.tres) and writes a per-model secondary-physics profile
to data/retarget/physics/<id>.json.  Neither the model nor the retarget
profile is ever edited; the runtime bridge reads these profiles to tune its
spring chains (tail / hair / cloth) and soft-tissue springs (sway) per model
instead of using one global set of constants for everybody.

Run:  python3 modules/fighter3d/tools/gen_physics_profiles.py [id ...]
      (no arguments = every profile id)
Output: data/retarget/physics/<id>.json for EVERY profile id.  If a
character has no .tres, no model_scene, or no usable GLB/glTF on disk, the
output is still written, with empty sections and a "note" saying why.

Only the Python standard library is used.  GLB parsing reads the binary
container's JSON chunk; a plain .gltf model (same JSON, no container) is
parsed the same way.  Each node's rest GLOBAL transform is computed by
walking the scene graph from the scene roots, composing TRS matrices
(local matrix = T * R * S when the node has no "matrix" key; a present
"matrix" is used as-is, column-major as stored).  Bone-name matching:
profile keys may use "_" where the GLB uses ":" (and vice versa), so a
profile name that is not found verbatim is retried with "_" <-> ":"
swapped.

GROUPING
--------
Chains: among bones whose profile class is tail/hair/cloth, parent->child
links come from the GLB node hierarchy (a bone's chain parent is its
nearest ancestor node that is also a profile bone of a chain class).  A
chain root is a chain-class bone whose parent is not chain-class.  A chain
follows single chain-class children; on branching the chain ends and each
child starts its own chain.  Chains of >= 2 bones go in "chains"; a lone
chain-class bone goes in "soft" as a single-joint soft entry.

Soft: bones with class "sway", PLUS bones with class "rest" or with no
profile entry at all whose lowercased name contains any of breast, boob,
pectoral, butt, glute -- EXCLUDING any bone that has a "role" and any bone
already in a chain.  Soft bones are grouped into chains by the same parent
rule (a soft bone whose nearest soft ancestor exists joins that chain,
e.g. DEF_Boob.L -> DEF_Boob.L.001 is one 2-joint chain).  Each soft chain
becomes one "soft" entry keyed by its root, joints ordered root -> tip.

DERIVATION (all lengths measured from her own file, in model units)
-------------------------------------------------------------------
Segment lengths: each joint in a chain owns one segment.  Joint j's
segment length is the distance between joint j's and joint j+1's rest
global origins; the tip joint's segment repeats the last measured segment
length (or 0.05 when a chain has a single joint and there is none).

  chain length       = sum of the per-joint segment lengths
  chain segments     = number of joints in the chain
  chain mean_segment = length / segments
  chain radius       = clamp(0.30 * mean_segment, 0.008, 0.060)

Class base values (the game's current proven defaults):
  tail  {damping 0.94, gravity 1.0, shape 0.025}
  hair  {damping 0.93, gravity 0.9, shape 0.050}
  cloth {damping 0.94, gravity 1.0, shape 0.035}

Per-chain adjustment (longer chains drape more and hold shape less):
  shape   *= clamp(0.45 / max(length, 0.05), 0.6, 1.6)
  damping -= 0.02 * clamp(length - 0.3, 0, 1)
  gravity unchanged

chain_classes[<class>] is the length-weighted average of that class's
chains' damping/gravity/shape/radius in this model (classes with no
chains are omitted).  All emitted floats are rounded to 4 decimals.

Soft joints (base = the game's current soft-tissue preset: stiffness 2.4,
drag 0.4, gravity 0.5) use a Wiggle-2 style gradient, stiff at the base
and loose at the tip.  For joint j of n (0-based), t = j / max(n-1, 1):
  stiffness factor = lerp(1.35, 0.55, t) when n > 1, else 1.0
  joint stiffness  = 2.4 * stiffness factor
  joint drag       = 0.4 * lerp(0.85, 1.25, t)   (tips drag more)
  joint gravity    = 0.5 * lerp(0.8, 1.15, t)
  joint radius     = clamp(0.5 * its segment length, 0.02, 0.09)
The soft entry's root values are joint 0's values.
"""
import json
import math
import os
import re
import struct
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
FIGHTER_DIR = os.path.normpath(os.path.join(SCRIPT_DIR, ".."))
PROJ_ROOT = os.path.normpath(os.path.join(FIGHTER_DIR, "..", ".."))
PROFILE_DIR = os.path.join(FIGHTER_DIR, "data", "retarget", "profiles")
CHAR_DIR = os.path.join(FIGHTER_DIR, "data", "characters")
OUT_DIR = os.path.join(FIGHTER_DIR, "data", "retarget", "physics")

CHAIN_CLASSES = ("tail", "hair", "cloth")
CLASS_BASE = {
    "tail": {"damping": 0.94, "gravity": 1.0, "shape": 0.025},
    "hair": {"damping": 0.93, "gravity": 0.9, "shape": 0.050},
    "cloth": {"damping": 0.94, "gravity": 1.0, "shape": 0.035},
}
SOFT_BASE = {"stiffness": 2.4, "drag": 0.4, "gravity": 0.5}
SOFT_KEYWORDS = ("breast", "boob", "pectoral", "butt", "glute")


def clamp(v, lo, hi):
    return max(lo, min(hi, v))


def lerp(a, b, t):
    return a + (b - a) * t


def r4(v):
    return round(float(v), 4)


# ---------------------------------------------------------------- matrices
# 4x4 matrices are kept as row-major lists of 16 floats.

def mat_identity():
    return [1.0, 0.0, 0.0, 0.0,
            0.0, 1.0, 0.0, 0.0,
            0.0, 0.0, 1.0, 0.0,
            0.0, 0.0, 0.0, 1.0]


def mat_mul(a, b):
    out = [0.0] * 16
    for r in range(4):
        for c in range(4):
            out[r * 4 + c] = sum(a[r * 4 + k] * b[k * 4 + c] for k in range(4))
    return out


def mat_from_trs(node):
    if "matrix" in node:
        m = node["matrix"]  # glTF stores matrices column-major
        return [m[0], m[4], m[8], m[12],
                m[1], m[5], m[9], m[13],
                m[2], m[6], m[10], m[14],
                m[3], m[7], m[11], m[15]]
    t = node.get("translation", [0.0, 0.0, 0.0])
    q = node.get("rotation", [0.0, 0.0, 0.0, 1.0])
    s = node.get("scale", [1.0, 1.0, 1.0])
    x, y, z, w = q
    rot = [
        1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w), 0.0,
        2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w), 0.0,
        2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y), 0.0,
        0.0, 0.0, 0.0, 1.0,
    ]
    scale = [s[0], 0.0, 0.0, 0.0,
             0.0, s[1], 0.0, 0.0,
             0.0, 0.0, s[2], 0.0,
             0.0, 0.0, 0.0, 1.0]
    trans = [1.0, 0.0, 0.0, t[0],
             0.0, 1.0, 0.0, t[1],
             0.0, 0.0, 1.0, t[2],
             0.0, 0.0, 0.0, 1.0]
    return mat_mul(trans, mat_mul(rot, scale))


# ------------------------------------------------------------------- GLB

def read_gltf_json(path):
    with open(path, "rb") as f:
        data = f.read()
    if data[:4] == b"glTF":
        if len(data) < 20:
            raise ValueError("truncated GLB header")
        ln = struct.unpack("<I", data[12:16])[0]
        return json.loads(data[20:20 + ln])
    return json.loads(data.decode("utf-8"))


def scene_graph(gltf):
    """-> (origins, parent) : node index -> rest global origin / parent index.

    Walks the scene graph from the scene roots composing global transforms;
    any node not reached from a scene root is then walked from its own
    ancestor chain so no named node is left without a transform.
    """
    nodes = gltf.get("nodes", [])
    parent = {}
    for i, nd in enumerate(nodes):
        for c in nd.get("children", []):
            parent[c] = i
    globals_ = {}

    def visit(idx, parent_global):
        g = mat_mul(parent_global, mat_from_trs(nodes[idx]))
        globals_[idx] = g
        for c in nodes[idx].get("children", []):
            visit(c, g)

    scenes = gltf.get("scenes", [])
    roots = []
    if scenes:
        roots = scenes[gltf.get("scene", 0)].get("nodes", [])
    for r in roots:
        if r not in globals_:
            visit(r, mat_identity())
    for i in range(len(nodes)):  # nodes unreachable from the scene roots
        if i in globals_:
            continue
        chain = []
        p = i
        seen = set()
        while p is not None and p not in globals_ and p not in seen:
            seen.add(p)
            chain.append(p)
            p = parent.get(p)
        g = globals_[p] if p is not None and p in globals_ else mat_identity()
        for idx in reversed(chain):
            g = mat_mul(g, mat_from_trs(nodes[idx]))
            globals_[idx] = g
    origins = {i: (g[3], g[7], g[11]) for i, g in globals_.items()}
    return origins, parent


# ------------------------------------------------------------------ .tres

def model_path_of_tres(tres_path):
    """Absolute path of the .tres's model_scene, or (None, reason)."""
    if not os.path.exists(tres_path):
        return None, "no character .tres found"
    text = open(tres_path).read()
    ext = dict(re.findall(
        r'\[ext_resource[^\]]*path="([^"]+)"[^\]]*id="([^"]+)"', text))
    by_id = {i: p for p, i in ext.items()}
    # tolerate id-before-path attribute order too
    for p, i in re.findall(
            r'\[ext_resource[^\]]*id="([^"]+)"[^\]]*path="([^"]+)"', text):
        by_id.setdefault(p, i)
    m = re.search(r'model_scene\s*=\s*ExtResource\("([^"]+)"\)', text)
    if not m:
        return None, "no model_scene in .tres"
    res = by_id.get(m.group(1))
    if not res:
        return None, "model_scene ext_resource %s not found in .tres" % m.group(1)
    if not res.startswith("res://"):
        return None, "model_scene path is not a res:// path: %s" % res
    return os.path.join(PROJ_ROOT, res[len("res://"):]), res


# --------------------------------------------------------------- grouping

def build_chains(ordered_names, parent_of):
    """Split a set of bones into chains.

    parent_of maps a bone name to its nearest ancestor (within the same
    set) or None.  A chain starts at a bone with no parent in the set, or
    at a child of a branching bone; it follows single children and ends
    at a leaf or at a branching bone.  Every bone lands in exactly one
    chain.  Returns a list of chains (each a list of names, root -> tip),
    in the order their roots appear in ordered_names.
    """
    children = {n: [] for n in ordered_names}
    for n in ordered_names:
        p = parent_of.get(n)
        if p is not None:
            children[p].append(n)
    starts = [n for n in ordered_names
              if parent_of.get(n) is None or len(children[parent_of[n]]) > 1]
    chains = []
    used = set()
    for s in starts:
        chain = [s]
        used.add(s)
        cur = s
        while len(children[cur]) == 1:
            nxt = children[cur][0]
            if nxt in used:
                break
            chain.append(nxt)
            used.add(nxt)
            cur = nxt
        chains.append(chain)
    for n in ordered_names:  # only reachable through a cycle; stay complete
        if n not in used:
            chains.append([n])
            used.add(n)
    return chains


def segment_lengths(chain, origins_by_name):
    """Per-joint segment lengths: distance to the next joint's rest global
    origin; the tip repeats the last segment (0.05 if there is none)."""
    segs = []
    for a, b in zip(chain, chain[1:]):
        pa, pb = origins_by_name[a], origins_by_name[b]
        segs.append(math.dist(pa, pb))
    segs.append(segs[-1] if segs else 0.05)
    return segs


def soft_entry(chain, origins_by_name):
    segs = segment_lengths(chain, origins_by_name)
    n = len(chain)
    joints = []
    for j, name in enumerate(chain):
        t = j / max(n - 1, 1)
        factor = lerp(1.35, 0.55, t) if n > 1 else 1.0
        joints.append({
            "bone": name,
            "stiffness": r4(SOFT_BASE["stiffness"] * factor),
            "drag": r4(SOFT_BASE["drag"] * lerp(0.85, 1.25, t)),
            "gravity": r4(SOFT_BASE["gravity"] * lerp(0.8, 1.15, t)),
            "radius": r4(clamp(0.5 * segs[j], 0.02, 0.09)),
        })
    root = joints[0]
    return {"stiffness": root["stiffness"], "drag": root["drag"],
            "gravity": root["gravity"], "radius": root["radius"],
            "joints": joints}


# ------------------------------------------------------------------- main

def generate(cid):
    out = {"version": 1, "character": cid,
           "chain_classes": {}, "chains": {}, "soft": {}}
    with open(os.path.join(PROFILE_DIR, cid + ".json")) as f:
        profile = json.load(f)
    bones = profile.get("bones", {})

    path, extra = model_path_of_tres(os.path.join(CHAR_DIR, cid + ".tres"))
    if path is None:
        out["note"] = extra
        return out
    res_path = extra
    if not os.path.exists(path):
        out["note"] = "GLB not found: %s (model_scene in .tres)" % res_path
        return out
    if not path.lower().endswith((".glb", ".gltf")):
        out["note"] = "model_scene is not a GLB: %s" % res_path
        return out
    try:
        gltf = read_gltf_json(path)
        origins, parent_idx = scene_graph(gltf)
    except Exception as e:
        out["note"] = "GLB parse failed for %s: %s" % (res_path, e)
        return out
    nodes = gltf.get("nodes", [])

    # Map every GLB node name to its node index, and every profile name to
    # the node index it refers to ("_" <-> ":" retry on a miss).
    node_by_name = {}
    for i, nd in enumerate(nodes):
        nm = nd.get("name")
        if nm is not None and nm not in node_by_name:
            node_by_name[nm] = i

    def find_node(profile_name):
        if profile_name in node_by_name:
            return node_by_name[profile_name]
        swapped = profile_name.replace("_", ":")
        if swapped in node_by_name:
            return node_by_name[swapped]
        swapped = profile_name.replace(":", "_")
        if swapped in node_by_name:
            return node_by_name[swapped]
        return None

    # Canonical key for a node: the profile name when the node has one,
    # otherwise the GLB node name verbatim.
    node_key = {}
    origins_by_name = {}
    for name in bones:
        idx = find_node(name)
        if idx is not None and idx in origins:
            node_key[idx] = name
            origins_by_name[name] = origins[idx]
    for i, nd in enumerate(nodes):
        nm = nd.get("name")
        if nm is not None and i in origins and i not in node_key:
            node_key[i] = nm
            origins_by_name.setdefault(nm, origins[i])

    def nearest_ancestor_key(idx, wanted_keys):
        """Key of the nearest ancestor node whose key is in wanted_keys."""
        seen = set()
        p = parent_idx.get(idx)
        while p is not None and p not in seen:
            seen.add(p)
            k = node_key.get(p)
            if k in wanted_keys:
                return k
            p = parent_idx.get(p)
        return None

    idx_of_key = {}
    for idx, key in node_key.items():
        idx_of_key.setdefault(key, idx)

    # ---- chains (tail / hair / cloth) --------------------------------
    chain_bones = [n for n, e in bones.items()
                   if e.get("class") in CHAIN_CLASSES and n in idx_of_key]
    chain_set = set(chain_bones)
    chain_parent = {n: nearest_ancestor_key(idx_of_key[n], chain_set)
                    for n in chain_bones}
    chain_groups = build_chains(chain_bones, chain_parent)

    in_chain = set()
    class_totals = {}  # class -> [sum(value*length), sum(length)] per field
    for group in chain_groups:
        if len(group) < 2:
            continue
        cls = bones[group[0]].get("class")
        segs = segment_lengths(group, origins_by_name)
        length = sum(segs)
        mean_segment = length / len(group)
        base = CLASS_BASE[cls]
        values = {
            "damping": base["damping"] - 0.02 * clamp(length - 0.3, 0, 1),
            "gravity": base["gravity"],
            "shape": base["shape"] * clamp(0.45 / max(length, 0.05), 0.6, 1.6),
            "radius": clamp(0.30 * mean_segment, 0.008, 0.060),
        }
        out["chains"][group[0]] = {
            "class": cls,
            "segments": len(group),
            "length": r4(length),
            "mean_segment": r4(mean_segment),
            "damping": r4(values["damping"]),
            "gravity": r4(values["gravity"]),
            "shape": r4(values["shape"]),
            "radius": r4(values["radius"]),
        }
        in_chain.update(group)
        tot = class_totals.setdefault(
            cls, {"w": 0.0, "damping": 0.0, "gravity": 0.0,
                  "shape": 0.0, "radius": 0.0})
        tot["w"] += length
        for k in ("damping", "gravity", "shape", "radius"):
            tot[k] += values[k] * length
    for cls in CHAIN_CLASSES:
        if cls in class_totals and class_totals[cls]["w"] > 0:
            tot = class_totals[cls]
            out["chain_classes"][cls] = {
                k: r4(tot[k] / tot["w"])
                for k in ("damping", "gravity", "shape", "radius")}

    # ---- soft ---------------------------------------------------------
    soft_names = []
    for name, entry in bones.items():
        if name in in_chain or "role" in entry or name not in idx_of_key:
            continue
        cls = entry.get("class")
        if cls == "sway":
            soft_names.append(name)
        elif cls == "rest" and any(k in name.lower() for k in SOFT_KEYWORDS):
            soft_names.append(name)
    # GLB bones with no profile entry at all
    for idx, key in node_key.items():
        if key in bones or key in in_chain or key in soft_names:
            continue
        if key not in idx_of_key:
            continue
        if any(k in key.lower() for k in SOFT_KEYWORDS):
            soft_names.append(key)
    # keep profile order first, then GLB order for the no-entry bones
    soft_set = set(soft_names)
    soft_parent = {n: nearest_ancestor_key(idx_of_key[n], soft_set)
                   for n in soft_names}
    for group in build_chains(soft_names, soft_parent):
        out["soft"][group[0]] = soft_entry(group, origins_by_name)

    # Lone chain-class bones get spring (soft) treatment instead.
    for group in chain_groups:
        if len(group) == 1 and group[0] not in out["soft"]:
            out["soft"][group[0]] = soft_entry(group, origins_by_name)

    return out


def main():
    ids = sys.argv[1:]
    if not ids:
        ids = sorted(f[:-5] for f in os.listdir(PROFILE_DIR)
                     if f.endswith(".json"))
    os.makedirs(OUT_DIR, exist_ok=True)
    for cid in ids:
        out = generate(cid)
        with open(os.path.join(OUT_DIR, cid + ".json"), "w") as f:
            json.dump(out, f, indent=1, sort_keys=False)
            f.write("\n")
        summary = "chains=%d soft=%d classes=%s" % (
            len(out["chains"]), len(out["soft"]),
            ",".join(sorted(out["chain_classes"])) or "-")
        if "note" in out:
            summary += " NOTE: " + out["note"]
        print("%s: %s" % (cid, summary))
    print("wrote %d file(s) to %s" % (len(ids), OUT_DIR))


if __name__ == "__main__":
    main()
