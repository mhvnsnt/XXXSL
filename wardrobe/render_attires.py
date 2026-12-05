# Render one girl in each of her attires from her OWN source blend (work on the
# file as opened; nothing is saved back). Outfit pieces are mesh objects named
# "<Girl> <Outfit> - <Piece>" (Mustard/SmutBase convention) or grouped in outfit
# collections. Body/hair/face meshes stay visible for every shot; a NUDE pass
# hides every clothing piece.
# Usage: blender -b --python render_attires.py -- <blend> <outdir> <slug>
import bpy, sys, os, re, math, json
from mathutils import Vector

argv = sys.argv[sys.argv.index('--') + 1:]
BLEND, OUTDIR, SLUG = argv[0], argv[1], argv[2]
NUDE_OK = len(argv) > 3 and argv[3] == 'nude_ok'
os.makedirs(OUTDIR, exist_ok=True)

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.wm.open_mainfile(filepath=BLEND)
# relink textures that ship next to the blend: match every image's filename
# against the package folder tree and point it at the real file
try:
    base = os.path.dirname(os.path.abspath(BLEND))
    by_name = {}
    for dp, _dn, fn in os.walk(base):
        for f in fn:
            by_name.setdefault(f.lower(), os.path.join(dp, f))
    fixed = 0
    for img in bpy.data.images:
        if img.source == 'FILE' and img.filepath:
            cand = by_name.get(os.path.basename(img.filepath).lower())
            if cand and os.path.abspath(cand) != os.path.abspath(bpy.path.abspath(img.filepath)):
                img.filepath = cand
                fixed += 1
    print('[ATTIRE-RENDER] relinked texture files:', fixed)
except Exception as e:
    print('[ATTIRE-RENDER] texture relink failed:', e)

meshes = [o for o in bpy.data.objects if o.type == 'MESH']

BODY_HINTS = ('body', 'skin', 'hair', 'eye', 'teeth', 'tongue', 'lash', 'brow',
              'head', 'nail', 'genital', 'nipple', 'feet', 'foot', 'hand')
JUNK_HINTS = ('cs_', 'custom shape', 'preview', 'floor', 'backdrop', 'sheet', 'wgt-')

def is_junk(o):
    n = o.name.lower()
    return any(h in n for h in JUNK_HINTS) or o.get('is_custom_shape')

def group_of(o):
    """Outfit group key from '<Girl> <Outfit> - <Piece>' naming, else None."""
    if ' - ' in o.name:
        return o.name.split(' - ')[0].strip()
    return None

def is_body(o):
    n = o.name.lower()
    if group_of(o):
        return False
    return any(h in n for h in BODY_HINTS) or len(o.data.polygons) > 0 and not group_of(o)

groups = {}
ungrouped_clothes = []
ALWAYS_ON_HINTS = ('body', 'hair', 'eye', 'collision', 'weapon', 'teeth', 'tongue')
for o in meshes:
    if is_junk(o):
        o.hide_render = True
        continue
    g = group_of(o)
    if g:
        gl = g.lower()
        if any(h in gl for h in ALWAYS_ON_HINTS):
            continue  # body/hair/weapon groups are always-on parts, not attires
        groups.setdefault(g, []).append(o)

# A group counts as an outfit if it has 2+ pieces or its name reads like clothing
passes = []  # (label, [objects to show from groups])
if len(groups) >= 2:
    for g, objs in sorted(groups.items()):
        passes.append((g, objs))
else:
    passes = []

# Base-body meshes hidden inside an outfit group (Tekken/ARP ports: the piece
# literally named '... - Body' with real vert counts) are the body every other
# outfit sits on — treat them as always-on.
BASE_BODY = set()
for o in meshes:
    if ' - ' in o.name and o.name.rsplit(' - ', 1)[1].strip().lower() == 'body' \
            and len(o.data.vertices) >= 1500 and 'collision' not in o.name.lower():
        BASE_BODY.add(o.name)

def unhide_collections():
    """Mustard/Mokujinh-style ports toggle outfits at COLLECTION level too —
    object flags alone then render nothing. Force every collection visible and
    included; the object-level toggles below do the actual selecting."""
    for col in bpy.data.collections:
        col.hide_render = False
    def walk(lc):
        lc.exclude = False
        for ch in lc.children:
            walk(ch)
    for lc in bpy.context.view_layer.layer_collection.children:
        walk(lc)

