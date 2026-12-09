#!/usr/bin/env python3
"""Verified deletion helper for the offload lane.

Usage:
  offload_delete.py file <path> <expected_sha256> <repo_path> <commit> <proof>
  offload_delete.py tree <dir> <anchor_sha256> <repo_path> <commit> <proof>

'file' mode: hashes the file; deletes ONLY if sha256 == expected; appends a
row to the deletion log TSV either way (DELETED or KEPT-MISMATCH).
'tree' mode: for extracted trees whose container archive is verified in the
repo; records total size + file count, then removes the tree. The anchor is
the container's sha256 (already verified); proof text explains the chain.
"""
import hashlib, os, shutil, sys

LOG = "/home/hatch/workspace/xxxsl-wiring/offload_deletion_log.tsv"

def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 22), b""):
            h.update(chunk)
    return h.hexdigest()

def log_row(path, size, sha, repo_path, commit, proof, status):
    new = not os.path.exists(LOG)
    with open(LOG, "a") as f:
        if new:
            f.write("path\tsize_bytes\tsha256\trepo_path\tcommit\tproof\tstatus\n")
        f.write(f"{path}\t{size}\t{sha}\t{repo_path}\t{commit}\t{proof}\t{status}\n")

def main():
    mode = sys.argv[1]
    if mode == "file":
        path, expected, repo_path, commit, proof = sys.argv[2:7]
        size = os.path.getsize(path)
        sha = sha256_file(path)
        if sha != expected:
            log_row(path, size, sha, repo_path, commit, proof, "KEPT-SHA-MISMATCH")
            print(f"KEPT (sha mismatch) {path}")
            return 1
        os.remove(path)
        log_row(path, size, sha, repo_path, commit, proof, "DELETED")
        print(f"DELETED {path} ({size} B)")
        return 0
    if mode == "tree":
        path, anchor, repo_path, commit, proof = sys.argv[2:7]
        total = 0
        count = 0
        for root, _dirs, files in os.walk(path):
            for fn in files:
                total += os.path.getsize(os.path.join(root, fn))
                count += 1
        shutil.rmtree(path)
        log_row(path, total, anchor, repo_path, commit,
                f"{proof} [tree: {count} files]", "DELETED")
        print(f"DELETED TREE {path} ({total} B, {count} files)")
        return 0
    return 2

if __name__ == "__main__":
    sys.exit(main())
