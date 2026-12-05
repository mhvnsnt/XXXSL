# Export one league model to GLB for the 3D Route Battle demo.
# Usage: blender -b <blend> --python export_model.py -- <laura|karlach> <out.glb>
# Works on the in-memory copy only; the source .blend is never saved.
import bpy, sys, os, math
import numpy as np

argv = sys.argv[sys.argv.index('--') + 1:]
WHO, OUT = argv[0], argv[1]
BAKE_RES = 512        # per-material bake size (non-UDIM)
TILE_RES = 512        # per-tile bake size for UDIM meshes -> 1024 atlas
TILES = [(0, 0), (1, 0), (0, 1), (1, 1)]

CFG = {
    'laura': dict(
        armature='Rig_2.0',
        keep={'Body', 'ProceduralEye', 'Eyeborwns', 'Eyelashes', 'Hair', 'Mouth',
              'Tongue', 'L.Top', 'L.Pants', 'L.Socks', 'L.Bracelet', 'LA..Shoes'},
        manual_mats={'Hair'},          # rebuilt by hand (alpha hair)
        hair_parent=None,
    ),
    'karlach': dict(
        armature='Karlach',
        keep={'Karlach Mesh', 'Karlach Horns', 'Karlach Hair Mesh', 'Karlarch Scalp',
              'Karlach Eyelashes', 'Karlach Barbarian Top', 'Karlach Barbarian Pants',
              'Karlach Barbarian Boots', 'Karlach Barbarian Gloves',
              'Karlach Barbarian Arms'},
        manual_mats={'DaniHairShader-2', 'DaniHairShader-3'},
        hair_parent=('Karlach Hair Mesh', 'Karlach Hair'),  # mesh, its armature to fold away
        bone_parent={'Karlach Horns': 'head'},              # unskinned pieces ride the head bone
        # Her layered Diffeomorphic-style skin shader evaluates to BLACK through
        # the diffuse bake, so body slots take the maker's own diffuse maps
        # directly (loaded from the blend's textures/ folder, no baking).
        direct_mats={
            'BODY---torso': 'KarlachTorso_D.png',
            'BODY---torso.001': 'KarlachTorso_D.png',
            'BODY---arms': 'KarlachArms_D.png',
            'BODY---legs': 'KarlachLegs_D.png',
            'FACE': 'KarlachHead_D.png',
            'FACE.001': 'KarlachHead_D.png',
            'FACE.002': 'KarlachHead_D.png',
            'BODY---Tail': 'KarlachTail_D.png',
            'Irises-3': 'KarlachEyes_D.png',
            'Pupils-3': 'KarlachEyes_D.png',
            'Sclera-3': 'KarlachEyes_D.png',
            'EyeSocket-3': 'KarlachEyes_D.png',
            'EyeMoisture-4': 'KarlachEyes_D.png',
            'GENS---torso.anus': 'KarlachTorso_D.png',
            'GENS---torso_Vag': 'KarlachTorso_D.png',
        },
        # No Cycles bake at all for Karlach: the bake phase OOMs on her 4K-6K
        # layered maps and her skin shader bakes black anyway. Outfit slots take
        # their own _D diffuse straight from their node trees (auto_direct);
        # tiny hidden slots get flat colours.
        no_bake=True,
        auto_direct=True,
        flat_mats={
            'FACE---teeth': (0.92, 0.90, 0.84),
            'FACE---mouth': (0.30, 0.10, 0.10),
            'Fingernails-3.001': (0.12, 0.06, 0.09),
            'Toenails-3.001': (0.12, 0.06, 0.09),
            'Pubes': (0.05, 0.03, 0.03),
        },
    ),
}[WHO]

def log(*a):
    print('[EXPORT]', *a, flush=True)

def find_color_image(mat):
    """Largest TEX_IMAGE in the material = best guess for its colour map."""
    best, best_area = None, -1
    for n in mat.node_tree.nodes:
        if n.type == 'TEX_IMAGE' and n.image:
            try:
                area = n.image.size[0] * n.image.size[1]
            except Exception:
                area = 0
            if area > best_area:
                best, best_area = n.image, area
    return best

