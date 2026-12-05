#!/usr/bin/env python3
"""Aggregate all CwProbe output into CODEWALKER_INVENTORY.md."""
import json, glob, os
from collections import defaultdict

REPO = os.path.expanduser("~/workspace/gta6-sports-league-mod")

def load_jsonl(path):
    rows = []
    if os.path.exists(path):
        for line in open(path):
            line = line.strip()
            if line:
                try: rows.append(json.loads(line))
                except Exception: pass
    return rows

probes = []
for name in ("probe_ws.jsonl", "probe_all.jsonl", "probe_batch1.jsonl",
             "probe_rosa.jsonl", "probe_beach.jsonl", "probe_mai.jsonl"):
    for r in load_jsonl(f"/root/cw_stage2/results/{name}"):
        r["_src"] = name
        probes.append(r)

def keyf(r):
    return (r.get("archive") or "", r.get("rel") or r["file"])
seen = {}
for r in probes:
    seen[keyf(r)] = r
probes = list(seen.values())

girls = {}
for p in sorted(glob.glob(os.path.join(REPO, "models_source_library/manifests/*.json"))):
    try: d = json.load(open(p))
    except Exception: continue
    rig = (d.get("rig_skeleton") or "")
    if "GTA" not in rig and "gta" not in (d.get("source") or "").lower():
        continue
    girls[d["slug"]] = d

arch2slugs = defaultdict(list)
for slug, d in girls.items():
    for a in d.get("source_archives", []):
        arch2slugs[a["file"]].append(slug)

arch_files = defaultdict(list)
loose_files = []
for r in probes:
    if r.get("archive"):
        arch_files[r["archive"]].append(r)
    else:
        loose_files.append(r)

def summarize_file(r):
    t = r.get("type") or os.path.splitext(r["file"])[1].lstrip(".")
    base = os.path.basename(r.get("rel") or r["file"])
    if not r.get("ok"):
        return f"  - `{base}` - **READ ERROR**: {(r.get('error') or '')[:110]}"
    if t in ("ydd", "ydr"):
        ds = r.get("drawables") or []
        parts = []
        for d in ds:
            parts.append(f"{d.get('name')} ({d.get('models', 0)} models, {d.get('geometries', 0)} geoms, {d.get('vertices', 0)} verts, {len(d.get('textures') or [])} embedded tex)")
        return f"  - `{base}` - drawable(s): " + "; ".join(parts)
    if t == "yft":
        sk = r.get("skeleton") or {}
        return f"  - `{base}` - skeleton: {sk.get('boneCount', '?')} bones, frag `{r.get('fragName')}`"
    if t == "ytd":
        tx = r.get("textures") or []
        return f"  - `{base}` - texture dictionary: {len(tx)} textures (" + ", ".join(
            f"{x['name']} {x['w']}x{x['h']}" for x in tx[:6]) + (", ..." if len(tx) > 6 else "") + ")"
    if t == "ymt":
        return f"  - `{base}` - meta root `{r.get('metaRoot')}` (CodeWalker XML dump: {r.get('xmlChars', '?')} chars)"
    return f"  - `{base}` - {t}"

inv_dir = os.path.join(REPO, "builds/codewalker_inventory")
p1 = {}
pp = os.path.join(inv_dir, "extract_progress.jsonl")
if os.path.exists(pp):
    for l in open(pp):
        try:
            d = json.loads(l); p1[d["archive"]] = d
        except Exception: pass
p2 = {}
for pf in ("progress2.jsonl", "progress3.jsonl", "progress4.jsonl"):
    for r in load_jsonl(f"/root/cw_stage2/results/{pf}"):
        if r.get("probed") or "final" in r.get("status", "") or "cleanup" in r.get("status", ""):
            p2[r["archive"]] = r
        else:
            p2.setdefault(r["archive"], r)

all_archives = sorted(set(list(arch2slugs) + list(arch_files)))
L = []
L.append("# CODEWALKER INVENTORY - the GTA-format girls, read by CodeWalker itself")
L.append("")
L.append("Run 2026-12-04 on this box, headless: **CodeWalker.Core** (dexyfex/CodeWalker,")
L.append("master commit 485d56be, cloned to `from_repos/codewalker/`) built with the")
L.append("box's .NET 8 SDK and driven by `from_repos/codewalker-harness/` (CwProbe).")
L.append("Supporting tools fetched the same day: unrar 7.11 (rarlab) and py7zr,")
L.append("in `~/workspace/.tools/`. The boss's own CodeWalker30_dev46 release zip")
L.append("stays in `downloads/tools/`.")
L.append("")
L.append("Every file below was **opened and parsed by CodeWalker's own code** -")
L.append("drawable names, geometry and vertex counts, skeleton bone counts and")
L.append("names, texture names/sizes/formats, and .ymt contents are read from the")
L.append("binaries, not from filenames or the old manifests.")
L.append("")
n_ok = sum(1 for r in probes if r.get("ok"))
n_err = sum(1 for r in probes if not r.get("ok"))
L.append(f"**Totals: {len(probes)} GTA files probed - {n_ok} opened clean, {n_err} read errors (named below). {len(all_archives)} source archives covered.**")
L.append("")
L.append("## Per-archive results")
L.append("")
for arch in all_archives:
    slugs = arch2slugs.get(arch, [])
    names = ", ".join(girls[s].get("girl", s) for s in slugs) or "(unattributed)"
    L.append(f"### {arch}")
    L.append(f"Girls: {names}")
    rec = p2.get(arch) or p1.get(arch) or {}
    status = rec.get("status", "")
    if status:
        L.append(f"Status: {status}")
    files = sorted(arch_files.get(arch, []), key=lambda r: (r.get("rel") or r["file"]))
    if files:
        for r in files:
            L.append(summarize_file(r))
    elif status != "no GTA-format files inside":
        L.append("  - (no probe rows - see status)")
    L.append("")
L.append("## Loose GTA files already on disk (extracted before this run)")
L.append("")
for r in sorted(loose_files, key=lambda r: r["file"]):
    rel = os.path.relpath(r["file"], REPO) if r["file"].startswith("/") else r["file"]
    L.append(f"- `{rel}`")
    L.append(summarize_file(r).replace("  - ", "  "))
L.append("")
L.append("## Girls whose source is NOT on this box")
L.append("")
L.append("These girls' manifests name no archive in `downloads/` - their source is")
L.append("the boss's own GTA 5 game files (stock peds), which live only in his PC")
L.append("install. CodeWalker cannot read what is not here; the route is unchanged")
L.append("(his PC with OpenIV/CodeWalker, per PC_STEPS.md).")
L.append("")
for slug, d in sorted(girls.items()):
    if not d.get("source_archives"):
        L.append(f"- **{d.get('girl')}** ({slug}) - {(d.get('notes') or '')[:130]}")
L.append("")
summary = {"files_probed": len(probes), "files_ok": n_ok, "files_error": n_err,
           "archives": len(all_archives),
           "errors": [{"file": r.get("rel") or r["file"], "error": (r.get("error") or "")[:200]}
                      for r in probes if not r.get("ok")]}
open("/root/cw_stage2/results/inventory_summary.json", "w").write(json.dumps(summary, indent=1))
open("/root/cw_stage2/results/CODEWALKER_INVENTORY.md", "w").write("\n".join(L) + "\n")
print(f"probes={len(probes)} ok={n_ok} err={n_err} archives={len(all_archives)}")
print("wrote /root/cw_stage2/results/CODEWALKER_INVENTORY.md")
