#!/usr/bin/env python3
"""Build the unified XXXSL character packages + morph inventory.

ONE package per exported girl: identity, core stats + derived sport stats,
moveset refs, morph dials (from her OWN GLB shape keys - source-first),
outfit slots. Roster menu, creation screen and fights all read these.

Sources (all read-only):
  models/*.glb                    - blend shape (morph target) names, live parse
  models/manifests/<slug>.json    - export manifest (source vs carried keys)
  league/data/roster.json         - league identity / positions
  league/data/stats.json          - Match 1 core stat lines (STATS_SYSTEM.md)
  modules/fighter3d/data/characters/<slug>.tres - fight-layer record
Outputs:
  league/data/morph_inventory.json    - every target name, per girl per mesh
  league/data/morph_map.json          - region -> curated dial list per girl
  league/data/character_packages.json - the unified packages
"""
import json, struct, glob, os, re, sys

ROOT = os.path.join(os.path.dirname(__file__), "..", "..")
MODELS = os.path.join(ROOT, "models")
DATA = os.path.join(ROOT, "league", "data")

# ---------------------------------------------------------------- GLB parse
def glb_json(path):
    with open(path, "rb") as f:
        head = f.read(20)
        clen = struct.unpack("<I", head[12:16])[0]
        return json.loads(f.read(clen))

def glb_targets(path):
    """mesh name -> list of morph target names (in blend-shape order)."""
    j = glb_json(path)
    out = {}
    for m in j.get("meshes", []):
        names = (m.get("extras") or {}).get("targetNames") or []
        if names:
            out[m.get("name", "?")] = list(names)
    return out

# ------------------------------------------------------- dial classification
def is_corrective(name):
    # DAZ joint-corrective morphs are bone-driven, not user dials.
    return "JCM" in name

def region_of(name):
    n = name.lower()
    if "anus" in n or "vagina" in n or "nipple" in n or "labia" in n:
        return "anatomy"
    if "breast" in n or "boob" in n:
        return "chest_breasts"
    if "butt" in n or "glute" in n:
        return "butt_glutes"
    if "thigh" in n:
        return "thighs"
    if "belly" in n or "abdomen" in n or "pregn" in n or "inflate" in n:
        return "torso_lower"
    if "waist" in n:
        return "waist"
    if "hip" in n:
        return "hips"
    if "calf" in n or ("shin" in n and "jcm" not in n):
        return "calves"
    if "shoulder" in n:
        return "shoulders"
    if "neck" in n:
        return "neck"
    if "forearm" in n or "lowerarm" in n or "lower_arm" in n:
        return "arms_lower"
    if "upperarm" in n or "upper_arm" in n or "bicep" in n:
        return "arms_upper"
    if "brow" in n:
        return "brow"
    if "eye" in n or "iris" in n or "pupil" in n or "cornea" in n or "lash" in n:
        return "eyes"
    if "nose" in n or "nostril" in n:
        return "nose"
    if "cheek" in n:
        return "cheeks"
    if re.search(r"\blip", n) or "mouth" in n:
        return "lips_mouth"
    if "jaw" in n or "chin" in n:
        return "jaw_chin"
    if re.search(r"\bear", n) or "ears" in n:
        return "ears"
    if "chest" in n or "pectoral" in n:
        return "torso_upper"
    if "torso" in n:
        return "torso_mid"
    if n.startswith("fbm") or "bodysize" in n or "emaciated" in n or "voluptuous" in n \
       or "thin_shape" in n or "bodybuilder" in n or "fitness" in n or "heavy" in n:
        return "full_body"
    if re.search(r"\bhead\b", n) or n.startswith("phmhead"):
        return "face_full"
    return "other"

REGIONS = ["neck", "shoulders", "chest_breasts", "arms_upper", "arms_lower",
           "torso_upper", "torso_mid", "torso_lower", "waist", "hips",
           "butt_glutes", "thighs", "calves",
           "brow", "eyes", "nose", "cheeks", "lips_mouth", "jaw_chin",
           "ears", "face_full", "full_body", "anatomy", "other"]

