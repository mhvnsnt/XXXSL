#!/usr/bin/env python3
# verify_glb.py — independent after-sheet verifier for CMU batch-1 GLBs
#
# Pure-Python glTF reader (stdlib only — no Blender, no pygltflib, no
# trimesh). It checks the EXPORTED .glb file, not Blender's internal
# state, against the preservation sheet in CMU_BATCH1_REPORT.md section 3:
#
#   * exactly 1 animation, named CMU_<SS_TT>_on_QuaterniusFemale
#   * 195 channels (65 joints x translation/rotation/scale)
#   * 65 joints; joint name-list hash AND joint hierarchy hash identical
#     to the canonical base GLB
#   * 0 morph targets
#   * mesh vertex counts 912 / 556 / 7,380 (the base carries 912 / 556 /
#     7,376; the +4 on the third mesh is the pilot-documented Blender
#     glTF round-trip seam re-split — control-tested, retarget geometry
#     delta = 0)
#   * 129/129 motion channels varying (65 rotation + 64 translation at
#     eps 1e-4; the root translation and all 65 scale channels are
#     constant by construction — root motion lives on the pelvis)
#   * core bone-length deviation <= 2% (world-pose reconstruction at
#     every key time; finger chains excluded because Blender's exporter
#     bakes finger translations in its own convention — finger skeleton
#     identity is still hash-checked above)
#   * max joint radius from pelvis <= 3 m (no exploded limbs)
#   * min pelvis height >= -0.05 m, glTF Y-up (no floor clipping)
#   * key count and duration match selection.json when given
#
# Two calibrations, both false alarms in the report author's own
# checker, honoured here: glTF is Y-up (pelvis height is the Y
# component), and the root->pelvis node distance is not a bone length
# (the pelvis travelling away from the origin-locked root IS root motion).
#
# USAGE:
#   python3 verify_glb.py cmu_02_01_walk.glb \
#       --base quaternius-standard-female.glb \
#       --expected-name CMU_02_01_on_QuaterniusFemale \
#       --expected-keys 87 --expected-duration 2.9 \
#       --out work/verify_all.jsonl
# Exit 0 on PASS, 1 on FAIL. Appends one JSON record per run.
#
# Verified against the landed batch 1: all three spot-checked clips
# (141_01 run, 143_34 dance, 13_17 punch) PASS every gate, and the
# canonical base itself FAILS as expected (0 animations).

import argparse
import hashlib
import json
import math
import struct
import sys

# --- gates (CMU_BATCH1_REPORT.md section 3) -------------------------------
EXPECT_JOINTS = 65
EXPECT_CHANNELS = 195
EXPECT_VARYING_MOTION = 129      # 65 rotation + 64 translation
VARY_EPS = 1e-4
EXPECT_VERTS = (912, 556, 7380)
BONE_DEV_GATE_PCT = 2.0
RADIUS_GATE_M = 3.0
PELVIS_MIN_Y_M = -0.05

# Finger-chain joints excluded from the bone-length gate (unmapped bones
# whose translations the exporter bakes in its own convention).
FINGER_EXCLUDE = {
    "index_02_l", "index_03_l", "index_04_leaf_l",
    "middle_01_l", "middle_02_l", "middle_03_l", "middle_04_leaf_l",
    "pinky_01_l", "pinky_02_l", "pinky_03_l", "pinky_04_leaf_l",
    "ring_01_l", "ring_02_l", "ring_03_l", "ring_04_leaf_l",
    "thumb_02_l", "thumb_03_l", "thumb_04_leaf_l",
    "index_02_r", "index_03_r", "index_04_leaf_r",
    "middle_01_r", "middle_02_r", "middle_03_r", "middle_04_leaf_r",
    "pinky_01_r", "pinky_02_r", "pinky_03_r", "pinky_04_leaf_r",
    "ring_01_r", "ring_02_r", "ring_03_r", "ring_04_leaf_r",
    "thumb_02_r", "thumb_03_r", "thumb_04_leaf_r",
    "ball_leaf_l", "ball_leaf_r",
}

COMP = {5120: "b", 5121: "B", 5122: "h", 5123: "H", 5125: "I", 5126: "f"}
NCOMP = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4, "MAT4": 16}


