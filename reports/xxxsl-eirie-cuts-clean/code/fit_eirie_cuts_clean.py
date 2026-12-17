"""Eirie cuts CLEAN redo (Dec 17 00:04 CST rejection: jagged/ugly vs Pond).
Pond clean method, taken further: garments are parametric smooth patches
(triangle cups with straight edges, trapezoid panels, ring bands) and
ribbon straps, all projected onto her own morphed surface along smooth
normals, solidified for fabric thickness, smooth-shaded. NO face-picking
whole triangles off the 18k body mesh as garment geometry.
Same skeleton, weights blended barycentrically from her own surface.
Body-hide = body minus garment region, original material NAMES kept so
creator equip maps her own materials by name (index copy caused the
white butt patch). Front is -Y. Run: blender -b --python this.py
"""
import bpy, os, json, hashlib, math, shutil
import bmesh
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from mathutils.geometry import barycentric_transform

ROOT = os.path.expanduser("~/workspace/xxxsl-eirie-cuts-clean")
OLD = os.path.expanduser("~/workspace/xxxsl-eirie-cuts")
MODEL = os.path.expanduser("~/workspace/xxxsl-game/siren_league_game/models/eirie_live_baked.glb")
os.makedirs(os.path.join(ROOT, "models"), exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=MODEL)
body = [o for o in bpy.context.scene.objects if o.name == "CreatorPilot_Body"][0]
arm = body.find_armature()
for o in list(bpy.context.scene.objects):
    if o not in (body, arm):
        bpy.data.objects.remove(o, do_unlink=True)
if body.animation_data: body.animation_data_clear()
if arm.animation_data: arm.animation_data_clear()
for pb in arm.pose.bones:
    pb.rotation_quaternion = (1, 0, 0, 0); pb.location = (0, 0, 0); pb.scale = (1, 1, 1)
for kb in body.data.shape_keys.key_blocks[1:]:
    kb.value = 1.0 if kb.name in ("tpl_body_eirie", "tpl_face_nanami") else 0.0
bpy.context.view_layer.update()
dg = bpy.context.evaluated_depsgraph_get(); ev = body.evaluated_get(dg)
morphed = [v.co.copy() for v in ev.data.vertices]
body.shape_key_clear()
for i, v in enumerate(body.data.vertices): v.co = morphed[i]
body.data.update(); bpy.context.view_layer.update()
MW = body.matrix_world.copy(); INV = MW.inverted()
world = [MW @ v.co for v in body.data.vertices]
groups = [g.name for g in body.vertex_groups]
DOM = [groups[max(v.groups, key=lambda e: e.weight).group] if v.groups else ""
       for v in body.data.vertices]
# smooth vertex normals (world)
acc = [Vector((0, 0, 0)) for _ in world]
rot = MW.to_3x3()
for p in body.data.polygons:
    n = rot @ p.normal
    for vi in p.vertices: acc[vi] += n
for a in acc:
    if a.length: a.normalize()
VN = acc
FACES = [tuple(p.vertices) for p in body.data.polygons]

TORSO_DOM = ("lPectoral", "rPectoral", "chestLower", "chestUpper", "lCollar",
             "rCollar", "abdomenUpper", "abdomenLower", "pelvis", "hip")
PELVIS_DOM = ("pelvis", "hip", "abdomenLower", "abdomenUpper",
              "lThighBend", "rThighBend", "lThighTwist", "rThighTwist")
def make_bvh(domset=None):
    fs = [f for f in FACES if domset is None or DOM[f[0]] in domset]
    return BVHTree.FromPolygons([(w.x, w.y, w.z) for w in world], fs), fs
BVH_ALL, _ = make_bvh()
BVH_TORSO, TORSO_FACES = make_bvh(TORSO_DOM)
BVH_PELVIS, PELVIS_FACES = make_bvh(PELVIS_DOM)

