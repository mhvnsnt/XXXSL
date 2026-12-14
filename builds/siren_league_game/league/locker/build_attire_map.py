#!/usr/bin/env python3
"""Build the Locker attire map: every wearable piece in every girl's own GLB,
classified into the boss's three mix-and-match systems (ATTIRE_SYSTEM.md):

  attire    - clothing sets (per-girl sets from her own files + Nude)
  accessory - jewelry, hats, glasses, belts, hair styles, weapons, props
  gear      - gloves/gauntlets, boots/footwear, shoulder pads, harness

Source-first: pieces exist ONLY where her GLB carries the mesh. Slots from
the standard lists she does NOT have are recorded under "missing" so the
Locker shows them as unavailable - never faked.

Sources (read-only): models/*.glb node lists + league/data/character_packages.json
Output: league/data/attire_map.json
"""
import json, struct, glob, os, re, sys

ROOT = os.path.join(os.path.dirname(__file__), "..", "..")
MODELS = os.path.join(ROOT, "models")
DATA = os.path.join(ROOT, "league", "data")

# ------------------------------------------------------------- GLB parse
def glb_nodes(path):
    with open(path, "rb") as f:
        head = f.read(20)
        clen = struct.unpack("<I", head[12:16])[0]
        j = json.loads(f.read(clen))
    out = []
    meshes = j.get("meshes", [])
    for n in j.get("nodes", []):
        if "mesh" in n:
            out.append(n.get("name", "?"))
    return out

# ------------------------------------------------------- generic tokens
GEAR_TOKENS = ["glove", "gauntlet", "boot", "shoe", "sneaker", "sandal",
               "heel", "footwear", "shoulderpad", "shoulder pad",
               "shoulder guard", "harness", "helmet", "mocassini"]
ACCESSORY_TOKENS = ["glasses", "jewel", "earring", "bracelet", "necklace",
                    "choker", "crown", "beret", "badge", "pin", "belt",
                    "mask", "scarf", "collar", "veil", "cape", "sword",
                    "sheath", "sai", "prop", "armband", "strap", "pouch",
                    "emblem", "headpiece", "piercing", "ribbon"]
ATTIRE_TOKENS = ["top", "pants", "trousers", "skirt", "dress", "suit",
                 "leotard", "tights", "cloth", "blouse", "apron", "corset",
                 "gown", "sleeve", "loincloth", "shirt", "jacket", "bikini",
                 "swimsuit", "lingerie", "panty", "panties", "underwear",
                 "bra", "shorts", "teddy", "bodysuit", "stocking", "sock",
                 "legging", "shaw", "costume", "sash", "obi", "pasties",
                 "thong", "sweater", "camisole"]
BODY_TOKENS = ["body", "head", "eye", "lash", "brow", "tear", "mouth",
               "tongue", "teeth", "face", "spine", "tail", "wing", "horn",
               "breast", "scalp", "mesh"]

def has_any(name, tokens):
    n = name.lower()
    return any(t in n for t in tokens)

def slugify(s):
    return re.sub(r"[^a-z0-9]+", "_", s.lower()).strip("_")

def piece(node, system, label=None, set_id=None, group=None, style=None,
          default_on=True):
    p = {"node": node, "label": label or node, "system": system,
         "default_on": default_on}
    if set_id:
        p["set"] = set_id
    if group:
        p["group"] = group
    if style:
        p["style"] = style
    return p

# ------------------------------------------------- per-girl classifiers
# Each returns (pieces, sets) where sets = [{id, label}] for attire sets
# (the "nude" pseudo-set is added by the builder for every girl).

