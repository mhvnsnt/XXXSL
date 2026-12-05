#!/usr/bin/env python3
"""Phase 2 driver: for every GTA-manifest archive not yet staged in the
workspace, extract GTA files to /tmp staging, probe them with CwProbe,
dump .ymt XML conversions, then release the staging. All outputs in /tmp:
  /tmp/probe_all.jsonl   - one probe JSON per file
  /tmp/ymtxml/<name>.xml - CodeWalker XML for every .ymt found
  /tmp/progress2.jsonl   - per-archive record
Usage: phase2.py [start] [count]   (indices into the sorted archive list)
"""
import json, glob, os, subprocess, sys

REPO = os.path.expanduser("~/workspace/gta6-sports-league-mod")
WS_STAGE = os.path.join(REPO, "builds/codewalker_inventory/staging")
UNRAR = os.path.expanduser("~/workspace/.tools/bin/unrar")
DLL = os.path.join(REPO, "from_repos/codewalker-harness/bin/Release/net8.0/CwProbe.dll")
DOTNET = os.path.expanduser("~/.dotnet/dotnet")
EXTS = (".ydd", ".yft", ".ymt", ".ytd", ".ydr", ".rpf")
TMP_STAGE = "/tmp/cw_stage"
os.makedirs(TMP_STAGE, exist_ok=True)
os.makedirs("/tmp/ymtxml", exist_ok=True)

env = dict(os.environ, DOTNET_ROOT=os.path.expanduser("~/.dotnet"))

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

def run(cmd, timeout=300):
    return subprocess.run(cmd, capture_output=True, text=True,
                          stdin=subprocess.DEVNULL, timeout=timeout, env=env)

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

prog = open("/tmp/progress2.jsonl", "a")
probes = open("/tmp/probe_all.jsonl", "a")
for fname in todo:
    slugs = archs[fname]
    stem = os.path.splitext(fname)[0]
    entry = {"archive": fname, "girls": slugs}
    if os.path.isdir(os.path.join(WS_STAGE, stem)):
        entry["status"] = "staged in workspace (phase 1)"
        prog.write(json.dumps(entry) + "\n"); prog.flush()
        print("WS-STAGED:", fname, flush=True)
        continue
    path = dl_index.get(fname)
    if path is None:
        entry["status"] = "ARCHIVE NOT FOUND in downloads/"
        prog.write(json.dumps(entry) + "\n"); prog.flush()
        print("MISSING:", fname, flush=True)
        continue
    ext = os.path.splitext(fname)[1].lower()
    try:
        listing = list_zip(path) if ext == ".zip" else list_rar(path) if ext == ".rar" else list_7z(path) if ext == ".7z" else None
        if listing is None:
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
        print("NONE:", fname, flush=True)
        continue
    dest = os.path.join(TMP_STAGE, stem)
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
            got += [os.path.join(root, f) for f in files]
        entry["extracted"] = sorted(os.path.relpath(x, dest) for x in got)
        # probe everything extracted
        outp = f"/tmp/probe_{abs(hash(fname))}.jsonl"
        r = run([DOTNET, DLL, "batch", dest, outp], 600)
        nprobe = 0
        if os.path.exists(outp):
            with open(outp) as f:
                for line in f:
                    d = json.loads(line)
                    d["archive"] = fname
                    d["rel"] = os.path.relpath(d["file"], dest)
                    probes.write(json.dumps(d) + "\n")
                    nprobe += 1
            os.remove(outp)
        entry["probed"] = nprobe
        # ymt -> xml conversions
        for x in got:
            if x.lower().endswith(".ymt"):
                rel = os.path.relpath(x, dest).replace("/", "__")
                run([DOTNET, DLL, "ymtxml", x, f"/tmp/ymtxml/{stem}__{rel}.xml"], 120)
        entry["status"] = "extracted+probed (staging released)"
    except Exception as e:
        entry["status"] = f"EXTRACT/PROBE FAILED: {type(e).__name__}: {e}"
    # release staging
    subprocess.run(["rm", "-rf", dest])
    prog.write(json.dumps(entry) + "\n"); prog.flush()
    print(f"{fname}: {entry['status']} ({entry.get('probed', 0)} probed)", flush=True)
prog.close(); probes.close()
print("phase2 chunk done")
