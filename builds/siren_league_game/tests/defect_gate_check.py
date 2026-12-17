#!/usr/bin/env python3
"""DEFECT GATE static check (2026-12-14) — run before ANY capture.

Catches the classes that reached the boss: grey/untextured shipped
GLBs, artifact planes, duplicate body/hair variants rendering stacked,
hair alpha-BLEND sorting, and gate manifests that do not describe the
shipped file. Low-memory: mmap JSON chunk only, one girl at a time.

Usage: python3 tests/defect_gate_check.py [girl ...]   (default: all 7 in-game;
Baker REMOVED-LOW-QUALITY by boss order 2026-12-14, out of the gate set)
Exit 0 = clean, 3 = defects found (printed per girl). No gate loosening:
a FAIL here blocks capture until fixed or root-caused in DEFECT_GATE.md.
"""
import json, mmap, os, re, struct, sys

HERE = os.path.dirname(os.path.abspath(__file__))
MODELS = os.path.join(HERE, "..", "models")
# Baker removed by boss order 2026-12-14 (low poly) — gate covers the
# Shadowheart gate-PASS export landed 2026-12-14 run #17; solo proof owed.
GIRLS = ["esau", "hsien_ko", "laura_matsuda",
         "lilith", "selene", "mileena", "marisa", "shadowheart"]
ARTIFACTS = {"plane"}
DUP_BODIES = [("lilith_body_fem", "lilith_body_futa"),
              ("0.body.female", "0.body.futa"),
              ("body.dmx", "bodyhdtail.dmx")]


def norm(s):
    return "".join(c for c in s.lower() if c.isalnum())


def hide_coverage():
    """Parse the REAL render-path hide lists by exact normalized name:
    fight+locker (league/locker/locker_fight_apply.gd, also used by
    locker.gd) and solo capture (tests/solo_girl_capture.gd). A
    duplicate/artifact counts as handled ONLY if BOTH paths hide it;
    anything not named in both lists still FAILs. This checks the
    render path, it does not loosen the gate."""
    fight = open(os.path.join(HERE, "..", "league", "locker",
                              "locker_fight_apply.gd")).read()
    solo = open(os.path.join(HERE, "solo_girl_capture.gd")).read()

    def block(text, start_marker):
        i = text.index(start_marker)
        depth = 0
        for j in range(i, len(text)):
            if text[j] in "{[":
                depth += 1
            elif text[j] in "}]":
                depth -= 1
                if depth == 0:
                    return text[i:j + 1]
        return text[i:]

    def keys(text):
        return set(re.findall(r'"([a-z0-9]+)"\s*:', text))

    def slug_map(text, marker):
        seg = block(text, marker)
        out = {}
        for slug, inner in re.findall(r'"([a-z_0-9]+)"\s*:\s*[\{\[]([^\}\]]*)', seg):
            out[slug] = set(re.findall(r'"([a-z0-9]+)"', inner))
        return out

    fight_all = keys(block(fight, "const ALWAYS_HIDE :="))
    fight_slug = slug_map(fight, "const ALWAYS_HIDE_BY_SLUG :=")
    solo_seg = solo[solo.index("const ALWAYS_HIDE :="):]
    solo_all = set(re.findall(r'"([a-z0-9]+)"',
                              solo_seg[:solo_seg.index("]")]))
    solo_slug = slug_map(solo, "const HIDE_BY_SLUG :=")
    return (fight_all, fight_slug), (solo_all, solo_slug)


HIDE_PATHS = hide_coverage()


def is_hidden(girl, node_name):
    n = norm(node_name)
    return all(n in all_ or n in by_slug.get(girl, set())
               for all_, by_slug in HIDE_PATHS)


def load_json(path):
    f = open(path, "rb")
    mm = mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ)
    clen, _ = struct.unpack("<II", mm[12:20])
    j = json.loads(mm[20:20 + clen])
    mm.close(); f.close()
    return j


OUTFIT_RE = re.compile(
    r"bra|dress|top|outfit|cloth|bikini|suit|skirt|pants|"
    r"jacket|shirt|shorts|legging|underwear|panties|stocking", re.I)
EYE_RE = re.compile(r"eye|iris|sclera|pupil|cornea", re.I)


