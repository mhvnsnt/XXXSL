import bpy, sys, os, math
from mathutils import Vector

argv = sys.argv[sys.argv.index("--") + 1:]
mode = argv[0]          # master-raven | gerudo | lilith
out_path = argv[1]

# ---------- visibility rules per girl (D0 = bare body + hair + default features) ----------
def set_vis(name_substrs, visible, obj_filter=None):
    for ob in bpy.data.objects:
        if any(s.lower() in ob.name.lower() for s in name_substrs):
            if obj_filter and not obj_filter(ob):
                continue
            ob.hide_render = not visible
            ob.hide_viewport = not visible

if mode == "master-raven":
    # hide all four outfit sets, glasses, weapons, collision; keep head/face parts + default hair
    hide_terms = ["outfit", "bikini", "suit", "futuristic", "main_", "glasses", "weapon",
                  "collision", "katana", "sword", "necklace", "sandal", "bra", "lower"]
    set_vis(hide_terms, False)
elif mode == "gerudo":
    # gerudo 1 only: hide girls 2-5 collections entirely
    for col in bpy.data.collections:
        if col.name.lower().startswith("gerudo") and not col.name.lower().startswith("gerudo 1"):
            col.hide_render = True
    hide_terms = ["veil", "chain", "armor", "gaiter", "ring", "circlet", "gem", "top",
                  "sword", "pants", "see_through", "seethrough"]
    set_vis(hide_terms, False)
elif mode == "lilith":
    for col in bpy.data.collections:
        if col.name.lower() == "clothes":
            col.hide_render = True
    futa = bpy.data.objects.get("Lilith_Body_Futa")
    if futa:
        futa.hide_render = True
        futa.hide_viewport = True

# ---------- evaluated bounds over visible meshes ----------
deps = bpy.context.evaluated_depsgraph_get()
mins = Vector((1e9, 1e9, 1e9)); maxs = Vector((-1e9, -1e9, -1e9))
found = False
for ob in bpy.data.objects:
    if ob.type == 'MESH' and not ob.hide_render:
        ev = ob.evaluated_get(deps)
        for corner in ev.bound_box:
            w = ev.matrix_world @ Vector(corner)
            mins = Vector(map(min, mins, w)); maxs = Vector(map(max, maxs, w))
            found = True
if not found:
    print("NO VISIBLE MESH"); sys.exit(1)
center = (mins + maxs) / 2
size = maxs - mins
print("BOUNDS", list(mins), list(maxs))

# ---------- clean studio scene ----------
scene = bpy.context.scene
# remove existing cameras/lights
for ob in list(bpy.data.objects):
    if ob.type in ('CAMERA', 'LIGHT'):
        bpy.data.objects.remove(ob, do_unlink=True)

cam_data = bpy.data.cameras.new("Cam")
cam = bpy.data.objects.new("Cam", cam_data)
scene.collection.objects.link(cam)
dist = size.z * 2.4
cam.location = (center.x, center.y - dist, center.z)
cam.rotation_euler = (math.radians(90), 0, 0)
scene.camera = cam

area = bpy.data.lights.new("Key", 'AREA')
area.energy = 1200; area.shape = 'DISK'; area.size = size.z * 1.5
key = bpy.data.objects.new("Key", area)
scene.collection.objects.link(key)
key.location = (center.x + size.z, center.y - dist * 0.7, center.z + size.z)
key.rotation_euler = (math.radians(60), 0, math.radians(30))
fill_d = bpy.data.lights.new("Fill", 'AREA')
fill_d.energy = 500; fill_d.shape = 'DISK'; fill_d.size = size.z
fill = bpy.data.objects.new("Fill", fill_d)
scene.collection.objects.link(fill)
fill.location = (center.x - size.z, center.y - dist * 0.5, center.z + size.z * 0.3)
fill.rotation_euler = (math.radians(80), 0, math.radians(-40))

world = bpy.data.worlds.new("W") if not bpy.data.worlds else bpy.data.worlds[0]
scene.world = world
world.use_nodes = True
world.node_tree.nodes["Background"].inputs[0].default_value = (0.5, 0.5, 0.5, 1)
world.node_tree.nodes["Background"].inputs[1].default_value = 1.0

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
