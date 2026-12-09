"""Source-side diagnosis ONLY: import the UAL GLB into an empty scene,
apply Jog_Fwd_Loop, and print each mapped DEF bone's world-delta
(rest^-1 @ posed) translation at frame 8. A pure-rotation retarget
delta should have ~zero translation; large |T| = rest mismatch.
Run: blender -b --factory-startup --python probe_delta.py -- <ual glb>"""
import bpy, sys

argv = sys.argv[sys.argv.index('--') + 1:]
bpy.ops.import_scene.gltf(filepath=argv[0])
src = next(o for o in bpy.data.objects if o.type == 'ARMATURE')
print("SRC ARM:", src.name, "bones:", len(src.data.bones))
print("actions:", [a.name for a in bpy.data.actions])
rest = {b.name: b.matrix_local.copy() for b in src.data.bones}
act = bpy.data.actions.get('Jog_Fwd_Loop')
src.animation_data.action = act
scn = bpy.context.scene
scn.frame_set(8)
dg = bpy.context.evaluated_depsgraph_get()
ev = src.evaluated_get(dg)
names = ['DEF-hips', 'DEF-spine.003', 'DEF-head']
for s in ('L', 'R'):
    names += [f'DEF-upper_arm.{s}', f'DEF-forearm.{s}', f'DEF-hand.{s}',
              f'DEF-thigh.{s}', f'DEF-shin.{s}', f'DEF-foot.{s}',
              f'DEF-toe.{s}', f'DEF-f_index.01.{s}', f'DEF-thumb.01.{s}']
for n in names:
    if n not in ev.pose.bones:
        print(n, "MISSING")
        continue
    d = rest[n].inverted() @ ev.pose.bones[n].matrix
    t = d.to_translation()
    print(f"{n}: delta |T|={t.length:.3f} T={tuple(round(v,3) for v in t)} "
          f"rest_head={tuple(round(v,3) for v in rest[n].to_translation())} "
          f"posed_head={tuple(round(v,3) for v in ev.pose.bones[n].matrix.to_translation())}")
