"""Render an exported GLB in Blender (Eevee), framed on all imported meshes.
Usage: blender -b --factory-startup --python render_export.py -- <in.glb> <out.png> [side]
side: front (-Y camera, default) or back (+Y camera).
"""
import bpy, sys
from mathutils import Vector

argv = sys.argv[sys.argv.index("--") + 1:]
glb_path, out_png = argv[0], argv[1]
side = argv[2] if len(argv) > 2 else "front"

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=glb_path)
scene = bpy.context.scene

mins = Vector((1e9,) * 3); maxs = Vector((-1e9,) * 3)
nmesh = 0
for ob in bpy.data.objects:
    if ob.type == "MESH":
        nmesh += 1
        for c in ob.bound_box:
            w = ob.matrix_world @ Vector(c)
            mins = Vector(map(min, mins, w)); maxs = Vector(map(max, maxs, w))
print("IMPORTED meshes:", nmesh, "bbox size:", tuple(maxs - mins))
center = (mins + maxs) / 2
size = maxs - mins
height = max(size.z, 0.1)

cam_data = bpy.data.cameras.new("DefCam")
cam = bpy.data.objects.new("DefCam", cam_data)
scene.collection.objects.link(cam)
dist = height * 1.45 + 0.6
if side == "front":
    cam.location = (center.x, mins.y - dist, center.z)
    cam.rotation_euler = (1.5707963, 0, 0)
else:
    cam.location = (center.x, maxs.y + dist, center.z)
    cam.rotation_euler = (1.5707963, 0, 3.14159265)
cam_data.clip_end = dist * 10 + 100
scene.camera = cam

ld = bpy.data.lights.new("DefSun", "SUN"); ld.energy = 3.0
lo = bpy.data.objects.new("DefSun", ld); scene.collection.objects.link(lo)
lo.rotation_euler = (0.9, 0.2, 0.4)
ld2 = bpy.data.lights.new("DefFill", "SUN"); ld2.energy = 1.2
lo2 = bpy.data.objects.new("DefFill", ld2); scene.collection.objects.link(lo2)
lo2.rotation_euler = (1.2, -0.3, 2.6)

w = bpy.data.worlds.new("DefWorld")
w.use_nodes = True
bg = w.node_tree.nodes.get("Background")
if bg:
    bg.inputs[0].default_value = (0.22, 0.22, 0.24, 1)
    bg.inputs[1].default_value = 1.0
scene.world = w

if len(argv) > 3 and argv[3] == "WORKBENCH_TEX":
    scene.render.engine = "BLENDER_WORKBENCH"
    scene.display.shading.light = "STUDIO"
    scene.display.shading.color_type = "TEXTURE"
else:
    try:
        scene.render.engine = "BLENDER_EEVEE_NEXT"
    except Exception:
        scene.render.engine = "BLENDER_EEVEE"
scene.render.resolution_x = 700
scene.render.resolution_y = 900
scene.render.image_settings.file_format = "PNG"
scene.render.filepath = out_png
bpy.ops.render.render(write_still=True)
print("RENDERED", out_png)
