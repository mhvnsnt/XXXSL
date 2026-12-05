#!/usr/bin/env python3
"""Final pass: 4 failed archives + 3 remaining RPF archives, staging in /root."""
import json, os, subprocess
REPO = os.path.expanduser("~/workspace/gta6-sports-league-mod")
UNRAR = os.path.expanduser("~/workspace/.tools/bin/unrar")
DLL = "/tmp/cwh/bin/Release/net8.0/CwProbe.dll"
DOTNET = os.path.expanduser("~/.dotnet/dotnet")
EXTS = (".ydd", ".yft", ".ymt", ".ytd", ".ydr", ".rpf")
STAGE = "/root/cw_stage2/work"
RES = "/root/cw_stage2/results"
env = dict(os.environ, DOTNET_ROOT=os.path.expanduser("~/.dotnet"))
dl = {}
for root, _d, files in os.walk(os.path.join(REPO, "downloads")):
    for f in files:
        dl.setdefault(f, os.path.join(root, f))

def run(cmd, timeout=600):
    return subprocess.run(cmd, capture_output=True, text=True, stdin=subprocess.DEVNULL, timeout=timeout, env=env)

def list_of(path, ext):
    if ext == ".zip":
        out = run(["unzip", "-l", path], 120)
        res = []
        for line in out.stdout.splitlines():
            parts = line.split(None, 3)
            if len(parts) == 4 and parts[0].isdigit():
                res.append(parts[3])
        return res
    if ext == ".rar":
        out = run([UNRAR, "lb", "-p-", path], 120)
        return [l.strip() for l in out.stdout.splitlines() if l.strip()]
    import py7zr
    with py7zr.SevenZipFile(path, "r") as z:
        return z.getnames()

def extract_some(path, ext, targets, dest):
    if ext == ".zip":
        esc = [t.replace("[", "[[]") for t in targets]
        run(["unzip", "-o", "-q", path, *esc, "-d", dest])
    elif ext == ".rar":
        run([UNRAR, "x", "-inul", "-o+", "-p-", path, *targets, dest + "/"])
    else:
        import py7zr
        with py7zr.SevenZipFile(path, "r") as z:
            z.extract(path=dest, targets=targets)

probes = open(f"{RES}/probe_all.jsonl", "a")
prog = open(f"{RES}/progress4.jsonl", "a")

def probe_dir(dest, archive, relbase=""):
    outp = f"{RES}/probe_tmp.jsonl"
    if os.path.exists(outp):
        os.remove(outp)
    run([DOTNET, DLL, "batch", dest, outp])
    n = 0
    if os.path.exists(outp):
        for line in open(outp):
            d = json.loads(line)
            d["archive"] = archive
            d["rel"] = relbase + os.path.relpath(d["file"], dest)
            probes.write(json.dumps(d) + "\n")
            n += 1
        os.remove(outp)
    probes.flush()
    return n

def ymt_dumps(dest, stem):
    os.makedirs("/root/cw_stage2/ymtxml", exist_ok=True)
    for root, _d, files in os.walk(dest):
        for f in files:
            if f.lower().endswith(".ymt"):
                x = os.path.join(root, f)
                rel = os.path.relpath(x, dest).replace("/", "__")
                run([DOTNET, DLL, "ymtxml", x, f"/root/cw_stage2/ymtxml/{stem}__{rel}.xml"], 120)

def do_archive(fname, group=8):
    path = dl[fname]
    ext = os.path.splitext(fname)[1].lower()
    stem = os.path.splitext(fname)[0]
    gta = [n for n in list_of(path, ext) if n.lower().endswith(EXTS)]
    dest = os.path.join(STAGE, stem)
    total = 0
    for i in range(0, len(gta), group):
        os.makedirs(dest, exist_ok=True)
        extract_some(path, ext, gta[i:i + group], dest)
        ymt_dumps(dest, stem)
        total += probe_dir(dest, fname)
        subprocess.run(["rm", "-rf", dest])
    prog.write(json.dumps({"archive": fname, "status": "final: extracted+probed (grouped)", "probed": total}) + "\n")
    prog.flush()
    print(f"{fname}: {total} probed", flush=True)

def do_rpf(arch, inner):
    path = dl[arch]
    ext = os.path.splitext(arch)[1].lower()
    tmpd = os.path.join(STAGE, "rpfstage")
    subprocess.run(["rm", "-rf", tmpd]); os.makedirs(tmpd, exist_ok=True)
    extract_some(path, ext, [inner], tmpd)
    rpf_file = os.path.join(tmpd, inner)
    if not os.path.exists(rpf_file):
        prog.write(json.dumps({"archive": arch, "status": f"final: RPF {inner} NOT extracted"}) + "\n"); prog.flush()
        print(arch, "RPF not extracted", flush=True)
        return
    outd = os.path.join(STAGE, "rpfout")
    subprocess.run(["rm", "-rf", outd]); os.makedirs(outd, exist_ok=True)
    # recursive rpf extraction: repeat until no new .rpf appears unprocessed
    queue = [rpf_file]
    seen = set()
    while queue:
        cur = queue.pop(0)
        if cur in seen:
            continue
        seen.add(cur)
        rel = os.path.relpath(cur, tmpd if cur == rpf_file else outd)
        target = outd if cur == rpf_file else os.path.dirname(cur) + "_x"
        if cur != rpf_file:
            target = cur[:-4] + "_out"
            os.makedirs(target, exist_ok=True)
        r = run([DOTNET, DLL, "rpfextract", cur, target])
        print(" ", (r.stdout or "").strip(), flush=True)
        for root, _d, files in os.walk(target):
            for f in files:
                if f.lower().endswith(".rpf"):
                    queue.append(os.path.join(root, f))
    ymt_dumps(outd, os.path.splitext(arch)[0] + "_rpf")
    n = probe_dir(outd, arch, relbase=f"[rpf:{os.path.basename(inner)}] ")
    prog.write(json.dumps({"archive": arch, "status": f"final: RPF {inner} opened+probed (recursive)", "probed": n}) + "\n")
    prog.flush()
    print(f"{arch}: RPF probed {n}", flush=True)
    subprocess.run(["rm", "-rf", tmpd, outd])

os.makedirs(STAGE, exist_ok=True)
for a in ["Xmas_u_f_y_spyactress.7z", "Ped-Collection-2022-Part-01.7z",
          "Peds-Collection-2021.7z", "Tourist_02.7z"]:
    try:
        do_archive(a)
    except Exception as ex:
        print("FAIL", a, type(ex).__name__, ex, flush=True)
        prog.write(json.dumps({"archive": a, "status": f"final FAILED: {ex}"}) + "\n"); prog.flush()
for arch, inner in [
    ("Realistic-Naked-Body-AddOn_realnakedbody_add-on_1.0.zip", "realnakedbody[add-on]1.0/mpnaked/dlc.rpf"),
    ("Sophia-Addon-Ped_Sophia.rar", "StreamedSP/dlcpacks/sophia/dlc.rpf"),
    ("Wonderful-Amanda_Aamanda_2021.7z", "Aamanda 2021/x64e.rpf"),
]:
    try:
        do_rpf(arch, inner)
    except Exception as ex:
        print("RPF FAIL", arch, type(ex).__name__, ex, flush=True)
        prog.write(json.dumps({"archive": arch, "status": f"final RPF FAILED: {ex}"}) + "\n"); prog.flush()
probes.close(); prog.close()
print("final pass done")