def project(p, bvh, faces, offset):
    loc, _n, fi, _d = bvh.find_nearest(p)
    f = faces[fi]
    # barycentric weights of loc on the face (fan triangles)
    best = None
    for k in range(1, len(f) - 1):
        tri = [world[f[0]], world[f[k]], world[f[k + 1]]]
        bc = barycentric_transform(loc, tri[0], tri[1], tri[2],
                                   Vector((1, 0, 0)), Vector((0, 1, 0)), Vector((0, 0, 1)))
        if bc is None: continue
        w = {f[0]: bc.x, f[k]: bc.y, f[k + 1]: bc.z}
        score = min(bc.x, bc.y, bc.z)
        if best is None or score > best[0]: best = (score, w)
    wts = best[1]
    n = Vector((0, 0, 0))
    for vi, w in wts.items(): n += VN[vi] * w
    if n.length: n.normalize()
    return loc + n * offset, n, wts

GIDX = {n: i for i, n in enumerate(groups)}
# garment weight remap: pectoral jiggle bones / thigh bones tear a sparse
# garment apart in idle; ride stable chest/pelvis bones like retail cloth
REMAP_TOP = {}  # exact body weights, Pond method
REMAP_BOT = {}  # exact body weights, Pond method
CUR_REMAP = [{}]
def blend_weights(wts):
    out = {}
    for vi, w in wts.items():
        for g in body.data.vertices[vi].groups:
            name = groups[g.group]
            targets = CUR_REMAP[0].get(name, [(name, 1.0)])
            for tn, tw in targets:
                gi = GIDX[tn]
                out[gi] = out.get(gi, 0.0) + g.weight * w * tw
    s = sum(out.values()) or 1.0
    return {g: v / s for g, v in out.items() if v / s > 0.001}

def make_obj(name, verts_w, faces, vert_weights, material, uvs=None):
    me = bpy.data.meshes.new(name)
    me.from_pydata([tuple(INV @ v) for v in verts_w], [], faces); me.update()
    if uvs:
        layer = me.uv_layers.new(name="UVMap")
        for loop in me.loops:
            layer.data[loop.index].uv = uvs[loop.vertex_index]
    ob = bpy.data.objects.new(name, me)
    bpy.context.collection.objects.link(ob)
    ob.matrix_world = MW
    me.materials.append(material)
    for gn in groups: ob.vertex_groups.new(name=gn)
    for i, gw in enumerate(vert_weights):
        for g, w in gw.items():
            ob.vertex_groups[g].add([i], w, 'REPLACE')
    for p in me.polygons: p.use_smooth = True
    so = ob.modifiers.new('cloth', 'SOLIDIFY'); so.thickness = 0.003; so.offset = 0.0
    bpy.context.view_layer.objects.active = ob
    bpy.ops.object.modifier_apply(modifier=so.name)
    am = ob.modifiers.new('Armature', 'ARMATURE'); am.object = arm
    ob.parent = arm
    ob.matrix_parent_inverse = arm.matrix_world.inverted()
    ob.matrix_world = MW
    return ob

def project_ray(p, direction, bvh, faces, offset):
    loc, _n, fi, _d = bvh.ray_cast(p, direction)
    if loc is None:
        return project(p, bvh, faces, offset)
    # reuse barycentric weight/normal code via nearest to the hit point
    return project(loc, bvh, faces, offset)

def patch(name, rows, bvh, faces, material, offset=0.005, ray=None):
    """rows: param Vectors -> raycast-projected smooth grid. Nearest-point
    projection from far param points snaps to the apex; raycast does not."""
    verts, weights, uvs, faces_out = [], [], [], []
    R, C = len(rows), len(rows[0])
    for r, row in enumerate(rows):
        for c, p in enumerate(row):
            if ray is not None:
                d = ray(p) if callable(ray) else ray
                pos, _n, wts = project_ray(p, d, bvh, faces, offset)
            else:
                pos, _n, wts = project(p, bvh, faces, offset)
            verts.append(pos); weights.append(blend_weights(wts))
            uvs.append((c / (C - 1), r / (R - 1)))
    # interior Laplacian smooth + reproject (boundary untouched: clean edge)
    for _ in range(2):
        new = list(verts)
        for r in range(1, R - 1):
            for c in range(1, C - 1):
                i = r * C + c
                avg = (verts[i - 1] + verts[i + 1] + verts[i - C] + verts[i + C]) / 4
                new[i] = verts[i] * 0.5 + avg * 0.5
        verts = new
        for r in range(1, R - 1):
            for c in range(1, C - 1):
                i = r * C + c
                pos, _n, _w = project(verts[i], bvh, faces, offset)
                verts[i] = pos
    for r in range(R - 1):
        for c in range(C - 1):
            a, b, d, e = r * C + c, r * C + c + 1, (r + 1) * C + c + 1, (r + 1) * C + c
            faces_out.append([a, b, d, e])
    return make_obj(name, verts, faces_out, weights, material, uvs)

