#!/bin/bash
# CMU batch-1 driver: one Blender process per clip (isolation), then the
# independent GLB verifier over every output. Originals are read-only;
# the base hash is checked before and after.
set -u
cd ~/workspace/xxxsl-recovery/cmu-batch1
BASE=~/workspace/xxxsl-recovery/sources/quaternius-base-characters/quaternius-standard-female.glb
BL=~/workspace/tools/blender-4.2.9/blender
echo "BASE HASH BEFORE: $(sha256sum "$BASE")"
python3 - << 'EOF'
import json, subprocess, os
sel = json.load(open('selection.json'))
for e in sel:
    cid = f"{e['s']:02d}_{e['t']:02d}"
    out = f"cmu_{cid}_{e['cat']}.glb"
    js = f"work/{cid}.json"
    if os.path.exists(js):
        try:
            if json.load(open(js)).get('status') == 'exported':
                print("SKIP (done)", cid); continue
        except Exception:
            pass
    r = subprocess.run(['bash', '-c',
        f"~/workspace/tools/blender-4.2.9/blender -b --factory-startup -noaudio "
        f"--python retarget_cmu.py -- --base {os.path.expanduser('~/workspace/xxxsl-recovery/sources/quaternius-base-characters/quaternius-standard-female.glb')} "
        f"--bvh bvh/{cid}.bvh --out {out} --json {js} --clipid {cid} --category {e['cat']}"],
        capture_output=True, text=True)
    tail = [l for l in r.stdout.splitlines() if 'CMU EXPORT' in l or 'CMU-RETARGET FAIL' in l]
    print(cid, e['cat'], tail[-1] if tail else f"NO MARKER rc={r.returncode}")
EOF
echo "BASE HASH AFTER: $(sha256sum "$BASE")"
python3 verify_glb.py "$BASE" cmu_*.glb > work/verify_all.jsonl
python3 - << 'EOF'
import json, collections
rows = [json.loads(l) for l in open('work/verify_all.jsonl')]
print("verified files:", len(rows), collections.Counter(r['verdict'] for r in rows))
EOF
echo "BATCH DRIVER DONE"
