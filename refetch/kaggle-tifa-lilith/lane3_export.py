"""LANE3 export driver — Blender's own glTF exporter ONLY.

Run: blender --background --threads 2 --python lane3_export.py -- <blend> <out_glb> <report_json>

Procedure (LANE3_EXPORTER.md section 2):
  1. Open the source .blend as-is.
  2. Unmute EVERY shape key on every mesh.
  3. Unhide viewport-hidden meshes/collections.
  4. Select character meshes + armatures only, export with Blender's own
     glTF 2.0 exporter (bpy.ops.export_scene.gltf):
       export_morph=True, export_morph_normal=True, export_skins=True,
       export_def_bones=True, export_apply=False, export_yup=True,
       export_animations=False, no lights, no cameras.
  5. Write a JSON report (source counts + output size). Verification of
     the exported GLB is a separate step (verify_glb.py) — never trust
     the Blender screen alone.

History: Colab-proven script that produced verified Tifa (9,188 morphs)
and Lilith (52) Dec 9, 2026. Documented additions:
  a. Clear ob.hide_select (EyelashesCollapsed 66 morphs missed without it).
  b. Muted-before count skips basis by position (Tifa basis named "Basic").
  c. Step 3b (Dec 11): view-layer prep so select_set cannot raise on
     objects outside the view layer (Tifa 'Plane').
  d. LEAN PREP + MEMORY LOGGING (Dec 11 evening, Kaggle batch exit 137
     ~10 s into EXPORT TIFA on 31.3 GB; interactive same shape). The old
     prep touched EVERYTHING unconditionally:
       - kb.mute=False on all 9,188 keys even though 0 were muted — every
         property write tags a depsgraph update; thousands of forced
         re-evaluations of 176 meshes churn/fragment memory.
       - unhide + un-exclude + link EVERY object/collection, forcing the
         depsgraph to evaluate excluded backup/hidden content that the
         export never selects (use_selection=True, meshes+armatures).
       - all 226 images held, including ones no selected material uses.
     Lean prep keeps the exact same export set and settings, but:
       - writes a flag ONLY when its value actually differs;
       - un-excludes only layer collections containing a mesh/armature,
         links only meshes/armatures missing from the view layer;
       - unhides only meshes/armatures (not cameras/lights/curves/etc.);
       - removes image datablocks no selected mesh material references
         (they cannot appear in a use_selection export; source file on
         disk is untouched, quality of exported textures unchanged);
       - logs RSS after every step so an OOM names its step.
     Exporter settings UNCHANGED. No material surgery, NO texture
     downscaling, NO re-rigging, NO morph switch flipped to False.
  e. SELECTION FIX (Dec 12): Colab CPU export rc=0 but tifa.glb had
     only 14 meshes / 1,091 comparable morphs vs source 176 meshes /
     9,188 (body 807=807, outfit meshes absent). Cause: lean prep
     linked missing objects into the scene collection but never called
     view_layer.update(), so select_set() on freshly linked objects
     raised (not yet in view layer) and was swallowed by except:pass —
     use_selection then exported only the meshes already in the view
     layer. Lilith passed 52=52 only because her meshes were already
     in the view layer. Fix: link ALL meshes+armatures into the scene
     collection regardless of collection exclusion/hidden state,
     un-exclude/unhide every layer collection, unhide objects again
     after linking, view_layer.update(), then select and ASSERT the
     selected set equals the needed set — a partial export now fails
     loudly instead of shipping a 14-mesh GLB. Conditional (diff-only)
     flag writes retained; morphs True/True unchanged.
"""
import bpy
import gc
import json
import os
import sys
import time

argv = sys.argv[sys.argv.index("--") + 1:]
BLEND, OUT_GLB, REPORT = argv[0], argv[1], argv[2]
T0 = time.time()


def rss_mb():
    try:
        with open('/proc/self/status') as f:
            for line in f:
                if line.startswith('VmRSS:'):
                    return int(line.split()[1]) / 1024.0
    except Exception:
        pass
    return -1.0


def log(step):
    print("LANE3 MEM %-28s RSS %8.0f MB  t=%6.1fs" % (step, rss_mb(), time.time() - T0), flush=True)


log("start")
bpy.ops.wm.open_mainfile(filepath=BLEND)
log("blend opened")

meshes = [o for o in bpy.data.objects if o.type == 'MESH']
armatures = [o for o in bpy.data.objects if o.type == 'ARMATURE']
needed = meshes + armatures
needed_names = {o.name for o in needed}

