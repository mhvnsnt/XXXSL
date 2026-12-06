# San Antonio Stars — kit proof build (Blender 4.0, headless)
# Assembles the REAL downloaded CC0 / CC BY parts (no hand-made meshes except
# the grey STAND-IN mannequin, used only for scale/placement because the
# Quaternius base is blocked behind itch.io's JS download flow).
# Parts are recolored to the locked Stars colorway and exported as one .glb.
import bpy, math, os
from mathutils import Vector

SRC = "/home/hatch/workspace/xxxsl/in-game-assets/sources"
OUTDIR = "/home/hatch/workspace/xxxsl/in-game-assets/san-antonio-stars"
os.makedirs(OUTDIR, exist_ok=True)

# --- clean scene ---
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete(use_global=False)
for coll in (bpy.data.meshes, bpy.data.materials, bpy.data.cameras, bpy.data.lights):
    pass

# --- Stars materials (locked colorway) ---
def make_mat(name, rgb, rough=0.55):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    bsdf = m.node_tree.nodes["Principled BSDF"]
    bsdf.inputs["Base Color"].default_value = (*rgb, 1.0)
    bsdf.inputs["Roughness"].default_value = rough
    # Workbench renders use the viewport diffuse color, not the node color
    m.diffuse_color = (*rgb, 1.0)
    return m

WHITE  = make_mat("StarsWhite",  (1.0, 1.0, 1.0))
GOLD   = make_mat("StarsGold",   (1.0, 0.76, 0.12), 0.35)
TEAL   = make_mat("StarsTeal",   (0.12, 0.66, 0.60), 0.5)
EMERALD= make_mat("StarsEmerald",(0.0, 0.48, 0.30), 0.5)
PINK   = make_mat("StarsPink",   (1.0, 0.36, 0.66), 0.5)
GREY   = make_mat("MannequinGrey",(0.16, 0.12, 0.10), 0.7)

def mesh_objs(root):
    out = []
    def walk(o):
        if o.type == 'MESH':
            out.append(o)
        for c in o.children:
            walk(c)
    walk(root)
    return out

def bbox_of(objs):
    mn = Vector((1e9,)*3); mx = Vector((-1e9,)*3)
    for o in objs:
        for v in o.bound_box:
            w = o.matrix_world @ Vector(v)
            mn = Vector(map(min, mn, w)); mx = Vector(map(max, mx, w))
    return mn, mx

def import_part(path):
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=path)
    new = [o for o in bpy.data.objects if o not in before]
    roots = [o for o in new if o.parent is None]
    return roots[0] if roots else new[0]

def normalize(root, target_max):
    objs = mesh_objs(root)
    mn, mx = bbox_of(objs)
    size = mx - mn
    longest = max(size.x, size.y, size.z)
    s = target_max / longest if longest > 0 else 1.0
    root.scale = (s, s, s)
    bpy.context.view_layer.update()
    mn, mx = bbox_of(objs)
    c = (mn + mx) / 2
    root.location -= Vector((c.x, c.y, 0))  # center x/y, keep bottom at z=0 later
    bpy.context.view_layer.update()
    mn, mx = bbox_of(objs)
    root.location.z -= mn.z  # sit on ground
    return objs

def recolor(objs, mat, name_match=None):
    for o in objs:
        if name_match and name_match.lower() not in o.name.lower():
            continue
        o.data.materials.clear()
        o.data.materials.append(mat)

# --- stand-in mannequin (NOT the Quaternius base; scale/placement reference only) ---
def prim(name, kind, loc, scale, mat):
    if kind == 'sphere':
        bpy.ops.mesh.primitive_uv_sphere_add(location=loc)
    elif kind == 'cyl':
        bpy.ops.mesh.primitive_cylinder_add(location=loc)
    elif kind == 'cube':
        bpy.ops.mesh.primitive_cube_add(location=loc)
    o = bpy.context.active_object
    o.name = name
    o.scale = scale
    o.data.materials.append(mat)
    return o

# figure faces +Y; total height ~1.70 m
prim("MannequinHead",  'sphere', (0, 0, 1.56), (0.10, 0.10, 0.11), GREY)
prim("MannequinTorso", 'cyl',    (0, 0, 1.12), (0.19, 0.15, 0.30), GREY)
prim("MannequinHips",  'cube',   (0, 0, 0.88), (0.17, 0.13, 0.10), GREY)
prim("MannequinLegL",  'cyl',    (-0.10, 0, 0.45), (0.07, 0.07, 0.42), GREY)
prim("MannequinLegR",  'cyl',    (0.10, 0, 0.45), (0.07, 0.07, 0.42), GREY)
prim("MannequinArmL",  'cyl',    (-0.27, 0, 1.10), (0.05, 0.05, 0.32), GREY)
prim("MannequinArmR",  'cyl',    (0.27, 0, 1.10), (0.05, 0.05, 0.32), GREY)
bpy.ops.object.select_all(action='DESELECT')

