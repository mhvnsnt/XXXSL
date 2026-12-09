#!/usr/bin/env python3
"""Resume-able streaming verification sweep for landed slugs.

Usage: offload_verify_sweep.py <tip_sha> <slug> [<slug> ...]
For each slug: reads its manifest from origin/main, finds the local file
by downloaded_as/original_filename under browser_downloads, and runs
offload_verify.py. Appends results to offload_verify_log.txt. Slugs that
already have a PASS line in the log are skipped.
"""
import subprocess, glob, json, base64, time, sys, os

LOG = "/home/hatch/workspace/xxxsl-wiring/offload_verify_log.txt"

def already_passed():
    done = set()
    if os.path.exists(LOG):
        for line in open(LOG):
            parts = line.split()
            if len(parts) >= 2 and parts[1] == "PASS":
                done.add(parts[0])
    return done

def main():
    tip = sys.argv[1]
    slugs = sys.argv[2:]
    done = already_passed()
    tree = json.loads(subprocess.run(
        ["gh", "api", f"repos/mhvnsnt/XXXSL/git/trees/{tip}?recursive=1"],
        capture_output=True, text=True).stdout)
    blobs = {t["path"]: t["sha"] for t in tree["tree"] if t["type"] == "blob"}
    log = open(LOG, "a")
    for slug in slugs:
        if slug in done:
            print(slug, "SKIP (already PASS)", flush=True)
            continue
        sha = blobs.get(f"binaries-pieces/binaries-pieces/{slug}/manifest.json")
        if not sha:
            print(slug, "NO MANIFEST ON MAIN", flush=True)
            continue
        m = None
        for _ in range(4):
            r = subprocess.run(["gh", "api", f"repos/mhvnsnt/XXXSL/git/blobs/{sha}"],
                               capture_output=True, text=True)
            if r.returncode == 0:
                m = json.loads(base64.b64decode(json.loads(r.stdout)["content"]))
                break
            time.sleep(2)
        if m is None:
            print(slug, "MANIFEST FETCH FAILED", flush=True)
            continue
        name = m.get("downloaded_as") or m.get("original_filename")
        cands = (glob.glob(f"/home/hatch/workspace/browser_downloads/*/{name}") +
                 glob.glob(f"/home/hatch/workspace/xxxsl-acquisition/*/{name}") +
                 glob.glob(f"/home/hatch/workspace/xxxsl-recovery/*/{name}") +
                 glob.glob(f"/home/hatch/workspace/xxxsl-recovery/*/*/{name}") + glob.glob(f"/home/hatch/workspace/xxxsl-pieces/*/{name}") + glob.glob(f"/home/hatch/workspace/xxxsl-acquisition/*/*/{name}"))
        if not cands:
            print(slug, "LOCAL NOT FOUND", name, flush=True)
            log.write(f"{slug} NOTFOUND {name}\n"); log.flush()
            continue
        r = subprocess.run(["python3", "/home/hatch/workspace/xxxsl-wiring/offload_verify.py",
                            f"binaries-pieces/binaries-pieces/{slug}", cands[0]],
                           capture_output=True, text=True)
        out = (r.stdout + r.stderr).strip().split("\n")[-1]
        print(slug, "->", out, flush=True)
        log.write(f"{slug} {out}\n"); log.flush()
    log.close()
    print("DONE")

if __name__ == "__main__":
    main()
