"""Verify an exported GLB by reading the file itself (pure stdlib).

Run: python3 verify_glb.py <glb> [report_json]
Counts morph targets per mesh, meshes, materials, images, textures,
skins/joints, animations. Prints JSON + a human summary. Exits non-zero
if the file is not a valid GLB. Compare "morph_targets_total" against
the source shape-key count from lane3_count.py / lane3_export.py — they
must be EQUAL or the export failed.
"""
import json
import struct
import sys


def read_glb(path):
    with open(path, 'rb') as f:
        data = f.read()
    magic, version, length = struct.unpack('<III', data[:12])
    assert magic == 0x46546C67, "not a GLB file (bad magic)"
    assert version == 2, "unsupported glTF version %d" % version
    clen, ctype = struct.unpack('<II', data[12:20])
    assert ctype == 0x4E4F534A, "first chunk is not JSON"
    js = json.loads(data[20:20 + clen])
    return js, len(data)


def main():
    path = sys.argv[1]
    report_path = sys.argv[2] if len(sys.argv) > 2 else None
    js, size = read_glb(path)
    morph_per_mesh = {}
    morph_max_per_mesh = {}
    morph_total = 0
    inconsistent = []
    for mesh in js.get('meshes', []):
        counts = [len(prim.get('targets', [])) for prim in mesh.get('primitives', [])]
        n = sum(counts)
        morph_per_mesh[mesh.get('name', '?')] = n
        morph_max_per_mesh[mesh.get('name', '?')] = max(counts) if counts else 0
        morph_total += n
        if len(set(counts)) > 1:
            inconsistent.append(mesh.get('name', '?'))
    # Comparable total: sum over meshes of the max targets in ONE primitive.
    # (A mesh split into several primitives repeats its morphs in each one,
    # so the raw per-primitive sum over-counts. The per-mesh max is the
    # number to compare against the source shape-key count.)
    morph_comparable = sum(morph_max_per_mesh.values())
    skins = js.get('skins', [])
    joints = sum(len(s.get('joints', [])) for s in skins)
    report = {
        "glb": path,
        "glb_bytes": size,
        "meshes": len(js.get('meshes', [])),
        "materials": len(js.get('materials', [])),
        "images": len(js.get('images', [])),
        "textures": len(js.get('textures', [])),
        "skins": len(skins),
        "joints": joints,
        "animations": len(js.get('animations', [])),
        "accessors": len(js.get('accessors', [])),
        "morph_targets_total": morph_total,
        "morph_targets_comparable_total": morph_comparable,
        "morph_targets_per_mesh": morph_per_mesh,
        "morph_targets_per_mesh_max": morph_max_per_mesh,
        "morph_inconsistent_meshes": inconsistent,
    }
    if report_path:
        with open(report_path, 'w') as f:
            json.dump(report, f, indent=1)
    print("GLB VERIFY: %s — %d bytes, %d meshes, %d morph targets (comparable %d — compare THIS to the source shape-key count), %d materials, "
          "%d images, %d textures, %d skins, %d joints, %d animations"
          % (path, size, report["meshes"], morph_total, morph_comparable, report["materials"],
             report["images"], report["textures"], report["skins"], joints,
             report["animations"]))
    if inconsistent:
        print("WARNING: primitives disagree on morph count in meshes: %s" % inconsistent)
    print(json.dumps(report, indent=1))


if __name__ == '__main__':
    main()
