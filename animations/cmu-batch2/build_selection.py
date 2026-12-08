#!/usr/bin/env python3
"""Build the batch-2 selection: every BVH in the una-dinosauria/cmu-mocap
mirror clone, minus batch 1's 114, categorized from the CMU index with
batch-1 keyword rules (categorize.py)."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from categorize import categorize

ROOT = os.path.expanduser('~/workspace/xxxsl-recovery')
SRC = os.path.join(ROOT, 'cmu-full', 'src')

bvh_paths = []
for dirpath, _dirs, files in os.walk(SRC):
    for f in files:
        if f.lower().endswith('.bvh'):
            bvh_paths.append(os.path.join(dirpath, f))
print("mirror BVHs found:", len(bvh_paths))

done1 = {os.path.splitext(f)[0]
         for f in os.listdir(os.path.join(ROOT, 'cmu-batch1', 'bvh'))}
print("batch-1 BVHs excluded:", len(done1))

index = {(e['s'], e['t']): e
         for e in json.load(open(os.path.join(ROOT, 'cmu-batch2',
                                             'index_trials.json')))}
sel, not_in_index, bad_name = [], 0, []
for p in sorted(bvh_paths):
    base = os.path.splitext(os.path.basename(p))[0]
    m = re.fullmatch(r'(\d+)_(\d+)', base)
    if not m:
        bad_name.append(p)
        continue
    if base in done1:
        continue
    s, t = int(m.group(1)), int(m.group(2))
    e = index.get((s, t))
    if e is None:
        not_in_index += 1
        desc, header = '', ''
    else:
        desc, header = e['desc'], e['header']
    sel.append({'s': s, 't': t, 'desc': desc, 'header': header,
                'cat': categorize(desc, header),
                'bvh': os.path.relpath(p, SRC)})
print("batch-2 selection:", len(sel))
print("not in index (categorized misc/headerless):", not_in_index)
print("unparseable names:", bad_name)
from collections import Counter
print(Counter(e['cat'] for e in sel))
out = os.path.join(ROOT, 'cmu-batch2', 'selection2.json')
json.dump(sel, open(out, 'w'), indent=1)
print("wrote", out)
