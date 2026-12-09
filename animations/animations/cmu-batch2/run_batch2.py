#!/usr/bin/env python3
"""CMU batch-2 driver: one Blender process per clip (isolation),
parallel workers, resumable — skips clips whose per-clip JSON already
says "exported" and whose GLB exists. Uses batch 1's proven
retarget_cmu.py unchanged. Base GLB is only ever read."""
import json, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.expanduser('~/workspace/xxxsl-recovery')
B2 = os.path.join(ROOT, 'cmu-batch2')
SRC = os.path.join(ROOT, 'cmu-full', 'src')
BASE = os.path.join(ROOT, 'sources', 'quaternius-base-characters',
                    'quaternius-standard-female.glb')
BLENDER = os.path.expanduser('~/workspace/tools/blender-4.2.9/blender')
DRIVER = os.path.join(ROOT, 'cmu-batch1', 'retarget_cmu.py')
OUTDIR = os.path.join(B2, 'out')
WORK = os.path.join(B2, 'work')
os.makedirs(OUTDIR, exist_ok=True)
os.makedirs(WORK, exist_ok=True)

sel = json.load(open(os.path.join(B2, 'selection2.json')))
only = sys.argv[1] if len(sys.argv) > 1 else None  # optional limit

def cid_of(e):
    return f"{e['s']:02d}_{e['t']:02d}"

def run_one(e):
    cid = cid_of(e)
    out = os.path.join(OUTDIR, f"cmu_{cid}_{e['cat']}.glb")
    js = os.path.join(WORK, f"{cid}.json")
    if os.path.exists(js) and os.path.exists(out):
        try:
            if json.load(open(js)).get('status') == 'exported':
                return (cid, 'skip')
        except Exception:
            pass
    bvh = os.path.join(SRC, e['bvh'])
    cmd = [BLENDER, '-b', '--factory-startup', '-noaudio', '--python',
           DRIVER, '--', '--base', BASE, '--bvh', bvh, '--out', out,
           '--json', js, '--clipid', cid, '--category', e['cat']]
    r = subprocess.run(cmd, capture_output=True, text=True)
    ok = os.path.exists(js)
    status = 'failed'
    if ok:
        try:
            status = json.load(open(js)).get('status', 'failed')
        except Exception:
            status = 'failed'
    if status != 'exported':
        tail = [l for l in r.stdout.splitlines()
                if 'FAIL' in l or 'Error' in l][-2:]
        print(f"  {cid} {e['cat']}: {status} {tail}", flush=True)
    return (cid, status)

todo = sel[:int(only)] if only else sel
print(f"batch-2 clips to process: {len(todo)}", flush=True)
counts = {}
with ThreadPoolExecutor(max_workers=3) as ex:
    for i, (cid, status) in enumerate(ex.map(run_one, todo)):
        counts[status] = counts.get(status, 0) + 1
        if (i + 1) % 100 == 0:
            print(f"progress {i + 1}/{len(todo)}: {counts}", flush=True)
print("DRIVER DONE:", counts, flush=True)
