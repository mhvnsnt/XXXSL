"""XXXSL D0 fix export. Runs inside Blender (background) on a source blend.

Usage: blender -b <src.blend> --python fix_export.py -- <config.json>

Config:
{
  "girl": "mandy",
  "keep_meshes": [...object names...],
  "keep_armatures": [...],
  "sanitize": true/false,
  "hair_particle_jobs": [{"emitter": "head", "width": 0.012, "brow": false}, ...],
  "hair_curve_objects": [{"name": "hair_...", "stride": 13, "width": 0.0126,
                          "weight_source": "Genesis 9 Mesh"}],
  "out_glb": "...",
  "expect_path": "...json"   // written: expected GLB mesh data names -> morph targets, skin joints
}

Order: hair conversion -> sanitize -> delete non-keep -> record expected -> export (pilot settings).
Never saves the .blend; source file untouched.
"""
import bpy, json, sys, math, random
from mathutils import Vector, kdtree

argv = sys.argv[sys.argv.index("--") + 1:]
cfg = json.load(open(argv[0]))
random.seed(1234)

LOG = []
def log(*a):
    s = " ".join(str(x) for x in a)
    LOG.append(s)
    print("FIX:", s, flush=True)

# ---------------------------------------------------------------- hair cards
def build_ribbons(strands, width_root, width_tip_ratio=0.35):
    """strands: list of point-lists (Vector, world space).
    Returns (verts, faces, uvs, root_vert_idx_per_vert) in world space."""
    verts, faces, uvs = [], [], []
    for pts in strands:
        if len(pts) < 2:
            continue
        n = len(pts)
        # cumulative length for v coordinate + taper
        cum = [0.0]
        for i in range(1, n):
            cum.append(cum[-1] + (pts[i] - pts[i - 1]).length)
        total = cum[-1] if cum[-1] > 0 else 1.0
        base = len(verts)
        for i, p in enumerate(pts):
            if i == 0:
                tan = (pts[1] - pts[0])
            elif i == n - 1:
                tan = (pts[-1] - pts[-2])
            else:
                tan = (pts[i + 1] - pts[i - 1])
            if tan.length == 0:
                tan = Vector((0, 0, 1))
            tan.normalize()
            # side vector: cross with a per-strand pseudo-random reference so
            # neighbouring cards are not coplanar (standard card trick)
            ref = Vector((math.sin(base * 12.9898) * 43758.5453 % 1.0 - 0.5,
                          math.sin(base * 78.233) * 12543.123 % 1.0 - 0.5,
                          0.6))
            side = tan.cross(ref)
            if side.length < 1e-5:
                side = tan.cross(Vector((1, 0, 0)))
            if side.length < 1e-5:
                side = Vector((0, 1, 0))
            side.normalize()
            w = width_root * (1.0 - (1.0 - width_tip_ratio) * (cum[i] / total)) * 0.5
            verts.append(tuple(p - side * w))
            verts.append(tuple(p + side * w))
            v = cum[i] / total
            uvs.append((0.0, v)); uvs.append((1.0, v))
        for i in range(n - 1):
            a = base + 2 * i
            faces.append((a, a + 1, a + 3, a + 2))
    return verts, faces, uvs


def copy_weights(card_ob, source_ob, rig_ob):
    """Give every card vertex the weights of the nearest source-mesh vertex."""
    src = source_ob.data
    kd = kdtree.KDTree(len(src.vertices))
    mw = source_ob.matrix_world
    for i, v in enumerate(src.vertices):
        kd.insert(mw @ v.co, i)
    kd.balance()
    # group name -> {vert_idx: weight}
    weights = {}
    group_names = [g.name for g in source_ob.vertex_groups]
    cmw_inv = card_ob.matrix_world.inverted()
    for vi, v in enumerate(card_ob.data.vertices):
        wco = card_ob.matrix_world @ v.co
        _, si, _ = kd.find(wco)
        sv = src.vertices[si]
        for g in sv.groups:
            if g.weight <= 0.001:
                continue
            weights.setdefault(group_names[g.group], {})[vi] = g.weight
    if not weights:
        # Source carries no skinning (e.g. static scalp props): mirror that.
        # Adding an armature modifier with no weights makes the exporter
        # invent a 'neutral_bone' joint and corrupts the joint count.
        return 0
    for name, vw in weights.items():
        grp = card_ob.vertex_groups.get(name) or card_ob.vertex_groups.new(name=name)
        for vi, w in vw.items():
            grp.add([vi], w, 'REPLACE')
    mod = card_ob.modifiers.new("Armature", 'ARMATURE')
    mod.object = rig_ob
    card_ob.parent = rig_ob
    card_ob.matrix_parent_inverse = rig_ob.matrix_world.inverted()
    return len(weights)


