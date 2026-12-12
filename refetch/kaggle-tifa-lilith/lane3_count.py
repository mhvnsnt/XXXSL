"""Count shape keys in a source .blend (read-only, no export).

Run: blender --background --python lane3_count.py -- <blend> <report_json>
Prints and writes per-mesh shape-key counts, muted counts, mesh/armature/
bone counts, and image counts. Used to settle the source count BEFORE
export so the verify step has a true target.

Copied from the Colab-proven ~/workspace/xxxsl-work/refetch/colab-export/
lane3_count.py with ONE fix (Dec 10, 2026, Kaggle Tifa+Lilith package):
the basis key block is skipped BY POSITION (key_blocks[0]), not by name.
Tifa names the basis "Basic" on 49 meshes, not "Basis", so the old
name-based skip over-counted her source by 49 (9,237 instead of the true
9,188 verified on Colab). The basis name of every mesh is recorded in
"basis_names" so the count stays auditable. The export script
(lane3_export.py) already counted by position (len(key_blocks) - 1), so
this makes the two counters agree.
"""
import bpy
import json
import sys

argv = sys.argv[sys.argv.index("--") + 1:]
BLEND, REPORT = argv[0], argv[1]

bpy.ops.wm.open_mainfile(filepath=BLEND)

per_mesh = {}
muted_per_mesh = {}
basis_names = {}
total_keys = 0
muted_total = 0
non_basis_named = 0
for ob in bpy.data.objects:
    if ob.type != 'MESH':
        continue
    keys = getattr(ob.data, 'shape_keys', None)
    if keys is None:
        per_mesh[ob.name] = 0
        muted_per_mesh[ob.name] = 0
        continue
    n = 0
    m = 0
    for idx, kb in enumerate(keys.key_blocks):
        if idx == 0:
            # key_blocks[0] is always the basis, whatever it is named.
            basis_names[ob.name] = kb.name
            if kb.name != 'Basis':
                non_basis_named += 1
            continue
        n += 1
        if kb.mute:
            m += 1
    per_mesh[ob.name] = n
    muted_per_mesh[ob.name] = m
    total_keys += n
    muted_total += m

armatures = [o for o in bpy.data.objects if o.type == 'ARMATURE']
bones = sum(len(a.data.bones) for a in armatures)
meshes = [o for o in bpy.data.objects if o.type == 'MESH']

report = {
    "blend": BLEND,
    "blender_version": ".".join(str(x) for x in bpy.app.version),
    "meshes": len(meshes),
    "armatures": len(armatures),
    "bones": bones,
    "images": len(bpy.data.images),
    "image_names": [i.name for i in bpy.data.images][:50],
    "shape_keys_total": total_keys,
    "shape_keys_muted": muted_total,
    "shape_keys_per_mesh": per_mesh,
    "muted_per_mesh": muted_per_mesh,
    "basis_names": basis_names,
    "meshes_with_basis_not_named_Basis": non_basis_named,
}
with open(REPORT, 'w') as f:
    json.dump(report, f, indent=1)
print("LANE3 COUNT: %s — %d shape keys (%d muted), %d meshes, %d armatures, %d bones, %d images"
      % (BLEND, total_keys, muted_total, len(meshes), len(armatures), bones, len(bpy.data.images)))
