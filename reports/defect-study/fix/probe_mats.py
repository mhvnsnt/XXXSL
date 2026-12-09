import bpy, sys
for name in sys.argv[sys.argv.index("--")+1:]:
    mat = bpy.data.materials.get(name)
    if not mat:
        print(name, "MISSING"); continue
    print("==", name, "use_nodes:", mat.use_nodes)
    if mat.use_nodes:
        for n in mat.node_tree.nodes:
            if n.type == "BSDF_PRINCIPLED":
                bc = n.inputs["Base Color"]
                print("   principled base_color:", tuple(round(x,3) for x in bc.default_value),
                      "| linked:", bool(bc.links), "| alpha:", n.inputs["Alpha"].default_value if "Alpha" in n.inputs else None)
            if n.type == "TEX_IMAGE":
                print("   tex:", n.image.name if n.image else None)
