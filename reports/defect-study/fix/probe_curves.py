"""Probe new-style Curves (hair groom) objects. Read-only."""
import bpy, json, sys

argv = sys.argv[sys.argv.index("--") + 1:]
out = {}
for name in argv:
    ob = bpy.data.objects.get(name)
    if ob is None:
        out[name] = "MISSING"
        continue
    info = {"type": ob.type}
    if ob.type == "CURVES":
        cu = ob.data
        info["curves"] = len(cu.curves)
        info["points_total"] = len(cu.points)
        info["attributes"] = [a.name for a in cu.attributes]
        rad = cu.attributes.get("radius")
        if rad:
            vals = [rad.data[i].value for i in range(0, len(rad.data), max(1, len(rad.data) // 50))]
            info["radius_sample"] = vals[:10]
        # first curve point range
        if len(cu.curves):
            rng = cu.curves[0].points_range if hasattr(cu.curves[0], "points_range") else None
            info["curve0_range"] = str(rng)
            # count via points offset attribute if present
            off = cu.attributes.get("curves_offset") or cu.attributes.get(".curves_offset")
            info["has_offset_attr"] = off is not None
        info["materials"] = [m.name if m else None for m in cu.materials]
        info["surface"] = ob.data.surface.name if getattr(ob.data, "surface", None) else None
    out[name] = info
print(json.dumps(out, indent=1, default=str))
