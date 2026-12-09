# laura_prep.py — repair for the Khronos exporter's UDIM face-drop on Laura.
# Mechanism (isolated 2026-12-09): when images are embedded, the exporter
# splits a material that uses a UDIM image into per-tile materials and drops
# faces in the process (Body: 47,755 -> 37,536 tris; losses in tile 1001 and
# part of 1003). Fix: do the tile split OURSELVES in the working copy — one
# Principled material per UDIM tile with that tile's single image, faces
# reassigned by UVMap tile. Geometry, shape keys and vertex groups untouched;
# only material indices change. Source blend is never modified.
# Usage: blender -b work_laura.blend --python laura_prep.py -- <out.blend>
import bpy, sys, math, os

out_path = sys.argv[sys.argv.index('--') + 1]
TEXDIR = '/home/hatch/workspace/xxxsl-wiring/signing-staging/laura/textures'

ob = [o for o in bpy.data.objects if o.type == 'MESH'
      and any(m and m.name == 'Body' for m in o.data.materials)][0]
me = ob.data
layer = me.uv_layers['UVMap']

# per-tile materials
tile_mats = {}
for tile in (1001, 1002, 1003, 1004):
    name = f'BodyT{tile}'
    mat = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    out = nt.nodes.new('ShaderNodeOutputMaterial')
    bsdf = nt.nodes.new('ShaderNodeBsdfPrincipled')
    tex = nt.nodes.new('ShaderNodeTexImage')
    uvn = nt.nodes.new('ShaderNodeUVMap')
    uvn.uv_map = 'UVMap'
    img_path = os.path.join(TEXDIR, f'Body.{tile}.png')
    img = bpy.data.images.get(f'Body.{tile}.png') or bpy.data.images.load(img_path)
    tex.image = img
    tex.extension = 'REPEAT'
    nt.links.new(uvn.outputs['UV'], tex.inputs['Vector'])
    nt.links.new(tex.outputs['Color'], bsdf.inputs['Base Color'])
    bsdf.inputs['Roughness'].default_value = 0.55
    nt.links.new(bsdf.outputs['BSDF'], out.inputs['Surface'])
    tile_mats[tile] = mat

# append slots
slot_of = {}
for tile, mat in tile_mats.items():
    me.materials.append(mat)
    slot_of[tile] = len(me.materials) - 1
print('PREP tile slots:', slot_of)

moved = 0
for poly in me.polygons:
    if poly.material_index != 0:
        continue
    uvs = [layer.data[i].uv for i in poly.loop_indices]
    cu = sum(u.x for u in uvs) / len(uvs)
    cv = sum(u.y for u in uvs) / len(uvs)
    tile = 1001 + math.floor(cu) + 10 * math.floor(cv)
    if tile in slot_of:
        poly.material_index = slot_of[tile]
        moved += 1
    else:
        print('PREP face outside known tiles:', tile)
print('PREP faces reassigned:', moved)
bpy.ops.wm.save_as_mainfile(filepath=out_path)
print('PREP SAVED', out_path, os.path.getsize(out_path))
