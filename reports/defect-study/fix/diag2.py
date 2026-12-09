import bpy, math
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath="/home/hatch/workspace/xxxsl-game/defect-study/fix/out/lucia_hobossy.glb")
sc = bpy.context.scene
sc.render.engine = "BLENDER_WORKBENCH"
sc.display.shading.light = "STUDIO"
sc.display.shading.color_type = "TEXTURE"
sc.render.resolution_x, sc.render.resolution_y = 500, 640
cam_data = bpy.data.cameras.new("cam"); cam = bpy.data.objects.new("cam", cam_data)
sc.collection.objects.link(cam); sc.camera = cam
cam.location = (0, -1.6, 1.55); cam.rotation_euler = (math.radians(90), 0, 0)
meshes = [ob for ob in bpy.data.objects if ob.type == "MESH"]
for target in meshes:
    for ob in meshes:
        ob.hide_render = (ob is not target)
    sc.render.filepath = f"/home/hatch/workspace/xxxsl-game/defect-study/fix/diag-only-{target.name.replace(' ', '_')}.png"
    bpy.ops.render.render(write_still=True)
    print("only:", target.name)
