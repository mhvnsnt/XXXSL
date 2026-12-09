import bpy, sys, math
from mathutils import Vector

argv = sys.argv[sys.argv.index("--") + 1:]
outpath = argv[0]

hide_prefixes = ("0.Body.Futa", "2.", "Plane")
for ob in bpy.data.objects:
    if ob.name.startswith(hide_prefixes):
        ob.hide_render = True
    if ob.name.startswith(("1.", "0.Body.Female", "0.Head", "0.Eyes", "0.Eyebrows", "0.EyeLash", "0.EyeShadow", "0.EyeTear", "0.Mouth")):
        ob.hide_render = False

mat = bpy.data.materials.new("clay")
mat.use_nodes = True
bsdf = mat.node_tree.nodes["Principled BSDF"]
bsdf.inputs["Base Color"].default_value = (0.62, 0.5, 0.44, 1)
bsdf.inputs["Roughness"].default_value = 0.85
bpy.context.view_layer.material_override = mat

mins = Vector((1e9, 1e9, 1e9)); maxs = Vector((-1e9, -1e9, -1e9))
for ob in bpy.data.objects:
    if ob.type == "MESH" and not ob.hide_render:
        for c in ob.bound_box:
            w = ob.matrix_world @ Vector(c)
            mins = Vector(map(min, mins, w)); maxs = Vector(map(max, maxs, w))
center = (mins + maxs) / 2
height = max(maxs.z - mins.z, 0.1)
dist = height * 1.9

scene = bpy.context.scene
cam_data = bpy.data.cameras.new("cam"); cam = bpy.data.objects.new("cam", cam_data)
scene.collection.objects.link(cam)
cam.location = (center.x, mins.y - dist, center.z)
cam.rotation_euler = (math.radians(90), 0, 0)
cam_data.clip_end = dist * 10
scene.camera = cam
sun_data = bpy.data.lights.new("sun", 'SUN'); sun_data.energy = 3
sun = bpy.data.objects.new("sun", sun_data); scene.collection.objects.link(sun)
sun.rotation_euler = (math.radians(45), 0, math.radians(20))
if not scene.world:
    scene.world = bpy.data.worlds.new("w")
scene.world.use_nodes = True
scene.world.node_tree.nodes["Background"].inputs[1].default_value = 1.0
scene.render.engine = 'CYCLES'
scene.cycles.samples = 32
scene.cycles.device = 'CPU'
scene.cycles.use_denoising = False
scene.render.resolution_x = 700; scene.render.resolution_y = 900
scene.render.filepath = outpath
scene.render.image_settings.file_format = 'PNG'
bpy.ops.render.render(write_still=True)
print("RENDER_OK", outpath)
