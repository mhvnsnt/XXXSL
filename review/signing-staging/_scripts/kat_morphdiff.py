import bpy
ob=bpy.data.objects["Morrigan"]
kb=ob.data.shape_keys.key_blocks
basis=kb[0]
import mathutils
diffs={}
bv=[v.co.copy() for v in basis.data]
for k in kb[1:]:
    mx=0.0
    for i,v in enumerate(k.data):
        d=(v.co-bv[i]).length
        if d>mx: mx=d
    diffs[k.name]=round(mx,6)
zero=[n for n,v in diffs.items() if v==0.0]
print("KAT_KEYS total_excl_basis", len(kb)-1, "zero_displacement_keys", zero)
print("KAT_DIFFS", diffs)