def hair_from_particles(emitter_name, width, rig_ob, weight_source_name=None):
    ob = bpy.data.objects[emitter_name]
    wsrc = bpy.data.objects[weight_source_name] if weight_source_name else ob
    dg = bpy.context.evaluated_depsgraph_get()
    ev = ob.evaluated_get(dg)
    # decide hair_key coordinate space: roots should sit on the emitter surface
    def mean_root_dist(world):
        ds = []
        kd = kdtree.KDTree(len(ob.data.vertices))
        for i, v in enumerate(ob.data.vertices):
            kd.insert(ob.matrix_world @ v.co if world else v.co, i)
        kd.balance()
        for eps in ev.particle_systems:
            for p in list(eps.particles)[:30]:
                if len(p.hair_keys):
                    co = p.hair_keys[0].co
                    ds.append(kd.find(co)[2])
        return sum(ds) / max(1, len(ds))
    d_local = mean_root_dist(False)
    d_world = mean_root_dist(True)
    keys_are_world = d_world < d_local
    log(f"{emitter_name}: hair_key space check local={d_local:.4f} world={d_world:.4f} -> {'WORLD' if keys_are_world else 'LOCAL'}")
    all_strands, mats = [], []
    for eps in ev.particle_systems:
        slot = eps.settings.material if hasattr(eps.settings, "material") else 1
        mat = None
        if slot and 1 <= slot <= len(ob.data.materials):
            mat = hair_twin(ob.data.materials[slot - 1], gradient=True)
        strands = []
        for p in eps.particles:
            pts = []
            for hk in p.hair_keys:
                co = Vector(hk.co)
                pts.append(co if keys_are_world else ob.matrix_world @ co)
            if len(pts) >= 2:
                strands.append(pts)
        log(f"  psys {eps.name}: {len(strands)} guide strands, mat={mat.name if mat else None}")
        all_strands.append((strands, mat))
    # build one merged card mesh for this emitter
    verts, faces, uvs, face_mat = [], [], [], []
    mat_list = []
    for strands, mat in all_strands:
        v0 = len(verts)
        sv, sf, su = build_ribbons(strands, width)
        verts += sv; faces += [tuple(x + v0 for x in f) for f in sf]; uvs += su
        if mat not in mat_list:
            mat_list.append(mat)
        face_mat += [mat_list.index(mat)] * len(sf)
    me = bpy.data.meshes.new(f"{emitter_name} HairCards")
    me.from_pydata(verts, [], faces)
    me.update()
    for m in mat_list:
        if m:
            me.materials.append(m)
    for poly, mi in zip(me.polygons, face_mat):
        poly.material_index = mi
    uv_layer = me.uv_layers.new(name="UVMap")
    for loop, uv in zip(me.loops, [uvs[f] for f in []]):
        pass
    # assign uvs per loop from face vertex order
    loop_uv = []
    for f in faces:
        pass
    # simpler: rebuild loop uv list from faces
    loop_uvs = []
    # faces stored as quads in vertex order a,a+1,a+3,a+2 with uv pairs per vertex
    vert_uv = {}
    vi = 0
    # regenerate: verts were appended strand by strand in same order as uvs list
    for idx, uv in enumerate(uvs):
        vert_uv[idx] = uv
    for poly in me.polygons:
        for li in poly.loop_indices:
            vtx = me.loops[li].vertex_index
            uv_layer.data[li].uv = vert_uv[vtx]
    card = bpy.data.objects.new(f"{emitter_name} HairCards", me)
    bpy.context.scene.collection.objects.link(card)
    ngroups = copy_weights(card, wsrc, rig_ob)
    # remove particle systems from the emitter so nothing double-renders/exports
    for mod in list(ob.modifiers):
        if mod.type == 'PARTICLE_SYSTEM':
            ob.modifiers.remove(mod)
    log(f"  -> card mesh '{card.name}': {len(verts)} verts, {len(faces)} quads, weight groups={ngroups}")
    return card.name