def find_diffuse_image(mat):
    """Prefer a TEX_IMAGE whose file follows the maker's _D diffuse naming."""
    best, best_key = None, None
    for n in mat.node_tree.nodes:
        if n.type == 'TEX_IMAGE' and n.image:
            base = os.path.basename(bpy.path.abspath(n.image.filepath)).lower() if n.image.filepath else ''
            is_d = ('_d.' in base) or ('.d.' in base) or base.endswith('_d.png')
            try:
                area = n.image.size[0] * n.image.size[1]
            except Exception:
                area = 0
            key = (1 if is_d else 0, area)
            if best_key is None or key > best_key:
                best, best_key = n.image, key
    return best

# ---------- 1. prune scene ----------
keep_names = {n.strip() for n in CFG['keep']} | {CFG['armature'].strip()}
for ob in list(bpy.data.objects):
    if ob.name.strip() not in keep_names:
        bpy.data.objects.remove(ob, do_unlink=True)
log('kept objects:', sorted(o.name for o in bpy.data.objects))

arm = bpy.data.objects[CFG['armature']]
arm.data.pose_position = 'REST'
for pb in arm.pose.bones:
    pb.rotation_mode = 'QUATERNION'
    pb.rotation_quaternion = (1, 0, 0, 0)
    pb.rotation_euler = (0, 0, 0)
    pb.location = (0, 0, 0)
    pb.scale = (1, 1, 1)

# Karlach: hair + horns ride the head bone. Bone-PARENTING them double-applies
# the bone transform in the glTF export (attachments landed ~1.9 m in front of
# her head), so instead skin them 100% to the head bone of the main armature.
def skin_to_bone(ob, bone_name):
    if not ob or ob.type != 'MESH':
        return
    if ob.parent:
        mw = ob.matrix_world.copy()
        ob.parent = None
        ob.matrix_world = mw
    for m in list(ob.modifiers):
        if m.type == 'ARMATURE':
            ob.modifiers.remove(m)
    for vg in list(ob.vertex_groups):
        ob.vertex_groups.remove(vg)
    vg = ob.vertex_groups.new(name=bone_name)
    vg.add(list(range(len(ob.data.vertices))), 1.0, 'REPLACE')
    mod = ob.modifiers.new('LeagueArm', 'ARMATURE')
    mod.object = arm
    log('skinned to bone', ob.name, '->', bone_name)

_head = None
for b in arm.data.bones:
    if b.name.lower() == 'head':
        _head = b.name
        break
if CFG['hair_parent'] and _head:
    skin_to_bone(bpy.data.objects.get(CFG['hair_parent'][0]), _head)
    ha = bpy.data.objects.get(CFG['hair_parent'][1])
    if ha:
        bpy.data.objects.remove(ha, do_unlink=True)
for mesh_name, bone_name in (CFG.get('bone_parent') or {}).items():
    skin_to_bone(bpy.data.objects.get(mesh_name), bone_name)

# force everything kept visible everywhere (author files often hide bodies in viewport)
def unhide_collections(lc):
    lc.exclude = False
    lc.hide_viewport = False
    for ch in lc.children:
        unhide_collections(ch)
for lc in bpy.context.view_layer.layer_collection.children:
    unhide_collections(lc)
for c in bpy.data.collections:
    c.hide_viewport = False
    c.hide_render = False
for ob in bpy.data.objects:
    ob.hide_viewport = False
    ob.hide_render = False
    ob.hide_set(False)

# Blender 4.0's glTF exporter silently drops meshes that are OBJECT-parented to
# an armature (hit on these 4.5/5.x-authored files). Unparent skinned meshes,
# keeping world transforms — skinning binds through the modifier, not the parent.
# (Bone-parented attachments like hair/horns export fine and are left alone.)
bpy.context.view_layer.update()
for ob in bpy.data.objects:
    if ob.type == 'MESH' and ob.parent is not None and ob.parent_type == 'OBJECT':
        mw = ob.matrix_world.copy()
        ob.parent = None
        ob.matrix_world = mw
        log('unparented', ob.name)

