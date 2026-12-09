import bpy, sys
exec(open('work/render_marisa.py').read().split("mins = Vector")[0])
# clay override
mat = bpy.data.materials.new("clay")
mat.use_nodes = True
mat.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.62, 0.5, 0.44, 1)
mat.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = 0.85
bpy.context.view_layer.material_override = mat
exec(open('work/render_marisa.py').read().split("mins = Vector")[1].join(["mins = Vector", ""]))
print("CLAY_OK")