def generic(slug, nodes, default_set_label="Default outfit"):
    """Keyword classifier for single-look girls."""
    pieces = []
    for n in nodes:
        ln = n.lower()
        if "pussy hair" in ln:
            pieces.append(piece(n, "body")); continue
        if "hair" in ln:
            pieces.append(piece(n, "accessory", group="hair", style="default"))
            continue
        if has_any(n, GEAR_TOKENS):
            pieces.append(piece(n, "gear")); continue
        if has_any(n, ACCESSORY_TOKENS):
            pieces.append(piece(n, "accessory")); continue
        if has_any(n, ATTIRE_TOKENS):
            pieces.append(piece(n, "attire", set_id="default")); continue
        if has_any(n, BODY_TOKENS):
            pieces.append(piece(n, "body")); continue
        pieces.append(piece(n, "body"))  # unknown opaque node: part of her
    sets = [{"id": "default", "label": default_set_label}] \
        if any(p["system"] == "attire" for p in pieces) else []
    return pieces, sets

def laura(nodes):
    pieces, sets = [], [{"id": "default", "label": "Default outfit"}]
    table = {
        "L.Top": piece("L.Top", "attire", "Top", set_id="default"),
        "L.Pants": piece("L.Pants", "attire", "Pants", set_id="default"),
        "L.Socks": piece("L.Socks", "attire", "Socks", set_id="default"),
        "L.Bracelet": piece("L.Bracelet", "accessory", "Bracelet"),
        "LA..Shoes": piece("LA..Shoes", "gear", "Shoes"),
        "Hair": piece("Hair", "accessory", "Hair", group="hair", style="default"),
    }
    for n in nodes:
        pieces.append(table.get(n, piece(n, "body")))
    return pieces, sets

def karlach(nodes):
    pieces, sets = [], [{"id": "barbarian", "label": "Barbarian outfit"}]
    for n in nodes:
        ln = n.replace("Karlach ", "").replace("Karlarch ", "")
        if n == "Karlach Barbarian Top":
            pieces.append(piece(n, "attire", "Barbarian Top", set_id="barbarian"))
        elif n == "Karlach Barbarian Pants":
            pieces.append(piece(n, "attire", "Barbarian Pants", set_id="barbarian"))
        elif n == "Karlach Barbarian Boots":
            pieces.append(piece(n, "gear", "Barbarian Boots"))
        elif n == "Karlach Barbarian Gloves":
            pieces.append(piece(n, "gear", "Barbarian Gloves"))
        elif n == "Karlach Barbarian Arms":
            pieces.append(piece(n, "gear", "Barbarian Arm Armor"))
        elif "Hair" in n:
            pieces.append(piece(n, "accessory", "Hair", group="hair", style="default"))
        else:
            pieces.append(piece(n, "body", ln))
    return pieces, sets

def baker(nodes):
    pieces, sets = [], [{"id": "default", "label": "Baker outfit"}]
    for n in nodes:
        part = n.split(".")[-1]
        lab = part.capitalize()
        if part in ("blouse", "sash", "skirt", "apron"):
            pieces.append(piece(n, "attire", lab, set_id="default"))
        elif part == "crown":
            pieces.append(piece(n, "accessory", "Crown"))
        elif part == "prop":
            pieces.append(piece(n, "accessory", "Prop"))
        elif part == "shoes":
            pieces.append(piece(n, "gear", "Shoes"))
        elif part == "hair":
            pieces.append(piece(n, "accessory", "Hair", group="hair", style="default"))
        else:
            pieces.append(piece(n, "body", lab))
    return pieces, sets

def bayonetta(nodes):
    pieces, sets = [], [{"id": "default", "label": "Catsuit"}]
    for n in nodes:
        if n.startswith("Bayonetta Summoning FormSuitLower"):
            pieces.append(piece(n, "attire", "Catsuit (lower)", set_id="default"))
        elif "Glasses" in n:
            pieces.append(piece(n, "accessory", "Glasses"))
        elif "jewel" in n.lower():
            pieces.append(piece(n, "accessory", "Jewel"))
        elif n == "GP_Hair 1":
            pieces.append(piece(n, "accessory", "Hair", group="hair", style="default"))
        else:
            pieces.append(piece(n, "body"))
    return pieces, sets

