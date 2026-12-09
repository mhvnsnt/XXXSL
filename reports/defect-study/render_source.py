"""Render a .blend at league D0 state: only the named objects render.
Usage: blender -b <src.blend> --python render_source.py -- <onlist.json> <out.png> <engine>
engine: EEVEE or WORKBENCH. Never saves the .blend.
"""
import bpy, json, sys
from mathutils import Vector

argv = sys.argv[sys.argv.index("--") + 1:]
onlist_path, out_png, engine = argv[0], argv[1], argv[2]
on = set(json.load(open(onlist_path)))

# Memory trim (same as intake inspection renders): heavy modifier stacks
# (SUBSURF/DISPLACE/MULTIRES) off at render time; geometry otherwise untouched.
# Particle STRAND rendering is also off (render_type NONE): Eevee strand
# evaluation OOM-kills this 6 GB cell on these files. The emitter/scalp
# meshes still render; strand counts are documented from file data instead.
for ob in bpy.data.objects:
    if ob.type == "MESH":
        for m in ob.modifiers:
            if m.type in ("SUBSURF", "DISPLACE", "MULTIRES"):
                m.show_render = False
        for ps in ob.particle_systems:
            ps.settings.render_type = "NONE"

scene = bpy.context.scene

# Visibility: only ON objects render. Everything else hide_render=True.
kept, hidden = [], []
for ob in bpy.data.objects:
    if ob.name in on:
        ob.hide_render = False
        kept.append(ob.name)
    else:
        ob.hide_render = True
        if ob.type in ("MESH", "CURVES"):
            hidden.append(ob.name)
print("D0 KEPT:", kept)
print("D0 HIDDEN count:", len(hidden))

# Kill author lights for render; keep our own.
for ob in bpy.data.objects:
    if ob.type == "LIGHT":
        ob.hide_render = True

# Frame on kept geometry (bound_box, unmodified).
mins = Vector((1e9,) * 3); maxs = Vector((-1e9,) * 3)
found = False
for ob in bpy.data.objects:
    if ob.name in on and ob.type in ("MESH", "CURVES"):
        for c in ob.bound_box:
            w = ob.matrix_world @ Vector(c)
            mins = Vector(map(min, mins, w)); maxs = Vector(map(max, maxs, w))
            found = True
if not found:
    raise RuntimeError("no geometry in ON set")
center = (mins + maxs) / 2
size = maxs - mins
height = max(size.z, 0.1)
print("BBOX size:", tuple(size), "center:", tuple(center))

cam_data = bpy.data.cameras.new("DefCam")
cam = bpy.data.objects.new("DefCam", cam_data)
scene.collection.objects.link(cam)
dist = height * 1.45 + 0.6
cam.location = (center.x, mins.y - dist, center.z)
cam.rotation_euler = (1.5707963, 0, 0)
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

if engine == "EEVEE":
    try:
        scene.render.engine = "BLENDER_EEVEE_NEXT"
    except Exception:
        scene.render.engine = "BLENDER_EEVEE"
else:
    scene.render.engine = "BLENDER_WORKBENCH"
    scene.display.shading.light = "STUDIO"
    scene.display.shading.color_type = "TEXTURE" if engine == "WORKBENCH_TEX" else "MATERIAL"

scene.render.resolution_x = 700
scene.render.resolution_y = 900
scene.render.image_settings.file_format = "PNG"
scene.render.filepath = out_png
bpy.ops.render.render(write_still=True)
print("RENDERED", out_png)
