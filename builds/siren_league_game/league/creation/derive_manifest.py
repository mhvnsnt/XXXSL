#!/usr/bin/env python3
"""Derive models/manifests/<slug>.json for in-game GLBs that lack one.

The export lane's manifests (e.g. marisa.json) carry provenance this lane
cannot know (source blend, renames). This script fills ONLY the fields that
are facts of the GLB itself, in the same schema, so the standard package
generator (league/creation/build_packages.py) can run:
  slug, glb, glb_bytes, height_m (world-space bounds, node transforms applied), glb_bones
  (union of skin joints), meshes[{mesh, verts, carried, shape_keys_*}],
  core_coverage (of the 22 UAL core names, exact bone-name match).
A notes entry marks the manifest as GLB-derived; the export lane's full
manifest supersedes it when it lands.
"""
import json, math, os, struct, sys

ROOT = os.path.join(os.path.dirname(__file__), "..", "..")
MODELS = os.path.join(ROOT, "models")

CORE22 = ['pelvis', 'spine_01', 'spine_02', 'spine_03', 'neck_01', 'Head',
          'clavicle_l', 'upperarm_l', 'lowerarm_l', 'hand_l',
          'clavicle_r', 'upperarm_r', 'lowerarm_r', 'hand_r',
          'thigh_l', 'calf_l', 'foot_l', 'ball_l',
          'thigh_r', 'calf_r', 'foot_r', 'ball_r']


def glb_json(path):
    with open(path, "rb") as f:
        head = f.read(20)
        clen = struct.unpack("<I", head[12:16])[0]
        return json.loads(f.read(clen))


def mat_mul(a, b):
    return [[sum(a[r][k] * b[k][c] for k in range(4)) for c in range(4)]
            for r in range(4)]


def node_matrix(n):
    if "matrix" in n:
        m = n["matrix"]  # column-major
        return [[m[c * 4 + r] for c in range(4)] for r in range(4)]
    t = n.get("translation", [0, 0, 0])
    q = n.get("rotation", [0, 0, 0, 1])
    s = n.get("scale", [1, 1, 1])
    x, y, z, w = q
    rot = [
        [1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w), 0],
        [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w), 0],
        [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y), 0],
        [0, 0, 0, 1],
    ]
    for r in range(3):
        for c in range(3):
            rot[r][c] *= s[c]
    rot[0][3], rot[1][3], rot[2][3] = t
    return rot


def world_bounds(j):
    """World-space Y extent over all mesh primitives (node transforms applied)."""
    nodes = j.get("nodes", [])
    parent = {}
    for i, n in enumerate(nodes):
        for c in n.get("children", []):
            parent[c] = i
    cache = {}

    def global_mat(i):
        if i not in cache:
            m = node_matrix(nodes[i])
            if i in parent:
                m = mat_mul(global_mat(parent[i]), m)
            cache[i] = m
        return cache[i]

    ymin, ymax = None, None
    for i, n in enumerate(nodes):
        if "mesh" not in n:
            continue
        gm = global_mat(i)
        for prim in j["meshes"][n["mesh"]].get("primitives", []):
            acc = j["accessors"][prim["attributes"]["POSITION"]]
            if "min" not in acc:
                continue
            lo, hi = acc["min"], acc["max"]
            for cx in (lo[0], hi[0]):
                for cy in (lo[1], hi[1]):
                    for cz in (lo[2], hi[2]):
                        wy = gm[1][0] * cx + gm[1][1] * cy + gm[1][2] * cz + gm[1][3]
                        ymin = wy if ymin is None else min(ymin, wy)
                        ymax = wy if ymax is None else max(ymax, wy)
    return ymin, ymax


def main(slugs):
    for slug in slugs:
        path = os.path.join(MODELS, slug + ".glb")
        j = glb_json(path)
        nodes = j.get("nodes", [])
        joints = []
        for s in j.get("skins", []):
            for jt in s["joints"]:
                if jt not in joints:
                    joints.append(jt)
        bone_names = [nodes[n].get("name", "") for n in joints]
        meshes = []
        for m in j.get("meshes", []):
            verts = 0
            targets = (m.get("extras") or {}).get("targetNames") or []
            for prim in m.get("primitives", []):
                acc = j["accessors"][prim["attributes"]["POSITION"]]
                verts = max(verts, acc.get("count", 0))
            meshes.append({"mesh": m.get("name", "?"), "verts": verts,
                           "carried": True,
                           "shape_keys_source": len(targets),
                           "shape_keys_carried": len(targets)})
        ymin, ymax = world_bounds(j)
        man = {
            "slug": slug,
            "glb": slug + ".glb",
            "glb_bytes": os.path.getsize(path),
            "height_m": round(ymax - ymin, 3) if ymax is not None else None,
            "glb_bones": len(joints),
            "core_coverage": [c for c in CORE22 if c in bone_names],
            "meshes": meshes,
            "notes": ["Derived from the in-game GLB by the package lane "
                      "(2026-12-08) so build_packages.py can run; the "
                      "export lane's full manifest supersedes this when "
                      "it lands."],
        }
        out = os.path.join(MODELS, "manifests", slug + ".json")
        with open(out, "w") as f:
            json.dump(man, f, indent=1)
        print("%s: bones=%d meshes=%d height=%s core22=%d" %
              (slug, man["glb_bones"], len(meshes), man["height_m"],
               len(man["core_coverage"])))


if __name__ == "__main__":
    main(sys.argv[1:])
