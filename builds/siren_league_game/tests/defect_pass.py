#!/usr/bin/env python3
"""Numeric defect pass over secondary_physics_capture samples.csv.

For every tracked secondary-motion bone (tail tip, hair tip, soft
bones) this checks the four failure modes the QA rule cares about:
  - NaN / missing samples        (simulation blew up)
  - zero travel                   (bone is NOT actually simulated)
  - teleports                     (per-frame step > 0.25 m: a snap)
  - floor penetration             (world y far below the mat)
and prints travel ranges so a human can judge the motion is alive.
Usage: defect_pass.py <samples.csv>
"""
import csv
import math
import sys

path = sys.argv[1]
rows = list(csv.reader(open(path)))
header, data = rows[0], rows[1:]
print(f"frames sampled: {len(data)}")
bones = []
for i in range(1, len(header), 3):
    bones.append((header[i][:-2], i))
problems = 0
for name, i in bones:
    pts = []
    nan = 0
    for r in data:
        try:
            p = tuple(float(r[j]) for j in (i, i + 1, i + 2))
        except (ValueError, IndexError):
            nan += 1
            continue
        if any(math.isnan(v) or math.isinf(v) for v in p):
            nan += 1
            continue
        pts.append(p)
    if not pts:
        print(f"  {name}: NO VALID SAMPLES")
        problems += 1
        continue
    xs, ys, zs = zip(*pts)
    steps = [math.dist(pts[k], pts[k - 1]) for k in range(1, len(pts))]
    rng = (max(xs) - min(xs), max(ys) - min(ys), max(zs) - min(zs))
    travel = max(rng)
    max_step = max(steps) if steps else 0.0
    mean_step = sum(steps) / len(steps) if steps else 0.0
    flags = []
    if nan:
        flags.append(f"NaN/missing={nan}")
    if travel < 0.01:
        flags.append("NO TRAVEL (not simulated?)")
    if max_step > 0.25:
        flags.append(f"TELEPORT max_step={max_step:.3f} m")
    if min(ys) < -0.05:
        flags.append(f"BELOW FLOOR min_y={min(ys):.3f}")
    status = "OK " if not flags else "FLAG"
    if flags:
        problems += 1
    print(f"  [{status}] {name}: range=({rng[0]:.3f},{rng[1]:.3f},{rng[2]:.3f}) m "
          f"mean_step={mean_step:.4f} max_step={max_step:.3f} min_y={min(ys):.3f} "
          + " ".join(flags))
print("RESULT:", "CLEAN" if problems == 0 else f"{problems} bone(s) flagged")
