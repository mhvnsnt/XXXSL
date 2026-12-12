"""Render one bright, textured, full-body still from a source .blend.

Run: blender --background --python render_still.py -- <blend> <out_png>
        <mode> <angle> [textures_dir]
  mode:  "bare" (hide clothing objects, Jay's default) or "clothed"
  angle: "front" or "three-quarter"

This is RENDER setup only — it never touches the export and never saves
the .blend. It opens the source as-is, deletes the scene's own lights and
cameras (so no dark/moody lighting from the source file can leak in),
and builds a bright setup: plain very-light-grey background, one strong
sun + two fill lights, EEVEE. The camera frames the whole model head to
toe (portrait 1024x1536).

"bare" hides objects whose names match a clothing keyword list and
records exactly which objects were hidden in the JSON sidecar
(<out_png>.json). If no object name matches, the still shows the source
file's default state and the JSON says so plainly — nothing is faked.
The clothed shot hides nothing.

Writes <out_png> and <out_png>.json. Exits non-zero if the blend has no
meshes or the render fails.
"""
import bpy
import json
import math
import os
import sys
from mathutils import Vector

argv = sys.argv[sys.argv.index("--") + 1:]
BLEND, OUT_PNG, MODE, ANGLE = argv[0], argv[1], argv[2], argv[3]
assert MODE in ("bare", "clothed"), "mode must be bare or clothed"
assert ANGLE in ("front", "three-quarter"), "angle must be front or three-quarter"

# Clothing keywords (substring match, case-insensitive, on object name).
CLOTHING_KEYWORDS = [
    "dress", "shirt", "blouse", "t-shirt", "tshirt", "top", "bra",
    "pant", "skirt", "short", "jean", "jacket", "coat", "outfit",
    "cloth", "bikini", "lingerie", "stocking", "boot", "shoe", "heel",
    "glove", "cape", "armor", "armour", "robe", "kimono", "swimsuit",
    "underwear", "panty", "panties", "corset", "bodysuit", "leotard",
    "uniform", "sleeve", "collar", "belt", "scarf", "apron",
]

bpy.ops.wm.open_mainfile(filepath=BLEND)

# Unhide everything first so the render sees the whole model.
for coll in bpy.data.collections:
    coll.hide_viewport = False
    coll.hide_render = False
for ob in bpy.data.objects:
    ob.hide_viewport = False
    ob.hide_render = False
    try:
        ob.hide_set(False)
    except Exception:
        pass

# Bare mode: hide clothing objects (render visibility only, never saved).
hidden_clothing = []
if MODE == "bare":
    for ob in bpy.data.objects:
        if ob.type != "MESH":
            continue
        lname = ob.name.lower()
        if any(k in lname for k in CLOTHING_KEYWORDS):
            ob.hide_render = True
            ob.hide_viewport = True
            hidden_clothing.append(ob.name)

# Remove the source file's own lights and cameras: the still must be
# bright with a plain background, never the source's dark/moody setup.
for ob in list(bpy.data.objects):
    if ob.type in ("LIGHT", "CAMERA"):
        bpy.data.objects.remove(ob, do_unlink=True)

scene = bpy.context.scene

# --- Bright, plain setup -------------------------------------------------
world = bpy.data.worlds.new("StillWorld")
world.use_nodes = True
bg = world.node_tree.nodes["Background"]
bg.inputs["Color"].default_value = (0.93, 0.93, 0.93, 1.0)  # plain light grey
bg.inputs["Strength"].default_value = 1.0
scene.world = world

sun_data = bpy.data.lights.new("Sun", type="SUN")
sun_data.energy = 5.0
sun = bpy.data.objects.new("Sun", sun_data)
sun.rotation_euler = (math.radians(50), 0, math.radians(30))
scene.collection.objects.link(sun)

for name, energy, loc, rot in [
    ("FillFront", 600.0, (0, -4, 2), (math.radians(90), 0, 0)),
    ("FillSide", 300.0, (4, 0, 2), (math.radians(90), 0, math.radians(90))),
]:
    data = bpy.data.lights.new(name, type="AREA")
    data.energy = energy
    data.shape = "DISK"
    data.size = 3.0
    lamp = bpy.data.objects.new(name, data)
    lamp.location = loc
    lamp.rotation_euler = rot
    scene.collection.objects.link(lamp)

