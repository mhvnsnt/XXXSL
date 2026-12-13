#!/usr/bin/env python3
"""BUILD CO-VARIATION REFERENCE — stage 2 of the whole-body variance study.

Consumes per-model co-variation JSONs from analyze_covariation.py and:
  1. classifies every maker morph target (full-body / partial / single-part)
  2. computes the pooled region correlation matrix + first principal axis
     (the makers' dominant whole-body co-variation direction)
  3. clusters the full-body targets into co-variation PROFILES
  4. audits body_variance.json's 91 vectors against the profiles
  5. writes league/data/anatomy_reference.json and (only with --apply) an
     additive "covariation" block per girl in body_variance.json

Dial<->region map (canonical roles in morph_roles.json):
  bust<->breast_size, waist<->waist_width, belly<->belly_size,
  hips<->hip_width+butt_size, thighs<->thigh_size, calves<->calf_size,
  shoulders<->shoulder_width, arms<->arm_size, global<->body_mass
"""
import json, sys, glob
import numpy as np

REGIONS = ["bust", "waist", "belly", "hips", "thighs", "calves", "shoulders", "arms"]
TORSO = ["bust", "waist", "belly", "hips"]
FLOOR = 0.004      # max regional score (fraction of height) for a target to count
ACTIVE = 0.30      # region counts as moving at >=30% of the target's strongest region

def classify(vec):
    vals = np.array([vec.get(r) or 0.0 for r in REGIONS])
    mx = vals.max()
    if mx < FLOOR:
        return "negligible", vals, 0
    act = vals >= ACTIVE * mx
    n_act = int(act.sum())
    torso_act = int(act[[REGIONS.index(r) for r in TORSO]].sum())
    if n_act >= 4 and torso_act >= 2:
        return "full_body", vals / mx, n_act
    if n_act == 1:
        return "single_part", vals / mx, n_act
    return "partial", vals / mx, n_act

def kmeans(X, k, seed=7, iters=60):
    rng = np.random.default_rng(seed)
    C = X[rng.choice(len(X), k, replace=False)]
    for _ in range(iters):
        d = ((X[:, None, :] - C[None, :, :]) ** 2).sum(axis=2)
        lab = d.argmin(axis=1)
        newC = np.array([X[lab == j].mean(axis=0) if (lab == j).any() else C[j] for j in range(k)])
        if np.allclose(newC, C):
            break
        C = newC
    return lab, C

