import bpy, os, json, gzip, math, traceback
from mathutils import Vector
from mathutils.kdtree import KDTree

HOME = os.path.expanduser('~')
LANE = os.path.join(HOME, 'workspace/xxxsl-create-lane')
GAME = os.path.join(HOME, 'workspace/xxxsl-game/siren_league_game')
OUT_GLB = os.path.join(GAME, 'models/creator_pilot_eirie.glb')
OUT_BLEND = os.path.join(LANE, 'creator_pilot_eirie.blend')
OUT_JSON = os.path.join(LANE, 'creator_pilot_manifest.json')

TEMPLATES = [
    # slug, label, body dsf filename, face dsf filename
    ('eirie', 'Eirie', None, None),
    ('arzu', 'Arzu', 'Arzu Body.dsf', 'Arzu Head.dsf'),
    ('nanami', 'Nanami', 'Nanami Body.dsf', 'Nanami Head.dsf'),
    ('anemi', 'Anemi', 'Anemi Body.dsf', 'Anemi Head.dsf'),
    ('meena', 'Meena', 'ZZ Meena Body.dsf', 'ZZ Meena Head.dsf'),
    ('mukta', 'Mukta', 'ZZ Mukta Body.dsf', 'ZZ Mukta Head.dsf'),
    ('gymbo_fantasy', 'Gymbo Fantasy FBB', 'Fantasy Female Bodybuilder Morph.dsf', None),
    ('gymbo_bodybuilder', 'Gymbo Bodybuilder', 'Female Bodybuilder Morph.dsf', None),
]

FACE_SLIDERS = [
    ('eye_size', 'Eye size', 'PHMSY200EyeSize.dsf'),
    ('eye_length', 'Eye length', 'PHMSY200EyesLength.dsf'),
    ('eye_tilt', 'Eye tilt', 'PHMSY200EyeTilt.dsf'),
    ('eye_depth', 'Eye depth', 'PHMSY200EyesDepth.dsf'),
    ('nose_width', 'Nose width', 'PHMSY200NoseWidthAll.dsf'),
    ('nose_length', 'Nose length', 'PHMSY200NoseLengthAll.dsf'),
    ('nose_tip', 'Nose tip up', 'PHMSY200NoseTipUp.dsf'),
    ('nose_bulbous', 'Nose fullness', 'PHMSY200NoseBulbous.dsf'),
    ('lip_upper', 'Upper lip size', 'PHMSY200LipSizeUpper.dsf'),
    ('lip_lower', 'Lower lip size', 'PHMSY200LipSizeLower.dsf'),
    ('mouth_size', 'Mouth size', 'PHMSY200MouthSize.dsf'),
    ('jaw_width', 'Jaw width', 'PHMSY200JawWidthAll.dsf'),
    ('jaw_narrow', 'Jaw narrow', 'PHMSY200JawNarrow.dsf'),
    ('chin_forward', 'Chin forward', 'PHMSY200ChinForward.dsf'),
    ('cheekbones', 'Cheekbones', 'PHMSY200CheekbonesHigh.dsf'),
    ('cheeks_round', 'Cheek roundness', 'PHMSY200CheeksRound.dsf'),
    ('cheeks_hollow', 'Cheek hollow', 'PHMSY200CheeksHollow.dsf'),
    ('brow_heavy', 'Brow heavy', 'PHMSY200BrowHeavy.dsf'),
    ('brow_lower', 'Brow lower', 'PHMSY200BrowLower.dsf'),
    ('forehead', 'Forehead roundness', 'PHMSY200ForeheadRounded.dsf'),
    ('head_width', 'Head width', 'PHMSY200HeadWidth.dsf'),
    ('face_shape_1', 'Face shape 1', 'PHMSY200FullFaceShape01.dsf'),
    ('face_shape_2', 'Face shape 2', 'PHMSY200FullFaceShape02.dsf'),
    ('face_shape_3', 'Face shape 3', 'PHMSY200FullFaceShape03.dsf'),
    ('face_shape_4', 'Face shape 4', 'PHMSY200FullFaceShape04.dsf'),
    ('face_shape_5', 'Face shape 5', 'PHMSY200FullFaceShape05.dsf'),
]

