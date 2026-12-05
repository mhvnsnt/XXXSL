import json, os, statistics
from PIL import Image
ROOT = os.path.expanduser('~/workspace/gta6-sports-league-mod')
W = f'{ROOT}/wardrobe/no_nude_review/work'
cat = json.load(open(f'{ROOT}/wardrobe/wardrobe_catalog.json'))
names = [l.strip() for l in open(f'{W}/list90.txt') if l.strip()] + ['Petra Kovacs']
res = {}
for name in names:
    g = next((x for x in cat['girls'] if x['girl'] == name), None)
    if not g: res[name] = 'NOT IN CATALOG'; continue
    p = f"{ROOT}/wardrobe/sheets/{g['slug']}_sheet.png"
    if not os.path.exists(p): res[name] = 'NO SHEET'; continue
    im = Image.open(p).convert('RGB')
    w, h = im.size
    px = [im.getpixel((x, y)) for x in range(10, w - 10, 17) for y in range(int(h * .3), int(h * .8), 17)]
    rs = statistics.pstdev([c[0] for c in px]); gs = statistics.pstdev([c[1] for c in px])
    res[name] = 'GAP' if (rs < 6 and gs < 6) else 'PICTURE'
json.dump(res, open(f'{W}/sheet_class.json', 'w'), indent=1)
from collections import Counter
print(Counter(res.values()))
print('PICTURE:', [k for k, v in res.items() if v == 'PICTURE'])
