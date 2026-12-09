import bpy, sys, math
from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath="/home/hatch/workspace/xxxsl-game/defect-study/fix/out/lucia_hobossy.glb")
for ob in bpy.data.objects:
    print("OBJ", ob.type, "|", ob.name, "| mesh:", ob.data.name if ob.type == "MESH" else "")
# camera front, workbench texture
sc = bpy.context.scene
sc.render.engine = "BLENDER_WORKBENCH"
sc.display.shading.light = "STUDIO"
sc.display.shading.color_type = "TEXTURE"
sc.render.resolution_x, sc.render.resolution_y = 500, 640
sc.render.film_transparent = False
cam_data = bpy.data.cameras.new("cam"); cam = bpy.data.objects.new("cam", cam_data)
sc.collection.objects.link(cam); sc.camera = cam
cam.location = (0, -1.6, 1.55); cam.rotation_euler = (math.radians(90), 0, 0)
light_data = bpy.data.lights.new("sun", "SUN"); lo = bpy.data.objects.new("sun", light_data)
sc.collection.objects.link(lo); lo.rotation_euler = (math.radians(50), 0, math.radians(20))
def shot(tag, hide_pred):
    for ob in bpy.data.objects:
        if ob.type == "MESH":
            ob.hide_render = hide_pred(ob)
    sc.render.filepath = f"/home/hatch/workspace/xxxsl-game/defect-study/fix/diag-lucia-{tag}.png"
    bpy.ops.render.render(write_still=True)
    print("shot", tag)
shot("all", lambda ob: False)
shot("nocards", lambda ob: "HairCards" in ob.name)
shot("nocap", lambda ob: ob.name == "head")
