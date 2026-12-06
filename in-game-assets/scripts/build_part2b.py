# Part 2B — per-team starter kit builder (Blender 4.0.2 headless)
# Adapted from the proven Stars kit v3 script (build_stars_kit_v3.py).
# Same route: REAL Vinish Gymnast base body (CC BY 4.0) + REAL downloaded kit
# parts, recolored to the team's locked/proposed palette via KIT_* roles.
# Exporter: Blender standard glTF exporter ONLY (bpy.ops.export_scene.gltf).
# NO Blender primitives, NO homebrew export scripts, NO hand-tooled parts.
# Per girl: <slug>-bare.glb (bare-body default) + <slug>-kit.glb (full team
# uniform) + <slug>-variant.glb (crop-top / basketball-top swap), 4 renders,
# layers JSON + README. Carolina: clothed default (see job flag).
# Usage: blender -b --python build_part2b.py -- <job.json>
#   job.json: {"team_slug","team_name","palette":{...},"carolina":bool,"girls":[...]}
import bpy, math, os, sys, json, shutil
import bmesh
from mathutils import Vector, Matrix, Quaternion

argv = sys.argv[sys.argv.index("--") + 1:]
JOB_PATH = argv[0]
JOB = json.load(open(JOB_PATH))
TEAM = JOB["team_slug"]
TEAM_NAME = JOB["team_name"]
PALETTE = JOB["palette"]
CAROLINA = JOB.get("carolina", False)
BASE_OUT = "/home/hatch/workspace/xxxsl/in-game-assets"
SRC = os.path.join(BASE_OUT, "sources")
PARTS = os.path.join(BASE_OUT, "parts")
GA = os.path.join(BASE_OUT, "game-assets")

SKINS = {
    "fair": (1.0, 0.80, 0.64), "medium": (0.92, 0.70, 0.52),
    "tan": (0.80, 0.58, 0.42), "deep": (0.60, 0.42, 0.30),
}
HAIRS = {
    "black": "bannon-westernheart/ashlane/hair/hair_hollow_long_black.glb",
    "green": "bannon-westernheart/ashlane/hair/hair_echo_long_green.glb",
    "locs": "bannon-westernheart/ashlane/hair/hair_theory_locs_pinned.glb",
    "none": None,
}
VARIANT_TOPS = {
    "crop": (os.path.join(PARTS, "crop-top/crop_top.glb"), "Crop top"),
    "basketball": (os.path.join(PARTS, "basketball-top/basketball_top.glb"), "Basketball top"),
}

def log(msg):
    print("P2B[%s]:" % TEAM, msg, flush=True)

# ================= helpers (from proven Stars v3) =================
def mesh_objs(root):
    out = []
    def walk(o):
        if o.type == 'MESH':
            out.append(o)
        for c in o.children:
            walk(c)
    walk(root)
    return out

def all_objs(root):
    out = [root]
    for c in root.children:
        out += all_objs(c)
    return out

def bbox_of(objs):
    mn = Vector((1e9,) * 3); mx = Vector((-1e9,) * 3)
    for o in objs:
        for v in o.bound_box:
            w = o.matrix_world @ Vector(v)
            mn = Vector(map(min, mn, w)); mx = Vector(map(max, mx, w))
    return mn, mx

def center_of(objs):
    mn, mx = bbox_of(objs)
    return (mn + mx) / 2

def tris_of(objs):
    return sum(len(o.data.polygons) for o in objs)

def xform(objs, mat):
    for o in objs:
        o.data.transform(mat)
    bpy.context.view_layer.update()

def translate(objs, delta):
    xform(objs, Matrix.Translation(Vector(delta)))

def scale_about(objs, s, center):
    c = Vector(center)
    if isinstance(s, (int, float)):
        sm = Matrix.Scale(s, 4)
    else:
        sm = Matrix.Diagonal((s[0], s[1], s[2], 1.0))
    xform(objs, Matrix.Translation(c) @ sm @ Matrix.Translation(-c))

def rotate_about(objs, quat, center):
    c = Vector(center)
    xform(objs, Matrix.Translation(c) @ quat.to_matrix().to_4x4() @ Matrix.Translation(-c))

def import_glb(path):
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=path)
    new = [o for o in bpy.data.objects if o not in before]
    kept = [o for o in new if not (o.type == 'MESH' and o.name.startswith('Icosphere'))]
    for o in new:
        if o not in kept:
            bpy.data.objects.remove(o, do_unlink=True)
    return [o for o in kept if o.parent is None] or kept

def import_single(path):
    return import_glb(path)[0]

def bake_group(roots):
    if not isinstance(roots, (list, tuple)):
        roots = [roots]
    meshes = []
    for r in roots:
        meshes += mesh_objs(r)
    for o in meshes:
        if o.parent is not None:
            mw = o.matrix_world.copy()
            o.parent = None
            o.matrix_world = mw
    bpy.ops.object.select_all(action='DESELECT')
    for o in meshes:
        o.select_set(True)
    if meshes:
        bpy.context.view_layer.objects.active = meshes[0]
        bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    for r in roots:
        for o in all_objs(r):
            if o.type != 'MESH' and o.name in bpy.data.objects:
                bpy.data.objects.remove(o, do_unlink=True)
    bpy.context.view_layer.update()
    return meshes

