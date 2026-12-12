"""
XXXSL attire refit: Alexa / Bianca (WWE 2K proportions) onto Dani Vega.
No armature posing of the source rigs (Bianca's edit bones are flipped about
the hips; Alexa shoulder-bone local Y is vertical, so the old euler-Y pose
swung sleeves horizontally). Instead the evaluated garment geometry is
refitted by measured landmarks:
  * piecewise-linear Z warp through feet/ankle/knee/hip/pelvis/chest/
    shoulder/neck/head/head-top landmark pairs,
  * X / Y-depth profile from torso+leg cross-sections of Dani vs the
    source body (Alexa M_Body; Bianca shares the same 2K skeleton and
    garment heights, she ships no body mesh),
  * arms: rigid rotation of the straight source arm (shoulder->wrist)
    onto Dani's straight arm direction, length-scaled, blended by the
    original arm vertex-group weights,
  * hair/piercings: head-landmark transform.
Then weights are transferred from Dani's body (nearest vertex) so the
exported fitted GLB deforms with Dani's armature.
Renders: EEVEE, Principled materials as imported (textured).
"""
import bpy, os, math, json, sys
from mathutils import Vector, Quaternion
from mathutils.kdtree import KDTree

ROOT = os.path.expanduser('~/workspace/xxxsl-fixlane/attire')
SRC  = os.path.expanduser('~/workspace/xxxsl-base-default-law/files')
CAP  = os.path.join(ROOT, 'captures'); os.makedirs(CAP, exist_ok=True)
EXPORT = '--export' in sys.argv
ONLY = next((a.split('=')[1] for a in sys.argv if a.startswith('--only=')), None)
SHOTS = next((a.split('=')[1].split(',') for a in sys.argv if a.startswith('--shots=')), None)

# ---- measured landmarks (metres, world, Z up, front = -Y) -----------------
# source (Alexa skeleton; Bianca garment heights match it)
S = dict(ankle=0.099, knee=0.582, hip=1.016, pelvis=1.087, chest=1.421,
         shoulder=1.552, neck=1.647, head=1.776, headtop=1.939,
         sh=Vector((0.170, 0.000, 1.552)), wr=Vector((0.697, -0.098, 1.412)))
# Dani
D = dict(ankle=0.086, knee=0.507, hip=0.961, pelvis=1.060, chest=1.354,
         shoulder=1.447, neck=1.537, head=1.615, headtop=1.786,
         sh=Vector((0.151, 0.047, 1.447)), wr=Vector((0.497, -0.021, 1.083)))
ZWARP = [(0.0, 0.005), (S['ankle'], D['ankle']), (S['knee'], D['knee']),
         (S['hip'], D['hip']), (S['pelvis'], D['pelvis']),
         (S['chest'], D['chest']), (S['shoulder'], D['shoulder']),
         (S['neck'], D['neck']), (S['head'], D['head']),
         (S['headtop'], D['headtop'])]
def zwarp(z):
    if z <= ZWARP[0][0]:
        (x0,y0),(x1,y1) = ZWARP[0], ZWARP[1]; return y0 + (z-x0)*(y1-y0)/(x1-x0)
    for (x0,y0),(x1,y1) in zip(ZWARP, ZWARP[1:]):
        if z <= x1: return y0 + (z-x0)*(y1-y0)/(x1-x0)
    (x0,y0),(x1,y1) = ZWARP[-2], ZWARP[-1]; return y1 + (z-x1)*(y1-y0)/(x1-x0)

PARAMS = {  # tuned after inspecting renders
 'alexa':  dict(arm_radial=1.08, hair_sx=0.98, hair_sy=1.00, sx_mul=1.0),
 'bianca': dict(arm_radial=1.02, hair_sx=1.00, hair_sy=1.00, sx_mul=1.0),
}
# measured per-mesh corrections: Bianca's top cups are shallower than
# Dani's bust (fitted front -0.124 vs Dani bust front -0.145) and sit
# ~4cm above her bust apex; her tights waistband lands low on the hip.
MESH_ADJ = {('bianca','M_Brassiere'): dict(dz=-0.040, front_mul=1.28),
            ('bianca','M_Tights'):    dict(dz=0.010, front_mul=1.20, front_zmin=0.80)}
HIDE_SRC = ('M_Body','M_Head','M_EYE','M_Teeth','M_Tongue','M_MouthBag',
            'M_transB','Caruncle','M_Hair_SC_NoBraids')  # NoBraids = duplicate scalp

