import bpy
for name in ('MileenaX_body', 'MileenaX_belt', 'MileenaX_mask'):
    ob = bpy.data.objects[name]
    me = ob.data
    sk = me.shape_keys
    print("="*60)
    print(name, "keys:", len(sk.key_blocks))
    basis = sk.key_blocks['Basis'].data if 'Basis' in sk.key_blocks else None
    drivers = set()
    if sk.animation_data:
        for d in sk.animation_data.drivers:
            drivers.add(d.data_path)
    for kb in sk.key_blocks:
        if kb.name == 'Basis':
            continue
        maxd = 0.0
        if basis is not None:
            for i, v in enumerate(kb.data):
                d = (v.co - basis[i].co).length
                if d > maxd:
                    maxd = d
        dp = 'key_blocks["' + kb.name + '"].value'
        rel = kb.relative_key.name if kb.relative_key else None
        print("KEY %r value=%s mute=%s max_delta=%.6f driver=%s rel=%s" % (kb.name, kb.value, kb.mute, maxd, dp in drivers, rel))