def hair_from_curves(obj_name, stride, width, weight_source_name, rig_ob):
    ob = bpy.data.objects[obj_name]
    cu = ob.data
    cu.name = obj_name + " CurvesData"  # free the plain name for the new mesh data
    npts = len(cu.points)
    pos = [0.0] * (npts * 3)
    cu.attributes["position"].data.foreach_get("vector", pos)
    mw = ob.matrix_world
    strands = []
    ncurves = len(cu.curves)
    for ci in range(ncurves):
        if ci % stride != 0:
            continue
        sl = cu.curves[ci]
        start, ln = sl.first_point_index, sl.points_length
        pts = []
        for k in range(start, start + ln):
            co = Vector((pos[3 * k], pos[3 * k + 1], pos[3 * k + 2]))
            pts.append(mw @ co)
        if len(pts) >= 2:
            strands.append(pts)
    verts, faces, uvs = build_ribbons(strands, width)
    me = bpy.data.meshes.new(obj_name)  # same data name as curves obj had? curves data name may differ; set explicitly below
    me.from_pydata(verts, [], faces)
    me.update()
    for m in cu.materials:
        if m:
            me.materials.append(hair_twin(m, gradient=True))
    uv_layer = me.uv_layers.new(name="UVMap")
    for poly in me.polygons:
        for li in poly.loop_indices:
            vtx = me.loops[li].vertex_index
            uv_layer.data[li].uv = uvs[vtx]
    card = bpy.data.objects.new(obj_name, me)
    bpy.context.scene.collection.objects.link(card)
    src = bpy.data.objects[weight_source_name]
    ngroups = copy_weights(card, src, rig_ob)
    # remove the curves object
    bpy.data.objects.remove(ob, do_unlink=True)
    log(f"  curves {obj_name}: {len(strands)} cards from {ncurves} strands (stride {stride}), {len(verts)} verts, groups={ngroups}")
    return card.name


# ------------------------------------------------- hair BSDF -> glTF twins
# The DAZ strand-hair materials use Principled Hair BSDF (+ Intercept color
# ramps), which glTF cannot represent: the exporter silently drops them to
# white. Build Principled twins carrying the author's actual hair colors:
# a baked root->tip gradient texture for strand cards, a flat color for
# scalp-cap mesh slots.
_TWINS = {}

def _srgb(c):
    return 12.92 * c if c <= 0.0031308 else 1.055 * (c ** (1.0 / 2.4)) - 0.055

def _hair_info(mat):
    """(hair_color, ramp) if mat uses a Principled Hair BSDF, else None."""
    if not mat or not mat.use_nodes:
        return None
    hair = ramp = None
    for n in mat.node_tree.nodes:
        if n.type == "BSDF_HAIR_PRINCIPLED":
            hair = n
        elif n.type == "VALTORGB":
            ramp = n.color_ramp
    if hair is None:
        return None
    col = (0.02, 0.01, 0.005, 1.0)
    for inp in hair.inputs:
        if inp.name.lower().startswith("color") or inp.name.lower() == "base color":
            try:
                col = tuple(inp.default_value)
            except Exception:
                pass
            break
    return (col, ramp)

