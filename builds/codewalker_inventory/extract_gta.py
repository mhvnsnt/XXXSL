#!/usr/bin/env python3
"""Extract GTA-format files (.ydd/.yft/.ymt/.ytd/.ydr/.rpf) from every unique
source archive named by the GTA-family manifests, into
builds/codewalker_inventory/staging/<archive_stem>/.
Resilient: per-archive timeouts, stdin closed (no password prompts),
incremental progress log at builds/codewalker_inventory/extract_progress.jsonl,
skips archives already staged. Run with the tools venv python (py7zr).
Usage: extract_gta.py [start_index] [count]   (chunked runs)
"""
import json, glob, os, subprocess, sys

REPO = os.path.expanduser("~/workspace/gta6-sports-league-mod")
INV = os.path.join(REPO, "builds/codewalker_inventory")
STAGE = os.path.join(INV, "staging")
UNRAR = os.path.expanduser("~/workspace/.tools/bin/unrar")
EXTS = (".ydd", ".yft", ".ymt", ".ytd", ".ydr", ".rpf")
PROGRESS = os.path.join(INV, "extract_progress.jsonl")

dl_index = {}
for root, _dirs, files in os.walk(os.path.join(REPO, "downloads")):
    for f in files:
        dl_index.setdefault(f, os.path.join(root, f))

archs = {}
for p in sorted(glob.glob(os.path.join(REPO, "models_source_library/manifests/*.json"))):
    try:
        d = json.load(open(p))
    except Exception:
        continue
    rig = (d.get("rig_skeleton") or "")
    if "GTA" not in rig and "gta" not in (d.get("source") or "").lower():
        continue
    for a in d.get("source_archives", []):
        archs.setdefault(a["file"], []).append(d.get("slug"))

names = sorted(archs)
start = int(sys.argv[1]) if len(sys.argv) > 1 else 0
count = int(sys.argv[2]) if len(sys.argv) > 2 else len(names)
todo = names[start:start + count]
print(f"archives total {len(names)}; this chunk: {len(todo)} from index {start}", flush=True)
os.makedirs(STAGE, exist_ok=True)

def run(cmd, timeout=240):
    return subprocess.run(cmd, capture_output=True, text=True,
                          stdin=subprocess.DEVNULL, timeout=timeout)

def list_zip(path):
    out = run(["unzip", "-l", path], 120)
    res = []
    for line in out.stdout.splitlines():
        parts = line.split(None, 3)
        if len(parts) == 4 and parts[0].isdigit():
            res.append(parts[3])
    return res

def list_rar(path):
    out = run([UNRAR, "lb", "-p-", path], 120)
    return [l.strip() for l in out.stdout.splitlines() if l.strip()]

def list_7z(path):
    import py7zr
    with py7zr.SevenZipFile(path, "r") as z:
        return z.getnames()

done = 0
with open(PROGRESS, "a") as prog:
    for fname in todo:
        slugs = archs[fname]
        stem = os.path.splitext(fname)[0]
        dest = os.path.join(STAGE, stem)
        entry = {"archive": fname, "girls": slugs}
        already = []
        if os.path.isdir(dest):
            for root, _d, files in os.walk(dest):
                already += [os.path.join(root, f) for f in files]
        if already:
            entry["status"] = "already staged"
            entry["extracted"] = sorted(os.path.relpath(x, dest) for x in already)
            prog.write(json.dumps(entry) + "\n"); prog.flush()
            print(f"SKIP (staged): {fname}", flush=True)
            continue
        path = dl_index.get(fname)
        if path is None:
            entry["status"] = "ARCHIVE NOT FOUND in downloads/"
            prog.write(json.dumps(entry) + "\n"); prog.flush()
            print("MISSING:", fname, flush=True)
            continue
        ext = os.path.splitext(fname)[1].lower()
        try:
            if ext == ".zip":
                listing = list_zip(path)
            elif ext == ".rar":
                listing = list_rar(path)
            elif ext == ".7z":
                listing = list_7z(path)
            else:
                entry["status"] = f"unsupported archive type {ext}"
                prog.write(json.dumps(entry) + "\n"); prog.flush()
                continue
        except Exception as e:
            entry["status"] = f"LIST FAILED: {type(e).__name__}: {e}"
            prog.write(json.dumps(entry) + "\n"); prog.flush()
            print("LIST FAIL:", fname, e, flush=True)
            continue
        gta = [n for n in listing if n.lower().endswith(EXTS)]
        entry["entries_total"] = len(listing)
        entry["gta_files"] = gta
        entry["rpf_files"] = [n for n in gta if n.lower().endswith(".rpf")]
        if not gta:
            entry["status"] = "no GTA-format files inside"
            prog.write(json.dumps(entry) + "\n"); prog.flush()
            print(f"NONE: {fname}", flush=True)
            continue
        os.makedirs(dest, exist_ok=True)
        try:
            if ext == ".zip":
                run(["unzip", "-o", "-q", path, *[f"*{e}" for e in EXTS], "-d", dest], 600)
            elif ext == ".rar":
                run([UNRAR, "x", "-inul", "-o+", "-p-", path, *[f"*{e}" for e in EXTS], dest + "/"], 600)
            elif ext == ".7z":
                import py7zr
                with py7zr.SevenZipFile(path, "r") as z:
                    z.extract(path=dest, targets=gta)
            got = []
            for root, _d, files in os.walk(dest):
                got += [os.path.relpath(os.path.join(root, f), dest) for f in files]
            entry["extracted"] = sorted(got)
            entry["status"] = "extracted" if got else "no GTA files extracted"
        except Exception as e:
            entry["status"] = f"EXTRACT FAILED: {type(e).__name__}: {e}"
        prog.write(json.dumps(entry) + "\n"); prog.flush()
        done += 1
        print(f"{fname}: {entry['status']} ({len(entry.get('extracted', []))} files)", flush=True)
print(f"chunk done: {done} newly processed")
