"""Run the permanent fitter for every girl x garment; build creator registry.
Add a girl = add a row. Add a garment = add a spec in fit_pipeline.py.
"""
import json, os, subprocess, sys
ROOT = os.path.expanduser("~/workspace/xxxsl-fit-pipeline")
BLENDER = os.path.expanduser("~/workspace/tools/blender-5.3.1-linux-x64/blender")
GIRLS = [
    dict(girl="eirie", model_glb=f"{ROOT}/models/eirie_live_baked.glb",
         morph_overrides={"tpl_body_eirie": 1.0, "tpl_face_nanami": 1.0},
         color=[0.85, 0.85, 0.88], stripe_color=[0.75, 0.08, 0.18]),
    dict(girl="dani", model_glb=f"{ROOT}/models/dani_anim.glb",
         morph_overrides={}, color=[0.10, 0.10, 0.12],
         stripe_color=[0.85, 0.65, 0.10]),
    dict(girl="lilith", model_glb=f"{ROOT}/models/lilith_anim.glb",
         morph_overrides={"DAZ": 1.0, "Top_Squish_THICC": 1.0},
         color=[0.16, 0.05, 0.22], stripe_color=[0.65, 0.10, 0.30]),
]
JOBS = [(g, "knee_high_socks") for g in GIRLS] + [(GIRLS[0], "thigh_high_stockings")]
reports = []
for g, garment in JOBS:
    cfg = dict(g, garment=garment,
               out_glb=f"{ROOT}/models/{g['girl']}_{garment}_fitted.glb")
    cfg_path = f"{ROOT}/models/{g['girl']}_{garment}.cfg.json"
    json.dump(cfg, open(cfg_path, "w"), indent=1)
    print("FIT", g["girl"], garment, flush=True)
    r = subprocess.run([BLENDER, "-b", "--python", f"{ROOT}/fit_pipeline.py",
                        "--", cfg_path], capture_output=True, text=True,
                       timeout=600)
    ok = [l for l in r.stdout.splitlines() if l.startswith("FIT_OK")]
    if not ok:
        print(r.stdout[-3000:], r.stderr[-2000:]); sys.exit(1)
    reports.append(json.loads(ok[0][7:]))
registry = {
    "system": "permanent fit pipeline: own-body shell, same skeleton/weights, "
              "authored clearance, measured landmarks, BVH clearance verify",
    "creator_slots": {
        "socks": {"label": "Socks / Stockings", "items": [
            {"id": f"{r['girl']}_{r['garment']}", "girl": r["girl"],
             "garment": r["garment"], "fit": r["fit_label"],
             "glb": f"models/{r['girl']}_{r['garment']}_fitted.glb",
             "clearance_median_m": r["clearance_verified"]["median_m"],
             "verts_inside_body": r["clearance_verified"]["verts_inside_body"]}
            for r in reports]},
    },
    "rule": "piece tile -> FIT menu, DEFAULT BASE FIT first per body, wear "
            "variants labeled, default always gettable back to; no piece "
            "equips unfitted, no primitives ever",
    "reports": reports,
}
json.dump(registry, open(f"{ROOT}/creator_fit_registry.json", "w"), indent=1)
print("REGISTRY", len(reports), "fits")
for r in reports:
    print(r["girl"], r["garment"], "top_z", r["measured"]["garment_top_z"],
          "calf", r["measured"]["calf_width_m"],
          "clear_med", r["clearance_verified"]["median_m"],
          "inside", r["clearance_verified"]["verts_inside_body"])