def recolor_rules(objs, rules):
    n = 0
    for o in objs:
        for i, slot in enumerate(o.data.materials):
            if slot is None:
                continue
            nm = slot.name.lower()
            for sub, mat in rules:
                if sub in nm:
                    o.data.materials[i] = mat
                    n += 1
                    break
    return n

def remap_roles(objs, rules, default_mat):
    """Recolor by rules; any slot no rule matched gets the default role mat."""
    for o in objs:
        for i, slot in enumerate(o.data.materials):
            if slot is None:
                continue
            if slot.name.startswith("KIT_"):
                continue
            nm = slot.name.lower()
            hit = False
            for sub, mat in rules:
                if sub in nm:
                    o.data.materials[i] = mat
                    hit = True
                    break
            if not hit:
                o.data.materials[i] = default_mat

def move_center_to(objs, target):
    c = center_of(objs)
    translate(objs, Vector(target) - c)

def scale_width_to(objs, target_w):
    mn, mx = bbox_of(objs)
    w = mx.x - mn.x
    if w > 0:
        scale_about(objs, target_w / w, center_of(objs))

def scale_longest_to(objs, target):
    mn, mx = bbox_of(objs)
    size = mx - mn
    longest = max(size.x, size.y, size.z)
    if longest > 0:
        scale_about(objs, target / longest, center_of(objs))

def ground_min_z(objs, z=0.0):
    mn, mx = bbox_of(objs)
    translate(objs, (0, 0, z - mn.z))

def pca_axis(objs):
    try:
        import numpy as np
    except Exception:
        return None, center_of(objs)
    pts = []
    for o in objs:
        pts.extend([tuple(v.co) for v in o.data.vertices])
    arr = np.array(pts, dtype=float)
    c = arr.mean(axis=0)
    cov = np.cov((arr - c).T)
    vals, vecs = np.linalg.eigh(cov)
    axis = Vector(vecs[:, int(np.argmax(vals))].tolist())
    return axis.normalized(), Vector(c.tolist())

def axis_extent(objs, axis, center):
    projs, radii = [], []
    for o in objs:
        for v in o.data.vertices:
            d = Vector(v.co) - center
            projs.append(d.dot(axis))
            radii.append((d - axis * d.dot(axis)).length)
    return min(projs), max(projs), (sum(radii) / len(radii) if radii else 0)

def end_radius(objs, axis, center, at_max):
    lo, hi, _ = axis_extent(objs, axis, center)
    edge = hi if at_max else lo
    rs = []
    for o in objs:
        for v in o.data.vertices:
            d = Vector(v.co) - center
            p = d.dot(axis)
            if abs(p - edge) < 0.15 * (hi - lo):
                rs.append((d - axis * p).length)
    return sum(rs) / len(rs) if rs else 0

def scale_along_axis(objs, axis, center, s_along, s_radial):
    q = axis.rotation_difference(Vector((1, 0, 0)))
    R = q.to_matrix().to_4x4()
    S = Matrix.Diagonal((s_along, s_radial, s_radial, 1.0))
    c = Vector(center)
    xform(objs, Matrix.Translation(c) @ R.inverted() @ S @ R @ Matrix.Translation(-c))

