"""Build SPLIT Kaggle notebooks: Lilith-only first, then Tifa v2 lean.

Why split (Dec 11 evening): combined batch died exit 137 (OOM) ~10 s
into EXPORT TIFA after Cells 1-6 passed; interactive same shape.
Lilith (52 keys, 108 MB blend) proves route + checkpoints output alone.
Tifa v2 uses lean lane3_export.py (diff-only flag writes, needed-only
view-layer prep, unused images freed, RSS logged per step), Blender
--threads 2, monitored subprocess (real exit code, child RSS polled),
checkpoint JSON after every stage, split pieces BEFORE renders,
renders non-fatal last. Exporter settings unchanged, morphs True/True.

Run: python3 build_kaggle_split.py
Writes kaggle_lilith_only.ipynb + kaggle_tifa_v2.ipynb
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
MANIFEST = "/home/hatch/workspace/xxxsl-work/split-upload/manifest.json"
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
    "# Env check + memory baseline\n"
    "!free -h; df -h /kaggle/working | tail -1; python3 --version\n"
    "mem_kb = int(open('/proc/meminfo').read().split('MemTotal:')[1].split()[0])\n"
    "print('Total RAM: %.1f GB' % (mem_kb / 1024 / 1024))\n"
    "assert mem_kb >= 8 * 1024 * 1024, 'STOP: under 8 GB RAM'\n"
    "import os; os.makedirs('/kaggle/working/tifa-lilith', exist_ok=True)\n"
    "print('ENV OK')")

INSTALL = (
    "# Install Blender 5.2.0 (version that verified 9,188 / 52 on Colab)\n"
    "import os, subprocess\n"
    "BLENDER = None\n"
    "for base in ('/opt/blender', '/kaggle/working/blender'):\n"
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
    "open('/kaggle/working/tifa-lilith-blender.txt', 'w').write(BLENDER + '\\n')\n"
    "print('Blender 5.2.0 OK', BLENDER)")

CHECKPOINT = (
    "import hashlib, json, os, time\n"
    "WORK = '/kaggle/working/tifa-lilith'\n"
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


def download_cell(names, model):
    chunks, full = chunks_for(names)
    return code(
        "# Download + reassemble + SHA-verify ONLY this model's sources (%d chunks).\n"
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
        "checkpoint('%s', 'sources_verified', {'files': list(FULL)})\n"
        "print('SOURCES VERIFIED')" % model)


def count_cell(model, blend, keys, meshes, bones, images):
    return code(
        "# Count source shape keys — must match verified source exactly.\n"
        "import json, subprocess\n"
        "BLENDER = open('/kaggle/working/tifa-lilith-blender.txt').read().strip()\n"
        "r = subprocess.run([BLENDER, '--background', '--threads', '2', '--python',\n"
        "  '/kaggle/working/tifa-lilith/lane3_count.py', '--',\n"
        "  '/kaggle/working/tifa-lilith/%s', '/kaggle/working/tifa-lilith/%s-count.json'],\n"
        "  capture_output=True, text=True)\n"
        "print(r.stdout[-2000:]); print(r.stderr[-2000:])\n"
        "assert r.returncode == 0, 'count failed rc=%%d' %% r.returncode\n"
        "c = json.load(open('/kaggle/working/tifa-lilith/%s-count.json'))\n"
        "print('SOURCE', c['shape_keys_total'], 'keys', c['meshes'], 'meshes', c['bones'], 'bones', c['images'], 'images', c['shape_keys_muted'], 'muted')\n"
        "assert c['shape_keys_total'] == %d and c['meshes'] == %d and c['bones'] == %d and c['images'] == %d, 'STOP source differs'\n"
        % (blend, model, model, keys, meshes, bones, images)
        + CHECKPOINT
        + "checkpoint('%s', 'counted', {'keys': %d})\nprint('COUNT MATCHES %d')" % (model, keys, keys))


def export_cell(model, blend, keys):
    return code(
        "# EXPORT %s — monitored subprocess: real exit code, child RSS polled,\n"
        "# lean prep logs RSS per step. --threads 2 caps parallel image/morph\n"
        "# work memory. Exit 137 = OOM kill, named here, never hidden by a pipe.\n"
        "import os, subprocess, time\n" % model.upper()
        + CHECKPOINT
        + "BLENDER = open('/kaggle/working/tifa-lilith-blender.txt').read().strip()\n"
        "env = dict(os.environ, MALLOC_ARENA_MAX='2')\n"
        "log_path = WORK + '/%s-export.log'\n"
        "with open(log_path, 'w') as logf:\n"
        "    p = subprocess.Popen([BLENDER, '--background', '--threads', '2', '--python',\n"
        "        WORK + '/lane3_export.py', '--', WORK + '/%s', WORK + '/%s.glb',\n"
        "        WORK + '/%s-export.json'], stdout=logf, stderr=subprocess.STDOUT, env=env)\n"
        "    peak = 0; t0 = time.time()\n"
        "    while p.poll() is None:\n"
        "        try:\n"
        "            for line in open('/proc/%%d/status' %% p.pid):\n"
        "                if line.startswith('VmRSS:'):\n"
        "                    peak = max(peak, int(line.split()[1]) / 1024)\n"
        "        except Exception: pass\n"
        "        print('export running t=%%.0fs child RSS peak %%.0f MB' %% (time.time() - t0, peak), flush=True)\n"
        "        time.sleep(10)\n"
        "print(open(log_path).read()[-4000:])\n"
        "print('EXPORT rc=%%d peakRSS=%%.0f MB elapsed=%%.0fs' %% (p.returncode, peak, time.time() - t0))\n"
        "assert p.returncode == 0, 'EXPORT FAILED rc=%%d (137=OOM kill) — see %s-export.log above' %% (p.returncode, '%s')\n"
        "checkpoint('%s', 'exported', {'glb_bytes': os.path.getsize(WORK + '/%s.glb'), 'peak_rss_mb': round(peak)})\n"
        % (model, blend, model, model, model, model, model, model)
        + "print('EXPORT DONE')")


def verify_cell(model, keys):
    return code(
        "# Verify GLB read-back: morphs must equal source exactly.\n"
        "import json, subprocess\n"
        "r = subprocess.run(['python3', '/kaggle/working/tifa-lilith/verify_glb.py',\n"
        "  '/kaggle/working/tifa-lilith/%s.glb', '/kaggle/working/tifa-lilith/%s-verify.json'],\n"
        "  capture_output=True, text=True)\n"
        "print(r.stdout[-2000:]); assert r.returncode == 0, r.stderr[-2000:]\n"
        "got = json.load(open('/kaggle/working/tifa-lilith/%s-verify.json'))['morph_targets_comparable_total']\n"
        "print('GLB morphs', got, 'expected', %d)\n"
        "assert got == %d, 'MORPH MISMATCH'\n" % (model, model, model, keys, keys)
        + CHECKPOINT
        + "checkpoint('%s', 'verified', {'morphs': %d})\nprint('VERIFIED %d = %d')" % (model, keys, keys, keys))


def split_cell(model):
    return code(
        "# Split GLB <=50 MB pieces + manifest (streaming, whole GLB never in RAM).\n"
        "# Checkpoint output BEFORE renders so a render failure loses nothing.\n"
        "import hashlib, json, os\n"
        + CHECKPOINT
        + "os.makedirs(WORK + '/out', exist_ok=True)\n"
        "glb = WORK + '/%s.glb'; CHUNK = 50 * 1024 * 1024\n"
        "pieces = []; whole = hashlib.sha256(); total = 0; idx = 0\n"
        "with open(glb, 'rb') as f:\n"
        "    while True:\n"
        "        data = f.read(CHUNK)\n"
        "        if not data: break\n"
        "        whole.update(data); total += len(data)\n"
        "        pname = '%s.glb.part%%02d' %% idx; idx += 1\n"
        "        open(WORK + '/out/' + pname, 'wb').write(data)\n"
        "        pieces.append({'file': pname, 'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest()})\n"
        "manifest = {'model': '%s', 'glb_bytes': total, 'glb_sha256': whole.hexdigest(), 'pieces': pieces}\n"
        "json.dump(manifest, open(WORK + '/out/manifest-%s.json', 'w'), indent=1)\n"
        "print('%s', total, 'bytes ->', len(pieces), 'pieces sha', whole.hexdigest())\n"
        "checkpoint('%s', 'split', {'pieces': len(pieces), 'glb_sha256': whole.hexdigest()})\n"
        % (model, model, model, model, model, model)
        + "print('SPLIT CHECKPOINT DONE — download out/ + reports now')")


def stills_cell(model, blend):
    return code(
        "# Stills LAST and non-fatal: GLB already checkpointed above.\n"
        "import json, os, subprocess\n"
        "BLENDER = open('/kaggle/working/tifa-lilith-blender.txt').read().strip()\n"
        "WORK = '/kaggle/working/tifa-lilith'\n"
        "os.makedirs(WORK + '/stills', exist_ok=True)\n"
        "summary = []\n"
        "for mode in ('bare', 'clothed'):\n"
        "    for angle in ('front', 'three-quarter'):\n"
        "        png = '%%s/stills/%s_%%s_%%s.png' %% (WORK, mode, angle)\n"
        "        try:\n"
        "            r = subprocess.run([BLENDER, '--background', '--threads', '2', '--python',\n"
        "                WORK + '/render_still.py', '--', WORK + '/%s', png, mode, angle],\n"
        "                capture_output=True, text=True, timeout=1800)\n"
        "            print(png, 'rc', r.returncode)\n"
        "            if r.returncode == 0: summary.append(json.load(open(png + '.json')))\n"
        "        except Exception as e:\n"
        "            print('STILL FAILED (non-fatal)', png, e)\n"
        "json.dump(summary, open(WORK + '/renders-%s.json', 'w'), indent=1)\n"
        "print('STILLS DONE', len(summary), 'of 4')" % (model, blend, model))


def writefiles():
    return [code("%%writefile /kaggle/working/tifa-lilith/" + n + "\n" + scripts[n])
            for n in ("lane3_count.py", "lane3_export.py", "verify_glb.py", "render_still.py")]


def notebook(cells, out):
    nb = {"cells": cells,
          "metadata": {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
                       "language_info": {"name": "python", "version": "3.12"}},
          "nbformat": 4, "nbformat_minor": 5}
    for i, c in enumerate(nb["cells"]):
        c["id"] = "cell-%02d" % (i + 1)
    with open(out, "w") as f:
        json.dump(nb, f, indent=1)
    print("wrote %s (%d cells, %d bytes)" % (out, len(cells), os.path.getsize(out)))


# --- Lilith only: small job first, checkpoint output ---
cells = [md("# Lilith ONLY — LANE3 export (52 morphs), checkpointed\n\n"
            "Small job first after combined batch OOM (exit 137 in EXPORT TIFA). "
            "Private, CPU, Internet ON, Save & Run All batch. Links expire Dec 13 12:42 CST. "
            "Download lilith.glb + out/ pieces + reports + checkpoint-lilith.json when done."),
         code(ENV), code(INSTALL)] + writefiles() + [
         download_cell(["Lilith_V2.0.blend"], "lilith"),
         count_cell("lilith", "Lilith_V2.0.blend", 52, 48, 697, 63),
         export_cell("lilith", "Lilith_V2.0.blend", 52),
         verify_cell("lilith", 52),
         split_cell("lilith"),
         stills_cell("lilith", "Lilith_V2.0.blend"),
         code("!ls -la /kaggle/working/tifa-lilith/*.glb /kaggle/working/tifa-lilith/*.json /kaggle/working/tifa-lilith/out/ && sha256sum /kaggle/working/tifa-lilith/lilith.glb")]
notebook(cells, os.path.join(HERE, "kaggle_lilith_only.ipynb"))

# --- Tifa v2 lean ---
cells = [md("# Tifa v2 LEAN — LANE3 export (9,188 morphs), checkpointed\n\n"
            "Lean prep: diff-only flag writes, needed-only view-layer prep, unused "
            "images freed, RSS logged per step, --threads 2, monitored subprocess. "
            "Exporter settings unchanged morphs True/True. Private, CPU, Internet ON, "
            "Save & Run All batch. Links expire Dec 13 12:42 CST."),
         code(ENV), code(INSTALL)] + writefiles() + [
         download_cell(["tifa5_v1_11_0.blend", "tifa5_textures_v11.zip"], "tifa"),
         code("# Extract Tifa textures next to blend\n"
              "import zipfile\n"
              "with zipfile.ZipFile('/kaggle/working/tifa-lilith/tifa5_textures_v11.zip') as z:\n"
              "    z.extractall('/kaggle/working/tifa-lilith/tifa_textures')\n"
              "    print('extracted', len(z.namelist()), 'files')"),
         count_cell("tifa", "tifa5_v1_11_0.blend", 9188, 176, 915, 226),
         export_cell("tifa", "tifa5_v1_11_0.blend", 9188),
         verify_cell("tifa", 9188),
         split_cell("tifa"),
         stills_cell("tifa", "tifa5_v1_11_0.blend"),
         code("!ls -la /kaggle/working/tifa-lilith/*.glb /kaggle/working/tifa-lilith/*.json /kaggle/working/tifa-lilith/out/ && sha256sum /kaggle/working/tifa-lilith/tifa.glb")]
notebook(cells, os.path.join(HERE, "kaggle_tifa_v2.ipynb"))
