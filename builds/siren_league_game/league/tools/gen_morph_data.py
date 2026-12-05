#!/usr/bin/env python3
"""Morph role bridge generator (XXXSL Creation Suite).

Source-first (MORPH_STANDARD.md): dials are PULLED from each girl's own GLB -
never invented, never renamed. This script:

  1. Rebuilds league/data/morph_inventory.json from the shipped GLBs
     (every shape-key NAME, per mesh - the dial inventory).
  2. Emits league/data/morph_roles.json - the canonical dial roles
     (the middle of the bridge, same pattern as the bone retarget bridge).
  3. Emits league/data/morph_profiles.json - per girl, which of HER OWN key
     names serve each canonical role (with a scale), which keys are pose
     correctives / engine-driven (not user dials), and which stay unmapped.
  4. If a built body exists at models/built/<slug>_built.glb (wardrobe
     completion program output carrying the STD standard dial set - see
     build_standard_dials.py), its keys are merged into her profile with
     source "built" and the profile records built_body_glb so the editor
     loads the built body for her.

Run: python3 league/tools/gen_morph_data.py
"""
import json
import os
import re
import struct
import sys

GAME = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MODELS = os.path.join(GAME, "models")
BUILT = os.path.join(MODELS, "built")
DATA = os.path.join(GAME, "league", "data")

# ---------------------------------------------------------------- roles
# Canonical dial roles. A preset/pack is a set of role -> value (0..1 dial
# positions); a girl wears it through her own keys via her profile.
ROLES = {
    # body
    "body_size":      ("body", "Body size", "Overall frame size (full-body size morphs)."),
    "body_mass":      ("body", "Body mass", "Weight / voluptuousness of the whole frame."),
    "body_tone":      ("body", "Muscle tone", "Muscle definition across the body."),
    "body_shape":     ("body", "Body character shape", "Full-body character morphs (whole-figure shape)."),
    "belly_size":     ("body", "Belly size", "Belly / abdomen fullness."),
    "belly_pregnant": ("body", "Belly - pregnant / inflated", "Pregnancy / inflation belly morphs."),
    "breast_size":    ("body", "Breast size", "Breast volume."),
    "breast_shape":   ("body", "Breast shape", "Breast shape variants (perk, round, teardrop...)."),
    "breast_sag":     ("body", "Breast sag", "Breast droop / ptosis."),
    "nipple_size":    ("body", "Nipple size", "Nipple size and prominence."),
    "areola_size":    ("body", "Areola size", "Areola size / depth."),
    "butt_size":      ("body", "Butt size", "Glute volume."),
    "butt_shape":     ("body", "Butt shape", "Glute shape variants."),
    "waist_width":    ("body", "Waist width", "Waist width dial position (low = slim on most sources)."),
    "hip_width":      ("body", "Hip width", "Hip width."),
    "thigh_size":     ("body", "Thigh size", "Thigh volume."),
    "thigh_tone":     ("body", "Thigh tone", "Thigh muscle definition."),
    "calf_size":      ("body", "Calf size", "Calf volume."),
    "arm_size":       ("body", "Arm size", "Arm volume."),
    "shoulder_width": ("body", "Shoulder width", "Shoulder breadth."),
    "neck_size":      ("body", "Neck", "Neck thickness / length morphs."),
    # face
    "face_shape":     ("face", "Face character shape", "Full-face character morphs."),
    "face_width":     ("face", "Face width", "Whole-face width."),
    "brow_raise":     ("face", "Brow raise", "Brow up / inner-up / outer-up units."),
    "brow_lower":     ("face", "Brow lower", "Brow down units."),
    "eye_size":       ("face", "Eye size", "Eye size morphs."),
    "eye_open":       ("face", "Eye open / lids", "Lid and blink units (editor-driven)."),
    "iris_size":      ("face", "Iris / pupil size", "Iris and pupil size."),
    "nose_size":      ("face", "Nose size", "Nose size morphs."),
    "nose_shape":     ("face", "Nose shape", "Nose shape / bridge / flare morphs."),
    "lips_full":      ("face", "Lip fullness", "Lip volume / roll morphs."),
    "mouth_width":    ("face", "Mouth width", "Mouth width / stretch morphs."),
    "jaw_width":      ("face", "Jaw width", "Jaw width morphs."),
    "jaw_forward":    ("face", "Jaw forward", "Jaw forward / recess morphs."),
    "cheek_full":     ("face", "Cheek fullness", "Cheek volume morphs."),
    "cheekbones":     ("face", "Cheekbones", "Cheekbone prominence."),
    # expressions (FACS-style units shipped by the sources)
    "expr_smile":     ("expression", "Smile", "Smile / dimple units."),
    "expr_frown":     ("expression", "Frown / sad", "Frown and sad units."),
    "expr_mouth":     ("expression", "Mouth poses", "Pucker, funnel, press, close, open mouth units."),
    "expr_cheek":     ("expression", "Cheek poses", "Cheek puff / squint units."),
    "expr_nose":      ("expression", "Nose poses", "Sneer / flare units."),
    "expr_jaw":       ("expression", "Jaw poses", "Jaw open / shift units."),
    "expr_eyes":      ("expression", "Eye expressions", "Squint, wide, angry, surprise eye units."),
    # anatomy (adult detail set, MORPH_STANDARD.md)
    "anatomy_open":   ("anatomy", "Anatomy - open", "Genital / anus open-spread-pull units."),
    "anatomy_detail": ("anatomy", "Anatomy - detail", "Genital / anus style, size and close units."),
}

