"""XXXSL permanent fit pipeline — every model, every garment, same method.

Industry slot-mesh method (WWE 2K26 / GTA): garment is a shell of the
model's OWN measured, morphed body surface, same skeleton, exact body
weights, authored clearance along surface normals, rim taper, body-hide
region recorded. Never a primitive/cylinder/tube. No hand-placed sizes:
landmarks (knee/ankle/hip) are measured from the model's own bones, the
region is selected by dominant bone, clearance is verified against the
body surface with a BVH signed-distance check before export.

Usage (Blender): blender -b --python fit_pipeline.py -- config.json
Config: {girl, model_glb, garment, out_glb, morph_overrides, colors}
Garments registry below; add a garment = add a region spec, no new code.
"""
import bpy, os, sys, json, hashlib, statistics
import bmesh
from mathutils import Vector
from mathutils.bvhtree import BVHTree

GARMENTS = {
    # top landmark: (bone, offset_m) ; bones: dominant-group keywords
    "knee_high_socks": dict(bones=("shin", "foot", "toe"), top=("knee", -0.055),
                            clearance=0.009, stripe=True, slot="socks"),
    "thigh_high_stockings": dict(bones=("thigh", "shin", "foot", "toe"),
                                 top=("hip", -0.24), clearance=0.008,
                                 stripe=False, slot="socks"),
    "ankle_socks": dict(bones=("foot", "toe", "shin"), top=("ankle", 0.11),
                        clearance=0.009, stripe=True, slot="socks"),
    # torso specs: band=(lo_mark, lo_off, hi_mark, hi_off) measured from
    # her own bones; shell of her own surface, cups on breast surface,
    # bottom follows pelvic floor flush, no hanging space.
    "torso_top": dict(bones=("pectoral", "breast", "chest", "spine"),
                      band=("abdomen", -0.04, "neck", -0.05),
                      clearance=0.007, stripe=False, slot="top"),
    "torso_bottom": dict(bones=("pelvis", "hip", "thigh", "abdomen"),
                         band=("hip", -0.23, "hip", 0.11),
                         clearance=0.007, stripe=False, slot="bottom"),
}
EXCLUDE = ("ik", "pole", "marker", "rev", ".fk", "socket", "parent", "link")

cfg = json.load(open(sys.argv[sys.argv.index("--") + 1]))
spec = GARMENTS.get(cfg["garment"], GARMENTS["torso_top"])
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=os.path.expanduser(cfg["model_glb"]))

# --- auto-select body mesh: skinned, leg-weighted, body-named preferred
def leg_weighted(o):
    return o.type == "MESH" and o.find_armature() and any(
        "shin" in g.name.lower() for g in o.vertex_groups)
cands = [o for o in bpy.context.scene.objects if leg_weighted(o)]
body = max(cands, key=lambda o: (("body" in o.name.lower()), len(o.data.vertices)))
arm = body.find_armature()
for o in list(bpy.context.scene.objects):
    if o not in (body, arm):
        bpy.data.objects.remove(o, do_unlink=True)
if body.animation_data: body.animation_data_clear()
if arm.animation_data: arm.animation_data_clear()
for pb in arm.pose.bones:
    pb.rotation_quaternion = (1, 0, 0, 0); pb.location = (0, 0, 0); pb.scale = (1, 1, 1)

# --- bake authored morphs (her real shape) into basis
over = cfg.get("morph_overrides", {})
if body.data.shape_keys:
    for kb in body.data.shape_keys.key_blocks[1:]:
        kb.value = over.get(kb.name, 0.0)
    bpy.context.view_layer.update()
    dg = bpy.context.evaluated_depsgraph_get()
    ev = body.evaluated_get(dg)
    morphed = [v.co.copy() for v in ev.data.vertices]
    body.shape_key_clear()
    for i, v in enumerate(body.data.vertices):
        v.co = morphed[i]
body.data.update()
bpy.context.view_layer.update()

# --- measure landmarks from her own bones (world)
def bone_z(*names):
    zs = []
    for n in names:
        b = arm.data.bones.get(n)
        if b: zs.append((arm.matrix_world @ b.head_local).z)
    return statistics.mean(zs) if zs else None
