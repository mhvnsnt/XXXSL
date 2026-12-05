#!/usr/bin/env python3
"""Bulk wardrobe sheets for every girl who does not yet have a full per-attire
render sheet. Images come only from files already on disk: gallery renders,
in-game portraits, makers' own preview/thumbnail images in her working copy.
Where NO image exists anywhere, the sheet carries an honest PICTURE GAP panel
listing her attires — never a fake picture.
Usage: bulk_sheets.py [skip slugs comma-separated]"""
import json, os, re, sys, glob
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.join(os.path.dirname(__file__), "..")
cat = json.load(open(os.path.join(ROOT, "wardrobe", "wardrobe_catalog.json")))
SKIP = set((sys.argv[1].split(",") if len(sys.argv) > 1 and sys.argv[1] else []))
SHEETS = os.path.join(ROOT, "wardrobe", "sheets")
os.makedirs(SHEETS, exist_ok=True)

def font(sz):
    for p in ('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',
              '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'):
        if os.path.exists(p):
            return ImageFont.truetype(p, sz)
    return ImageFont.load_default()

def norm(s):
    return re.sub(r'[^a-z0-9]', '', s.lower())

# gallery renders by normalized stem
gallery = {}
for p in glob.glob(os.path.join(ROOT, "renders", "gallery", "*_render.png")):
    if "_broken" in p:
        continue
    stem = os.path.basename(p)[:-len("_render.png")]
    gallery[norm(stem)] = p

ALIASES = {
    "palomaduarte": "baker", "dayofthedeadBaker": "baker",
    "aerithgainsborough": "aerith", "femaledraenei": "draenei",
    "femaledarkesau": "femaledarkesau", "jillvalentine": "jill",
    "clareredfield": "claire", "lauramatsuda": "laura",
    "masterraven": "masterraven", "tzarinakatarin": "katarin",
    "widowmaker": "widowmakerbl", "android18": "android18",
    "ashleygraham": "ashley", "jessierasberry": "jessie",
    "mai": "mai", "maishiranui": "mai",
}
portraits = {}
for p in glob.glob(os.path.join(ROOT, "builds", "siren_league_game", "models", "*_portrait.png")):
    portraits[os.path.basename(p)[:-len("_portrait.png")]] = p

ROCKET = {"amirahaddad": os.path.expanduser("~/workspace/rocketbox_hunt/previews/Female_Adult_06.png"),
          "zuribennett": os.path.expanduser("~/workspace/rocketbox_hunt/previews/Female_Party_02.png"),
          "petrakovacs": os.path.expanduser("~/workspace/rocketbox_hunt/previews/Petra-Kovacs.png"),
          "hollykringle": os.path.expanduser("~/workspace/rocketbox_hunt/previews/Holly-Kringle.png")}

def gallery_match(n):
    if n in gallery:
        return gallery[n]
    a = ALIASES.get(n)
    if a and a in gallery:
        return gallery[a]
    # fuzzy: gallery stem is a prefix of her name or shares a long prefix
    best, bestlen = None, 4
    for stem, path in gallery.items():
        base = re.sub(r'(sfm|bl|ow2|v3)$', '', stem)
        if n.startswith(base) or base.startswith(n[:max(4, len(base))]):
            if len(base) > bestlen:
                best, bestlen = path, len(base)
    return best

def zip_preview(rec):
    """Pull the maker's own preview image out of her source archive (read-only
    on the zip; one file extracted to /tmp)."""
    import zipfile
    for f in rec.get("source_files", []):
        zp = os.path.join(ROOT, "downloads", f)
        if not (f.endswith(".zip") and os.path.exists(zp)):
            continue
        try:
            z = zipfile.ZipFile(zp)
            imgs = [i for i in z.infolist()
                    if i.filename.lower().endswith((".tip.png", ".duf.png", ".png", ".jpg"))
                    and "texture" not in i.filename.lower()]
            if not imgs:
                return None
            imgs.sort(key=lambda i: -i.file_size)
            out = f"/tmp/wardrobe_renders/previews/{rec['slug']}.png"
            os.makedirs(os.path.dirname(out), exist_ok=True)
            with z.open(imgs[0]) as src, open(out, "wb") as dst:
                dst.write(src.read())
            return out
        except Exception:
            return None
    return None