def cammy(nodes):
    sets = [{"id": "classic", "label": "Delta Red classic"},
            {"id": "bikini", "label": "Micro bikini"},
            {"id": "extras", "label": "Alt pieces"}]
    pieces = []
    attire_sets = {
        "Leotard": ("classic", True), "Tights": ("classic", True),
        "Top": ("classic", True), "Jacket": ("classic", True),
        "Micro Bikini Top": ("bikini", False),
        "Micro Bikini Bottom": ("bikini", False),
        "Tights (low cut)": ("extras", False),
        "Top (more revealing)": ("extras", False),
        "Underwear": ("extras", False),
    }
    for n in nodes:
        ln = n.lower()
        if n in attire_sets:
            sid, on = attire_sets[n]
            pieces.append(piece(n, "attire", n, set_id=sid, default_on=on))
        elif "hair" in ln or "bangs" in ln:
            pieces.append(piece(n, "accessory", n, group="hair", style="default"))
        elif has_any(n, GEAR_TOKENS):
            pieces.append(piece(n, "gear", n))
        elif has_any(n, ACCESSORY_TOKENS):
            pieces.append(piece(n, "accessory", n))
        else:
            pieces.append(piece(n, "body", n))
    return pieces, sets

def esau(nodes):
    pieces = []
    for n in nodes:
        if n.startswith("blank"):
            pieces.append(piece(n, "ignore"))
        elif n == "Hair.dmx":
            pieces.append(piece(n, "accessory", "Hair", group="hair", style="default"))
        else:
            pieces.append(piece(n, "body"))
    return pieces, []

def hsien_ko(nodes):
    pieces, sets = [], [{"id": "default", "label": "Jiangshi outfit"}]
    attire = {"Outfit_Upper", "Top", "Obi", "Obi_Ribbon", "Pants", "Front_Skirt"}
    for n in nodes:
        if n == "blank":
            pieces.append(piece(n, "ignore"))
        elif n in attire:
            pieces.append(piece(n, "attire", n.replace("_", " "), set_id="default"))
        elif n == "Obi_NoTop":
            pieces.append(piece(n, "attire", "Obi (no top)", set_id="default",
                                default_on=False))
        elif n == "Hat":
            pieces.append(piece(n, "accessory", "Hat"))
        elif n == "Wardpaper":
            pieces.append(piece(n, "accessory", "Ward Paper"))
        elif n in ("Shoes_L", "Shoes_R"):
            pieces.append(piece(n, "gear", n.replace("_", " ")))
        elif n == "Hair":
            pieces.append(piece(n, "accessory", "Hair", group="hair", style="default"))
        else:
            pieces.append(piece(n, "body"))
    return pieces, sets

def lilith(nodes):
    pieces, sets = [], [{"id": "default", "label": "Gown"}]
    attire = {"Lilith_Corset": "Corset", "Lilith_Gown": "Gown",
              "Lilith_Top": "Top", "Lilith_Sleeves": "Sleeves",
              "Lilith_Loincloth": "Loincloth"}
    for n in nodes:
        if n in attire:
            pieces.append(piece(n, "attire", attire[n], set_id="default"))
        elif n == "Lilith_Shoulderpads":
            pieces.append(piece(n, "gear", "Shoulder Pads"))
        elif n in ("Lilith_Veil_Head", "Lilith_Veil_Shoulders"):
            pieces.append(piece(n, "accessory", n.replace("Lilith_", "").replace("_", " ")))
        else:
            pieces.append(piece(n, "body"))
    return pieces, sets

def malevola(nodes):
    pieces, sets = [], [{"id": "default", "label": "Street clothes"}]
    for n in nodes:
        if n == "T-shirt":
            pieces.append(piece(n, "attire", "T-Shirt", set_id="default"))
        elif n == "Shorts":
            pieces.append(piece(n, "attire", "Shorts", set_id="default"))
        elif n == "Heels Mesh":
            pieces.append(piece(n, "gear", "Heels"))
        elif n == "Hairs Mesh":
            pieces.append(piece(n, "accessory", "Hair", group="hair", style="default"))
        else:
            pieces.append(piece(n, "body"))
    return pieces, sets