def outfit_stem(name):
    """FIX 91/92: Bra/BraExtra rendering together on the
    default is one garment stacked loose (Dimitrescu solo
    #55). Preserved wardrobe alternates (default-off,
    visibility false) are selectable pieces, not a stack.
    Strip only duplicate markers, never part numbers."""
    n = norm(name)
    for suf in ("extra", "copy", "duplicate", "dup"):
        if n.endswith(suf) and len(n) > len(suf):
            n = n[:-len(suf)]
    return n


def clothing_eye_defects(girl, j, mesh_nodes):
    """FIX 91/92 permanent checks (boss 2026-12-16, corrected:
    everything the maker ships is kept as selectable fitted
    wardrobe; only the fitted default renders by default,
    alternates never stack loose on it and are never
    deleted). Duplicate-stem outfit FAILs only when both
    render on the default; wardrobe alternates stamped
    default_on=false + KHR_node_visibility visible=false
    are preserved pieces. Plus eye COLOR_0 / sclera-only."""
    defects = []
    nodes = j.get("nodes", [])
    meshes = j.get("meshes", [])
    mats = j.get("materials", [])
    def default_renders(n):
        # FIX 92: wardrobe alternate preserved in package,
        # excluded from default render by visibility/extras.
        visible = ((n.get("extensions") or {}).get(
            "KHR_node_visibility") or {}).get("visible")
        entry = (n.get("extras") or {}).get(
            "xxxsl_wardrobe") or {}
        if visible is False:
            return False
        if entry.get("role") == "alternate" and \
                entry.get("default_on") is False:
            return False
        return True

    rendering = []  # (node_name, mesh_dict)
    for n in nodes:
        if "mesh" in n and default_renders(n) and \
                not is_hidden(girl, n.get("name") or ""):
            rendering.append((n.get("name") or "",
                              meshes[n["mesh"]]))
    # Wardrobe preservation: manifest alternates must exist
    # as GLB nodes, selectable, default-off. Missing =
    # deletion loss; visible = stacks on fitted default.
    src_p = os.path.join(MODELS, "manifests",
                         girl + ".source.json")
    if os.path.exists(src_p):
        try:
            wardrobe = json.load(open(src_p)).get(
                "wardrobe") or {}
        except Exception:
            wardrobe = {}
        by_name = {n.get("name"): n for n in nodes}
        for name, entry in sorted(wardrobe.items()):
            node = by_name.get(name)
            if node is None:
                defects.append(
                    f"wardrobe '{name}' in manifest but no "
                    f"GLB node -- alternate lost (FIX 92)")
                continue
            if entry.get("role") == "alternate" and \
                    default_renders(node):
                defects.append(
                    f"wardrobe alternate '{name}' renders on "
                    f"default -- must be default-off/selectable "
                    f"(FIX 92)")
    stems = {}
    for name, _m in rendering:
        if OUTFIT_RE.search(name):
            stems.setdefault(outfit_stem(name), []).append(name)
    for stem, names in sorted(stems.items()):
        if len(names) > 1:
            defects.append(
                f"duplicate outfit '{stem}' renders stacked {names} "
                f"-- clothing cannot fit seated doubled "
                f"(FIX 91/92, Dimitrescu solo #55)")
    sclera, iris_pupil = [], []
    for name, mesh in rendering:
        for prim in mesh.get("primitives", []):
            mat = mats[prim["material"]] if "material" in prim \
                and prim["material"] < len(mats) else {}
            label = f"{name}/{mat.get('name') or '<unnamed>'}"
            eye_class = EYE_RE.search(name) or EYE_RE.search(
                mat.get("name") or "")
            if eye_class and "COLOR_0" in prim.get("attributes", {}):
                defects.append(
                    f"eye primitive '{label}' carries COLOR_0 "
                    f"-- vertex color multiplies albedo and blacks "
                    f"iris/pupil (FIX 91, Millie solo #56)")
            if re.search(r"sclera", label, re.I):
                sclera.append(label)
            if re.search(r"iris|pupil", label, re.I):
                iris_pupil.append(label)
    if sclera and not iris_pupil:
        defects.append(
            f"sclera renders {sclera} with no iris/pupil primitive "
            f"-- single-color eye oval (FIX 91, Millie solo #56)")
    return defects


