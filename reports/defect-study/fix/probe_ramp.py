import bpy, sys
for name in sys.argv[sys.argv.index("--")+1:]:
    mat = bpy.data.materials.get(name)
    print("==", name)
    if not mat or not mat.use_nodes:
        continue
    for n in mat.node_tree.nodes:
        if n.type == "VALTORGB":
            src = "unlinked"
            if n.inputs["Fac"].links:
                l = n.inputs["Fac"].links[0]
                src = f"{l.from_node.type}.{l.from_socket.name}"
            stops = [(round(e.position,2), tuple(round(x,3) for x in e.color)) for e in n.color_ramp.elements]
            print("   ramp driven by:", src, "| stops:", stops)
        if n.type == "BSDF_HAIR_PRINCIPLED":
            c = n.inputs["Color"]
            print("   hair BSDF color:", tuple(round(x,3) for x in c.default_value), "linked:", bool(c.links))
