#!/usr/bin/env python3
"""Verify slugs against explicit local files: offload_verify_map.py slug=path [slug=path ...]
Appends PASS/FAIL lines to offload_verify_log.txt; skips slugs already PASS."""
import subprocess, os, sys

LOG = "/home/hatch/workspace/xxxsl-wiring/offload_verify_log.txt"
done = set()
for line in open(LOG):
    p = line.split()
    if len(p) >= 2 and p[1] == "PASS":
        done.add(p[0])
log = open(LOG, "a")
for arg in sys.argv[1:]:
    slug, path = arg.split("=", 1)
    if slug in done:
        print(slug, "SKIP (already PASS)", flush=True)
        continue
    if not os.path.exists(path):
        print(slug, "LOCAL MISSING", path, flush=True)
        continue
    r = subprocess.run(["python3", "/home/hatch/workspace/xxxsl-wiring/offload_verify.py",
                        f"binaries-pieces/binaries-pieces/{slug}", path],
                       capture_output=True, text=True)
    out = (r.stdout + r.stderr).strip().split("\n")[-1]
    print(slug, "->", out, flush=True)
    log.write(f"{slug} {out}\n"); log.flush()
log.close()
print("DONE")