def read_glb(path):
    with open(path, "rb") as f:
        data = f.read()
    assert data[:4] == b"glTF", "%s: not a GLB" % path
    clen, ctype = struct.unpack("<II", data[12:20])
    assert ctype == 0x4E4F534A, "%s: first chunk is not JSON" % path
    js = json.loads(data[20:20 + clen])
    off = 20 + clen
    bin_chunk = b""
    if off < len(data):
        blen, btype = struct.unpack("<II", data[off:off + 8])
        assert btype == 0x004E4942, "%s: second chunk is not BIN" % path
        bin_chunk = data[off + 8:off + 8 + blen]
    return js, bin_chunk


def accessor_values(js, bin_chunk, idx):
    a = js["accessors"][idx]
    bv = js["bufferViews"][a["bufferView"]]
    comp = COMP[a["componentType"]]
    n = NCOMP[a["type"]]
    start = bv.get("byteOffset", 0) + a.get("byteOffset", 0)
    stride = bv.get("byteStride") or (struct.calcsize(comp) * n)
    fmt = "<" + comp * n
    return [struct.unpack_from(fmt, bin_chunk, start + i * stride)
            for i in range(a["count"])]


# --- minimal mat4/quat math (row-major nested lists) ----------------------
def mat_identity():
    return [[1.0 if i == j else 0.0 for j in range(4)] for i in range(4)]


def mat_mul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(4)) for j in range(4)]
            for i in range(4)]


def quat_to_mat(q):
    x, y, z, w = q
    n = math.sqrt(x * x + y * y + z * z + w * w) or 1.0
    x, y, z, w = x / n, y / n, z / n, w / n
    return [
        [1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w), 0.0],
        [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w), 0.0],
        [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y), 0.0],
        [0.0, 0.0, 0.0, 1.0],
    ]


def compose(t, q, s):
    m = quat_to_mat(q)
    for i in range(3):
        for j in range(3):
            m[i][j] *= s[j]
    m[0][3], m[1][3], m[2][3] = t
    return m


def slerp(a, b, u):
    dot = sum(x * y for x, y in zip(a, b))
    if dot < 0.0:
        b = tuple(-v for v in b)
        dot = -dot
    if dot > 0.9995:
        out = tuple(x + u * (y - x) for x, y in zip(a, b))
    else:
        theta = math.acos(max(-1.0, min(1.0, dot)))
        s = math.sin(theta)
        w0 = math.sin((1 - u) * theta) / s
        w1 = math.sin(u * theta) / s
        out = tuple(w0 * x + w1 * y for x, y in zip(a, b))
    n = math.sqrt(sum(v * v for v in out)) or 1.0
    return tuple(v / n for v in out)


def sample_track(times, values, t, interp, is_quat):
    if t <= times[0]:
        return values[0]
    if t >= times[-1]:
        return values[-1]
    lo, hi = 0, len(times) - 1
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if times[mid] <= t:
            lo = mid
        else:
            hi = mid
    if interp == "STEP":
        return values[lo]
    if interp == "CUBICSPLINE":
        # values are (in-tangent, value, out-tangent) triples per key
        dt = times[hi] - times[lo]
        u = (t - times[lo]) / dt if dt else 0.0
        p0 = values[lo * 3 + 1]
        m0 = values[lo * 3 + 2]
        p1 = values[hi * 3 + 1]
        m1 = values[hi * 3]
        u2, u3 = u * u, u * u * u
        h00 = 2 * u3 - 3 * u2 + 1
        h10 = u3 - 2 * u2 + u
        h01 = -2 * u3 + 3 * u2
        h11 = u3 - u2
        if is_quat:
            out = tuple(h00 * a + h10 * dt * b + h01 * c + h11 * dt * d
                        for a, b, c, d in zip(p0, m0, p1, m1))
            n = math.sqrt(sum(v * v for v in out)) or 1.0
            return tuple(v / n for v in out)
        return tuple(h00 * a + h10 * dt * b + h01 * c + h11 * dt * d
                     for a, b, c, d in zip(p0, m0, p1, m1))
    u = (t - times[lo]) / (times[hi] - times[lo])
    if is_quat:
        return slerp(values[lo], values[hi], u)
    return tuple(a + u * (b - a) for a, b in zip(values[lo], values[hi]))


