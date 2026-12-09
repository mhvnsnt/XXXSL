# prep_and_export.py -- <cfg.json>
# Variant-driver blends (Mustard-style) re-hide keep objects via drivers on
# hide_viewport/hide_render when the depsgraph evaluates. Strip those drivers
# in-session (working state only; source file untouched), unhide the keep set,
# then run the standard fix_export.py unchanged.
import bpy, sys, json

cfg_path = sys.argv[sys.argv.index('--') + 1]
cfg = json.load(open(cfg_path))
keep = set(cfg.get('keep') or [])

vl_names = {o.name for o in bpy.context.view_layer.objects}
for name in keep:
    ob = bpy.data.objects.get(name)
    if ob is None:
        print('PREP missing object', name)
        continue
    # Link EVERY keep object into the scene collection unconditionally:
    # objects in side collections (e.g. hobossy 'particle hair') can appear in
    # view_layer.objects yet silently refuse selection, and the exporter then
    # skips them without any error. A second collection membership is harmless.
    if ob.name not in bpy.context.scene.collection.objects:
        try:
            bpy.context.scene.collection.objects.link(ob)
            print('PREP linked into scene collection:', name)
        except Exception as e:
            print('PREP link failed', name, e)
    if ob.animation_data:
        for drv in list(ob.animation_data.drivers):
            if drv.data_path in ('hide_viewport', 'hide_render', 'hide'):
                ob.animation_data.drivers.remove(drv)
                print('PREP stripped driver', name, drv.data_path)
    ob.hide_viewport = False
    ob.hide_render = False
    ob.hide_set(False)
    print('PREP unhid', name)

bpy.context.view_layer.update()
for name in keep:
    ob = bpy.data.objects.get(name)
    if ob is not None:
        print('PREP state', name, 'hide_viewport=', ob.hide_viewport, 'hide_render=', ob.hide_render)

src = open('/home/hatch/workspace/xxxsl-wiring/fix-pass/fix_export.py').read()
exec(compile(src, 'fix_export.py', 'exec'))
