import bpy, sys
def walk(tree, depth, out):
    for n in tree.nodes:
        if n.type == "TEX_IMAGE":
            out.append("  "*depth + f"TEX {n.image.name if n.image else None}")
        elif n.type == "BSDF_PRINCIPLED":
            bc = n.inputs["Base Color"]
            out.append("  "*depth + f"PRINCIPLED base={tuple(round(x,3) for x in bc.default_value)} linked={bool(bc.links)}")
        elif n.type == "RGB":
            out.append("  "*depth + f"RGB {tuple(round(x,3) for x in n.outputs[0].default_value)}")
        elif n.type == "GROUP" and n.node_tree:
            out.append("  "*depth + f"GROUP {n.node_tree.name}")
            walk(n.node_tree, depth+1, out)
for name in sys.argv[sys.argv.index("--")+1:]:
    mat = bpy.data.materials.get(name)
    print("==", name)
    if mat and mat.use_nodes:
        out = []
        walk(mat.node_tree, 0, out)
        print("\n".join(out[:25]) if out else "   (no tex/principled/rgb found)")