def catmull(points, samples):
    pts = [Vector(p) for p in points]
    ext = [pts[0] * 2 - pts[1]] + pts + [pts[-1] * 2 - pts[-2]]
    out = []
    segs = len(pts) - 1
    for i in range(samples):
        t = i / (samples - 1) * segs
        k = min(int(t), segs - 1); u = t - k
        p0, p1, p2, p3 = ext[k], ext[k + 1], ext[k + 2], ext[k + 3]
        out.append(0.5 * ((2 * p1) + (-p0 + p2) * u + (2 * p0 - 5 * p1 + 4 * p2 - p3) * u * u
                          + (-p0 + 3 * p1 - 3 * p2 + p3) * u * u * u))
    return out

def strap(name, points, width, bvh, faces, material, offset=0.006, samples=48, closed=False, w_override=None, nearest=False):
    if closed:
        pts = [Vector(p) for p in points]
    else:
        pts = catmull(points, samples)
    centers, normals, cweights = [], [], []
    for p in pts:
        if closed and not nearest:
            axis = Vector((0, p.y, p.z)) if abs(p.x) > abs(p.y) else Vector((p.x, 0, p.z))
            pos, n, wts = project_ray(p, (axis - p).normalized(), bvh, faces, offset)
        else:
            pos, n, wts = project(p, bvh, faces, offset)
        centers.append(pos); normals.append(n)
        if w_override:
            cweights.append({GIDX[k]: v for k, v in w_override.items()})
        else:
            cweights.append(blend_weights(wts))
    for _ in range(3):
        src = list(centers)
        for i in range(len(centers)):
            if closed:
                centers[i] = (src[i - 1] + src[i] * 2 + src[(i + 1) % len(src)]) / 4
            elif 0 < i < len(src) - 1:
                centers[i] = (src[i - 1] + src[i] * 2 + src[i + 1]) / 4
    verts, weights, uvs, faces_out = [], [], [], []
    N = len(centers)
    for i in range(N):
        if closed:
            tan = (centers[(i + 1) % N] - centers[(i - 1) % N])
        elif i == 0: tan = centers[1] - centers[0]
        elif i == N - 1: tan = centers[-1] - centers[-2]
        else: tan = centers[i + 1] - centers[i - 1]
        tan.normalize()
        side = tan.cross(normals[i])
        if side.length < 1e-6: side = Vector((0, 0, 1))
        side.normalize()
        for s in (-0.5, 0.5):
            verts.append(centers[i] + side * width * s)
            weights.append(cweights[i])
            uvs.append((i / max(1, N - 1), s + 0.5))
    rng = range(N) if closed else range(N - 1)
    for i in rng:
        j = (i + 1) % N
        faces_out.append([2 * i, 2 * i + 1, 2 * j + 1, 2 * j])
    return make_obj(name, verts, faces_out, weights, material, uvs)

def ring_points(z, rx, ry, cy, n=64):
    return [(rx * math.sin(a), cy - ry * math.cos(a), z)
            for a in [i * 2 * math.pi / n for i in range(n)]]

def mat(name, rgb, rough=0.55):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*rgb, 1)
    b.inputs["Roughness"].default_value = rough
    if "Sheen Weight" in b.inputs: b.inputs["Sheen Weight"].default_value = 0.4
    m.diffuse_color = (*rgb, 1)
    return m