BODY_SLIDERS = [
    ('body_thicker', 'Body thickness', 'FBMSY200BodyThicker.dsf'),
    ('breast_size', 'Breast size', 'PBMSY200BreastSize.dsf'),
    ('breasts_huge', 'Breast volume', 'PBMSY200BreastsHuge.dsf'),
    ('breasts_perk', 'Breast perk', 'PBMSY200BreastsPerk.dsf'),
    ('glutes_size', 'Glute size', 'PBMSY200GlutesSize.dsf'),
    ('glutes_fat', 'Glute fullness', 'PBMSY200GlutesFat.dsf'),
    ('hips_size', 'Hip size', 'PBMSY200HipsSize.dsf'),
    ('waist_sides', 'Waist width', 'PBMSY200WaistWidthSides.dsf'),
    ('waist_depth', 'Waist depth', 'PBMSY200WaistWidthFrontBack.dsf'),
    ('belly_curve', 'Belly curve', 'PBMSY200BellyCurve.dsf'),
    ('thigh_thickness', 'Thigh thickness', 'PBMSY200ThighsThickness.dsf'),
    ('thigh_muscle', 'Thigh muscle', 'PBMSY200ThighMuscles.dsf'),
    ('upper_arm_size', 'Upper arm size', 'PBMSY200ArmsUpperSize.dsf'),
    ('biceps', 'Biceps', 'PBMSY200Biceps.dsf'),
    ('shoulder_width', 'Shoulder width', 'PBMSY200ShouldersWidth.dsf'),
    ('chest_width', 'Chest width', 'PBMSY200ChestWidth.dsf'),
    ('calf_muscle', 'Calf muscle', 'PBMSY200CalfMuscles.dsf'),
    ('leg_length', 'Leg length', 'PBMSY200LegsLength.dsf'),
    ('torso_length', 'Torso length', 'PBMSY200TorsoLength.dsf'),
    ('neck_width', 'Neck width', 'PHMSY200NeckWidth.dsf'),
    ('abs', 'Abdominal definition', 'PBMSY200AbdominalMuscles01.dsf'),
    ('love_handles', 'Love handles', 'PBMSY200LoveHandles.dsf'),
]

log = {'morphs': [], 'errors': []}

def find_file(root, filename):
    hits = []
    for dirpath, _dirs, files in os.walk(root):
        if filename in files:
            hits.append(os.path.join(dirpath, filename))
    if not hits:
        raise FileNotFoundError(filename + ' under ' + root)
    hits.sort(key=len)
    return hits[0]

def load_daz(path):
    with open(path, 'rb') as f:
        raw = f.read()
    if raw[:2] == b'\x1f\x8b':
        raw = gzip.decompress(raw)
    return json.loads(raw.decode('utf-8', 'replace'))

def add_dsf_morph(body, key_name, path):
    doc = load_daz(path)
    deltas = []
    for mod in doc.get('modifier_library', []):
        vals = mod.get('morph', {}).get('deltas', {}).get('values', [])
        if vals:
            deltas = vals
            break
    if not deltas:
        raise RuntimeError('No morph deltas in ' + path)
    if body.data.shape_keys and key_name in body.data.shape_keys.key_blocks:
        kb = body.data.shape_keys.key_blocks[key_name]
    else:
        kb = body.shape_key_add(name=key_name, from_mix=False)
    basis = body.data.shape_keys.key_blocks['Basis']
    for d in deltas:
        vn = int(d[0])
        if vn < 0 or vn >= len(basis.data):
            continue
        b = basis.data[vn].co
        kb.data[vn].co = (b.x + d[1] * 0.01, b.y - d[3] * 0.01, b.z + d[2] * 0.01)
    kb.value = 0.0
    kb.slider_min = -0.5
    kb.slider_max = 1.0
    log['morphs'].append({'key': key_name, 'source': path, 'deltas': len(deltas)})
    print('CREATOR MORPH', key_name, len(deltas), path, flush=True)
    return kb