def hair_twin(mat, gradient):
    key = (mat.name, gradient)
    if key in _TWINS:
        return _TWINS[key]
    info = _hair_info(mat)
    if info is None:
        return mat
    color, ramp = info
    twin = bpy.data.materials.new(mat.name + ("_glTFgrad" if gradient else "_glTFflat"))
    twin.use_nodes = True
    bsdf = twin.node_tree.nodes["Principled BSDF"]
    bsdf.inputs["Roughness"].default_value = 0.55
    if ramp is not None and gradient:
        H = 256
        img = bpy.data.images.new(mat.name + "_ramp", width=2, height=H, alpha=False)
        px = []
        for y in range(H):
            c = ramp.evaluate(y / (H - 1))
            rgb = [_srgb(max(0.0, min(1.0, c[i]))) for i in range(3)]
            px.extend(rgb + [1.0])
            px.extend(rgb + [1.0])
        img.pixels = px
        img.colorspace_settings.name = "sRGB"
        tex = twin.node_tree.nodes.new("ShaderNodeTexImage")
        tex.image = img
        twin.node_tree.links.new(tex.outputs["Color"], bsdf.inputs["Base Color"])
    elif ramp is not None:
        c = ramp.evaluate(0.25)
        bsdf.inputs["Base Color"].default_value = (c[0], c[1], c[2], 1.0)
    else:
        bsdf.inputs["Base Color"].default_value = color
    _TWINS[key] = twin
    return twin

def convert_hair_material_slots(report):
    """Replace Hair-BSDF materials on every remaining mesh's slots with
    flat glTF twins (scalp caps etc.)."""
    for ob in bpy.data.objects:
        if ob.type != "MESH" or not hasattr(ob.data, "materials"):
            continue
        for i, m in enumerate(ob.data.materials):
            if m and _hair_info(m) is not None:
                ob.data.materials[i] = hair_twin(m, gradient=False)
                report.append(f"hair-BSDF slot converted: {ob.name} slot {i} {m.name}")

# ------------------------------------------------------- cap face-shell fix
# Lucia-hobossy's `head` emitter cap is a full head-form whose front surface
# sits ~1 mm proud of the body's face skin, so in-engine it shells over the
# face (white with the unexportable Hair BSDF, near-black once twinned).
# Delete only the cap polygons that lie proud of the body's front-face
# surface; the top/back scalp underlay under the strands stays.
def cap_face_fix(obj_name, body_name, report):
    import bmesh
    from mathutils import bvhtree
    ob = bpy.data.objects[obj_name]
    body = bpy.data.objects[body_name]
    bw = [body.matrix_world @ v.co for v in body.data.vertices]
    bpolys = [tuple(p.vertices) for p in body.data.polygons]
    tree = bvhtree.BVHTree.FromPolygons(bw, bpolys)
    mw = ob.matrix_world
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    bm.faces.ensure_lookup_table()
    kill = []
    for f in bm.faces:
        c = mw @ f.calc_center_median()
        if not (1.44 < c.z < 1.76 and abs(c.x) < 0.085):
            continue
        co, normal, _idx, _dist = tree.find_nearest(c)
        if co is None:
            continue
        if (c - co).dot(normal) > 0.0002:
            kill.append(f)
    # pass 2: line-of-sight — any remaining cap poly in the face box that a
    # front ray reaches before the body occludes the face (eye sockets,
    # where the signed-distance test is blind). Index-matched to the poly.
    from mathutils import Vector as _V
    capw = [mw @ v.co for v in ob.data.vertices]
    capp = [tuple(p.vertices) for p in ob.data.polygons]
    cap_tree = bvhtree.BVHTree.FromPolygons(capw, capp)
    killed_idx = {f.index for f in kill}
    for f in bm.faces:
        if f.index in killed_idx:
            continue
        c = mw @ f.calc_center_median()
        if not (1.44 < c.z < 1.78 and abs(c.x) < 0.09):
            continue
        origin = _V((c.x, -0.6, c.z))
        direction = _V((0.0, 1.0, 0.0))
        ch = cap_tree.ray_cast(origin, direction)
        if ch[0] is None or ch[2] != f.index:
            continue
        bh = tree.ray_cast(origin, direction)
        if bh[0] is None or ch[3] < bh[3] - 0.0005:
            kill.append(f)
    bmesh.ops.delete(bm, geom=kill, context="FACES")
    bm.to_mesh(ob.data)
    bm.free()
    report.append(f"cap_face_fix {obj_name}: deleted {len(kill)} face-shell polygons")

