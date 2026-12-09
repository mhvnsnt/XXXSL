# land_glb.py <glb> <dest_dir> <girl> <what> <source>
# Split a fixed GLB into 20 MiB pieces + manifest.json (repo precedent).
import hashlib, json, os, sys

glb, dest, girl, what, source = sys.argv[1:6]
os.makedirs(dest, exist_ok=True)
PIECE = 20971520
data_size = os.path.getsize(glb)
h = hashlib.sha256()
pieces = []
with open(glb, 'rb') as f:
    i = 0
    while True:
        chunk = f.read(PIECE)
        if not chunk:
            break
        h.update(chunk)
        name = f'piece-{i:03d}'
        with open(os.path.join(dest, name), 'wb') as pf:
            pf.write(chunk)
        pieces.append({'name': name, 'size': len(chunk),
                       'sha256': hashlib.sha256(chunk).hexdigest()})
        i += 1
manifest = {
    'original_filename': os.path.basename(glb),
    'total_size_bytes': data_size,
    'sha256': h.hexdigest(),
    'piece_size_bytes': PIECE,
    'piece_count': len(pieces),
    'pieces': pieces,
    'girl': girl,
    'what': what,
    'source': source,
    'report': 'INGAME_FIX_PASS_REPORT.md (repo root)',
    'reassembly': f"cat piece-* > {os.path.basename(glb)}  # then verify sha256 == {h.hexdigest()}",
}
with open(os.path.join(dest, 'manifest.json'), 'w') as mf:
    json.dump(manifest, mf, indent=2)
print('LANDED', dest, data_size, h.hexdigest(), len(pieces), 'pieces')
