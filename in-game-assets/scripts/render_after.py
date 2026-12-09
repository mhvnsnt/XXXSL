#!/usr/bin/env python3
"""Render the exported pilot .glb at REST pose, same fixed rig as the
'before' renders in retarget_pilot.py, for pixel comparison."""
import bpy, os, sys
from mathutils import Vector

argv = sys.argv[sys.argv.index("--") + 1:]
GLB, WORK = argv[0], argv[1]

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=GLB)
arm = next(o for o in bpy.data.objects if o.type == 'ARMATURE')
arm.data.pose_position = 'REST'
scene = bpy.context.scene
w = bpy.data.worlds.new("PilotBG")
w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (0.23, 0.23, 0.23, 1.0)
scene.world = w
scene.render.engine = 'BLENDER_WORKBENCH'
scene.display.shading.light = 'STUDIO'
scene.display.shading.color_type = 'TEXTURE'
scene.display.shading.background_type = 'VIEWPORT'
scene.display.shading.background_color = (0.05, 0.05, 0.05)
scene.render.resolution_x = 256
scene.render.resolution_y = 256
cam_data = bpy.data.cameras.new("Cam")
cam = bpy.data.objects.new("Cam", cam_data)
scene.collection.objects.link(cam)
scene.camera = cam
target = Vector((0, 0, 0.9))
for name, loc in (("front", (0.0, -4.2, 1.0)), ("threequarter", (3.0, -3.0, 1.3))):
    cam.location = loc
    cam.rotation_euler = (target - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    scene.render.filepath = os.path.join(WORK, f"rest_after_{name}.png")
    bpy.ops.render.render(write_still=True)
print("AFTER RENDERS DONE")
