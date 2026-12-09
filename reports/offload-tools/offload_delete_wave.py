#!/usr/bin/env python3
"""Deletion wave for PASSed slugs: deletes every local copy whose sha256
matches the slug's manifest, across browser_downloads (via the sha map),
xxxsl-pieces, xxxsl-acquisition and xxxsl-recovery. Skips missing paths.
Usage: offload_delete_wave.py <slug> [<slug> ...]"""
import subprocess, json, os, glob, sys

D = "/home/hatch/workspace/xxxsl-wiring/offload_delete.py"
LOG = "/home/hatch/workspace/xxxsl-wiring/offload_verify_log.txt"
man = json.load(open("/home/hatch/workspace/xxxsl-wiring/offload_repo_manifests.json"))
sha_map = json.load(open("/home/hatch/workspace/xxxsl-wiring/offload_downloads_sha_map.json"))

passed = set()
for line in open(LOG):
    p = line.split()
    if len(p) >= 2 and p[1] == "PASS":
        passed.add(p[0])

# manifests landed by this lane (not in the pre-offload cache): read from stage dirs
stage_dirs = ["/home/hatch/workspace/xxxsl-wiring/offload_stage3",
              "/home/hatch/workspace/xxxsl-wiring/offload_stage5",
              "/home/hatch/workspace/xxxsl-wiring/offload_stage6",
              "/home/hatch/workspace/xxxsl-wiring/offload_stage7",
              "/home/hatch/workspace/xxxsl-wiring/offload_stage8",
              "/home/hatch/workspace/xxxsl-wiring/offload_stage9"]
extra = {}
for sd in stage_dirs:
    if os.path.isdir(sd):
        for slug in os.listdir(sd):
            mf = os.path.join(sd, slug, "manifest.json")
            if os.path.exists(mf):
                extra[slug] = json.load(open(mf))

_api_cache = {}
def manifest_for(slug):
    key = f"binaries-pieces/binaries-pieces/{slug}/manifest.json"
    if key in man:
        return man[key]
    if slug in extra:
        return extra[slug]
    # API fallback: fetch the manifest blob from origin/main
    import base64, time
    if "tree" not in _api_cache:
        tip = subprocess.run(["gh", "api", "repos/mhvnsnt/XXXSL/git/ref/heads/main",
                              "--jq", ".object.sha"], capture_output=True, text=True).stdout.strip()
        tr = subprocess.run(["gh", "api", f"repos/mhvnsnt/XXXSL/git/trees/{tip}?recursive=1"],
                            capture_output=True, text=True).stdout
        _api_cache["tree"] = {t["path"]: t["sha"] for t in json.loads(tr)["tree"] if t["type"] == "blob"}
    sha = _api_cache["tree"].get(key)
    if not sha:
        return None
    for _ in range(4):
        r = subprocess.run(["gh", "api", f"repos/mhvnsnt/XXXSL/git/blobs/{sha}"],
                           capture_output=True, text=True)
        if r.returncode == 0:
            return json.loads(base64.b64decode(json.loads(r.stdout)["content"]))
        time.sleep(2)
    return None

def run(args):
    r = subprocess.run(["python3", D] + args, capture_output=True, text=True)
    out = (r.stdout + r.stderr).strip()
    if out:
        print(out, flush=True)

for slug in sys.argv[1:]:
    if slug not in passed:
        print(f"{slug}: NOT PASS-verified, skipping", flush=True)
        continue
    m = manifest_for(slug)
    if not m:
        print(f"{slug}: no manifest found, skipping", flush=True)
        continue
    full = m["sha256"]
    name = m.get("downloaded_as") or m.get("original_filename")
    rp = f"binaries-pieces/binaries-pieces/{slug}/"
    proof = "streaming reassembly PASS (offload_verify, Dec 9)"
    # downloads copies via sha map
    for path in sha_map.get(full, []):
        if os.path.exists(path):
            run(["file", path, full, rp, "(see verify log)", proof])
    # pieces / acquisition / recovery copies by filename
    for pat in [f"/home/hatch/workspace/xxxsl-pieces/*/{name}",
                f"/home/hatch/workspace/xxxsl-acquisition/*/{name}",
                f"/home/hatch/workspace/xxxsl-acquisition/*/*/{name}",
                f"/home/hatch/workspace/xxxsl-recovery/*/{name}",
                f"/home/hatch/workspace/xxxsl-recovery/*/*/{name}",
                f"/home/hatch/workspace/xxxsl-wiring/signing-staging/*/{name}",
                f"/home/hatch/workspace/xxxsl-wiring/component-pilot/*/{name}"]:
        for path in glob.glob(pat):
            if os.path.isfile(path):
                run(["file", path, full, rp, "(see verify log)", proof])
print("WAVE DONE")