def find_images(rec):
    imgs = []  # (path, label, note)
    n = norm(rec["girl"])
    g = gallery_match(n)
    if g:
        a0 = rec["attires"][0] if rec["attires"] else None
        imgs.append((g, (a0["maker_name"] + f"  [{a0['type']}]") if a0 else "Her look",
                     "gallery render on file"))
    # portrait by package slug approximations
    for pslug, ppath in portraits.items():
        if norm(pslug) in n or n in norm(pslug) or norm(rec["slug"]) == norm(pslug):
            imgs.append((ppath, "In-game portrait", "from her game model"))
            break
    if n in ROCKET and os.path.exists(ROCKET[n]):
        a0 = rec["attires"][0]
        imgs.append((ROCKET[n], a0["maker_name"] + f"  [{a0['type']}]", "maker's own preview"))
    # maker's thumbnail images in her working copy (DAZ tip images etc.)
    wc = rec.get("working_copy") or ""
    if wc and not imgs:
        base = os.path.join(ROOT, wc)
        tips = []
        for pat in ("**/*.tip.png", "**/*preview*.png", "**/*Preview*.png", "**/*.duf.png"):
            tips += glob.glob(os.path.join(base, pat), recursive=True)
        tips = [t for t in tips if os.path.getsize(t) > 3000]
        if tips:
            tips.sort(key=lambda t: -os.path.getsize(t))
            note = ("maker's character image - her sheet is her nude base figure"
                    if rec["audit_class"] == "zero" else "maker's image from her package")
            imgs.append((tips[0], "Maker's image", note))
    if not imgs:
        zp = zip_preview(rec)
        if zp:
            note = ("maker's image from her download - nude base figure is her sheet"
                    if rec["audit_class"] == "zero" else "maker's preview from her download")
            imgs.append((zp, "Maker's image", note))
    return imgs[:3]

CW, CH, LAB, HDR = 340, 510, 64, 74
done, gaps = [], []
for rec in cat["girls"]:
    slug = rec["slug"]
    out = os.path.join(SHEETS, f"{slug}_sheet.png")
    if slug in SKIP or os.path.exists(out):
        continue
    imgs = find_images(rec)
    cells = imgs if imgs else [None]  # None = gap panel
    cols = min(len(cells), 4)
    rowsn = (len(cells) + cols - 1) // cols
    W = cols * CW + (cols + 1) * 10
    H = HDR + rowsn * (CH + LAB) + (rowsn + 1) * 10
    sheet = Image.new('RGB', (W, H), (24, 24, 28))
    d = ImageDraw.Draw(sheet)
    d.text((16, 14), rec["girl"], font=font(30), fill=(255, 255, 255))
    sub = (f"{rec['audit_class']} - {len(rec['attires'])} attires catalogued - "
           f"nude body in package: {rec['nude_body_in_package']}")
    d.text((16, 50), sub, font=font(16), fill=(180, 180, 190))
    for i, cell in enumerate(cells):
        r, c = divmod(i, cols)
        x = 10 + c * (CW + 10); y = HDR + 10 + r * (CH + LAB + 10)
        if cell is None:
            d.rectangle([x, y, x + CW, y + CH], fill=(52, 40, 40))
            d.text((x + 12, y + 14), "PICTURE GAP", font=font(22), fill=(255, 170, 170))
            yy = y + 52
            d.text((x + 12, yy), "No image of her exists on disk yet.", font=font(14), fill=(230, 230, 230))
            yy += 26
            d.text((x + 12, yy), "Her attires (from her package):", font=font(14), fill=(230, 230, 230))
            for a in rec["attires"][:9]:
                yy += 22
                t = f"- {a['maker_name']} [{a['type']}]"
                while d.textlength(t, font=font(13)) > CW - 20:
                    t = t[:-2]
                d.text((x + 12, yy), t, font=font(13), fill=(200, 200, 200))
            d.rectangle([x, y + CH, x + CW, y + CH + LAB], fill=(38, 38, 44))
            d.text((x + 6, y + CH + 6), "Per-attire renders: QUEUED", font=font(16), fill=(255, 235, 180))
            gaps.append(rec["girl"])
            continue
        path, title, note = cell
        try:
            im = Image.open(path).convert('RGB')
        except Exception:
            continue
        im.thumbnail((CW, CH))
        sheet.paste(im, (x + (CW - im.width) // 2, y + (CH - im.height) // 2))
        d.rectangle([x, y + CH, x + CW, y + CH + LAB], fill=(38, 38, 44))
        t = title
        while d.textlength(t, font=font(17)) > CW - 12:
            t = t[:-2]
        d.text((x + 6, y + CH + 6), t, font=font(17), fill=(255, 235, 180))
        nn = note
        while d.textlength(nn, font=font(13)) > CW - 12:
            nn = nn[:-2]
        d.text((x + 6, y + CH + 32), nn, font=font(13), fill=(170, 170, 180))
    sheet.save(out)
    done.append(rec["girl"])

print(f"bulk sheets written: {len(done)}; picture-gap sheets: {len(gaps)}")
print("gap girls:", ", ".join(gaps))
