import struct, json, sys

def load(p):
    d = open(p, 'rb').read()
    assert d[:4] == b'glTF', p
    ln = struct.unpack('<I', d[12:16])[0]
    return json.loads(d[20:20+ln]), len(d)

def texinfo(g, t):
    if t is None: return None
    ti = g['textures'][t['index']]
    img = g['images'][ti['source']] if 'source' in ti else {}
    return {"tex": t['index'], "img": img.get('name'), "mime": img.get('mimeType'),
            "ext": list(t.get('extensions', {}).keys()) or None,
            "scale": t.get('scale'), "texCoord": t.get('texCoord')}

for p in sys.argv[1:]:
    g, size = load(p)
    print("=" * 100)
    print(p, f"{size/1e6:.1f} MB", "images:", len(g.get('images', [])),
          "materials:", len(g.get('materials', [])), "meshes:", len(g.get('meshes', [])),
          "skins:", len(g.get('skins', [])))
    for i, m in enumerate(g.get('materials', [])):
        pbr = m.get('pbrMetallicRoughness', {})
        row = {"i": i, "name": m.get('name'),
               "alpha": m.get('alphaMode'), "ds": m.get('doubleSided'),
               "bcf": pbr.get('baseColorFactor'),
               "bcT": texinfo(g, pbr.get('baseColorTexture')),
               "met": pbr.get('metallicFactor'), "rgh": pbr.get('roughnessFactor'),
               "mrT": texinfo(g, pbr.get('metallicRoughnessTexture')),
               "nT": texinfo(g, pbr.get('normalTexture')),
               "occT": texinfo(g, pbr.get('occlusionTexture')),
               "emis": m.get('emissiveFactor'),
               "emisT": texinfo(g, m.get('emissiveTexture')),
               "ext": list(m.get('extensions', {}).keys()) or None}
        print(json.dumps(row))
    # mesh -> material map
    for mi, mesh in enumerate(g.get('meshes', [])):
        mats = [pr.get('material') for pr in mesh['primitives']]
        tgts = [len(pr.get('targets', [])) for pr in mesh['primitives']]
        print(f"  mesh[{mi}] {mesh.get('name')}: prims={len(mats)} mats={mats} targets={tgts}")
