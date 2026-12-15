#!/usr/bin/env python3
"""Merge industry-retargeted ARM chains onto proven Lilith body bake.
Base: lilith_anim_orig.glb (old Idle/Walk body, fitted outfit/wings proven).
Arms: new direction+twist retarget bake (retarget_industry.py output).
Arm bone desired world orientations taken from new bake, converted to
local under the old bake's animated parents. Walk_Formal_Loop appended
as a full extra clip from the new bake. No hand-tuned angles."""
import json, struct, os, hashlib, math
import numpy as np
exec(open(os.path.join(os.path.dirname(__file__), 'retarget_industry.py')).read().split("MAP = {")[0].split("def main")[0])

HOME = os.path.expanduser('~')
OLD = f'{HOME}/workspace/xxxsl-lilith-arms/lilith_anim_orig.glb'
NEW = f'{HOME}/workspace/xxxsl-lilith-industry-retarget/godot-proof/models/lilith_anim.glb'
DST = NEW

ARM = []
for side in ('L', 'R'):
    ARM += [f'clavicle.{side}', f'upper_arm.{side}', f'upper_arm.bend.{side}',
            f'forearm.{side}', f'forearm.bend.{side}', f'hand.{side}']
    for f in ('index', 'middle', 'ring', 'pinky'):
        ARM += [f'f_{f}.0{k}.{side}' for k in (1, 2, 3)]
    ARM += [f'thumb.0{k}.{side}' for k in (1, 2, 3)]

def clip_channels(g, b, base, clip):
    anim = next(a for a in g['animations'] if a['name'] == clip)
    rot = {}; trans = {}; times = None
    for ch in anim['channels']:
        nm = g['nodes'][ch['target']['node']].get('name')
        s = anim['samplers'][ch['sampler']]
        t = acc_read(g, b, base, s['input'])[:, 0]
        v = acc_read(g, b, base, s['output'])
        if ch['target']['path'] == 'rotation':
            rot.setdefault(nm, (t, v))
            if times is None or len(t) > len(times): times = t
        elif ch['target']['path'] == 'translation':
            trans.setdefault(nm, (t, v))
    return times, rot, trans

def sample_q(tv, t):
    times, vals = tv
    if len(times) == 1: return vals[0]
    j = int(np.clip(np.searchsorted(times, t) - 1, 0, len(times) - 2))
    f = 0.0 if times[j+1] == times[j] else float(np.clip((t - times[j]) / (times[j+1] - times[j]), 0, 1))
    q0, q1 = vals[j], vals[j+1]
    if np.dot(q0, q1) < 0: q1 = -q1
    q = q0 * (1 - f) + q1 * f
    return q / np.linalg.norm(q)

def globals_at(g, par, rot, t):
    cache = {}
    def solve(i):
        if i in cache: return cache[i]
        nm = g['nodes'][i].get('name')
        if nm in rot:
            R = q2m(sample_q(rot[nm], t))
        else:
            R = q2m(np.array(g['nodes'][i].get('rotation', [0, 0, 0, 1]), float))
        if i in par:
            R = solve(par[i]) @ R
        cache[i] = R; return R
    for i in range(len(g['nodes'])): solve(i)
    return cache

