#!/usr/bin/env python3
"""Sofia redo: her RPF contents were written while the disk was at 100%.
Re-extract in small groups, probe, release. Appends fresh rows to
probe_all.jsonl (aggregator dedupe: later rows win)."""
import json, os, subprocess
REPO = os.path.expanduser("~/workspace/gta6-sports-league-mod")
DLL = "/tmp/cwh/bin/Release/net8.0/CwProbe.dll"
DOTNET = os.path.expanduser("~/.dotnet/dotnet")
UNRAR = os.path.expanduser("~/workspace/.tools/bin/unrar")
RES = "/root/cw_stage2/results"
BASE = "/root/cw_stage2/sofia2"
env = dict(os.environ, DOTNET_ROOT=os.path.expanduser("~/.dotnet"), TMPDIR="/root/cw_stage2/tmp")

def run(cmd, timeout=600):
    return subprocess.run(cmd, capture_output=True, text=True, stdin=subprocess.DEVNULL, timeout=timeout, env=env)

os.makedirs(BASE, exist_ok=True)
arch = os.path.join(REPO, "downloads/Sofia-Latina-Female_addon.rar")
run([UNRAR, "x", "-inul", "-o+", "-p-", arch, "sofialatinav9/sofiacustom/dlc.rpf", BASE + "/"])
dlc = os.path.join(BASE, "sofialatinav9/sofiacustom/dlc.rpf")
print("dlc.rpf size:", os.path.getsize(dlc), flush=True)
nest = os.path.join(BASE, "nest")
run([DOTNET, DLL, "rpfextract", dlc, nest])
rpfs = []
for root, _d, files in os.walk(nest):
    for f in files:
        if f.lower().endswith(".rpf"):
            rpfs.append(os.path.join(root, f))
print("nested rpfs:", [os.path.basename(r) for r in rpfs], flush=True)

probes = open(f"{RES}/probe_all.jsonl", "a")
GROUPS = ["sofia1.", "accs", "berd", "decl", "feet", "hair", "hand", "head",
          "jbib", "lowr", "task", "teef", "uppr", "prop"]
total = ok = 0
for rpf in rpfs:
    for g in GROUPS:
        outd = os.path.join(BASE, "g")
        subprocess.run(["rm", "-rf", outd])
        os.makedirs(outd, exist_ok=True)
        run([DOTNET, DLL, "rpfextract", rpf, outd, g])
        got = []
        for root, _d, files in os.walk(outd):
            got += [os.path.join(root, f) for f in files]
        if not got:
            continue
        outp = f"{RES}/probe_tmp.jsonl"
        if os.path.exists(outp):
            os.remove(outp)
        run([DOTNET, DLL, "batch", outd, outp])
        if os.path.exists(outp):
            for line in open(outp):
                d = json.loads(line)
                d["archive"] = "Sofia-Latina-Female_addon.rar"
                rel = os.path.relpath(d["file"], outd)
                d["rel"] = "[dlc.rpf] " + os.path.relpath(rpf, BASE) + "/" + rel
                probes.write(json.dumps(d) + "\n")
                total += 1
                ok += 1 if d.get("ok") else 0
            os.remove(outp)
        probes.flush()
        subprocess.run(["rm", "-rf", outd])
print(f"sofia redo: {total} rows, {ok} ok", flush=True)
probes.close()
with open(f"{RES}/progress4.jsonl", "a") as p:
    p.write(json.dumps({"archive": "Sofia-Latina-Female_addon.rar",
                        "status": f"final: dlc.rpf + nested RPFs opened+probed in groups (redo after disk-full truncation) - {total} files, {ok} clean"}) + "\n")
