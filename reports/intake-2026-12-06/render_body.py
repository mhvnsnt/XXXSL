import bpy, sys
from mathutils import Vector

out_png = sys.argv[sys.argv.index('--')+1]
scene = bpy.context.scene

def unhide(lc):
    lc.exclude = False
    lc.hide_viewport = False
    for ch in lc.children:
        unhide(ch)
try:
    unhide(scene.view_layers[0].layer_collection)
except Exception:
    pass
for o in bpy.data.objects:
    o.hide_render = False

# memory trim
for o in bpy.data.objects:
    if o.type == 'MESH':
        for m in o.modifiers:
            if m.type in ('SUBSURF', 'DISPLACE', 'MULTIRES'):
                m.show_render = False
        for ps in o.particle_systems:
            ps.settings.render_type = 'NONE'

# frame target: mesh with the most shape keys (the body), fallback largest skinned
best = None; bestk = -1
for o in bpy.data.objects:
    if o.type == 'MESH':
        k = len(o.data.shape_keys.key_blocks) if o.data.shape_keys else 0
        if k > bestk:
            bestk = k; best = o
if best is None:
    raise RuntimeError('no mesh')
print('FRAME TARGET:', best.name, 'keys', bestk)
mins = Vector((1e9,)*3); maxs = Vector((-1e9,)*3)
for c in best.bound_box:
    w = best.matrix_world @ Vector(c)
    mins = Vector(map(min, mins, w)); maxs = Vector(map(max, maxs, w))
center = (mins + maxs) / 2
size = maxs - mins
height = max(size.z, 0.1)
cam_data = bpy.data.cameras.new('InspCam')
cam = bpy.data.objects.new('InspCam', cam_data)
scene.collection.objects.link(cam)
dist = height * 1.35 + 0.5
cam.location = (center.x, mins.y - dist, center.z)
cam.rotation_euler = (1.5707963, 0, 0)
cam_data.clip_end = dist * 10 + 100
scene.camera = cam
ld = bpy.data.lights.new('InspSun', 'SUN'); ld.energy = 3.0
lo = bpy.data.objects.new('InspSun', ld); scene.collection.objects.link(lo)
lo.rotation_euler = (0.9, 0.2, 0.4)
ld2 = bpy.data.lights.new('InspFill', 'SUN'); ld2.energy = 1.2
lo2 = bpy.data.objects.new('InspFill', ld2); scene.collection.objects.link(lo2)
lo2.rotation_euler = (1.2, -0.3, 2.6)
scene.render.engine = 'BLENDER_WORKBENCH'
try:
    scene.display.shading.light = 'STUDIO'
    scene.display.shading.color_type = 'RANDOM'
except Exception as e:
    print('shading tweak failed', e)
scene.render.resolution_x = 512
scene.render.resolution_y = 640
if not scene.world:
    w = bpy.data.worlds.new('InspWorld'); scene.world = w
scene.world.color = (0.25, 0.25, 0.28)
scene.render.image_settings.file_format = 'PNG'
scene.render.filepath = out_png
bpy.ops.render.render(write_still=True)
print('RENDERED', out_png)
