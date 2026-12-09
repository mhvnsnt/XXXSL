import bpy, sys
for name in sys.argv[sys.argv.index("--")+1:]:
    mat = bpy.data.materials.get(name)
    print("==", name, "use_nodes:", mat.use_nodes if mat else None)
    if mat and mat.use_nodes:
        for n in mat.node_tree.nodes:
            extra = ""
            if n.type == 'GROUP':
                extra = " tree=" + n.node_tree.name + " inner=" + str([x.type for x in n.node_tree.nodes])
            print("   node:", n.type, "|", n.name, extra)
    if mat:
        print("   diffuse_color:", tuple(round(x,3) for x in mat.diffuse_color))
