# XXXSL Genesis 9 build. Usage: blender -b --python build_g9.py -- <mode>
# modes: adya | gina | yasmin | morphlib | outfits
import bpy, os, sys, json, gzip, math, traceback, glob

LIB = os.path.expanduser("~/workspace/xxxsl-g9build/daz-lib")
OUT = os.path.expanduser("~/workspace/xxxsl-g9build/out")
CAP = os.path.expanduser("~/workspace/xxxsl-g9build/captures")
os.makedirs(OUT, exist_ok=True); os.makedirs(CAP, exist_ok=True)
mode = sys.argv[sys.argv.index("--") + 1]
log = {"mode": mode, "steps": [], "errors": []}
def note(step, **kw):
    log["steps"].append({"step": step, **kw}); print("G9BUILD:", mode, step, kw, flush=True)

def load_daz(path):
    raw = open(path, "rb").read()
    if raw[:2] == b"\x1f\x8b": raw = gzip.decompress(raw)
    return json.loads(raw.decode("utf-8", "replace"))

BASE_FEM = ["data/Daz 3D/Genesis 9/Base/Morphs/Daz 3D/Base Feminine 9/BaseFeminine_body_bs_Body.dsf",
            "data/Daz 3D/Genesis 9/Base/Morphs/Daz 3D/Base Feminine 9/BaseFeminine_head_bs_Head.dsf"]
GIRLS = {
 "adya": ["data/DAZ 3D/Genesis 9/Base/Morphs/Warloc/Adya/Adya Body.dsf",
          "data/DAZ 3D/Genesis 9/Base/Morphs/Warloc/Adya/Adya Head.dsf"],
 "gina": ["data/DAZ 3D/Genesis 9/Base/Morphs/Hyxod/HXD Gina/HXD Gina Body.dsf",
          "data/DAZ 3D/Genesis 9/Base/Morphs/Hyxod/HXD Gina/HXD Gina Head.dsf"],
 "yasmin": ["data/Daz 3D/Genesis 9/Base/Morphs/VFoxGames/Yasmin Morphs/Yasmin Body Morph.dsf",
            "data/Daz 3D/Genesis 9/Base/Morphs/VFoxGames/Yasmin Morphs/Yasmin Head Morph.dsf"],
}

def import_duf(rel):
    p = os.path.join(LIB, rel)
    before = set(bpy.context.scene.objects)
    r = bpy.ops.daz.easy_import_daz(directory=os.path.dirname(p),
        files=[{"name": os.path.basename(p)}], fitMeshes='MORPHED')
    new = [o for o in bpy.context.scene.objects if o not in before]
    note("import", rel=rel, result=str(r), new=[o.name for o in new])
    return new

def add_morph(body, rel, value):
    doc = load_daz(os.path.join(LIB, rel))
    made = []
    for mod in doc.get("modifier_library", []):
        deltas = mod.get("morph", {}).get("deltas", {}).get("values", [])
        if not deltas: continue
        name = (mod.get("id") or os.path.basename(rel))[:63]
        if not body.data.shape_keys:
            body.shape_key_add(name="Basis", from_mix=False)
        if name in body.data.shape_keys.key_blocks:
            continue
        sk = body.shape_key_add(name=name, from_mix=False)
        basis = body.data.shape_keys.key_blocks["Basis"]
        for d in deltas:
            vn = d[0]; b = basis.data[vn].co
            sk.data[vn].co = (b.x + d[1]*0.01, b.y - d[3]*0.01, b.z + d[2]*0.01)
        sk.value = value
        made.append((name, len(deltas)))
    return made

