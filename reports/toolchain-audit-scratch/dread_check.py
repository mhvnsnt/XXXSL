import bpy, os
ob = bpy.data.objects.get("T7 Master Raven Hair - Main Hair - Brown Dreads")
for m in ob.data.materials:
    if not m or not m.use_nodes: continue
    for n in m.node_tree.nodes:
        if n.type == 'TEX_IMAGE':
            img = n.image
            print(m.name, "| image:", img.name, "| filepath:", img.filepath, "| packed:", img.packed_file is not None, "| size:", list(img.size))
w = bpy.context.scene.world
print("scene world:", w.name if w else None)
if w and w.use_nodes:
    for n in w.node_tree.nodes:
        print("world node:", n.type, n.name, "| links out:", len(n.outputs[0].links) if n.outputs else 0)
