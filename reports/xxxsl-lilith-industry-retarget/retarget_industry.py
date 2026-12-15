#!/usr/bin/env python3
"""Fresh industry-route retarget bake for Lilith arms (2026-12-15).

No hand-tooling: no per-bone angle tweaks anywhere in this script.
Source: ORIGINAL Quaternius UAL mannequin rig (DEF-* bones, T-pose rest),
        clips Idle_Loop / Walk_Loop / Walk_Formal_Loop as authored.
        (Previous bake sourced clips already baked onto Eirie/Genesis.)
Target: lilith_anim_orig.glb base (mesh/rig/materials untouched,
        no bones stripped; only the animations array is replaced).
Method: direction+twist chain retarget (Rokoko / Unreal IK Retargeter
        principle; raw node frames differ by roll between rigs, so frames
        are built from skeleton geometry, not node axes):
          desired bone direction = source animated bone direction
          (character space, both rigs face +Z)
          desired_global = R_twist(source twist delta about bone axis)
                           * R_minimal(tgt_rest_dir -> desired_dir)
                           * tgt_rest_global
        converted to target-local under the animated parent, walking the
        target's own hierarchy (bone lengths are the target's).
        Parallel deform chains (.bend helpers carrying the skin weights)
        receive the same desired world orientation as their main bone.
        arm_parent helpers (parented to hip in her rig) follow the chest
        bone so shoulders stay attached to the torso.
        Hip translation delta scaled by leg-length ratio.
Walk_Formal_Loop included because its authored arm hang is straighter
(avg elbow bend 26deg vs Walk_Loop 36deg on the source mannequin).
"""
import json, struct, os, hashlib, math
import numpy as np

HOME = os.path.expanduser('~')
SRC = f'{HOME}/workspace/xxxsl-recovery/pilot/ual_standard_gltf/glTF/AnimationLibrary_Godot_Standard.gltf'
TGT = f'{HOME}/workspace/xxxsl-lilith-arms/lilith_anim_orig.glb'
DST_DIR = f'{HOME}/workspace/xxxsl-lilith-industry-retarget/godot-proof/models'
DST = f'{DST_DIR}/lilith_anim.glb'
CLIPS = ['Idle_Loop', 'Walk_Loop', 'Walk_Formal_Loop']

def load(p):
    d = open(p, 'rb').read()
    if d[:4] == b'glTF':
        ln = struct.unpack('<I', d[12:16])[0]
        g = json.loads(d[20:20+ln]); off = 20+ln
        bln = struct.unpack('<I', d[off:off+4])[0]
        return g, bytearray(d[off+8:off+8+bln]), os.path.dirname(p)
    return json.loads(d), None, os.path.dirname(p)

def save(p, g, bin_):
    js = json.dumps(g, separators=(',', ':')).encode()
    js += b' ' * ((4 - len(js) % 4) % 4)
    bin_ = bytes(bin_); bin_ += b'\0' * ((4 - len(bin_) % 4) % 4)
    out = struct.pack('<III', 0x46546C67, 2, 12+8+len(js)+8+len(bin_))
    out += struct.pack('<I', len(js)) + b'JSON' + js
    out += struct.pack('<I', len(bin_)) + b'BIN\0' + bin_
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'wb').write(out)
    print(p, len(out), hashlib.sha256(out).hexdigest())

def acc_read(g, b, base, i):
    a = g['accessors'][i]; bv = g['bufferViews'][a['bufferView']]
    buf = b
    if buf is None:
        buf = open(os.path.join(base, g['buffers'][bv.get('buffer', 0)]['uri']), 'rb').read()
    dt = {5126: '<f4', 5123: '<u2', 5125: '<u4', 5121: 'u1'}[a['componentType']]
    nc = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4}[a['type']]
    return np.frombuffer(buf, dtype=dt, count=a['count']*nc,
                         offset=bv.get('byteOffset', 0)+a.get('byteOffset', 0)).reshape(-1, nc).astype(np.float64)

def q2m(q):
    x, y, z, w = q / np.linalg.norm(q)
    return np.array([
        [1-2*(y*y+z*z), 2*(x*y-z*w), 2*(x*z+y*w)],
        [2*(x*y+z*w), 1-2*(x*x+z*z), 2*(y*z-x*w)],
        [2*(x*z-y*w), 2*(y*z+x*w), 1-2*(x*x+y*y)]])

