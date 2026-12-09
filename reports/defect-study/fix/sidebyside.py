"""Compose source-default vs new in-engine side-by-side images per girl."""
from PIL import Image, ImageDraw
import os

DS = "/home/hatch/workspace/xxxsl-game/defect-study"
SHOTS = "/home/hatch/workspace/xxxsl-game/siren_league_game/showcase_shots"
OUT = os.path.join(DS, "fix")
H = 900

pairs = [
    ("mandy", "mandy-source-default.png", "mandy.png"),
    ("vicki", "vicki-source-default.png", "vicki.png"),
    ("lucia-hobossy", "lucia-hobossy-source-default.png", "lucia_hobossy.png"),
    ("lucia-sk1p", "lucia-sk1p-source-default.png", "lucia_sk1p.png"),
    ("valentina", "valentina-source-default.png", "valentina.png"),
]
for girl, src_name, shot_name in pairs:
    a = Image.open(os.path.join(DS, src_name)).convert("RGB")
    b = Image.open(os.path.join(SHOTS, shot_name)).convert("RGB")
    def fit(im):
        w = int(im.width * H / im.height)
        return im.resize((w, H))
    a, b = fit(a), fit(b)
    canvas = Image.new("RGB", (a.width + b.width + 8, H + 28), (24, 24, 28))
    canvas.paste(a, (0, 28))
    canvas.paste(b, (a.width + 8, 28))
    d = ImageDraw.Draw(canvas)
    d.text((8, 8), f"{girl} — LEFT: source blend D0 (Blender Workbench)   RIGHT: new GLB in Godot", fill=(255, 255, 255))
    out = os.path.join(OUT, f"sidebyside-{girl}.png")
    canvas.save(out)
    print("wrote", out, canvas.size)