def imp(path, prefix):
    before = set(bpy.context.scene.objects)
    bpy.ops.import_scene.gltf(filepath=path)
    new = [o for o in bpy.context.scene.objects if o not in before]
    for o in new: o.name = prefix + o.name
    bpy.context.view_layer.update()
    return new

def eval_verts(o):
    dg = bpy.context.evaluated_depsgraph_get(); eo = o.evaluated_get(dg)
    em = eo.to_mesh(); ws = [eo.matrix_world @ v.co for v in em.vertices]
    eo.to_mesh_clear(); return ws

def dominant_group(o, vi):
    v = o.data.vertices[vi]
    if not v.groups: return ''
    g = max(v.groups, key=lambda e: e.weight)
    return o.vertex_groups[g.group].name

TORSO_KEYS = ('spine','chest','pelvis','hip','thigh','shin','foot','toe',
              'J_Hips','J_Spine','J_Chest','J_Leg','J_Knee','J_Foot','J_Toe','DEF-')
ARM_KEYS = ('shoulder','elbow','wrist','bicep','delt','upper_arm','forearm','hand')
def profile(body, zmax=1.45):
    """cross-section halfwidth / front / back per 5cm bin, torso+legs only"""
    ws = eval_verts(body); out = {}
    keep = []
    for i, p in enumerate(ws):
        g = dominant_group(body, i).lower()
        if any(k.lower() in g for k in TORSO_KEYS) and not any(k in g for k in ARM_KEYS):
            keep.append(p)
    z = 0.0
    while z < zmax:
        pts = [p for p in keep if abs(p.z - (z+0.025)) < 0.035]
        if len(pts) > 20:
            xs = sorted(abs(p.x) for p in pts); ys = sorted(p.y for p in pts)
            out[round(z+0.025,3)] = (xs[int(0.995*len(xs))-1],
                                     ys[int(0.005*len(ys))], ys[int(0.995*len(ys))-1])
        z += 0.05
    return out

def prof_at(prof, z):
    ks = sorted(prof)
    if z <= ks[0]: return prof[ks[0]]
    if z >= ks[-1]: return prof[ks[-1]]
    for a, b in zip(ks, ks[1:]):
        if a <= z <= b:
            t = (z-a)/(b-a)
            return tuple(prof[a][i] + t*(prof[b][i]-prof[a][i]) for i in range(3))

def arm_weights(o, vi):
    wl = wr = wh = 0.0
    for e in o.data.vertices[vi].groups:
        n = o.vertex_groups[e.group].name
        side = '_L' if n.endswith('_L') or '_L_' in n else ('_R' if n.endswith('_R') or '_R_' in n else '')
        low = n.lower()
        if side and any(k in low for k in ('shoulder','elbow','wrist','bicep','delt','shld','ebw','pinky','ring','middle','thumb','index')):
            if side == '_L': wl += e.weight
            else: wr += e.weight
        elif any(k in low for k in ('j_head','j_neck','j_hair','hair_','j_eye','j_jaw')):
            wh += e.weight
    return wl, wr, wh

