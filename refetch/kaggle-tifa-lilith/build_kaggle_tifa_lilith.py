"""Build the self-contained Kaggle notebook for the Tifa + Lilith LANE3 re-exports.

Reads the split-upload manifest (33 chunk URLs + SHAs), the Lilith
textures manifest (verified in mhvnsnt/XXXSL), and the four scripts in
this folder, and writes kaggle_tifa_lilith_export.ipynb.

The notebook is fully self-contained: the scripts are embedded with
%%writefile, the 33 chunk URLs are embedded in the download cell, and
the Lilith textures piece list is embedded in its cell. The only
external fetches at run time are the Blender 5.2.0 tarball, the 33
Muse-link chunks, and (best-effort) the Lilith textures from GitHub.

This is the Kaggle rebuild of the Colab notebook that verified Tifa
(9,188 morphs) and Lilith (52 morphs) on Dec 9, 2026
(~/workspace/xxxsl-work/refetch/colab-export/tifa_lilith_export.ipynb).
The Colab exports themselves are LOST (the Drive copy never landed, the
Colab session is gone), so this notebook re-runs the same proven
procedure on Kaggle: same Blender 5.2.0, same LANE3 scripts (plus the
two documented fixes in lane3_count.py / lane3_export.py), same
6 JSON reports, plus renders and a repo-ready split manifest.

Run:  python3 build_kaggle_tifa_lilith.py
Check: python3 -c "import nbformat; nb=nbformat.read('kaggle_tifa_lilith_export.ipynb', as_version=4); nbformat.validate(nb); print('valid,', len(nb.cells), 'cells')"
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
MANIFEST = "/home/hatch/workspace/xxxsl-work/split-upload/manifest.json"
LILITH_TEX_MANIFEST = os.path.join(HERE, "lilith_textures_manifest.json")
OUT = os.path.join(HERE, "kaggle_tifa_lilith_export.ipynb")

with open(MANIFEST) as f:
    manifest = json.load(f)

# Flatten chunks: (file, name, url, sha, bytes, full_sha, full_size)
files = []
for entry in manifest["files"]:
    for c in entry["chunks"]:
        files.append({
            "name": entry["name"],
            "file": c["file"],
            "url": c["url"],
            "sha256": c["sha256"],
            "bytes": c["bytes"],
            "full_sha256": entry["full_sha256"],
            "full_size": entry["size_bytes"],
        })

scripts = {}
for name in ("lane3_count.py", "lane3_export.py", "verify_glb.py",
             "render_still.py"):
    with open(os.path.join(HERE, name)) as f:
        scripts[name] = f.read()

# The LANE3 rule, enforced at build time: morphs can never be off.
assert "export_morph=True" in scripts["lane3_export.py"]
assert "export_morph_normal=True" in scripts["lane3_export.py"]
assert "export_morph=False" not in scripts["lane3_export.py"]
assert "export_morph_normal=False" not in scripts["lane3_export.py"]

with open(LILITH_TEX_MANIFEST) as f:
    lilith_tex = json.load(f)

CHUNKS_JSON = json.dumps(files, indent=1)
FULL = {e["name"]: {"sha256": e["full_sha256"], "size": e["size_bytes"]}
        for e in manifest["files"]}
FULL_JSON = json.dumps(FULL, indent=1)
LILITH_TEX_JSON = json.dumps(lilith_tex, indent=1)


def md(source):
    # source stays a plain string (NOT split into lines): splitting with
    # split("\n") drops the line endings, and joining the list back
    # glues every line together. The Colab builder made that mistake;
    # this builder keeps the string intact, like build_kaggle_generic.py.
    return {"cell_type": "markdown", "metadata": {}, "source": source}


def code(source):
    return {"cell_type": "code", "execution_count": None, "metadata": {},
            "outputs": [], "source": source}


cells = []

cells.append(md(
    "# Tifa + Lilith — LANE3 GLB re-export on Kaggle (Blender's own exporter)\n"
    "\n"
    "Re-exports Tifa Lockhart and Lilith v2.0 from their source `.blend` files with "
    "Blender's own glTF 2.0 exporter (Khronos glTF-Blender-IO, ships inside Blender) "
    "using the LANE3 procedure: open the source as-is, unmute EVERY shape key, "
    "unhide hidden meshes, export with morphs on.\n"
    "\n"
    "**Why a re-export:** the Dec 9 Colab exports verified clean (Tifa 9,188 morphs, "
    "Lilith 52) but the files were LOST — the Drive copy never landed and the Colab "
    "session is gone. This notebook re-runs the same proven procedure on Kaggle so "
    "the GLBs can be landed in the repo this time.\n"
    "\n"
    "**DEADLINE: the 33 Muse-link chunk URLs expire Dec 13, 2026 ~12:42 CST "
    "(18:42 UTC). Start this run before then — after that the chunks are gone "
    "and the sources must be re-uploaded from the local machine.**\n"
    "\n"
    "**Run the cells top to bottom, in order. Tifa first, then Lilith, one at a time.**\n"
    "Use a Kaggle notebook with the GPU accelerator ON (2x T4, ~29 GB RAM) and "
    "Internet ON. If a cell raises an error, STOP and report the exact error — "
    "do not re-run the export blindly. Do NOT delete `/kaggle/working/tifa-lilith/` "
    "until every output is downloaded and verified on the other side."))

cells.append(code(
    "# Cell 1 — environment check. Kaggle GPU session: need >= 8 GB RAM and >= 8 GB free disk.\n"
    "# (Tifa's export peaked at 5.58 GB on Colab; the local sandbox has 644 MB and CANNOT run it.)\n"
    "!nvidia-smi 2>/dev/null | head -5; echo '---'; free -h; echo '---'; df -h /kaggle/working | tail -1; echo '---'; python3 --version\n"
    "mem_kb = int(open('/proc/meminfo').read().split('MemTotal:')[1].split()[0])\n"
    "print('Total RAM: %.1f GB' % (mem_kb / 1024 / 1024))\n"
    "assert mem_kb >= 8 * 1024 * 1024, 'STOP: session has under 8 GB RAM. Start a GPU session (2x T4, ~29 GB) and re-run from here.'\n"
    "import shutil\n"
    "free_gb = shutil.disk_usage('/kaggle/working').free / 1024**3\n"
    "print('Free disk in /kaggle/working: %.1f GB' % free_gb)\n"
    "assert free_gb >= 8, 'STOP: under 8 GB free disk in /kaggle/working.'\n"
    "print('RAM + disk OK')"))

cells.append(code(
    "# Cell 2 — install Blender 5.2.0 (same install as the Colab run and the Adri render).\n"
    "# WHY 5.2.0: Tifa's blend is a Blender 5.0 file — Blender 4.x cannot open it.\n"
    "# 5.2.0 is the version that verified Tifa 9,188 / Lilith 52 on Colab, so the\n"
    "# re-export uses the exact same version, not a newer one.\n"
    "import os, subprocess\n"
    "BLENDER = None\n"
    "for base in ('/opt/blender', '/kaggle/working/blender'):\n"
    "    cand = base + '/blender'\n"
    "    if os.path.exists(cand):\n"
    "        BLENDER = cand; break\n"
    "    try:\n"
    "        os.makedirs(base, exist_ok=True)\n"
    "        test = os.path.join(base, '.writetest')\n"
    "        open(test, 'w').close(); os.remove(test)\n"
    "        BLENDER = cand; break\n"
    "    except Exception as e:\n"
    "        print('cannot use', base, '-', e)\n"
    "assert BLENDER, 'STOP: no writable Blender install dir (/opt/blender or /kaggle/working/blender).'\n"
    "if not os.path.exists(BLENDER):\n"
    "    urls = [\n"
    "        'https://download.blender.org/release/Blender5.2/blender-5.2.0-linux-x64.tar.xz',\n"
    "        'https://mirror.clarkson.edu/blender/release/Blender5.2/blender-5.2.0-linux-x64.tar.xz',\n"
    "    ]\n"
    "    ok = False\n"
    "    for u in urls:\n"
    "        r = subprocess.run(['curl', '-fL', '-o', '/tmp/blender.tar.xz', u])\n"
    "        if r.returncode == 0 and os.path.getsize('/tmp/blender.tar.xz') > 100_000_000:\n"
    "            ok = True; break\n"
    "        print('FAILED:', u)\n"
    "    assert ok, 'STOP: Blender tarball download failed from both mirrors.'\n"
    "    subprocess.run(['tar', '-xf', '/tmp/blender.tar.xz', '-C', os.path.dirname(BLENDER), '--strip-components=1'], check=True)\n"
    "    os.remove('/tmp/blender.tar.xz')\n"
    "v = subprocess.run([BLENDER, '--version'], capture_output=True, text=True)\n"
    "print(v.stdout.splitlines()[0])\n"
    "assert '5.2.0' in v.stdout, 'STOP: Blender is not 5.2.0: ' + v.stdout\n"
    "print('Blender 5.2.0 OK at', BLENDER)\n"
    "import os as _os; _os.makedirs('/kaggle/working/tifa-lilith', exist_ok=True)\n"
    "open('/kaggle/working/tifa-lilith-blender.txt', 'w').write(BLENDER + '\\n')"))

for name in ("lane3_count.py", "lane3_export.py", "verify_glb.py",
             "render_still.py"):
    # NOTE: plain concatenation, NOT %-formatting — "%%" inside a
    # %-format string collapses to a single "%", and the cell magic must
    # be "%%writefile" (cell magic), not "%writefile" (line magic, which
    # would write an empty file).
    cells.append(code("%%writefile /kaggle/working/tifa-lilith/" + name
                      + "\n" + scripts[name]))

cells.append(code(
    "# Cell 3 — download + reassemble + SHA-verify all 3 source files.\n"
    "# Muse links expire Dec 13, 2026 ~12:42 CST (18:42 UTC). Chunks: 33 total.\n"
    "# ANY mismatch FAILS LOUDLY — never export from a bad file.\n"
    "import hashlib, json, os, shutil, urllib.request\n"
    "WORK = '/kaggle/working/tifa-lilith'\n"
    "os.makedirs(WORK, exist_ok=True)\n"
    "CHUNKS = " + CHUNKS_JSON.replace("\n", "\n") + "\n"
    "FULL = " + FULL_JSON.replace("\n", "\n") + "\n"
    "\n"
    "def sha256_file(p):\n"
    "    h = hashlib.sha256()\n"
    "    with open(p, 'rb') as f:\n"
    "        for b in iter(lambda: f.read(1 << 20), b''):\n"
    "            h.update(b)\n"
    "    return h.hexdigest()\n"
    "\n"
    "def fetch(url, dest, expect_sha, expect_bytes):\n"
    "    if os.path.exists(dest) and sha256_file(dest) == expect_sha:\n"
    "        print('have', dest); return\n"
    "    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})\n"
    "    with urllib.request.urlopen(req, timeout=300) as r, open(dest, 'wb') as f:\n"
    "        shutil.copyfileobj(r, f)\n"
    "    assert os.path.getsize(dest) == expect_bytes, 'SIZE MISMATCH ' + dest\n"
    "    assert sha256_file(dest) == expect_sha, 'SHA MISMATCH ' + dest + ' — STOP, do not export from this file.'\n"
    "    print('ok', dest)\n"
    "\n"
    "for c in CHUNKS:\n"
    "    fetch(c['url'], os.path.join(WORK, c['file']), c['sha256'], c['bytes'])\n"
    "for name, meta in FULL.items():\n"
    "    parts = sorted(f for f in os.listdir(WORK) if f.startswith(name + '.part'))\n"
    "    out = os.path.join(WORK, name)\n"
    "    with open(out, 'wb') as o:\n"
    "        for p in parts:\n"
    "            with open(os.path.join(WORK, p), 'rb') as i:\n"
    "                shutil.copyfileobj(i, o)\n"
    "    assert os.path.getsize(out) == meta['size'], 'SIZE MISMATCH ' + name\n"
    "    assert sha256_file(out) == meta['sha256'], 'FULL SHA MISMATCH ' + name + ' — STOP, do not export from this file.'\n"
    "    print('VERIFIED', name, meta['size'], 'bytes, SHA match')\n"
    "print('ALL 3 SOURCES VERIFIED')"))

cells.append(code(
    "# Cell 4 — extract Tifa's textures next to the blend, show the layout.\n"
    "import os, zipfile\n"
    "with zipfile.ZipFile('/kaggle/working/tifa-lilith/tifa5_textures_v11.zip') as z:\n"
    "    z.extractall('/kaggle/working/tifa-lilith/tifa_textures')\n"
    "    names = z.namelist()\n"
    "print('extracted %d files' % len(names))\n"
    "print('\\n'.join(names[:20]))\n"
    "!ls -la /kaggle/working/tifa-lilith/"))

cells.append(code(
    "# Cell 5 — Lilith's textures (best effort, NEVER blocks the export).\n"
    "# They live in the repo at binaries-pieces/binaries-pieces/lilith-textures/\n"
    "# (manifest verified Dec 10: textures_v2.0_q1ffTxj.zip, 794,349,333 B,\n"
    "# SHA-256 5336024a8d4ca46097c9ac56d0cd8df5904d64c769d0ba65e8fd52bf78e3d1e9,\n"
    "# 38 pieces of 20 MiB). BUT the repo is private, so an unauthenticated\n"
    "# Kaggle session gets 404 from raw.githubusercontent.com — that is EXPECTED.\n"
    "# If the fetch works, the textures are reassembled, SHA-verified and\n"
    "# extracted next to the blend. If it fails, the run continues: the Colab\n"
    "# run proved Lilith exports fine from the blend alone (her textures are\n"
    "# packed in the .blend — 63 images, 22 MB GLB, 52 = 52).\n"
    "import hashlib, json, os, shutil, urllib.request, zipfile\n"
    "WORK = '/kaggle/working/tifa-lilith'\n"
    "LILITH_TEX = " + LILITH_TEX_JSON.replace("\n", "\n") + "\n"
    "BASE = 'https://raw.githubusercontent.com/mhvnsnt/XXXSL/main/binaries-pieces/binaries-pieces/lilith-textures/'\n"
    "status = {'route': 'repo raw.githubusercontent (main)', 'fetched': False,\n"
    "          'pieces_ok': 0, 'whole_sha_match': False, 'extracted_files': 0,\n"
    "          'note': ''}\n"
    "\n"
    "def sha256_file(p):\n"
    "    h = hashlib.sha256()\n"
    "    with open(p, 'rb') as f:\n"
    "        for b in iter(lambda: f.read(1 << 20), b''):\n"
    "            h.update(b)\n"
    "    return h.hexdigest()\n"
    "\n"
    "try:\n"
    "    req = urllib.request.Request(BASE + 'manifest.json', headers={'User-Agent': 'Mozilla/5.0'})\n"
    "    with urllib.request.urlopen(req, timeout=60) as r:\n"
    "        fetched = json.load(r)\n"
    "    assert fetched['sha256'] == LILITH_TEX['sha256'], 'fetched manifest disagrees with the verified manifest — abandoning this route'\n"
    "    assert fetched['piece_count'] == LILITH_TEX['piece_count']\n"
    "    dest_dir = os.path.join(WORK, 'lilith_textures_pieces')\n"
    "    os.makedirs(dest_dir, exist_ok=True)\n"
    "    for piece in LILITH_TEX['pieces']:\n"
    "        dest = os.path.join(dest_dir, piece['name'])\n"
    "        if not (os.path.exists(dest) and sha256_file(dest) == piece['sha256']):\n"
    "            req = urllib.request.Request(BASE + piece['name'], headers={'User-Agent': 'Mozilla/5.0'})\n"
    "            with urllib.request.urlopen(req, timeout=300) as r, open(dest, 'wb') as f:\n"
    "                shutil.copyfileobj(r, f)\n"
    "        assert os.path.getsize(dest) == piece['size'], 'size mismatch ' + piece['name']\n"
    "        assert sha256_file(dest) == piece['sha256'], 'SHA mismatch ' + piece['name']\n"
    "        status['pieces_ok'] += 1\n"
    "    zpath = os.path.join(WORK, LILITH_TEX['original_filename'])\n"
    "    with open(zpath, 'wb') as o:\n"
    "        for piece in LILITH_TEX['pieces']:\n"
    "            with open(os.path.join(dest_dir, piece['name']), 'rb') as i:\n"
    "                shutil.copyfileobj(i, o)\n"
    "    assert os.path.getsize(zpath) == LILITH_TEX['total_size_bytes']\n"
    "    assert sha256_file(zpath) == LILITH_TEX['sha256'], 'WHOLE-FILE SHA MISMATCH for Lilith textures — not using them'\n"
    "    status['whole_sha_match'] = True\n"
    "    with zipfile.ZipFile(zpath) as z:\n"
    "        z.extractall(os.path.join(WORK, 'lilith_textures'))\n"
    "        status['extracted_files'] = len(z.namelist())\n"
    "    status['fetched'] = True\n"
    "    status['note'] = 'Lilith textures fetched from repo, verified, extracted.'\n"
    "    print('LILITH TEXTURES FETCHED:', status['pieces_ok'], 'pieces,', status['extracted_files'], 'files extracted')\n"
    "except Exception as e:\n"
    "    status['note'] = ('Could not fetch Lilith textures from the repo (%s). '\n"
    "                      'EXPECTED if the repo is private to this session. '\n"
    "                      'Continuing with the blend-packed textures — the Colab '\n"
    "                      'run proved the Lilith export works that way.' % e)\n"
    "    print('LILITH TEXTURES NOT FETCHED:', status['note'])\n"
    "with open(os.path.join(WORK, 'lilith-textures.json'), 'w') as f:\n"
    "    json.dump(status, f, indent=1)\n"
    "print('lilith-textures.json written')"))

cells.append(code(
    "# Cell 6 — count Tifa's shape keys in the source blend.\n"
    "# Expected (Colab-verified Dec 9): 9,188 shape keys, 176 meshes, 8 armatures,\n"
    "# 915 bones, 226 images, 0 muted. If the count differs, STOP and report —\n"
    "# do not export from a source that does not match the verified one.\n"
    "BLENDER = open('/kaggle/working/tifa-lilith-blender.txt').read().strip()\n"
    "!{BLENDER} --background --python /kaggle/working/tifa-lilith/lane3_count.py -- /kaggle/working/tifa-lilith/tifa5_v1_11_0.blend /kaggle/working/tifa-lilith/tifa-count.json 2>&1 | tail -5\n"
    "import json\n"
    "c = json.load(open('/kaggle/working/tifa-lilith/tifa-count.json'))\n"
    "print('TIFA SOURCE:', c['shape_keys_total'], 'keys,', c['meshes'], 'meshes,', c['armatures'], 'armatures,', c['bones'], 'bones,', c['images'], 'images,', c['shape_keys_muted'], 'muted')\n"
    "assert c['shape_keys_total'] == 9188, 'STOP: Tifa source count is %d, expected 9188' % c['shape_keys_total']\n"
    "assert c['meshes'] == 176 and c['bones'] == 915 and c['images'] == 226, 'STOP: Tifa source contents differ from the verified source'\n"
    "print('TIFA SOURCE COUNT MATCHES (9,188)')"))

cells.append(code(
    "# Cell 7 — EXPORT TIFA (the long step: ~9k morphs). One at a time.\n"
    "# Do not run anything else while this runs.\n"
    "BLENDER = open('/kaggle/working/tifa-lilith-blender.txt').read().strip()\n"
    "!{BLENDER} --background --python /kaggle/working/tifa-lilith/lane3_export.py -- /kaggle/working/tifa-lilith/tifa5_v1_11_0.blend /kaggle/working/tifa-lilith/tifa.glb /kaggle/working/tifa-lilith/tifa-export.json 2>&1 | tail -8\n"
    "!ls -la /kaggle/working/tifa-lilith/tifa.glb && cat /kaggle/working/tifa-lilith/tifa-export.json"))

cells.append(code(
    "# Cell 8 — verify Tifa's GLB. Comparable morph total MUST equal the source count.\n"
    "import json\n"
    "!python3 /kaggle/working/tifa-lilith/verify_glb.py /kaggle/working/tifa-lilith/tifa.glb /kaggle/working/tifa-lilith/tifa-verify.json\n"
    "src = json.load(open('/kaggle/working/tifa-lilith/tifa-count.json'))['shape_keys_total']\n"
    "got = json.load(open('/kaggle/working/tifa-lilith/tifa-verify.json'))['morph_targets_comparable_total']\n"
    "print('SOURCE shape keys:', src, '| GLB comparable morphs:', got)\n"
    "assert src == got == 9188, 'MISMATCH — export FAILED. Source %d vs GLB %d. STOP and report.' % (src, got)\n"
    "print('TIFA VERIFIED: morph counts match (9,188 = 9,188)')"))

cells.append(code(
    "# Cell 9 — count Lilith's shape keys in the source blend.\n"
    "# Expected (Colab-verified Dec 9): 52 shape keys, 48 meshes, 1 armature,\n"
    "# 697 bones, 63 images, 0 muted.\n"
    "BLENDER = open('/kaggle/working/tifa-lilith-blender.txt').read().strip()\n"
    "!{BLENDER} --background --python /kaggle/working/tifa-lilith/lane3_count.py -- /kaggle/working/tifa-lilith/Lilith_V2.0.blend /kaggle/working/tifa-lilith/lilith-count.json 2>&1 | tail -5\n"
    "import json\n"
    "c = json.load(open('/kaggle/working/tifa-lilith/lilith-count.json'))\n"
    "print('LILITH SOURCE:', c['shape_keys_total'], 'keys,', c['meshes'], 'meshes,', c['armatures'], 'armatures,', c['bones'], 'bones,', c['images'], 'images,', c['shape_keys_muted'], 'muted')\n"
    "assert c['shape_keys_total'] == 52, 'STOP: Lilith source count is %d, expected 52' % c['shape_keys_total']\n"
    "assert c['meshes'] == 48 and c['bones'] == 697 and c['images'] == 63, 'STOP: Lilith source contents differ from the verified source'\n"
    "print('LILITH SOURCE COUNT MATCHES (52)')"))

cells.append(code(
    "# Cell 10 — EXPORT LILITH (one at a time).\n"
    "BLENDER = open('/kaggle/working/tifa-lilith-blender.txt').read().strip()\n"
    "!{BLENDER} --background --python /kaggle/working/tifa-lilith/lane3_export.py -- /kaggle/working/tifa-lilith/Lilith_V2.0.blend /kaggle/working/tifa-lilith/lilith.glb /kaggle/working/tifa-lilith/lilith-export.json 2>&1 | tail -8\n"
    "!ls -la /kaggle/working/tifa-lilith/lilith.glb && cat /kaggle/working/tifa-lilith/lilith-export.json"))

cells.append(code(
    "# Cell 11 — verify Lilith's GLB. Comparable morph total MUST equal the source count.\n"
    "import json\n"
    "!python3 /kaggle/working/tifa-lilith/verify_glb.py /kaggle/working/tifa-lilith/lilith.glb /kaggle/working/tifa-lilith/lilith-verify.json\n"
    "src = json.load(open('/kaggle/working/tifa-lilith/lilith-count.json'))['shape_keys_total']\n"
    "got = json.load(open('/kaggle/working/tifa-lilith/lilith-verify.json'))['morph_targets_comparable_total']\n"
    "print('SOURCE shape keys:', src, '| GLB comparable morphs:', got)\n"
    "assert src == got == 52, 'MISMATCH — export FAILED. Source %d vs GLB %d. STOP and report.' % (src, got)\n"
    "print('LILITH VERIFIED: morph counts match (52 = 52)')"))

cells.append(code(
    "# Cell 12 — renders: bright, textured, full-body stills (plain light-grey\n"
    "# background, no dark/moody lighting). Per model, 4 stills: bare front,\n"
    "# bare 3/4, clothed front, clothed 3/4. 'Bare' hides clothing objects by\n"
    "# name and records exactly what was hidden in each still's .json sidecar;\n"
    "# if no clothing name matches, the still shows the source default state\n"
    "# and the sidecar says so. Each still opens the blend fresh, one at a time.\n"
    "import json, os, subprocess\n"
    "BLENDER = open('/kaggle/working/tifa-lilith-blender.txt').read().strip()\n"
    "WORK = '/kaggle/working/tifa-lilith'\n"
    "os.makedirs(WORK + '/stills', exist_ok=True)\n"
    "jobs = []\n"
    "for model, blend in [('tifa', 'tifa5_v1_11_0.blend'), ('lilith', 'Lilith_V2.0.blend')]:\n"
    "    for mode in ('bare', 'clothed'):\n"
    "        for angle in ('front', 'three-quarter'):\n"
    "            png = '%s/stills/%s_%s_%s.png' % (WORK, model, mode, angle)\n"
    "            jobs.append((model, blend, mode, angle, png))\n"
    "summary = []\n"
    "for model, blend, mode, angle, png in jobs:\n"
    "    r = subprocess.run([BLENDER, '--background', '--python', WORK + '/render_still.py',\n"
    "                        '--', WORK + '/' + blend, png, mode, angle],\n"
    "                       capture_output=True, text=True)\n"
    "    print(r.stdout.strip().splitlines()[-1] if r.stdout.strip() else r.stderr[-500:])\n"
    "    assert r.returncode == 0, 'RENDER FAILED for %s %s %s: %s' % (model, mode, angle, r.stderr[-1000:])\n"
    "    summary.append(json.load(open(png + '.json')))\n"
    "with open(WORK + '/renders.json', 'w') as f:\n"
    "    json.dump(summary, f, indent=1)\n"
    "for s in summary:\n"
    "    print(s['png'].split('/')[-1], '| hidden clothing:', s['clothing_hidden_count'],\n"
    "          '| images missing files:', len(s['images_missing_files']), '|', s['note'])\n"
    "print('ALL 8 STILLS RENDERED — look at them before reporting.')"))

cells.append(code(
    "# Cell 13 — split each GLB into <=50 MB pieces + write the manifest (repo-ready).\n"
    "# The whole GLBs stay in /kaggle/working/tifa-lilith/ for direct download;\n"
    "# the pieces in out/ are the fallback if one big download fails.\n"
    "import hashlib, json, os\n"
    "WORK = '/kaggle/working/tifa-lilith'\n"
    "os.makedirs(WORK + '/out', exist_ok=True)\n"
    "CHUNK = 50 * 1024 * 1024\n"
    "manifest = {'files': []}\n"
    "for name in ('tifa', 'lilith'):\n"
    "    glb = '%s/%s.glb' % (WORK, name)\n"
    "    data = open(glb, 'rb').read()\n"
    "    pieces = []\n"
    "    for i in range(0, len(data), CHUNK):\n"
    "        part = data[i:i + CHUNK]\n"
    "        pname = '%s.glb.part%02d' % (name, i // CHUNK)\n"
    "        with open(WORK + '/out/' + pname, 'wb') as f:\n"
    "            f.write(part)\n"
    "        pieces.append({'file': pname, 'bytes': len(part),\n"
    "                       'sha256': hashlib.sha256(part).hexdigest()})\n"
    "    manifest['files'].append({'name': name, 'glb_bytes': len(data),\n"
    "                              'glb_sha256': hashlib.sha256(data).hexdigest(),\n"
    "                              'pieces': pieces})\n"
    "    print(name, len(data), 'bytes ->', len(pieces), 'pieces')\n"
    "with open(WORK + '/out/manifest.json', 'w') as f:\n"
    "    json.dump(manifest, f, indent=1)\n"
    "print('manifest written. Download /kaggle/working/tifa-lilith/ (whole GLBs + reports + stills) and out/ (split pieces).')"))

cells.append(code(
    "# Cell 14 — final listing + SHA-256 of both GLBs (for the download step).\n"
    "!ls -la /kaggle/working/tifa-lilith/*.glb /kaggle/working/tifa-lilith/*.json /kaggle/working/tifa-lilith/stills/*.png && echo '---' && sha256sum /kaggle/working/tifa-lilith/tifa.glb /kaggle/working/tifa-lilith/lilith.glb\n"
    "print('EXPECTED (Dec 9 Colab run — the re-export should land close):')\n"
    "print('  tifa.glb   751,495,576 B  sha df5f09c3cf7605a8f9a07fc2db6a777514e9f31b22d62237cdae7254daa3d6fd')\n"
    "print('  lilith.glb  22,369,520 B  sha cb1b6a84a29a44c7c3fe4bfe733ac899b9591207f5d207a99fdfeca891f89c41')\n"
    "print('Byte size / SHA may differ slightly from Dec 9 (Blender build, texture set) —')\n"
    "print('what MUST match exactly is morphs: Tifa 9,188, Lilith 52.')"))

cells.append(md(
    "## Download (do this now, from the Kaggle file browser)\n"
    "\n"
    "Download from `/kaggle/working/tifa-lilith/`: `tifa.glb`, `lilith.glb`, the 6 JSON "
    "reports (`tifa-count.json`, `tifa-export.json`, `tifa-verify.json`, "
    "`lilith-count.json`, `lilith-export.json`, `lilith-verify.json`), "
    "`lilith-textures.json`, `renders.json`, and the 8 stills in `stills/` "
    "(`tifa_bare_front.png`, `tifa_bare_three-quarter.png`, `tifa_clothed_front.png`, "
    "`tifa_clothed_three-quarter.png`, and the same four for `lilith`).\n"
    "If a GLB is too big for one browser download, download the pieces from `out/` "
    "instead and reassemble with the `out/manifest.json` SHAs.\n"
    "\n"
    "**Do NOT delete `/kaggle/working/tifa-lilith/`** until the downloads are verified "
    "on the other side (SHA-256 against the values Cell 14 printed). "
    "**Do NOT end the Kaggle session** until then either — unlike Colab, there is "
    "no Drive copy as a backstop in this notebook, so the downloads ARE the landing.\n"
    "\n"
    "After the download verifies, hand the GLBs + reports + stills to the export lane "
    "for the repo landing (split pieces + manifest, same as any other model)."))

nb = {
    "cells": cells,
    "metadata": {
        "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
        "language_info": {"name": "python", "version": "3.12"},
    },
    "nbformat": 4,
    "nbformat_minor": 5,
}
for i, c in enumerate(nb["cells"]):
    c["id"] = "cell-%02d" % (i + 1)
with open(OUT, "w") as f:
    json.dump(nb, f, indent=1)
print("wrote %s (%d cells, %d bytes)" % (OUT, len(cells), os.path.getsize(OUT)))
