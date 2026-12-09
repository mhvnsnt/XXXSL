#!/usr/bin/env python3
"""Verify a binaries-pieces slug by fetching each piece from its
raw.githubusercontent.com download_url (the route that proved reliable for
female-draenei piece-003 after the git-blobs and contents-API routes kept
failing on transport errors). Usage:
  offload_verify_rawurl.py <slug_repo_path> <local_file>"""
import hashlib, json, os, subprocess, sys

REPO = "mhvnsnt/XXXSL"
LOG = "/home/hatch/workspace/xxxsl-wiring/offload_verify_log.txt"

def gh(*args):
    import time
    last = ""
    for attempt in range(8):
        r = subprocess.run(["gh", "api", *args], capture_output=True, text=True)
        if r.returncode == 0 and r.stdout.strip():
            return r.stdout
        last = (r.stderr or "")[:200]
        time.sleep(20 * (attempt + 1))
    raise RuntimeError(f"gh api failed: {args}: {last}")

def main():
    slug_path, local = sys.argv[1], sys.argv[2]
    slug = slug_path.rstrip("/").split("/")[-1]
    man = json.loads(gh("repos/" + REPO + "/contents/" + slug_path + "/manifest.json",
                        "-H", "Accept: application/vnd.github.raw"))
    whole = hashlib.sha256()
    for p in man["pieces"]:
        url = gh("repos/" + REPO + "/contents/" + slug_path + "/" + p["name"],
                 "--jq", ".download_url").strip()
        out = f"/tmp/{slug}-{p['name']}.bin"
        r = subprocess.run(["curl", "-sL", "--retry", "8", "--retry-all-errors",
                            "--retry-delay", "10", "--connect-timeout", "30",
                            url, "-o", out], capture_output=True)
        data = open(out, "rb").read()
        os.remove(out)
        h = hashlib.sha256(data).hexdigest()
        print(f"{p['name']}: size {len(data)} sha {h[:12]} (want {p['size']} {p['sha256'][:12]})", flush=True)
        if len(data) != p["size"] or h != p["sha256"]:
            line = f"{slug} FAIL {p['name']} via raw-url route"
            print(line); open(LOG, "a").write(line + "\n"); return 1
        whole.update(data)
    if whole.hexdigest() != man["sha256"]:
        print(f"{slug} FAIL whole-hash mismatch"); return 1
    lh = hashlib.sha256(open(local, "rb").read()).hexdigest()
    if lh != man["sha256"]:
        print(f"{slug} FAIL local mismatch"); return 1
    line = (f"{slug} PASS {slug_path} == {local} ({os.path.getsize(local)} bytes, "
            f"sha256 {lh}...) [raw-url reassembly]")
    print(line); open(LOG, "a").write(line + "\n"); return 0

if __name__ == "__main__":
    sys.exit(main())
