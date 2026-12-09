#!/usr/bin/env python3
"""Fallback verifier: reassemble a binaries-pieces slug via the Contents API
raw route (the git-blobs route intermittently returns oversized payloads).
Usage: offload_verify_contents.py <slug_repo_path> <local_file>
Appends a PASS/FAIL line to offload_verify_log.txt."""
import hashlib, json, subprocess, sys

REPO = "mhvnsnt/XXXSL"
LOG = "/home/hatch/workspace/xxxsl-wiring/offload_verify_log.txt"

def gh_raw(path):
    import time
    last = b""
    for attempt in range(12):
        r = subprocess.run(["gh", "api", "--allow-escape-sequences",
                            f"repos/{REPO}/contents/{path}",
                            "-H", "Accept: application/vnd.github.raw"],
                           capture_output=True)
        if r.returncode == 0 and r.stdout:
            return r.stdout
        last = (r.stderr or b"")[:200]
        time.sleep(15 * (attempt + 1))
    raise RuntimeError(f"fetch failed {path} after 12 attempts: {last!r}")

def main():
    slug_path, local = sys.argv[1], sys.argv[2]
    man = json.loads(gh_raw(f"{slug_path}/manifest.json"))
    whole = hashlib.sha256()
    ok = True
    for p in man["pieces"]:
        data = gh_raw(f"{slug_path}/{p['name']}")
        h = hashlib.sha256(data).hexdigest()
        if len(data) != p["size"] or h != p["sha256"]:
            print(f"FAIL {p['name']}: got size {len(data)} sha {h[:12]} want size {p['size']} sha {p['sha256'][:12]}")
            ok = False
            break
        whole.update(data)
    slug = slug_path.rstrip("/").split("/")[-1]
    if ok and whole.hexdigest() == man["sha256"]:
        lh = hashlib.sha256(open(local, "rb").read()).hexdigest()
        if lh == man["sha256"]:
            import os
            line = f"{slug} PASS {slug_path} == {local} ({os.path.getsize(local)} bytes, sha256 {lh}...) [contents-API reassembly]"
            print(line)
            with open(LOG, "a") as f:
                f.write(line + "\n")
            return 0
    print(f"FAIL {slug}: whole-hash mismatch or local mismatch")
    with open(LOG, "a") as f:
        f.write(f"{slug} FAIL contents-API reassembly check\n")
    return 1

if __name__ == "__main__":
    sys.exit(main())