BODY_DELTAS=None
def fit_transfer(body):
    """Move eyes/lashes/mouth verts by nearest body-vert morph delta."""
    sk = body.data.shape_keys
    if not sk: return
    basis = sk.key_blocks["Basis"]
    deltas = [[0.0,0.0,0.0] for _ in range(len(basis.data))]
    for kb in sk.key_blocks:
        if kb.name == "Basis" or kb.value == 0: continue
        for i in range(len(basis.data)):
            kd = kb.data[i].co; b = basis.data[i].co
            deltas[i][0] += (kd.x-b.x)*kb.value
            deltas[i][1] += (kd.y-b.y)*kb.value
            deltas[i][2] += (kd.z-b.z)*kb.value
    global BODY_DELTAS
    BODY_DELTAS=(deltas,[tuple(basis.data[i].co) for i in range(len(basis.data))])
    from mathutils import kdtree
    kd = kdtree.KDTree(len(basis.data))
    for i in range(len(basis.data)): kd.insert(basis.data[i].co, i)
    kd.balance()
    for ob in bpy.context.scene.objects:
        if ob.type != 'MESH' or ob is body: continue
        if not any(t in ob.name for t in ("Eyes","Eyelashes","Mouth")): continue
        for v in ob.data.vertices:
            co, idx, dist = kd.find(v.co)
            d = deltas[idx]
            v.co.x += d[0]; v.co.y += d[1]; v.co.z += d[2]
        note("fit_transfer", ob=ob.name)

def bake_keys(body, keep=()):
    """Bake nonzero keys into geometry; drop baked keys, keep named ones live
    (re-based onto baked shape)."""
    sk = body.data.shape_keys
    if not sk: return
    basis = sk.key_blocks["Basis"]
    orig = [tuple(basis.data[i].co) for i in range(len(basis.data))]
    kept = {}
    for kb in sk.key_blocks:
        if kb.name == "Basis": continue
        if kb.name in keep:
            kept[kb.name] = ([tuple(kb.data[i].co) for i in range(len(kb.data))], kb.value)
        elif kb.value != 0.0:
            for v in body.data.vertices:
                kd = kb.data[v.index].co
                v.co.x += (kd.x-orig[v.index][0])*kb.value
                v.co.y += (kd.y-orig[v.index][1])*kb.value
                v.co.z += (kd.z-orig[v.index][2])*kb.value
    baked = [tuple(v.co) for v in body.data.vertices]
    bpy.ops.object.select_all(action='DESELECT'); body.select_set(True)
    bpy.context.view_layer.objects.active = body
    bpy.ops.object.shape_key_remove(all=True)
    if kept:
        body.shape_key_add(name="Basis", from_mix=False)
        for name, (coords, val) in kept.items():
            nsk = body.shape_key_add(name=name, from_mix=False)
            for i, c in enumerate(coords):
                nsk.data[i].co = (baked[i][0]+c[0]-orig[i][0],
                                  baked[i][1]+c[1]-orig[i][1],
                                  baked[i][2]+c[2]-orig[i][2])
            nsk.value = val
    note("baked", kept=list(kept))

def load_img(path, max_px=2048):
    if "N.jpg" in path or "_NM" in path: max_px = 1024
    scaled = os.path.join(OUT, "tex", str(max_px) + "_" + os.path.basename(path))
    alt = os.path.join(OUT, "tex", "1024_" + os.path.basename(path))
    use = scaled if os.path.exists(scaled) else (alt if os.path.exists(alt) else path)
    for im in bpy.data.images:
        if os.path.abspath(im.filepath) == os.path.abspath(use): return im
    return bpy.data.images.load(use)

