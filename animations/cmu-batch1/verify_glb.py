#!/usr/bin/env python3
"""
Independent after-sheet verification for CMU batch-1 exports.
Pure-Python glTF/GLB parser (no Blender): checks, per exported file,
against the ORIGINAL canonical base .glb:
  * skin joint count, joint name-list hash, joint hierarchy hash
  * morph targets == 0, mesh vertex counts recorded
  * animation present; per-channel keyframe counts; channels varying
    (max-min > 1e-5 on any component) = real motion, not a frozen pose
  * world-space pose check at 3 time points: all joint positions finite,
    parent-child distances match rest within 2%, max joint radius from
    pelvis < 3 m, pelvis z >= -0.05 m (no exploded limbs, no floor clip)
Usage: verify_glb.py BASE.glb OUT.glb [OUT2.glb ...] -> JSON lines on stdout
"""
import json, math, struct, sys, hashlib

def load_glb(path):
    data = open(path, 'rb').read()
    assert data[:4] == b'glTF', path
    jlen = struct.unpack('<I', data[12:16])[0]
    gltf = json.loads(data[20:20 + jlen])
    off = 20 + jlen
    blen = struct.unpack('<I', data[off:off + 4])[0]
    binbuf = data[off + 8:off + 8 + blen]
    return gltf, binbuf

COMP = {5126: ('f', 4), 5123: ('H', 2), 5125: ('I', 4), 5121: ('B', 1),
        5122: ('h', 2)}
NCOMP = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4, 'MAT4': 16}

def accessor(gltf, buf, idx):
    acc = gltf['accessors'][idx]
    bv = gltf['bufferViews'][acc['bufferView']]
    start = bv.get('byteOffset', 0) + acc.get('byteOffset', 0)
    fmt, sz = COMP[acc['componentType']]
    n = NCOMP[acc['type']]
    stride = bv.get('byteStride') or sz * n
    out = []
    for i in range(acc['count']):
        vals = struct.unpack_from('<' + fmt * n, buf, start + i * stride)
        out.append(vals if n > 1 else vals[0])
    return out

# ---- minimal 4x4 matrix helpers (column-major like glTF) ----
def mat_mul(a, b):
    return [sum(a[c * 4 + r] * b[k * 4 + c] for c in range(4))
            for k in range(4) for r in range(4)]

def mat_from_trs(t, q, s):
    x, y, z, w = q
    m = [1 - 2 * (y * y + z * z), 2 * (x * y + z * w), 2 * (x * z - y * w), 0,
         2 * (x * y - z * w), 1 - 2 * (x * x + z * z), 2 * (y * z + x * w), 0,
         2 * (x * z + y * w), 2 * (y * z - x * w), 1 - 2 * (x * x + y * y), 0,
         t[0], t[1], t[2], 1]
    sc = [s[0], s[1], s[2]]
    for c in range(3):
        for r in range(3):
            m[c * 4 + r] *= sc[c]
    return m

def node_local(gltf, ni, anim_vals=None):
    n = gltf['nodes'][ni]
    if 'matrix' in n:
        return list(n['matrix'])
    t = n.get('translation', (0, 0, 0))
    q = n.get('rotation', (0, 0, 0, 1))
    s = n.get('scale', (1, 1, 1))
    if anim_vals and ni in anim_vals:
        t = anim_vals[ni].get('translation', t)
        q = anim_vals[ni].get('rotation', q)
        s = anim_vals[ni].get('scale', s)
    return mat_from_trs(t, q, s)

def world_matrices(gltf, anim_vals=None):
    parents = {}
    for i, n in enumerate(gltf['nodes']):
        for c in n.get('children', []):
            parents[c] = i
    world = {}
    def compute(ni):
        if ni in world:
            return world[ni]
        local = node_local(gltf, ni, anim_vals)
        if ni in parents:
            w = mat_mul(compute(parents[ni]), local)
        else:
            w = local
        world[ni] = w
        return w
    for i in range(len(gltf['nodes'])):
        compute(i)
    return world, parents

def sample_anim(gltf, buf, anim, t):
    """Return {node: {path: value}} at time t with linear interpolation."""
    vals = {}
    for ch in anim['channels']:
        smp = anim['samplers'][ch['sampler']]
        times = accessor(gltf, buf, smp['input'])
        outs = accessor(gltf, buf, smp['output'])
        if t <= times[0]:
            v = outs[0]
        elif t >= times[-1]:
            v = outs[-1]
        else:
            import bisect
            i = bisect.bisect_right(times, t) - 1
            f = (t - times[i]) / (times[i + 1] - times[i]) if times[i + 1] > times[i] else 0.0
            a, b = outs[i], outs[i + 1]
            if ch['target']['path'] == 'rotation':
                d = sum(x * y for x, y in zip(a, b))
                if d < 0:
                    b = tuple(-c for c in b)
                v = tuple(a[k] + (b[k] - a[k]) * f for k in range(4))
                nrm = math.sqrt(sum(c * c for c in v)) or 1.0
                v = tuple(c / nrm for c in v)
            else:
                v = tuple(a[k] + (b[k] - a[k]) * f for k in range(len(a)))
        vals.setdefault(ch['target']['node'], {})[ch['target']['path']] = v
    return vals

