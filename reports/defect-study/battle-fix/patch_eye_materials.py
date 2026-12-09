"""Twin-gap fix for the eye shells: EyeMoisture-4 and Cornea-3 carry
KHR_materials_transmission (factor 1) — Godot 4 does not implement
glTF transmission, so the shells import as opaque white and paint the
eyes blank. Replace transmission with a faint BLEND film so the iris
and sclera underneath show. EyeMoisture-5 is flagged INVIS in the
source (DazMaterialType) — make it fully transparent.
JSON-only GLB edit. Usage: patch_eye_materials.py in.glb out.glb"""
import json, struct, sys

src, dst = sys.argv[1], sys.argv[2]
d = open(src, 'rb').read()
(jl,) = struct.unpack_from('<I', d, 12)
js = json.loads(d[20:20 + jl])
bin_off = 20 + jl
(bl,) = struct.unpack_from('<I', d, bin_off)
binc = d[bin_off + 8: bin_off + 8 + bl]

FILM = {'EyeMoisture-4': 0.08, 'Cornea-3': 0.10}
for m in js['materials']:
    n = m.get('name', '')
    ext = m.get('extensions', {})
    if n in FILM:
        ext.pop('KHR_materials_transmission', None)
        if not ext:
            m.pop('extensions', None)
        m['alphaMode'] = 'BLEND'
        pbr = m.setdefault('pbrMetallicRoughness', {})
        pbr['baseColorFactor'] = [1.0, 1.0, 1.0, FILM[n]]
        pbr['metallicFactor'] = 0.0
        pbr['roughnessFactor'] = 0.08
        print('filmed', n, FILM[n])
    elif n == 'EyeMoisture-5':
        m['alphaMode'] = 'BLEND'
        pbr = m.setdefault('pbrMetallicRoughness', {})
        pbr['baseColorFactor'] = [1.0, 1.0, 1.0, 0.0]
        print('invisible', n)

jb = json.dumps(js, separators=(',', ':')).encode()
jb += b' ' * ((4 - len(jb) % 4) % 4)
out = bytearray()
out += b'glTF' + struct.pack('<II', 2, 12 + 8 + len(jb) + 8 + len(binc))
out += struct.pack('<I', len(jb)) + b'JSON' + jb
out += struct.pack('<I', len(binc)) + b'BIN\x00' + binc
open(dst, 'wb').write(bytes(out))
print('wrote', dst, len(out))