def m2q(m):
    t = np.trace(m)
    if t > 0:
        s = math.sqrt(t+1)*2; w = 0.25*s
        x = (m[2,1]-m[1,2])/s; y = (m[0,2]-m[2,0])/s; z = (m[1,0]-m[0,1])/s
    elif m[0,0] > m[1,1] and m[0,0] > m[2,2]:
        s = math.sqrt(1+m[0,0]-m[1,1]-m[2,2])*2; w = (m[2,1]-m[1,2])/s
        x = 0.25*s; y = (m[0,1]+m[1,0])/s; z = (m[0,2]+m[2,0])/s
    elif m[1,1] > m[2,2]:
        s = math.sqrt(1+m[1,1]-m[0,0]-m[2,2])*2; w = (m[0,2]-m[2,0])/s
        x = (m[0,1]+m[1,0])/s; y = 0.25*s; z = (m[1,2]+m[2,1])/s
    else:
        s = math.sqrt(1+m[2,2]-m[0,0]-m[1,1])*2; w = (m[1,0]-m[0,1])/s
        x = (m[0,2]+m[2,0])/s; y = (m[1,2]+m[2,1])/s; z = 0.25*s
    q = np.array([x, y, z, w]); return q/np.linalg.norm(q)

def parents(g):
    par = {}
    for i, n in enumerate(g['nodes']):
        for c in n.get('children', []): par[c] = i
    return par

def rest_globals(g):
    par = parents(g); G = {}
    def calc(i):
        if i in G: return G[i]
        n = g['nodes'][i]
        R = q2m(np.array(n.get('rotation', [0, 0, 0, 1]), float))
        t = np.array(n.get('translation', [0, 0, 0]), float)
        s = np.array(n.get('scale', [1, 1, 1]), float)
        if i in par:
            Rp, tp, sp = calc(par[i])
            R = Rp @ R; t = tp + Rp @ (sp * t); s = sp * s
        G[i] = (R, t, s); return G[i]
    for i in range(len(g['nodes'])): calc(i)
    return G, par

# bone map: UAL DEF name -> [Lilith bones, same desired world orientation]
MAP = {
    'DEF-hips': ['hip'],
    'DEF-spine.001': ['spine'],
    'DEF-spine.002': ['spine-1'],
    'DEF-spine.003': ['chest', 'chest-1'],
    'DEF-neck': ['neck', 'neck-1'],
    'DEF-head': ['head'],
}
for side in ('L', 'R'):
    MAP[f'DEF-shoulder.{side}'] = [f'clavicle.{side}']
    MAP[f'DEF-upper_arm.{side}'] = [f'upper_arm.{side}', f'upper_arm.bend.{side}']
    MAP[f'DEF-forearm.{side}'] = [f'forearm.{side}', f'forearm.bend.{side}']
    MAP[f'DEF-hand.{side}'] = [f'hand.{side}']
    MAP[f'DEF-thigh.{side}'] = [f'thigh.{side}', f'thigh.bend.{side}']
    MAP[f'DEF-shin.{side}'] = [f'shin.{side}', f'shin.bend.{side}']
    MAP[f'DEF-foot.{side}'] = [f'foot.{side}']
    MAP[f'DEF-toe.{side}'] = [f'toe.{side}']
    for f in ('index', 'middle', 'ring', 'pinky'):
        for k in (1, 2, 3):
            MAP[f'DEF-f_{f}.0{k}.{side}'] = [f'f_{f}.0{k}.{side}']
    for k in (1, 2, 3):
        MAP[f'DEF-thumb.0{k}.{side}'] = [f'thumb.0{k}.{side}']

def rot_axis_angle(axis, ang):
    axis = axis / np.linalg.norm(axis)
    K = np.array([[0, -axis[2], axis[1]], [axis[2], 0, -axis[0]], [-axis[1], axis[0], 0]])
    return np.eye(3) + math.sin(ang) * K + (1 - math.cos(ang)) * (K @ K)

def rot_minimal(a, b):
    a = a / np.linalg.norm(a); b = b / np.linalg.norm(b)
    v = np.cross(a, b); c = float(np.clip(a @ b, -1, 1))
    if np.linalg.norm(v) < 1e-8:
        return np.eye(3) if c > 0 else rot_axis_angle(np.array([1.0, 0, 0]) if abs(a[0]) < 0.9 else np.array([0, 1.0, 0]), math.pi)
    return rot_axis_angle(v, math.acos(c))

