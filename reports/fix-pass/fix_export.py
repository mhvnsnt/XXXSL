# XXXSL in-engine fix pass: rewire custom-shader materials into clean Principled
# graphs, normalize UDIM tile offsets, then export with the proven Lane-A settings.
# Source blends are NEVER modified: run on a working copy.
# Usage: blender -b <copy.blend> --python fix_export.py -- <config.json>
import bpy, sys, json, math, fnmatch

cfg = json.load(open(sys.argv[sys.argv.index('--') + 1]))

# ---------- preservation counts BEFORE edits ----------
def counts():
    out = {}
    for ob in bpy.data.objects:
        if ob.type == 'ARMATURE':
            out[f'ARM:{ob.name}'] = len(ob.data.bones)
        if ob.type == 'MESH' and ob.data.shape_keys:
            out[f'KEYS:{ob.name}'] = len(ob.data.shape_keys.key_blocks) - 1
    return out
print('SOURCE_COUNTS', json.dumps(counts()))

# ---------- keep selection (Lane-A method) ----------
keep = set(cfg.get('keep') or [])
if keep:
    def unexclude(lc):
        lc.exclude = False
        for ch in lc.children: unexclude(ch)
    unexclude(bpy.context.view_layer.layer_collection)
    for c in bpy.data.collections:
        c.hide_viewport = False; c.hide_render = False
    for o in bpy.data.objects:
        if o.name in keep:
            o.hide_viewport = False; o.hide_render = False
            if o.type == 'MESH' and o.data.shape_keys:
                for kb in o.data.shape_keys.key_blocks: kb.mute = False
    bpy.context.view_layer.update()
    for o in bpy.data.objects:
        try: o.select_set(False)
        except Exception: pass
    for o in bpy.data.objects:
        if o.type == 'ARMATURE' or o.name in keep:
            try: o.select_set(True)
            except Exception:
                try:
                    bpy.context.scene.collection.objects.link(o); o.select_set(True)
                except Exception as e: print('SELECT_FAIL', o.name, e)

# ---------- UDIM tile normalize ----------
def tile_normalize(mesh_name, layer_names):
    ob = bpy.data.objects.get(mesh_name)
    if ob is None or ob.type != 'MESH':
        print('TILENORM missing mesh', mesh_name); return
    me = ob.data
    for lname in layer_names:
        layer = me.uv_layers.get(lname)
        if layer is None:
            print('TILENORM missing layer', mesh_name, lname); continue
        data = layer.data
        moved = 0
        for poly in me.polygons:
            idx = poly.loop_indices
            cu = sum(data[i].uv.x for i in idx) / len(idx)
            cv = sum(data[i].uv.y for i in idx) / len(idx)
            ou, ov = math.floor(cu), math.floor(cv)
            if ou or ov:
                for i in idx:
                    data[i].uv.x -= ou; data[i].uv.y -= ov
                moved += 1
        print('TILENORM', mesh_name, lname, 'faces shifted:', moved)
    # make the normalized layer the active + render layer so exporter uses it as TEXCOORD_0 source
    if layer_names:
        me.uv_layers[layer_names[0]].active = True
        me.uv_layers.active = me.uv_layers[layer_names[0]]

for mesh_name, layers in (cfg.get('tile_normalize') or {}).items():
    tile_normalize(mesh_name, layers)

# ---------- material rewire ----------
def get_image(spec):
    if spec is None: return None
    if isinstance(spec, dict):
        path = spec['file']
        for im in bpy.data.images:
            if im.filepath == path or im.name == path.split('/')[-1]:
                return im
        return bpy.data.images.load(path)
    im = bpy.data.images.get(spec)
    if im is None:
        for cand in bpy.data.images:
            base = cand.filepath.replace('\\', '/').split('/')[-1]
            if fnmatch.fnmatch(cand.name, spec) or fnmatch.fnmatch(base, spec):
                im = cand; break
    if im is None: print('IMAGE NOT FOUND', spec)
    return im

