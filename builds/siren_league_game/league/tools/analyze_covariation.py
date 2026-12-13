#!/usr/bin/env python3
"""CO-VARIATION EXTRACTION — how the makers' own morphs move the body TOGETHER.

For one shipped GLB: finds the body mesh (target-rich mesh spanning the
figure), bands its rest-pose vertices by FIGURE height (union bbox of all
meshes, so partial meshes can't skew the bands), and for every morph target
measures displacement per body region (bust / waist / belly / hips / thighs /
calves / shoulders / arms). Full-body targets are the makers' co-variation
profiles: in their keys the parts do NOT move one at a time.

Also records an export-damage signature: if most targets share one identical
nonzero-vertex count (and support), the GLB's morph data was damaged in
export (Malevola pattern) and the model must be excluded from pooled stats.

Per region per target the score is the mean of the top-quartile vertex
displacement magnitudes (robust to static verts), plus a signed radial score
for torso regions (+ = grows outward, - = cinches in).
"""
import json, struct, sys
import numpy as np

REGIONS = ["neck", "shoulders", "bust", "ribcage", "back", "waist", "belly",
           "hips", "thighs", "calves", "upper_arms", "forearms", "hands"]
TORSO = ["bust", "waist", "belly", "hips", "ribcage", "neck", "back"]

def load_glb(path):
    with open(path, "rb") as f:
        head = f.read(20)
        magic, ver, total = struct.unpack("<III", head[:12])
        jlen, jtype = struct.unpack("<II", head[12:20])
        g = json.loads(f.read(jlen))
        bin_start = 20 + jlen + 8
    return g, bin_start

def _read_bv(mm, g, bin_start, bv_idx, count, ncomp, dt):
    bv = g["bufferViews"][bv_idx]
    off = bin_start + bv.get("byteOffset", 0)
    itemsize = np.dtype(dt).itemsize * ncomp
    stride = bv.get("byteStride") or itemsize
    nbytes = stride * (count - 1) + itemsize if count else 0
    chunk = mm[off:off + nbytes]
    if len(chunk) < nbytes:
        return None
    raw = np.frombuffer(bytes(chunk), dtype=np.uint8)
    if stride == itemsize:
        return raw.view(dt).reshape(count, ncomp)
    out = np.empty((count, ncomp), dtype=dt)
    for i in range(count):
        out[i] = np.frombuffer(raw[i * stride:i * stride + itemsize].tobytes(), dtype=dt).reshape(ncomp)
    return out

def acc_array(mm, g, bin_start, acc_idx):
    acc = g["accessors"][acc_idx]
    count = acc["count"]
    ncomp = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4}[acc["type"]]
    dt = {5126: np.float32, 5123: np.uint16, 5125: np.uint32, 5121: np.uint8}[acc["componentType"]]
    if "bufferView" in acc:
        out = _read_bv(mm, g, bin_start, acc["bufferView"], count, ncomp, dt)
        if out is None:
            return None
        out = out.astype(np.float32)
    else:
        out = np.zeros((count, ncomp), dtype=np.float32)
    sp = acc.get("sparse")
    if sp:
        idt = {5123: np.uint16, 5125: np.uint32, 5121: np.uint8}[sp["indices"]["componentType"]]
        idx = _read_bv(mm, g, bin_start, sp["indices"]["bufferView"], sp["count"], 1, idt)
        val = _read_bv(mm, g, bin_start, sp["values"]["bufferView"], sp["count"], ncomp, dt)
        if idx is None or val is None:
            return None
        out[np.asarray(idx).reshape(-1).astype(np.int64)] = val.astype(np.float32)
    return out

def mesh_positions(mm, g, bin_start, mesh):
    parts = []
    for prim in mesh["primitives"]:
        p = acc_array(mm, g, bin_start, prim["attributes"]["POSITION"])
        if p is None:
            return None
        parts.append(p)
    return np.concatenate(parts)

def region_masks(pos, fig_ymin, fig_ymax):
    H = fig_ymax - fig_ymin
    yn = (pos[:, 1] - fig_ymin) / H
    xc = np.median(pos[:, 0])
    masks = {}
    def band(lo, hi): return (yn >= lo) & (yn < hi)
    def front(lo, hi):
        m = band(lo, hi)
        if m.sum() < 10: return m
        zm = np.median(pos[m, 2])
        return m & (pos[:, 2] > zm)
    def backhalf(lo, hi):
        m = band(lo, hi)
        if m.sum() < 10: return m
        zm = np.median(pos[m, 2])
        return m & (pos[:, 2] < zm)
    masks["neck"] = band(0.875, 0.92)
    masks["shoulders"] = band(0.815, 0.875)
    masks["bust"] = front(0.695, 0.78)
    rib = band(0.675, 0.735)
    masks["ribcage"] = rib & ~front(0.675, 0.735)
    masks["back"] = backhalf(0.58, 0.86)
    masks["waist"] = band(0.60, 0.675)
    masks["belly"] = front(0.525, 0.61)
    masks["hips"] = band(0.465, 0.555)
    masks["thighs"] = band(0.27, 0.475)
    masks["calves"] = band(0.07, 0.26)
    sb = band(0.815, 0.875)
    half_w = np.percentile(np.abs(pos[sb, 0] - xc), 90) if sb.sum() > 10 else 0.15 * H
    arm_base = (np.abs(pos[:, 0] - xc) > 0.55 * max(half_w, 1e-6)) & (yn >= 0.40) & (yn < 0.885)
    masks["upper_arms"] = arm_base & (yn >= 0.60)
    masks["forearms"] = arm_base & (yn >= 0.44) & (yn < 0.60)
    masks["hands"] = arm_base & (yn < 0.44)
    axis = {}
    for r in TORSO:
        m = masks[r]
        axis[r] = (np.median(pos[m, 0]), np.median(pos[m, 2])) if m.sum() else (xc, np.median(pos[:, 2]))
    return masks, axis, H

