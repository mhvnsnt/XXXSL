import json, os, re
ROOT = os.path.expanduser('~/workspace/gta6-sports-league-mod')
W = f'{ROOT}/wardrobe/no_nude_review/work'
cat = json.load(open(f'{ROOT}/wardrobe/wardrobe_catalog.json'))
names = [l.strip() for l in open(f'{W}/list90.txt') if l.strip()] + ['Petra Kovacs']
sheet_class = json.load(open(f'{W}/sheet_class.json'))
imgs = [l.strip() for l in open(f'{W}/all_images.txt', errors='ignore')]
def toks(p):
    return set(re.split(r'[^a-z0-9]+', p.lower()))
BAD = ('texture', 'normal', 'specular', 'roughness', 'metalness', 'diffuse', 'bump')
def bad(p):
    b = os.path.basename(p).lower()
    return any(x in b for x in BAD) or '/textures/' in p.lower()
def score(p):
    b = os.path.basename(p).lower(); s = 0
    if b.endswith('_render.png'): s += 60
    if 'preview' in b: s += 50
    if 'screenshot' in b or 'audit_' in b: s += 30
    if '/gallery/' in p: s += 15
    if 'full-roster-gallery' in p: s += 20
    try: s += min(os.path.getsize(p) / 30000, 20)
    except OSError: pass
    return s
res = {}
for name in names:
    if sheet_class.get(name) == 'PICTURE':
        g = next(x for x in cat['girls'] if x['girl'] == name)
        res[name] = ('wardrobe sheet (has picture)', f"{ROOT}/wardrobe/sheets/{g['slug']}_sheet.png")
        continue
    g = next((x for x in cat['girls'] if x['girl'] == name), None)
    if not g: continue
    slug = g['slug']
    first = name.split()[0].lower().strip("'")
    hits = []
    for p in imgs:
        t = toks(p)
        if slug in t or (len(first) >= 4 and first in t and ('render' in p.lower() or 'preview' in p.lower() or 'gallery' in p.lower())):
            if not bad(p): hits.append((score(p), p))
    if hits:
        hits.sort(reverse=True)
        res[name] = ('disk', hits[0][1])
json.dump(res, open(f'{W}/disk_found.json', 'w'), indent=1)
print(f'disk/sheet found: {len(res)} / {len(names)}')
missing = [n for n in names if n not in res]
print('still missing:', len(missing)); print(missing)