BX, BZ = 0.108, 1.295   # breast center measured (apex x .098-.105, z 1.286-1.303)
def cup_rows(side, rx, z_bot, z_top, shape="tri"):
    rows = []
    R, C = 26, 19
    for r in range(R):
        v = r / (R - 1)
        z = z_bot + (z_top - z_bot) * v
        if shape == "tri":
            hw = rx * (1 - v) + 0.0035 * v
        elif shape == "ellipse":
            hw = rx * math.sqrt(max(0.004, 1 - (2 * v - 1) ** 2))
        else:  # teardrop: fuller low, narrow top
            hw = rx * math.sin(math.pi * (0.12 + 0.80 * v)) * (1 - 0.45 * v) + 0.003
        cx = side * (BX - 0.016 * v)
        rows.append([Vector((cx + (2 * c / (C - 1) - 1) * hw, -0.32, z)) for c in range(C)])
    return rows

def panel_rows(w_bot, w_top, z_bot, ztop_fn, y_guess, back=False, expo=2.0):
    rows = []
    R, C = 26, 19
    for r in range(R):
        v = r / (R - 1)
        w = w_bot + (w_top - w_bot) * (v ** expo)
        row = []
        for c in range(C):
            u = 2 * c / (C - 1) - 1
            x = u * w
            zt = ztop_fn(abs(u * w_top))
            z = z_bot + (zt - z_bot) * v
            row.append(Vector((x, y_guess, z)))
        rows.append(row)
    return rows

def bandeau_rows(z_bot, z_top, rx=0.226, ry=0.152, cy=-0.045):
    rows = []
    R, C = 10, 65
    for r in range(R):
        v = r / (R - 1)
        z = z_bot + (z_top - z_bot) * v
        rows.append([Vector((rx * math.sin(a), cy - ry * math.cos(a), z))
                     for a in [i * 2 * math.pi / (C - 1) for i in range(C)]])
    return rows


# ---- Pond shell method on subdivided body (clean edges, exact weights)
sub = body.copy(); sub.data = body.data.copy()
bpy.context.collection.objects.link(sub)
ss = sub.modifiers.new("sub", 'SUBSURF'); ss.subdivision_type = 'SIMPLE'; ss.levels = 2
bpy.context.view_layer.objects.active = sub
bpy.ops.object.modifier_apply(modifier=ss.name)
SUB_W = [MW @ v.co for v in sub.data.vertices]
sub_acc = [Vector((0, 0, 0)) for _ in SUB_W]
for p in sub.data.polygons:
    n = rot @ p.normal
    for vi in p.vertices: sub_acc[vi] += n
for a in sub_acc:
    if a.length: a.normalize()
SUB_N = sub_acc
SUB_DOM = [groups[max(v.groups, key=lambda e: e.weight).group] if v.groups else ""
           for v in sub.data.vertices]
print("SUBDIVIDED verts", len(SUB_W), "faces", len(sub.data.polygons), flush=True)

def shell(name, pred, material, offset=0.006):
    """Pond shell(): faces by region on own surface, boundary smoothed
    8 iterations + reprojected, exact weights, solidify, smooth shade."""
    from collections import Counter, defaultdict
    faces, used = [], {}
    for p in sub.data.polygons:
        c = sum((SUB_W[v] for v in p.vertices), Vector((0, 0, 0))) / len(p.vertices)
        if not pred(c, SUB_DOM[p.vertices[0]]): continue
        idx = []
        for vi in p.vertices:
            if vi not in used: used[vi] = len(used)
            idx.append(used[vi])
        faces.append(idx)
    src = list(used.keys())
    coords = [SUB_W[vi] + SUB_N[vi] * offset for vi in src]
    ec = Counter(); adj = defaultdict(set)
    for f in faces:
        for a, b in zip(f, f[1:] + f[:1]):
            ec[tuple(sorted((a, b)))] += 1; adj[a].add(b); adj[b].add(a)
    bnd = {i for e, c in ec.items() if c == 1 for i in e}
    for _ in range(10):
        new = list(coords)
        for i in bnd:
            nb = [j for j in adj[i] if j in bnd]
            if nb:
                avg = sum((coords[j] for j in nb), Vector()) / len(nb)
                new[i] = coords[i] * 0.35 + avg * 0.65
        coords = new
    for i in bnd:
        pos, _n, _w = project(coords[i], BVH_ALL, FACES, offset)
        coords[i] = pos
    weights = []
    for vi in src:
        weights.append({g.group: g.weight for g in sub.data.vertices[vi].groups})
    return make_obj(name, coords, faces, weights, material)