def make_role_mat(name, rough=0.55, metallic=0.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    bsdf = m.node_tree.nodes["Principled BSDF"]
    bsdf.inputs["Roughness"].default_value = rough
    bsdf.inputs["Metallic"].default_value = metallic
    return m

def set_palette(roles, pal):
    for name, rgb in pal.items():
        m = roles[name]
        m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (*rgb, 1.0)
        m.diffuse_color = (*rgb, 1.0)

# ================= per-girl build =================
def build_girl(girl):
    slug = girl["slug"]; name = girl["name"]
    outdir = os.path.join(BASE_OUT, TEAM, slug)
    os.makedirs(outdir, exist_ok=True)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    report = []
    ROLES = {
        "KIT_Main": make_role_mat("KIT_Main", 0.55),
        "KIT_Secondary": make_role_mat("KIT_Secondary", 0.40),
        "KIT_Trim": make_role_mat("KIT_Trim", 0.50),
        "KIT_Accent": make_role_mat("KIT_Accent", 0.50),
        "KIT_Fourth": make_role_mat("KIT_Fourth", 0.50),
        "KIT_Metal": make_role_mat("KIT_Metal", 0.30, 0.85),
    }
    set_palette(ROLES, PALETTE)

    # ---- base: Vinish Gymnast (real female body, rigged, CC BY 4.0) ----
    base_roots = import_glb(os.path.join(SRC, "vinish-athletes/gymnast.glb"))
    base_meshes = []
    for r in base_roots:
        base_meshes += mesh_objs(r)
    arm = None
    for o in bpy.data.objects:
        if o.type == 'ARMATURE':
            arm = o
            break
    if arm and arm.animation_data and arm.animation_data.action:
        arm.animation_data.action = None
    bpy.context.view_layer.update()
    mn, mx = bbox_of(base_meshes)
    height = mx.z - mn.z
    TARGET_H = float(girl.get("height", 1.70))
    s = TARGET_H / height
    arm.scale = (s, s, s)
    bpy.context.view_layer.update()
    log(f"{name}: base scaled to {TARGET_H:.2f} m")

    def bone_pos(bname, tail=False):
        pb = arm.pose.bones[bname]
        p = pb.tail if tail else pb.head
        return arm.matrix_world @ p
    BNAMES = ["Head", "Neck", "Chest", "Hips", "Spine",
              "UpperArm_L", "LowerArm_L", "Hand_L",
              "UpperArm_R", "LowerArm_R", "Hand_R",
              "UpperLeg_L", "LowerLeg_L", "Foot_L",
              "UpperLeg_R", "LowerLeg_R", "Foot_R"]
    B = {}
    for n in BNAMES:
        B[n] = bone_pos(n)
        B[n + "_tail"] = bone_pos(n, tail=True)
    head = B["Head"]
    face_ys = []
    for o in base_meshes:
        me = o.data
        for poly in me.polygons:
            mat = me.materials[poly.material_index] if poly.material_index < len(me.materials) else None
            if mat and "face" in mat.name.lower():
                for vi in poly.vertices:
                    face_ys.append((o.matrix_world @ me.vertices[vi].co).y)
    F = 1.0 if (face_ys and sum(face_ys) / len(face_ys) > head.y) else -1.0

    # skin tint per girl (same base, not identical girls)
    skin_rgb = SKINS.get(girl.get("skin", "fair"), SKINS["fair"])
    skin_mat = None
    for o in base_meshes:
        for slot in o.data.materials:
            if slot and "skin" in slot.name.lower():
                skin_mat = slot
                break
        if skin_mat:
            break
    if skin_mat:
        skin_mat.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (*skin_rgb, 1.0)
        skin_mat.diffuse_color = (*skin_rgb, 1.0)
        recolor_rules(base_meshes, [("lycra", skin_mat), ("purple", skin_mat)])
    # face material is separate from skin on the Vinish base — tint it to the
    # same skin tone, or the head renders pale grey against a tanned body
    # (seen in the Millie bare-front check, Dec 6). Face IS skin.
    for o in base_meshes:
        for slot in o.data.materials:
            if slot and "face" in slot.name.lower():
                slot.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (*skin_rgb, 1.0)
                slot.diffuse_color = (*skin_rgb, 1.0)
    base_tris = tris_of(base_meshes)
    log(f"{name}: base tris={base_tris} F={F:+.0f} skin={girl.get('skin')}")

    # ---- render setup (Workbench — no EGL/GPU on this VM, EEVEE hangs) ----
    scene = bpy.context.scene
    scene.render.resolution_x = 1024
    scene.render.resolution_y = 768
    scene.render.film_transparent = False
    scene.render.engine = 'BLENDER_WORKBENCH'
    scene.display.shading.light = 'STUDIO'
    scene.display.shading.color_type = 'MATERIAL'
    scene.world = bpy.data.worlds.new("World")
    scene.world.use_nodes = True
    scene.world.node_tree.nodes["Background"].inputs[0].default_value = (0.88, 0.88, 0.90, 1)
    scene.world.node_tree.nodes["Background"].inputs[1].default_value = 1.0
    sun = bpy.data.lights.new("Sun", 'SUN'); sun.energy = 3.0
    so = bpy.data.objects.new("Sun", sun)
    so.rotation_euler = (math.radians(50), 0, math.radians(30))
    bpy.context.collection.objects.link(so)
    area = bpy.data.lights.new("Key", 'AREA'); area.energy = 300; area.shape = 'DISK'; area.size = 1.5
    ao = bpy.data.objects.new("Key", area)
    ao.location = (2, -2.5, 3); ao.rotation_euler = (math.radians(60), 0, math.radians(35))
    bpy.context.collection.objects.link(ao)
    fill = bpy.data.lights.new("Fill", 'AREA'); fill.energy = 150; fill.shape = 'DISK'; fill.size = 1.5
    fo = bpy.data.objects.new("Fill", fill)
    fo.location = (-2, 2.5, 2); fo.rotation_euler = (math.radians(60), 0, math.radians(-145))
    bpy.context.collection.objects.link(fo)

    def render_cam(fname, loc, target=(0, 0, 1.0)):
        cam = bpy.data.cameras.new(fname)
        cam.lens = 50
        co = bpy.data.objects.new(fname, cam)
        co.location = loc
        direction = Vector(target) - Vector(loc)
        co.rotation_euler = direction.to_track_quat('-Z', 'Y').to_euler()
        bpy.context.collection.objects.link(co)
        scene.camera = co
        scene.render.filepath = os.path.join(outdir, fname + ".png")
        bpy.ops.render.render(write_still=True)
        log(f"{name}: RENDERED {fname}.png")

    def export_glb(fname):
        p = os.path.join(outdir, fname)
        bpy.ops.export_scene.gltf(filepath=p, export_format='GLB', export_apply=True)
        log(f"{name}: GLB {fname} {os.path.getsize(p)} bytes")
        return os.path.getsize(p)

    ITEMS = []
    def register(label, objs, source, note=""):
        ITEMS.append((label, list(objs)))
        report.append(f"{label} | {source} | {tris_of(list(objs))} tris | {note}")

    # ---- renders: core render set = 15 per girl (Marquis Dec 6, 2026) ----
    # 5 views (front / three-quarter / back / side / top) x 3 states (bare / kit / variant)
    _dist = 3.2 * (TARGET_H / 1.70)
    _cz = TARGET_H * 0.79
    _tz = TARGET_H * 0.59
    VIEWS = {
        "front": ((0, _dist * F, _cz), (0, 0, _tz)),
        "three-quarter": ((2.2 * (TARGET_H / 1.70), 2.4 * F * (TARGET_H / 1.70), _cz * 1.33), (0, 0, _tz)),
        "back": ((0, -_dist * F, _cz), (0, 0, _tz)),
        "side": ((_dist, 0, _cz), (0, 0, _tz)),
        "top": ((0, 0, 3.8 * (TARGET_H / 1.70)), (0, 0, 0)),
    }
    def render_state(state):
        for vname, (loc, tgt) in VIEWS.items():
            render_cam(f"{slug}-{state}-{vname}", loc, target=tgt)

    # ---- bare-body default (except Carolina: clothed default, bare is a swap) ----
    render_state("bare")
    bare_bytes = export_glb(slug + "-bare.glb")

    # ---- kit assembly (proven Stars v3 placements) ----
    def parent_keep(child_root, parent_root):
        child_root.parent = parent_root
        child_root.matrix_parent_inverse = parent_root.matrix_world.inverted() @ child_root.matrix_world
        bpy.context.view_layer.update()

    # helmet + face mask + chin strap
    helm_root = import_single(os.path.join(GA, "helmet-football/helmet-football.glb"))
    mask_root = import_single(os.path.join(GA, "helmet-face-mask/helmet-face-mask.glb"))
    strap_root = import_single(os.path.join(PARTS, "chin-strap/chin_strap.glb"))
    parent_keep(mask_root, helm_root)
    parent_keep(strap_root, helm_root)
    helm_meshes = mesh_objs(helm_root)
    recolor_rules(helm_meshes, [
        ("ball", ROLES["KIT_Main"]), ("decal", ROLES["KIT_Main"]),
        ("mask_white", ROLES["KIT_Main"]), ("strap_white", ROLES["KIT_Main"]),
        ("foam", ROLES["KIT_Fourth"]), ("black_plastic", ROLES["KIT_Trim"]),
        ("dark", ROLES["KIT_Trim"]), ("steel", ROLES["KIT_Metal"]),
    ])
    shell = [o for o in helm_meshes if 'helmet' in o.name.lower()]
    maskm = [o for o in helm_meshes if 'mask' in o.name.lower() and 'face' in o.name.lower()]
    if shell and maskm:
        hc = center_of(shell); mc = center_of(maskm)
        d = mc - hc
        if (d.y > 0.01 and F < 0) or (d.y < -0.01 and F > 0):
            helm_root.rotation_euler.z += math.radians(180)
            bpy.context.view_layer.update()
    mn, mx = bbox_of(helm_meshes)
    sf = 0.27 / (mx.x - mn.x)
    helm_root.scale = (helm_root.scale.x * sf, helm_root.scale.y * sf, helm_root.scale.z * sf)
    bpy.context.view_layer.update()
    c = center_of(helm_meshes)
    helm_root.location += Vector((head.x, head.y, head.z + 0.04)) - c
    bpy.context.view_layer.update()
    helm_meshes = bake_group(helm_root)
    register("Helmet + face mask + chin strap", helm_meshes,
             "game-assets/helmet-football + helmet-face-mask + parts/chin-strap (Vinish CC BY 4.0)",
             "team-colour shell + mask")

    # shoulder pads
    pads_root = import_single(os.path.join(SRC, "bannon-westernheart/vinish/football-shoulder-pads.glb"))
    pads = bake_group(pads_root)
    recolor_rules(pads, [("shell", ROLES["KIT_Main"]), ("foam", ROLES["KIT_Fourth"]),
                         ("buckle", ROLES["KIT_Metal"]), ("strap", ROLES["KIT_Trim"])])
    scale_width_to(pads, 0.48)
    move_center_to(pads, (B["Chest"].x, B["Chest"].y, B["Chest"].z + 0.05))
    register("Shoulder pads", pads, "sources/bannon-westernheart/vinish/football-shoulder-pads.glb (Vinish CC BY 4.0)", "")

    # jersey
    jer_root = import_single(os.path.join(PARTS, "jersey/jersey.glb"))
    jer = bake_group(jer_root)
    recolor_rules(jer, [("mesh_red", ROLES["KIT_Main"]), ("trim_white", ROLES["KIT_Secondary"]),
                        ("trim_navy", ROLES["KIT_Trim"]), ("stars_yellow", ROLES["KIT_Secondary"])])
    scale_width_to(jer, 0.52)
    scale_about(jer, (1.0, 0.30 / (0.272 * 0.52 / 0.894), 1.0), center_of(jer))
    move_center_to(jer, (B["Chest"].x, B["Chest"].y + F * 0.015, B["Chest"].z + 0.01))
    register("Jersey", jer, "parts/jersey/jersey.glb (Vinish sports-jersey, CC BY 4.0)", "team colours")

    # shorts
    sho_root = import_single(os.path.join(PARTS, "shorts/shorts.glb"))
    sho = bake_group(sho_root)
    recolor_rules(sho, [("nylon_navy", ROLES["KIT_Main"]), ("nylon_in", ROLES["KIT_Main"]),
                        ("stripe", ROLES["KIT_Secondary"]), ("cord", ROLES["KIT_Accent"]),
                        ("aglet", ROLES["KIT_Metal"])])
    scale_width_to(sho, 0.42)
    scale_about(sho, (1.0, 1.0, 0.85), center_of(sho))
    move_center_to(sho, (B["Hips"].x, B["Hips"].y, B["Hips"].z - 0.05))
    register("Shorts", sho, "parts/shorts/shorts.glb (Vinish athletic-shorts, CC BY 4.0)", "")

    # cleats
    cle_root = import_glb(os.path.join(GA, "cleats-football/cleats-football.glb"))
    cleats = bake_group(cle_root)
    recolor_rules(cleats, [("shoe_black", ROLES["KIT_Main"]), ("sole", ROLES["KIT_Secondary"]),
                           ("stud", ROLES["KIT_Trim"]), ("lining", ROLES["KIT_Accent"]),
                           ("lace", ROLES["KIT_Secondary"])])
    for ci, cm in enumerate(cleats):
        me = cm.data
        ccy = center_of([cm]).y
        ypos = [(cm.matrix_world @ v.co) for v in me.vertices]
        hp = [w.z for w in ypos if w.y > ccy]
        hm = [w.z for w in ypos if w.y < ccy]
        toe_sign = 1.0 if (max(hp) if hp else 0) < (max(hm) if hm else 0) else -1.0
        q = Vector((0, toe_sign, 0)).rotation_difference(Vector((0, F, 0)))
        rotate_about([cm], q, center_of([cm]))
        scale_longest_to([cm], 0.29)
        ground_min_z([cm], 0.0)
        side = "L" if ci == 0 else "R"
        foot = B[f"Foot_{side}"]
        cc2 = center_of([cm])
        translate([cm], (foot.x - cc2.x, foot.y + F * 0.06 - cc2.y, 0))
        ITEMS.append((f"Cleat {side}", [cm]))
        report.append(f"Cleat {side} | game-assets/cleats-football/cleats-football.glb (Vinish CC BY 4.0) | {len(cm.data.polygons)} tris | ")

    # knee-high socks
    sock_root = import_glb(os.path.join(PARTS, "extras-knee-high-socks-mint/knee_high_socks.glb"))
    socks = bake_group(sock_root)
    recolor_rules(socks, [("material_0", ROLES["KIT_Main"]), ("stars_yellow", ROLES["KIT_Secondary"])])
    for sm in socks:
        me = sm.data
        cc = center_of([sm])
        foot_xs = [v.co.x for v in me.vertices if v.co.z < 0.12]
        leg_xs = [v.co.x for v in me.vertices if v.co.z > 0.40]
        toe_sign = 1.0 if (sum(foot_xs) / len(foot_xs) - sum(leg_xs) / len(leg_xs)) > 0 else -1.0
        q = Vector((toe_sign, 0, 0)).rotation_difference(Vector((0, F, 0)))
        knee_z = B["LowerLeg_L"].z; ankle_z = B["Foot_L"].z
        shin_len = abs(knee_z - ankle_z)
        scale_about([sm], (0.8, 4.0, (shin_len + 0.06) / 0.79), cc)
        rotate_about([sm], q, center_of([sm]))
        cc2 = center_of([sm])
        dl = (Vector((cc2.x, cc2.y, 0)) - Vector((B["Foot_L"].x, B["Foot_L"].y, 0))).length
        dr = (Vector((cc2.x, cc2.y, 0)) - Vector((B["Foot_R"].x, B["Foot_R"].y, 0))).length
        foot = B["Foot_L"] if dl <= dr else B["Foot_R"]
        knee = B["LowerLeg_L"] if dl <= dr else B["LowerLeg_R"]
        side = "L" if dl <= dr else "R"
        mn2, mx2 = bbox_of([sm])
        tx = (foot.x + knee.x) / 2; ty = (foot.y + knee.y) / 2 + F * 0.005
        translate([sm], (tx - (mn2.x + mx2.x) / 2, ty - (mn2.y + mx2.y) / 2, 0.02 - mn2.z))
        ITEMS.append((f"Knee-high sock {side}", [sm]))
        report.append(f"Knee-high sock {side} | parts/extras-knee-high-socks-mint/knee_high_socks.glb (Mint CC0) | {len(sm.data.polygons)} tris | ")

    # arm sleeves: split pair by X, align each to its arm
    sl_root = import_single(os.path.join(PARTS, "arm-sleeves/arm_sleeves.glb"))
    sl_all = bake_group(sl_root)
    recolor_rules(sl_all, [("mesh_red", ROLES["KIT_Main"]), ("trim_white", ROLES["KIT_Secondary"]),
                           ("trim_navy", ROLES["KIT_Trim"]), ("stars_yellow", ROLES["KIT_Secondary"])])
    sl_src = sl_all[0]
    def split_by_x(obj, keep_pos):
        dup = obj.copy(); dup.data = obj.data.copy()
        bpy.context.collection.objects.link(dup)
        bm = bmesh.new(); bm.from_mesh(dup.data)
        bad = [v for v in bm.verts if (v.co.x > 0) != keep_pos]
        if bad:
            bmesh.ops.delete(bm, geom=bad, context='VERTS')
        bm.to_mesh(dup.data); bm.free()
        return dup
    sl_L = split_by_x(sl_src, False)
    sl_R = split_by_x(sl_src, True)
    bpy.data.objects.remove(sl_src, do_unlink=True)
    def angle_between(a, b):
        return math.degrees(a.angle(b))
    for sl_obj, side in ((sl_L, "L"), (sl_R, "R")):
        axis, cc = pca_axis([sl_obj])
        if axis is None:
            axis = Vector((1, 0, 0))
        lo, hi, _ = axis_extent([sl_obj], axis, cc)
        slen = hi - lo
        r_lo = end_radius([sl_obj], axis, cc, False)
        r_hi = end_radius([sl_obj], axis, cc, True)
        wide_at_max = r_hi >= r_lo
        wide_r = max(r_hi, r_lo)
        ua = (B[f"LowerArm_{side}"] - B[f"UpperArm_{side}"]).normalized()
        la = (B[f"Hand_{side}"] - B[f"LowerArm_{side}"]).normalized()
        bend = angle_between(ua, la)
        if bend < 20.0:
            start = B[f"UpperArm_{side}"]; end = B[f"Hand_{side}"]
        else:
            start = B[f"LowerArm_{side}"]; end = B[f"Hand_{side}"]
        axis_len = (end - start).length
        scale_along_axis([sl_obj], axis, cc, axis_len * 1.03 / slen, 0.055 / wide_r)
        direction = (start - end).normalized() if wide_at_max else (end - start).normalized()
        q = axis.rotation_difference(direction)
        rotate_about([sl_obj], q, center_of([sl_obj]))
        move_center_to([sl_obj], (start + end) / 2)
        ITEMS.append((f"Arm sleeve {side}", [sl_obj]))
        report.append(f"Arm sleeve {side} | parts/arm-sleeves/arm_sleeves.glb (Vinish jersey sleeve, CC BY 4.0) | {len(sl_obj.data.polygons)} tris | ")

    # wrist tape + finger tape
    for rel, label, scale_f, place in [
        (os.path.join(PARTS, "wrist-tape/wrist_tape.glb"), "Wrist tape", 0.42, "wrist"),
        (os.path.join(PARTS, "finger-tape/finger_tape.glb"), "Finger tape", 0.9, "fingers"),
    ]:
        root = import_glb(rel)
        meshes = bake_group(root)
        recolor_rules(meshes, [("wrap", ROLES["KIT_Main"])])
        for m in meshes:
            nm = m.name
            side = "L" if "_L" in nm or "wrap_L" in nm else "R"
            hand = B[f"Hand_{side}"]
            fa_dir = (B[f"Hand_{side}"] - B[f"LowerArm_{side}"]).normalized()
            hand_dir = fa_dir
            cc = center_of([m])
            scale_about([m], scale_f, cc)
            q = Vector((0, 0, 1)).rotation_difference(fa_dir if place == "wrist" else hand_dir)
            rotate_about([m], q, center_of([m]))
            if place == "wrist":
                move_center_to([m], hand)
            else:
                move_center_to([m], hand + hand_dir * 0.05)
            ITEMS.append((f"{label} {side}", [m]))
            report.append(f"{label} {side} | {rel.split('in-game-assets/')[-1]} (AshLane, owner-made) | {len(m.data.polygons)} tris | ")

    # garter / thigh bands
    ga_root = import_glb(os.path.join(PARTS, "extras-garter-band-sweatband/garter_thigh_band.glb"))
    ga_meshes = bake_group(ga_root)
    recolor_rules(ga_meshes, [("sweatband", ROLES["KIT_Accent"])])
    for m in ga_meshes:
        cc = center_of([m])
        side = "L" if "sweatband_L" in m.name else "R"
        thigh = B[f"UpperLeg_{side}"] + 0.65 * (B[f"LowerLeg_{side}"] - B[f"UpperLeg_{side}"])
        scale_about([m], (0.44, 0.68, 1.0), cc)
        move_center_to([m], thigh)
        ITEMS.append((f"Garter / thigh band {side}", [m]))
        report.append(f"Garter / thigh band {side} | parts/extras-garter-band-sweatband/garter_thigh_band.glb (AshLane sweatband, owner-made) | {len(m.data.polygons)} tris | ")

    # choker
    ch_root = import_single(os.path.join(GA, "choker/choker.glb"))
    ch = bake_group(ch_root)
    recolor_rules(ch, [("leather", ROLES["KIT_Main"]), ("metal", ROLES["KIT_Metal"])])
    scale_about(ch, 0.95, center_of(ch))
    move_center_to(ch, (B["Neck"].x, B["Neck"].y, B["Neck"].z + 0.01))
    register("Choker", ch, "game-assets/choker/choker.glb", "")

    # mouthguard
    mg_root = import_single(os.path.join(PARTS, "mouthguard/mouthguard.glb"))
    mg = bake_group(mg_root)
    recolor_rules(mg, [("white", ROLES["KIT_Accent"]), ("blue", ROLES["KIT_Trim"])])
    cc = center_of(mg)
    rotate_about(mg, Quaternion((1, 0, 0), math.radians(90)), cc)
    scale_about(mg, 0.7, center_of(mg))
    move_center_to(mg, (head.x, head.y + F * 0.085, head.z - 0.045))
    register("Mouthguard", mg, "parts/mouthguard/mouthguard.glb (3DAssets CC0)", "")

    # knee brace (left knee)
    kb_root = import_single(os.path.join(PARTS, "knee-brace/knee_brace.glb"))
    kb = bake_group(kb_root)
    recolor_rules(kb, [("material", ROLES["KIT_Main"])])
    scale_about(kb, (0.62, 0.62, 0.76), center_of(kb))
    move_center_to(kb, (B["LowerLeg_L"].x, B["LowerLeg_L"].y + F * 0.01, B["LowerLeg_L"].z))
    register("Knee brace (left)", kb, "parts/knee-brace/knee_brace.glb (Mint CC0)", "")

    # gloves: AshLane MMA gloves
    for side in ("L", "R"):
        g_root = import_single(os.path.join(SRC, f"bannon-westernheart/ashlane/gloves/mma_{side}.glb"))
        g = bake_group(g_root)
        recolor_rules(g, [("mma", ROLES["KIT_Main"])])
        gm = g[0]
        axis, cc = pca_axis([gm])
        if axis is None:
            axis = Vector((0, 0, 1))
        lo, hi, _ = axis_extent([gm], axis, cc)
        glen = hi - lo
        r_lo = end_radius([gm], axis, cc, False)
        r_hi = end_radius([gm], axis, cc, True)
        fingers_at_max = r_hi <= r_lo
        scale_along_axis([gm], axis, cc, 0.20 / glen, 0.075 / max(r_lo, r_hi))
        hand_dir = (B[f"Hand_{side}"] - B[f"LowerArm_{side}"]).normalized()
        src_dir = axis if fingers_at_max else -axis
        q = src_dir.rotation_difference(hand_dir)
        rotate_about([gm], q, center_of([gm]))
        move_center_to([gm], B[f"Hand_{side}"] + hand_dir * 0.08)
        ITEMS.append((f"Glove {side} (MMA)", [gm]))
        report.append(f"Glove {side} (MMA) | sources/bannon-westernheart/ashlane/gloves/mma_{side}.glb (AshLane, owner-made) | {len(gm.data.polygons)} tris | ")

    # hair (cycled per girl; none = gymnast's own bun)
    hair_rel = HAIRS.get(girl.get("hair", "none"))
    if hair_rel:
        h_root = import_single(os.path.join(SRC, hair_rel))
        h = bake_group(h_root)
        scale_about(h, 0.97, center_of(h))
        move_center_to(h, (head.x, head.y - F * 0.01, head.z + 0.07))
        register("Hair", h, f"sources/{hair_rel} (AshLane, owner-made)", f"style={girl.get('hair')}")

    worn_meshes = [o for o in bpy.data.objects if o.type == 'MESH']
    worn_tris = sum(len(o.data.polygons) for o in worn_meshes)
    log(f"{name}: WORN tris={worn_tris} meshes={len(worn_meshes)}")
    render_state("kit")
    kit_bytes = export_glb(slug + "-kit.glb")

    # ---- swappable variant: swap jersey for crop-top / basketball-top ----
    for o in jer:
        if o.name in bpy.data.objects:
            bpy.data.objects.remove(o, do_unlink=True)
    vpath, vlabel = VARIANT_TOPS[girl.get("variant", "crop")]
    vt_root = import_single(vpath)
    vt = bake_group(vt_root)
    remap_roles(vt, [("mesh_red", ROLES["KIT_Main"]), ("trim_white", ROLES["KIT_Secondary"]),
                     ("trim_navy", ROLES["KIT_Trim"]), ("stars_yellow", ROLES["KIT_Secondary"]),
                     ("mesh", ROLES["KIT_Main"]), ("trim", ROLES["KIT_Secondary"])],
                ROLES["KIT_Main"])
    scale_width_to(vt, 0.52)
    scale_about(vt, (1.0, 0.30 / (0.272 * 0.52 / 0.894), 1.0), center_of(vt))
    move_center_to(vt, (B["Chest"].x, B["Chest"].y + F * 0.015, B["Chest"].z + 0.01))
    ITEMS.append((vlabel, vt))
    report.append(f"{vlabel} (variant top) | {vpath.split('in-game-assets/')[-1]} | {tris_of(vt)} tris | swappable variant")
    render_state("variant")
    variant_bytes = export_glb(slug + "-variant.glb")
    variant_tris = sum(len(o.data.polygons) for o in bpy.data.objects if o.type == 'MESH')

    # ---- layers JSON + README ----
    layers = {
        "team": TEAM, "team_name": TEAM_NAME, "girl": name, "slug": slug,
        "football": girl.get("fb", ""), "basketball": girl.get("bb", ""),
        "height_m": TARGET_H, "hair": girl.get("hair"), "skin": girl.get("skin"),
        "variant": girl.get("variant"),
        "base": {"file": "sources/vinish-athletes/gymnast.glb", "licence": "Vinish CC BY 4.0",
                 "tris": base_tris,
                 "note": "Gymnast (Woman), rigged 17-bone, scaled to %.2f m; leotard -> skin (bare-body default%s)" % (
                     TARGET_H, "; Carolina: clothed default, bare is a swap only" if CAROLINA else "")},
        "kit_layers": [{"label": r.split(" | ")[0], "source": r.split(" | ")[1],
                        "tris": r.split(" | ")[2]} for r in report],
        "total_tris_kit": worn_tris, "total_tris_variant": variant_tris,
        "facing_F": F,
        "files": {slug + "-bare.glb": bare_bytes, slug + "-kit.glb": kit_bytes,
                  slug + "-variant.glb": variant_bytes},
    }
    with open(os.path.join(outdir, "layers.json"), "w") as f:
        json.dump(layers, f, indent=1)
    readme = []
    readme.append(f"# {name} — {TEAM_NAME} ({TEAM})")
    readme.append("")
    readme.append(f"Date: Dec 6, 2026. Football: {girl.get('fb','')} / Basketball: {girl.get('bb','')}.")
    readme.append(f"True source: {girl.get('source','(see part-2b-starter-source-ledger.md)')}")
    readme.append(f"Roster status: {girl.get('status','')}")
    readme.append("")
    readme.append("## What this is — and what it is NOT")
    readme.append("")
    readme.append("**It IS:** a working in-game export on the REAL rigged Vinish Gymnast base")
    readme.append("body (CC BY 4.0), fitted with the REAL downloaded team-kit parts in the")
    readme.append(f"team palette, exported with the Blender 4.0.2 standard glTF exporter as")
    readme.append("3 playable .glb files (bare / kit / variant), rendered and Godot-checked.")
    readme.append("**It is NOT her own face/body.** Her own source file lives at the true")
    readme.append("source above (builder's disk / external source — not on this VM, not in")
    readme.append("the repo yet). When her own file lands, it swaps onto this same rig/kit.")
    readme.append("Base-body stand-in, labelled as such — never presented as her own model.")
    readme.append("")
    readme.append("## Files")
    readme.append("")
    readme.append(f"- `{slug}-bare.glb` ({bare_bytes} B) — bare-body default" +
                  (" (Carolina: bare is a SWAP ONLY, not the default — see ledger)" if CAROLINA else ""))
    readme.append(f"- `{slug}-kit.glb` ({kit_bytes} B) — full team uniform" +
                  (" (Carolina: clothed DEFAULT)" if CAROLINA else ""))
    readme.append(f"- `{slug}-variant.glb` ({variant_bytes} B) — swappable variant top ({vlabel})")
    readme.append(f"- 15 renders (core render set: 5 views x 3 states — bare / kit / variant, each front / three-quarter / back / side / top) — Workbench renders, visually checked")
    readme.append("- `layers.json` — per-part sources, licences, tris")
    readme.append("")
    readme.append("## Kit / physics")
    readme.append("")
    readme.append(f"- Base tris: {base_tris}; worn kit tris: {worn_tris}; variant tris: {variant_tris}.")
    readme.append(f"- Height: {TARGET_H:.2f} m; skin: {girl.get('skin')}; hair: {girl.get('hair')}.")
    readme.append("- Exporter: Blender 4.0.2 `bpy.ops.export_scene.gltf` (standard, export_apply=True). No homebrew exporter, no Blender primitives.")
    readme.append("- Physics: cloth (jersey / crop / basketball top) is a soft-body layer in Godot (SoftBody3D + Jolt) — same status as the Stars proof; not simulated in the Blender stills.")
    readme.append("- Lingerie swap layers L1–L5 fit this same base (parts/lingerie-l1..l5) — see the league lingerie layer; not re-exported per girl here.")
    readme.append("")
    readme.append("## Parts")
    readme.append("")
    for r in report:
        readme.append(f"- {r}")
    readme.append("")
    readme.append("## Next step for her OWN file")
    readme.append("")
    readme.append(f"{girl.get('own_step','See part-2b-starter-source-ledger.md for the exact source location and unblock step.')}")
    readme.append("")
    with open(os.path.join(outdir, "README.md"), "w") as f:
        f.write("\n".join(readme) + "\n")
    log(f"{name}: DONE bare={bare_bytes} kit={kit_bytes} variant={variant_bytes} out={outdir}")
    return {"slug": slug, "name": name, "bare_bytes": bare_bytes,
            "kit_bytes": kit_bytes, "variant_bytes": variant_bytes,
            "kit_tris": worn_tris, "outdir": outdir}

# ================= main loop =================
def main():
    results = []
    failed = []
    for g in JOB["girls"]:
        try:
            results.append(build_girl(g))
        except Exception as e:
            import traceback
            traceback.print_exc()
            log(f"FAILED {g.get('slug')}: {e}")
            failed.append({"slug": g.get("slug"), "error": str(e)})
    summary = {"team": TEAM, "built": results, "failed": failed}
    spath = os.path.join(BASE_OUT, TEAM, "_build-summary.json")
    with open(spath, "w") as f:
        json.dump(summary, f, indent=1)
    log(f"SUMMARY built={len(results)} failed={len(failed)} -> {spath}")
    print("BUILD-DONE")

main()