def principled(mat, diffuse=None, normal=None, rough=0.55, alpha_tex=False, base_color=None, alpha_invert=False, alpha_only=False):
    mat.use_nodes = True
    nt = mat.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial"); out.location = (400, 0)
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled"); bsdf.location = (150, 0)
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    bsdf.inputs["Roughness"].default_value = rough
    if base_color: bsdf.inputs["Base Color"].default_value = base_color
    if diffuse:
        tex = nt.nodes.new("ShaderNodeTexImage"); tex.image = load_img(diffuse)
        tex.location = (-250, 100)
        if not alpha_only:
            nt.links.new(tex.outputs["Color"], bsdf.inputs["Base Color"])
        if alpha_tex and alpha_invert:
            inv = nt.nodes.new("ShaderNodeInvert"); inv.location = (-20, 250)
            nt.links.new(tex.outputs["Color"], inv.inputs["Color"])
            nt.links.new(inv.outputs["Color"], bsdf.inputs["Alpha"])
        elif alpha_tex and alpha_only:
            nt.links.new(tex.outputs["Color"], bsdf.inputs["Alpha"])
            mat.surface_render_method = 'DITHERED'
        elif alpha_tex:
            nt.links.new(tex.outputs["Alpha"], bsdf.inputs["Alpha"])
            mat.surface_render_method = 'DITHERED'
    if normal:
        ntex = nt.nodes.new("ShaderNodeTexImage"); ntex.image = load_img(normal)
        ntex.image.colorspace_settings.name = 'Non-Color'; ntex.location = (-250, -200)
        nm = nt.nodes.new("ShaderNodeNormalMap"); nm.location = (-20, -200)
        nt.links.new(ntex.outputs["Color"], nm.inputs["Color"])
        nt.links.new(nm.outputs["Normal"], bsdf.inputs["Normal"])
    return mat

SKIN = os.path.join(LIB, "Runtime/textures/VFoxGames/Genesis9/Yasmin")
TILES = {0: ("Head", "Head"), 1: ("Body", "Body"), 2: ("Legs", "Legs"),
         3: ("Arms", "Arms"), 4: ("Nails", None)}

def skin_body(body):
    """Split single UDIM material into per-tile materials, UVs folded to 0-1."""
    me = body.data
    uv = me.uv_layers.active.data
    mats = []
    for tile in sorted(TILES):
        label, surf = TILES[tile]
        m = bpy.data.materials.new("G9Skin_" + label)
        if surf:
            principled(m, os.path.join(SKIN, surf + ".jpg"),
                       os.path.join(SKIN, surf + "N.jpg"), rough=0.5)
        else:
            principled(m, None, None, rough=0.35, base_color=(0.85, 0.62, 0.58, 1))
        mats.append(m)
    me.materials.clear()
    for m in mats: me.materials.append(m)
    counts = {}
    for poly in me.polygons:
        us = [uv[li].uv.x for li in poly.loop_indices]
        tile = int(math.floor(sum(us)/len(us)))
        tile = min(max(tile, 0), 4)
        poly.material_index = tile
        counts[tile] = counts.get(tile, 0) + 1
    for loop in uv:
        loop.uv.x -= math.floor(loop.uv.x)
        loop.uv.y -= math.floor(loop.uv.y)
    note("skin_tiles", counts=counts)

def dress_face():
    for ob in bpy.context.scene.objects:
        if ob.type != 'MESH': continue
        if "Eyes" in ob.name:
            for loop in ob.data.uv_layers.active.data:
                loop.uv.y = 1.0 - loop.uv.y
            for i, m in enumerate(list(ob.data.materials)):
                if m and "Moisture" in m.name:
                    nm = bpy.data.materials.new("G9EyeMoisture")
                    principled(nm, None, None, rough=0.05, base_color=(1,1,1,1))
                    nm.node_tree.nodes["Principled BSDF"].inputs["Alpha"].default_value = 0.08
                    nm.surface_render_method = 'DITHERED'
                    ob.data.materials[i] = nm
                elif m:
                    nm = bpy.data.materials.new("G9Eyes_CaptivatingGazeEmerald")
                    principled(nm, os.path.join(LIB, "Runtime/textures/captivating gaze/CE_Emerald.png"), None, rough=0.15)
                    ob.data.materials[i] = nm
        elif "Eyelashes" in ob.name:
            lash = os.path.join(LIB, "Runtime/Textures/DAZ/Characters/Genesis9/Base/Eyelashes/Genesis9_Eyelashes01_C.jpg")
            nm = bpy.data.materials.new("G9Eyelashes")
            principled(nm, lash if os.path.exists(lash) else None, None, rough=0.6,
                       alpha_tex=True, alpha_invert=False, alpha_only=True, base_color=(0.02,0.02,0.02,1))
            ob.data.materials.clear(); ob.data.materials.append(nm)
        elif "Mouth" in ob.name:
            mouth = os.path.join(LIB, "Runtime/Textures/DAZ/Characters/Genesis9/Base/Genesis9_Mouth_D_1001.jpg")
            nm = bpy.data.materials.new("G9Mouth")
            principled(nm, mouth if os.path.exists(mouth) else None, None, rough=0.3)
            ob.data.materials.clear(); ob.data.materials.append(nm)

