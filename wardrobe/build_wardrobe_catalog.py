#!/usr/bin/env python3
"""Build the XXXSL wardrobe catalog: one structured record per girl.

Sources (all read-only): OUTFIT_AUDIT.md (maker attire names, nude evidence),
models_source_library/manifests/*.json (slug, source, working copy / blend path).
Outputs: wardrobe/wardrobe_catalog.json + wardrobe/WARDROBE_CATALOG.md
Every attire keeps the MAKER'S OWN NAME plus a type tag from:
nude / bikini / swimsuit / uniform / casual / dress / lingerie / sport / costume / other
"""
import json, os, re, glob

ROOT = os.path.join(os.path.dirname(__file__), "..")
AUDIT = os.path.join(ROOT, "OUTFIT_AUDIT.md")
MANIFESTS = os.path.join(ROOT, "models_source_library", "manifests")
OUTDIR = os.path.join(ROOT, "wardrobe")
os.makedirs(OUTDIR, exist_ok=True)

# ---------------------------------------------------------------- type tagging
def type_of(name):
    n = name.lower()
    if "nude" in n or "naked" in n:
        return "nude"
    if "bikini" in n:
        return "bikini"
    if "swimsuit" in n or "bathing suit" in n or "poolside" in n or "swim suit" in n:
        return "swimsuit"
    if "lingerie" in n or "underwear" in n or "undies" in n:
        return "lingerie"
    if "dress" in n or "gown" in n:
        return "dress"
    if "uniform" in n or "school" in n or "nurse" in n or re.search(r"\bgi\b", n):
        return "uniform"
    if "sport" in n or "gym" in n or "training" in n or "workout" in n:
        return "sport"
    if "casual" in n or "jeans" in n or "pajama" in n or "shirt" in n and "t-shirt" not in n:
        return "casual"
    if ("armor" in n or "suit" in n or "costume" in n or "bunny" in n or "witch" in n
            or "pirate" in n or "sci-fi" in n or "scifi" in n or "ninja" in n
            or "cowgirl" in n or "nun" in n or "default" in n or "outfit" in n):
        return "costume"
    return "other"

def nude_status(cell):
    c = cell.lower()
    if c.startswith("yes"):
        return "yes"
    if "variant" in c:
        return "variant_only"
    if "topless" in c:
        return "topless_by_design"
    if "not verified" in c:
        return "not_verified"
    if "not evidenced" in c:
        return "not_evidenced"
    if c.startswith("no"):
        return "no"
    return "unknown"

# ---------------------------------------------------------------- manifests
slug_by_girl = {}
manifest_by_slug = {}
for p in glob.glob(os.path.join(MANIFESTS, "*.json")):
    try:
        m = json.load(open(p))
    except Exception:
        continue
    slug = m.get("slug") or os.path.basename(p)[:-5]
    manifest_by_slug[slug] = m
    if m.get("girl"):
        slug_by_girl[m["girl"].strip().lower()] = slug

def find_slug(name):
    n = name.strip().lower()
    if n in slug_by_girl:
        return slug_by_girl[n]
    # loose match: manifest girl contained in name or vice versa
    for g, s in slug_by_girl.items():
        if g in n or n in g:
            return s
    return re.sub(r"[^a-z0-9]+", "_", n).strip("_")

def source_files(slug):
    m = manifest_by_slug.get(slug, {})
    files = []
    for f in m.get("source_loose_files", []):
        files.append(f.get("file", ""))
    for a in m.get("source_archives", []):
        files.append(a.get("file", ""))
    wc = (m.get("working_copy") or {}).get("dir", "")
    return m.get("source", ""), files, wc

# ---------------------------------------------------------------- parse audit
text = open(AUDIT).read()
sections = {"multi": "", "single": "", "zero": ""}
cur = None
for line in text.splitlines():
    if line.startswith("## Girls with 2+"):
        cur = "multi"
    elif line.startswith("## Girls with exactly 1"):
        cur = "single"
    elif line.startswith("## Girls with 0"):
        cur = "zero"
    elif line.startswith("## "):
        cur = None
    if cur:
        sections[cur] += line + "\n"

def rows(sec):
    out = []
    for line in sections[sec].splitlines():
        if not line.startswith("|") or "---" in line or "| Girl |" in line:
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 3:
            out.append(cells)
    return out

def split_names(cell):
    # maker's set names are comma separated; keep parenthetical notes with their set
    parts, depth, buf = [], 0, ""
    for ch in cell:
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth -= 1
        if ch == "," and depth == 0:
            parts.append(buf.strip()); buf = ""
        else:
            buf += ch
    if buf.strip():
        parts.append(buf.strip())
    return [p for p in parts if p]

records = []

def base_record(name):
    slug = find_slug(name)
    src, files, wc = source_files(slug)
    return {
        "girl": name, "slug": slug, "source": src,
        "source_files": files, "working_copy": wc,
        "attires": [], "accessories": [],
        "nude_body_in_package": "unknown", "nude_note": "",
        "audit_class": "", "completion": {},
    }