def region_score(disp, mask, axis_xz=None, pos=None):
    if mask.sum() < 20:
        return None, None
    mag = np.linalg.norm(disp[mask], axis=1)
    k = max(1, int(0.25 * len(mag)))
    top = np.argpartition(mag, -k)[-k:]
    score = float(mag[top].mean())
    signed = None
    if axis_xz is not None:
        p = pos[mask][top]
        d = disp[mask][top]
        out = np.stack([p[:, 0] - axis_xz[0], np.zeros(len(p)), p[:, 2] - axis_xz[1]], axis=1)
        n = np.linalg.norm(out, axis=1, keepdims=True)
        n[n == 0] = 1.0
        signed = float(((d / 1.0) * (out / n)).sum(axis=1).mean())
    return score, signed

def main():
    path, out_path = sys.argv[1], sys.argv[2]
    forced = sys.argv[3] if len(sys.argv) > 3 else None
    g, bin_start = load_glb(path)
    mm = np.memmap(path, dtype=np.uint8, mode="r")
    # figure bbox from accessor min/max (cheap, no data reads)
    fig_min = np.array([np.inf] * 3); fig_max = np.array([-np.inf] * 3)
    for mesh in g["meshes"]:
        for prim in mesh["primitives"]:
            acc = g["accessors"][prim["attributes"]["POSITION"]]
            if "min" in acc and "max" in acc:
                fig_min = np.minimum(fig_min, acc["min"]); fig_max = np.maximum(fig_max, acc["max"])
    fig_ymin, fig_ymax = float(fig_min[1]), float(fig_max[1])
    fig_H = fig_ymax - fig_ymin
    # body mesh candidates: has targets; span in figure space
    cands = []
    for mesh in g["meshes"]:
        if not mesh["primitives"] or not mesh["primitives"][0].get("targets"):
            continue
        nt = len(mesh["primitives"][0]["targets"])
        mn = np.array([np.inf] * 3); mx = np.array([-np.inf] * 3)
        nv = 0
        for prim in mesh["primitives"]:
            acc = g["accessors"][prim["attributes"]["POSITION"]]
            nv += acc["count"]
            if "min" in acc:
                mn = np.minimum(mn, acc["min"]); mx = np.maximum(mx, acc["max"])
        span = (mx[1] - mn[1]) / fig_H if fig_H else 0
        cands.append((mesh, nt, span, nv))
    if forced:
        mesh, nt, span, nv = next(c for c in cands if c[0].get("name") == forced)
    else:
        good = [c for c in cands if c[2] >= 0.8] or cands
        mesh, nt, span, nv = max(good, key=lambda c: (c[1], c[3]))
    names = (mesh.get("extras") or {}).get("targetNames") or []
    pos = mesh_positions(mm, g, bin_start, mesh)
    masks, axis, H = region_masks(pos, fig_ymin, fig_ymax)
    counts = {r: int(masks[r].sum()) for r in REGIONS}
    prims = mesh["primitives"]
    results, skipped, nz_counts = [], 0, []
    for ti in range(nt):
        disp_parts, bad = [], False
        for prim in prims:
            tacc = prim["targets"][ti].get("POSITION")
            if tacc is None: bad = True; break
            d = acc_array(mm, g, bin_start, tacc)
            if d is None: bad = True; break
            disp_parts.append(d)
        if bad:
            skipped += 1; continue
        disp = np.concatenate(disp_parts)
        nz_counts.append(int((np.abs(disp).sum(axis=1) > 0).sum()))
        vec, svec = {}, {}
        for r in REGIONS:
            s, sg = region_score(disp, masks[r], axis.get(r), pos)
            vec[r] = None if s is None else s / fig_H
            svec[r] = None if sg is None else sg / fig_H
        results.append({"i": ti, "name": names[ti] if ti < len(names) else f"target_{ti}",
                        "mag": vec, "signed": svec, "nz": nz_counts[-1]})
    # damage signature: one identical nz count dominating
    damage = None
    if nz_counts:
        vals, cnts = np.unique(nz_counts, return_counts=True)
        modal_share = float(cnts.max() / len(nz_counts))
        if modal_share >= 0.15 and cnts.max() >= 30:
            damage = (f"SUSPECT_EXPORT_DAMAGE: {cnts.max()} of {len(nz_counts)} targets share the identical "
                      f"nonzero-vertex count {int(vals[cnts.argmax()])} — morph data confined to one "
                      f"fixed vertex subset; whole-body co-variation NOT recoverable from this GLB.")
    json.dump({"model": path.split("/")[-1], "mesh": mesh.get("name"),
               "figure_height_units": float(fig_H), "mesh_span_frac": round(float(span), 3),
               "verts": int(len(pos)), "region_vert_counts": counts,
               "targets_total": nt, "targets_skipped": skipped,
               "damage_flag": damage, "targets": results}, open(out_path, "w"), indent=1)
    print(f"{path.split('/')[-1]} mesh={mesh.get('name')!r}: {len(results)} targets, {skipped} skipped, "
          f"span={span:.2f}, damage={damage is not None}")

if __name__ == "__main__":
    main()
