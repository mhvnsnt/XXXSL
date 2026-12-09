import bpy, sys, traceback
for name in sys.argv[sys.argv.index("--")+1:]:
    try:
        mat = bpy.data.materials.get(name)
        print("==", name, "| nodes:", [n.type for n in mat.node_tree.nodes] if mat and mat.use_nodes else None)
        if not mat or not mat.use_nodes:
            continue
        for n in mat.node_tree.nodes:
            if n.type == "VALTORGB":
                src = "unlinked"
                if n.inputs[0].links:
                    l = n.inputs[0].links[0]
                    src = f"{l.from_node.type}.{l.from_socket.name}"
                stops = [(round(e.position,2), tuple(round(x,3) for x in e.color)) for e in n.color_ramp.elements]
                print("   ramp by:", src, "| stops:", stops)
            if n.type in ("BSDF_HAIR_PRINCIPLED", "BSDF_PRINCIPLED"):
                for inp in n.inputs:
                    if inp.name in ("Color", "Base Color"):
                        print(f"   {n.type} {inp.name}:", tuple(round(x,3) for x in inp.default_value), "linked:", bool(inp.links))
    except Exception:
        traceback.print_exc()