def main():
    go, bo, base_o = load(OLD)
    gn, bn, base_n = load(NEW)
    par_o = parents(go)
    by_name = {}
    for i, n in enumerate(go['nodes']):
        by_name.setdefault(n.get('name'), i)
    arm_idx = [by_name[nm] for nm in ARM]
    print('arm bones', len(arm_idx))

    def append_accessor(arr, typ):
        nonlocal bo
        data = np.array(arr, dtype='<f4').tobytes()
        while len(bo) % 4: bo.append(0)
        off = len(bo); bo.extend(data)
        go['bufferViews'].append({'buffer': 0, 'byteOffset': off, 'byteLength': len(data)})
        acc = {'bufferView': len(go['bufferViews'])-1, 'componentType': 5126,
               'count': len(arr), 'type': typ}
        if typ == 'SCALAR':
            acc['min'] = [float(np.min(arr))]; acc['max'] = [float(np.max(arr))]
        go['accessors'].append(acc)
        return len(go['accessors'])-1

    for clip in ('Idle_Loop', 'Walk_Loop'):
        times, rot_o, _ = clip_channels(go, bo, base_o, clip)
        _, rot_n, _ = clip_channels(gn, bn, base_n, clip)
        anim = next(a for a in go['animations'] if a['name'] == clip)
        # drop old arm rotation channels
        keep = []
        for ch in anim['channels']:
            nm = go['nodes'][ch['target']['node']].get('name')
            if ch['target']['path'] == 'rotation' and nm in ARM:
                continue
            keep.append(ch)
        anim['channels'] = keep
        # parent-first order over arm bones
        order = []; seen = set()
        def visit(i):
            if i in seen: return
            seen.add(i)
            if i in par_o: visit(par_o[i])
            if i in arm_idx: order.append(i)
        for i in arm_idx: visit(i)
        local = {i: [] for i in arm_idx}
        for t in times:
            G_old = globals_at(go, par_o, rot_o, t)
            G_new = globals_at(gn, parents(gn), rot_n, t)
            desired = {}
            for i in order:
                nm = go['nodes'][i].get('name')
                desired[i] = G_new[i]  # same node order in both GLBs
            anim_global = {}
            def aglob(i):
                if i in anim_global: return anim_global[i]
                if i in desired:
                    R = desired[i]
                else:
                    R = G_old[i]
                anim_global[i] = R; return R
            for i in order:
                Rl = aglob(par_o[i]).T @ desired[i] if i in par_o else desired[i]
                local[i].append(m2q(Rl))
        for i, qs in local.items():
            for k in range(1, len(qs)):
                if np.dot(qs[k], qs[k-1]) < 0: qs[k] = -qs[k]
        time_acc = append_accessor(times.reshape(-1, 1), 'SCALAR')
        for i in order:
            acc = append_accessor(np.array(local[i]), 'VEC4')
            anim['samplers'].append({'input': time_acc, 'output': acc, 'interpolation': 'LINEAR'})
            anim['channels'].append({'sampler': len(anim['samplers'])-1,
                                     'target': {'node': i, 'path': 'rotation'}})
        print(clip, 'merged arm channels', len(order), 'total', len(anim['channels']))

    # append Walk_Formal_Loop full clip from new bake (same node order)
    times, rot_n, trans_n = clip_channels(gn, bn, base_n, 'Walk_Formal_Loop')
    time_acc = append_accessor(times.reshape(-1, 1), 'SCALAR')
    channels = []; samplers = []
    for nm, tv in rot_n.items():
        if nm not in by_name: continue
        vals = [sample_q(tv, t) for t in times]
        acc = append_accessor(np.array(vals), 'VEC4')
        samplers.append({'input': time_acc, 'output': acc, 'interpolation': 'LINEAR'})
        channels.append({'sampler': len(samplers)-1, 'target': {'node': by_name[nm], 'path': 'rotation'}})
    for nm, (tt, vv) in trans_n.items():
        if nm not in by_name: continue
        vals = [np.array([np.interp(t, tt, vv[:, c]) for c in range(3)]) for t in times]
        if nm == 'hip':
            # align formal-walk hip height to proven Walk_Loop sole height
            # (new-bake legs straighter: toe min +0.063 vs old walk)
            master_R = q2m(np.array(go['nodes'][par_o[by_name['hip']]].get('rotation', [0,0,0,1]), float))
            # accumulate master ancestors
            chain = []; j = par_o[by_name['hip']]
            while True:
                chain.append(j)
                if j not in par_o: break
                j = par_o[j]
            R = np.eye(3)
            for j in reversed(chain):
                R = R @ q2m(np.array(go['nodes'][j].get('rotation', [0,0,0,1]), float))
            off = R.T @ np.array([0.0, -0.06, 0.0])
            vals = [v + off for v in vals]
            print('formal hip offset local', off.round(3))
        acc = append_accessor(np.array(vals), 'VEC3')
        samplers.append({'input': time_acc, 'output': acc, 'interpolation': 'LINEAR'})
        channels.append({'sampler': len(samplers)-1, 'target': {'node': by_name[nm], 'path': 'translation'}})
    go['animations'].append({'name': 'Walk_Formal_Loop', 'channels': channels, 'samplers': samplers})
    print('Walk_Formal_Loop channels', len(channels))
    if go.get('buffers'):
        go['buffers'][0]['byteLength'] = len(bo)
    save(DST, go, bo)

if __name__ == '__main__':
    main()