# --- Count shape keys BEFORE unmuting (settles the count dispute) ---
per_mesh = {}
total_keys = 0
muted_before = 0
for ob in meshes:
    keys = getattr(ob.data, 'shape_keys', None)
    if keys is None:
        per_mesh[ob.name] = 0
        continue
    n = len(keys.key_blocks) - 1  # exclude Basis (position 0, whatever its name)
    per_mesh[ob.name] = n
    total_keys += n
    for idx, kb in enumerate(keys.key_blocks):
        if idx != 0 and kb.mute:
            muted_before += 1
log("counted %d keys" % total_keys)

# --- 2. Unmute EVERY shape key (write only when actually muted) ---
unmuted = 0
for ob in meshes:
    keys = getattr(ob.data, 'shape_keys', None)
    if keys is None:
        continue
    for kb in keys.key_blocks:
        if kb.mute:
            kb.mute = False
            unmuted += 1
log("unmuted %d keys" % unmuted)

# --- 3. Unhide meshes/armatures only (write only on difference) ---
unhidden = 0
for ob in needed:
    if ob.hide_viewport:
        ob.hide_viewport = False
        unhidden += 1
    if ob.hide_render:
        ob.hide_render = False
        unhidden += 1
    try:
        if ob.hide_select:
            ob.hide_select = False  # EyelashesCollapsed lesson
            unhidden += 1
    except Exception:
        pass
    try:
        if ob.hide_get():
            ob.hide_set(False)
            unhidden += 1
    except Exception:
        pass
log("unhide writes %d" % unhidden)

# --- 3b. Link/select ALL meshes+armatures, whatever collection they
# live in (Dec 12 selection fix, see header e). Outfit meshes sit in
# excluded/hidden collections (or collections outside the view-layer
# tree entirely); they must end up selected or use_selection drops
# them silently.
# 1. Link every needed object directly into the scene collection if it
#    is not already a direct member (extra collection membership is
#    harmless; the source file on disk is untouched).
scene_coll = bpy.context.scene.collection
scene_member_names = {o.name for o in scene_coll.objects}
linked = 0
for ob in needed:
    if ob.name not in scene_member_names:
        scene_coll.objects.link(ob)
        linked += 1

# 2. Un-exclude + unhide EVERY layer collection (diff writes only), and
#    unhide every collection datablock, so no needed object stays
#    excluded/hidden through its original collection.
unexcluded = 0


def _unexclude_all(layer_coll):
    global unexcluded
    if layer_coll.exclude:
        layer_coll.exclude = False
        unexcluded += 1
    if layer_coll.hide_viewport:
        layer_coll.hide_viewport = False
    for child in layer_coll.children:
        _unexclude_all(child)


_unexclude_all(bpy.context.view_layer.layer_collection)
for coll in bpy.data.collections:
    if coll.hide_viewport:
        coll.hide_viewport = False
    if coll.hide_render:
        coll.hide_render = False
    try:
        if coll.hide_select:
            coll.hide_select = False
    except Exception:
        pass

# 3. Unhide needed objects AGAIN now that they are in the view layer
#    (hide_get/hide_set raise for objects outside it — the first pass
#    in step 3 silently skipped exactly the outfit meshes).
for ob in needed:
    if ob.hide_viewport:
        ob.hide_viewport = False
        unhidden += 1
    if ob.hide_render:
        ob.hide_render = False
        unhidden += 1
    try:
        if ob.hide_select:
            ob.hide_select = False
            unhidden += 1
    except Exception:
        pass
    try:
        if ob.hide_get():
            ob.hide_set(False)
            unhidden += 1
    except Exception:
        pass

# 4. THE missing step: refresh the view layer so freshly linked
#    objects exist in it before select_set() is called on them.
bpy.context.view_layer.update()
view_layer_names = {o.name for o in bpy.context.view_layer.objects}
missing_from_view_layer = sorted(needed_names - view_layer_names)
print("LANE3 VIEW-LAYER PREP: %d layer collections un-excluded, "
      "%d needed objects linked into scene collection, "
      "%d/%d needed objects in view layer, missing: %s"
      % (unexcluded, linked, len(needed_names) - len(missing_from_view_layer),
         len(needed_names), missing_from_view_layer), flush=True)
assert not missing_from_view_layer, \
    "needed objects still outside view layer: %s" % missing_from_view_layer
