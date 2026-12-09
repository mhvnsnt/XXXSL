import bpy, sys, os, math
from mathutils import Vector

argv = sys.argv[sys.argv.index("--") + 1:]
mode = argv[0]          # master-raven | gerudo | lilith
out_path = argv[1]
tex_dir = argv[2] if len(argv) > 2 else None

if tex_dir:
    try:
        bpy.ops.file.find_missing_files(directory=tex_dir)
    except Exception as e:
        print("find_missing_files:", e)
    # re-point any still-unloaded FILE image whose basename exists in tex_dir
    import os as _os
    for img in bpy.data.images:
        if img.source == 'FILE' and list(img.size) == [0, 0]:
            base = _os.path.basename(img.filepath.replace("\\", "/"))
            cand = _os.path.join(tex_dir, base)
            if _os.path.exists(cand):
                img.filepath = cand  # path only; Cycles decodes on demand (reload-all OOMs this VM)
                print("repointed image:", img.name, "->", base)
missing = [img.name for img in bpy.data.images if not img.has_data and img.source == 'FILE']
print("MISSING TEXTURES:", missing)

def hide_col(name):
    col = bpy.data.collections.get(name)
    if col:
        col.hide_render = True

def show_obj(ob, vis=True):
    ob.hide_render = not vis
    ob.hide_viewport = not vis

if mode == "master-raven":
    # object-level hiding ONLY: hiding a parent collection hides its children in
    # the view layer even when the child collection itself is visible (black-frame trap)
    for col in bpy.data.collections:
        col.hide_render = False
    keep_cols = {"T7 Master Raven Body"}
    dreads = bpy.data.objects.get("T7 Master Raven Hair - Main Hair - Brown Dreads")
    for ob in bpy.data.objects:
        if ob.type != 'MESH':
            continue
        if ob is dreads or any(c.name in keep_cols for c in ob.users_collection):
            show_obj(ob, True)
        else:
            show_obj(ob, False)
elif mode == "gerudo":
    for col in bpy.data.collections:
        if col.name != "gerudo 1":
            col.hide_render = True
    hide_terms = ["armor", "gaiter", "ring", "circlet", "acce", "seethrough", "see_through",
                  "sword", "veil", "pants", "chain", "gem", "cloth"]
    for ob in bpy.data.objects:
        if ob.type == 'MESH' and any(c.name == "gerudo 1" for c in ob.users_collection):
            if any(t in ob.name.lower() for t in hide_terms):
                show_obj(ob, False)
elif mode == "lilith":
    for ob in bpy.data.objects:
        if ob.type == 'MESH' and any(c.name == "Clothes" for c in ob.users_collection):
            show_obj(ob, False)
    futa = bpy.data.objects.get("Lilith_Body_Futa")
    if futa:
        show_obj(futa, False)
    fem = bpy.data.objects.get("Lilith_Body_Fem")
    if fem:
        show_obj(fem, True)

deps = bpy.context.evaluated_depsgraph_get()
mins = Vector((1e9, 1e9, 1e9)); maxs = Vector((-1e9, -1e9, -1e9))
found = False
visible_names = []
for ob in bpy.data.objects:
    if ob.type != 'MESH':
        continue
    if ob.hide_render or any(c.hide_render for c in ob.users_collection):
        continue
    ev = ob.evaluated_get(deps)
    visible_names.append(ob.name)
    for corner in ev.bound_box:
        w = ev.matrix_world @ Vector(corner)
        mins = Vector(map(min, mins, w)); maxs = Vector(map(max, maxs, w))
        found = True
print("VISIBLE MESHES:", visible_names)
if not found:
    print("NO VISIBLE MESH"); sys.exit(1)
center = (mins + maxs) / 2
size = maxs - mins
print("BOUNDS size:", list(size), "center:", list(center))

scene = bpy.context.scene
for ob in list(bpy.data.objects):
    if ob.type in ('CAMERA', 'LIGHT'):
        bpy.data.objects.remove(ob, do_unlink=True)

cam_data = bpy.data.cameras.new("Cam")
cam = bpy.data.objects.new("Cam", cam_data)
scene.collection.objects.link(cam)
H = max(size.z, size.y)
dist = H * 2.6
cam.location = (center.x, center.y - dist, center.z)
cam.rotation_euler = (math.radians(90), 0, 0)
scene.camera = cam

def add_light(name, energy, loc, rot, size_):
    d = bpy.data.lights.new(name, 'AREA')
    d.energy = energy; d.shape = 'DISK'; d.size = size_
    o = bpy.data.objects.new(name, d)
    scene.collection.objects.link(o)
    o.location = loc; o.rotation_euler = rot

add_light("Key", 1500, (center.x + H, center.y - dist * 0.7, center.z + H), (math.radians(60), 0, math.radians(30)), H * 1.5)
add_light("Fill", 600, (center.x - H, center.y - dist * 0.5, center.z + H * 0.3), (math.radians(80), 0, math.radians(-40)), H)

# fresh world: a source file's world may carry a disconnected Background node
world = bpy.data.worlds.new("AuditWorld")
scene.world = world
world.use_nodes = True
world.node_tree.nodes["Background"].inputs[0].default_value = (0.5, 0.5, 0.5, 1)
world.node_tree.nodes["Background"].inputs[1].default_value = 1.0

scene.render.film_transparent = False

# --- audit guard: a source file's VSE strips / compositor must not hijack the render ---
if scene.sequence_editor:
    for strip in list(scene.sequence_editor.strips):
        scene.sequence_editor.strips.remove(strip)
    print("VSE strips cleared")
try:
    scene.compositing_node_group = None
except Exception:
    pass

scene.render.engine = 'CYCLES'
scene.cycles.samples = 64
scene.cycles.use_denoising = True
scene.cycles.device = 'CPU'
scene.render.resolution_x = 1000
scene.render.resolution_y = 1500
scene.render.filepath = out_path
scene.render.image_settings.file_format = 'PNG'
bpy.ops.render.render(write_still=True)
print("RENDER DONE", out_path, os.path.getsize(out_path))