def marisa(nodes):
    sets = [{"id": "ring", "label": "Ring costume"},
            {"id": "suit", "label": "Suit"}]
    pieces = []
    for n in nodes:
        m = re.match(r"^(\d+)\.(.+)$", n)
        if not m:
            pieces.append(piece(n, "body")); continue
        idx, name = m.group(1), m.group(2)
        if idx == "0":
            pieces.append(piece(n, "body", name)); continue
        set_id = "ring" if idx == "1" else "suit"
        on = idx == "1"
        if "Hair" in name:
            pieces.append(piece(n, "accessory", "Hair", group="hair",
                                style="default", default_on=True))
        elif has_any(name, GEAR_TOKENS):
            pieces.append(piece(n, "gear", name, default_on=on))
        elif has_any(name, ACCESSORY_TOKENS):
            pieces.append(piece(n, "accessory", name, default_on=on))
        else:
            pieces.append(piece(n, "attire", name, set_id=set_id, default_on=on))
    return pieces, sets

def master_raven(nodes):
    sets = [{"id": "main", "label": "Main Outfit"},
            {"id": "suit", "label": "Suit Outfit"},
            {"id": "futuristic", "label": "Futuristic Outfit"},
            {"id": "bikini", "label": "Bikini Outfit"}]
    pieces = []
    hair_styles = ["Brown Dreads", "Blonde Dreads", "Brown Cornrows",
                   "Blonde Cornrows", "Shaved Hair", "Bobbed Hair",
                   "Emo Bobbed Hair", "Wavy Ponytail"]
    for n in nodes:
        if "Collision" in n:
            pieces.append(piece(n, "ignore")); continue
        m = re.match(r"^T7 Master Raven (?:Hair - )?(.+)$", n)
        rest = m.group(1) if m else n
        styled = [s for s in hair_styles if rest.startswith(s) or s in n]
        if "Hair" in n and styled:
            style = styled[0]
            pieces.append(piece(n, "accessory", style, group="hair",
                                style=slugify(style),
                                default_on=(style == "Brown Dreads")))
            continue
        m2 = re.match(r"^(Main|Suit|Futuristic|Bikini) Outfit - (.+)$", rest)
        if m2:
            set_id = m2.group(1).lower()
            part = m2.group(2)
            on = set_id == "main"
            if part in ("Left Shoulder Guard", "Right Shoulder Guard"):
                pieces.append(piece(n, "gear", part, default_on=on))
            elif part in ("Headpiece",):
                pieces.append(piece(n, "accessory", part, default_on=on))
            elif part in ("Cape",):
                pieces.append(piece(n, "accessory", part, default_on=on))
            elif part in ("Necklaces", "Bracelet"):
                pieces.append(piece(n, "accessory", part, default_on=False))
            elif part in ("Sandals",):
                pieces.append(piece(n, "gear", part, default_on=False))
            elif part == "Arms Bare":
                pieces.append(piece(n, "attire", part, set_id="main", default_on=False))
            else:
                pieces.append(piece(n, "attire", part, set_id=set_id, default_on=on))
            continue
        if "Weapon" in n:
            on = "Back" in n
            pieces.append(piece(n, "accessory", rest, default_on=on))
            continue
        pieces.append(piece(n, "body", rest))
    return pieces, sets

def menat(nodes):
    pieces, sets = [], [{"id": "default", "label": "Fortune teller outfit"}]
    attire = {"CP_Menat Cloth 01", "CP_Menat Cloth 02", "Menat Arm Shaw",
              "Menat Legging", "Menat Suit", "Menat Suit Bottom1",
              "Menat Suit Top"}
    for n in nodes:
        if n in attire:
            pieces.append(piece(n, "attire", n.replace("Menat ", "").replace("CP_Menat ", ""), set_id="default"))
        elif n == "Menat Crown":
            pieces.append(piece(n, "accessory", "Crown"))
        elif n in ("Menat Crown 1", "Menat Crown 2"):
            pieces.append(piece(n, "accessory", n.replace("Menat ", ""), default_on=False))
        elif n == "Menat Belt":
            pieces.append(piece(n, "accessory", "Belt"))
        elif n == "Menat Collar":
            pieces.append(piece(n, "accessory", "Collar"))
        elif n == "Menat Glove":
            pieces.append(piece(n, "gear", "Glove"))
        elif n == "CP_Menat Hair":
            pieces.append(piece(n, "accessory", "Hair", group="hair", style="default"))
        else:
            pieces.append(piece(n, "body"))
    return pieces, sets