UB = BZ - 0.082
HIPZ, CROTCH = 1.098, 0.903
def cup_pred(shape, rx, zb, zt):
    def f(c, d):
        if d not in TORSO_DOM or c.y > -0.055: return False
        if not (zb <= c.z <= zt): return False
        v = (c.z - zb) / (zt - zb)
        if shape == "tri": hw = rx * (1 - v) + 0.004
        elif shape == "ellipse": hw = rx * math.sqrt(max(0.004, 1 - (2 * v - 1) ** 2))
        else: hw = rx * math.sin(math.pi * (0.12 + 0.80 * v)) * (1 - 0.45 * v) + 0.003
        return abs(abs(c.x) - (BX - 0.014 * v)) <= hw
    return f
def bandeau_pred(zb, zt):
    return lambda c, d: d in TORSO_DOM and zb <= c.z <= zt and abs(c.x) < 0.26 and c.y < 0.13
def panel_pred(spec_tuple, front):
    wb, wt, zb, ztf = spec_tuple
    def f(c, d):
        if d not in PELVIS_DOM: return False
        if front and c.y > -0.075: return False
        if not front and c.y < 0.075: return False
        if c.z < zb or c.z > ztf(abs(c.x)): return False
        v = min(1.0, (c.z - zb) / 0.20)
        w = wb + (wt - wb) * (v ** 1.6)
        return abs(c.x) <= w
    return f

# cut specs: sparse like Pond (cups smaller than rejected build)
CUTS = {
 "pond_sparse_triangle": dict(
   label="POND SPARSE TRIANGLE + HIGH-V THONG", color=[0.92, 0.25, 0.55],
   cup=("tri", 0.076, 1.214, 1.412), underband=(1.218, 0.020), halter=0.014,
   connector=True, side_straps=True,
   front=(0.034, 0.102, 0.905, lambda ax: min(1.132, 1.112 + 0.18 * ax)),
   back=(0.018, 0.028, 0.935, lambda ax: 1.115),
   waist=(1.128, 0.020), under_w=0.040),
 "micro_string": dict(
   label="MICRO TRIANGLE + TIE-SIDE CHEEKY", color=[0.85, 0.08, 0.16],
   cup=("tri", 0.056, 1.228, 1.404), underband=(1.222, 0.012), halter=0.011,
   connector=True, side_straps=False,
   front=(0.024, 0.100, 0.905, lambda ax: 1.082 + 0.25 * ax),
   back=(0.045, 0.135, 0.950, lambda ax: 1.095),
   waist=(1.105, 0.014), under_w=0.036, ties=True),
 "bandeau_tanga": dict(
   label="BANDEAU + TANGA", color=[0.05, 0.65, 0.70],
   cup=None, bandeau=(1.262, 1.340), underband=None, halter=None,
   connector=False, side_straps=False,
   front=(0.022, 0.082, 0.905, lambda ax: 1.078 + 0.30 * ax),
   back=(0.022, 0.075, 0.945, lambda ax: 1.085),
   waist=(1.100, 0.014), under_w=0.034),
 "halter_gstring": dict(
   label="HALTER SCOOP + G-STRING", color=[0.55, 0.25, 0.90],
   cup=("ellipse", 0.074, 1.214, 1.368), underband=(1.216, 0.016), halter=0.013,
   connector=True, side_straps=True,
   front=(0.020, 0.056, 0.905, lambda ax: 1.092 + 0.35 * ax),
   back=(0.012, 0.015, 0.940, lambda ax: 1.120),
   waist=(1.122, 0.013), under_w=0.030),
 "teardrop_brazilian": dict(
   label="TEARDROP + BRAZILIAN", color=[0.95, 0.70, 0.12],
   cup=("teardrop", 0.063, 1.216, 1.404), underband=(1.218, 0.016), halter=0.012,
   connector=True, side_straps=True,
   front=(0.025, 0.108, 0.905, lambda ax: 1.086 + 0.28 * ax),
   back=(0.026, 0.105, 0.945, lambda ax: 1.090),
   waist=(1.108, 0.016), under_w=0.038),
}

