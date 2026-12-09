#!/usr/bin/env python3
"""Verify all batch-2 outputs produced so far and land the PASSing ones
into the repo (animations/cmu-batch2/) in one commit per invocation.
Maintains manifest.json in the repo folder (filename, clip, category,
sha256, size, verify verdict) — rewritten in full each landing from the
local verify cache, so the repo manifest always matches what's landed.
Only files whose GLB is not yet in the repo are copied/committed."""
import hashlib, json, os, subprocess, sys

ROOT = os.path.expanduser('~/workspace/xxxsl-recovery')
B2 = os.path.join(ROOT, 'cmu-batch2')
BASE = os.path.join(ROOT, 'sources', 'quaternius-base-characters',
                    'quaternius-standard-female.glb')
REPO = os.path.expanduser('~/workspace/xxxsl-git-b2')
DEST = os.path.join(REPO, 'animations', 'cmu-batch2')
VERIFY_CACHE = os.path.join(B2, 'work', 'verify_cache.json')

def sha256(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()

def main():
    outdir = os.path.join(B2, 'out')
    glbs = sorted(f for f in os.listdir(outdir) if f.endswith('.glb'))
    cache = {}
    if os.path.exists(VERIFY_CACHE):
        cache = json.load(open(VERIFY_CACHE))
    todo = [f for f in glbs
            if cache.get(f, {}).get('sha') != sha256(os.path.join(outdir, f))]
    if todo:
        print(f"verifying {len(todo)} new/changed outputs...")
        r = subprocess.run(
            ['python3', os.path.join(ROOT, 'cmu-batch1', 'verify_glb.py'),
             BASE] + [os.path.join(outdir, f) for f in todo],
            capture_output=True, text=True)
        for line in r.stdout.splitlines():
            row = json.loads(line)
            name = os.path.basename(row['file'])
            cache[name] = {'sha': sha256(os.path.join(outdir, name)),
                           'verdict': row['verdict'], 'row': row}
        json.dump(cache, open(VERIFY_CACHE, 'w'), indent=1)
    sel = {f"cmu_{e['s']:02d}_{e['t']:02d}_{e['cat']}.glb": e
           for e in json.load(open(os.path.join(B2, 'selection2.json')))}
    passed = [f for f in glbs if cache.get(f, {}).get('verdict') == 'PASS']
    failed = [f for f in glbs if cache.get(f, {}).get('verdict') != 'PASS']
    print(f"outputs on disk: {len(glbs)}  PASS: {len(passed)}  "
          f"CHECK/ERROR: {len(failed)}")
    if failed:
        print("non-PASS outputs (NOT landed):", failed[:20])
    os.makedirs(DEST, exist_ok=True)
    new = []
    for f in passed:
        dst = os.path.join(DEST, f)
        if not os.path.exists(dst):
            subprocess.run(['cp', os.path.join(outdir, f), dst], check=True)
            new.append(f)
    manifest = []
    for f in sorted(os.listdir(DEST)):
        if not f.endswith('.glb'):
            continue
        e = sel.get(f, {})
        manifest.append({'file': f, 'clip': f[4:9], 'category': e.get('cat'),
                         'desc': e.get('desc', ''), 'sha256': sha256(
                             os.path.join(DEST, f)),
                         'size': os.path.getsize(os.path.join(DEST, f)),
                         'verify': 'PASS'})
    json.dump({'batch': 'cmu-batch2', 'base': 'quaternius-standard-female',
               'base_sha256': sha256(BASE), 'count': len(manifest),
               'clips': manifest},
              open(os.path.join(DEST, 'manifest.json'), 'w'), indent=1)
    print(f"newly landed this run: {len(new)}  repo total: {len(manifest)}")
    return len(new), len(manifest)

if __name__ == '__main__':
    main()
