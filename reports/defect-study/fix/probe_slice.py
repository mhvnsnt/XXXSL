import bpy
ob = bpy.data.objects["hair_1076dd010_V31"]
cu = ob.data
c = cu.curves[0]
print("SLICE ATTRS:", [a for a in dir(c) if not a.startswith("__")])
print("CU ATTRS:", [a for a in dir(cu) if "offset" in a or "range" in a or "curve" in a])
try:
    print("first_point_index:", c.first_point_index)
except Exception as e:
    print("fpi err", e)
import numpy as np
n = len(cu.points)
pos = np.empty(n*3)
cu.attributes["position"].data.foreach_get("vector", pos)
print("pos ok", pos[:6])
offs = None
try:
    offs = cu.curves_offsets
    print("curves_offsets:", offs[:5], "len", len(offs))
except Exception as e:
    print("offsets err", e)
