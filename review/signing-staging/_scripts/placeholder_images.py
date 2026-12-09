import bpy, os, sys
argv=sys.argv[sys.argv.index("--")+1:]
outblend=argv[0]
ph=bpy.data.images.new("LANEA_PLACEHOLDER", width=4, height=4, alpha=True)
ph.generated_color=(0.5,0.5,0.5,1.0)
try: ph.pack()
except Exception as e: print("PACK_FAIL", e)
missing=[]
for img in bpy.data.images:
    if img is ph: continue
    fp=bpy.path.abspath(img.filepath) if img.filepath else ""
    if img.packed_file: continue
    if not fp or not os.path.exists(fp): missing.append(img.name)
print("MISSING_IMAGES", len(missing), missing)
count=0
for mat in bpy.data.materials:
    if mat and mat.use_nodes:
        for n in mat.node_tree.nodes:
            if n.type=='TEX_IMAGE' and n.image and n.image.name in missing:
                n.image=ph; count+=1
print("REPLACED_NODES", count)
bpy.ops.wm.save_as_mainfile(filepath=outblend, compress=False)
print("PLACEHOLDER_SAVED", outblend)
