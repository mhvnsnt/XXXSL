"""
Build scenes/scarlett_playground.blend headlessly.

Usage:
    blender --background --python scripts/build_scarlett_stage.py

A ready-to-receive stage for Scarlett_tqZQxXx.blend:
  - Ground plane, 3-point lighting, camera framed for a ~1.8m character.
  - 120-frame timeline.
  - Text block START_HERE: link the model, then run the embedded
    setup_jiggle_bones.py from the Text Editor.

The model itself is NOT in this file (514MB > GitHub's 100MB cap).
Download it from TeraBox into local_models/ (see terabox/Scarlett.md),
then File > Link it in — the scene is already staged for it.
"""
import bpy
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, ".."))
SCENES_DIR = os.path.join(ROOT, "scenes")

START_HERE = """SCARLETT PLAYGROUND — start here
=================================
1. Download Scarlett_tqZQxXx.blend from your TeraBox (All Files root)
   into this repo's local_models/ folder (it's gitignored).
2. In THIS scene: File > Link > local_models/Scarlett_tqZQxXx.blend
   > Collections (or Objects) > pick the character collection.
3. Select the armature, go to Pose Mode, select a bone chain
   (tail / hair / hanging strap...).
4. Text Editor > open the "setup_jiggle_bones.py" text block already
   embedded below > Run Script. Scrub the timeline.
5. Work the drills in practice/02-jiggle-bone-lab.md.

The stage (ground, lights, camera, 120 frames) is already set.
"""


def clear_scene():
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete(use_global=False)
    for coll in (bpy.data.meshes, bpy.data.armatures, bpy.data.actions,
                 bpy.data.lights, bpy.data.cameras):
        for x in list(coll):
            coll.remove(x)


def area_light(name, location, energy, size=3.0, color=(1, 1, 1)):
    bpy.ops.object.light_add(type='AREA', location=location)
    obj = bpy.context.object
    obj.name = name
    obj.data.energy = energy
    obj.data.size = size
    obj.data.color = color
    return obj


def build():
    clear_scene()
    scene = bpy.context.scene
    scene.render.fps = 24
    scene.frame_start = 1
    scene.frame_end = 120

    # Ground
    bpy.ops.mesh.primitive_plane_add(size=12, location=(0, 0, 0))
    bpy.context.object.name = "Ground"

    # 3-point lighting
    area_light("Key", (4, -3, 5), 1200, size=3.0)
    area_light("Fill", (-4, -2, 3), 400, size=4.0, color=(0.9, 0.95, 1))
    area_light("Rim", (0, 5, 4), 700, size=2.0, color=(1, 0.95, 0.9))

    # Camera: framed for a ~1.8m character at origin, tracked to chest height
    bpy.ops.object.empty_add(location=(0, 0, 1.0))
    target = bpy.context.object
    target.name = "CamTarget"
    bpy.ops.object.camera_add(location=(3.6, -4.6, 2.3))
    cam = bpy.context.object
    cam.name = "Camera"
    con = cam.constraints.new(type='TRACK_TO')
    con.target = target
    con.track_axis = 'TRACK_NEGATIVE_Z'
    con.up_axis = 'UP_Y'
    scene.camera = cam

    # Instructions + embedded jiggle script
    starting = bpy.data.texts.new("START_HERE")
    starting.write(START_HERE)
    with open(os.path.join(HERE, "setup_jiggle_bones.py"), encoding="utf-8") as f:
        script = bpy.data.texts.new("setup_jiggle_bones.py")
        script.write(f.read())

    os.makedirs(SCENES_DIR, exist_ok=True)
    out = os.path.join(SCENES_DIR, "scarlett_playground.blend")
    bpy.ops.wm.save_as_mainfile(filepath=out)
    print(f"Saved stage scene: {out}")


if __name__ == "__main__":
    build()