# --- parts: (file, target longest dim m, place xyz, material, name_match) ---
PARTS = [
    ("vinish-football-helmet/football-helmet.glb", 0.34, (0, 0, 1.56), WHITE, None),
    ("3dassets-shoulder-pads/american-football-stadium-kit-shoulder-pads-077313c6.glb", 0.48, (0, 0, 1.38), TEAL, None),
    ("3dassets-receiver-gloves/american-football-stadium-kit-receiver-gloves-6fdd5a07.glb", 0.28, (-0.27, 0, 0.72), WHITE, None),
    ("3dassets-knee-elbow-pads/skate-park-and-street-sports-knee-and-elbow-pad-set-c9198881.glb", 0.30, (0.10, 0, 0.42), EMERALD, None),
    ("3dassets-cleats/american-football-stadium-kit-cleat-pair-bc704c39.glb", 0.32, (0, 0.02, 0.0), GOLD, None),
    ("3dassets-mouthguard/american-football-stadium-kit-mouthguard-182ce637.glb", 0.08, (0, 0.10, 1.52), PINK, None),
    ("vinish-athletic-shorts/athletic-shorts.glb", 0.42, (0, 0, 0.80), WHITE, None),
    ("3dassets-shin-guards/ice-hockey-arena-and-locker-room-shin-guards-0fd9a962.glb", 0.30, (-0.10, 0, 0.30), WHITE, None),
]
report = []
PART_ROOTS = []
for rel, target, loc, mat, nm in PARTS:
    p = os.path.join(SRC, rel)
    root = import_part(p)
    PART_ROOTS.append(root)
    objs = normalize(root, target)
    # recolor: teal facemask on the Vinish helmet if a mask-named mesh exists
    if "vinish-football-helmet" in rel:
        recolor(objs, WHITE)
        recolor(objs, TEAL, "mask")
        recolor(objs, GOLD, "chin")
    else:
        recolor(objs, mat)
    root.location = Vector(loc)
    # gold trim accent: helmet gets gold material on a second pass is skipped; keep single-material per part
    mn, mx = bbox_of(objs)
    tris = sum(len(o.data.polygons) for o in objs)
    report.append(f"{os.path.basename(rel)}: {len(objs)} mesh objs, {tris} tris, size=({mx.x-mn.x:.2f},{mx.y-mn.y:.2f},{mx.z-mn.z:.2f})m at {loc}")

# --- gold star badge decal: small gold disc on chest (texture stand-in, decal content is 0 produced) ---
bpy.ops.mesh.primitive_cylinder_add(location=(0, 0.16, 1.28), rotation=(math.radians(90), 0, 0))
star = bpy.context.active_object
star.name = "StarsBadgeDisc"
star.scale = (0.05, 0.05, 0.005)
star.data.materials.append(GOLD)

# --- ground, lights, cameras ---
bpy.ops.mesh.primitive_plane_add(location=(0, 0, 0), size=4)
g = bpy.context.active_object
g.name = "Ground"
gm = make_mat("Ground", (0.08, 0.08, 0.09), 0.9)
g.data.materials.append(gm)

sun = bpy.data.lights.new("Sun", 'SUN')
sun.energy = 4.0
so = bpy.data.objects.new("Sun", sun)
so.rotation_euler = (math.radians(50), 0, math.radians(30))
bpy.context.collection.objects.link(so)
area = bpy.data.lights.new("Key", 'AREA')
area.energy = 800; area.shape = 'DISK'; area.size = 1.5
ao = bpy.data.objects.new("Key", area)
ao.location = (2, -2.5, 3); ao.rotation_euler = (math.radians(60), 0, math.radians(35))
bpy.context.collection.objects.link(ao)

scene = bpy.context.scene
# Workbench, not EEVEE: this headless box has no EGL/GPU, EEVEE renders
# time out. Workbench still shows the real part colors/shapes.
scene.render.engine = 'BLENDER_WORKBENCH'
scene.display.shading.light = 'STUDIO'
scene.display.shading.color_type = 'MATERIAL'
scene.render.resolution_x = 1024
scene.render.resolution_y = 768
scene.render.film_transparent = False
scene.world = bpy.data.worlds.new("World")
scene.world.use_nodes = True
scene.world.node_tree.nodes["Background"].inputs[0].default_value = (0.9, 0.9, 0.92, 1)

def render_cam(name, loc, rot):
    cam = bpy.data.cameras.new(name)
    cam.lens = 50
    co = bpy.data.objects.new(name, cam)
    co.location = loc
    co.rotation_euler = rot
    bpy.context.collection.objects.link(co)
    scene.camera = co
    scene.render.filepath = os.path.join(OUTDIR, name + ".png")
    bpy.ops.render.render(write_still=True)

# front view: camera at -Y looking at figure
render_cam("stars-proof-front", (0, -3.2, 1.35), (math.radians(82), 0, 0))
render_cam("stars-proof-three-quarter", (2.2, -2.4, 1.8), (math.radians(72), 0, math.radians(42)))

# --- flat-lay proof: same real parts, laid out in a grid (like the 2D kit images) ---
# hide the mannequin, move each part root to a grid slot, top-down render, then restore
part_roots = list(PART_ROOTS)
saved = {o: o.location.copy() for o in part_roots}
for o in bpy.data.objects:
    if o.name.startswith("Mannequin"):
        o.hide_render = True
grid = [(-0.55, 0.55), (0, 0.55), (0.55, 0.55),
        (-0.55, 0), (0, 0), (0.55, 0),
        (-0.55, -0.55), (0, -0.55)]
for o, (gx, gy) in zip(part_roots, grid):
    o.location = (gx, gy, 0.0)
    o.rotation_euler = (0, 0, 0)
bpy.context.view_layer.update()
render_cam("stars-proof-flatlay", (0, 0, 3.4), (0, 0, 0))
for o in bpy.data.objects:
    if o.name.startswith("Mannequin"):
        o.hide_render = False
for o, loc in saved.items():
    o.location = loc
bpy.context.view_layer.update()

# --- export ---
bpy.ops.object.select_all(action='SELECT')
glb = os.path.join(OUTDIR, "san-antonio-stars-kit-proof.glb")
bpy.ops.export_scene.gltf(filepath=glb, export_format='GLB', export_apply=True)
print("PROOF-REPORT")
for r in report:
    print(" -", r)
print("GLB:", glb, os.path.getsize(glb), "bytes")
