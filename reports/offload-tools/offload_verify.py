#!/usr/bin/env python3
"""Verify a landed binaries-pieces slug against a local original file.

Usage: offload_verify.py <repo_slug_dir> <local_original>

Resolves blob SHAs from the origin/main tree (API), streams every piece
via the git blobs API (base64), checking each piece's sha256 against the
landed manifest and accumulating the whole-file sha256. PASS only if every
piece matches, the accumulated hash equals the manifest sha256, and the
manifest sha256 equals the local file's sha256. Exit 0 = PASS.
"""
import base64, hashlib, json, subprocess, sys

SLUG = "mhvnsnt/XXXSL"
_TOKEN = subprocess.run(["gh", "auth", "token"], capture_output=True,
                        text=True).stdout.strip()

def api(path, raw=False):
    last = None
    for attempt in range(8):
        r = subprocess.run(["curl", "-sL", "--fail", "--retry", "3",
                            "--retry-all-errors", "--connect-timeout", "30",
                            "-H", f"Authorization: token {_TOKEN}",
                            "-H", "Accept: application/vnd.github.raw" if raw else "Accept: application/vnd.github+json",
                            f"https://api.github.com/repos/{SLUG}/{path}"],
                           capture_output=True)
        if r.returncode == 0 and r.stdout:
            if raw:
                return r.stdout
            try:
                json.loads(r.stdout)
                return r.stdout
            except Exception as e:
                last = f"json parse: {e}"
                continue
        last = f"rc={r.returncode}"
    raise RuntimeError(f"api failed {path}: {last}")

def blob_bytes(sha):
    return api(f"git/blobs/{sha}", raw=True)

def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 22), b""):
            h.update(chunk)
    return h.hexdigest()

def main():
    repo_dir, local = sys.argv[1], sys.argv[2]
    tip = json.loads(api("git/ref/heads/main"))["object"]["sha"]
    tree = json.loads(api(f"git/trees/{tip}?recursive=1"))["tree"]
    blobs = {t["path"]: t["sha"] for t in tree if t["type"] == "blob"}
    man = json.loads(blob_bytes(blobs[f"{repo_dir}/manifest.json"]))
    local_sha = sha256_file(local)
    if local_sha != man["sha256"]:
        print(f"FAIL manifest sha != local sha: {man['sha256']} vs {local_sha}")
        return 1
    whole = hashlib.sha256()
    total = 0
    for p in man["pieces"]:
        data = blob_bytes(blobs[f"{repo_dir}/{p['name']}"])
        if len(data) != p["size"]:
            print(f"FAIL {p['name']}: size {len(data)} != {p['size']}")
            return 1
        if hashlib.sha256(data).hexdigest() != p["sha256"]:
            print(f"FAIL {p['name']}: piece sha mismatch")
            return 1
        whole.update(data)
        total += len(data)
    if total != man["total_size_bytes"] or whole.hexdigest() != man["sha256"]:
        print("FAIL reassembly hash mismatch")
        return 1
    print(f"PASS {repo_dir} == {local} ({total} bytes, sha256 {local_sha[:16]}…)")
    return 0

if __name__ == "__main__":
    sys.exit(main())