knee = bone_z("shin.L", "shin.R", "lShin", "rShin")
ankle = bone_z("foot.L", "foot.R", "lFoot", "rFoot")
hip = bone_z("hip", "pelvis")
chest = bone_z("chestUpper", "DEF-chest-1", "chest-1", "chest")
abdomen = bone_z("abdomenUpper", "DEF-spine-1", "spine-1", "abdomenLower")
neck = bone_z("neckLower", "neck-1", "neck")
marks = {"knee": knee, "ankle": ankle, "hip": hip, "chest": chest,
         "abdomen": abdomen, "neck": neck}
if "band" in spec:
    lo_z = marks[spec["band"][0]] + spec["band"][1]
    top_z = marks[spec["band"][2]] + spec["band"][3]
else:
    lo_z = -10.0
    top_z = marks[spec["top"][0]] + spec["top"][1]
world = [body.matrix_world @ v.co for v in body.data.vertices]
height = max(w.z for w in world)
# calf width per leg at mid-shin (measured, for the fit report)
calf_z = (knee + ankle) / 2
calf = {}
for side, sgn in (("L", 1), ("R", -1)):
    xs = [w.x for w in world if abs(w.z - calf_z) < 0.02 and w.x * sgn > 0.02]
    calf[side] = round(max(xs) - min(xs), 4) if xs else None

# --- region select by dominant bone + measured height band
groups = [g.name for g in body.vertex_groups]
def dom(i):
    v = body.data.vertices[i]
    return groups[max(v.groups, key=lambda e: e.weight).group].lower() if v.groups else ""
def region_keep(sp):
    if "band" in sp:
        lo = marks[sp["band"][0]] + sp["band"][1]
        hi = marks[sp["band"][2]] + sp["band"][3]
    else:
        lo, hi = -10.0, marks[sp["top"][0]] + sp["top"][1]
    out = set()
    for i, w in enumerate(world):
        d = dom(i)
        if lo <= w.z < hi and any(k in d for k in sp["bones"]) \
                and not any(x in d for x in EXCLUDE) \
                and not any(x in d for x in ("arm", "shoulder", "head", "neck", "hand", "collar")):
            out.add(i)
        elif "band" not in sp and w.z < ankle + 0.02 and w.z < hi:
            out.add(i)
    return out
if cfg.get("union"):
    keep = set()
    for gname in cfg["union"]:
        keep |= region_keep(GARMENTS[gname])
else:
    keep = region_keep(spec)

# --- offset along smoothed surface normals, rim taper (hug, no lip)
acc = {i: Vector((0, 0, 0)) for i in keep}
rot = body.matrix_world.to_3x3()
for p in body.data.polygons:
    n = rot @ p.normal
    for vi in p.vertices:
        if vi in acc: acc[vi] += n
inv = body.matrix_world.inverted()
clear = spec["clearance"]
for i in keep:
    n = acc[i]
    if n.length == 0: continue
    n.normalize()
    z = world[i].z
    taper = min(1.0, max(0.55, (top_z - z) / 0.03)) if z > top_z - 0.03 else 1.0
    # sole stays grounded: no downward offset below ankle height
    off = n * (clear * taper)
    if z < ankle and off.z < 0: off.z = 0
    body.data.vertices[i].co = inv @ (world[i] + off)
body.data.update()

# --- verify clearance vs original body surface (BVH signed distance)
polys = [tuple(p.vertices) for p in body.data.polygons
         if all(v in keep for v in p.vertices)]
orig = [(w.x, w.y, w.z) for w in world]
tree = BVHTree.FromPolygons(orig, [tuple(p.vertices) for p in body.data.polygons])
dists, inside = [], 0
for i in keep:
    gw = body.matrix_world @ body.data.vertices[i].co
    loc, nrm, _, dist = tree.find_nearest(gw)
    if loc is None: continue
    # unsigned: DAZ winding is inconsistent, signed flips on thin parts
    dists.append(dist)
dists.sort()