# --- Camera: frame the whole model head to toe ---------------------------
meshes = [o for o in bpy.data.objects
          if o.type == "MESH" and not o.hide_render]
assert meshes, "no visible meshes to render in %s" % BLEND
mins = Vector((1e9, 1e9, 1e9))
maxs = Vector((-1e9, -1e9, -1e9))
for ob in meshes:
    for corner in ob.bound_box:
        w = ob.matrix_world @ Vector(corner)
        mins = Vector(map(min, mins, w))
        maxs = Vector(map(max, maxs, w))
center = (mins + maxs) / 2.0
height = maxs.z - mins.z
width = max(maxs.x - mins.x, maxs.y - mins.y)
assert height > 0, "model has zero height"

cam_data = bpy.data.cameras.new("StillCam")
cam_data.lens = 50.0
cam = bpy.data.objects.new("StillCam", cam_data)
scene.collection.objects.link(cam)
scene.camera = cam

# Vertical FOV from 50mm lens on 24mm sensor height; horizontal from 36mm.
fov_v = 2.0 * math.atan(24.0 / (2.0 * 50.0))
fov_h = 2.0 * math.atan(36.0 / (2.0 * 50.0))
dist = max((height / 2.0) / math.tan(fov_v / 2.0),
           (width / 2.0) / math.tan(fov_h / 2.0)) * 1.25
if ANGLE == "front":
    cam.location = Vector((center.x, center.y - dist, center.z))
else:  # three-quarter: 45 degrees around Z from the front
    a = math.radians(45)
    cam.location = Vector((center.x + dist * math.sin(a),
                           center.y - dist * math.cos(a),
                           center.z))
direction = center - cam.location
cam.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()

# --- Render engine: EEVEE if available, else Cycles ----------------------
engine = None
for candidate in ("BLENDER_EEVEE_NEXT", "BLENDER_EEVEE", "CYCLES"):
    try:
        scene.render.engine = candidate
        engine = candidate
        break
    except Exception:
        continue
assert engine, "no usable render engine"
if engine == "CYCLES":
    scene.cycles.samples = 32
    scene.cycles.device = "CPU"

scene.render.resolution_x = 1024
scene.render.resolution_y = 1536
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = "PNG"
scene.render.filepath = OUT_PNG
bpy.ops.render.render(write_still=True)
assert os.path.exists(OUT_PNG), "render produced no file: %s" % OUT_PNG

# How many of the blend's images are actually readable here (packed, or
# an external file that exists)? A still can look textured only if its
# images resolve; missing ones render pink, and that must be on record.
missing_images = []
for im in bpy.data.images:
    if im.packed_file is not None:
        continue
    p = bpy.path.abspath(im.filepath) if im.filepath else ""
    if not p or not os.path.exists(p):
        missing_images.append(im.name)

report = {
    "blend": BLEND,
    "png": OUT_PNG,
    "png_bytes": os.path.getsize(OUT_PNG),
    "mode": MODE,
    "angle": ANGLE,
    "engine": engine,
    "resolution": [1024, 1536],
    "background": "plain light grey (0.93), sun 5.0 + 2 area fills, no source lights",
    "hidden_clothing_objects": hidden_clothing,
    "clothing_hidden_count": len(hidden_clothing),
    "images_total": len(bpy.data.images),
    "images_missing_files": missing_images,
    "bbox_height": height,
    "bbox_width": width,
    "note": ("no clothing object name matched — still shows the source "
             "file's default state" if MODE == "bare" and not hidden_clothing
             else ""),
}
with open(OUT_PNG + ".json", "w") as f:
    json.dump(report, f, indent=1)
print("RENDER DONE: %s (%s, %s, %s, hidden clothing: %d)"
      % (OUT_PNG, MODE, ANGLE, engine, len(hidden_clothing)))