# primary child joint defining each bone's direction (source, target)
CHILD = {
    'DEF-hips': ('DEF-spine.001', 'spine'),
    'DEF-spine.001': ('DEF-spine.002', 'spine-1'),
    'DEF-spine.002': ('DEF-spine.003', 'chest'),
    'DEF-spine.003': ('DEF-neck', 'neck'),
    'DEF-neck': ('DEF-head', 'head'),
    'DEF-head': (None, None),
}
for _side in ('L', 'R'):
    CHILD[f'DEF-shoulder.{_side}'] = (f'DEF-upper_arm.{_side}', f'upper_arm.{_side}')
    CHILD[f'DEF-upper_arm.{_side}'] = (f'DEF-forearm.{_side}', f'forearm.{_side}')
    CHILD[f'DEF-forearm.{_side}'] = (f'DEF-hand.{_side}', f'hand.{_side}')
    CHILD[f'DEF-hand.{_side}'] = (f'DEF-f_middle.01.{_side}', f'f_middle.01.{_side}')
    CHILD[f'DEF-thigh.{_side}'] = (f'DEF-shin.{_side}', f'shin.{_side}')
    CHILD[f'DEF-shin.{_side}'] = (f'DEF-foot.{_side}', f'foot.{_side}')
    CHILD[f'DEF-foot.{_side}'] = (f'DEF-toe.{_side}', f'toe.{_side}')
    CHILD[f'DEF-toe.{_side}'] = (None, None)
    for _f in ('index', 'middle', 'ring', 'pinky'):
        CHILD[f'DEF-f_{_f}.01.{_side}'] = (f'DEF-f_{_f}.02.{_side}', f'f_{_f}.02.{_side}')
        CHILD[f'DEF-f_{_f}.02.{_side}'] = (f'DEF-f_{_f}.03.{_side}', f'f_{_f}.03.{_side}')
        CHILD[f'DEF-f_{_f}.03.{_side}'] = (None, None)
    CHILD[f'DEF-thumb.01.{_side}'] = (f'DEF-thumb.02.{_side}', f'thumb.02.{_side}')
    CHILD[f'DEF-thumb.02.{_side}'] = (f'DEF-thumb.03.{_side}', f'thumb.03.{_side}')
    CHILD[f'DEF-thumb.03.{_side}'] = (None, None)


