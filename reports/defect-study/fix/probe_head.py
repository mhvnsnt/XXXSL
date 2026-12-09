import bpy, sys
from mathutils import Vector
target = sys.argv[sys.argv.index("--")+1]
ob = bpy.data.objects[target]
me = ob.data
print("verts:", len(me.vertices), "polys:", len(me.polygons), "mats:", [m.name if m else None for m in me.materials])
mw = ob.matrix_world
ws = [mw @ v.co for v in me.vertices]
xs = [c.x for c in ws]; ys = [c.y for c in ws]; zs = [c.z for c in ws]
print("bbox x:", round(min(xs),3), round(max(xs),3), "| y:", round(min(ys),3), round(max(ys),3), "| z:", round(min(zs),3), round(max(zs),3))
# head top region: verts above z=1.45; how far forward (y min = front in DAZ -y front?) print y distribution of top verts
top = [c for c in ws if c.z > 1.5]
if top:
    print("top verts:", len(top), "| their y range:", round(min(c.y for c in top),3), round(max(c.y for c in top),3))
body = bpy.data.objects["Base female"]
bws = [body.matrix_world @ v.co for v in body.data.vertices if (body.matrix_world @ v.co).z > 1.5]
print("body head verts:", len(bws), "| y range:", round(min(c.y for c in bws),3), round(max(c.y for c in bws),3), "| x range:", round(min(c.x for c in bws),3), round(max(c.x for c in bws),3))
print("cap  head x range (z>1.5):", round(min(c.x for c in top),3), round(max(c.x for c in top),3))