meshes = [o for o in bpy.data.objects if o.type == 'MESH']
for ob in meshes:
    for m in ob.modifiers:
        if m.type == 'SUBSURF':
            m.render_levels = min(m.render_levels, 1)
            m.levels = min(m.levels, 1)

# ---------- memory diet: purge orphans, shrink every source image ----------
for _ in range(3):
    bpy.ops.outliner.orphans_purge(do_local_ids=True, do_linked_ids=True, do_recursive=True)
used_imgs = set()
for ob in meshes:
    for ms in ob.material_slots:
        if ms.material and ms.material.use_nodes:
            for n in ms.material.node_tree.nodes:
                if n.type == 'TEX_IMAGE' and n.image:
                    used_imgs.add(n.image.name)
for im in list(bpy.data.images):
    if im.name not in used_imgs:
        bpy.data.images.remove(im)
        continue
    try:
        w, h = im.size
        if max(w, h) > 1024:
            im.scale(int(w * 1024 / max(w, h)), int(h * 1024 / max(w, h)))
    except Exception as e:
        log('image scale skipped', im.name, e)
log('memory diet done; images kept:', len(bpy.data.images))

# ---------- 2. UDIM detection (UV coords outside 0..1) ----------
def uv_span(ob):
    mx = my = 0.0
    for layer in ob.data.uv_layers:
        for uv in layer.data:
            mx = max(mx, abs(uv.uv.x)); my = max(my, abs(uv.uv.y))
    return mx, my

udim_meshes = set()
for ob in meshes:
    sx, sy = uv_span(ob)
    if sx > 1.01 or sy > 1.01:
        udim_meshes.add(ob.name)
log('UDIM meshes:', udim_meshes)

# a material counts as "tiled" if any UDIM mesh uses it
tiled_mats = set()
for ob in meshes:
    if ob.name in udim_meshes:
        for ms in ob.material_slots:
            if ms.material:
                tiled_mats.add(ms.material.name)

# ---------- 3. bake diffuse colour (per-tile passes for UDIM materials) ----------
scene = bpy.context.scene
scene.render.engine = 'CYCLES'
scene.cycles.samples = 4
scene.cycles.use_denoising = False
scene.render.bake.use_pass_direct = False
scene.render.bake.use_pass_indirect = False
scene.render.bake.use_pass_color = True
scene.render.bake.margin = 16

workdir = os.path.dirname(os.path.abspath(OUT))
texdir = os.path.join(workdir, WHO + '_baked')
os.makedirs(texdir, exist_ok=True)

# mat name -> {'node': node, 'tiled': bool, 'imgs': {(tx,ty): image} or {'single': image}}
DIRECT_MATS = CFG.get('direct_mats') or {}
FLAT_MATS = CFG.get('flat_mats') or {}
bake_info = {}
for ob in meshes:
    for ms in ob.material_slots:
        mat = ms.material
        if not mat or not mat.use_nodes or mat.name in CFG['manual_mats'] or mat.name in DIRECT_MATS \
                or mat.name in FLAT_MATS or CFG.get('no_bake'):
            continue
        if mat.name in bake_info:
            continue
        node = mat.node_tree.nodes.new('ShaderNodeTexImage')
        node.select = True
        mat.node_tree.nodes.active = node
        bake_info[mat.name] = {'node': node, 'tiled': mat.name in tiled_mats, 'imgs': {}}
log('bake materials:', {k: v['tiled'] for k, v in bake_info.items()})

def new_img(name, res):
    return bpy.data.images.new(name, width=res, height=res, alpha=False)

def shift_uvs(ob, dx, dy):
    for layer in ob.data.uv_layers:
        for uv in layer.data:
            uv.uv.x += dx; uv.uv.y += dy

udim_list = [o for o in meshes if o.name in udim_meshes]
plain_list = [o for o in meshes if o.name not in udim_meshes]