log("view-layer prep")

# --- 3c. Free images no selected material references ---
# use_selection export can only emit textures from selected meshes'
# materials. Image datablocks outside that set (backups, unused packed
# copies) only cost RAM. Source file on disk untouched.
used_images = set()


def _collect_images(node_tree, seen):
    if node_tree is None or node_tree.name in seen:
        return
    seen.add(node_tree.name)
    for node in node_tree.nodes:
        img = getattr(node, 'image', None)
        if img is not None:
            used_images.add(img.name)
        _collect_images(getattr(node, 'node_tree', None), seen)


for ob in meshes:
    for slot in ob.material_slots:
        mat = slot.material
        if mat is not None:
            _collect_images(getattr(mat, 'node_tree', None), set())

images_before = len(bpy.data.images)
images_removed = 0
for img in list(bpy.data.images):
    if img.name not in used_images:
        try:
            bpy.data.images.remove(img, do_unlink=True)
            images_removed += 1
        except Exception:
            pass
gc.collect()
print("LANE3 IMAGES: %d before, %d used by selected materials, %d unused removed"
      % (images_before, len(used_images), images_removed), flush=True)
log("unused images freed")

# --- 4. Select ALL character meshes + armatures, nothing else ---
# No swallowed exceptions here: if a needed object cannot be selected
# the export would silently drop it (Dec 12: 14/176 meshes shipped).
# Fail loudly instead.
for o in bpy.context.view_layer.objects:
    want = o.name in needed_names
    if o.select_get() != want:
        o.select_set(want)
bpy.context.view_layer.update()
selected_names = {o.name for o in bpy.context.view_layer.objects if o.select_get()}
not_selected = sorted(needed_names - selected_names)
extra_selected = sorted(selected_names - needed_names)
print("LANE3 SELECTION: %d selected of %d needed, not selected: %s, extra: %s"
      % (len(selected_names), len(needed_names), not_selected, extra_selected), flush=True)
assert not not_selected, "needed objects failed to select: %s" % not_selected
assert not extra_selected, "unexpected objects selected: %s" % extra_selected
if armatures:
    bpy.context.view_layer.objects.active = armatures[0]
elif meshes:
    bpy.context.view_layer.objects.active = meshes[0]
log("selected %d objects" % len(selected_names))

bones = sum(len(a.data.bones) for a in armatures)
gc.collect()
log("pre-export")

bpy.ops.export_scene.gltf(
    filepath=OUT_GLB,
    export_format='GLB',
    export_image_format='AUTO',
    export_morph=True,
    export_morph_normal=True,
    export_skins=True,
    export_def_bones=True,
    export_apply=False,
    export_yup=True,
    export_animations=False,
    export_lights=False,
    export_cameras=False,
    use_selection=True,
)
log("export done")

report = {
    "blend": BLEND,
    "out_glb": OUT_GLB,
    "out_glb_bytes": os.path.getsize(OUT_GLB),
    "meshes": len(meshes),
    "armatures": len(armatures),
    "bones": bones,
    "shape_keys_total": total_keys,
    "shape_keys_muted_before": muted_before,
    "shape_keys_unmuted": unmuted,
    "shape_keys_per_mesh": per_mesh,
    "layer_collections_unexcluded": unexcluded,
    "objects_linked_into_scene_collection": linked,
    "needed_objects": len(needed),
    "selected_objects": len(selected_names),
    "selected_meshes": sum(1 for o in meshes if o.name in selected_names),
    "selected_armatures": sum(1 for o in armatures if o.name in selected_names),
    "unhide_writes": unhidden,
    "images_before": images_before,
    "images_used_by_selected": len(used_images),
    "images_unused_removed": images_removed,
    "rss_mb_at_report": rss_mb(),
    "exporter": "bpy.ops.export_scene.gltf (Blender built-in glTF 2.0, Khronos glTF-Blender-IO)",
    "export_morph": True,
    "export_morph_normal": True,
    "export_skins": True,
    "export_def_bones": True,
    "export_apply": False,
}
with open(REPORT, 'w') as f:
    json.dump(report, f, indent=1)
print("LANE3 EXPORT DONE: %s -> %s (%d bytes, %d shape keys, %d meshes, %d bones, %d muted-before)"
      % (BLEND, OUT_GLB, report["out_glb_bytes"], total_keys, len(meshes), bones, muted_before), flush=True)