# --- multi-attire girls
for cells in rows("multi"):
    name, count, names, nude = cells[0], cells[1], cells[2], cells[3]
    r = base_record(name)
    r["audit_class"] = "multi"
    r["nude_body_in_package"] = nude_status(nude)
    r["nude_note"] = nude
    for nm in split_names(names):
        r["attires"].append({"maker_name": nm, "type": type_of(nm),
                              "origin": "source package", "status": "in_package"})
    records.append(r)

# --- exactly-one-attire girls
for cells in rows("single"):
    name, attire, nude = cells[0], cells[1], cells[2]
    r = base_record(name)
    r["audit_class"] = "single"
    r["nude_body_in_package"] = nude_status(nude)
    r["nude_note"] = nude
    r["attires"].append({"maker_name": attire, "type": type_of(attire),
                          "origin": "source package", "status": "in_package"})
    records.append(r)

# --- zero-attire girls
for cells in rows("zero"):
    name, holds, nude = cells[0], cells[1], cells[2]
    r = base_record(name)
    r["audit_class"] = "zero"
    r["nude_body_in_package"] = "yes" if nude.lower().startswith("yes") else (
        "no_mesh" if "no mesh" in nude.lower() else "unknown")
    r["nude_note"] = nude
    r["package_holds"] = holds
    records.append(r)

# --- special case: Midna ships two forms (imp + Twili), each with its own set
for r in records:
    if r["girl"] == "Midna":
        r["attires"] = [
            {"maker_name": "Imp-form clothes set", "type": "costume",
             "origin": "source package", "status": "in_package"},
            {"maker_name": "Twili-form clothes set", "type": "costume",
             "origin": "source package", "status": "in_package"},
        ]
        r["audit_class"] = "multi"

# --- Gerudo pack row holds two girls: split into Savera + Tamira
fixed = []
for r in records:
    if r["girl"].startswith("Savera"):
        for gname in ("Savera (Gerudo Pack)", "Tamira (Gerudo Pack)"):
            g = base_record("Savera" if gname.startswith("Savera") else "Tamira")
            g["girl"] = gname
            g["audit_class"] = "single"
            g["nude_body_in_package"] = r["nude_body_in_package"]
            g["nude_note"] = r["nude_note"]
            g["attires"] = [{"maker_name": "Gerudo outfit (armor parts)", "type": "costume",
                             "origin": "source package (Gerudo Pack, 2 girls)", "status": "in_package"}]
            fixed.append(g)
    else:
        fixed.append(r)
records = fixed

# --- the four girls landed 2026-12-04 evening (after the audit)
NEW_GIRLS = [
    {"girl": "Amira Haddad", "slug": "amira_haddad", "source": "Microsoft Rocketbox (MIT)",
     "source_files": ["Rocketbox-Amira-Haddad_model.zip"], "working_copy": "",
     "attires": [{"maker_name": "Female_Adult_06 outfit (hijab, olive tunic, trousers)",
                  "type": "casual", "origin": "source package", "status": "in_package"}],
     "nude_body_in_package": "unknown", "nude_note": "UNKNOWN — clothed FBX original, untested",
     "audit_class": "single", "accessories": []},
    {"girl": "Zuri Bennett", "slug": "zuri_bennett", "source": "Microsoft Rocketbox (MIT)",
     "source_files": ["Rocketbox-Zuri-Bennett_model.zip"], "working_copy": "",
     "attires": [{"maker_name": "Female_Party_02 outfit (patterned blouse, black skirt)",
                  "type": "casual", "origin": "source package", "status": "in_package"}],
     "nude_body_in_package": "unknown", "nude_note": "UNKNOWN — clothed FBX original, untested",
     "audit_class": "single", "accessories": []},
    {"girl": "Petra Kovacs", "slug": "petra_kovacs", "source": "1DesignTool (free commercial use)",
     "source_files": ["1DesignTool-Petra-Kovacs_model.zip"], "working_copy": "",
     "attires": [{"maker_name": "Boxer kit (red boxing kit)", "type": "sport",
                  "origin": "source package", "status": "in_package"}],
     "nude_body_in_package": "no", "nude_note": "NO — clothed kit only, single GLB",
     "audit_class": "single", "accessories": []},
    {"girl": "Holly Kringle", "slug": "holly_kringle", "source": "Grab3D (CC0)",
     "source_files": ["Grab3D-Holly-Kringle_model.zip"], "working_copy": "",
     "attires": [{"maker_name": "Mrs. Claus outfit", "type": "costume",
                  "origin": "source package", "status": "in_package"}],
     "nude_body_in_package": "unknown", "nude_note": "UNKNOWN — clothed original, untested",
     "audit_class": "single", "accessories": []},
]
records.extend(NEW_GIRLS)

# --- nude attire entry for every girl whose package carries a nude body
for r in records:
    if r["nude_body_in_package"] in ("yes", "topless_by_design"):
        label = ("Nude (Genesis base figure body)" if r["audit_class"] == "zero"
                 else "Nude (body in own package)")
        r["attires"].append({"maker_name": label, "type": "nude",
                             "origin": "source package", "status": "in_package"})