def frame_and_render(label, show_groups):
    unhide_collections()
    for o in meshes:
        if is_junk(o):
            o.hide_render = True
            continue
        if o.name in BASE_BODY:
            o.hide_render = False
            continue
        g = group_of(o)
        if g is None or any(h in g.lower() for h in ALWAYS_ON_HINTS):
            o.hide_render = False          # body / hair / ungrouped stay on
        else:
            o.hide_render = g not in show_groups
    vis = [o for o in meshes if not o.hide_render]
    if not vis:
        return None
    mn = Vector((1e9, 1e9, 1e9)); mx = Vector((-1e9, -1e9, -1e9))
    for ob in vis:
        for c in ob.bound_box:
            w = ob.matrix_world @ Vector(c)
            mn = Vector(map(min, mn, w)); mx = Vector(map(max, mx, w))
    center = (mn + mx) / 2; height = max(mx.z - mn.z, 0.5)
    scene = bpy.context.scene
    for ob in list(scene.collection.objects):
        if ob.name.startswith('__cam') or ob.name.startswith('__sun') or ob.name.startswith('__fill'):
            bpy.data.objects.remove(ob, do_unlink=True)
    cam_data = bpy.data.cameras.new('__cam'); cam = bpy.data.objects.new('__cam', cam_data)
    scene.collection.objects.link(cam)
    dist = height * 1.55
    cam.location = (center.x, mn.y - dist, center.z + height * 0.05)
    cam.rotation_euler = (math.radians(90), 0, 0)
    cam_data.clip_end = dist * 10
    scene.camera = cam
    sun_data = bpy.data.lights.new('__sun', 'SUN'); sun_data.energy = 3.0
    sun = bpy.data.objects.new('__sun', sun_data); scene.collection.objects.link(sun)
    sun.rotation_euler = (math.radians(50), 0, math.radians(20))
    area_data = bpy.data.lights.new('__fill', 'AREA'); area_data.energy = 900
    fill = bpy.data.objects.new('__fill', area_data); scene.collection.objects.link(fill)
    fill.location = (center.x + 1.5, mn.y - dist * 0.7, center.z + 1.0)
    # Cycles on CPU: EGL/Workbench GPU paths are broken on this box; CPU
    # Cycles is the reliable headless route. Low samples keep it fast.
    scene.render.engine = 'CYCLES'
    scene.cycles.samples = 24
    scene.cycles.device = 'CPU'
    scene.cycles.use_denoising = False
    world = bpy.data.worlds.new('__w')
    world.use_nodes = True
    world.node_tree.nodes['Background'].inputs[0].default_value = (0.25, 0.25, 0.28, 1)
    world.node_tree.nodes['Background'].inputs[1].default_value = 0.7
    scene.world = world
    scene.render.resolution_x = 440; scene.render.resolution_y = 660
    scene.render.film_transparent = False
    # some makers leave the output on a video format — force PNG stills
    scene.render.image_settings.format = 'PNG'
    scene.render.filepath = ''  # reset any inherited animation output path
    safe = re.sub(r'[^A-Za-z0-9]+', '_', label).strip('_')
    out = os.path.join(OUTDIR, f"{SLUG}__{safe}.png")
    scene.render.filepath = out
    bpy.ops.render.render(write_still=True)
    return out

results = []
if passes:
    for g, _objs in passes:
        p = frame_and_render(g, {g})
        if p:
            results.append({"label": g, "file": os.path.basename(p)})
    # nude pass: only when her package is verified to carry a nude body AND a
    # real body mesh exists to show (a base-body piece or ungrouped body)
    has_body = bool(BASE_BODY) or any(
        group_of(o) is None and not is_junk(o)
        and any(h in o.name.lower() for h in ('body', 'skin'))
        and len(o.data.vertices) >= 1500 for o in meshes)
    if NUDE_OK and has_body:
        for o in meshes:
            g = group_of(o)
            if g and o.name not in BASE_BODY \
                    and not any(h in g.lower() for h in ALWAYS_ON_HINTS):
                o.hide_render = True
            elif not is_junk(o):
                o.hide_render = False
        p = frame_and_render('__NUDE__', set())
        if p:
            results.append({"label": "NUDE", "file": os.path.basename(p)})
else:
    p = frame_and_render('__DEFAULT__', set())
    if p:
        results.append({"label": "DEFAULT", "file": os.path.basename(p)})
    # single-outfit files: the nude pass hides clothing-hint meshes directly
    if NUDE_OK:
        CLOTH_HINTS = ('dress', 'shirt', 'pants', 'boots', 'shoes', 'skirt',
                       'jacket', 'coat', 'hat', 'wand', 'case', 'bag', 'armor',
                       'uniform', 'glove', 'sock', 'stocking', 'bra', 'panties',
                       'bikini', 'swimsuit', 'outfit', 'clothes', 'robe', 'vest',
                       'belt', 'suit', 'top')
        hid = 0
        for o in meshes:
            n = o.name.lower()
            if is_junk(o):
                o.hide_render = True
            elif any(h in n for h in ('body', 'skin', 'hair', 'eye', 'earring')):
                o.hide_render = False
            elif any(h in n for h in CLOTH_HINTS):
                o.hide_render = True
                hid += 1
            else:
                o.hide_render = False
        if hid:
            p = frame_and_render('__NUDE__', set())
            if p:
                results.append({"label": "NUDE", "file": os.path.basename(p)})

json.dump(results, open(os.path.join(OUTDIR, f"{SLUG}__passes.json"), "w"), indent=1)
print('[ATTIRE-RENDER]', SLUG, 'passes:', [r['label'] for r in results])
