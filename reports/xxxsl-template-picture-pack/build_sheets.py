#!/usr/bin/env python3
"""Build labeled contact sheets from TEMPLATE_REGISTRY.json pictured entries."""
import json, os, textwrap, math
from PIL import Image, ImageDraw, ImageFont

REG = os.path.expanduser('~/workspace/xxxsl-templates/TEMPLATE_REGISTRY.json')
OUT = os.path.expanduser('~/workspace/xxxsl-template-picture-pack/sheets')
os.makedirs(OUT, exist_ok=True)
BASES = {
    'accessories': os.path.expanduser('~/workspace/xxxsl-everything/accessories'),
    'footwear_pads_gloves': os.path.expanduser('~/workspace/xxxsl-everything/footwear-pads'),
}
CATS = [
    ('bodies', 'Bodies'), ('faces', 'Faces'), ('clothing', 'Clothing'),
    ('parts', 'Parts'), ('hair', 'Hair'),
    ('makeup_nails_facepaint', 'Makeup / Nails / Face Paint'),
    ('accessories', 'Accessories'),
    ('footwear_pads_gloves', 'Footwear / Pads / Gloves'),
    ('components', 'Components (bonus)'),
    ('extras_tattoos', 'Extras / Tattoos (bonus)'),
]
FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
FONTB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
f_title = ImageFont.truetype(FONTB, 44)
f_name = ImageFont.truetype(FONTB, 21)
f_sub = ImageFont.truetype(FONT, 18)

def resolve(cat, pic):
    if not pic: return None
    if os.path.isabs(pic) and os.path.exists(pic): return pic
    cand = os.path.join(BASES.get(cat, ''), pic)
    if os.path.exists(cand): return cand
    return pic if os.path.exists(pic) else None

def thumb(path, w, h):
    try:
        im = Image.open(path).convert('RGBA')
    except Exception:
        im = Image.new('RGBA', (w, h), (90, 90, 90, 255))
    im.thumbnail((w, h), Image.LANCZOS)
    bg = Image.new('RGB', (w, h), (235, 235, 238))
    bg.paste(im, ((w - im.width)//2, (h - im.height)//2), im)
    return bg

d = json.load(open(REG))
items = d['templates']
manifest = []
COLS, PER = 6, 36
CW, CH, IH = 360, 430, 300  # cell w/h, image h


OVERRIDES = {
 'Anemi Live':'~/workspace/xxxsl-rig3-genesis-seven-live/anemi/captures/anemi-live-front.png',
 'Arzu Live':'~/workspace/xxxsl-rig3-genesis-seven-live/arzu/captures/arzu-live-front.png',
 'Meena Live':'~/workspace/xxxsl-rig3-genesis-seven-live/meena/captures/meena-live-front.png',
 'Mukta Live':'~/workspace/xxxsl-rig3-genesis-seven-live/mukta/captures/mukta-live-front.png',
 'Nanami Live':'~/workspace/xxxsl-rig3-genesis-seven-live/nanami/captures/nanami-live-front.png',
 'Gymbo-Bodybuilder Live':'~/workspace/xxxsl-rig3-genesis-seven-live/gymbo-bodybuilder/captures/gymbo-bodybuilder-live-front.png',
 'Gymbo-Fantasy Live':'~/workspace/xxxsl-rig3-genesis-seven-live/gymbo-fantasy/captures/gymbo-fantasy-live-front.png',
 'Eirie Live':'~/workspace/xxxsl-rig3-eirie-live/captures/eirie-live-front.png',
 'Dani Vega':'~/workspace/xxxsl-dani-vega-build/captures/ingame-d0-dani-vega.png',
 'Dani Vega Attires':'~/workspace/xxxsl-base-default-law/captures/dani-alexa-attire-on.png',
 'Genesis9 Morphlib':'~/workspace/xxxsl-g9build/captures/g9-morphlib-adya-dial.png',
}
def pic_for(cat, it):
    ov = OVERRIDES.get(str(it.get('label')))
    if ov and os.path.exists(os.path.expanduser(ov)): return os.path.expanduser(ov), 'real capture'
    return resolve(cat, it.get('picture')), 'registry pic'
for cat, title in CATS:
    sub = [i for i in items if i['category'] == cat and pic_for(cat, i)[0]]
    sub.sort(key=lambda i: (str(i.get('slot') or ''), str(i.get('label') or '').lower()))
    pages = max(1, math.ceil(len(sub) / PER))
    for pg in range(pages):
        chunk = sub[pg*PER:(pg+1)*PER]
        rows = math.ceil(len(chunk) / COLS)
        W, H = COLS*CW, 90 + rows*CH
        sheet = Image.new('RGB', (W, H), (18, 18, 22))
        dr = ImageDraw.Draw(sheet)
        dr.text((24, 22), f"{title}  —  {len(sub)} pictured templates"
                + (f"  (sheet {pg+1}/{pages})" if pages > 1 else ""),
                font=f_title, fill=(255, 215, 120))
        for idx, it in enumerate(chunk):
            x, y = (idx % COLS)*CW, 90 + (idx // COLS)*CH
            pp, psrc = pic_for(cat, it)
            if 'Roku' in str(it.get('label')):
                ph = Image.new('RGB',(CW-16,IH),(60,60,70)); ImageDraw.Draw(ph).text((20,130),'source preview explicit - withheld',font=f_sub,fill=(255,255,255)); sheet.paste(ph,(x+8,y+4))
            else:
                sheet.paste(thumb(pp, CW-16, IH), (x+8, y+4))
            name = str(it.get('label') or it.get('id'))
            lines = textwrap.wrap(name.replace('_',' '), 27, break_long_words=True, break_on_hyphens=False)[:2]
            ty = y + IH + 10
            for ln in lines:
                dr.text((x+10, ty), ln, font=f_name, fill=(255, 255, 255)); ty += 25
            flag = ''
            bn = os.path.basename(str(it.get('picture') or '')).lower()
            if psrc=='registry pic' and any(k in bn for k in ['eyelash','eye-1','torso','tex_','_n.png','normal']): flag=' · PIC=text'
            if cat=='faces' and it.get('slot')=='face_morphs': flag=' · PIC=shared'
            sub_line = f"{it.get('slot') or '-'} · {'FREE' if it.get('free') else 'PAID?'} · {'in repo' if it.get('in_repo_main') else 'local only'}{flag}"
            dr.text((x+10, ty), sub_line[:38], font=f_sub, fill=(255,170,120) if flag else (170, 200, 255))
        fn = f"{cat}_{pg+1:02d}.jpg" if pages > 1 else f"{cat}.jpg"
        sheet.save(os.path.join(OUT, fn), quality=88)
        manifest.append({'category': cat, 'title': title, 'sheet': fn,
                         'entries': len(chunk), 'pictured_total': len(sub)})
        print(fn, len(chunk), sheet.size)
json.dump(manifest, open(os.path.join(OUT, 'manifest.json'), 'w'), indent=1)
print('total pictured shown', sum(m['entries'] for m in manifest))