def main():
    covar_dir, bv_path, out_path = sys.argv[1], sys.argv[2], sys.argv[3]
    apply = "--apply" in sys.argv
    models, all_rows, full_rows, damaged = {}, [], [], {}
    for f in sorted(glob.glob(covar_dir + "/*.json")):
        d = json.load(open(f))
        counts = {"full_body": 0, "partial": 0, "single_part": 0, "negligible": 0}
        fb = []
        for t in d["targets"]:
            cls, nvec, nact = classify(t["mag"])
            counts[cls] += 1
            if cls == "negligible":
                continue
            raw = np.array([t["mag"].get(r) or 0.0 for r in REGIONS])
            row = {"model": d["model"], "name": t["name"], "cls": cls,
                   "vec": raw, "nvec": nvec, "signed": t["signed"]}
            if not d.get("damage_flag"):
                all_rows.append(row)
                if cls == "full_body":
                    full_rows.append(row); fb.append(row)
        models[d["model"]] = {"mesh": d["mesh"], "targets_total": d["targets_total"],
                              "targets_skipped": d["targets_skipped"], "counts": counts,
                              "damage_flag": d.get("damage_flag"),
                              "full_body_names": [r["name"] for r in fb]}
        if d.get("damage_flag"):
            damaged[d["model"]] = d["damage_flag"]
    M = np.stack([r["vec"] for r in all_rows])
    L = np.log1p(M * 1000.0)
    corr = np.corrcoef(L.T)
    F = np.stack([r["nvec"] for r in full_rows])
    Fc = F - F.mean(axis=0)
    U, S, Vt = np.linalg.svd(Fc, full_matrices=False)
    pc1 = Vt[0]
    if pc1.sum() < 0: pc1 = -pc1
    pc1_var = float(S[0] ** 2 / (S ** 2).sum())
    lab, C = kmeans(F, 4)
    profiles = []
    for j in range(4):
        members = [full_rows[i] for i in range(len(full_rows)) if lab[i] == j]
        if not members: continue
        cen = C[j]
        sgn = {}
        for r in TORSO:
            vals = [m["signed"].get(r) for m in members if m["signed"].get(r) is not None]
            sgn[r] = float(np.mean(vals)) if vals else None
        profiles.append({"cluster": j, "n_targets": len(members),
                         "centroid": {REGIONS[i]: round(float(cen[i]), 3) for i in range(len(REGIONS))},
                         "signed_torso_mean": {k: (None if v is None else round(v, 4)) for k, v in sgn.items()},
                         "member_names_sample": [m["name"] for m in members[:16]],
                         "models": sorted(set(m["model"] for m in members))})
    # ---- audit body_variance.json ----
    bv = json.load(open(bv_path))
    girls = bv["girls"]
    DIALS = ["breast_size", "waist_width", "belly_size", "hip_width", "butt_size",
             "thigh_size", "calf_size", "shoulder_width", "arm_size", "body_mass"]
    X = np.array([[g["dials"][d] for d in DIALS] for g in girls], dtype=float)
    mu, sd = X.mean(axis=0), X.std(axis=0)
    Z = (X - mu) / sd
    zi = {d: i for i, d in enumerate(DIALS)}
    GROUPS = {"bust": ["breast_size"], "waist": ["waist_width"], "belly": ["belly_size"],
              "hips": ["hip_width", "butt_size"], "thighs": ["thigh_size"],
              "frame": ["body_mass", "shoulder_width", "arm_size", "calf_size"]}
    def group_z(gi, grp): return float(np.mean([Z[gi, zi[d]] for d in GROUPS[grp]]))
    reg2dial = {"bust": ["breast_size"], "waist": ["waist_width"], "belly": ["belly_size"],
                "hips": ["hip_width", "butt_size"], "thighs": ["thigh_size"],
                "calves": ["calf_size"], "shoulders": ["shoulder_width"], "arms": ["arm_size"]}
    pc1_dial = np.zeros(len(DIALS))
    for ri, r in enumerate(REGIONS):
        for d in reg2dial[r]:
            pc1_dial[zi[d]] = pc1[ri]
    pc1_dial = pc1_dial / (np.linalg.norm(pc1_dial) or 1.0)
    prof_dial = []
    for p in profiles:
        v = np.zeros(len(DIALS))
        for ri, r in enumerate(REGIONS):
            for d in reg2dial[r]:
                v[zi[d]] = p["centroid"][r]
        prof_dial.append(v / (np.linalg.norm(v) or 1.0))
    audit, flag_counts = {}, {"ONE_PART_ONLY": 0, "FROZEN_NEIGHBORS": 0,
                              "ANTI_COVARY": 0, "MASS_DISCONNECT": 0}
    chain = ["bust", "waist", "belly", "hips"]
    for gi, g in enumerate(girls):
        flags = []
        gzs = {grp: group_z(gi, grp) for grp in GROUPS}
        strong = [grp for grp in GROUPS if abs(gzs[grp]) >= 1.0]
        quiet = [grp for grp in GROUPS if abs(gzs[grp]) <= 0.4]
        if len(strong) == 1 and len(quiet) == len(GROUPS) - 1:
            flags.append("ONE_PART_ONLY")
        for ci, grp in enumerate(chain):
            if abs(gzs[grp]) >= 1.2:
                neigh = ([chain[ci - 1]] if ci > 0 else []) + ([chain[ci + 1]] if ci < len(chain) - 1 else [])
                if all(abs(gzs[n]) <= 0.3 for n in neigh):
                    flags.append("FROZEN_NEIGHBORS"); break
        if abs(Z[gi, zi["body_mass"]]) >= 1.0 and all(abs(Z[gi, zi[d]]) <= 0.3 for d in ["waist_width", "belly_size", "hip_width"]):
            flags.append("MASS_DISCONNECT")
        zvec = Z[gi]
        norm = float(np.linalg.norm(zvec))
        coh = float(zvec @ pc1_dial / norm) if norm > 0 else 0.0
        if norm >= 2.5 and coh < 0.1:
            flags.append("ANTI_COVARY")
        for f in flags: flag_counts[f] += 1
        best, best_cos = None, -2.0
        if norm > 0:
            for j, pv in enumerate(prof_dial):
                c = float(zvec @ pv / norm)
                if c > best_cos: best_cos, best = c, j
        audit[g["name"]] = {"flags": flags, "coherence_pc1": round(coh, 3),
                            "deviation_norm": round(norm, 2),
                            "nearest_profile_cluster": best,
                            "nearest_profile_cosine": round(best_cos, 3) if best is not None else None,
                            "group_z": {k: round(v, 2) for k, v in gzs.items()}}
    flagged = {n: a for n, a in audit.items() if a["flags"]}
    out = {"_about": "ANATOMY REFERENCE (co-variation study) — makers' whole-body co-variation, "
                     "extracted from the shipped models' own morph targets "
                     "(league/tools/analyze_covariation.py), plus the audit of "
                     "body_variance.json's 91 vectors against it. See ANATOMY_REFERENCE.md.",
           "study": "whole_body_covariation",
           "regions": REGIONS,
           "models": models,
           "damaged_models_excluded_from_pool": damaged,
           "classification_totals": {
               c: sum(m["counts"][c] for m in models.values())
               for c in ["full_body", "partial", "single_part", "negligible"]},
           "region_correlation": {REGIONS[i]: {REGIONS[j]: round(float(corr[i, j]), 3)
                                               for j in range(len(REGIONS))} for i in range(len(REGIONS))},
           "pc1_makers_axis": {REGIONS[i]: round(float(pc1[i]), 3) for i in range(len(REGIONS))},
           "pc1_variance_share": round(pc1_var, 3),
           "profiles": profiles,
           "audit_summary": {"girls": len(girls), "flagged_girls": len(flagged),
                             "clean_girls": len(girls) - len(flagged), "flag_counts": flag_counts},
           "audit": audit}
    json.dump(out, open(out_path, "w"), indent=1)
    if apply:
        for g in girls:
            a = audit[g["name"]]
            g["covariation"] = {"nearest_profile_cluster": a["nearest_profile_cluster"],
                                "coherence_pc1": a["coherence_pc1"],
                                "audit_flags": a["flags"]}
        json.dump(bv, open(bv_path, "w"), indent=1)
    print(json.dumps({"classification_totals": out["classification_totals"],
                      "audit_summary": out["audit_summary"],
                      "pc1": out["pc1_makers_axis"], "pc1_var": out["pc1_variance_share"]}, indent=1))

if __name__ == "__main__":
    main()