for (tx, ty) in (TILES if bake_info else []):
    # assign this pass's target images
    for name, info in bake_info.items():
        if info['tiled']:
            img = new_img(f'BAKE_{WHO}_{name}_{tx}_{ty}', TILE_RES)
            info['imgs'][(tx, ty)] = img
            info['node'].image = img
        elif (tx, ty) == (0, 0):
            img = new_img(f'BAKE_{WHO}_{name}', BAKE_RES)
            info['imgs']['single'] = img
            info['node'].image = img
    # shift UDIM UVs so this tile sits in 0..1
    for ob in udim_list:
        shift_uvs(ob, -tx, -ty)
    bpy.ops.object.select_all(action='DESELECT')
    sel = udim_list + (plain_list if (tx, ty) == (0, 0) else [])
    for ob in sel:
        ob.select_set(True)
    bpy.context.view_layer.objects.active = sel[0]
    bpy.ops.object.bake(type='DIFFUSE')
    for ob in udim_list:
        shift_uvs(ob, tx, ty)
    log('bake pass tile', tx, ty, 'done')

# ---------- 4. UDIM: merge tiles into a 2x2 atlas + remap UVs ----------
def image_pixels(img):
    w, h = img.size
    buf = np.empty(w * h * 4, dtype=np.float32)
    img.pixels.foreach_get(buf)
    return buf.reshape(h, w, 4)

def set_image_pixels(img, arr):
    img.pixels.foreach_set(arr.reshape(-1).astype(np.float32))
    img.update()

final_images = {}   # mat name -> image to wire into the rebuilt material
for name, info in bake_info.items():
    if not info['tiled']:
        img = info['imgs']['single']
        path = os.path.join(texdir, f'{name}.png')
        img.filepath_raw = path
        img.file_format = 'PNG'
        img.save()
        final_images[name] = img
        continue
    atlas = np.zeros((TILE_RES * 2, TILE_RES * 2, 4), dtype=np.float32)
    atlas[..., 3] = 1.0
    for (tx, ty), img in info['imgs'].items():
        atlas[ty * TILE_RES:(ty + 1) * TILE_RES, tx * TILE_RES:(tx + 1) * TILE_RES] = image_pixels(img)
    atlas_img = bpy.data.images.new(f'ATLAS_{WHO}_{name}', width=TILE_RES * 2,
                                    height=TILE_RES * 2, alpha=False)
    set_image_pixels(atlas_img, atlas)
    path = os.path.join(texdir, f'{name}_atlas.png')
    atlas_img.filepath_raw = path
    atlas_img.file_format = 'PNG'
    atlas_img.save()
    final_images[name] = atlas_img
    log('atlas built for', name)

def slot_mat_name(ob, idx):
    if idx < len(ob.data.materials) and ob.data.materials[idx]:
        return ob.data.materials[idx].name
    return None

for ob in udim_list:
    direct_slots = {i for i in range(len(ob.data.materials))
                    if slot_mat_name(ob, i) in DIRECT_MATS}
    for layer in ob.data.uv_layers:
        if not direct_slots:
            loop_ids = None
        else:
            loop_ids = set()
            for poly in ob.data.polygons:
                if poly.material_index not in direct_slots:
                    loop_ids.update(range(poly.loop_start, poly.loop_start + poly.loop_total))
        for li, uv in enumerate(layer.data):
            if loop_ids is not None and li not in loop_ids:
                continue    # direct-diffuse slot: handled below, not atlased
            u, v = uv.uv.x, uv.uv.y
            tx = min(max(math.floor(u), 0), 1)
            ty = min(max(math.floor(v), 0), 1)
            uv.uv.x = (u - math.floor(u) + tx) / 2.0
            uv.uv.y = (v - math.floor(v) + ty) / 2.0
    log('UVs remapped for', ob.name)

