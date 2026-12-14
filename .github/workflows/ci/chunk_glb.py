#!/usr/bin/env python3
"""Chunk a GLB into 20,000,000-byte parts + MANIFEST.json (repo pattern).

Usage: chunk_glb.py <file.glb> <out_parts_dir> <original_repo_path>
MANIFEST format matches existing sets (selene.glb.parts verified
2026-12-14): original_path, size, sha256, encoding=raw, pieces,
piece_detail[{name,size,sha256,blob_sha}], reassembly_verified.
blob_sha is the git blob SHA-1 (sha1 of "blob <size>\\0" + bytes) so
post-upload verification matches the sweep's blob+size method.
Self-verifies: concatenated pieces hash == file hash, else exit 3.
"""
import hashlib
import json
import os
import sys

PIECE = 20_000_000


def sha256_bytes(data):
    return hashlib.sha256(data).hexdigest()


def blob_sha(data):
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def main():
    src, out_dir, original_path = sys.argv[1], sys.argv[2], sys.argv[3]
    os.makedirs(out_dir, exist_ok=True)
    whole = hashlib.sha256()
    pieces, detail = [], []
    size = 0
    with open(src, "rb") as f:
        i = 0
        while True:
            data = f.read(PIECE)
            if not data:
                break
            name = "part%03d" % i
            with open(os.path.join(out_dir, name), "wb") as pf:
                pf.write(data)
            whole.update(data)
            size += len(data)
            pieces.append(name)
            detail.append({"name": name, "size": len(data),
                           "sha256": sha256_bytes(data),
                           "blob_sha": blob_sha(data)})
            i += 1
    digest = whole.hexdigest()
    # Self-verify reassembly from the written pieces.
    check = hashlib.sha256()
    for name in pieces:
        with open(os.path.join(out_dir, name), "rb") as pf:
            for block in iter(lambda: pf.read(1 << 20), b""):
                check.update(block)
    if check.hexdigest() != digest or size != os.path.getsize(src):
        print("CHUNK FAIL: reassembly hash mismatch", file=sys.stderr)
        return 3
    manifest = {
        "original_path": original_path,
        "size": size,
        "sha256": digest,
        "encoding": "raw",
        "pieces": pieces,
        "piece_detail": detail,
        "reassembly_verified": True,
        "staged": "GitHub Actions export-girl workflow",
        "repo_dest": "source_chunks/" + original_path + ".parts/",
    }
    with open(os.path.join(out_dir, "MANIFEST.json"), "w") as mf:
        json.dump(manifest, mf, indent=1)
        mf.write("\n")
    print(f"chunked {src}: {size} B sha256 {digest} -> "
          f"{len(pieces)} parts in {out_dir} (reassembly verified)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