def fit_mesh(o, slug, src_prof, dani_prof):
    P = PARAMS[slug]
    ws = eval_verts(o)
    is_hair = 'Hair' in o.name or 'Pierce' in o.name
    # arm frames
    arms = {}
    for side, sgn in (('L', 1), ('R', -1)):
        s_sh = Vector((sgn*S['sh'].x, S['sh'].y, S['sh'].z))
        s_wr = Vector((sgn*S['wr'].x, S['wr'].y, S['wr'].z))
        d_sh = Vector((sgn*D['sh'].x, D['sh'].y, D['sh'].z))
        d_wr = Vector((sgn*D['wr'].x, D['wr'].y, D['wr'].z))
        u, v = (s_wr-s_sh), (d_wr-d_sh)
        arms[side] = (s_sh, d_sh, u.normalized(), v.normalized(),
                      v.length/u.length, u.normalized().rotation_difference(v.normalized()))
    new = []
    for i, p in enumerate(ws):
        # --- base (torso/legs) transform
        z2 = zwarp(p.z)
        shw, sfront, sback = prof_at(src_prof, min(p.z, 1.42))
        dhw, dfront, dback = prof_at(dani_prof, min(z2, 1.35))
        sx = max(0.68, min(1.15, dhw/max(shw, 1e-4))) * P['sx_mul']
        sdepth, ddepth = max(sback-sfront, 1e-4), max(dback-dfront, 1e-4)
        sy = max(0.65, min(1.2, ddepth/sdepth))
        base = Vector((p.x*sx, (dfront+dback)/2 + (p.y-(sfront+sback)/2)*sy, z2))
        if is_hair:
            y = (p.y + 0.04) * P['hair_sy']          # src head centre y=-0.04 -> Dani ~0
            if p.z < 1.50 and p.y > 0.15:            # long braid / pigtail tails: hug Dani's back
                y = 0.145 + (y - 0.145) * 0.45
            lift = 0.0 if 'Pierce' in o.name else 0.016*max(0.0,min(1.0,(p.z-1.55)/0.2))
            new.append(Vector((p.x*P['hair_sx'], y, z2+lift))); continue
        wl, wr, wh = arm_weights(o, i)
        out = base
        for w, side in ((wl, 'L'), (wr, 'R')):
            if w > 0.001:
                s_sh, d_sh, u, v, lscale, quat = arms[side]
                rel = p - s_sh; a = rel.dot(u); perp = rel - u*a
                arm_p = d_sh + quat @ (u*(a*lscale) + perp*P['arm_radial'])
                # Dani arm flesh centroid sits ~14mm below her joint axis
                # (measured vs source flesh); drop sleeve centre to match
                arm_p.z -= 0.014 * min(1.0, max(0.0, a/0.18))
                out = out.lerp(arm_p, min(1.0, w))
        if wh > 0.001:  # collar / neck-weighted garment verts follow head fit
            head_p = Vector((p.x*0.82, (p.y+0.04)*0.85, z2))
            out = out.lerp(head_p, min(1.0, wh))
        new.append(out)
    adj = next((v for (sl,k),v in MESH_ADJ.items() if sl==slug and k in o.name), None)
    if adj:
        for p in new:
            if 'front_mul' in adj and p.y < 0:
                if 'front_zmin' in adj:
                    t = max(0.0,min(1.0,(p.z-adj['front_zmin'])/0.15))
                else:
                    t = max(0.0,min(1.0,(1.45-p.z)/0.15)) if p.z < 1.45 else 0.0
                p.y *= 1 + (adj['front_mul']-1)*t
            p.z += adj.get('dz',0.0)
        print('ADJ', o.name, adj)
    # write back, drop source armature
    for v, co in zip(o.data.vertices, new): v.co = co
    for m in list(o.modifiers): o.modifiers.remove(m)
    o.parent = None; o.matrix_world.identity()
    o.data.update()
    mn = [min(p[i] for p in new) for i in range(3)]; mx = [max(p[i] for p in new) for i in range(3)]
    print(f"FIT {o.name} bbox mn={[round(v,3) for v in mn]} mx={[round(v,3) for v in mx]}")
    return o

def transfer_weights(meshes, dani_body, dani_arm):
    ws = eval_verts(dani_body)
    kd = KDTree(len(ws))
    for i, p in enumerate(ws): kd.insert(p, i)
    kd.balance()
    src_groups = [g.name for g in dani_body.vertex_groups]
    for o in meshes:
        for g in list(o.vertex_groups): o.vertex_groups.remove(g)
        vg = {}
        for vi, v in enumerate(o.data.vertices):
            _, idx, _ = kd.find(v.co)
            entries = sorted(dani_body.data.vertices[idx].groups,
                             key=lambda e: -e.weight)[:4]
            tot = sum(e.weight for e in entries) or 1.0
            for e in entries:
                name = src_groups[e.group]
                if name not in vg: vg[name] = o.vertex_groups.new(name=name)
                vg[name].add([vi], e.weight/tot, 'REPLACE')
        mod = o.modifiers.new('Armature', 'ARMATURE'); mod.object = dani_arm
        o.parent = dani_arm
        print(f"WEIGHTS {o.name}: {len(vg)} Dani groups")

