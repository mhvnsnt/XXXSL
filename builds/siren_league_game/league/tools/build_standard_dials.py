#!/usr/bin/env python3
"""Built-body standard dial set (XXXSL wardrobe completion support).

Girls whose shipped GLB carries NO shape keys get a built body from the
wardrobe completion program. This script gives that body the STANDARD DIAL
SET as real shape keys at build time, so a built girl is as editable in the
Creation Suite as a source-rich girl (boss's order, 2026-12-04):

    STD Belly Size, STD Breast Size, STD Breast Lift, STD Butt Size,
    STD Waist Slim, STD Hip Width, STD Thigh Size,
    STD Brow Raise, STD Eye Size, STD Nose Size, STD Lips Full,
    STD Jaw Width, STD Cheek Full, STD Chin Size

The key names are the contract: league/tools/gen_morph_data.py maps every
"STD ..." name to its canonical role and registers the keys in her morph
profile with source "built". Displacements are procedural starting points
computed from the mesh's own proportions (height bands + detected front),
NOT pulled source morphs - that is why they carry the STD prefix and the
"built" source tag, never an "own" tag.

Works on a COPY; the shipped GLB is never touched (perfect-base rule).

Usage:
    blender -b --python build_standard_dials.py -- <in.glb> <out.glb>
"""
import math
import sys

import bpy
from mathutils import Vector

SKIP_WORDS = ("hair", "horn", "lash", "scalp", "boot", "glove", "pants",
              "top", "skirt", "dress", "hat", "cape", "tail", "wing",
              "weapon", "sword", "shield", "bag", "belt", "jewel",
              "earring", "necklace", "glasses")


def pick_body_mesh():
    best, best_score = None, -1
    for obj in bpy.context.scene.objects:
        if obj.type != "MESH":
            continue
        name = obj.name.lower()
        if any(w in name for w in SKIP_WORDS):
            continue
        score = len(obj.data.vertices)
        if score > best_score:
            best, best_score = obj, score
    return best


def bump(t):
    """Smooth 0..1 -> 0..1 bump, 0 at both ends, 1 in the middle."""
    t = max(0.0, min(1.0, t))
    return math.sin(math.pi * t) ** 1.5