def mileena(nodes):
    pieces, sets = [], [{"id": "default", "label": "Default outfit"}]
    table = {
        "MileenaX_top": ("attire", "Top", "default", True),
        "MileenaX_mypanty": ("attire", "Panty", "default", True),
        "MileenaX_boots": ("gear", "Boots", None, True),
        "MileenaX_gauntlets": ("gear", "Gauntlets", None, True),
        "MileenaX_belt": ("accessory", "Belt", None, True),
        "MileenaX_armbands": ("accessory", "Armbands", None, True),
        "MileenaX_mask": ("accessory", "Mask", None, True),
        "MileenaX_saiBack": ("accessory", "Sai (back)", None, True),
    }
    for n in nodes:
        if n in table:
            sys_, lab, sid, on = table[n]
            pieces.append(piece(n, sys_, lab, set_id=sid, default_on=on))
        elif "hair" in n.lower():
            pieces.append(piece(n, "accessory", "Hair", group="hair", style="default"))
        else:
            pieces.append(piece(n, "body"))
    return pieces, sets

def selene(nodes):
    # Her GLB is a per-bone segmented body - no outfit meshes carried in the
    # file (see her manifest). Everything is body; nothing is faked.
    return [piece(n, "body") for n in nodes], []

def thrud(nodes):
    sets = [{"id": "dress", "label": "Cage dress"},
            {"id": "coquette", "label": "Coquette set"},
            {"id": "frill", "label": "Frill set"},
            {"id": "teddy", "label": "Teddy"},
            {"id": "bikini", "label": "Sunny bikini"}]
    table = {
        "Cage_Dress": ("dress", True), "CageDress_Bra": ("dress", True),
        "Coquette Skirt": ("coquette", False), "Coquette Top": ("coquette", False),
        "FRILL PANTY": ("frill", False), "FRILL TOP": ("frill", False),
        "SensationNights_Teddy": ("teddy", False),
        "Sunny Bikini Bottom": ("bikini", False), "Sunny Bikini Top": ("bikini", False),
    }
    pieces = []
    for n in nodes:
        if n in table:
            sid, on = table[n]
            pieces.append(piece(n, "attire", n.replace("_", " "), set_id=sid, default_on=on))
        elif "hair" in n.lower():
            pieces.append(piece(n, "accessory", "Hair", group="hair", style="default"))
        else:
            pieces.append(piece(n, "body"))
    return pieces, sets

def tifa(nodes):
    pieces, sets = [], []
    seen_sets = {}
    for n in nodes:
        m = re.match(r"^Tifa (.*?) - (.+)$", n)
        if not m:
            pieces.append(piece(n, "body")); continue
        set_name, part = m.group(1), m.group(2)
        if set_name == "Pasties":  # pasties ride with the Strip set
            set_name, part = "Strip", "Pasties - " + part
        if set_name == "Hair":
            style = part
            pieces.append(piece(n, "accessory", "Hair - " + part,
                                group="hair", style=slugify(part),
                                default_on=(part == "Loose A")))
            continue
        if set_name in ("Eyelashes", "Body", "Tear", "Eyes", "Eyebrows",
                        "Breast.L", "Breast.R", "Eyelashes Final Fantasy"):
            pieces.append(piece(n, "body")); continue
        sid = slugify(set_name)
        if sid not in seen_sets:
            seen_sets[sid] = {"id": sid, "label": set_name}
            sets.append(seen_sets[sid])
        on = set_name == "Final Fantasy Default"
        if has_any(part, GEAR_TOKENS):
            pieces.append(piece(n, "gear", part, default_on=on))
        elif has_any(part, ACCESSORY_TOKENS):
            pieces.append(piece(n, "accessory", part, default_on=on))
        else:
            pieces.append(piece(n, "attire", part, set_id=sid, default_on=on))
    return pieces, sets

