"""Build Tifa-only Colab notebook v3 — selection-fix export.

Why v3 (Dec 12): Colab CPU export rc=0 produced tifa.glb 120,773,620 B
with only 14 meshes / 1,091 comparable morphs vs source 176 meshes /
9,188 keys (54 nonzero). Lean prep linked outfit meshes into the scene
collection but never called view_layer.update(), so select_set() raised
and was swallowed; use_selection exported only view-layer meshes.
lane3_export.py now links ALL meshes+armatures into the scene
collection, un-excludes/unhides every collection, updates the view
layer, and asserts selected == needed before exporting. Morphs
True/True unchanged, conditional flag writes retained.

Tifa only (Lilith already verified 52=52). Cells: env, Blender 5.2.0
install, writefiles (fixed exporter embedded), download chunks +
SHA-verify, extract textures, count assert 9,188/176/915/226, monitored
export, GLB verify comparable == 9,188 and meshes >= 54, split
<=50 MB + manifest, stills non-fatal, zip download checkpoint.
Links expire Dec 13, 2026 12:42 CST. Free Colab CPU only.
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
MANIFEST = "/home/hatch/workspace/xxxsl-work/split-upload/manifest.json"
WORK = "/content/tifa-v3"
with open(MANIFEST) as f:
    manifest = json.load(f)

scripts = {}
for name in ("lane3_count.py", "lane3_export.py", "verify_glb.py", "render_still.py"):
    with open(os.path.join(HERE, name)) as f:
        scripts[name] = f.read()
assert "export_morph=True" in scripts["lane3_export.py"]
assert "export_morph_normal=True" in scripts["lane3_export.py"]
assert "export_morph=False" not in scripts["lane3_export.py"]
assert "export_morph_normal=False" not in scripts["lane3_export.py"]
# Selection-fix markers must be in the embedded exporter.
assert "view_layer.update()" in scripts["lane3_export.py"]
assert "needed objects failed to select" in scripts["lane3_export.py"]
assert "scene_coll.objects.link(ob)" in scripts["lane3_export.py"]


def chunks_for(names):
    out, full = [], {}
    for entry in manifest["files"]:
        if entry["name"] not in names:
            continue
        full[entry["name"]] = {"sha256": entry["full_sha256"], "size": entry["size_bytes"]}
        for c in entry["chunks"]:
            out.append({"name": entry["name"], "file": c["file"], "url": c["url"],
                        "sha256": c["sha256"], "bytes": c["bytes"]})
    assert set(full) == set(names), (full.keys(), names)
    return out, full


def md(s):
    return {"cell_type": "markdown", "metadata": {}, "source": s}


def code(s):
    return {"cell_type": "code", "execution_count": None, "metadata": {},
            "outputs": [], "source": s}


ENV = (
    "# Env check + memory baseline (Colab CPU is fine: export is CPU work)\n"
    "!free -h; df -h /content | tail -1; python3 --version; nproc\n"
    "mem_kb = int(open('/proc/meminfo').read().split('MemTotal:')[1].split()[0])\n"
    "print('Total RAM: %.1f GB' % (mem_kb / 1024 / 1024))\n"
    "assert mem_kb >= 8 * 1024 * 1024, 'STOP: under 8 GB RAM'\n"
    "import os; os.makedirs('" + WORK + "', exist_ok=True)\n"
    "print('ENV OK')")

INSTALL = (
    "# Install Blender 5.2.0 (version that verified 9,188 / 52)\n"
    "import os, subprocess\n"
    "BLENDER = None\n"
    "for base in ('/opt/blender', '/content/blender'):\n"
    "    cand = base + '/blender'\n"
    "    if os.path.exists(cand):\n"
    "        BLENDER = cand; break\n"
    "    try:\n"
    "        os.makedirs(base, exist_ok=True)\n"
    "        t = os.path.join(base, '.writetest'); open(t, 'w').close(); os.remove(t)\n"
    "        BLENDER = cand; break\n"
    "    except Exception as e:\n"
    "        print('cannot use', base, '-', e)\n"
    "assert BLENDER, 'STOP: no writable Blender dir'\n"
    "if not os.path.exists(BLENDER):\n"
    "    ok = False\n"
    "    for u in ('https://download.blender.org/release/Blender5.2/blender-5.2.0-linux-x64.tar.xz',\n"
    "              'https://mirror.clarkson.edu/blender/release/Blender5.2/blender-5.2.0-linux-x64.tar.xz'):\n"
    "        r = subprocess.run(['curl', '-fL', '-o', '/tmp/blender.tar.xz', u])\n"
    "        if r.returncode == 0 and os.path.getsize('/tmp/blender.tar.xz') > 100_000_000:\n"
    "            ok = True; break\n"
    "    assert ok, 'STOP: Blender download failed'\n"
    "    subprocess.run(['tar', '-xf', '/tmp/blender.tar.xz', '-C', os.path.dirname(BLENDER), '--strip-components=1'], check=True)\n"
    "    os.remove('/tmp/blender.tar.xz')\n"
    "v = subprocess.run([BLENDER, '--version'], capture_output=True, text=True)\n"
    "print(v.stdout.splitlines()[0]); assert '5.2.0' in v.stdout\n"
    "open('/content/tifa-v3-blender.txt', 'w').write(BLENDER + '\\n')\n"
    "print('Blender 5.2.0 OK', BLENDER)")

CHECKPOINT = (
    "import hashlib, json, os, time\n"
    "WORK = '" + WORK + "'\n"
    "def sha256_file(p):\n"
    "    h = hashlib.sha256()\n"
    "    with open(p, 'rb') as f:\n"
    "        for b in iter(lambda: f.read(1 << 20), b''): h.update(b)\n"
    "    return h.hexdigest()\n"
    "def checkpoint(model, stage, extra=None):\n"
    "    path = os.path.join(WORK, 'checkpoint-%s.json' % model)\n"
    "    data = json.load(open(path)) if os.path.exists(path) else {'model': model, 'stages': {}}\n"
    "    data['stages'][stage] = dict({'time': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())}, **(extra or {}))\n"
    "    json.dump(data, open(path, 'w'), indent=1)\n"
    "    print('CHECKPOINT', model, stage, extra or '', flush=True)\n")


def download_cell():
    chunks, full = chunks_for(["tifa5_v1_11_0.blend", "tifa5_textures_v11.zip"])
    return code(
        "# Download + reassemble + SHA-verify Tifa sources (%d chunks).\n"
        "# Links expire Dec 13, 2026 12:42 CST. Mismatch fails loudly.\n"
        "import os, shutil, urllib.request\n" % len(chunks)
        + CHECKPOINT
        + "CHUNKS = " + json.dumps(chunks, indent=1) + "\n"
        + "FULL = " + json.dumps(full, indent=1) + "\n"
        "def fetch(url, dest, sha, nbytes):\n"
        "    if os.path.exists(dest) and sha256_file(dest) == sha:\n"
        "        print('have', dest); return\n"
        "    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})\n"
        "    with urllib.request.urlopen(req, timeout=300) as r, open(dest, 'wb') as f:\n"
        "        shutil.copyfileobj(r, f)\n"
        "    assert os.path.getsize(dest) == nbytes and sha256_file(dest) == sha, 'MISMATCH ' + dest\n"
        "    print('ok', dest)\n"
        "for c in CHUNKS:\n"
        "    fetch(c['url'], os.path.join(WORK, c['file']), c['sha256'], c['bytes'])\n"
        "for name, meta in FULL.items():\n"
        "    parts = sorted(f for f in os.listdir(WORK) if f.startswith(name + '.part'))\n"
        "    out = os.path.join(WORK, name)\n"
        "    with open(out, 'wb') as o:\n"
        "        for p in parts:\n"
        "            with open(os.path.join(WORK, p), 'rb') as i: shutil.copyfileobj(i, o)\n"
        "    assert os.path.getsize(out) == meta['size'] and sha256_file(out) == meta['sha256'], 'FULL MISMATCH ' + name\n"
        "    print('VERIFIED', name, meta['size'])\n"
        "    for p in parts: os.remove(os.path.join(WORK, p))  # scratch chunks, verified whole file kept\n"
        "checkpoint('tifa', 'sources_verified', {'files': list(FULL)})\n"
        "print('SOURCES VERIFIED')")


COUNT = code(
    "# Count source shape keys — must match verified source exactly.\n"
    "import json, subprocess\n"
    "BLENDER = open('/content/tifa-v3-blender.txt').read().strip()\n"
    "r = subprocess.run([BLENDER, '--background', '--threads', '2', '--python',\n"
    "  '" + WORK + "/lane3_count.py', '--',\n"
    "  '" + WORK + "/tifa5_v1_11_0.blend', '" + WORK + "/tifa-count.json'],\n"
    "  capture_output=True, text=True)\n"
    "print(r.stdout[-2000:]); print(r.stderr[-2000:])\n"
    "assert r.returncode == 0, 'count failed rc=%d' % r.returncode\n"
    "c = json.load(open('" + WORK + "/tifa-count.json'))\n"
    "print('SOURCE', c['shape_keys_total'], 'keys', c['meshes'], 'meshes', c['bones'], 'bones', c['images'], 'images', c['shape_keys_muted'], 'muted')\n"
    "assert c['shape_keys_total'] == 9188 and c['meshes'] == 176 and c['bones'] == 915 and c['images'] == 226, 'STOP source differs'\n"
    + CHECKPOINT
    + "checkpoint('tifa', 'counted', {'keys': 9188})\nprint('COUNT MATCHES 9188')")

EXPORT = code(
    "# EXPORT TIFA v3 selection-fix — monitored subprocess, real exit code,\n"
    "# child RSS polled. Exporter asserts selected == all 176 meshes +\n"
    "# armatures before exporting; partial selection fails loudly.\n"
    "# Expect log lines: LANE3 VIEW-LAYER PREP ... in view layer, missing: []\n"
    "# and LANE3 SELECTION: N selected of N needed, not selected: []\n"
    "import os, subprocess, time\n"
    + CHECKPOINT
    + "BLENDER = open('/content/tifa-v3-blender.txt').read().strip()\n"
    "env = dict(os.environ, MALLOC_ARENA_MAX='2')\n"
    "log_path = WORK + '/tifa-export.log'\n"
    "with open(log_path, 'w') as logf:\n"
    "    p = subprocess.Popen([BLENDER, '--background', '--threads', '2', '--python',\n"
    "        WORK + '/lane3_export.py', '--', WORK + '/tifa5_v1_11_0.blend', WORK + '/tifa.glb',\n"
    "        WORK + '/tifa-export.json'], stdout=logf, stderr=subprocess.STDOUT, env=env)\n"
    "    peak = 0; t0 = time.time()\n"
    "    while p.poll() is None:\n"
    "        try:\n"
    "            for line in open('/proc/%d/status' % p.pid):\n"
    "                if line.startswith('VmRSS:'):\n"
    "                    peak = max(peak, int(line.split()[1]) / 1024)\n"
    "        except Exception: pass\n"
    "        print('export running t=%.0fs child RSS peak %.0f MB' % (time.time() - t0, peak), flush=True)\n"
    "        time.sleep(10)\n"
    "print(open(log_path).read()[-6000:])\n"
    "print('EXPORT rc=%d peakRSS=%.0f MB elapsed=%.0fs' % (p.returncode, peak, time.time() - t0))\n"
    "assert p.returncode == 0, 'EXPORT FAILED rc=%d — see tifa-export.log above' % p.returncode\n"
    "checkpoint('tifa', 'exported', {'glb_bytes': os.path.getsize(WORK + '/tifa.glb'), 'peak_rss_mb': round(peak)})\n"
    "print('EXPORT DONE')")

VERIFY = code(
    "# Verify GLB read-back: comparable morphs must equal 9,188 exactly,\n"
    "# and mesh count must clear the 54 nonzero-key meshes (v2 shipped\n"
    "# 14 meshes / 1,091 morphs — that regression must fail here).\n"
    "import json, subprocess\n"
    "r = subprocess.run(['python3', '" + WORK + "/verify_glb.py',\n"
    "  '" + WORK + "/tifa.glb', '" + WORK + "/tifa-verify.json'],\n"
    "  capture_output=True, text=True)\n"
    "print(r.stdout[-3000:]); assert r.returncode == 0, r.stderr[-2000:]\n"
    "v = json.load(open('" + WORK + "/tifa-verify.json'))\n"
    "got = v['morph_targets_comparable_total']\n"
    "print('GLB morphs comparable', got, 'expected 9188; GLB meshes', v['meshes'], 'source meshes 176')\n"
    "assert got == 9188, 'MORPH MISMATCH %d != 9188' % got\n"
    "assert v['meshes'] >= 54, 'MESH COUNT REGRESSION: %d meshes' % v['meshes']\n"
    + CHECKPOINT
    + "checkpoint('tifa', 'verified', {'morphs': 9188, 'glb_meshes': v['meshes']})\n"
    "print('VERIFIED 9188 = 9188, meshes', v['meshes'])")

SPLIT = code(
    "# Split GLB <=50 MB pieces + manifest (streaming, whole GLB never in RAM).\n"
    "import hashlib, json, os\n"
    + CHECKPOINT
    + "os.makedirs(WORK + '/out', exist_ok=True)\n"
    "glb = WORK + '/tifa.glb'; CHUNK = 50 * 1024 * 1024\n"
    "pieces = []; whole = hashlib.sha256(); total = 0; idx = 0\n"
    "with open(glb, 'rb') as f:\n"
    "    while True:\n"
    "        data = f.read(CHUNK)\n"
    "        if not data: break\n"
    "        whole.update(data); total += len(data)\n"
    "        pname = 'tifa.glb.part%02d' % idx; idx += 1\n"
    "        open(WORK + '/out/' + pname, 'wb').write(data)\n"
    "        pieces.append({'file': pname, 'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest()})\n"
    "manifest = {'model': 'tifa', 'glb_bytes': total, 'glb_sha256': whole.hexdigest(), 'pieces': pieces}\n"
    "json.dump(manifest, open(WORK + '/out/manifest-tifa.json', 'w'), indent=1)\n"
    "print('tifa', total, 'bytes ->', len(pieces), 'pieces sha', whole.hexdigest())\n"
    "checkpoint('tifa', 'split', {'pieces': len(pieces), 'glb_sha256': whole.hexdigest()})\n"
    "print('SPLIT CHECKPOINT DONE')")

STILLS = code(
    "# Stills LAST and non-fatal: GLB already checkpointed above.\n"
    "import json, os, subprocess\n"
    "BLENDER = open('/content/tifa-v3-blender.txt').read().strip()\n"
    "WORK = '" + WORK + "'\n"
    "os.makedirs(WORK + '/stills', exist_ok=True)\n"
    "summary = []\n"
    "for mode in ('bare', 'clothed'):\n"
    "    for angle in ('front', 'three-quarter'):\n"
    "        png = '%s/stills/tifa_%s_%s.png' % (WORK, mode, angle)\n"
    "        try:\n"
    "            r = subprocess.run([BLENDER, '--background', '--threads', '2', '--python',\n"
    "                WORK + '/render_still.py', '--', WORK + '/tifa5_v1_11_0.blend', png, mode, angle],\n"
    "                capture_output=True, text=True, timeout=1800)\n"
    "            print(png, 'rc', r.returncode)\n"
    "            if r.returncode == 0: summary.append(json.load(open(png + '.json')))\n"
    "        except Exception as e:\n"
    "            print('STILL FAILED (non-fatal)', png, e)\n"
    "json.dump(summary, open(WORK + '/renders-tifa.json', 'w'), indent=1)\n"
    "print('STILLS DONE', len(summary), 'of 4')")

ZIP = code(
    "# DOWNLOAD zip: tifa.glb + out/ pieces + manifest + reports + stills\n"
    "# (sources/textures excluded). Whole GLB included: pieces verify it.\n"
    "import os, zipfile\n"
    "WORK = '" + WORK + "'; zp = '/content/tifa-v3-export.zip'\n"
    "with zipfile.ZipFile(zp, 'w', zipfile.ZIP_STORED) as z:\n"
    "    for root, dirs, files_ in os.walk(WORK):\n"
    "        dirs[:] = [d for d in dirs if d != 'tifa_textures']\n"
    "        for n in sorted(files_):\n"
    "            if n.endswith(('.blend', '.zip', '.py')): continue\n"
    "            p = os.path.join(root, n); z.write(p, os.path.relpath(p, WORK))\n"
    "print('zip', zp, os.path.getsize(zp), 'bytes')\n"
    "try:\n"
    "    from google.colab import files; files.download(zp)\n"
    "except Exception as e: print('download via Files panel:', zp, e)\n")

cells = [md("# Tifa ONLY v3 — LANE3 export selection fix (9,188 morphs)\n\n"
            "v2 shipped 14 meshes / 1,091 morphs: outfit meshes in excluded "
            "collections were linked but never selected (no view_layer.update(), "
            "select_set errors swallowed). Fixed exporter links ALL meshes+armatures "
            "into the scene collection, un-excludes/unhides every collection, updates "
            "the view layer, and asserts selected == needed before exporting. "
            "Blender 5.2.0 own glTF exporter, morphs True/True, verify comparable "
            "9,188=9,188 and meshes >= 54, split ≤50MB + manifest, stills last "
            "non-fatal, zip downloads at end. Links expire Dec 13, 2026 12:42 CST. "
            "Free Colab CPU only, nothing bought/deleted. Lilith already verified 52=52."),
         code(ENV), code(INSTALL)] + \
        [code("%%writefile " + WORK + "/" + n + "\n" + scripts[n])
         for n in ("lane3_count.py", "lane3_export.py", "verify_glb.py", "render_still.py")] + \
        [download_cell(),
         code("# Extract Tifa textures next to blend\n"
              "import zipfile\n"
              "with zipfile.ZipFile('" + WORK + "/tifa5_textures_v11.zip') as z:\n"
              "    z.extractall('" + WORK + "/tifa_textures')\n"
              "    print('extracted', len(z.namelist()), 'files')"),
         COUNT, EXPORT, VERIFY, SPLIT, STILLS, ZIP,
         code("!ls -lh " + WORK + "/*.glb " + WORK + "/out/ && sha256sum " + WORK + "/tifa.glb")]

nb = {"cells": cells,
      "metadata": {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
                   "language_info": {"name": "python", "version": "3.12"},
                   "colab": {"provenance": []}},
      "nbformat": 4, "nbformat_minor": 5}
for i, c in enumerate(nb["cells"]):
    c["id"] = "cell-%02d" % (i + 1)
out = os.path.join(HERE, "colab_tifa_v3.ipynb")
with open(out, "w") as f:
    json.dump(nb, f, indent=1)
print("wrote %s (%d cells, %d bytes)" % (out, len(cells), os.path.getsize(out)))
