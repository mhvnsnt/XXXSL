import json, os, subprocess
ROOT = os.path.expanduser('~/workspace/gta6-sports-league-mod')
W = f'{ROOT}/wardrobe/no_nude_review/work'
DL = f'{ROOT}/downloads'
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
cat = json.load(open(f'{ROOT}/wardrobe/wardrobe_catalog.json'))
names = [l.strip() for l in open(f'{W}/list90.txt') if l.strip()] + ['Petra Kovacs']
result = {}
for g in cat['girls']:
    if g['girl'] not in names: continue
    imgs = {}
    for sf in g.get('source_files', []):
        p = os.path.join(DL, sf)
        if not os.path.exists(p): imgs[sf] = 'MISSING ON DISK'; continue
        try:
            low = sf.lower()
            if low.endswith('.zip'): lst = list_zip(p)
            elif low.endswith('.rar'): lst = list_rar(p)
            elif low.endswith('.7z'): lst = list_7z(p)
            else: lst = []
            imgs[sf] = lst
        except Exception as e:
            imgs[sf] = f'ERR {e}'
    result[g['girl']] = {'slug': g['slug'], 'archives': imgs}
json.dump(result, open(f'{W}/archive_imgs.json', 'w'), indent=1)
have = {k: sum(len(x) for x in v['archives'].values() if isinstance(x, list)) for k, v in result.items()}
print('with archive images:', {k: v for k, v in have.items() if v})