# REMOVED by boss order 2026-12-14 (low poly): baker — never re-add.
REMOVED_SLUGS = {"baker"}
CLASSIFIERS = {
    "laura_matsuda": laura, "karlach": karlach,
    "bayonetta": bayonetta, "cammy": cammy, "esau": esau,
    "hsien_ko": hsien_ko, "lilith": lilith, "malevola": malevola,
    "marisa": marisa, "master_raven": master_raven, "menat": menat,
    "mileena": mileena, "selene": selene, "thrud": thrud, "tifa": tifa,
}

# ------------------------------------------------------- missing slots
def missing_slots(pieces):
    wear = [p for p in pieces if p["system"] in ("attire", "accessory", "gear")]
    labels = " | ".join(p["label"].lower() for p in wear)
    attire_sets = {p.get("set") for p in wear if p["system"] == "attire"}
    miss = {"attire": [], "accessory": [], "gear": []}
    if not any("bikini" in s for s in attire_sets if s):
        miss["attire"].append("Bikini set")
    miss["attire"].append("Team sports kit (planned layer - UNIFORMS_FULL.md)")
    gear_labels = " | ".join(p["label"].lower() for p in wear if p["system"] == "gear")
    if "helmet" not in gear_labels:
        miss["gear"].append("Helmet")
    if "shoulder" not in gear_labels:
        miss["gear"].append("Shoulder pads")
    if "glove" not in gear_labels and "gauntlet" not in gear_labels:
        miss["gear"].append("Gloves")
    if not any(t in gear_labels for t in ("boot", "shoe", "sneaker", "sandal", "heel", "footwear")):
        miss["gear"].append("Footwear")
    acc_labels = " | ".join(p["label"].lower() for p in wear if p["system"] == "accessory")
    if "glass" not in acc_labels:
        miss["accessory"].append("Glasses")
    if not any(t in acc_labels for t in ("hat", "beret", "crown", "headpiece")):
        miss["accessory"].append("Headwear")
    if not any(t in acc_labels for t in ("jewel", "earring", "bracelet", "necklace", "choker")):
        miss["accessory"].append("Jewelry")
    return miss

# ------------------------------------------------- default layer order
# Boss's design (ATTIRE_SYSTEM.md, restated 2026-12-05): the default
# attire order for every girl is NUDE first (the default base layer),
# then BIKINI, then all her other attire sets. One exception, also his:
# the Carolina Clothed's stay clothed as a team - their default base is
# their shipped clothed set, never nude.
CAROLINA_TEAM_TOKENS = ("carolina",)


def is_carolina(girl):
    team = (girl.get("identity", {}) or {}).get("team", "")
    return any(t in team.lower() for t in CAROLINA_TEAM_TOKENS)


def is_bikini_set(set_id):
    return "bikini" in set_id or "swimsuit" in set_id


def order_sets(sets):
    """Nude first, bikini set(s) second, the rest in shipped order."""
    nude = [s for s in sets if s["id"] == "nude"]
    bikini = [s for s in sets
              if s["id"] != "nude" and is_bikini_set(s["id"])]
    rest = [s for s in sets
            if s["id"] != "nude" and not is_bikini_set(s["id"])]
    return nude + bikini + rest


def default_set_for(girl, sets):
    """Her default base layer: 'nude' for everyone except the Carolina
    Clothed's, whose default is their first clothed set."""
    if is_carolina(girl):
        for s in sets:
            if s["id"] != "nude":
                return s["id"]
    return "nude"


def apply_default_base(pieces, default_set):
    """Encode the default base layer in the pieces' default_on flags -
    the state the Locker opens with and the fight-side fallback reads
    (league/locker/locker_fight_apply.gd). Only ATTIRE pieces belong to
    the base layer: with the nude default every attire piece starts off.
    With a clothed default (Carolina) her shipped defaults stand as-is -
    her shipped look IS her clothed default, variant pieces included.
    Accessories and gear are separate systems: their shipped defaults
    never change with the base layer."""
    if default_set == "nude":
        for p in pieces:
            if p["system"] == "attire":
                p["default_on"] = False
    return pieces