# ------------------------------------------------------------------- inputs
roster = json.load(open(os.path.join(DATA, "roster.json")))
stats = json.load(open(os.path.join(DATA, "stats.json")))["girls"]
roster_by_girl = {r["girl"]: r for r in roster}

SLUG_TO_STAT_NAME = {
    "baker": "Day of the Dead Baker", "bayonetta": "Bayonetta",
    "cammy": "Cammy", "esau": "Female Dark Esau (Shesau)",
    "hsien_ko": "Hsien-Ko", "karlach": "Karlach",
    "laura_matsuda": "Laura Matsuda", "lilith": "Lilith (Diablo 4 v2.0)",
    "malevola": "Malevola", "marisa": "Marisa",
    "master_raven": "Master Raven", "menat": "Menat",
    "mileena": "Mileena", "thrud": "Thrud", "tifa": "Tifa Lockhart",
    "selene": "Selene (Underworld)",
    # Signed girls whose in-game GLBs landed after the first 16 packages
    # (2026-12-08 package extension pass).
    "mei": "Mei", "katarin": "Katarin", "frieren": "Frieren",
    "midna": "Midna", "mandy": "Mandy", "vicki": "Vicki",
    "valentina": "Valentina", "shadowheart": "Shadowheart",
    "lucia_hobossy": "Lucia (hobossy)", "lucia_sk1p": "Lucia (Sk1p)",
    "dani_vega": "Dani Vega",
}

def tres_info(slug):
    p = os.path.join(ROOT, "modules", "fighter3d", "data", "characters", slug + ".tres")
    info = {"moves": [], "grapple_graph": "res://league/grapple_graph.json"}
    if not os.path.exists(p):
        return info
    text = open(p).read()
    for key in ("display_name", "archetype", "description"):
        m = re.search(r'^%s = "(.*)"' % key, text, re.M)
        if m:
            info[key] = m.group(1)
    for key in ("max_health", "walk_speed", "dash_speed", "weight", "throw_damage"):
        m = re.search(r"^%s = ([\d.]+)" % key, text, re.M)
        if m:
            info[key] = float(m.group(1))
    info["moves"] = sorted(set(re.findall(r"data/moves/[^/]+/([a-z_]+)\.tres", text)))
    m = re.search(r"^placeholder_color = Color\(([\d., ]+)\)", text, re.M)
    if m:
        info["placeholder_color"] = [float(x) for x in m.group(1).split(",")]
    # team is the first phrase of the description when it names one
    desc = info.get("description", "")
    for team in ("Atlanta Alphas", "The HellHounds", "Fighting-Game Squad"):
        if team in desc:
            info["team"] = team
            break
    return info

def derived(core, height_m):
    """STATS_SYSTEM.md Part 5 translation layer, in numbers.
    Only lines whose inputs exist in the girl's stat line are derived."""
    g = lambda k: core.get(k)
    out = {}
    if None not in (g("Mass"),):
        out["fighting"] = {"health_pool": round(850 + g("Mass") * 2.5)}
    if None not in (g("Power"), g("Agility")):
        out.setdefault("fighting", {})["Pitch / Strike"] = round((g("Power") + g("Agility")) / 2)
    if g("Grapple") is not None:
        out.setdefault("fighting", {})["Catch / Grapple"] = g("Grapple")
    if None not in (g("Speed"), g("Agility")):
        out.setdefault("football", {})["Separation / Route"] = round((g("Speed") + g("Agility")) / 2)
        out.setdefault("soccer", {})["Pace"] = round((g("Speed") + g("Agility")) / 2)
    if None not in (g("Mass"), g("Power")):
        out.setdefault("football", {})["Wall / Block"] = round((g("Mass") + g("Power")) / 2)
        out.setdefault("football", {})["Bulldoze / Break-tackle"] = round(
            (g("Mass") + g("Power") + (g("BreakTackle") or 0)) / (3 if g("BreakTackle") else 2))
        out.setdefault("soccer", {})["Physical"] = round((g("Mass") + g("Power")) / 2)
    if g("Agility") is not None and height_m:
        out.setdefault("basketball", {})["Clamps / Defense"] = g("Agility")
        out.setdefault("basketball", {})["Boards / Rebound"] = g("Mass") if g("Mass") else None
    return {k: {kk: vv for kk, vv in v.items() if vv is not None} for k, v in out.items()}