def cloth_fit(meshes):
    if not BODY_DELTAS: return
    deltas, basis_co = BODY_DELTAS
    from mathutils import kdtree, Vector
    kd = kdtree.KDTree(len(basis_co))
    for i,c in enumerate(basis_co): kd.insert(Vector(c), i)
    kd.balance()
    for ob in meshes:
        for v in ob.data.vertices:
            co, idx, dist = kd.find(v.co)
            d = deltas[idx]
            # only transfer where clothing is near body surface
            if dist < 0.08:
                v.co.x += d[0]; v.co.y += d[1]; v.co.z += d[2]
        note("cloth_fit", ob=ob.name)

def cloth_materials(meshes, duf_rel):
    import re
    from urllib.parse import unquote
    raw = open(os.path.join(LIB, duf_rel), "rb").read()
    if raw[:2] == b"\x1f\x8b": raw = gzip.decompress(raw)
    txt = raw.decode("utf-8", "replace")
    urls = [unquote(u) for u in sorted(set(re.findall(r'/Runtime/[^"]+\.(?:jpg|png)', txt)))]
    basecolors = [u for u in urls if "BaseColor" in u or "Base Color" in u]
    note("cloth_tex", duf=duf_rel, basecolors=basecolors)
    for ob in meshes:
        for i, m in enumerate(list(ob.data.materials)):
            if not m: continue
            pick = None
            for u in basecolors:
                if m.name.replace("-1","") in u or os.path.basename(u).split("_")[0] in m.name:
                    pick = u; break
            if pick is None and basecolors:
                pick = basecolors[min(i, len(basecolors)-1)]
            nm = bpy.data.materials.new(ob.name + "_" + m.name)
            principled(nm, (LIB + pick) if pick else None, None, rough=0.7)
            ob.data.materials[i] = nm

def setup_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.preferences.addon_enable(module="import_daz")
    from import_daz.settings import GS
    GS.contentDirs = [LIB]; GS.materialMethod = 'BSDF'
    import_duf("People/Genesis 9/Genesis 9.duf")
    import_duf("People/Genesis 9/Anatomy/Daz Originals/Base Anatomy/Genesis 9 Eyes.duf")
    import_duf("People/Genesis 9/Anatomy/Daz Originals/Base Anatomy/Genesis 9 Eyelashes.duf")
    import_duf("People/Genesis 9/Anatomy/Daz Originals/Base Anatomy/Genesis 9 Mouth.duf")
    body = None
    for ob in bpy.context.scene.objects:
        if ob.type == 'MESH' and len(ob.data.vertices) == 25182: body = ob
    if body is None: raise RuntimeError("no 25182 body")
    return body