def node_base_trs(node):
    if "matrix" in node:
        m = node["matrix"]
        return [m[0:4], m[4:8], m[8:12], m[12:16]], None
    t = tuple(node.get("translation", [0.0, 0.0, 0.0]))
    q = tuple(node.get("rotation", [0.0, 0.0, 0.0, 1.0]))
    s = tuple(node.get("scale", [1.0, 1.0, 1.0]))
    return None, (t, q, s)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("glb")
    ap.add_argument("--base", required=True, help="canonical base GLB")
    ap.add_argument("--expected-name")
    ap.add_argument("--expected-keys", type=int)
    ap.add_argument("--expected-duration", type=float)
    ap.add_argument("--out", default=None, help="JSONL record file (append)")
    args = ap.parse_args()

    checks, fails = {}, []

    def check(name, ok, detail=""):
        checks[name] = {"pass": bool(ok), "detail": str(detail)}
        if not ok:
            fails.append(name)

    js, bc = read_glb(args.glb)
    base_js, _ = read_glb(args.base)

    nodes = js.get("nodes", [])
    name_of = [n.get("name") for n in nodes]
    parent = {}
    for i, n in enumerate(nodes):
        for c in n.get("children", []):
            parent[c] = i

    skins = js.get("skins", [])
    joints = skins[0]["joints"] if skins else []
    jnames = [name_of[j] for j in joints]
    check("joints_65", len(joints) == EXPECT_JOINTS, len(joints))

    # joint name-list + hierarchy hash vs the canonical base
    def joint_hash(gltf):
        sk = gltf.get("skins", [])
        js_ = sk[0]["joints"] if sk else []
        ns = [gltf["nodes"][j].get("name") for j in js_]
        par = {}
        for i, n in enumerate(gltf.get("nodes", [])):
            for c in n.get("children", []):
                par[c] = i
        hier = tuple(par.get(j, -1) for j in js_)
        return (hashlib.sha256("|".join(ns).encode()).hexdigest(),
                hashlib.sha256(repr(hier).encode()).hexdigest())
    names_hash, hier_hash = joint_hash(js)
    base_names_hash, base_hier_hash = joint_hash(base_js)
    check("joint_names_match_base", names_hash == base_names_hash,
          names_hash[:12])
    check("joint_hierarchy_match_base", hier_hash == base_hier_hash,
          hier_hash[:12])

    # meshes: vertex counts + morph targets
    vcounts = []
    morphs = 0
    for m in js.get("meshes", []):
        for p in m["primitives"]:
            vcounts.append(js["accessors"][p["attributes"]["POSITION"]]["count"])
            morphs += len(p.get("targets", []))
    check("mesh_vertex_counts", tuple(vcounts) == EXPECT_VERTS, vcounts)
    check("morph_targets_0", morphs == 0, morphs)

    anims = js.get("animations", [])
    check("one_animation", len(anims) == 1, len(anims))
    if not anims:
        verdict = "FAIL"
        record = {"file": args.glb, "verdict": verdict, "checks": checks}
        print("FAIL %s: no animation" % args.glb)
        if args.out:
            with open(args.out, "a") as f:
                f.write(json.dumps(record) + "\n")
        return 1
    an = anims[0]
    check("animation_name", an.get("name") == args.expected_name,
          an.get("name"))
    check("channels_195", len(an["channels"]) == EXPECT_CHANNELS,
          len(an["channels"]))

    # key counts / duration
    key_counts = set()
    duration = 0.0
    for s in an["samplers"]:
        times = accessor_values(js, bc, s["input"])
        key_counts.add(len(times))
        duration = max(duration, max(t[0] for t in times))
    check("single_key_count", len(key_counts) == 1, sorted(key_counts))
    keys = key_counts.pop() if len(key_counts) == 1 else None
    if args.expected_keys is not None:
        check("keys_expected", keys == args.expected_keys, keys)
    check("duration_matches_keys",
          keys is None or abs(duration - (keys - 1) / 30.0) < 0.05, duration)
    if args.expected_duration is not None:
        check("duration_expected",
              abs(duration - args.expected_duration) < 0.15, duration)

    # varying motion channels (rotation + translation, eps 1e-4)
    varying_motion = 0
    varying_total = 0
    for ch in an["channels"]:
        s = an["samplers"][ch["sampler"]]
        vals = accessor_values(js, bc, s["output"])
        flat = [v for tup in vals for v in tup]
        varied = (max(flat) - min(flat)) > VARY_EPS
        if varied:
            varying_total += 1
            if ch["target"]["path"] in ("rotation", "translation"):
                varying_motion += 1
    check("varying_motion_129", varying_motion == EXPECT_VARYING_MOTION,
          "%d (total varying incl. scale: %d)" % (varying_motion, varying_total))

    # world-pose reconstruction: bone lengths, pelvis height, radius
    # channel lookup: (node, path) -> (times, values, interp, is_quat)
    tracks = {}
    for ch in an["channels"]:
        s = an["samplers"][ch["sampler"]]
        times = [t[0] for t in accessor_values(js, bc, s["input"])]
        values = accessor_values(js, bc, s["output"])
        tracks[(ch["target"]["node"], ch["target"]["path"])] = (
            times, values, s.get("interpolation", "LINEAR"),
            ch["target"]["path"] == "rotation")

    # scene roots, in order
    roots = js.get("scenes", [{}])[0].get("nodes", list(range(len(nodes))))

    def world_positions(t, rest=False):
        """{node_index: (x, y, z)} at time t; rest=True ignores animation."""
        out = {}

        def walk(idx, parent_mat):
            node = nodes[idx]
            mat, trs = node_base_trs(node)
            if trs is None:
                local = mat
            else:
                tt, qq, ss = trs
                if not rest:
                    for path, comp in (("translation", 0), ("rotation", 1), ("scale", 2)):
                        key = (idx, path)
                        if key in tracks:
                            times, values, interp, is_quat = tracks[key]
                            val = sample_track(times, values, t, interp, is_quat)
                            if comp == 0:
                                tt = val
                            elif comp == 1:
                                qq = val
                            else:
                                ss = val
                local = compose(tt, qq, ss)
            world = mat_mul(parent_mat, local)
            out[idx] = (world[0][3], world[1][3], world[2][3])
            for c in node.get("children", []):
                walk(c, world)

        ident = mat_identity()
        for r in roots:
            walk(r, ident)
        return out

    rest_pos = world_positions(0.0, rest=True)
    key_times = sorted({t for (times, _, _, _) in tracks.values() for t in times})
    pelvis_idx = joints[jnames.index("pelvis")]
    max_dev, max_radius, min_pelvis_y = 0.0, 0.0, float("inf")
    for t in key_times:
        pos = world_positions(t)
        px, py, pz = pos[pelvis_idx]
        min_pelvis_y = min(min_pelvis_y, py)
        for j in joints:
            # The root joint is the origin-locked reference, not a body
            # part: it stays at (0,0,0) while the pelvis travels with
            # root motion, so it is excluded from the radius gate (the
            # report's calibration note — a 4 m pelvis excursion on a
            # run clip is root motion, not an exploded limb).
            if name_of[j] == "root":
                continue
            jx, jy, jz = pos[j]
            max_radius = max(max_radius,
                             math.sqrt((jx - px) ** 2 + (jy - py) ** 2 + (jz - pz) ** 2))
            p = parent.get(j)
            if p is None or p not in pos:
                continue
            if name_of[j] in FINGER_EXCLUDE:
                continue
            # The root->pelvis distance is NOT a bone length (same
            # calibration note): the pelvis travelling away from the
            # origin-locked root IS the root motion.
            if name_of[p] == "root":
                continue
            rest_len = math.dist(rest_pos[j], rest_pos[p])
            if rest_len < 1e-6:
                continue
            anim_len = math.dist(pos[j], pos[p])
            dev = abs(anim_len - rest_len) / rest_len * 100.0
            max_dev = max(max_dev, dev)
    check("core_bone_dev_pct<=2", max_dev <= BONE_DEV_GATE_PCT,
          round(max_dev, 4))
    check("max_radius_m<=3", max_radius <= RADIUS_GATE_M, round(max_radius, 3))
    check("min_pelvis_y>=-0.05", min_pelvis_y >= PELVIS_MIN_Y_M,
          round(min_pelvis_y, 4))

    verdict = "PASS" if not fails else "FAIL"
    record = {
        "file": args.glb,
        "verdict": verdict,
        "animation": an.get("name"),
        "channels": len(an["channels"]),
        "joints": len(joints),
        "keys": keys,
        "duration_s": round(duration, 3),
        "varying_motion_channels": varying_motion,
        "max_core_bone_dev_pct": round(max_dev, 4),
        "max_joint_radius_m": round(max_radius, 3),
        "min_pelvis_y_m": round(min_pelvis_y, 4),
        "mesh_vertex_counts": vcounts,
        "morph_targets": morphs,
        "failed_checks": fails,
        "checks": checks,
    }
    print("%s %s keys=%s dur=%.3fs varying=%d/129 dev=%.4f%% radius=%.3fm pelvis_y=%.4fm" % (
        verdict, args.glb, keys, duration, varying_motion, max_dev,
        max_radius, min_pelvis_y))
    if fails:
        print("  failed: %s" % ", ".join(fails))
    if args.out:
        with open(args.out, "a") as f:
            f.write(json.dumps(record) + "\n")
    return 0 if verdict == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
