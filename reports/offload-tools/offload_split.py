#!/usr/bin/env python3
"""Split a file into 20 MiB pieces + manifest.json in the established
binaries-pieces schema. Usage:
  offload_split.py <local_file> <stage_dir> <original_filename> <what> [downloaded_as]
Prints JSON with sha256/size/piece_count.
"""
import hashlib, json, os, sys

PIECE = 20971520

def sha256_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 22), b""):
            h.update(chunk)
    return h.hexdigest()

def main():
    src, stage, orig, what = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
    downloaded_as = sys.argv[5] if len(sys.argv) > 5 else None
    os.makedirs(stage, exist_ok=True)
    total = os.path.getsize(src)
    whole = sha256_of(src)
    pieces = []
    idx = 0
    with open(src, "rb") as f:
        while True:
            data = f.read(PIECE)
            if not data:
                break
            name = f"piece-{idx:03d}"
            with open(os.path.join(stage, name), "wb") as o:
                o.write(data)
            pieces.append({"name": name, "size": len(data),
                           "sha256": hashlib.sha256(data).hexdigest()})
            idx += 1
    man = {"original_filename": orig, "total_size_bytes": total, "sha256": whole,
           "piece_size_bytes": PIECE, "piece_count": len(pieces), "pieces": pieces,
           "reassemble": f"cat piece-* > {orig}", "landed": "2026-12-09",
           "what": what}
    if downloaded_as:
        man["downloaded_as"] = downloaded_as
    with open(os.path.join(stage, "manifest.json"), "w") as o:
        json.dump(man, o, indent=2)
    print(json.dumps({"file": orig, "size": total, "sha256": whole,
                      "pieces": len(pieces), "stage": stage}))

if __name__ == "__main__":
    main()
