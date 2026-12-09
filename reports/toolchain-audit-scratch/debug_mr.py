import bpy
sc = bpy.context.scene
print("scenes:", [s.name for s in bpy.data.scenes], "| active:", sc.name)
print("world:", sc.world.name if sc.world else None)
print("camera:", sc.camera.name if sc.camera else None)
print("film_transparent:", sc.render.film_transparent, "| engine:", sc.render.engine)
for ob in bpy.data.objects:
    if ob.type in ('CAMERA','LIGHT'):
        print(" ", ob.type, ob.name, "loc:", list(ob.location), "hide_render:", ob.hide_render, "in viewlayer:", ob.name in [o.name for o in bpy.context.view_layer.objects])
head = bpy.data.objects.get("T7 Master Raven Body - Head")
print("head loc:", list(head.location), "scale:", list(head.scale), "hide_render:", head.hide_render)
print("head world bbox center approx:", list(head.matrix_world.translation))
mat = head.data.materials[0]
print("head mat:", mat.name, "use_nodes:", mat.use_nodes)
if mat.use_nodes:
    for n in mat.node_tree.nodes:
        print("   node:", n.type, getattr(n, 'name', ''))
