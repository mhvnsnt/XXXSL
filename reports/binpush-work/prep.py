import os, sys, json, hashlib, base64

PIECE = 8 * 1024 * 1024
STAGE = os.path.expanduser('~/workspace/xxxsl-binpush/binaries-chunks')

def sha256_stream(f):
    h = hashlib.sha256()
    while True:
        b = f.read(1024*1024)
        if not b: break
        h.update(b)
    return h.hexdigest()

def prep_file(src, slug, piece_prefix='piece-', orig_name=None, relpath=None):
    """Split src into base64 pieces under STAGE/slug. Returns manifest dict."""
    d = os.path.join(STAGE, slug)
    os.makedirs(d, exist_ok=True)
    size = os.path.getsize(src)
    whole = hashlib.sha256()
    pieces = []
    idx = 0
    with open(src, 'rb') as f:
        while True:
            raw = f.read(PIECE)
            if not raw: break
            whole.update(raw)
            b64 = base64.b64encode(raw)
            pname = f"{piece_prefix}{idx:04d}.b64"
            with open(os.path.join(d, pname), 'wb') as out:
                out.write(b64)
            pieces.append({
                'file': pname,
                'raw_size': len(raw),
                'raw_sha256': hashlib.sha256(raw).hexdigest(),
                'b64_size': len(b64),
            })
            idx += 1
    if size == 0:
        pieces = []
    man = {
        'original_filename': orig_name or os.path.basename(src),
        'original_relpath': relpath or os.path.basename(src),
        'total_size': size,
        'sha256': whole.hexdigest(),
        'piece_size_bytes': PIECE,
        'piece_count': len(pieces),
        'pieces': pieces,
    }
    return man

REASSEMBLY = ("For each file: take its pieces in order, base64-decode EACH piece "
              "separately (base64 -d piece-XXXX.b64), concatenate the decoded bytes "
              "in piece order, then verify the whole-file sha256 in the manifest.")

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'single':
        # prep.py single <src> <slug>
        src, slug = sys.argv[2], sys.argv[3]
        man = prep_file(src, slug)
        man['slug'] = slug
        man['reassembly'] = REASSEMBLY
        with open(os.path.join(STAGE, slug, 'manifest.json'), 'w') as f:
            json.dump(man, f, indent=1)
        print(json.dumps({'slug': slug, 'size': man['total_size'], 'pieces': man['piece_count'], 'sha256': man['sha256']}))
    elif mode == 'recovery':
        # prep.py recovery <sources_root>
        root = sys.argv[2]
        groups = {}
        for dirpath, dirs, files in os.walk(root):
            for fn in sorted(files):
                full = os.path.join(dirpath, fn)
                rel = os.path.relpath(full, root)
                group = rel.split(os.sep)[0] if os.sep in rel else '.'
                groups.setdefault(group, []).append((full, rel))
        summary = []
        for group, items in sorted(groups.items()):
            slug = 'recovery-' + group.replace('_', '-')
            d = os.path.join(STAGE, slug)
            os.makedirs(d, exist_ok=True)
            fentries = []
            for fi, (full, rel) in enumerate(items):
                man = prep_file(full, slug, piece_prefix=f'f{fi:02d}-piece-',
                                orig_name=os.path.basename(full), relpath='sources/' + rel)
                fentries.append(man)
            gman = {
                'slug': slug,
                'group': group,
                'source_root': 'xxxsl-recovery/sources/' + (group if group != '.' else ''),
                'file_count': len(fentries),
                'total_size': sum(e['total_size'] for e in fentries),
                'files': fentries,
                'reassembly': REASSEMBLY,
            }
            with open(os.path.join(d, 'manifest.json'), 'w') as f:
                json.dump(gman, f, indent=1)
            summary.append({'slug': slug, 'files': len(fentries), 'size': gman['total_size'],
                            'pieces': sum(e['piece_count'] for e in fentries)})
            print(json.dumps(summary[-1]), flush=True)
        print('RECOVERY PREP DONE', json.dumps({'groups': len(summary), 'files': sum(s['files'] for s in summary), 'size': sum(s['size'] for s in summary)}))
