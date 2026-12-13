#!/usr/bin/env python3
"""Import an SFM/Source model (.mdl) into a working .blend copy.

Some native-nude girls ship only as Source-engine packs (MDL/VVD/VTX).
Blender Source Tools (io_scene_valvesource) imports the .mdl; this script
saves the imported scene as a NEW working .blend so the standard
measurement pipeline (measure_native_nude.py) can tape it like any other
girl. The maker's original files are never touched.

Usage (Blender with Source Tools installed, e.g. the 4.2 user config):
  blender -b --factory-startup -noaudio --python import_sfm_model.py -- \
      <model.mdl> <out.blend>
"""
import bpy
import sys


def main():
    argv = sys.argv[sys.argv.index("--") + 1:]
    mdl_path, out_blend = argv[0], argv[1]
    bpy.ops.wm.read_factory_settings(use_empty=True)
    try:
        bpy.ops.preferences.addon_enable(module="io_scene_valvesource")
    except Exception as e:
        print("ADDON_ENABLE_FAILED", e)
    res = bpy.ops.import_scene.smd(filepath=mdl_path)
    print("IMPORT_RESULT", res)
    print("OBJECTS", [(o.name, o.type) for o in bpy.data.objects])
    bpy.ops.wm.save_as_mainfile(filepath=out_blend)
    print("SAVED", out_blend)


if __name__ == "__main__":
    main()
