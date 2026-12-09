import bpy, sys
from mathutils import Matrix

argv = sys.argv[sys.argv.index('--') + 1:]
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=argv[0])
rig = [o for o in bpy.context.scene.objects if o.type == 'ARMATURE'][0]
print("rig:", rig.name, "bones:", len(rig.pose.bones))
for name in ('Hit_Chest', 'Hit_Head'):
    act = bpy.data.actions[name]
    rig.animation_data.action = act
    try:
        rig.animation_data.action_slot = act.slots[0]
    except Exception as e:
        print("slot set:", e)
    f0, f1 = int(act.frame_range[0]), int(act.frame_range[1])
    first, maxdev = {}, {}
    for f in range(f0, f1 + 1):
        bpy.context.scene.frame_set(f)
        bpy.context.view_layer.update()
        for pb in rig.pose.bones:
            q = pb.matrix.to_quaternion()
            if f == f0:
                first[pb.name] = q
            else:
                d = first[pb.name].rotation_difference(q).angle
                maxdev[pb.name] = max(maxdev.get(pb.name, 0.0), d)
    top = sorted(maxdev.items(), key=lambda kv: -kv[1])[:8]
    print(f"{name} frames {f0}-{f1} top bone swings (rad):",
          [(n, round(v, 3)) for n, v in top])