def render(body, name, face=False, extra_hide=()):
    scene = bpy.context.scene
    scene.render.engine = 'CYCLES'
    scene.cycles.samples = 24
    scene.cycles.use_denoising = True
    scene.cycles.device = 'CPU'
    scene.render.resolution_x = 700; scene.render.resolution_y = 1050
    world = bpy.data.worlds.new("W"); scene.world = world; world.use_nodes = True
    bg = world.node_tree.nodes.get("Background")
    bg.inputs[0].default_value = (0.10, 0.11, 0.14, 1); bg.inputs[1].default_value = 1.0
    dg = bpy.context.evaluated_depsgraph_get()
    ev = body.evaluated_get(dg)
    import mathutils
    corners = [body.matrix_world @ mathutils.Vector(c) for c in ev.bound_box]
    zmin = min(c.z for c in corners); zmax = max(c.z for c in corners)
    height = zmax - zmin; cz = (zmin+zmax)/2
    cam_data = bpy.data.cameras.new("Cam"); cam = bpy.data.objects.new("Cam", cam_data)
    scene.collection.objects.link(cam); scene.camera = cam
    if face:
        cam.location = (0, -0.55, zmax - 0.14); cam_data.lens = 60
    else:
        cam.location = (0, -height*1.45, cz); cam_data.lens = 50
    cam.rotation_euler = (math.radians(90), 0, 0)
    for nm, energy, rot in (("Sun", 3.0, (0.9, 0.2, -0.5)), ("Fill", 1.2, (1.2, -0.4, 2.6))):
        ld = bpy.data.lights.new(nm, 'SUN'); ld.energy = energy
        lo = bpy.data.objects.new(nm, ld); scene.collection.objects.link(lo)
        lo.rotation_euler = rot
    path = os.path.join(CAP, name + ".png")
    scene.render.filepath = path
    bpy.ops.render.render(write_still=True)
    note("render", path=path, height=round(height, 3))
    bpy.data.objects.remove(cam); 
    for nm in ("Sun", "Fill"):
        if nm in bpy.data.objects: bpy.data.objects.remove(bpy.data.objects[nm])

def export_glb(objects, name):
    bpy.ops.object.select_all(action='DESELECT')
    for ob in objects: ob.select_set(True)
    path = os.path.join(OUT, name + ".glb")
    bpy.ops.export_scene.gltf(filepath=path, export_format='GLB', use_selection=True,
        export_apply=False, export_morph=True, export_morph_normal=False,
        export_skins=True, export_def_bones=False)
    note("glb", path=path, bytes=os.path.getsize(path))
    return path