# Built-body standard dial set (build_standard_dials.py) -> roles, explicit.
STD_ROLES = {
    "STD Belly Size": "belly_size",
    "STD Breast Size": "breast_size",
    "STD Breast Lift": "breast_shape",
    "STD Butt Size": "butt_size",
    "STD Waist Slim": "waist_width",
    "STD Hip Width": "hip_width",
    "STD Thigh Size": "thigh_size",
    "STD Brow Raise": "brow_raise",
    "STD Eye Size": "eye_size",
    "STD Nose Size": "nose_size",
    "STD Lips Full": "lips_full",
    "STD Jaw Width": "jaw_width",
    "STD Cheek Full": "cheek_full",
    "STD Chin Size": "chin_size",
}
ROLES["chin_size"] = ("face", "Chin size", "Chin size / prominence morphs.")

CORRECTIVE_RE = re.compile(
    r"(pjcm|mcm_|_cbs_|corrective|bend fix|joint.?correct|_fix$|fix\s*$)", re.I)
GAZE_RE = re.compile(r"(look(in|out|up|down|left|right)|gaze)", re.I)


def classify(name):
    """Return (role or None, klass) where klass is dial/corrective/gaze/other."""
    n = name.lower().strip()
    if name in STD_ROLES:
        return STD_ROLES[name], "dial"
    if CORRECTIVE_RE.search(n):
        return None, "corrective"
    # anatomy first (names are explicit in the sources)
    if re.search(r"(pussy|vagin|gens|anus|genital|vulva|labia|cervix|clitoris|cameltoe)", n):
        if re.search(r"(open|spread|pull|push)", n):
            return "anatomy_open", "dial"
        return "anatomy_detail", "dial"
    if "areola" in n:
        return "areola_size", "dial"
    if "nipple" in n:
        return "nipple_size", "dial"
    # tone / definition beats the part-size rules below
    if "fitnesssize" in n.replace(" ", ""):
        return "body_tone", "dial"
    if re.search(r"(definition|tone|muscle|fitness)", n) and "size" not in n:
        if "thigh" in n:
            return "thigh_tone", "dial"
        return "body_tone", "dial"
    if re.search(r"(preg|inflate)", n):
        return "belly_pregnant", "dial"
    if re.search(r"(breast|boob|bust)", n):
        if re.search(r"(sag|droop|ptosis|hang)", n):
            return "breast_sag", "dial"
        if "shape" in n or "perk" in n:
            return "breast_shape", "dial"
        return "breast_size", "dial"
    if re.search(r"(belly|abdomen|stomach|tummy)", n):
        return "belly_size", "dial"
    if re.search(r"(butt|glute)", n):
        if "size" in n or "large" in n or "big" in n:
            return "butt_size", "dial"
        if re.search(r"(shape|open|lift|round)", n):
            return "butt_shape", "dial"
        return "butt_size", "dial"
    if "waist" in n:
        return "waist_width", "dial"
    if re.search(r"\bhip", n) or "hips" in n:
        return "hip_width", "dial"
    if "thigh" in n:
        return "thigh_size", "dial"
    if re.search(r"(calf|calves)", n):
        return "calf_size", "dial"
    if "shoulder" in n:
        return "shoulder_width", "dial"
    if re.search(r"(arm)", n) and "armor" not in n and "armour" not in n:
        return "arm_size", "dial"
    if "neck" in n:
        return "neck_size", "dial"
    # full-body character morphs
    if re.search(r"(voluptuous|bodybuilder|heavyset|weight|obese|emaciated|heavy|fat\b)", n):
        return "body_mass", "dial"
    if re.search(r"(tg body|aimei body|body\.dsf)", n) or n.endswith(" body"):
        return "body_shape", "dial"
    if re.search(r"(bodysize|body size)", n):
        return "body_size", "dial"
    # ---- face
    if re.search(r"(tg face|aimei head|face \d|head\.dsf)", n) or n.endswith(" head"):
        return "face_shape", "dial"
    if "cheekbone" in n:
        return "cheekbones", "dial"
    if "cheek" in n:
        if re.search(r"(puff|squint)", n):
            return "expr_cheek", "dial"
        return "cheek_full", "dial"
    if "brow" in n:
        if re.search(r"(down|lower|innerdown)", n):
            return "brow_lower", "dial"
        return "brow_raise", "dial"
    if re.search(r"(iris|pupil)", n):
        return "iris_size", "dial"
    if re.search(r"(eye|lid|lash)", n):
        if GAZE_RE.search(n):
            return None, "gaze"
        if re.search(r"(size|big|small)", n):
            return "eye_size", "dial"
        if re.search(r"(sad|angry|smile|cringe|surprise|squint|wide)", n):
            return "expr_eyes", "dial"
        return "eye_open", "dial"
    if re.search(r"(nose|nasal|nostril)", n):
        if re.search(r"(sneer|flare)", n):
            return "expr_nose", "dial"
        if "size" in n:
            return "nose_size", "dial"
        return "nose_shape", "dial"
    if "lip" in n:
        return "lips_full", "dial"
    if "mouth" in n:
        if "smile" in n or "dimple" in n:
            return "expr_smile", "dial"
        if "frown" in n:
            return "expr_frown", "dial"
        if "width" in n:
            return "mouth_width", "dial"
        return "expr_mouth", "dial"
    if "jaw" in n:
        if re.search(r"(forward|recess|prognath|underbite|overbite)", n):
            return "jaw_forward", "dial"
        if re.search(r"(open|left|right|shift)", n):
            return "expr_jaw", "dial"
        return "jaw_width", "dial"
    if "chin" in n:
        return "chin_size", "dial"
    if re.search(r"\bear\b|ears", n):
        return "ear_size", "dial"
    ROLES.setdefault("ear_size", ("face", "Ear size", "Ear morphs."))
    if "face" in n and re.search(r"(width|wide)", n):
        return "face_width", "dial"
    if "smile" in n:
        return "expr_smile", "dial"
    if "frown" in n or re.search(r"\bsad\b", n):
        return "expr_frown", "dial"
    if "swallow" in n or "tongue" in n or "teeth" in n:
        return None, "other"
    if re.search(r"(finger|hand\b|toe|foot|feet)", n):
        return None, "other"
    if n.startswith("hair "):
        return None, "other"  # hair follow keys ride their body key's motion
    return None, "other"