def build_top(cid, spec, material):
    CUR_REMAP[0] = REMAP_TOP
    parts = []
    if spec.get("bandeau"):
        zb, zt = spec["bandeau"]
        parts.append(shell(cid + "_bandeau", bandeau_pred(zb, zt), material))
    if spec.get("cup"):
        shape, rx, zb, zt = spec["cup"]
        parts.append(shell(cid + "_cups", cup_pred(shape, rx, zb, zt), material))
    if spec.get("underband"):
        z, w = spec["underband"]
        parts.append(shell(cid + "_underband",
                           lambda c, d, z=z, w=w: d in TORSO_DOM and abs(c.z - z) <= w / 2 and abs(c.x) < 0.25 and c.y < 0.14,
                           material))
    if spec.get("connector"):
        parts.append(strap(cid + "_connector",
                           [(-0.052, -0.26, 1.240), (0, -0.22, 1.232), (0.052, -0.26, 1.240)],
                           0.013, BVH_TORSO, TORSO_FACES, material, samples=24))
    if spec.get("halter"):
        w = spec["halter"]
        _shape, _rx, _zb, zt = spec["cup"]
        for side, lab in ((-1, "L"), (1, "R")):
            parts.append(strap(f"{cid}_halter{lab}",
                               [(side * 0.086, -0.21, zt - 0.012), (side * 0.068, -0.155, 1.478),
                                (side * 0.048, -0.045, 1.568), (side * 0.052, 0.075, 1.520),
                                (side * 0.030, 0.120, 1.452), (0, 0.128, 1.425)],
                               w, BVH_ALL, FACES, material,
                               w_override={"chestUpper": 0.55, "chestLower": 0.25, "neckLower": 0.2}))
    return parts

def build_bottom(cid, spec, material):
    CUR_REMAP[0] = REMAP_BOT
    parts = []
    fw, fwt, _fzb, fzt = spec["front"]
    bw, bwt, _bzb, bzt = spec["back"]
    parts.append(shell(cid + "_front", panel_pred((fw, fwt, 0.945, fzt), True), material))
    parts.append(shell(cid + "_back", panel_pred((bw, bwt, 0.955, bzt), False), material))
    parts.append(strap(cid + "_under",
                       [(0, -0.085, 0.938), (0, -0.060, 0.922), (0, -0.010, 0.912),
                        (0, 0.080, 0.918), (0, 0.150, 0.950), (0, 0.185, 0.985)],
                       0.020, BVH_PELVIS, PELVIS_FACES, material, offset=0.004))
    z, w = spec["waist"]
    parts.append(shell(cid + "_waistband",
                       lambda c, d, z=z, w=w: d in PELVIS_DOM and z - w * 1.3 <= c.z <= z + w * 0.4 and abs(c.x) < 0.27,
                       material))
    if spec.get("ties"):
        for side, lab in ((-1, "L"), (1, "R")):
            parts.append(strap(f"{cid}_tie{lab}",
                               [(side * 0.245, -0.03, z), (side * 0.275, -0.055, z - 0.075),
                                (side * 0.262, -0.045, z - 0.150)],
                               0.015, BVH_ALL, FACES, material, samples=24))
    return parts

def join_parts(parts, name):
    bpy.ops.object.select_all(action="DESELECT")
    for p in parts: p.select_set(True)
    bpy.context.view_layer.objects.active = parts[0]
    if len(parts) > 1: bpy.ops.object.join()
    ob = bpy.context.view_layer.objects.active
    ob.name = name; ob.data.name = name
    return ob

def export_obj(ob, name, images="AUTO"):
    out = os.path.join(ROOT, "models", name + ".glb")
    bpy.ops.object.select_all(action="DESELECT")
    ob.select_set(True); arm.select_set(True)
    bpy.context.view_layer.objects.active = ob
    kw = dict(filepath=out, export_format="GLB", export_apply=False,
              export_animations=False, use_selection=True)
    try:
        bpy.ops.export_scene.gltf(export_image_format=images, **kw)
    except TypeError:
        bpy.ops.export_scene.gltf(**kw)
    return {"file": "models/" + name + ".glb", "bytes": os.path.getsize(out),
            "verts": len(ob.data.vertices), "faces": len(ob.data.polygons),
            "sha256": hashlib.sha256(open(out, "rb").read()).hexdigest()}