try:
    body = setup_scene()
    if mode in GIRLS:
        for rel in BASE_FEM: note("morph", made=add_morph(body, rel, 1.0))
        for rel in GIRLS[mode]: note("morph", made=add_morph(body, rel, 1.0))
        fit_transfer(body); bake_keys(body)
        skin_body(body); dress_face()
        render(body, "g9-" + mode + "-d0")
        render(body, "g9-" + mode + "-face", face=True)
        objs = [o for o in bpy.context.scene.objects if o.type in ('MESH', 'ARMATURE')]
        export_glb(objs, mode + "_g9")
        bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, mode + "_g9.blend"))
    elif mode == "morphlib":
        dials = []
        for rel in BASE_FEM: dials += add_morph(body, rel, 1.0)
        for g in GIRLS.values():
            for rel in g: dials += add_morph(body, rel, 0.0)
        for rel in sorted(glob.glob(os.path.join(LIB,
                "data/DAZ 3D/Genesis 9/Base/Morphs/UndeadCrabstick/Art Theory Body/*.dsf"))):
            dials += add_morph(body, os.path.relpath(rel, LIB), 0.0)
        for rel in sorted(glob.glob(os.path.join(LIB,
                "data/DAZ 3D/Genesis 9/Base/Morphs/UndeadCrabstick/Alternative Genders/*.dsf"))):
            dials += add_morph(body, os.path.relpath(rel, LIB), 0.0)
        note("dials_total", count=len(dials), dials=[d[0] for d in dials])
        # bake Base Feminine only, keep every other dial live
        keep = [d[0] for d in dials if not d[0].startswith("BaseFeminine")]
        bake_keys(body, keep=set(keep))
        skin_body(body); dress_face()
        # proof render: Adya dial on
        for kb in body.data.shape_keys.key_blocks:
            if kb.name.startswith("Adya"): kb.value = 1.0
        render(body, "g9-morphlib-adya-dial")
        for kb in body.data.shape_keys.key_blocks:
            if kb.name.startswith("Adya"): kb.value = 0.0
        objs = [o for o in bpy.context.scene.objects if o.type in ('MESH', 'ARMATURE')]
        export_glb(objs, "genesis9_morphlib")
        with open(os.path.join(OUT, "genesis9_dials.json"), "w") as f:
            json.dump([{"name": d[0], "deltas": d[1]} for d in dials], f, indent=1)
    elif mode == "outfits":
        for rel in BASE_FEM: add_morph(body, rel, 1.0)
        for rel in GIRLS["adya"]: add_morph(body, rel, 1.0)
        fit_transfer(body); bake_keys(body); skin_body(body); dress_face()
        pieces = {
         "g9-sexy-pleated-swimsuit": "People/Genesis 9/Clothing/zer/zer Pleated swimsuit/zer Pleated swimsuit G9.duf",
         "g9-trainee-shirt": "People/Genesis 9/Clothing/KuraiKya/Womanswear/Trainee Outfit/Trainee Shirt.duf",
         "g9-trainee-jeans": "People/Genesis 9/Clothing/KuraiKya/Womanswear/Trainee Outfit/Trainee Jeans.duf",
         "g9-trainee-sneakers": "People/Genesis 9/Clothing/KuraiKya/Womanswear/Trainee Outfit/Trainee Sneakers.duf",
         "g9-trainee-suspenders": "People/Genesis 9/Clothing/KuraiKya/Womanswear/Trainee Outfit/Trainee Supenders.duf",
         "g9-london-tanktop": None, "g9-london-pants": None, "g9-london-shoes": None,
        }
        # find London wearable dufs
        for p in glob.glob(os.path.join(LIB, "People/**/London*.duf"), recursive=True):
            low = os.path.basename(p).lower()
            if "tank" in low: pieces["g9-london-tanktop"] = os.path.relpath(p, LIB)
            elif "pant" in low: pieces["g9-london-pants"] = os.path.relpath(p, LIB)
            elif "shoe" in low: pieces["g9-london-shoes"] = os.path.relpath(p, LIB)
        note("pieces", pieces=pieces)
        groups = {"swimsuit": ["g9-sexy-pleated-swimsuit"],
                  "trainee": ["g9-trainee-shirt","g9-trainee-jeans","g9-trainee-sneakers","g9-trainee-suspenders"],
                  "london": ["g9-london-tanktop","g9-london-pants","g9-london-shoes"]}
        imported = {}
        for pid, rel in pieces.items():
            if not rel:
                note("piece_missing", id=pid); continue
            new = import_duf(rel)
            meshes = [o for o in new if o.type == 'MESH']
            arms = [o for o in new if o.type == 'ARMATURE']
            cloth_fit(meshes); cloth_materials(meshes, rel)
            imported[pid] = (meshes, arms)
            for m in meshes:
                note("piece_mesh", id=pid, name=m.name, verts=len(m.data.vertices),
                     mats=[x.name if x else None for x in m.data.materials])
            export_glb(meshes + arms, pid)
        for gname, ids in groups.items():
            for pid, (meshes, arms) in imported.items():
                for m in meshes: m.hide_render = pid not in ids
            render(body, "g9-adya-" + gname)
except Exception as e:
    log["errors"].append({"error": str(e), "trace": traceback.format_exc()})
    print("G9BUILD FAILED", mode, e, flush=True); traceback.print_exc()
finally:
    with open(os.path.join(OUT, "build_log_" + mode + ".json"), "w") as f:
        json.dump(log, f, indent=1)
print("G9BUILD END", mode, flush=True)
