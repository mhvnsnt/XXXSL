# Bake Midna's procedural Tiny-Eye sclera shader to a diffuse texture.
# The sclera group shader paints sclera+iris+pupil procedurally (UVMap/Gradient
# layers). Bake DIFFUSE COLOR (albedo only, no lighting) into the 'UVMap'
# layout so the standard Principled rewire can carry her real eye diffuse.
# Runs on the original blend; the blend is NEVER saved.
import bpy

OUT = '/home/hatch/workspace/xxxsl-wiring/fix-pass/work/midna_eyes_baked.png'

img = bpy.data.images.new('Eyes_Baked', 512, 512, alpha=False)
img.filepath = OUT
throw = bpy.data.images.new('Bake_Throwaway', 64, 64, alpha=False)

# SEPARATE bake targets per material: the two eye materials belong to meshes
# with different UV layouts; sharing one image overlays the layouts and the
# iris disc's near-black island lands on the ball's front.
targets = {}
for mname, target_img in [('Tiny Sclera 1.3 (Style Red).001', img),
                          ('Tiny Iris 1.3 (Style Red).001', throw)]:
    mat = bpy.data.materials[mname]
    nt = mat.node_tree
    node = nt.nodes.new('ShaderNodeTexImage')
    node.image = target_img
    node.name = 'BAKE_TARGET'
    nt.nodes.active = node
    targets[mname] = node
    print('BAKE target set on', mname)

scene = bpy.context.scene
scene.render.engine = 'CYCLES'
scene.cycles.samples = 4
scene.cycles.device = 'CPU'
bake = scene.render.bake
bake.use_pass_direct = False
bake.use_pass_indirect = False
bake.use_pass_color = True
bake.margin = 16

for obname in ['Midna-TinyEye.L']:
    ob = bpy.data.objects[obname]
    ob.hide_render = False
    ob.hide_viewport = False
    # bake into the UVMap layer
    uv = ob.data.uv_layers.get('UVMap')
    if uv: uv.active_render = True
    for o in bpy.data.objects:
        try: o.select_set(False)
        except Exception: pass
    ob.select_set(True)
    bpy.context.view_layer.objects.active = ob
    print('BAKING', obname)
    bpy.ops.object.bake(type='DIFFUSE')
    print('BAKED', obname)

img.filepath_raw = OUT
img.file_format = 'PNG'
img.save()
print('BAKE_SAVED', OUT)