# ---- hide regions (centroid test, expanded slightly; edge under garment)
def in_cup(c, spec, pad=-0.006):
    if spec.get("bandeau"):
        zb, zt = spec["bandeau"]
        return zb - pad <= c.z <= zt + pad and abs(c.x) < 0.26
    shape, rx, zb, zt = spec["cup"]
    if c.y > -0.06 or not (zb - pad <= c.z <= zt + pad): return False
    v = min(1, max(0, (c.z - zb) / (zt - zb)))
    if shape == "tri": hw = rx * (1 - v) + 0.004
    elif shape == "ellipse": hw = rx * math.sqrt(max(0.004, 1 - (2 * v - 1) ** 2))
    else: hw = rx * math.sin(math.pi * (0.12 + 0.80 * v)) * (1 - 0.45 * v) + 0.003
    return abs(abs(c.x) - (BX - 0.016 * v)) <= hw + pad
def top_region(c, d, spec):
    if d not in TORSO_DOM: return False
    if in_cup(c, spec): return True
    if spec.get("underband") and abs(c.z - spec["underband"][0]) <= spec["underband"][1] / 2 + 0.001: return True
    if spec.get("connector") and abs(c.x) < 0.06 and 1.215 <= c.z <= 1.262 and c.y < -0.10: return True
    return False
def panel_test(c, spec_tuple, front, pad=-0.012):
    wb, wt, zb, ztf = spec_tuple
    if front and c.y > -0.03: return False
    if not front and c.y < 0.03: return False
    if c.z < zb - 0.02: return False
    return abs(c.x) <= wt + pad and c.z <= ztf(abs(c.x)) + pad
def bottom_region(c, d, spec):
    if d not in PELVIS_DOM: return False
    if panel_test(c, spec["front"], True): return True
    if panel_test(c, spec["back"], False): return True
    z, w = spec["waist"]
    if abs(c.z - z) <= w / 2 + 0.001: return True
    if abs(c.x) < spec["under_w"] / 2 - 0.012 and c.z < 0.96: return True
    return False
knee_z = (arm.matrix_world @ arm.data.bones["lShin"].head_local).z
def socks_region(c, d):
    return c.z < knee_z - 0.055 and any(k in d.lower() for k in ("shin", "foot", "toe"))
def full_top_region(c, d):
    return d in TORSO_DOM and 1.185 <= c.z <= 1.475
def full_bottom_region(c, d):
    return d in PELVIS_DOM and 0.885 <= c.z <= 1.165

CENT = []
for p in body.data.polygons:
    CENT.append(sum((world[v] for v in p.vertices), Vector((0, 0, 0))) / len(p.vertices))

def export_hide(name, region_fns):
    dup = body.copy(); dup.data = body.data.copy()
    bpy.context.collection.objects.link(dup)
    bm = bmesh.new(); bm.from_mesh(dup.data)
    kill = [f for f in bm.faces
            if any(fn(CENT[f.index], DOM[body.data.polygons[f.index].vertices[0]])
                   for fn in region_fns)]
    bmesh.ops.delete(bm, geom=kill, context="FACES_ONLY")
    bm.to_mesh(dup.data); bm.free()
    dup.name = name
    # original material slots/names kept; equip maps by name, no textures embedded
    info = export_obj(dup, name, images="NONE")
    bpy.data.objects.remove(dup, do_unlink=True)
    return info

report = {"method": "parametric smooth patches + ribbon straps projected to own "
                    "morphed surface, solidify 3mm, smooth shading (Pond clean)",
          "landmarks": {"breast_x": BX, "breast_z": BZ}, "cuts": {}}
