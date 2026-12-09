"""Compose NEW side-by-sides: Eevee source D0 (textured) vs new in-engine."""
from PIL import Image, ImageDraw
import os

RR = "/home/hatch/workspace/xxxsl-game/defect-study/texture-rerun"
SHOTS = "/home/hatch/workspace/xxxsl-game/siren_league_game/showcase_shots"
H = 900

pairs = [
    ("lucia-sk1p", "lucia-sk1p-source-eevee.png", "lucia_sk1p.png", (490, 250, 800, 585)),
    ("valentina", "valentina-source-eevee.png", "valentina.png", (470, 260, 810, 585)),
]
for girl, src_name, shot_name, box in pairs:
    a = Image.open(os.path.join(RR, "shots", src_name)).convert("RGB")
    b = Image.open(os.path.join(SHOTS, shot_name)).convert("RGB").crop(box)
    def fit(im):
        w = int(im.width * H / im.height)
        return im.resize((w, H), Image.LANCZOS)
    a, b = fit(a), fit(b)
    canvas = Image.new("RGB", (a.width + b.width + 8, H + 28), (24, 24, 28))
    canvas.paste(a, (0, 28))
    canvas.paste(b, (a.width + 8, 28))
    d = ImageDraw.Draw(canvas)
    d.text((8, 8), f"{girl} TEXTURE RE-RUN — LEFT: source blend D0 with texture pack (Blender Eevee)   RIGHT: new GLB in Godot", fill=(255, 255, 255))
    out = os.path.join(RR, f"sidebyside-{girl}.png")
    canvas.save(out)
    print("wrote", out, canvas.size)
