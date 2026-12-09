import bpy, sys
import numpy as np

bpy.ops.wm.open_mainfile(
    filepath="/home/hatch/workspace/xxxsl-game/defect-study/battle-fix/baked_scene.blend")
TGT = bpy.data.objects["Lucia"]

def action_fcurves(act):
    curves = []
    try:
        curves = list(act.fcurves)
        if curves:
            return curves
    except Exception:
        pass
    for layer in act.layers:
        for strip in layer.strips:
            cb = getattr(strip, "channelbag", None)
            if cb is None:
                continue
            if callable(cb):
                cb = cb(act.slots[0]) if act.slots else cb()
            fc = getattr(cb, "fcurves", None)
            if fc:
                curves.extend(list(fc))
    return curves

for name in ("Fall", "Idle"):
    act = bpy.data.actions[name]
    curves = action_fcurves(act)
    paths = {}
    for fc in curves:
        key = fc.data_path.split(".")[-1]
        paths[key] = paths.get(key, 0) + 1
    print("ACTION", name, "fcurve paths:", paths)
    TGT.animation_data.action = act
    for track in TGT.animation_data.nla_tracks:
        track.mute = True
    f0, f1 = int(act.frame_range[0]), int(act.frame_range[1])
    for f in (f0, (f0 + f1) // 2, f1):
        bpy.context.scene.frame_set(f)
        bpy.context.view_layer.update()
        for bn in ("DEF-chest-1", "neck", "head", "clavicle.L", "hip"):
            pb = TGT.pose.bones[bn]
            m = np.array(pb.matrix)
            det = float(np.linalg.det(m[:3, :3]))
            print(f"  {name}@{f} {bn}: scale={tuple(round(v,3) for v in pb.scale)} det={det:.3f}")
TGT.animation_data.action = None
print("PROBE DONE")
