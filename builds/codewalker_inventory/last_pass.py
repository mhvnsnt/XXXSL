#!/usr/bin/env python3
"""Last pass: Tourist_02.7z full probe + light RPF openings (list + yft/ymt probe)."""
import json, os, subprocess
REPO = os.path.expanduser("~/workspace/gta6-sports-league-mod")
UNRAR = os.path.expanduser("~/workspace/.tools/bin/unrar")
DLL = "/tmp/cwh/bin/Release/net8.0/CwProbe.dll"
DOTNET = os.path.expanduser("~/.dotnet/dotnet")
EXTS = (".ydd", ".yft", ".ymt", ".ytd", ".ydr", ".rpf")
STAGE = "/root/cw_stage2/work2"
RES = "/root/cw_stage2/results"
env = dict(os.environ, DOTNET_ROOT=os.path.expanduser("~/.dotnet"))
dl = {}
for root, _d, files in os.walk(os.path.join(REPO, "downloads")):
    for f in files:
        dl.setdefault(f, os.path.join(root, f))

def run(cmd, timeout=600):
    return subprocess.run(cmd, capture_output=True, text=True, stdin=subprocess.DEVNULL, timeout=timeout, env=env)

def list7z(path):
    import py7zr
    with py7zr.SevenZipFile(path, "r") as z:
        return z.getnames()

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

# Tourist_02.7z in groups of 4
fname = "Tourist_02.7z"
path = dl[fname]
gta = [n for n in list7z(path) if n.lower().endswith(EXTS)]
dest = os.path.join(STAGE, "tourist")
total = 0
import py7zr
for i in range(0, len(gta), 4):
    os.makedirs(dest, exist_ok=True)
    with py7zr.SevenZipFile(path, "r") as z:
        z.extract(path=dest, targets=gta[i:i + 4])
    total += probe_dir(dest, fname)
    subprocess.run(["rm", "-rf", dest])
prog.write(json.dumps({"archive": fname, "status": "final: extracted+probed (grouped)", "probed": total}) + "\n"); prog.flush()
print(f"{fname}: {total} probed", flush=True)

# Light RPF openings
def light_rpf(arch, inner, extract_fn):
    tmpd = os.path.join(STAGE, "rpfstage")
    subprocess.run(["rm", "-rf", tmpd]); os.makedirs(tmpd, exist_ok=True)
    extract_fn(dl[arch], inner, tmpd)
    rpf_file = os.path.join(tmpd, inner)
    if not os.path.exists(rpf_file):
        prog.write(json.dumps({"archive": arch, "status": f"final: RPF {inner} NOT extracted"}) + "\n"); prog.flush()
        print(arch, "RPF not extracted", flush=True)
        return
    outd = os.path.join(STAGE, "rpfout")
    subprocess.run(["rm", "-rf", outd]); os.makedirs(outd, exist_ok=True)
    r = run([DOTNET, DLL, "rpfextract", rpf_file, outd])
    print(arch, "->", (r.stdout or "").strip(), (r.stderr or "").strip()[:150], flush=True)
    # probe only yft/ymt (the identity files); count the rest
    light = os.path.join(STAGE, "rpflight")
    subprocess.run(["rm", "-rf", light]); os.makedirs(light, exist_ok=True)
    cnt = 0
    for root, _d, files in os.walk(outd):
        for f in files:
            cnt += 1
            if f.lower().endswith((".yft", ".ymt")):
                rel = os.path.relpath(os.path.join(root, f), outd)
                dd = os.path.join(light, rel)
                os.makedirs(os.path.dirname(dd), exist_ok=True)
                subprocess.run(["cp", os.path.join(root, f), dd])
    n = probe_dir(light, arch, relbase=f"[rpf:{os.path.basename(inner)}] ")
    prog.write(json.dumps({"archive": arch, "status": f"final: RPF {inner} opened ({cnt} GTA files inside; yft/ymt probed)", "probed": n}) + "\n"); prog.flush()
    print(f"{arch}: RPF light probe {n}", flush=True)
    subprocess.run(["rm", "-rf", tmpd, outd, light])

def ex_zip(path, inner, dest):
    run(["unzip", "-o", "-q", path, inner.replace("[", "[[]"), "-d", dest])
def ex_rar(path, inner, dest):
    run([UNRAR, "x", "-inul", "-o+", "-p-", path, inner, dest + "/"])
def ex_7z(path, inner, dest):
    import py7zr
    with py7zr.SevenZipFile(path, "r") as z:
        z.extract(path=dest, targets=[inner])

light_rpf("Realistic-Naked-Body-AddOn_realnakedbody_add-on_1.0.zip",
          "realnakedbody[add-on]1.0/mpnaked/dlc.rpf", ex_zip)
light_rpf("Sophia-Addon-Ped_Sophia.rar", "StreamedSP/dlcpacks/sophia/dlc.rpf", ex_rar)
light_rpf("Wonderful-Amanda_Aamanda_2021.7z", "Aamanda 2021/x64e.rpf", ex_7z)
probes.close(); prog.close()
print("last pass done")
