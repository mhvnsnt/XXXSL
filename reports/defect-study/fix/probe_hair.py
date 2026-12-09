"""Probe particle systems on given objects + curve props. Read-only.
Usage: blender -b <blend> --python probe_hair.py -- obj1 obj2 ...
Also dumps Principled input names for the first skin material found."""
import bpy, json, sys

argv = sys.argv[sys.argv.index("--") + 1:]
out = {}
dg = bpy.context.evaluated_depsgraph_get()
for name in argv:
    ob = bpy.data.objects.get(name)
    if ob is None:
        out[name] = "MISSING"
        continue
    info = {"type": ob.type}
    if ob.type == "CURVE":
        cu = ob.data
        info.update({
            "bevel_depth": cu.bevel_depth, "bevel_resolution": cu.bevel_resolution,
            "extrude": cu.extrude, "splines": len(cu.splines),
            "spline_types": [s.type for s in cu.splines][:5],
            "spline_points": [len(s.points) if s.type == 'POLY' or s.type=='NURBS' else len(s.bezier_points) for s in cu.splines][:5],
            "materials": [m.name if m else None for m in cu.materials],
        })
        ev = ob.evaluated_get(dg)
        try:
            m = bpy.data.meshes.new_from_object(ev)
            info["eval_verts"] = len(m.vertices)
            info["eval_polys"] = len(m.polygons)
            bpy.data.meshes.remove(m)
        except Exception as e:
            info["eval_error"] = str(e)
    if ob.type == "MESH":
        pss = []
        for mod in ob.modifiers:
            if mod.type == "PARTICLE_SYSTEM":
                ps = mod.particle_system
                st = ps.settings
                entry = {
                    "mod": mod.name, "psys": ps.name, "count": st.count,
                    "type": st.type, "child_type": st.child_type,
                    "rendered_child_count": st.rendered_child_count if hasattr(st, "rendered_child_count") else None,
                    "child_count": getattr(st, "child_n_particles", None),
                    "material_slot": st.material if hasattr(st, "material") else None,
                    "hair_length": getattr(st, "hair_length", None),
                    "hair_step": getattr(st, "hair_step", None),
                }
                ev = ob.evaluated_get(dg)
                for eps in ev.particle_systems:
                    if eps.name == ps.name:
                        entry["eval_particles"] = len(eps.particles)
                        if len(eps.particles):
                            p0 = eps.particles[0]
                            entry["hair_keys_per_strand"] = len(p0.hair_keys)
                            entry["particle_size"] = p0.size
                        entry["eval_children"] = len(eps.child_particles) if hasattr(eps, "child_particles") else None
                pss.append(entry)
        info["particle_systems"] = pss
        info["materials"] = [m.name if m else None for m in ob.data.materials]
    out[name] = info

# Principled input socket names (version differences) from any material
for mat in bpy.data.materials:
    if mat.use_nodes and "Base" in mat.name:
        for n in mat.node_tree.nodes:
            if n.type == "BSDF_PRINCIPLED":
                out["_principled_inputs_" + mat.name] = [i.name for i in n.inputs]
                t = n.inputs.get("Transmission Weight") or n.inputs.get("Transmission")
                s = n.inputs.get("Specular IOR Level") or n.inputs.get("Specular")
                out["_values_" + mat.name] = {
                    "transmission": t.default_value if t else None,
                    "specular": s.default_value if s else None,
                }
        break
print(json.dumps(out, indent=1, default=str))