# direct-diffuse slots: fold each slot's UDIM tile offset back to 0..1
if DIRECT_MATS:
    for ob in meshes:
        for layer in ob.data.uv_layers:
            for si in range(len(ob.data.materials)):
                if slot_mat_name(ob, si) not in DIRECT_MATS:
                    continue
                loops = []
                for poly in ob.data.polygons:
                    if poly.material_index == si:
                        loops.extend(range(poly.loop_start, poly.loop_start + poly.loop_total))
                if not loops:
                    continue
                ou = round(min(layer.data[li].uv.x for li in loops))
                ov = round(min(layer.data[li].uv.y for li in loops))
                for li in loops:
                    layer.data[li].uv.x -= ou
                    layer.data[li].uv.y -= ov
                log('direct UV fold', ob.name, slot_mat_name(ob, si), 'offset', ou, ov)

# ---------- 5. rebuild simple PBR materials ----------
def principled(mat_name, color_img, use_alpha=False):
    m = bpy.data.materials.new(mat_name)
    m.use_nodes = True
    nt = m.node_tree
    bsdf = nt.nodes.get('Principled BSDF')
    if color_img:
        tex = nt.nodes.new('ShaderNodeTexImage')
        tex.image = color_img
        nt.links.new(tex.outputs['Color'], bsdf.inputs['Base Color'])
        if use_alpha:
            nt.links.new(tex.outputs['Alpha'], bsdf.inputs['Alpha'])
            m.blend_method = 'CLIP'
            m.alpha_threshold = 0.35
    bsdf.inputs['Roughness'].default_value = 0.85
    return m

direct_images = {}
def direct_image(fname):
    if fname in direct_images:
        return direct_images[fname]
    path = os.path.join(os.path.dirname(bpy.data.filepath), 'textures', fname)
    img = bpy.data.images.load(path, check_existing=False)
    img.filepath = path
    w, h = img.size
    if max(w, h) > 1024:
        img.scale(int(w * 1024 / max(w, h)), int(h * 1024 / max(w, h)))
    direct_images[fname] = img
    return img

for ob in meshes:
    for ms in ob.material_slots:
        old = ms.material
        if not old:
            continue
        if old.name in DIRECT_MATS:
            ms.material = principled(f'GLB_{old.name}', direct_image(DIRECT_MATS[old.name]))
        elif old.name in FLAT_MATS:
            m = principled(f'GLB_{old.name}', None)
            m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (*FLAT_MATS[old.name], 1.0)
            ms.material = m
        elif old.name in CFG['manual_mats']:
            src = find_color_image(old)
            if src:
                w, h = src.size
                if max(w, h) > 1024:
                    src.scale(int(w * 1024 / max(w, h)), int(h * 1024 / max(w, h)))
            ms.material = principled(f'GLB_{old.name}', src, use_alpha=True)
        elif CFG.get('auto_direct'):
            src = find_diffuse_image(old)
            if src:
                w, h = src.size
                if max(w, h) > 1024:
                    src.scale(int(w * 1024 / max(w, h)), int(h * 1024 / max(w, h)))
            low = old.name.lower()
            ms.material = principled(f'GLB_{old.name}', src,
                                     use_alpha=('eyelash' in low or 'hair' in low))
        elif old.name in final_images:
            ms.material = principled(f'GLB_{old.name}', final_images[old.name])
log('materials rebuilt')

# ---------- 6. export ----------
props = bpy.ops.export_scene.gltf.get_rna_type().properties
kw = dict(filepath=OUT, export_format='GLB', export_animations=False,
          export_skins=True, export_image_format='AUTO', export_yup=True)
for k, v in [('export_morph', False), ('export_def_bones', True),
             ('export_rest_position_armature', True), ('export_apply', False),
             ('export_lights', False), ('export_cameras', False)]:
    if k in props:
        kw[k] = v
bpy.ops.export_scene.gltf(**kw)
log('EXPORTED', OUT, os.path.getsize(OUT))
import mathutils
mn = [1e9] * 3; mx = [-1e9] * 3
for ob in meshes:
    for c in ob.bound_box:
        w = ob.matrix_world @ mathutils.Vector(c)
        for i in range(3):
            mn[i] = min(mn[i], w[i]); mx[i] = max(mx[i], w[i])
log('HEIGHT', round(mx[2] - mn[2], 3), 'FOOT_Z', round(mn[2], 3))
log('BONES', [b.name for b in arm.data.bones][:100])