# ---------------------------------------------------------------- sanitize
def sanitize_materials():
    changed = []
    for mat in bpy.data.materials:
        if not mat.use_nodes or not mat.node_tree:
            continue
        stack = [mat.node_tree]
        seen = set()
        while stack:
            tree = stack.pop()
            if tree.name in seen:
                continue
            seen.add(tree.name)
            for n in tree.nodes:
                if n.type == 'BSDF_PRINCIPLED':
                    for key in ("Transmission Weight", "Transmission"):
                        if key in n.inputs:
                            old = n.inputs[key].default_value
                            if old != 0.0:
                                n.inputs[key].default_value = 0.0
                                changed.append(f"{mat.name}:{key} {old:.3f}->0")
                    for key in ("Specular IOR Level", "Specular"):
                        if key in n.inputs:
                            old = n.inputs[key].default_value
                            if old > 0.5:
                                n.inputs[key].default_value = 0.5
                                changed.append(f"{mat.name}:{key} {old:.3f}->0.5")
                elif n.type == 'GROUP' and n.node_tree:
                    stack.append(n.node_tree)
    log("sanitize:", changed if changed else "no principled transmission/specular found")
    return changed


# ---------------------------------------------------------------- main
girl = cfg["girl"]
keep_meshes = list(cfg["keep_meshes"])
keep_armatures = list(cfg["keep_armatures"])
rig = bpy.data.objects[keep_armatures[0]]

new_keep = []
for job in cfg.get("hair_particle_jobs", []):
    new_keep.append(hair_from_particles(job["emitter"], job["width"], rig,
                                        job.get("weight_source")))
for job in cfg.get("hair_curve_objects", []):
    new_keep.append(hair_from_curves(job["name"], job["stride"], job["width"],
                                     job["weight_source"], rig))
keep_meshes += new_keep

if cfg.get("cap_face_fix"):
    _rep = []
    cap_face_fix(cfg["cap_face_fix"]["object"], cfg["cap_face_fix"]["body"], _rep)
    for _l in _rep:
        log(_l)

if cfg.get("sanitize"):
    sanitize_materials()

# delete everything not kept (by deletion — flags/exclusion are proven non-fixes)
keep_set = set(keep_meshes) | set(keep_armatures)
deleted = []
for ob in list(bpy.data.objects):
    if ob.name not in keep_set:
        deleted.append(ob.name)
        bpy.data.objects.remove(ob, do_unlink=True)
log(f"deleted {len(deleted)} objects; kept: {sorted(keep_set)}")

_conv = []
convert_hair_material_slots(_conv)
for _line in _conv:
    log(_line)

# expected sheet: GLB mesh DATA names -> morph target count (keys-1), skin joints
expected = {"meshes": {}, "skins": {}, "girl": girl}
for name in keep_meshes:
    ob = bpy.data.objects[name]
    nkeys = 0
    if ob.type == 'MESH' and ob.data.shape_keys and ob.data.shape_keys.key_blocks:
        nkeys = len(ob.data.shape_keys.key_blocks)
    expected["meshes"][ob.data.name] = max(0, nkeys - 1) if nkeys else 0
for name in keep_armatures:
    expected["skins"][name] = len(bpy.data.objects[name].data.bones)
with open(cfg["expect_path"], "w") as f:
    json.dump(expected, f, indent=1)
log("expected:", expected)

bpy.ops.object.select_all(action="SELECT")
bpy.ops.export_scene.gltf(
    filepath=cfg["out_glb"],
    export_format="GLB",
    export_morph=True,
    export_morph_normal=True,
    export_skins=True,
    export_animations=False,
    export_apply=False,
    export_extras=True,
    export_yup=True,
)
import os
log("EXPORTED", cfg["out_glb"], os.path.getsize(cfg["out_glb"]))
with open(cfg["out_glb"] + ".fixlog.json", "w") as f:
    json.dump({"log": LOG, "deleted": deleted}, f, indent=1)
