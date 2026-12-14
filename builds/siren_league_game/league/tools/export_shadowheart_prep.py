#!/usr/bin/env python3
"""Shadowheart replacement export — PREP ONLY (2026-12-14).

Baker REMOVED-LOW-QUALITY by boss order 2026-12-14 12:26 CST; Shadowheart
takes her HellHounds bench slot ONLY after export + gate PASS + solo proof.
This script never runs Blender itself: it verifies retrieval + RAM floor
and prints the exact fire command for a sustained >=3.4 GB window.

Retrieval first (no local copy exists):
  repo mhvnsnt/XXXSL
  source_chunks/downloads_backup/Shadowheart_model.blend.parts/
    MANIFEST.json + part000-part015 -> Shadowheart_model.blend
    308,028,471 B sha256 0e1a064559aee05d39fce89495363fb5fc62832db40f0c2bf7c3d937430fc2bc
  source_chunks/downloads_backup/Shadowheart_textures.zip.parts/
    MANIFEST.json + part000-part023 -> Shadowheart_textures.zip
    475,897,476 B sha256 82b78c2541167a3148a2a30c2915ad1d1838722438994d2e3786e076fab90f9c
  Download via signed-in browser lane (no taps), reassemble with the fixed
  REASSEMBLE.py, hash-verify, unzip textures beside the blend, relink
  external textures in a WORKING COPY (original read-only).

Source floor: 516 bones, 754 unique keys / 3,486 instances.
Counts in == out, gate_glb PASS, defect gate, solo proof before counting.
Roster stays 7/204 until she passes.
"""
import hashlib
import os
import sys

EXPECT = {
    "Shadowheart_model.blend": (
        308028471,
        "0e1a064559aee05d39fce89495363fb5fc62832db40f0c2bf7c3d937430fc2bc"),
    "Shadowheart_textures.zip": (
        475897476,
        "82b78c2541167a3148a2a30c2915ad1d1838722438994d2e3786e076fab90f9c"),
}
RAM_FLOOR_GB = 3.4


def mem_available_gb():
    for line in open("/proc/meminfo"):
        if line.startswith("MemAvailable:"):
            return int(line.split()[1]) / 1048576.0
    return 0.0


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    src_dir = sys.argv[1] if len(sys.argv) > 1 else os.path.expanduser(
        "~/workspace/gta6-sports-league-mod/downloads")
    ok = True
    for name, (size, digest) in EXPECT.items():
        p = os.path.join(src_dir, name)
        if not os.path.exists(p):
            print(f"MISSING {p} — retrieve from repo chunks (see docstring)")
            ok = False
            continue
        actual = os.path.getsize(p)
        if actual != size:
            print(f"SIZE MISMATCH {name}: {actual} != {size}")
            ok = False
            continue
        if sha256(p) != digest:
            print(f"SHA MISMATCH {name}")
            ok = False
        else:
            print(f"OK {name} size+sha exact")
    ram = mem_available_gb()
    print(f"MemAvailable {ram:.2f} GB (floor {RAM_FLOOR_GB} GB sustained)")
    if ram < RAM_FLOOR_GB:
        print("RAM BLOCKED — do not start Blender.")
        ok = False
    if not ok:
        return 3
    print("FIRE (one Blender at a time, working copy with textures relinked):")
    print("  blender -b <shadowheart_working.blend> --python "
          "league/tools/export_girl_standard.py -- "
          "models/shadowheart.glb models/manifests/shadowheart.inventory.json")
    print("Then gate_glb.py, defect gate (+shadowheart), solo proof, "
          "package/roster/stats/attire wiring, registry export proof.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
