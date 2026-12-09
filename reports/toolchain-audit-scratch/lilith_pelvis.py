import bpy, sys, json
from mathutils import Vector

argv = sys.argv[sys.argv.index("--") + 1:]
out_path = argv[0]

KEYWORDS = ("gen", "vagin", "vulv", "labi", "clit", "anus", "anal", "puss", "cervix", "uter", "dick", "penis", "futa", "nipp", "areola")

report = {"keyword_hits": [], "objects_total": len(bpy.data.objects)}

# 1. Scan EVERY object in the file (incl. hidden collections) for genital evidence
for ob in bpy.data.objects:
    hits = []
    if ob.type == 'MESH':
        me = ob.data
        for m in me.materials:
            if m and any(k in m.name.lower() for k in KEYWORDS):
                hits.append("material:" + m.name)
        if me.shape_keys:
            for kb in me.shape_keys.key_blocks:
                if any(k in kb.name.lower() for k in KEYWORDS):
                    hits.append("shapekey:" + kb.name)
        for vg in ob.vertex_groups:
            if any(k in vg.name.lower() for k in KEYWORDS):
                hits.append("vgroup:" + vg.name)
    if any(k in ob.name.lower() for k in KEYWORDS):
        hits.append("objectname")
    if hits:
        report["keyword_hits"].append({"object": ob.name, "type": ob.type, "hits": hits,
                                       "collections": [c.name for c in ob.users_collection],
                                       "hide_render": ob.hide_render})

# 2. Full shape-key + material listing for both body meshes
for target in ("Lilith_Body_Fem", "Lilith_Body_Futa"):
    ob = bpy.data.objects.get(target)
    if not ob:
        report[target] = "NOT FOUND"
        continue
    me = ob.data
    report[target] = {
        "verts": len(me.vertices), "polys": len(me.polygons),
        "materials": [m.name if m else None for m in me.materials],
        "shape_keys": [kb.name for kb in me.shape_keys.key_blocks] if me.shape_keys else [],
        "vertex_groups_count": len(ob.vertex_groups),
    }

# 3. Pelvis geometry analysis on Lilith_Body_Fem (raw mesh, world space)
ob = bpy.data.objects.get("Lilith_Body_Fem")
if ob and ob.type == 'MESH':
    me = ob.data
    mw = ob.matrix_world
    verts = [mw @ v.co for v in me.vertices]
    zs = [v.z for v in verts]; xs = [v.x for v in verts]; ys = [v.y for v in verts]
    zmin, zmax = min(zs), max(zs)
    height = zmax - zmin
    # pelvis band: 42%-56% of height from ground (hips/crotch zone for a standing figure)
    band_lo, band_hi = zmin + 0.40 * height, zmin + 0.58 * height
    band = [v for v in verts if band_lo <= v.z <= band_hi]
    # crotch core: lowest part of band, near centerline
    core = [v for v in band if v.z <= zmin + 0.50 * height and abs(v.x) < 0.06 * height]
    # centerline vertex count in the core (x ~ 0 within 1cm-ish scaled: use 0.008*height)
    centerline = [v for v in core if abs(v.x) < 0.008 * height]
    # y-extent (front-back) of core: genital geometry protrudes/creases at front-center
    report["pelvis_analysis"] = {
        "body_height_units": round(height, 3),
        "total_verts": len(verts),
        "band_verts_40_58pct": len(band),
        "core_verts_below50pct_center": len(core),
        "centerline_verts_in_core": len(centerline),
        "core_y_range": [round(min(v.y for v in core), 3), round(max(v.y for v in core), 3)] if core else None,
        "core_z_range": [round(min(v.z for v in core), 3), round(max(v.z for v in core), 3)] if core else None,
    }
    # per-material vertex usage in the core zone: which materials own pelvis verts
    mat_use = {}
    for poly in me.polygons:
        c = mw @ poly.center
        if band_lo <= c.z <= band_hi and abs(c.x) < 0.06 * height:
            mname = me.materials[poly.material_index].name if me.materials and me.materials[poly.material_index] else "NONE"
            mat_use[mname] = mat_use.get(mname, 0) + 1
    report["pelvis_analysis"]["core_polys_by_material"] = mat_use

with open(out_path, "w") as f:
    json.dump(report, f, indent=1)
print("PELVIS DONE", out_path)
