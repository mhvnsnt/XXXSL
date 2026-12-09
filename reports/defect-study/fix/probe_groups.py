import bpy, sys
for name in sys.argv[sys.argv.index("--")+1:]:
    ob = bpy.data.objects.get(name)
    if not ob: print(name, "MISSING"); continue
    nz = {}
    for v in ob.data.vertices:
        for g in v.groups:
            if g.weight > 0.001:
                nz[ob.vertex_groups[g.group].name] = nz.get(ob.vertex_groups[g.group].name, 0) + 1
    print(name, "| groups total:", len(ob.vertex_groups), "| nonzero groups:", len(nz),
          "| neutral_bone in nonzero:", "neutral_bone" in nz,
          "| modifiers:", [(m.type, getattr(m, 'object', None).name if getattr(m, 'object', None) else None) for m in ob.modifiers if m.type=='ARMATURE'],
          "| parent:", ob.parent.name if ob.parent else None)