# --------------------------------------------------------------------- build
# Add-only merge (per character_packages.json's own rule: shipped girls are
# never edited): packages/inventory/maps for girls whose GLB is not in
# models/ right now are preserved from the existing outputs; girls with a
# GLB + manifest in models/ are (re)generated and replace their own entry.
def _load_existing(name, default):
    p = os.path.join(DATA, name)
    if os.path.exists(p):
        try:
            return json.load(open(p))
        except Exception:
            pass
    return default

_old_pk = _load_existing("character_packages.json", {"girls": []})
_old_inv = _load_existing("morph_inventory.json", {})
_old_map = _load_existing("morph_map.json", {})
_old_packages = {p["slug"]: p for p in _old_pk.get("girls", [])
                 if isinstance(p, dict) and "slug" in p}

inventory, morph_map, packages = {}, {}, []
for glb in sorted(glob.glob(os.path.join(MODELS, "*.glb"))):
    slug = os.path.basename(glb)[:-4]
    man_path = os.path.join(MODELS, "manifests", slug + ".json")
    if not os.path.exists(man_path):
        print("SKIP %-14s no manifest (not a packaged girl / probe GLB)" % slug)
        continue
    man = json.load(open(man_path))
    targets = glb_targets(glb)
    girl_inv = {"meshes": {}, "total_targets": 0, "dials": 0, "correctives": 0}
    region_dials = {}   # region -> {dial name: [meshes]}
    for mesh, names in targets.items():
        girl_inv["meshes"][mesh] = names
        for nm in names:
            girl_inv["total_targets"] += 1
            if is_corrective(nm):
                girl_inv["correctives"] += 1
                continue
            girl_inv["dials"] += 1
            region_dials.setdefault(region_of(nm), {}).setdefault(nm, []).append(mesh)
    inventory[slug] = girl_inv
    # curated map: per region keep up to 10 dials, main-body mesh first
    cmap = {}
    for region, dials in sorted(region_dials.items()):
        ranked = sorted(dials.items(), key=lambda kv: -max(
            len(targets[m]) for m in kv[1]))
        cmap[region] = [{"name": nm, "meshes": ms, "source": "own",
                         "range": [0.0, 1.0]} for nm, ms in ranked[:10]]
    morph_map[slug] = cmap

    stat_name = SLUG_TO_STAT_NAME.get(slug, slug)
    core = stats.get(stat_name, {})
    ti = tres_info(slug)
    row = roster_by_girl.get(stat_name, {})
    src_keys = 0
    def _walk(o):
        global src_keys
        if isinstance(o, dict):
            if "shape_keys_source" in o:
                src_keys += o.get("shape_keys_source") or 0
            for v in o.values():
                _walk(v)
        elif isinstance(o, list):
            for v in o:
                _walk(v)
    _walk(man)
    packages.append({
        "slug": slug,
        "bjj": {
            # BJJ_GI_SYSTEM.md: rank lives in the character package, tracked
            # for gi play; belts are fought for, every girl starts white.
            "belt": "White", "stripes": 0, "gi_wins": 0, "gi_losses": 0,
            "note": "Gi rank for gi play only (BJJ_GI_SYSTEM.md). "
                    "Belts are fought for; every girl starts white belt.",
        },
        "display_name": ti.get("display_name", stat_name),
        "identity": {
            "league_name": stat_name,
            "team": ti.get("team") or row.get("team", ""),
            "archetype": ti.get("archetype", ""),
            "description": ti.get("description", ""),
            "basketball_position": row.get("basketball_position", ""),
            "football_position": row.get("football_position", ""),
            "notes": row.get("notes", ""),
        },
        "display": {
            "placeholder_color": ti.get("placeholder_color", [0.3, 0.3, 0.35, 1.0]),
            "portrait": "res://models/%s_portrait.png" % slug,
        },
        "model": {
            "glb": "res://models/%s.glb" % slug,
            "portrait": "res://models/%s_portrait.png" % slug,
            "height_m": man.get("height_m"),
            "bones": man.get("glb_bones"),
            "manifest": "res://models/manifests/%s.json" % slug,
        },
        "stats": {
            "core": core,
            "core_source": "league/data/stats.json (Match 1 lines, STATS_SYSTEM.md)"
                           if core else "none on file",
            "derived": derived(core, man.get("height_m")),
            "fight_layer": {k: ti[k] for k in
                            ("max_health", "walk_speed", "dash_speed",
                             "weight", "throw_damage") if k in ti},
        },
        "moveset": {
            "format": "fighter3d CharacterData + league grapple_graph "
                      "(situational slots per STATS_SYSTEM.md Part 5/6)",
            "fighter3d_character": slug,
            "character_file": "res://modules/fighter3d/data/characters/%s.tres" % slug,
            "moves": ti["moves"],
            "grapple_graph": ti["grapple_graph"],
        },
        "morphs": {
            "source": "own GLB shape keys (source-first, MORPH_STANDARD.md)",
            "targets_in_glb": girl_inv["total_targets"],
            "user_dials": girl_inv["dials"],
            "pose_correctives_engine_driven": girl_inv["correctives"],
            "shape_keys_in_source": src_keys,
            "regions_with_dials": sorted(cmap.keys()),
            "map": "res://league/data/morph_map.json#%s" % slug,
        },
        "outfits": [
            {"id": "default", "label": "As-exported outfit",
             "source": "glb", "meshes": len(man.get("meshes", []))},
            {"id": "sports_kit", "label": "Team sports kit",
             "source": "planned layer (UNIFORMS_FULL.md)", "meshes": 0},
            {"id": "bikini", "label": "Bikini layer",
             "source": "planned layer (BIKINI_NUDE_LAYERS.md)", "meshes": 0},
            {"id": "nude", "label": "Nude layer",
             "source": "planned layer (BIKINI_NUDE_LAYERS.md)", "meshes": 0},
        ],
    })

