import bpy, sys, mathutils

argv = sys.argv[sys.argv.index('--') + 1:]
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=argv[0])
for name in ('Hit_Chest', 'Jog_Fwd_Loop'):
    act = bpy.data.actions[name]
    print("ACTION", name, "frame_range", act.frame_range)
    # legacy fcurves
    curves = []
    try:
        curves = list(act.fcurves)
    except Exception:
        pass
    if not curves:
        # layered actions (Blender 4.4+): walk layers/strips/channelbags
        for layer in act.layers:
            for strip in layer.strips:
                cb = strip.channelbag
                if cb:
                    curves.extend(list(cb.fcurves))
    from collections import defaultdict
    rng = defaultdict(lambda: [1e9, -1e9])
    for fc in curves:
        bone = fc.data_path.split('"')[1] if '"' in fc.data_path else fc.data_path
        vals = [kp.co.y for kp in fc.keyframe_points]
        if vals:
            lo, hi = rng[(bone, fc.data_path.split('.')[-1], fc.array_index)]
            rng[(bone, fc.data_path.split('.')[-1], fc.array_index)] = [min(lo, min(vals)), max(hi, max(vals))]
    top = sorted(((v[1] - v[0], k) for k, v in rng.items()), reverse=True)[:10]
    for span, k in top:
        print(f"   span {span:.4f}  {k}")
    print("   total fcurves:", len(curves))