def rewire(mat, spec):
    nt = mat.node_tree
    nt.nodes.clear()
    out = nt.nodes.new('ShaderNodeOutputMaterial'); out.location = (600, 0)
    bsdf = nt.nodes.new('ShaderNodeBsdfPrincipled'); bsdf.location = (300, 0)
    nt.links.new(bsdf.outputs['BSDF'], out.inputs['Surface'])
    bsdf.inputs['Metallic'].default_value = spec.get('metallic', 0.0)
    bsdf.inputs['Roughness'].default_value = spec.get('roughness', 0.55)
    if 'specular' in spec:
        try: bsdf.inputs['Specular IOR Level'].default_value = spec['specular']
        except Exception: pass
    uvn = None
    if spec.get('uv'):
        uvn = nt.nodes.new('ShaderNodeUVMap'); uvn.uv_map = spec['uv']; uvn.location = (-600, 0)
    def tex(spec_img, colorspace, x, y):
        if spec_img is None: return None
        im = get_image(spec_img)
        if im is None: return None
        im.colorspace_settings.name = colorspace
        n = nt.nodes.new('ShaderNodeTexImage'); n.image = im; n.location = (x, y)
        if uvn: nt.links.new(uvn.outputs['UV'], n.inputs['Vector'])
        return n
    d = tex(spec.get('diffuse'), 'sRGB', -300, 200)
    if d: nt.links.new(d.outputs['Color'], bsdf.inputs['Base Color'])
    elif 'base_color' in spec:
        bsdf.inputs['Base Color'].default_value = spec['base_color']
    if spec.get('diffuse_alpha'):
        nt.links.new(d.outputs['Alpha'], bsdf.inputs['Alpha'])
    nm = tex(spec.get('normal'), 'Non-Color', -300, -200)
    if nm:
        nrm = nt.nodes.new('ShaderNodeNormalMap'); nrm.location = (0, -200)
        nt.links.new(nm.outputs['Color'], nrm.inputs['Color'])
        nt.links.new(nrm.outputs['Normal'], bsdf.inputs['Normal'])
    rm = tex(spec.get('roughness_map'), 'Non-Color', -300, -450)
    if rm: nt.links.new(rm.outputs['Color'], bsdf.inputs['Roughness'])
    if 'alpha' in spec:
        bsdf.inputs['Alpha'].default_value = spec['alpha']
    if spec.get('blend'):
        try: mat.surface_render_method = 'BLENDED'
        except Exception: pass
        try: mat.blend_method = 'BLEND'
        except Exception: pass
    if spec.get('shadow_none'):
        try: mat.shadow_method = 'NONE'
        except Exception: pass

mats_cfg = cfg.get('materials') or {}
done = set()
for mat in bpy.data.materials:
    for pat, spec in mats_cfg.items():
        if fnmatch.fnmatch(mat.name, pat):
            rewire(mat, spec); done.add(mat.name)
            print('REWIRED', mat.name, 'via', pat)
            break
for pat in mats_cfg:
    if not any(fnmatch.fnmatch(m.name, pat) for m in bpy.data.materials):
        print('REWIRE PATTERN NO MATCH', pat)

# ---------- pose as rest (only when config asks) ----------
if cfg.get('apply_pose_as_rest'):
    for ob in bpy.data.objects:
        if ob.type == 'ARMATURE':
            bpy.context.view_layer.objects.active = ob
            bpy.ops.object.mode_set(mode='POSE')
            bpy.ops.pose.armature_apply(selected=False)
            bpy.ops.object.mode_set(mode='OBJECT')
            print('POSE_AS_REST applied on', ob.name)

if cfg.get('save_copy'):
    bpy.ops.wm.save_as_mainfile(filepath=cfg['save_copy'])
    print('SAVED_COPY', cfg['save_copy'])

# ---------- export (Lane-A settings) ----------
props = bpy.ops.export_scene.gltf.get_rna_type().properties
kw = dict(filepath=cfg['out'], export_format='GLB', export_apply=False,
          export_morph=True, export_skins=True)
if keep: kw['use_selection'] = True
if 'export_animations' in props: kw['export_animations'] = False
if 'export_animation_mode' in props: kw['export_animation_mode'] = 'ACTIONS'
if 'export_image_format' in props: kw['export_image_format'] = cfg.get('image_format', 'AUTO')
print('EXPORT_RESULT', bpy.ops.export_scene.gltf(**kw), cfg['out'])
import os
print('EXPORT_SIZE', os.path.getsize(cfg['out']))