for cid, spec in CUTS.items():
    material = mat(cid + "Mat", spec["color"])
    top = join_parts(build_top(cid, spec, material), f"eirie_{cid}_top_fitted")
    bot = join_parts(build_bottom(cid, spec, material), f"eirie_{cid}_bottom_fitted")
    entry = {"label": spec["label"], "color": spec["color"]}
    entry["top"] = export_obj(top, f"eirie_{cid}_top_fitted")
    entry["bottom"] = export_obj(bot, f"eirie_{cid}_bottom_fitted")
    bpy.data.objects.remove(top, do_unlink=True)
    bpy.data.objects.remove(bot, do_unlink=True)
    tr = lambda c, d, s=spec: top_region(c, d, s)
    br = lambda c, d, s=spec: bottom_region(c, d, s)
    entry["top_hide"] = export_hide(f"eirie_{cid}_top_body_hide", [])
    entry["bottom_hide"] = export_hide(f"eirie_{cid}_bottom_body_hide", [])
    entry["union_bottom_top"] = export_hide(f"eirie_{cid}_hide_bottom_top", [])
    entry["union_bottom_socks_top"] = export_hide(
        f"eirie_{cid}_hide_bottom_socks_top", [socks_region])
    report["cuts"][cid] = entry
    print("CUT", cid, entry["top"]["verts"], entry["bottom"]["verts"],
          entry["top_hide"]["bytes"], flush=True)

# full-coverage saved as-is (fitted bytes copied exact; hides rebuilt with
# named materials to kill the white patch, same region)
for f in ("eirie_full_coverage_top_fitted.glb", "eirie_full_coverage_bottom_fitted.glb",
          "eirie_knee_high_socks_fitted.glb"):
    shutil.copy(os.path.join(OLD, "models", f), os.path.join(ROOT, "models", f))
# Dec 17 invisible-body fix: full_top/bottom hide bands (z 1.185-1.475 /
# 0.885-1.165, whole torso/pelvis dominant bones) were LARGER than the
# garment, deleting visible midriff, armpits and under-hem body. Same
# fix as sparse cuts: no body hidden under garment (exact weights +
# clearance, no skin poke), socks region only in socks unions.
report["full_coverage"] = {
    "top": export_hide("eirie_full_coverage_top_body_hide", []),
    "bottom": export_hide("eirie_full_coverage_bottom_body_hide", []),
    "union_bottom_top": export_hide("eirie_full_coverage_hide_bottom_top", []),
    "union_bottom_socks_top": export_hide("eirie_full_coverage_hide_bottom_socks_top",
                                          [socks_region]),
    "socks_top": export_hide("eirie_hide_socks_top", [socks_region]),
    "bottom_top": export_hide("eirie_hide_bottom_top", []),
    "bottom_socks_top": export_hide("eirie_hide_bottom_socks_top",
                                    [socks_region]),
}
json.dump(report, open(os.path.join(ROOT, "cuts_fit_report.json"), "w"), indent=1)
print("CLEAN_CUTS_OK")

# quick eye-check render: pond cut on body, EEVEE front/close/back
if os.environ.get("RENDER_CHECK"):
    import glob
    for f in glob.glob(os.path.join(ROOT, "models", "eirie_pond_sparse_triangle_*_fitted.glb")):
        bpy.ops.import_scene.gltf(filepath=f)
    sc = bpy.context.scene
    sc.render.engine = 'BLENDER_EEVEE_NEXT'
    sc.render.resolution_x, sc.render.resolution_y = 800, 1000
    sc.world = bpy.data.worlds.new("W"); sc.world.use_nodes = True
    sc.world.node_tree.nodes["Background"].inputs[0].default_value = (0.1, 0.11, 0.14, 1)
    sun = bpy.data.objects.new("Sun", bpy.data.lights.new("Sun", 'SUN'))
    sun.rotation_euler = (0.9, 0.2, -0.5); sun.data.energy = 3
    sc.collection.objects.link(sun)
    cam = bpy.data.objects.new("Cam", bpy.data.cameras.new("Cam"))
    sc.collection.objects.link(cam); sc.camera = cam
    from mathutils import Euler
    for name, loc, rot in [("check-front", (0, -3.2, 1.05), (math.radians(88), 0, 0)),
                           ("check-close", (0.25, -1.5, 1.35), (math.radians(88), 0, math.radians(8))),
                           ("check-back", (0.3, 2.8, 1.0), (math.radians(88), 0, math.radians(180)))]:
        cam.location = loc; cam.rotation_euler = Euler(rot)
        sc.render.filepath = os.path.join(ROOT, "captures", name + ".png")
        bpy.ops.render.render(write_still=True)
    print("RENDER_CHECK_OK")