# Merge: preserved entries keep their original order; regenerated entries
# replace in place; brand-new girls append in build order.
# Degraded-source guard: the fighter3d .tres layer is currently missing
# from this machine (SYSTEMS_MODES_GAPFILL_REPORT §3), so a regenerated
# package cannot reproduce the tres-sourced identity/stats/moveset/display
# fields, and the attire lane's "wardrobe" enrichment is not this
# generator's output at all. For a girl who already has a package, keep
# her shipped record and refresh ONLY the GLB-derived sections (morphs +
# model) from the current GLB; full regeneration resumes when the .tres
# layer is recovered.
_new_by_slug = {p["slug"]: p for p in packages}
merged = []
for slug, old in _old_packages.items():
    if slug in _new_by_slug:
        new = _new_by_slug.pop(slug)
        refreshed = dict(old)
        refreshed["morphs"] = new["morphs"]
        refreshed["model"] = new["model"]
        merged.append(refreshed)
    else:
        merged.append(old)
        if slug in _old_inv:
            inventory[slug] = _old_inv[slug]
        if slug in _old_map:
            morph_map[slug] = _old_map[slug]
for p in packages:
    if p["slug"] in _new_by_slug:
        merged.append(p)
packages = merged

json.dump(inventory, open(os.path.join(DATA, "morph_inventory.json"), "w"), indent=1)
json.dump(morph_map, open(os.path.join(DATA, "morph_map.json"), "w"), indent=1)
json.dump({"_about": "Unified XXXSL character packages: ONE record per girl "
                     "drives roster menu, creation screen and fights. "
                     "Generated by league/creation/build_packages.py from the "
                     "girls' own GLBs, manifests, roster.json, stats.json and "
                     "fighter3d character files. Add-only: shipped girls are "
                     "never edited; creation saves land in custom_*.json.",
           "girls": packages},
          open(os.path.join(DATA, "character_packages.json"), "w"), indent=1)
for p in packages:
    m = p["morphs"]
    print("%-14s targets=%-5d dials=%-5d correctives=%-5d regions=%d" %
          (p["slug"], m["targets_in_glb"], m["user_dials"],
           m["pose_correctives_engine_driven"], len(m["regions_with_dials"])))
print("wrote morph_inventory.json, morph_map.json, character_packages.json")
