import bpy, numpy as np, os
out = "/home/hatch/workspace/xxxsl-wiring/work/mandy_basis"
os.makedirs(out, exist_ok=True)
for ob in bpy.data.objects:
    if ob.type == 'MESH':
        n = len(ob.data.vertices)
        keys = [k.name for k in ob.data.shape_keys.key_blocks] if ob.data.shape_keys else []
        print(f"MESH {ob.name}: {n} verts, {len(keys)} shapekeys", flush=True)
        if n > 5000:
            co = np.empty(n*3, dtype=np.float32)
            ob.data.vertices.foreach_get("co", co)
            polys = [list(p.vertices) for p in ob.data.polygons]
            np.savez(os.path.join(out, ob.name.replace('/','_') + ".npz"), co=co.reshape(-1,3), polys=np.array(polys, dtype=object))
            print("  dumped", flush=True)
print("DONE", flush=True)
