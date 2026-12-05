"""
Build scenes/demo_playground.blend headlessly.

Usage:
    blender --background --python scripts/build_demo_scene.py

Creates:
  - Ground plane at z=0 (feet never below ground).
  - Armature "DemoChain": 5-bone chain (chain_01..chain_05) floating at z=2.
  - Wiggle 2 jiggle physics on the chain: stiff base -> loose tip.
  - A rocking animation on the armature (frames 1-90) so pressing Play
    shows the spring lag with zero manual keyframing of bones.

Open the result in Blender and press Spacebar.
"""
import bpy
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ADDONS_DIR = os.path.normpath(os.path.join(HERE, "..", "addons"))
SCENES_DIR = os.path.normpath(os.path.join(HERE, "..", "scenes"))
ADDON_FILE = os.path.join(ADDONS_DIR, "wiggle_2_ultimate.py")


def enable_wiggle():
    try:
        bpy.ops.preferences.addon_install(filepath=ADDON_FILE, overwrite=True)
        bpy.ops.preferences.addon_enable(module="wiggle_2_ultimate")
        print("Wiggle 2 addon installed + enabled.")
    except Exception as e:  # fallback: import + register directly
        print(f"addon_install path failed ({e}), trying direct import.")
        sys.path.insert(0, ADDONS_DIR)
        import wiggle_2_ultimate  # noqa
        wiggle_2_ultimate.register()
        print("Wiggle 2 registered via direct import.")


def clear_scene():
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete(use_global=False)
    for coll in (bpy.data.meshes, bpy.data.armatures, bpy.data.actions):
        for x in list(coll):
            coll.remove(x)


def build():
    clear_scene()
    scene = bpy.context.scene
    scene.render.fps = 24
    scene.frame_start = 1
    scene.frame_end = 120

    # Ground plane
    bpy.ops.mesh.primitive_plane_add(size=10, location=(0, 0, 0))
    ground = bpy.context.object
    ground.name = "Ground"

    # Armature with a 5-bone horizontal chain at z=2
    bpy.ops.object.armature_add(enter_editmode=True, location=(0, 0, 2))
    arm = bpy.context.object
    arm.name = "DemoChain"
    ebones = arm.data.edit_bones
    ebones[0].name = "chain_01"
    parent = ebones["chain_01"]
    parent.head = (0, 0, 2)
    parent.tail = (0.5, 0, 2)
    for i in range(2, 6):
        b = ebones.new(f"chain_0{i}")
        b.head = parent.tail
        b.tail = (parent.tail[0] + 0.5, 0, 2)
        b.parent = parent
        b.use_connect = True
        parent = b
    bpy.ops.object.mode_set(mode='OBJECT')

    # Rocking animation on the armature object -> chain lags with spring
    arm.rotation_euler = (0, 0, 0)
    arm.keyframe_insert(data_path="rotation_euler", frame=1)
    arm.rotation_euler[2] = 0.45
    arm.keyframe_insert(data_path="rotation_euler", frame=30)
    arm.rotation_euler[2] = -0.45
    arm.keyframe_insert(data_path="rotation_euler", frame=60)
    arm.rotation_euler[2] = 0.0
    arm.keyframe_insert(data_path="rotation_euler", frame=90)
    for fc in arm.animation_data.action.fcurves:
        for kp in fc.keyframe_points:
            kp.interpolation = 'BEZIER'

    # Wiggle: stiff base -> loose tip
    enable_wiggle()
    scene.wiggle_enable = True
    arm.wiggle_enable = True
    bpy.context.view_layer.objects.active = arm
    bpy.ops.object.mode_set(mode='POSE')
    bones = [arm.pose.bones[f"chain_0{i}"] for i in range(1, 6)]
    n = len(bones)
    for i, pb in enumerate(bones):
        t = i / (n - 1)
        pb.wiggle_enable = True
        pb.wiggle_tail = True
        pb.wiggle_stiff = 800.0 + (60.0 - 800.0) * (t ** 1.3)
        pb.wiggle_damp = 3.0 + (0.4 - 3.0) * t
        pb.wiggle_mass = 1.0
        pb.wiggle_gravity = 1.0
    bpy.ops.object.mode_set(mode='OBJECT')

    os.makedirs(SCENES_DIR, exist_ok=True)
    out = os.path.join(SCENES_DIR, "demo_playground.blend")
    bpy.ops.wm.save_as_mainfile(filepath=out)
    print(f"Saved demo scene: {out}")


if __name__ == "__main__":
    build()