def check(girl):
    defects = []
    path = os.path.join(MODELS, girl + ".glb")
    j = load_json(path)
    mats = j.get("materials", [])
    images = j.get("images", [])
    nodes = [n.get("name") or "" for n in j.get("nodes", [])]
    mesh_nodes = [j["nodes"][i].get("name") or ""
                  for i, n in enumerate(j.get("nodes", [])) if "mesh" in n]
    # 0. Structure counts, counted the glTF way (FIX 19, solo #5):
    # meshes = len(meshes array), primitives = sum over meshes,
    # mesh_nodes = nodes carrying a mesh. NOT scenes/skins/first-mesh
    # primitives (a "mesh count 2" reading on a 23-mesh export is a
    # counter bug, never a model verdict). Animations: a base export
    # legitimately carries 0 — solo capture is rest-pose by design and
    # idle/moves come from the runtime retarget library, so animation
    # count is reported, never failed here. Real structure defects
    # still FAIL: no meshes / no primitives / no mesh nodes, and any
    # disagreement with the gate manifest's mesh count (counts in==out).
    meshes = j.get("meshes", [])
    primitives = sum(len(m.get("primitives", [])) for m in meshes)
    animations = len(j.get("animations", []))
    print(f"INFO {girl}: meshes={len(meshes)} primitives={primitives} "
          f"mesh_nodes={len(mesh_nodes)} animations={animations} "
          f"(0 animations OK: base export, rest-pose solo, runtime idle)")
    if not meshes:
        defects.append("mesh count 0 (meshes array empty — nothing renders)")
    if meshes and not primitives:
        defects.append(f"{len(meshes)} meshes but 0 primitives — nothing renders")
    if meshes and not mesh_nodes:
        defects.append(f"{len(meshes)} meshes but 0 mesh nodes — "
                       "no mesh is placed in the scene")
    # 1. Untextured / grey-mannequin shipped file.
    textured = sum(1 for m in mats
                   if (m.get("pbrMetallicRoughness") or {}).get("baseColorTexture"))
    def is_grey(m):
        f = (m.get("pbrMetallicRoughness") or {}).get("baseColorFactor")
        return bool(f) and all(abs(c - 0.8) < 0.01 for c in f[:3])
    grey_names = [m.get("name") or "<unnamed>" for m in mats if is_grey(m)]
    grey = len(grey_names)
    if mats and textured == 0:
        defects.append(f"NO base-color textures on any of {len(mats)} materials "
                       f"({len(images)} images) — grey/flat render")
    if grey:
        defects.append(f"{grey}/{len(mats)} materials flat 0.8 grey factor "
                       f"{grey_names}")
    # 2. Artifact + duplicate-variant nodes: handled ONLY if named in
    #    BOTH render-path hide lists (fight/locker + solo capture),
    #    verified by exact normalized name. Uncovered = FAIL.
    for n in mesh_nodes:
        if n.lower() in ARTIFACTS and not is_hidden(girl, n):
            defects.append(f"artifact mesh node '{n}' in GLB and NOT in "
                           f"both hide lists — it will render")
    lower = [n.lower() for n in mesh_nodes]
    for a, b in DUP_BODIES:
        if a in lower and b in lower:
            ha, hb = is_hidden(girl, a), is_hidden(girl, b)
            if ha and hb:
                defects.append(f"both body variants '{a}' + '{b}' hidden "
                               f"— no body renders")
            elif not ha and not hb:
                defects.append(f"duplicate body variants '{a}' + '{b}' both "
                               f"render (neither in both hide lists)")
    # FIX 75 (Malevola solo #49): body hair is not a head-hair
    # variant (prep BODY_HAIR_RE, FIX 72) -- 'Hairs Mesh' +
    # 'Pussy hair' is one head hair plus authored body hair,
    # not a duplicate stack. Classification only: two HEAD
    # hair meshes rendering still FAIL exactly as before.
    body_hair = re.compile(
        r"pussy|pubic|body\s*hair|chest\s*hair|arm\s*hair|"
        r"leg\s*hair|armpit|underarm", re.I)
    # FIX 100 (Lara solo #63): a haircap/scalp cap is the
    # authored companion UNDER the main hair cards, not a
    # duplicate variant -- Lara source ships Ponytail
    # Haircap (1,145 faces, purehair_cap material) +
    # Ponytail Main Hair (99,810 faces), both source-
    # visible, plus ponytail/fringes. One cap + one head
    # hair renders; two head hairs, or two caps, still FAIL.
    hair_cap = re.compile(
        r"hair\s*cap|haircap|scalp\s*cap", re.I)
    hairs = [n for n in mesh_nodes if "hair" in n.lower()
             and not body_hair.search(n)]
    # FIX 103 (Lara solo #66): preserved hair-variant wardrobe
    # alternates stamped KHR_node_visibility visible=false /
    # extras alternate default_on=false do NOT render on the
    # default (FIX 92/101); only unstamped duplicates FAIL.
    _wardrobe_hidden = set()
    for _n in j.get("nodes", []):
        _vis = ((_n.get("extensions") or {}).get(
            "KHR_node_visibility") or {}).get("visible")
        _entry = (_n.get("extras") or {}).get(
            "xxxsl_wardrobe") or {}
        if _vis is False or (_entry.get("role") == "alternate"
                             and _entry.get("default_on") is False):
            _wardrobe_hidden.add(_n.get("name"))
    rendering = [n for n in hairs if not is_hidden(girl, n)
                 and n not in _wardrobe_hidden]
    rendering_hairs = [n for n in rendering
                       if not hair_cap.search(n)]
    rendering_caps = [n for n in rendering
                      if hair_cap.search(n)]
    if len(rendering_hairs) > 1 or len(rendering_caps) > 1:
        rendering_hairs = rendering
        defects.append(f"{len(rendering_hairs)} head hair meshes "
                       f"render {rendering_hairs} — exactly one "
                       f"head hair may render")
    # 2b. Skin/body/head/arm alpha must be OPAQUE, never BLEND
    # (solo #7: diffuse alpha data wired as opacity -> mottled
    # white skin). Named.
    for m in mats:
        if m.get("alphaMode") == "BLEND" and re.search(
                r"body|head|arms?|legs?|skin|genitals|mouth|"
                r"scalp|hands?|feet|face|neck|torso",
                m.get("name") or "", re.I) and not re.search(
                r"hair|lash|brow|lace|stocking|tear|"
                r"eyemoisture|transparent|glass|veil|sheer",
                m.get("name") or "", re.I):
            defects.append(
                f"skin material '{m.get('name')}' "
                f"alphaMode=BLEND (mottled skin, solo #7)")

    # 2c. FIX 91/92 clothing-fit/wardrobe + eye iris/pupil.
    defects += clothing_eye_defects(girl, j, mesh_nodes)
    # 3. Hair/lash alpha must be MASK, never BLEND (sorting see-through).
    for m in mats:
        if m.get("alphaMode") == "BLEND" and re.search(
                r"hair|lash|brow", m.get("name") or "", re.I):
            defects.append(f"hair material '{m.get('name')}' alphaMode=BLEND")
    # 4. External image refs must exist beside the GLB.
    for im in images:
        uri = im.get("uri")
        if uri and not uri.startswith("data:"):
            if not os.path.exists(os.path.join(MODELS, uri)):
                defects.append(f"external texture missing: {uri}")
    # 5. Gate manifest must describe the shipped file.
    gate_p = os.path.join(MODELS, "manifests", girl + ".gate.json")
    if os.path.exists(gate_p):
        gate = json.load(open(gate_p))
        size = os.path.getsize(path)
        if gate.get("bytes") not in (None, size):
            defects.append(f"gate manifest bytes {gate.get('bytes')} != shipped "
                           f"{size} — gate does not describe shipped file")
        if gate.get("file") is not None and \
                os.path.basename(gate["file"]) != f"{girl}.glb":
            defects.append(f"gate manifest file '{gate.get('file')}' is not the "
                           f"shipped GLB")
        if gate.get("meshes") is not None and gate["meshes"] != len(meshes):
            defects.append(f"gate manifest meshes {gate['meshes']} != GLB "
                           f"meshes {len(meshes)} — counts in!=out or "
                           "wrong file")
    else:
        defects.append("no gate manifest")
    return defects


def main():
    girls = sys.argv[1:] or GIRLS
    bad = 0
    for g in girls:
        d = check(g)
        if d:
            bad += 1
            print(f"FAIL {g}:")
            for x in d:
                print(f"  - {x}")
        else:
            print(f"PASS {g}")
    print(f"defect gate: {len(girls) - bad}/{len(girls)} clean")
    return 3 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