def main():
    gs, bs, base_s = load(SRC)
    gt, bt, _ = load(TGT)
    src_by_name = {}
    for i, n in enumerate(gs['nodes']):
        src_by_name.setdefault(n.get('name'), i)
    tgt_by_name = {}
    for i, n in enumerate(gt['nodes']):
        tgt_by_name.setdefault(n.get('name'), i)
    src_rest, src_par = rest_globals(gs)
    tgt_rest, tgt_par = rest_globals(gt)

    missing = []
    for sname, tnames in MAP.items():
        if sname not in src_by_name: missing.append(('src', sname))
        for tn in tnames:
            if tn not in tgt_by_name: missing.append(('tgt', tn))
    print('map entries', len(MAP), 'target bones', sum(len(v) for v in MAP.values()), 'missing', missing)
    assert not missing

    src_hip_h = src_rest[src_by_name['DEF-hips']][1][1] - src_rest[src_by_name['DEF-toe.L']][1][1]
    tgt_hip_h = tgt_rest[tgt_by_name['hip']][1][1] - tgt_rest[tgt_by_name['toe.L']][1][1]
    hip_ratio = tgt_hip_h / src_hip_h
    print(f'hip height src={src_hip_h:.3f} tgt={tgt_hip_h:.3f} ratio={hip_ratio:.3f}')

    def append_accessor(arr, typ):
        nonlocal bt
        data = np.array(arr, dtype='<f4').tobytes()
        while len(bt) % 4: bt.append(0)
        off = len(bt); bt.extend(data)
        gt['bufferViews'].append({'buffer': 0, 'byteOffset': off, 'byteLength': len(data)})
        acc = {'bufferView': len(gt['bufferViews'])-1, 'componentType': 5126,
               'count': len(arr), 'type': typ}
        if typ == 'SCALAR':
            acc['min'] = [float(np.min(arr))]; acc['max'] = [float(np.max(arr))]
        gt['accessors'].append(acc)
        return len(gt['accessors'])-1

    gt['animations'] = []
    for clip in CLIPS:
        anim = next(a for a in gs['animations'] if a['name'] == clip)
        src_rot = {}; src_hip_trans = None; times = None
        for ch in anim['channels']:
            node = ch['target']['node']; nm = gs['nodes'][node].get('name')
            path = ch['target']['path']; s = anim['samplers'][ch['sampler']]
            if path == 'rotation' and nm in MAP and nm not in src_rot:
                ct = acc_read(gs, bs, base_s, s['input'])[:, 0]
                src_rot[nm] = (ct, acc_read(gs, bs, base_s, s['output']))
                if times is None or len(ct) > len(times): times = ct
            if path == 'translation' and nm == 'DEF-hips' and src_hip_trans is None:
                src_hip_trans = (acc_read(gs, bs, base_s, s['input'])[:, 0],
                                 acc_read(gs, bs, base_s, s['output']))
        nkeys = len(times)
        print(clip, 'keys', nkeys, 'dur', round(float(times[-1]), 3), 'src bones', len(src_rot))

        # source animated global rotations per key (FK, rest for unmapped)
        src_global = {nm: [] for nm in src_rot}
        src_pos = {nm: [] for nm in src_rot}
        for k in range(nkeys):
            cache = {}; pcache = {}
            def spos(node):
                if node in pcache: return pcache[node]
                nm = gs['nodes'][node].get('name')
                t = np.array(gs['nodes'][node].get('translation', [0, 0, 0]), float)
                if nm == 'DEF-hips' and src_hip_trans is not None:
                    ht, hv = src_hip_trans
                    t = np.array([np.interp(times[k], ht, hv[:, c]) for c in range(3)])
                if node in src_par:
                    p = spos(src_par[node]) + sglob(src_par[node]) @ t
                else:
                    p = t
                pcache[node] = p; return p
            def sglob(node):
                if node in cache: return cache[node]
                nm = gs['nodes'][node].get('name')
                if nm in src_rot and node == src_by_name.get(nm):
                    ct, cq = src_rot[nm]
                    if len(ct) == len(times) and np.allclose(ct, times):
                        q = cq[k]
                    else:  # resample (slerp) onto master key times
                        t = times[k]
                        j = int(np.clip(np.searchsorted(ct, t) - 1, 0, len(ct) - 2)) if len(ct) > 1 else 0
                        if len(ct) == 1:
                            q = cq[0]
                        else:
                            f = 0.0 if ct[j+1] == ct[j] else float(np.clip((t - ct[j]) / (ct[j+1] - ct[j]), 0, 1))
                            q0, q1 = cq[j], cq[j+1]
                            if np.dot(q0, q1) < 0: q1 = -q1
                            q = q0 * (1 - f) + q1 * f
                            q = q / np.linalg.norm(q)
                    R = q2m(q)
                else:
                    R = q2m(np.array(gs['nodes'][node].get('rotation', [0, 0, 0, 1]), float))
                if node in src_par:
                    R = sglob(src_par[node]) @ R
                cache[node] = R; return R
            for nm in src_rot:
                src_global[nm].append(sglob(src_by_name[nm]))
                src_pos[nm].append(spos(src_by_name[nm]))

        # desired target globals: pose-space alignment
        desired = {}
        for sname, tnames in MAP.items():
            if sname not in src_global: continue
            s_rest_R = src_rest[src_by_name[sname]][0]
            s_child, t_child = CHILD[sname]
            if s_child and s_child in src_pos:
                s_rest_dir = src_rest[src_by_name[s_child]][1] - src_rest[src_by_name[sname]][1]
                s_rest_dir = s_rest_dir / np.linalg.norm(s_rest_dir)
            else:
                s_rest_dir = s_rest_R[:, 1]
            for tn in tnames:
                ti = tgt_by_name[tn]
                t_rest_R = tgt_rest[ti][0]
                if t_child:
                    t_rest_dir = tgt_rest[tgt_by_name[t_child]][1] - tgt_rest[tgt_by_name[tnames[0]]][1]
                    t_rest_dir = t_rest_dir / np.linalg.norm(t_rest_dir)
                else:
                    t_rest_dir = t_rest_R[:, 1]
                keys = []
                for k in range(nkeys):
                    if s_child and s_child in src_pos:
                        d = src_pos[s_child][k] - src_pos[sname][k]
                        d = d / np.linalg.norm(d)
                    else:
                        d = src_global[sname][k][:, 1]
                    # source twist delta about bone axis
                    F_min = rot_minimal(s_rest_dir, d) @ s_rest_R
                    twist_R = src_global[sname][k] @ F_min.T
                    # project twist_R to rotation about d
                    ang = math.atan2(np.trace(rot_axis_angle(d, 1.0) @ twist_R) - np.trace(rot_axis_angle(d, -1.0) @ twist_R),
                                     2 * (np.trace(twist_R) - 1)) if False else None
                    # robust: angle from F_min x-axis to src x-axis around d
                    x0 = F_min[:, 0] - d * (d @ F_min[:, 0]); x0 /= np.linalg.norm(x0)
                    x1 = src_global[sname][k][:, 0] - d * (d @ src_global[sname][k][:, 0]); x1 /= np.linalg.norm(x1)
                    ang = math.atan2(np.cross(x0, x1) @ d, float(np.clip(x0 @ x1, -1, 1)))
                    keys.append(rot_axis_angle(d, ang) @ rot_minimal(t_rest_dir, d) @ t_rest_R)
                if tn != tnames[0]:
                    # secondary deform/helper bone: preserve its rest
                    # orientation relative to the primary bone
                    rel = tgt_rest[tgt_by_name[tnames[0]]][0].T @ t_rest_R
                    keys = [desired[tgt_by_name[tnames[0]]][k] @ rel for k in range(nkeys)]
                desired[ti] = keys
        # arm_parent follows chest (DEF-spine.003) world delta
        chest_delta = [src_global['DEF-spine.003'][k] @ src_rest[src_by_name['DEF-spine.003']][0].T
                       for k in range(nkeys)]
        arm_parents = [tgt_by_name['arm_parent.L'], tgt_by_name['arm_parent.R']]
        for ap in arm_parents:
            desired[ap] = [chest_delta[k] @ tgt_rest[ap][0] for k in range(nkeys)]

        # hip translation
        hip_i = tgt_by_name['hip']
        master_R = tgt_rest[tgt_par[hip_i]][0]
        src_hip_rest_t = np.array(gs['nodes'][src_by_name['DEF-hips']].get('translation', [0, 0, 0]), float)
        tgt_hip_rest_t = np.array(gt['nodes'][hip_i].get('translation', [0, 0, 0]), float)
        hip_trans_keys = []
        for k in range(nkeys):
            ht, hv = src_hip_trans
            v = np.array([np.interp(times[k], ht, hv[:, c]) for c in range(3)])
            world_delta = (v - src_hip_rest_t) * hip_ratio
            hip_trans_keys.append(tgt_hip_rest_t + master_R.T @ world_delta)
        # arm_parent translation follows chest position delta about hip
        ap_trans = {}
        hip_rest_pos = tgt_rest[hip_i][1]
        for ap in arm_parents:
            rest_pos = tgt_rest[ap][1]
            keys = []
            for k in range(nkeys):
                world_delta = master_R @ (hip_trans_keys[k] - tgt_hip_rest_t)
                anim_pos = hip_rest_pos + world_delta + chest_delta[k] @ (rest_pos - hip_rest_pos)
                local = desired[hip_i][k].T @ (anim_pos - (hip_rest_pos + world_delta))
                keys.append(local)
            ap_trans[ap] = keys

        # locals via animated parent globals
        order = []; seen = set()
        def visit(i):
            if i in seen: return
            seen.add(i)
            if i in tgt_par: visit(tgt_par[i])
            order.append(i)
        for i in list(desired): visit(i)
        local_rot = {i: [] for i in desired}
        for k in range(nkeys):
            anim_global = {}
            def tglob(i):
                if i in anim_global: return anim_global[i]
                if i in desired:
                    R = desired[i][k]
                else:
                    Rl = q2m(np.array(gt['nodes'][i].get('rotation', [0, 0, 0, 1]), float))
                    R = tglob(tgt_par[i]) @ Rl if i in tgt_par else Rl
                anim_global[i] = R; return R
            for i in order:
                if i not in desired: continue
                Rl = tglob(tgt_par[i]).T @ desired[i][k] if i in tgt_par else desired[i][k]
                local_rot[i].append(m2q(Rl))
        for i, qs in local_rot.items():
            for k in range(1, len(qs)):
                if np.dot(qs[k], qs[k-1]) < 0: qs[k] = -qs[k]

        time_acc = append_accessor(times.reshape(-1, 1), 'SCALAR')
        channels = []; samplers = []
        def add_channel(node_i, path, values, typ):
            acc = append_accessor(np.array(values), typ)
            samplers.append({'input': time_acc, 'output': acc, 'interpolation': 'LINEAR'})
            channels.append({'sampler': len(samplers)-1,
                             'target': {'node': node_i, 'path': path}})
        for i in sorted(local_rot):
            add_channel(i, 'rotation', local_rot[i], 'VEC4')
        add_channel(hip_i, 'translation', hip_trans_keys, 'VEC3')
        for ap in arm_parents:
            add_channel(ap, 'translation', ap_trans[ap], 'VEC3')
        gt['animations'].append({'name': clip, 'channels': channels, 'samplers': samplers})
        print(clip, 'channels', len(channels))

    if gt.get('buffers'):
        gt['buffers'][0]['byteLength'] = len(bt)
    save(DST, gt, bt)

if __name__ == '__main__':
    main()