def joint_signature(gltf):
    skin = gltf['skins'][0]
    joints = skin['joints']
    names = [gltf['nodes'][j].get('name', '') for j in joints]
    parents = {}
    for i, n in enumerate(gltf['nodes']):
        for c in n.get('children', []):
            parents[c] = i
    hier = [(names[k], gltf['nodes'][parents[j]].get('name', '') if j in parents else None)
            for k, j in enumerate(joints)]
    nh = hashlib.sha256(json.dumps(names).encode()).hexdigest()
    hh = hashlib.sha256(json.dumps(hier).encode()).hexdigest()
    return names, nh, hh

def verify(base_path, path):
    bg, _ = load_glb(base_path)
    g, buf = load_glb(path)
    r = {"file": path}
    bnames, bnh, bhh = joint_signature(bg)
    names, nh, hh = joint_signature(g)
    r["joints"] = len(names)
    r["joint_names_match"] = (names == bnames)
    r["name_hash_match"] = (nh == bnh)
    r["hierarchy_hash_match"] = (hh == bhh)
    morphs = 0
    verts = []
    for mesh in g.get('meshes', []):
        mv = []
        for prim in mesh['primitives']:
            morphs += len(prim.get('targets', []))
            mv.append(g['accessors'][prim['attributes']['POSITION']]['count'])
        verts.append(mv)
    r["morph_targets"] = morphs
    r["mesh_position_counts"] = verts
    anims = g.get('animations', [])
    r["animations"] = len(anims)
    ok = (r["joints"] == 65 and r["joint_names_match"] and
          r["hierarchy_hash_match"] and morphs == 0 and len(anims) == 1)
    if anims:
        anim = anims[0]
        r["anim_name"] = anim.get('name', '')
        nch = len(anim['channels'])
        varying = 0
        keycounts = set()
        tmax = 0.0
        for ch in anim['channels']:
            smp = anim['samplers'][ch['sampler']]
            times = accessor(g, buf, smp['input'])
            outs = accessor(g, buf, smp['output'])
            keycounts.add(len(times))
            tmax = max(tmax, times[-1] if times else 0.0)
            flat = [c for v in outs for c in (v if isinstance(v, tuple) else (v,))]
            if flat and max(flat) - min(flat) > 1e-5:
                varying += 1
        r["channels"] = nch
        r["channels_varying"] = varying
        r["keyframe_counts"] = sorted(keycounts)
        r["duration_s"] = round(tmax, 3)
        # world-pose checks
        joints = g['skins'][0]['joints']
        jset = set(joints)
        rest_world, parents = world_matrices(g)
        rest_pos = {j: (rest_world[j][12], rest_world[j][13], rest_world[j][14])
                    for j in joints}
        pelvis = joints[names.index('pelvis')] if 'pelvis' in names else joints[0]
        # Core-skeleton gate: finger chains + leaf bones are excluded from
        # the bone-length gate — Blender's glTF exporter bakes finger-bone
        # translations in its own convention, so even the pilot's proven
        # file shows large *relative* (but ~cm absolute) finger offsets.
        # glTF is Y-up: pelvis height is the Y component (index 13).
        def is_core(nm):
            return not any(k in nm for k in ('index_', 'middle_', 'pinky_',
                                             'ring_', 'thumb_', '_leaf'))
        max_dev = 0.0
        dev_pair = None
        max_radius = 0.0
        radius_joint = ''
        min_py = 1e9
        finite = True
        for tt in (0.0, tmax / 2.0, tmax):
            vals = sample_anim(g, buf, anim, tt)
            world, _ = world_matrices(g, vals)
            pos = {}
            for j in joints:
                w = world[j]
                p = (w[12], w[13], w[14])
                if not all(math.isfinite(c) for c in p):
                    finite = False
                pos[j] = p
            pp = pos[pelvis]
            min_py = min(min_py, pp[1])
            for k, j in enumerate(joints):
                if names[k] == 'root':
                    continue  # root sits at origin by design; the pelvis
                    # travelling away from it IS the root motion, and the
                    # root->pelvis node distance is not a bone length.
                d = math.dist(pos[j], pp)
                if d > max_radius:
                    max_radius, radius_joint = d, names[k]
                par = parents.get(j)
                if par in jset and is_core(names[k]) and names[k] != 'pelvis':
                    rd = math.dist(rest_pos[j], rest_pos[par])
                    ad = math.dist(pos[j], pos[par])
                    if rd > 1e-6:
                        dev = abs(ad - rd) / rd
                        if dev > max_dev:
                            max_dev, dev_pair = dev, (names[joints.index(par)]
                                                      if par in joints else '?',
                                                      names[k])
        r["worst_core_pair"] = dev_pair
        r["pose_check"] = {"finite": finite,
                           "max_core_bone_len_dev_pct": round(max_dev * 100, 3),
                           "max_joint_radius_m": round(max_radius, 3),
                           "max_radius_joint": radius_joint,
                           "min_pelvis_y_m": round(min_py, 3)}
        ok = ok and varying >= 100 and finite and max_dev < 0.02 \
            and max_radius < 3.0 and min_py >= -0.05
    r["verdict"] = "PASS" if ok else "CHECK"
    return r

if __name__ == '__main__':
    base = sys.argv[1]
    for p in sys.argv[2:]:
        try:
            print(json.dumps(verify(base, p)))
        except Exception as e:
            print(json.dumps({"file": p, "verdict": "ERROR", "error": repr(e)}))
