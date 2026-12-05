#!/usr/bin/env python3
"""Compose a labeled wardrobe sheet for one girl from her attire renders
(and/or existing gallery/preview images). Each cell carries the maker's own
attire name + its type tag. Usage:
  make_sheet.py <catalog.json> <girl name> <imgdir> <out.png> [extra imgs...]
The imgdir is scanned for '<slug>__<label>.png' passes written by
render_attires.py; labels are matched back to catalog attires by name."""
import json, os, re, sys
from PIL import Image, ImageDraw, ImageFont

CAT, GIRL, IMGDIR, OUT = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
EXTRA = sys.argv[5:]

cat = json.load(open(CAT))
rec = next((r for r in cat['girls'] if r['girl'] == GIRL), None)
if rec is None:
    print('girl not in catalog:', GIRL); sys.exit(1)
slug = rec['slug']

def font(sz):
    for p in ('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',
              '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'):
        if os.path.exists(p):
            return ImageFont.truetype(p, sz)
    return ImageFont.load_default()

cells = []  # (title, type, path, note)
passes_file = os.path.join(IMGDIR, f"{slug}__passes.json")
if os.path.exists(passes_file):
    passes = json.load(open(passes_file))
    JUNK_LABELS = ('collision', 'weapon', ' body', ' hair')
    passes = [p for p in passes
              if not any(j in p['label'].lower() for j in JUNK_LABELS)]
    for p in passes:
        lab = p['label']
        path = os.path.join(IMGDIR, p['file'])
        if lab == 'NUDE':
            cells.append(('Nude', 'nude', path, 'her own body, from her package'))
        elif lab == 'DEFAULT':
            cells.append((rec['attires'][0]['maker_name'] if rec['attires'] else 'Her outfit',
                          rec['attires'][0]['type'] if rec['attires'] else 'other',
                          path, 'as authored in her source file'))
        else:
            # strip the '<Girl> ' prefix the maker used in object names
            short = lab
            for pre in (rec['girl'].split(' ')[0], rec['girl']):
                if short.startswith(pre + ' '):
                    short = short[len(pre) + 1:]; break
            att = next((a for a in rec['attires']
                        if a['maker_name'].lower() in short.lower()
                        or short.lower() in a['maker_name'].lower()), None)
            cells.append((att['maker_name'] if att else short,
                          att['type'] if att else 'other', path, 'from her source file'))
for e in EXTRA:
    if os.path.exists(e):
        cells.append((os.path.splitext(os.path.basename(e))[0].replace('_', ' '),
                      'image', e, 'existing image on file'))

if not cells:
    print('no images for', GIRL); sys.exit(2)

CW, CH, LAB = 340, 510, 64
cols = min(len(cells), 4) if len(cells) > 1 else 1
rowsn = (len(cells) + cols - 1) // cols
HDR = 74
W = cols * CW + (cols + 1) * 10
H = HDR + rowsn * (CH + LAB) + (rowsn + 1) * 10
sheet = Image.new('RGB', (W, H), (24, 24, 28))
d = ImageDraw.Draw(sheet)
d.text((16, 14), rec['girl'], font=font(30), fill=(255, 255, 255))
sub = f"{rec['audit_class']} - {len(rec['attires'])} attires catalogued - nude body in package: {rec['nude_body_in_package']}"
d.text((16, 50), sub, font=font(16), fill=(180, 180, 190))

for i, (title, typ, path, note) in enumerate(cells):
    r, c = divmod(i, cols)
    x = 10 + c * (CW + 10); y = HDR + 10 + r * (CH + LAB + 10)
    try:
        im = Image.open(path).convert('RGB')
    except Exception:
        continue
    im.thumbnail((CW, CH))
    ox = x + (CW - im.width) // 2; oy = y + (CH - im.height) // 2
    sheet.paste(im, (ox, oy))
    d.rectangle([x, y + CH, x + CW, y + CH + LAB], fill=(38, 38, 44))
    t = f"{title}  [{typ}]"
    while d.textlength(t, font=font(17)) > CW - 12:
        t = t[:-2]
    d.text((x + 6, y + CH + 6), t, font=font(17), fill=(255, 235, 180))
    n = note
    while d.textlength(n, font=font(13)) > CW - 12:
        n = n[:-2]
    d.text((x + 6, y + CH + 32), n, font=font(13), fill=(170, 170, 180))

os.makedirs(os.path.dirname(OUT), exist_ok=True)
sheet.save(OUT)
print('sheet:', OUT, f'({len(cells)} cells)')