def glb_target_names(path):
    """mesh name -> [target names] from a GLB's JSON chunk."""
    with open(path, "rb") as f:
        head = f.read(12)
        if len(head) < 12 or struct.unpack("<I", head[:4])[0] != 0x46546C67:
            return {}
        clen, _ctype = struct.unpack("<II", f.read(8))
        js = json.loads(f.read(clen))
    out = {}
    for m in js.get("meshes", []):
        names = (m.get("extras") or {}).get("targetNames") or []
        if names:
            out[m.get("name", "?")] = list(names)
    return out


def build_profile(slug, meshes, source):
    roles = {}
    correctives, gaze, other = [], [], []
    seen = set()
    for mesh, names in meshes.items():
        for nm in names:
            if nm in seen:
                continue
            seen.add(nm)
            role, klass = classify(nm)
            if klass == "corrective":
                correctives.append(nm)
            elif klass == "gaze":
                gaze.append(nm)
            elif role is None:
                other.append(nm)
            else:
                roles.setdefault(role, []).append(
                    {"key": nm, "source": source, "scale": 1.0})
    return roles, correctives, gaze, other, len(seen)


PRESERVE_KEYS = ("starting_role_values", "body_type", "body_type_source")


def load_existing_profiles():
    path = os.path.join(DATA, "morph_profiles.json")
    if os.path.exists(path):
        try:
            return json.load(open(path)).get("girls", {})
        except Exception:
            return {}
    return {}