def setup_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.engine = 'BLENDER_EEVEE'  # Blender 5.3 enum (EEVEE Next)
    sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'
    sc.world = bpy.data.worlds.new('W'); sc.world.use_nodes = True
    bg = sc.world.node_tree.nodes['Background']
    bg.inputs[0].default_value = (0.05, 0.055, 0.07, 1); bg.inputs[1].default_value = 0.35
    ee = sc.eevee
    ee.taa_render_samples = 16; ee.use_raytracing = False; ee.use_fast_gi = False
    ee.shadow_resolution_scale = 0.5
    cam = bpy.data.cameras.new('C'); co = bpy.data.objects.new('C', cam)
    sc.collection.objects.link(co); sc.camera = co; cam.lens = 50
    for loc, e in [((-2.2,-3,3),550), ((2.2,-3,2),380), ((0,2.5,3),350), ((0,-3,0.4),150)]:
        ld = bpy.data.lights.new('L','AREA'); ld.energy = e; ld.shape='DISK'; ld.size = 2.0
        lo = bpy.data.objects.new('L', ld); sc.collection.objects.link(lo); lo.location = loc
        lo.rotation_euler = (Vector((0,0,1.0))-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    return sc, co

def downscale_images(limit=2048):
    for im in bpy.data.images:
        w,h = im.size
        if max(w,h) > limit:
            f = limit/max(w,h); im.scale(int(w*f), int(h*f))
def shoot(sc, co, name, loc, target, res=(720,900)):
    if SHOTS and not any(k in name for k in SHOTS): return
    co.location = loc
    co.rotation_euler = (Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    sc.render.resolution_x, sc.render.resolution_y = res
    sc.render.filepath = os.path.join(CAP, name)
    bpy.ops.render.render(write_still=True)
    print('RENDERED', name)

def build(slug):
    """slug None = Dani bare. Returns (scene, cam, fitted meshes, dani arm)."""
    sc, co = setup_scene()
    dani = imp(os.path.join(SRC,'dani_vega.glb'), 'dani_')
    for o in dani:
        if 'Icosphere' in o.name: o.hide_render = True
    dani_body = bpy.data.objects['dani_dani_vega_body']
    dani_arm = [o for o in dani if o.type=='ARMATURE' and 'hair' not in o.name][0]
    dani_prof = profile(dani_body)
    if slug is None:
        print('DANI PROFILE', {k:[round(v,3) for v in val] for k,val in dani_prof.items()})
        return sc, co, [], dani_arm
    # source body profile (Alexa ships one; Bianca shares the skeleton)
    ref = imp(os.path.join(SRC,'alexa_attire.glb'), 'ref_') if slug=='bianca' else None
    objs = imp(os.path.join(SRC, f'{slug}_attire.glb'), slug+'_')
    src_body = bpy.data.objects['ref_M_Body'] if slug=='bianca' else bpy.data.objects[slug+'_M_Body']
    src_prof = profile(src_body)
    print('SRC PROFILE', {k:[round(v,3) for v in val] for k,val in src_prof.items()})
    print('DANI PROFILE', {k:[round(v,3) for v in val] for k,val in dani_prof.items()})
    if ref:
        for o in ref: bpy.data.objects.remove(o, do_unlink=True)
    fitted = []
    for o in objs:
        if o.type != 'MESH' or 'Icosphere' in o.name:
            o.hide_render = True; continue
        if any(k in o.name for k in HIDE_SRC):
            o.hide_render = True; print('HIDE source body part', o.name); continue
        o.data.name = o.name  # avoid .001 from the reference import
        fitted.append(fit_mesh(o, slug, src_prof, dani_prof))
    # Dani's own hair off when attire hair is on
    for o in dani:
        if 'hair' in o.name and o.type=='MESH': o.hide_render = True
    transfer_weights(fitted, dani_body, dani_arm)
    bpy.context.view_layer.update()
    return sc, co, fitted, dani_arm

# Dani bare
if ONLY in (None,'bare'):
    sc, co, _, _ = build(None); downscale_images()
    shoot(sc, co, 'dani-bare.png', (0,-4.0,1.05), (0,0,0.92))
    shoot(sc, co, 'dani-bare-face.png', (0.35,-1.15,1.68), (0,0,1.62), (720,720))

for slug in [s for s in ('alexa','bianca') if ONLY in (None,s)]:
    sc, co, fitted, dani_arm = build(slug)
    if EXPORT:
        bpy.ops.object.select_all(action='DESELECT')
        dani_arm.select_set(True)
        for o in fitted: o.select_set(True)
        path = os.path.join(ROOT, f'dani_{slug}_attire_fitted.glb')
        bpy.ops.export_scene.gltf(filepath=path, export_format='GLB',
                                  use_selection=True, export_apply=False)
        print('EXPORTED', path, os.path.getsize(path), flush=True)
    downscale_images()
    shoot(sc, co, f'dani-{slug}.png', (0,-4.0,1.05), (0,0,0.92))
    shoot(sc, co, f'dani-{slug}-34.png', (-2.6,-3.0,1.35), (0,0,0.95))
    shoot(sc, co, f'dani-{slug}-face.png', (0.35,-1.15,1.68), (0,0,1.62), (720,720))
    shoot(sc, co, f'dani-{slug}-torso.png', (0.5,-1.7,1.35), (0,0,1.22), (720,720))
    shoot(sc, co, f'dani-{slug}-sleeve.png', (1.15,-1.35,1.35), (0.33,0,1.24), (720,720))
    shoot(sc, co, f'dani-{slug}-back.png', (1.8,3.2,1.3), (0,0,0.95))
print('DONE')
