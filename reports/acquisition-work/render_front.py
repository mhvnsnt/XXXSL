import bpy, sys, math
from mathutils import Vector

argv = sys.argv[sys.argv.index("--") + 1:]
outpath = argv[0]

# world bbox of all meshes
deps = bpy.context.evaluated_depsgraph_get()
mins = Vector((1e9, 1e9, 1e9)); maxs = Vector((-1e9, -1e9, -1e9))
found = False
for ob in bpy.data.objects:
    if ob.type == "MESH":
        found = True
        for c in ob.bound_box:
            w = ob.matrix_world @ Vector(c)
            mins = Vector(map(min, mins, w)); maxs = Vector(map(max, maxs, w))
if not found:
    print("RENDER_FAIL no meshes"); sys.exit(1)
center = (mins + maxs) / 2
size = maxs - mins
height = max(size.z, 0.1)
dist = height * 2.2

scene = bpy.context.scene
# camera in front (-Y side, standard front)
cam_data = bpy.data.cameras.new("cam"); cam = bpy.data.objects.new("cam", cam_data)
scene.collection.objects.link(cam)
cam.location = (center.x, mins.y - dist, center.z)
cam.rotation_euler = (math.radians(90), 0, 0)
cam_data.clip_end = dist * 10
scene.camera = cam
# sun + ambient
sun_data = bpy.data.lights.new("sun", 'SUN'); sun_data.energy = 3
sun = bpy.data.objects.new("sun", sun_data); scene.collection.objects.link(sun)
sun.rotation_euler = (math.radians(45), 0, math.radians(20))
world = bpy.data.worlds.new("w") if not scene.world else scene.world
scene.world = world
world.use_nodes = True
world.node_tree.nodes["Background"].inputs[1].default_value = 1.0

scene.render.engine = 'BLENDER_EEVEE_NEXT' if hasattr(scene, 'eevee') or True else 'BLENDER_EEVEE'
try:
    scene.render.engine = 'BLENDER_EEVEE_NEXT'
except Exception:
    scene.render.engine = 'BLENDER_EEVEE'
scene.render.resolution_x = 700; scene.render.resolution_y = 900
scene.render.filepath = outpath
scene.render.image_settings.file_format = 'PNG'
bpy.ops.render.render(write_still=True)
print("RENDER_OK", outpath)