try:
    bpy.ops.wm.open_mainfile(filepath=os.path.join(HOME, 'workspace/xxxsl-eirie-build/build-out/eirie_fixed.blend'))
    bpy.ops.preferences.addon_enable(module='import_daz')
    from import_daz.settings import GS
    GS.contentDirs = [os.path.join(HOME, 'workspace/xxxsl-eirie-build/daz-lib'),
                      os.path.join(HOME, 'workspace/xxxsl-eirie-build/eirie-lib')]
    GS.materialMethod = 'BSDF'

    body = None
    for ob in bpy.context.scene.objects:
        if ob.type == 'MESH' and len(ob.data.vertices) == 16556:
            body = ob
            break
    if body is None:
        raise RuntimeError('Genesis body mesh not found')
    body.name = 'CreatorPilot_Body'
    body.data.name = 'CreatorPilot_BodyMesh'

    # Rename Eirie's authored morphs to stable creator keys.
    for kb in body.data.shape_keys.key_blocks:
        if 'Eirie Kimotahla Body Morph' in kb.name:
            kb.name = 'tpl_body_eirie'
            kb.value = 1.0
        elif 'Eirie Kimotahla Head Morph' in kb.name:
            kb.name = 'tpl_face_eirie'
            kb.value = 1.0

    # Import held Genesis eyelashes + Toulouse hair from Starter Essentials.
    for rel in ['People/Genesis 8 Female/Anatomy/Genesis 8 Female Eyelashes.duf',
                'People/Genesis 8 Female/Hair/Toulouse Hair/Toulouse Hair.duf']:
        p = os.path.join(GS.contentDirs[0], rel)
        res = bpy.ops.daz.easy_import_daz(directory=os.path.dirname(p),
                                          files=[{'name': os.path.basename(p)}],
                                          fitMeshes='MORPHED')
        print('CREATOR IMPORT', rel, res, flush=True)

    hair = None
    lashes = None
    for ob in bpy.context.scene.objects:
        if ob.type != 'MESH':
            continue
        if 'Toulouse Hair' in ob.name:
            hair = ob
            ob.name = 'CreatorPilot_Hair_Toulouse'
        elif 'Eyelashes' in ob.name:
            lashes = ob
            ob.name = 'CreatorPilot_Eyelashes'
        for mod in list(ob.modifiers):
            if mod.type == 'SUBSURF':
                ob.modifiers.remove(mod)
    if hair is None or lashes is None:
        raise RuntimeError('Hair/lashes import failed hair=%r lashes=%r' % (hair, lashes))

    g8root = os.path.join(HOME, 'workspace/xxxsl-g8build')
    syroot = os.path.join(LANE, 'sy200')
    for slug, _label, body_file, face_file in TEMPLATES:
        if body_file:
            add_dsf_morph(body, 'tpl_body_' + slug, find_file(g8root, body_file))
        if face_file:
            add_dsf_morph(body, 'tpl_face_' + slug, find_file(g8root, face_file))
    for key, _label, filename in FACE_SLIDERS:
        add_dsf_morph(body, 'face_' + key, find_file(syroot, filename))
    for key, _label, filename in BODY_SLIDERS:
        add_dsf_morph(body, 'body_' + key, find_file(syroot, filename))

    # Transfer template + face morph deltas to hair and lashes by nearest
    # body vertex, so wearables conform when templates/sliders change.
    basis = body.data.shape_keys.key_blocks['Basis']
    kd = KDTree(len(basis.data))
    for i, v in enumerate(basis.data):
        kd.insert(v.co, i)
    kd.balance()
    transfer_keys = []
    for kb in body.data.shape_keys.key_blocks:
        if kb.name.startswith('tpl_') or kb.name.startswith('face_') or kb.name == 'body_neck_width':
            transfer_keys.append(kb.name)
    for wearable in (hair, lashes):
        if not wearable.data.shape_keys:
            wearable.shape_key_add(name='Basis', from_mix=False)
        wbasis = wearable.data.shape_keys.key_blocks['Basis']
        nearest = []
        for v in wbasis.data:
            _co, idx, _dist = kd.find(v.co)
            nearest.append(idx)
        for key_name in transfer_keys:
            src = body.data.shape_keys.key_blocks[key_name]
            if key_name in wearable.data.shape_keys.key_blocks:
                dst = wearable.data.shape_keys.key_blocks[key_name]
            else:
                dst = wearable.shape_key_add(name=key_name, from_mix=False)
            for wi, bi in enumerate(nearest):
                delta = src.data[bi].co - basis.data[bi].co
                dst.data[wi].co = wbasis.data[wi].co + delta
            dst.value = 1.0 if key_name in ('tpl_body_eirie', 'tpl_face_eirie') else 0.0
            dst.slider_min = -0.5
            dst.slider_max = 1.0
        print('CREATOR TRANSFER', wearable.name, len(transfer_keys), 'keys', flush=True)

    # Bind hair/lash diffuse+alpha. Diffeomorphic BSDF import leaves these
    # materials untextured (white in-engine, caught by the visual gate
    # 2026-12-10); the DAZ diffuse and transparency maps are pre-combined
    # into RGBA textures under lane/textures/.
    def bind_alpha_material(mat, image_path, roughness=0.55):
        img = bpy.data.images.load(image_path)
        mat.use_nodes = True
        nodes = mat.node_tree.nodes
        links = mat.node_tree.links
        nodes.clear()
        out_node = nodes.new('ShaderNodeOutputMaterial')
        bsdf = nodes.new('ShaderNodeBsdfPrincipled')
        tex = nodes.new('ShaderNodeTexImage')
        tex.image = img
        links.new(tex.outputs['Color'], bsdf.inputs['Base Color'])
        links.new(tex.outputs['Alpha'], bsdf.inputs['Alpha'])
        links.new(bsdf.outputs['BSDF'], out_node.inputs['Surface'])
        bsdf.inputs['Roughness'].default_value = roughness
        bsdf.inputs['Metallic'].default_value = 0.0
        if hasattr(mat, 'surface_render_method'):
            mat.surface_render_method = 'DITHERED'
        if hasattr(mat, 'blend_method'):
            mat.blend_method = 'HASHED'
        mat.use_backface_culling = False
        print('CREATOR BOUND', mat.name, image_path, flush=True)

    tex_dir = os.path.join(LANE, 'textures')
    for slot in hair.material_slots:
        if not slot.material:
            continue
        if slot.material.name.startswith('Hair'):
            bind_alpha_material(slot.material, os.path.join(tex_dir, 'toulouse_strands_rgba.png'))
        elif slot.material.name.startswith('Base'):
            bind_alpha_material(slot.material, os.path.join(tex_dir, 'toulouse_base_rgba.png'))
    for slot in lashes.material_slots:
        if slot.material and slot.material.name.startswith('Eyelashes'):
            bind_alpha_material(slot.material, os.path.join(tex_dir, 'g8f_eyelashes_rgba.png'), roughness=0.4)

    # Stable object/material names for the Godot screen.
    for ob in (body, hair, lashes):
        for slot in ob.material_slots:
            if slot.material:
                print('CREATOR MATERIAL', ob.name, slot.material.name, flush=True)

    bpy.ops.object.select_all(action='DESELECT')
    for ob in bpy.context.scene.objects:
        if ob.type in ('MESH', 'ARMATURE'):
            ob.select_set(True)
    bpy.ops.wm.save_as_mainfile(filepath=OUT_BLEND)
    bpy.ops.export_scene.gltf(filepath=OUT_GLB, export_format='GLB',
                              use_selection=True, export_apply=False,
                              export_morph=True, export_skins=True,
                              export_def_bones=False)
    log['glb'] = OUT_GLB
    log['glb_bytes'] = os.path.getsize(OUT_GLB)
    log['body_keys'] = [kb.name for kb in body.data.shape_keys.key_blocks]
    log['hair_keys'] = [kb.name for kb in hair.data.shape_keys.key_blocks]
    log['lash_keys'] = [kb.name for kb in lashes.data.shape_keys.key_blocks]
    print('CREATOR GLB', OUT_GLB, log['glb_bytes'], flush=True)
except Exception as e:
    log['errors'].append({'error': str(e), 'trace': traceback.format_exc()})
    traceback.print_exc()
finally:
    with open(OUT_JSON, 'w') as f:
        json.dump(log, f, indent=1)
print('CREATOR BUILD END errors=', len(log['errors']), flush=True)
