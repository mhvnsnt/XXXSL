"""Render the SOURCE blend's D0 state (defect-study keep list) with
Eevee at the same framings as the Godot parity shots: front full body
and front close-up. Usage:
blender -b <work blend> -noaudio --python render_source.py -- <outdir>"""
import bpy, os, sys
from mathutils import Vector

argv = sys.argv[sys.argv.index('--') + 1:]
OUTDIR = argv[0]
os.makedirs(OUTDIR, exist_ok=True)

KEEP = {" Mesh", " Eyelashes", "Genesis 8 Female Eyelashes",
        " Hair Mesh", "Lucia", "Hair_Rig"}
for ob in list(bpy.data.objects):
    if ob.name not in KEEP:
        bpy.data.objects.remove(ob, do_unlink=True)

scene = bpy.context.scene
scene.render.engine = 'BLENDER_WORKBENCH'
scene.display.shading.light = 'STUDIO'
scene.display.shading.color_type = 'TEXTURE'
scene.display.shading.show_cavity = True
scene.render.resolution_x = 800
scene.render.resolution_y = 450
scene.render.film_transparent = False
world = bpy.data.worlds.new("W") if not bpy.data.worlds else bpy.data.worlds[0]
scene.world = world
world.use_nodes = True
world.node_tree.nodes["Background"].inputs[0].default_value = (0.10, 0.10, 0.11, 1)
world.node_tree.nodes["Background"].inputs[1].default_value = 0.9

sun_data = bpy.data.lights.new("Sun", 'SUN')
sun_data.energy = 2.2
sun_data.angle = 0.4
sun = bpy.data.objects.new("Sun", sun_data)
scene.collection.objects.link(sun)
sun.rotation_euler = (Vector((0.66, 0.49, -0.49)).to_track_quat('Z', 'Y').to_euler())
fill_data = bpy.data.lights.new("Fill", 'SUN')
fill_data.energy = 0.6
fill = bpy.data.objects.new("Fill", fill_data)
scene.collection.objects.link(fill)
fill.rotation_euler = (Vector((-0.21, -0.24, 2.45)).to_track_quat('Z', 'Y').to_euler())

cam_data = bpy.data.cameras.new("Cam")
cam_data.lens = 40  # ~ matches Godot fov 40 vertical at 16:9 roughly
cam = bpy.data.objects.new("Cam", cam_data)
scene.collection.objects.link(cam)
scene.camera = cam

def look(cam, pos, target):
    cam.location = pos
    direction = Vector(target) - Vector(pos)
    cam.rotation_euler = direction.to_track_quat('-Z', 'Y').to_euler()

# full body: same framing as the Godot stage (cam z=3.35, y=1.02,
# look at (0,0.92,0)); Blender is Z-up: Godot (x,y,z) -> (x,-z,y)
look(cam, (0.0, -3.35, 1.02), (0, 0, 0.92))
scene.render.filepath = os.path.join(OUTDIR, "source_full.png")
bpy.ops.render.render(write_still=True)
# close-up: Godot cam (0.12,1.47,1.05) look (0,1.40,0)
look(cam, (0.12, -1.05, 1.47), (0, 0, 1.40))
scene.render.filepath = os.path.join(OUTDIR, "source_close.png")
bpy.ops.render.render(write_still=True)
print("SOURCE RENDERS DONE", os.listdir(OUTDIR))
