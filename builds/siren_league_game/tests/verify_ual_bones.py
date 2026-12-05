#!/usr/bin/env python3
"""Verify the UAL bone-name standard on every girl GLB in models/.

Reads each GLB's JSON chunk directly (no Godot import needed) and reports
how many of the 22 UAL core bone names appear literally as skin-joint node
names. The UAL animation bridge (anim_shelf clips, fighter clips, future
mocap retargets) keys tracks by these names, so this number is exactly
"how much of a UAL clip can drive this girl today".

Usage: python3 tests/verify_ual_bones.py [models_dir]
Exit code: 0 if every non-stylized girl is 22/22, else 1.
"""
import json
import os
import struct
import sys

CORE = ["pelvis", "spine_01", "spine_02", "spine_03", "neck_01", "Head",
        "clavicle_l", "upperarm_l", "lowerarm_l", "hand_l",
        "clavicle_r", "upperarm_r", "lowerarm_r", "hand_r",
        "thigh_l", "calf_l", "foot_l", "thigh_r", "calf_r", "foot_r",
        "ball_l", "ball_r"]

# Stylized non-humanoid-proportioned rigs that cannot take UAL clips by
# design (documented in league/ANIMATION_MAPPING.md).
STYLIZED = {"baker.glb"}


def joint_names(path):
    with open(path, "rb") as f:
        magic, _ver, _length = struct.unpack("<III", f.read(12))
        if magic != 0x46546C67:
            raise ValueError("not a GLB")
        clen, _ctype = struct.unpack("<II", f.read(8))
        gltf = json.loads(f.read(clen))
    names = set()
    for skin in gltf.get("skins", []):
        for j in skin.get("joints", []):
            names.add(gltf["nodes"][j].get("name", ""))
    return names


def main():
    models = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "..", "models")
    bad = 0
    for fn in sorted(os.listdir(models)):
        if not fn.endswith(".glb"):
            continue
        names = joint_names(os.path.join(models, fn))
        have = [b for b in CORE if b in names]
        missing = [b for b in CORE if b not in names]
        tag = ""
        if fn in STYLIZED:
            tag = " (stylized rig - UAL n/a)"
        elif missing:
            bad += 1
        print(f"{fn:22s} UAL core {len(have):2d}/22" +
              (f"  missing: {','.join(missing)}" if missing else "") + tag)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
