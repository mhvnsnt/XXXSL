import bpy, sys
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=sys.argv[sys.argv.index('--') + 1])
for ob in bpy.data.objects:
    if ob.type == 'ARMATURE':
        print('ARM', ob.name, 'bones', len(ob.data.bones))
        for bname in ob.data.bones.keys():
            if any(k in bname.lower() for k in ('upperarm', 'upper_arm', 'shoulder', 'clavicle', 'l_upper', 'arm.l', 'arm.r')):
                b = ob.data.bones[bname]
                print(' BONE', bname, 'head', [round(v, 3) for v in b.head_local], 'tail', [round(v, 3) for v in b.tail_local])
    if ob.type == 'MESH':
        xs = [v.co.x for v in ob.data.vertices]
        ys = [v.co.y for v in ob.data.vertices]
        zs = [v.co.z for v in ob.data.vertices]
        if xs:
            print('MESH', ob.name, 'verts', len(xs), 'x[%.2f,%.2f] y[%.2f,%.2f] z[%.2f,%.2f]' % (min(xs), max(xs), min(ys), max(ys), min(zs), max(zs)))