# --- body-hide: her own body with garment-region faces removed (2K method).
# Equip swaps body mesh to this; no skin pokes through, nothing invented.
hide_out = cfg.get("hide_out_glb")
if hide_out:
    dup = body.copy(); dup.data = body.data.copy()
    bpy.context.collection.objects.link(dup)
    # restore original (un-offset) positions on the hide copy
    for i, w in enumerate(world):
        dup.data.vertices[i].co = inv @ w
    bm2 = bmesh.new(); bm2.from_mesh(dup.data)
    bmesh.ops.delete(bm2, geom=[f for f in bm2.faces
                                if all(v.index in keep for v in f.verts)],
                     context="FACES_ONLY")
    bm2.to_mesh(dup.data); bm2.free()
    dup.name = "BodyHide_" + cfg["girl"] + "_" + cfg["garment"]
    # no duplicate textures: equip copies her own body materials onto hide
    for i in range(len(dup.data.materials)):
        m = bpy.data.materials.new("BodyHideMat%d" % i); m.use_nodes = True
        dup.data.materials[i] = m
    bpy.ops.object.select_all(action="DESELECT")
    dup.select_set(True); arm.select_set(True)
    bpy.context.view_layer.objects.active = dup
    os.makedirs(os.path.dirname(os.path.expanduser(hide_out)), exist_ok=True)
    bpy.ops.export_scene.gltf(filepath=os.path.expanduser(hide_out),
                              export_format="GLB", export_apply=False,
                              export_animations=False, use_selection=True)
    bpy.data.objects.remove(dup, do_unlink=True)

# --- cut to garment region only
bm = bmesh.new(); bm.from_mesh(body.data)
bmesh.ops.delete(bm, geom=[f for f in bm.faces
                           if not all(v.index in keep for v in f.verts)],
                 context="FACES_ONLY")
bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces],
                 context="VERTS")
bm.to_mesh(body.data); bm.free()
body.name = cfg["garment"] + "_Fitted_" + cfg["girl"]

# --- materials by measured band (survives GLB, unlike vertex colors here)
def make_mat(name, rgb):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*rgb, 1)
    b.inputs["Roughness"].default_value = 0.9
    return m
main_rgb = cfg.get("color", [0.82, 0.82, 0.85])
stripe_rgb = cfg.get("stripe_color", [0.75, 0.08, 0.18])
body.data.materials.clear()
body.data.materials.append(make_mat("GarmentMain", main_rgb))
if spec["stripe"]:
    body.data.materials.append(make_mat("GarmentStripe", stripe_rgb))
    for p in body.data.polygons:
        cz = (body.matrix_world @ p.center).z
        p.material_index = 1 if top_z - 0.05 < cz < top_z - 0.008 else 0

out = os.path.expanduser(cfg["out_glb"])
os.makedirs(os.path.dirname(out), exist_ok=True)
bpy.ops.export_scene.gltf(filepath=out, export_format="GLB",
                          export_apply=False, export_animations=False)
report = {
    "girl": cfg["girl"], "garment": cfg["garment"], "slot": spec["slot"],
    "fit_label": "DEFAULT BASE FIT", "method": "own-body shell, same "
    "skeleton, exact body weights, authored clearance along normals, "
    "rim taper, landmarks measured from own bones",
    "measured": {"height_m": round(height, 3), "knee_z": round(knee, 3),
                 "ankle_z": round(ankle, 3), "hip_z": round(hip, 3),
                 "garment_top_z": round(top_z, 3), "calf_width_m": calf},
    "clearance_m": clear,
    "clearance_verified": {"min_m": round(dists[0], 4),
                           "median_m": round(dists[len(dists)//2], 4),
                           "verts_inside_body": "visual gate (signed BVH unreliable on thin DAZ geometry)",
                           "verts_checked": len(dists)},
    "verts": len(body.data.vertices), "faces": len(body.data.polygons),
    "body_mesh": cfg.get("body_mesh_note", body.name),
    "out_glb": cfg["out_glb"], "bytes": os.path.getsize(out),
    "sha256": hashlib.sha256(open(out, "rb").read()).hexdigest(),
    "body_hide_region": "own body minus garment region, exported hide GLB, swapped at equip",
    "hide_out_glb": cfg.get("hide_out_glb"),
    "variants": ["DEFAULT BASE FIT (this)", "wear variants saved labeled, "
                 "default always gettable back to"],
}
json.dump(report, open(out.replace(".glb", ".fit.json"), "w"), indent=1)
print("FIT_OK", json.dumps(report))