# --- accessories named in the audit text / package notes
ACCESSORY_NOTES = {
    "Ingrid": ["ribbons (named pieces in her file)"],
    "Selene (Underworld)": ["gloves", "holsters (catsuit set pieces)"],
    "Huntress": ["weapons (packed with her Lite outfit)"],
    "Lilith (Diablo REWORK)": ["toe-claws add-on file"],
    "Assumi": ["collar", "pads", "stockings (separate pieces in her set)"],
    "Cipher": ["bra piece", "pants piece (her set is separate pieces)"],
    "FemHawke": ["belt (ClothesON/OFF belt variants)"],
    "Lady Dimitrescu": ["bra (separate piece with her dress)"],
    "Kainé": ["panty (separate piece with her dress)"],
}
for r in records:
    if r["girl"] in ACCESSORY_NOTES:
        for a in ACCESSORY_NOTES[r["girl"]]:
            r["accessories"].append({"maker_name": a, "origin": "source package",
                                      "status": "in_package", "system": "accessories"})

# --- Phase 2 completion wiring: what she still needs + the route
for r in records:
    types = {a["type"] for a in r["attires"]}
    comp = {}
    if "nude" in types or r["nude_body_in_package"] == "yes":
        comp["nude"] = {"status": "wired_from_source",
                        "route": "her own body mesh / base figure in her package"}
    elif r["nude_body_in_package"] in ("variant_only", "not_evidenced", "not_verified", "unknown"):
        comp["nude"] = {"status": "producible",
                        "route": "build on her own body via MP-Female/component route; "
                                 "body not separately evidenced in package (" +
                                 r["nude_body_in_package"] + ")"}
    elif r["nude_body_in_package"] == "no_mesh":
        comp["nude"] = {"status": "gap_named",
                        "route": "no mesh exists in her download (textures only) — "
                                 "needs a body source before any attire can exist"}
    else:
        comp["nude"] = {"status": "gap_named",
                        "route": "no nude body in source; MP-Female/component build is the route"}
    if "bikini" in types or "swimsuit" in types:
        comp["bikini"] = {"status": "wired_from_source",
                          "route": "her own bikini/swimsuit set; team colorways produced as texture variants"}
    else:
        comp["bikini"] = {"status": "producible",
                          "route": "kit-system bikini build in her team's colorways (UNIFORM_WARDROBE.md)"}
    comp["uniforms"] = {"status": "producible",
                        "route": "per-sport uniform in team colorways; HOME / AWAY / RETRO "
                                 "as texture-level colorways of the uniform set (kit system)"}
    comp["accessories"] = {"status": "wired_from_source" if r["accessories"] else "producible",
                           "route": "her own package pieces registered separately; "
                                    "shared accessory pool fills gaps"}
    r["completion"] = comp

records.sort(key=lambda r: r["girl"].lower())
catalog = {
    "_about": "XXXSL wardrobe catalog — one record per girl. Every attire carries the "
              "maker's own name from her source package plus a type tag. Produced "
              "attires (Phase 2) ride the same gated export pipeline; status per girl "
              "is in 'completion'.",
    "counts": {
        "girls": len(records),
        "multi_attire": sum(1 for r in records if r["audit_class"] == "multi"),
        "single_attire": sum(1 for r in records if r["audit_class"] == "single"),
        "zero_attire": sum(1 for r in records if r["audit_class"] == "zero"),
        "attires_total": sum(len(r["attires"]) for r in records),
        "nude_body_in_package": sum(1 for r in records if r["nude_body_in_package"] == "yes"),
    },
    "girls": records,
}
json.dump(catalog, open(os.path.join(OUTDIR, "wardrobe_catalog.json"), "w"), indent=1)

# ---------------------------------------------------------------- summary doc
c = catalog["counts"]
lines = ["# WARDROBE CATALOG — every girl, every attire, labeled",
         "",
         f"- Girls with a wardrobe record: **{c['girls']}**",
         f"- Multi-attire girls: **{c['multi_attire']}** · single-attire: **{c['single_attire']}** · zero-attire packages: **{c['zero_attire']}**",
         f"- Attires catalogued (maker-named, type-tagged): **{c['attires_total']}**",
         f"- Girls whose own package carries a nude body: **{c['nude_body_in_package']}**",
         "",
         "Full machine-readable catalog: `wardrobe/wardrobe_catalog.json`.",
         "Picture sheets land under `wardrobe/sheets/` in roster-order batches.",
         ""]
for r in records:
    names = "; ".join(f"{a['maker_name']} [{a['type']}]" for a in r["attires"]) or "— none in package —"
    lines.append(f"- **{r['girl']}** ({r['audit_class']}, nude body: {r['nude_body_in_package']}): {names}")
open(os.path.join(OUTDIR, "WARDROBE_CATALOG.md"), "w").write("\n".join(lines) + "\n")
print(json.dumps(c, indent=1))