# ------------------------------------------------------- external gear
# League gear-library pieces (league/data/gear_library.json): meshes that
# are NOT in any girl's GLB - helmet, pads, gloves, cleats built on the
# CC0 bases in assets/gear/ (see GEAR_BUILD.md). Every girl gets the
# pieces appended as system "gear" with an "external" key; the Locker
# attaches them to her skeleton at load. Because missing_slots() reads
# piece labels, the covered standard slots drop out of "missing" on
# their own. Per-girl bone fits live in gear_library.json ("fits") -
# rollout completed 2026-12-05 with the attach audit in
# tests/attire_gear_audit.gd (every girl, every piece, attached or the
# reason recorded).
GEAR_PIECE_LABELS = {
    "helmet": "Football helmet (league gear)",
    "shoulder_pads": "Shoulder pads (league gear)",
    "glove_left": "Receiver glove L (league gear)",
    "glove_right": "Receiver glove R (league gear)",
    "cleat_left": "Football cleat L (league gear)",
    "cleat_right": "Football cleat R (league gear)",
    "mouthguard": "Mouthguard (league gear)",
    "wrist_playbook": "QB wrist playbook (league gear)",
}


def external_gear_pieces():
    lib_path = os.path.join(DATA, "gear_library.json")
    if not os.path.exists(lib_path):
        return []
    lib = json.load(open(lib_path))
    out = []
    for gear_id in lib.get("pieces", {}):
        out.append({"node": "gear." + gear_id,
                    "label": GEAR_PIECE_LABELS.get(
                        gear_id, gear_id.replace("_", " ").title()
                        + " (league gear)"),
                    "system": "gear", "default_on": False,
                    "external": gear_id})
    return out


def main():
    pkgs = json.load(open(os.path.join(DATA, "character_packages.json")))
    out = {"_about": "Locker attire map: every wearable piece in each girl's "
                     "own GLB, classified into the three mix-and-match systems "
                     "(ATTIRE_SYSTEM.md), plus the league gear-library pieces "
                     "(gear_library.json) appended for every girl. Built by "
                     "league/locker/build_attire_map.py from the GLBs' node "
                     "lists. Pieces exist only where her file carries the "
                     "mesh; standard slots she lacks are under 'missing' and "
                     "show in the Locker as unavailable - never faked. "
                     "Default layer order (boss's design): sets are ordered "
                     "nude, bikini, then her other sets; 'default_set' is "
                     "her default base layer - 'nude' for every girl except "
                     "the Carolina Clothed's, whose default is clothed. "
                     "Attire default_on flags encode that default base; "
                     "accessory/gear defaults are her shipped own and never "
                     "change with the base layer.",
           "girls": {}}
    for girl in pkgs["girls"]:
        slug = girl["slug"]
        if slug in REMOVED_SLUGS:
            continue
        glb = os.path.join(MODELS, slug + ".glb")
        nodes = glb_nodes(glb)
        fn = CLASSIFIERS.get(slug)
        if fn is None:
            pieces, sets = generic(slug, nodes)
        else:
            pieces, sets = fn(nodes)
        sets = sets + [{"id": "nude", "label": "Nude (attire off)"}]
        pieces = pieces + external_gear_pieces()
        sets = order_sets(sets)
        dset = default_set_for(girl, sets)
        pieces = apply_default_base(pieces, dset)
        entry = {"sets": sets, "pieces": pieces, "default_set": dset,
                 "missing": missing_slots(pieces)}
        out["girls"][slug] = entry
        counts = {}
        for p in pieces:
            counts[p["system"]] = counts.get(p["system"], 0) + 1
        print("%-14s nodes=%2d  %s  sets=%s default=%s" % (
            slug, len(nodes),
            " ".join("%s=%d" % (k, counts[k]) for k in sorted(counts)),
            [s["id"] for s in sets], dset))
    with open(os.path.join(DATA, "attire_map.json"), "w") as f:
        json.dump(out, f, indent=1)
    print("wrote league/data/attire_map.json")

if __name__ == "__main__":
    sys.exit(main())
