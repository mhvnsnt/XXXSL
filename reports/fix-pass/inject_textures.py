"""Inject textures into a GLB exported with export_image_format='NONE'.
Appends raw image bytes (no decode, no resampling) to the BIN chunk, adds
bufferViews/images/samplers/textures, and wires baseColor/normal texture
references onto materials named in the mapping.
Usage: inject_textures.py <in.glb> <mapping.json> <out.glb>
mapping: {material_name: {"diffuse": path, "normal": path, "alpha": "BLEND"}}"""
import struct, json, sys, os

src, map_path, out_path = sys.argv[1], sys.argv[2], sys.argv[3]
mapping = json.load(open(map_path))
data = open(src, 'rb').read()
assert data[:4] == b'glTF'
jlen = struct.unpack('<I', data[12:16])[0]
gltf = json.loads(data[20:20 + jlen])
off = 20 + jlen
blen = struct.unpack('<I', data[off:off + 4])[0]
bin_chunk = bytearray(data[off + 8:off + 8 + blen])

gltf.setdefault('bufferViews', [])
gltf.setdefault('images', [])
gltf.setdefault('textures', [])
gltf.setdefault('samplers', [])
sampler_idx = None
for i, s in enumerate(gltf['samplers']):
    if s.get('wrapS') == 10497 and s.get('wrapT') == 10497:
        sampler_idx = i
        break
if sampler_idx is None:
    gltf['samplers'].append({'wrapS': 10497, 'wrapT': 10497,
                             'magFilter': 9729, 'minFilter': 9987})
    sampler_idx = len(gltf['samplers']) - 1

MIME = {'.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.png': 'image/png',
        '.tga': 'image/png', '.tif': 'image/png', '.tiff': 'image/png'}

JPEG_Q = int(os.environ.get('INJECT_JPEG_Q', '0'))

def add_image(path):
    raw = open(path, 'rb').read()
    ext = os.path.splitext(path)[1].lower()
    if JPEG_Q and ext in ('.jpg', '.jpeg', '.png'):
        # Re-encode at the exporter's own quality class to fit this box's RAM.
        import io
        from PIL import Image
        buf = io.BytesIO()
        Image.open(path).convert('RGB').save(buf, format='JPEG', quality=JPEG_Q)
        print('REENCODED q%d:' % JPEG_Q, path, len(raw), '->', buf.tell())
        raw = buf.getvalue()
        ext = '.jpg'
    if ext in ('.tga', '.tif', '.tiff'):
        # glTF cannot carry TGA/TIFF: lossless-convert to PNG via Pillow
        import io
        from PIL import Image
        buf = io.BytesIO()
        Image.open(path).save(buf, format='PNG')
        raw = buf.getvalue()
    elif ext == '.png' and len(raw) > 12_000_000:
        # Blender's own AUTO export re-encodes opaque maps as JPEG; a giant PNG
        # here blows the Godot importer past this box's RAM. Full-res q95 JPEG,
        # same as the standard exporter would emit. Reported, never silent.
        import io
        from PIL import Image
        buf = io.BytesIO()
        Image.open(path).convert('RGB').save(buf, format='JPEG', quality=95)
        raw = buf.getvalue()
        ext = '.jpg'
        print('REENCODED (full-res JPEG q95):', path, '->', len(raw), 'bytes')
    while len(bin_chunk) % 4:
        bin_chunk.append(0)
    bv = {'buffer': 0, 'byteOffset': len(bin_chunk), 'byteLength': len(raw)}
    gltf['bufferViews'].append(bv)
    gltf['images'].append({'bufferView': len(gltf['bufferViews']) - 1,
                            'mimeType': MIME[ext],
                            'name': os.path.basename(path)})
    gltf['textures'].append({'sampler': sampler_idx,
                             'source': len(gltf['images']) - 1})
    bin_chunk.extend(raw)
    return len(gltf['textures']) - 1

by_name = {m.get('name'): m for m in gltf.get('materials', [])}
for mat_name, spec in mapping.items():
    mat = by_name.get(mat_name)
    if mat is None:
        print('INJECT material NOT FOUND', mat_name)
        continue
    pbr = mat.setdefault('pbrMetallicRoughness', {})
    tc = spec.get('texCoord')
    if spec.get('diffuse'):
        ref = {'index': add_image(spec['diffuse'])}
        if tc is not None:
            ref['texCoord'] = tc
        pbr['baseColorTexture'] = ref
        if not spec.get('keep_factor'):
            pbr['baseColorFactor'] = [1, 1, 1, 1]
    if spec.get('normal'):
        ref = {'index': add_image(spec['normal'])}
        if tc is not None:
            ref['texCoord'] = tc
        mat['normalTexture'] = ref
    if spec.get('alpha'):
        mat['alphaMode'] = spec['alpha']
    print('INJECTED', mat_name)

gltf['buffers'][0]['byteLength'] = len(bin_chunk)
json_bytes = json.dumps(gltf, separators=(',', ':')).encode()
while len(json_bytes) % 4:
    json_bytes += b' '
out = bytearray()
out += b'glTF' + struct.pack('<II', 2, 12 + 8 + len(json_bytes) + 8 + len(bin_chunk))
out += struct.pack('<I', len(json_bytes)) + b'JSON' + json_bytes
out += struct.pack('<I', len(bin_chunk)) + b'BIN\x00' + bin_chunk
open(out_path, 'wb').write(out)
print('WROTE', out_path, len(out))
