import bpy, math
from mathutils import Vector
sc = bpy.context.scene
# frame on head object raw boundbox (no depsgraph eval beyond update)
bpy.context.view_layer.update()
head = bpy.data.objects.get("T7 Master Raven Body - Head")
print("head hide_render:", head.hide_render, "visible:", head.visible_get())
pts = [head.matrix_world @ Vector(c) for c in head.bound_box]
ctr = sum(pts, Vector()) / 8
print("head center:", list(ctr))
for ob in list(bpy.data.objects):
    if ob.type in ('CAMERA', 'LIGHT'):
        bpy.data.objects.remove(ob, do_unlink=True)
cd = bpy.data.cameras.new("TC"); cam = bpy.data.objects.new("TC", cd)
sc.collection.objects.link(cam)
cam.location = (ctr.x, ctr.y - 1.2, ctr.z)
cam.rotation_euler = (math.radians(90), 0, 0)
sc.camera = cam
sc.render.engine = 'BLENDER_WORKBENCH'
sc.display.shading.light = 'STUDIO'
sc.display.shading.color_type = 'TEXTURE'
sc.render.resolution_x = 400; sc.render.resolution_y = 400
sc.render.filepath = "/home/hatch/workspace/xxxsl-wiring/audit-scratch/test_wb.png"
sc.render.film_transparent = False
bpy.ops.render.render(write_still=True)
print("WB DONE")