def main():
    inventory = {}
    profiles = {}
    existing = load_existing_profiles()
    slugs = sorted(fn[:-4] for fn in os.listdir(MODELS) if fn.endswith(".glb"))
    for slug in slugs:
        meshes = glb_target_names(os.path.join(MODELS, slug + ".glb"))
        inventory[slug] = {"meshes": meshes}
        roles, corr, gaze, other, total = build_profile(slug, meshes, "own")
        prof = {
            "key_count": total,
            "roles": roles,
            "correctives": sorted(corr),
            "gaze_engine": sorted(gaze),
            "unmapped": sorted(other),
        }
        built_path = os.path.join(BUILT, slug + "_built.glb")
        if os.path.exists(built_path):
            bmeshes = glb_target_names(built_path)
            broles, _bc, _bg, bother, btotal = build_profile(slug, bmeshes, "built")
            for role, entries in broles.items():
                roles.setdefault(role, []).extend(entries)
            prof["built_body_glb"] = "res://models/built/%s_built.glb" % slug
            prof["built_key_count"] = btotal
            prof["built_unmapped"] = sorted(bother)
            prof["roles"] = roles
        prof["role_coverage"] = sorted(roles.keys())
        # Sibling-owned registrations (Body Variance Program assignment
        # table) survive regeneration - this generator owns the key/role
        # mapping, never the assignments.
        old_prof = existing.get(slug, {})
        for key in PRESERVE_KEYS:
            if key in old_prof:
                prof[key] = old_prof[key]
        profiles[slug] = prof
        print("%-14s keys=%4d roles=%2d correctives=%d unmapped=%d%s" % (
            slug, total, len(roles), len(corr), len(other),
            " +built(%d)" % prof.get("built_key_count", 0) if "built_body_glb" in prof else ""))

    with open(os.path.join(DATA, "morph_inventory.json"), "w") as f:
        json.dump(inventory, f, indent=1, sort_keys=True)
    roles_doc = {
        "_about": "Canonical morph dial roles for XXXSL. A preset or pack is a "
                  "set of role -> value (0..1). Each girl wears roles through "
                  "HER OWN shape keys via league/data/morph_profiles.json - "
                  "her keys are never renamed (same bridge pattern as the "
                  "bone retarget bridge). Generated by league/tools/gen_morph_data.py.",
        "roles": {r: {"group": g, "label": lbl, "about": ab}
                  for r, (g, lbl, ab) in sorted(ROLES.items())},
    }
    with open(os.path.join(DATA, "morph_roles.json"), "w") as f:
        json.dump(roles_doc, f, indent=1)
    profiles_doc = {
        "_about": "Per-girl morph mapping profiles: canonical role -> her own "
                  "shape-key names (source 'own' = pulled from her source GLB; "
                  "source 'built' = standard dial set created on her built body "
                  "by league/tools/build_standard_dials.py). Correctives and "
                  "gaze units are engine-driven and stay out of the dial set. "
                  "Generated by league/tools/gen_morph_data.py - do not hand-edit.",
        "girls": profiles,
    }
    with open(os.path.join(DATA, "morph_profiles.json"), "w") as f:
        json.dump(profiles_doc, f, indent=1)
    print("wrote morph_inventory.json, morph_roles.json, morph_profiles.json")


if __name__ == "__main__":
    sys.exit(main())