def main():
    argv = sys.argv[sys.argv.index("--") + 1:]
    src, dst = argv[0], argv[1]
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=src)
    obj = pick_body_mesh()
    if obj is None:
        raise RuntimeError("no body mesh found")
    print("STD-DIALS: body mesh =", obj.name, "verts =", len(obj.data.vertices))
    mesh = obj.data
    mw = obj.matrix_world
    rot = mw.to_3x3()
    inv_rot = rot.inverted()

    world = [mw @ v.co for v in mesh.vertices]
    zs = [w.z for w in world]
    z0, z1 = min(zs), max(zs)
    H = z1 - z0
    print("STD-DIALS: height =", round(H, 3))

    def band_frac(z, a, b):
        return bump((z - (z0 + a * H)) / ((b - a) * H))

    # Spine axis per height: median x/y of verts near that height,
    # precomputed into height bins so per-vertex lookups stay O(1).
    NBINS = 240
    bin_xs = [[] for _ in range(NBINS)]
    bin_ys = [[] for _ in range(NBINS)]
    for w in world:
        b = int((w.z - z0) / H * (NBINS - 1))
        bin_xs[b].append(w.x)
        bin_ys[b].append(w.y)
    axis_cache = []
    for b in range(NBINS):
        xs, ys = bin_xs[b], bin_ys[b]
        if xs:
            xs.sort(); ys.sort()
            axis_cache.append((xs[len(xs) // 2], ys[len(ys) // 2]))
        else:
            axis_cache.append(None)
    for b in range(NBINS):
        if axis_cache[b] is None:
            lo = next((axis_cache[j] for j in range(b, -1, -1) if axis_cache[j]), None)
            hi = next((axis_cache[j] for j in range(b, NBINS) if axis_cache[j]), None)
            axis_cache[b] = lo or hi or (0.0, 0.0)

    def axis_at(z, tol=0.02 * H):
        b = int(max(0.0, min(0.9999, (z - z0) / H)) * NBINS)
        return axis_cache[b]

    # Front detection: in the chest band the farthest horizontal outliers
    # are the breasts; their mean direction is the front.
    chest = [w for w in world
             if z0 + 0.66 * H < w.z < z0 + 0.78 * H and abs(w.x) < 0.25 * H]
    ax, ay = axis_at(z0 + 0.71 * H)
    chest.sort(key=lambda w: -abs(w.y - ay))
    front_sign = 1.0
    if chest:
        front_sign = 1.0 if sum(w.y - ay for w in chest[:24]) >= 0 else -1.0
    print("STD-DIALS: front_sign =", front_sign)

    def radial(w, cx, cy):
        d = Vector((w.x - cx, w.y - cy, 0.0))
        if d.length < 1e-6:
            return Vector((0.0, 0.0, 0.0)), 0.0
        return d.normalized(), d.length

    # Each key: fn(world_vert) -> world-space displacement vector.
    def belly(w):
        b = band_frac(w.z, 0.50, 0.615)
        if b <= 0:
            return Vector()
        cx, cy = axis_at(w.z)
        r, _ = radial(w, cx, cy)
        frontness = max(0.0, r.y * front_sign)
        return r * (b * (0.30 + 0.70 * frontness) * 0.030 * H)

    def breast_size(w):
        b = band_frac(w.z, 0.655, 0.765)
        if b <= 0 or abs(w.x) > 0.17 * H:
            return Vector()
        cx, cy = axis_at(w.z)
        r, _ = radial(w, cx, cy)
        frontness = max(0.0, r.y * front_sign)
        if frontness <= 0.05:
            return Vector()
        d = Vector((0.0, front_sign, 0.0)) + r * 0.35
        return d.normalized() * (b * frontness * 0.034 * H)

    def breast_lift(w):
        b = band_frac(w.z, 0.645, 0.755)
        if b <= 0 or abs(w.x) > 0.17 * H:
            return Vector()
        cx, cy = axis_at(w.z)
        r, _ = radial(w, cx, cy)
        frontness = max(0.0, r.y * front_sign)
        if frontness <= 0.05:
            return Vector()
        d = Vector((0.0, front_sign * 0.4, 1.0))
        return d.normalized() * (b * frontness * 0.016 * H)

    def butt(w):
        b = band_frac(w.z, 0.495, 0.605)
        if b <= 0:
            return Vector()
        cx, cy = axis_at(w.z)
        r, _ = radial(w, cx, cy)
        backness = max(0.0, -r.y * front_sign)
        if backness <= 0.05:
            return Vector()
        d = Vector((0.0, -front_sign, 0.0)) + r * 0.30
        return d.normalized() * (b * backness * 0.034 * H)

    def waist_slim(w):
        b = band_frac(w.z, 0.575, 0.65)
        if b <= 0:
            return Vector()
        cx, cy = axis_at(w.z)
        r, _ = radial(w, cx, cy)
        return r * (-b * 0.020 * H)

    def hip_width(w):
        b = band_frac(w.z, 0.50, 0.58)
        if b <= 0 or abs(w.x) < 0.02 * H:
            return Vector()
        return Vector((math.copysign(1.0, w.x), 0.0, 0.0)) * (b * 0.022 * H)

    def thigh(w):
        b = band_frac(w.z, 0.30, 0.50)
        if b <= 0:
            return Vector()
        leg_x = math.copysign(0.055 * H, w.x if abs(w.x) > 1e-5 else 1.0)
        _cx, cy = axis_at(w.z)
        r, _ = radial(w, leg_x, cy)
        return r * (b * 0.020 * H)

    HEAD0 = 0.845  # head band starts at this height fraction

    def head_t(w):
        return (w.z - (z0 + HEAD0 * H)) / ((1.0 - HEAD0) * H)

    def face_gate(w, t0, t1, xmax=None):
        t = head_t(w)
        if t < 0 or t > 1:
            return 0.0
        cx, cy = axis_at(w.z)
        r, _ = radial(w, cx, cy)
        frontness = max(0.0, r.y * front_sign)
        if frontness <= 0.05:
            return 0.0
        if xmax is not None and abs(w.x - cx) > xmax * H:
            return 0.0
        return bump((t - t0) / (t1 - t0)) * frontness

    def brow(w):
        g = face_gate(w, 0.60, 0.82)
        return Vector((0.0, 0.0, 1.0)) * (g * 0.006 * H)

    def eye_size(w):
        g = face_gate(w, 0.46, 0.66)
        return Vector((0.0, front_sign, 0.0)) * (g * 0.005 * H)

    def nose(w):
        g = face_gate(w, 0.32, 0.54, xmax=0.035)
        return Vector((0.0, front_sign, 0.0)) * (g * 0.007 * H)

    def lips(w):
        g = face_gate(w, 0.18, 0.36, xmax=0.05)
        return Vector((0.0, front_sign, 0.0)) * (g * 0.006 * H)

    def jaw(w):
        t = head_t(w)
        if t < 0.06 or t > 0.32:
            return Vector()
        cx, _cy = axis_at(w.z)
        if abs(w.x - cx) < 0.02 * H:
            return Vector()
        b = bump((t - 0.06) / 0.26)
        return Vector((math.copysign(1.0, w.x - cx), 0.0, 0.0)) * (b * 0.008 * H)

    def cheek(w):
        t = head_t(w)
        if t < 0.28 or t > 0.52:
            return Vector()
        cx, cy = axis_at(w.z)
        if not (0.02 * H < abs(w.x - cx) < 0.095 * H):
            return Vector()
        r, _ = radial(w, cx, cy)
        frontness = max(0.0, r.y * front_sign)
        if frontness <= 0.05:
            return Vector()
        d = Vector((math.copysign(0.6, w.x - cx), front_sign * 0.6, 0.0))
        return d.normalized() * (bump((t - 0.28) / 0.24) * frontness * 0.007 * H)

    def chin(w):
        g = face_gate(w, -0.02, 0.18, xmax=0.04)
        d = Vector((0.0, front_sign * 0.7, -0.3))
        return d.normalized() * (g * 0.006 * H)

    KEYS = [
        ("STD Belly Size", belly),
        ("STD Breast Size", breast_size),
        ("STD Breast Lift", breast_lift),
        ("STD Butt Size", butt),
        ("STD Waist Slim", waist_slim),
        ("STD Hip Width", hip_width),
        ("STD Thigh Size", thigh),
        ("STD Brow Raise", brow),
        ("STD Eye Size", eye_size),
        ("STD Nose Size", nose),
        ("STD Lips Full", lips),
        ("STD Jaw Width", jaw),
        ("STD Cheek Full", cheek),
        ("STD Chin Size", chin),
    ]

    if mesh.shape_keys is None:
        obj.shape_key_add(name="Basis", from_mix=False)
    basis = [v.co.copy() for v in mesh.vertices]
    for name, fn in KEYS:
        key = obj.shape_key_add(name=name, from_mix=False)
        moved = 0
        for i, v in enumerate(mesh.vertices):
            disp_world = fn(world[i])
            if disp_world.length > 1e-7:
                moved += 1
            key.data[i].co = basis[i] + inv_rot @ disp_world
        key.value = 0.0
        print("STD-DIALS: key %-18s moved %d verts" % (name, moved))

    bpy.ops.export_scene.gltf(filepath=dst, export_format="GLB",
                              export_animations=False, export_apply=False)
    print("STD-DIALS: wrote", dst)


if __name__ == "__main__":
    main()
