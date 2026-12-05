import json, os, re, subprocess, sys
ROOT = os.path.expanduser('~/workspace/gta6-sports-league-mod')
W = f'{ROOT}/wardrobe/no_nude_review/work'
DL = f'{ROOT}/downloads'
PK = f'{W}/pk'
os.makedirs(PK, exist_ok=True)
UNRAR = os.path.expanduser('~/workspace/.tools/bin/unrar')
VENV_PY = f'{ROOT}/renders/audit/venv/bin/python'
IMG = ('.jpg', '.jpeg', '.png', '.webp', '.bmp')

def list_zip(p):
    r = subprocess.run(['unzip', '-l', p], capture_output=True, text=True)
    out = []
    for line in r.stdout.splitlines():
        parts = line.split(None, 3)
        if len(parts) == 4 and parts[3].lower().endswith(IMG): out.append(parts[3])
    return out
def list_rar(p):
    r = subprocess.run([UNRAR, 'lb', p], capture_output=True, text=True)
    return [l.strip() for l in r.stdout.splitlines() if l.strip().lower().endswith(IMG)]
def list_7z(p):
    code = "import py7zr,sys;[print(n) for n in py7zr.SevenZipFile(sys.argv[1]).getnames()]"
    r = subprocess.run([VENV_PY, '-c', code, p], capture_output=True, text=True)
    return [l.strip() for l in r.stdout.splitlines() if l.strip().lower().endswith(IMG)]

def pick(entries, girl, slug):
    def bad(e):
        b = os.path.basename(e).lower()
        return ('texture' in e.lower() or b.startswith('t_') or '_basecolor' in b
                or '_ao.' in b or 'normal' in b or 'metallic' in b or 'roughness' in b)
    cand = [e for e in entries if not bad(e)]
    if not cand: return None
    gtoks = [t for t in re.split(r'[^a-z0-9]+', (girl + ' ' + slug).lower()) if len(t) >= 3]
    def sc(e):
        b = os.path.basename(e).lower(); s = 0
        if 'preview' in b: s += 50
        if 'screen' in b: s += 40
        if any(t in re.split(r'[^a-z0-9]+', e.lower()) for t in gtoks): s += 30
        if b.endswith('.jpg') or b.endswith('.jpeg'): s += 5
        return s
    cand.sort(key=sc, reverse=True)
    return cand[0]

def extract(archive, entry, dest):
    low = archive.lower()
    if low.endswith('.zip'):
        r = subprocess.run(['unzip', '-p', archive, entry], capture_output=True)
        data = r.stdout
    elif low.endswith('.rar'):
        r = subprocess.run([UNRAR, 'p', '-inul', archive, entry], capture_output=True)
        data = r.stdout
    elif low.endswith('.7z'):
        code = ("import py7zr,sys,os;"
                "d=sys.argv[2]; os.makedirs(d, exist_ok=True);"
                "py7zr.SevenZipFile(sys.argv[1]).extract(path=d, targets=[sys.argv[3]])")
        tmp = dest + '_tmp'
        r = subprocess.run([VENV_PY, '-c', code, archive, tmp, entry], capture_output=True, text=True)
        src = os.path.join(tmp, entry)
        if not os.path.exists(src): return False
        os.replace(src, dest)
        subprocess.run(['rm', '-rf', tmp])
        return True
    else:
        return False
    if not data: return False
    with open(dest, 'wb') as f: f.write(data)
    return True

cat = json.load(open(f'{ROOT}/wardrobe/wardrobe_catalog.json'))
names = [l.strip() for l in open(f'{W}/list90.txt') if l.strip()] + ['Petra Kovacs']
sheet_class = json.load(open(f'{W}/sheet_class.json'))
disk = json.load(open(f'{W}/disk_found.json'))
SOLID = {'Cindy Aurum', 'Harley Quinn', 'Jinx', 'Yor Forger', 'Julie', 'Huntress'}
result = {}
for g in cat['girls']:
    name = g['girl']
    if name not in names: continue
    if sheet_class.get(name) == 'PICTURE' or name in SOLID: continue
    best = None
    for sf in g.get('source_files', []):
        p = os.path.join(DL, sf)
        if not os.path.exists(p): continue
        low = sf.lower()
        try:
            if low.endswith('.zip'): lst = list_zip(p)
            elif low.endswith('.rar'): lst = list_rar(p)
            elif low.endswith('.7z'): lst = list_7z(p)
            else: continue
        except Exception:
            continue
        e = pick(lst, name, g['slug'])
        if e: best = (p, e); break
    if best:
        ext = os.path.splitext(best[1])[1].lower()
        dest = os.path.join(PK, g['slug'] + ext)
        if extract(best[0], best[1], dest):
            result[name] = dest
            print('OK', name, '->', best[1])
        else:
            print('EXTRACT FAIL', name, best)
    else:
        print('none', name)
json.dump(result, open(f'{W}/archive_found.json', 'w'))
print('extracted:', len(result))
