#!/usr/bin/env python3
"""Generate the FULL league stat lines (STATS_SYSTEM.md) for every named
girl on the roster.

What exists today and is PRESERVED, never regenerated:
  * The 36 Match 1 lines (matches/match_001/STAT_LINES.md in the repo,
    vendored here as league/stats/match_001_lines.json). Rosa Delgado,
    Brenda "Brick" Mason and Karlach are the STATS_SYSTEM.md worked
    examples verbatim. This script reads them in, verifies their 7-stat
    contact subset still equals league/data/stats.json exactly, and
    carries them into the full-lines file untouched.

What this script generates (the other 67 named girls):
  * A full card per girl - the 8-stat core (Part 2), the basketball set,
    the football set - worked out from her body per the Part 2
    derivation rules: body type + height scale + dial proxies in,
    numbers out. Skill stats (Shot / Throw / Handles and the other
    sport lines) start from her role/archetype (decision 6).
  * Body evidence, per girl, in priority order: (1) a named override
    below (franchise girls whose builds the roster notes describe),
    (2) the GTA stock ped named in her roster notes / her roster name
    (Carolina Clothed's girls ARE their ped labels), mapped through
    TYPES_ROSTER.md's categories and scale guide, (3) a position prior
    (loudly flagged in the report - it should not happen).
  * A Potential ceiling per stat (decision 4 - body + archetype set
    it): the sport/skill stats and Stamina get growth headroom
    (+6..+20, the junior-hockey-sim shape cross-checked in Part 6);
    physical core stats get a smaller build-edit headroom (+3..+10) -
    growth and drills still REFUSE physical XP (decision 4: reps never
    move them), so that headroom is reachable only by a deliberate
    Locker build edit, the body-change surface.
  * A per-sport Overall per girl: the position-weighted rollup of
    decision 3, weights in LeagueStats (league/stats/league_stats.gd)
    - the SAME tables live there; this script and the GDScript must
    never drift (tests/stats_build_test.gd cross-checks both).

Deterministic: every jitter draw comes from an RNG seeded by the
girl's name (SHA-256), so re-running this script reproduces the file
byte-for-byte. No wall clock, no global RNG.

Outputs:
  league/data/stat_lines.json        - the full cards (Godot data layer)
  league/data/stats.json             - EXTENDED in place: the same
      7-stat contact format as the existing 36, now for all 103 named
      girls (the FiveM league_contact mirror). The 36 original entries
      are verified byte-identical before writing.
  league/data/team_ratings.json      - shipped-line team rollups
      (LeagueData recomputes these live, growth-aware, at runtime)
  league/data/STAT_LINES_GENERATED.md - every girl's line in the
      STAT_LINES.md table format + her body evidence (the docs copy)
"""
import hashlib
import json
import os
import random
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "data")

CORE = ["Mass", "Power", "Speed", "Agility", "Catch", "Tackle", "Grapple", "Stamina"]
BASKETBALL = ["Shot", "Handles", "Defense", "Rebound"]
FOOTBALL = ["Throw", "Route", "Block", "BreakTackle"]
PHYSICAL_CORE = ["Mass", "Power", "Speed", "Agility", "Catch", "Tackle", "Grapple"]
TRAINABLE = ["Stamina"] + BASKETBALL + FOOTBALL

# ------------------------------------------------------------ body inputs

# Franchise girls whose builds the roster notes (or their own canon slot
# in the league) describe. name -> (body type, height scale, dial pins,
# evidence). Dial pins use the generator's proxy dials: muscle / size /
# waist_small / fitness, each 0..1.
OVERRIDES = {
    "Sheeva": ("Athletic-Buff", 1.30, {"muscle": 0.95, "size": 0.85},
               "roster notes: ~7'6\" four-armed Shokan - the giant slot (scale capped at the amazon band top, 1.30)"),
    "Urbosa": ("Athletic-Buff", 1.19, {}, "roster notes: Gerudo champion ~6'9\""),
    "Gerudo Lady 1": ("Athletic-Buff", 1.13, {}, "Gerudo build - tall, athletic (Open3DLab 'Gerudo ladies')"),
    "Gerudo Lady 2": ("Athletic-Buff", 1.11, {}, "Gerudo build - tall, athletic (Open3DLab 'Gerudo ladies')"),
    "Female Draenei": ("Athletic-Buff", 1.14, {"size": 0.62}, "draenei - tall, powerful build"),
    "Zero Gravity Alien": ("Slim", 1.12, {}, "alien girl - tall, slight build"),
    "Morrigan": ("Slim", 1.06, {"size": 0.45}, "Dragon Age witch - tall, slim"),
    "Assumi": ("Slim", 1.00, {}, "Mustard original - slim build"),
    "FemHawke": ("Athletic-Buff", 1.02, {}, "Hawke - warrior build"),
    "Huntress Lite": ("Athletic-Buff", 1.00, {}, "huntress - athletic build"),
    "Zarya": ("Athletic-Buff", 1.06, {"muscle": 0.97, "size": 0.78},
              "roster notes: biggest build on the Overwatch squad"),
    "Junker Queen": ("Athletic-Buff", 1.13, {"muscle": 0.85}, "tall, muscular brawler"),
    "Pharah": ("Athletic-Buff", 1.06, {}, "armoured soldier build"),
    "Brigitte": ("Athletic-Buff", 1.03, {"muscle": 0.8}, "armourer - strong build"),
    "Ana Amari": ("Slim", 1.02, {}, "veteran sniper - slim build"),
    "Widowmaker": ("Slim", 1.09, {}, "tall, slim sniper build"),
    "Mercy": ("Slim", 1.04, {}, "slim build"),
    "Symmetra": ("Slim", 1.05, {}, "slim build"),
    "Sojourn": ("Athletic-Buff", 1.04, {}, "soldier build"),
    "Illari": ("Slim", 1.03, {}, "slim build"),
    "Sombra": ("Slim", 0.98, {}, "slim build"),
    "Ayane": ("Slim", 0.94, {"fitness": 0.9}, "roster notes: fastest on the DOA squad - petite, quick"),
    "Kasumi": ("Slim", 1.00, {}, "kunoichi - slim, athletic"),
    "Mila": ("Athletic-Buff", 1.02, {"muscle": 0.82}, "MMA fighter build"),
    "Tina Armstrong": ("Athletic-Buff", 1.05, {"muscle": 0.85}, "roster notes: wrestler power"),
    "Rachel": ("Athletic-Buff", 1.11, {"size": 0.66}, "roster notes: tallest on the DOA squad, demon-hunter build"),
    "Honoka": ("Curvy-Thick", 0.97, {"size": 0.86}, "roster notes: BBL-type build (TYPES_ROSTER #6)"),
    "NiCo": ("Slim", 1.00, {}, "slim build"),
    "Momiji": ("Slim", 1.02, {}, "shrine-maiden fighter - slim, athletic"),
    "Christie": ("Slim", 1.04, {"fitness": 0.88}, "roster notes: assassin speed"),
    "Ada Wong": ("Slim", 1.03, {"fitness": 0.86}, "roster notes: spy speed"),
    "Jill Valentine": ("Athletic-Buff", 1.02, {}, "soldier build; squad captain"),
    "Claire Redfield": ("Athletic-Buff", 1.00, {}, "athletic build"),
    "Ashley Graham": ("Slim", 0.98, {}, "slim build"),
    "Sheva Alomar": ("Athletic-Buff", 1.03, {}, "soldier build"),
    "Reina": ("Athletic-Buff", 1.00, {"muscle": 0.8}, "Tekken fighter build"),
    "Cammy": ("Athletic-Buff", 1.02, {"muscle": 0.84}, "special-forces build (package girl; her package core was empty - this line fills it)"),
    "Chun-Li": ("Athletic-Buff", 1.03, {"muscle": 0.9}, "leg-built fighter build"),
    "Nina Williams": ("Slim", 1.05, {}, "assassin - slim, tall"),
    "Sindel": ("Slim", 1.10, {"size": 0.42}, "roster notes: tall queen build"),
    "Mai Shiranui": ("Curvy-Thick", 1.02, {"size": 0.78}, "kunoichi - curvy build"),
    "Jade": ("Athletic-Buff", 1.06, {}, "fighter build"),
    "Tanya": ("Athletic-Buff", 1.04, {}, "fighter build"),
    "Jacqui Briggs": ("Athletic-Buff", 1.03, {"muscle": 0.84}, "soldier/fighter build"),
    "Julia Chang": ("Athletic-Buff", 1.02, {}, "fighter build"),
    "Cassie Cage": ("Athletic-Buff", 1.01, {}, "soldier build"),
    "Juri Han": ("Slim", 1.00, {}, "slim fighter build"),
}

# GTA stock peds (TYPES_ROSTER.md categories + scale guide). Searched in
# the girl's roster NAME first (Carolina girls are named by their ped),
# then in her notes. token -> (body type, height scale, evidence)
PED_MAP = [
    ("fatbla", "Heavy-Fat", 1.02, "TYPES_ROSTER #9 fat/heavy ped a_f_m_fatbla_01"),
    ("fatcult", "Heavy-Fat", 1.02, "TYPES_ROSTER #9 fat/heavy ped a_f_m_fatcult_01"),
    ("fatwhite", "Heavy-Fat", 1.03, "TYPES_ROSTER #9 fat/heavy ped a_f_m_fatwhite_01"),
    ("bodybuild", "Athletic-Buff", 1.22, "TYPES_ROSTER #7 amazon build ped a_f_m_bodybuild_01, scale 1.25 class"),
    ("fitness_01", "Athletic-Buff", 1.10, "TYPES_ROSTER #13 athletic ped a_f_y_fitness_01"),
    ("fitness 01", "Athletic-Buff", 1.10, "TYPES_ROSTER #13 athletic ped a_f_y_fitness_01"),
    ("fitness_02", "Athletic-Buff", 1.05, "TYPES_ROSTER #13 athletic ped a_f_y_fitness_02"),
    ("fitness 02", "Athletic-Buff", 1.05, "TYPES_ROSTER #13 athletic ped a_f_y_fitness_02"),
    ("fitness", "Athletic-Buff", 1.06, "TYPES_ROSTER #13 athletic fitness ped"),
    ("tennis", "Slim", 1.11, "TYPES_ROSTER #10 tall ped a_f_y_tennis_01"),
    ("golfer", "Athletic-Buff", 1.15, "TYPES_ROSTER #7 build ped a_f_y_golfer_01, scale 1.18 class"),
    ("runner", "Slim", 1.08, "TYPES_ROSTER #10/#11 runner ped - tall, skinny speed"),
    ("business_02", "Slim", 1.05, "TYPES_ROSTER #11 skinny ped a_f_y_business_02"),
    ("business 02", "Slim", 1.05, "TYPES_ROSTER #11 skinny ped a_f_y_business_02"),
    ("business", "Slim", 1.07, "TYPES_ROSTER #10 tall business ped"),
    ("bevhills", "Slim", 1.08, "TYPES_ROSTER #3 fashion-model ped - tall slim"),
    ("spyactress", "Slim", 1.02, "TYPES_ROSTER #4 actress ped u_f_y_spyactress"),
    ("princess", "Slim", 1.00, "TYPES_ROSTER #4 actress ped u_f_y_princess"),
    ("soucent_03", "Curvy-Thick", 1.00, "TYPES_ROSTER #6/#14 ped a_f_y_soucent_03 - BBL visual rep"),
    ("soucent m", "Curvy-Thick", 1.02, "TYPES_ROSTER #14 curvy street ped a_f_m_soucent_01"),
    ("soucent", "Curvy-Thick", 1.00, "TYPES_ROSTER #14 curvy street ped"),
    ("eastsa", "Curvy-Thick", 1.00, "TYPES_ROSTER #6/#12 ped a_f_y_eastsa_03 - thick build"),
    ("genhot", "Curvy-Thick", 1.00, "TYPES_ROSTER #6 ped a_f_y_genhot_01 - BBL visual rep"),
    ("vinewood", "Curvy-Thick", 1.02, "TYPES_ROSTER #2 adult-star build ped a_f_y_vinewood_01"),
    ("beach", "Curvy-Thick", 1.00, "TYPES_ROSTER #12 sexy-thick ped a_f_y_beach_01/02"),
    ("hipster", "Slim", 0.90, "TYPES_ROSTER #8 petite ped a_f_y_hipster_01"),
    ("yoga", "Slim", 0.92, "TYPES_ROSTER #8/#11 petite skinny ped a_f_y_yoga_01"),
    ("skater", "Slim", 0.90, "TYPES_ROSTER #8 petite ped a_f_y_skater_01"),
    ("stripper", "Slim", 1.00, "TYPES_ROSTER #1 stripper ped - fast, showy"),
]

TYPE_DIALS = {  # proxy dial centres per body type (Part 2 inputs)
    "Slim":          {"muscle": 0.35, "size": 0.30, "waist_small": 0.70, "fitness": 0.76},
    "Athletic-Buff": {"muscle": 0.78, "size": 0.50, "waist_small": 0.62, "fitness": 0.86},
    "Curvy-Thick":   {"muscle": 0.48, "size": 0.74, "waist_small": 0.58, "fitness": 0.60},
    "Heavy-Fat":     {"muscle": 0.42, "size": 0.90, "waist_small": 0.24, "fitness": 0.40},
}
TYPE_MASS = {"Slim": 30, "Athletic-Buff": 55, "Curvy-Thick": 65, "Heavy-Fat": 85}
TYPE_STAMINA = {"Slim": 80, "Athletic-Buff": 82, "Curvy-Thick": 74, "Heavy-Fat": 66}

# ------------------------------------------------------------- Overall
# Decision 3: Overall is a POSITION-WEIGHTED rollup of core + sport
# stats, never a plain average. These tables are mirrored 1:1 in
# league_stats.gd (LeagueStats.WEIGHTS) - keep them in sync; the
# stats_build_test cross-checks the GDScript against this script.

def _w(**kw):
    return kw

WEIGHTS = {
    "basketball": {
        "PG": _w(Mass=.02, Power=.02, Speed=.12, Agility=.14, Catch=.08, Tackle=.02, Grapple=.02, Stamina=.08,
                 Shot=.12, Handles=.22, Defense=.12, Rebound=.04),
        "SG": _w(Mass=.02, Power=.04, Speed=.12, Agility=.12, Catch=.08, Tackle=.02, Grapple=.02, Stamina=.08,
                 Shot=.20, Handles=.14, Defense=.12, Rebound=.04),
        "SF": _w(Mass=.06, Power=.08, Speed=.10, Agility=.10, Catch=.08, Tackle=.02, Grapple=.02, Stamina=.06,
                 Shot=.14, Handles=.10, Defense=.14, Rebound=.10),
        "PF": _w(Mass=.12, Power=.12, Speed=.06, Agility=.06, Catch=.06, Tackle=.04, Grapple=.04, Stamina=.05,
                 Shot=.08, Handles=.05, Defense=.14, Rebound=.18),
        "C":  _w(Mass=.14, Power=.13, Speed=.04, Agility=.04, Catch=.08, Tackle=.03, Grapple=.03, Stamina=.04,
                 Shot=.06, Handles=.03, Defense=.16, Rebound=.22),
    },
    "football": {
        "QB": _w(Mass=.04, Power=.06, Speed=.08, Agility=.10, Catch=.06, Tackle=.02, Grapple=.02, Stamina=.08,
                 Throw=.26, Route=.10, Block=.02, BreakTackle=.16),
        "RB": _w(Mass=.08, Power=.10, Speed=.16, Agility=.14, Catch=.08, Tackle=.02, Grapple=.03, Stamina=.08,
                 Throw=.01, Route=.06, Block=.04, BreakTackle=.20),
        "WR": _w(Mass=.02, Power=.03, Speed=.18, Agility=.14, Catch=.18, Tackle=.02, Grapple=.03, Stamina=.06,
                 Throw=.02, Route=.22, Block=.02, BreakTackle=.08),
        "TE": _w(Mass=.12, Power=.12, Speed=.06, Agility=.05, Catch=.14, Tackle=.03, Grapple=.04, Stamina=.05,
                 Throw=.01, Route=.10, Block=.16, BreakTackle=.12),
        "Line": _w(Mass=.18, Power=.18, Speed=.02, Agility=.01, Catch=.01, Tackle=.12, Grapple=.10, Stamina=.06,
                   Throw=.01, Route=.01, Block=.24, BreakTackle=.06),
    },
}

def _default_weights(sport):
    tabs = WEIGHTS[sport]
    keys = set()
    for t in tabs.values():
        keys.update(t.keys())
    out = {}
    for k in keys:
        out[k] = sum(t.get(k, 0.0) for t in tabs.values()) / len(tabs)
    s = sum(out.values())
    return {k: v / s for k, v in out.items()}

def overall(line, sport, pos_token):
    tabs = WEIGHTS[sport]
    w = tabs.get(pos_token) or _default_weights(sport)
    total = 0.0
    for k, wt in w.items():
        v = line["core"].get(k)
        if v is None:
            v = line[sport].get(k, 0)
        total += wt * v
    return int(round(total))  # Python round = half-even, matches LeagueStats

# ------------------------------------------------------------- helpers

def rng_for(name):
    seed = int(hashlib.sha256(name.encode("utf-8")).hexdigest()[:12], 16)
    return random.Random(seed)

def clamp(v, lo, hi):
    return max(lo, min(hi, int(round(v))))

def pos_token(pos_str, sport):
    s = (pos_str or "").strip()
    toks = {"basketball": ["PG", "SG", "SF", "PF", "C"],
            "football": ["QB", "RB", "WR", "TE", "Line"]}[sport]
    head = re.split(r"[\s(]", s)[0] if s else ""
    if head in toks:
        return head
    for t in toks:
        if s.startswith(t + " ") or s.startswith(t + "("):
            return t
    return "Flex"

def is_starter(pos_str):
    return "(starter)" in (pos_str or "")

def body_for(row):
    """(type, scale, dial pins, evidence) for a generated girl."""
    name = row["girl"]
    if name in OVERRIDES:
        t, sc, pins, ev = OVERRIDES[name]
        return t, sc, dict(pins), "override: " + ev
    hay = (name + " " + row.get("notes", "")).lower()
    for token, t, sc, ev in PED_MAP:
        if token in hay:
            return t, sc, {}, "stock ped: " + ev
    # Position prior - should not happen; the report flags every use.
    bb = pos_token(row.get("basketball_position", ""), "basketball")
    fb = pos_token(row.get("football_position", ""), "football")
    if bb in ("C", "PF") or fb == "Line":
        return "Curvy-Thick", 1.02, {}, "FALLBACK position prior (no body evidence on file)"
    if bb in ("PG", "SG"):
        return "Slim", 0.98, {}, "FALLBACK position prior (no body evidence on file)"
    return "Athletic-Buff", 1.00, {}, "FALLBACK position prior (no body evidence on file)"

def generate(row):
    name = row["girl"]
    rng = rng_for(name)
    btype, scale, pins, evidence = body_for(row)
    dials = {}
    for k, centre in TYPE_DIALS[btype].items():
        dials[k] = pins.get(k, max(0.02, min(0.98, centre + rng.uniform(-0.11, 0.11))))
    j = lambda a, b: rng.uniform(a, b)

    mass = clamp(TYPE_MASS[btype] + (scale - 1.0) * 90 + (dials["size"] - 0.5) * 36 + j(-3, 3), 15, 98)
    power = clamp(mass + (dials["muscle"] - 0.45) * 38 + (4 if btype == "Heavy-Fat" else 0) + j(-3, 3), 10, 98)
    speed = clamp(101 - mass * 0.50 + (scale - 1.0) * 22 + (3 if btype == "Slim" else 0) + j(-3, 3), 35, 97)
    if btype == "Heavy-Fat":
        speed = min(speed, 70)
    agility = clamp(speed - 3 + (dials["waist_small"] - 0.5) * 16
                    + (6 if scale <= 0.92 else 0) - (6 if mass >= 75 else 0) + j(-3, 3), 30, 98)
    bb = pos_token(row.get("basketball_position", ""), "basketball")
    fb = pos_token(row.get("football_position", ""), "football")
    role_catch = 7 if (bb in ("PG", "SG") or fb == "WR") else 5 if fb == "QB" else \
        3 if (bb == "SF" or fb == "TE") else -2 if (bb == "C" or fb == "Line") else 0
    catch = clamp(40 + (scale - 1.0) * 55 + mass * 0.16 + role_catch + j(-3, 3), 25, 95)
    tackle = clamp(0.55 * power + 0.35 * mass + 0.10 * agility + j(-2, 2), 10, 98)
    grapple = clamp(0.72 * power + 0.22 * mass + (dials["muscle"] - 0.5) * 10 + j(-3, 3), 10, 98)
    stamina = clamp(TYPE_STAMINA[btype] + (dials["fitness"] - 0.65) * 22 + j(-3, 3), 45, 95)
    core = {"Mass": mass, "Power": power, "Speed": speed, "Agility": agility,
            "Catch": catch, "Tackle": tackle, "Grapple": grapple, "Stamina": stamina}

    captain = 5 if "captain" in row.get("notes", "").lower() else 0
    shot = clamp(56 + {"PG": 12, "SG": 16, "SF": 9, "PF": 2, "C": -5}.get(bb, -2) + captain + j(-5, 5), 25, 97)
    handles = clamp(50 + {"PG": 24, "SG": 13, "SF": 6, "PF": -3, "C": -9}.get(bb, -2)
                    + (4 if fb == "QB" else 0) + captain + j(-5, 5), 25, 97)
    defense = clamp(0.62 * agility + (scale - 1.0) * 45 + 14 + j(-4, 4), 25, 97)
    rebound = clamp(0.72 * mass + (scale - 1.0) * 70 + {"C": 12, "PF": 8, "SF": 3}.get(bb, 0) + j(-4, 4), 25, 97)
    throw = clamp(44 + power * 0.14 + (26 if fb == "QB" else 6 if bb == "PG" else 0) + captain + j(-5, 5), 25, 97)
    route = clamp(0.5 * speed + 0.5 * agility + {"WR": 8, "RB": 4, "TE": 2}.get(fb, 0) + j(-4, 4), 25, 97)
    block = clamp(0.5 * mass + 0.5 * power + {"Line": 9, "TE": 6}.get(fb, 4 if bb in ("C", "PF") else 0) + j(-4, 4), 25, 97)
    balance = 30 + dials["waist_small"] * 30 + dials["size"] * 22
    breaktackle = clamp((mass + power + balance) / 3.0 + j(-3, 3), 25, 97)
    basketball = {"Shot": shot, "Handles": handles, "Defense": defense, "Rebound": rebound}
    football = {"Throw": throw, "Route": route, "Block": block, "BreakTackle": breaktackle}
    return btype, scale, dials, evidence, core, basketball, football

# Lead stats per role get extra Potential headroom (archetype fit).
LEAD_STATS = {"PG": ["Handles"], "SG": ["Shot"], "SF": ["Defense"], "PF": ["Rebound"],
              "C": ["Rebound", "Block"], "QB": ["Throw"], "RB": ["BreakTackle"],
              "WR": ["Route"], "TE": ["Block"], "Line": ["Block"]}

def potentials(core, basketball, football, bb, fb, rng):
    full = dict(core)
    full.update(basketball)
    full.update(football)
    pot = {}
    for k in PHYSICAL_CORE:
        # Decision 4: growth never moves these - but the ceiling is set
        # by body + archetype, not by today's number, so a Locker build
        # edit (the body-change surface) has a bounded window too.
        pot[k] = min(99, full[k] + 3 + rng.randint(0, 7))
    leads = set(LEAD_STATS.get(bb, []) + LEAD_STATS.get(fb, []))
    for k in TRAINABLE:
        head = 6 + rng.randint(0, 10) + (4 if k in leads else 0)
        pot[k] = min(99, full[k] + head)
    return pot

def make_line(row, core, basketball, football, pot, body, source):
    line = {
        "team": row["team"],
        "source": source,
        "body": body,
        "positions": {
            "basketball": pos_token(row.get("basketball_position", ""), "basketball"),
            "football": pos_token(row.get("football_position", ""), "football"),
            "basketball_starter": is_starter(row.get("basketball_position", "")),
            "football_starter": is_starter(row.get("football_position", "")),
        },
        "core": {k: core[k] for k in CORE},
        "basketball": {k: basketball[k] for k in BASKETBALL},
        "football": {k: football[k] for k in FOOTBALL},
        "potential": {k: pot[k] for k in CORE + BASKETBALL + FOOTBALL},
    }
    line["overall"] = {
        "basketball": overall(line, "basketball", line["positions"]["basketball"]),
        "football": overall(line, "football", line["positions"]["football"]),
    }
    return line

def infer_body_for_match1(name, core, lineup_scale):
    """The 36 keep their shipped lines; body meta is for the card and the
    report only. Type is read off the shipped Mass/Power shape (Part 2)."""
    mass, power = core["Mass"], core["Power"]
    if mass >= 75:
        btype = "Athletic-Buff" if power - mass >= 10 else "Heavy-Fat"
    elif mass >= 60:
        btype = "Athletic-Buff" if power - mass >= 10 else "Curvy-Thick"
    elif mass >= 40:
        btype = "Athletic-Buff" if power - mass >= 8 else "Slim"
    else:
        btype = "Slim"
    return {"type": btype, "height_scale": lineup_scale,
            "evidence": "shipped Match 1 line (STATS_SYSTEM.md formula, 2026-12-03); type read off the shipped Mass/Power shape"}

# ----------------------------------------------------------------- main

def main():
    roster = json.load(open(os.path.join(DATA, "roster.json")))
    stats_path = os.path.join(DATA, "stats.json")
    stats_doc = json.load(open(stats_path))
    shipped = stats_doc["girls"]
    m1 = json.load(open(os.path.join(HERE, "match_001_lines.json")))
    lineups = json.load(open(os.path.join(DATA, "..", "team_battle", "match_001_lineups.json")))
    lineup_scale = {}
    for t in lineups.get("teams", []):
        for g in t.get("rotation", []):
            lineup_scale[g["name"]] = float(g.get("height_scale", 1.0))

    # Preservation gate: wherever stats.json already carries a Match 1
    # girl, her entries must still agree with the vendored lines, or
    # nothing is written. (Idempotent: on a re-run stats.json already
    # holds the generated girls too - they are rebuilt from the lines
    # below and are not part of this gate.)
    for girl, sub in shipped.items():
        full = m1.get(girl)
        if full is None:
            continue
        for k, v in sub.items():
            if full[k] != v:
                print("FATAL: %s %s: stats.json=%s STAT_LINES=%s" % (girl, k, v, full[k]))
                return 1

    named = [r for r in roster if r["status"] != "GAP"]
    lines = {}
    fallbacks = []
    for row in named:
        name = row["girl"]
        bb = pos_token(row.get("basketball_position", ""), "basketball")
        fb = pos_token(row.get("football_position", ""), "football")
        rng = rng_for(name)
        if name in m1:
            f = m1[name]
            core = {k: f[k] for k in CORE}
            basketball = {k: f[k] for k in BASKETBALL}
            football = {k: f[k] for k in FOOTBALL}
            pot = potentials(core, basketball, football, bb, fb, rng)
            body = infer_body_for_match1(name, core, lineup_scale.get(name, 1.0))
            src = "match_001 - shipped line, preserved verbatim (STAT_LINES.md)"
            lines[name] = make_line(row, core, basketball, football, pot, body, src)
        else:
            btype, scale, dials, evidence, core, basketball, football = generate(row)
            if evidence.startswith("FALLBACK"):
                fallbacks.append(name)
            pot = potentials(core, basketball, football, bb, fb, rng)
            body = {"type": btype, "height_scale": scale,
                    "dials": {k: round(v, 3) for k, v in dials.items()},
                    "evidence": evidence}
            lines[name] = make_line(row, core, basketball, football, pot, body,
                                    "generated 2026-12-07 by league/stats/gen_stat_lines.py (STATS_SYSTEM.md Part 2)")

    if len(lines) != len(named):
        print("FATAL: %d lines for %d named girls" % (len(lines), len(named)))
        return 1

    # --- stat_lines.json -------------------------------------------------
    out = {
        "_about": "FULL stat lines for every named girl on the roster - "
                  "STATS_SYSTEM.md: the 8-stat core, the basketball set, "
                  "the football set, a Potential ceiling per stat "
                  "(decision 4) and a position-weighted Overall per sport "
                  "(decision 3). The 36 Match 1 lines are the shipped "
                  "lines verbatim; the rest are generated from each "
                  "girl's body + role by league/stats/gen_stat_lines.py "
                  "(deterministic, name-seeded). LeagueData loads this "
                  "file; growth (league/systems/growth.gd) and Locker "
                  "re-tunes layer on top, add-only - this file is the "
                  "shipped truth and is never rewritten at runtime.",
        "version": 1,
        "girls": lines,
    }
    with open(os.path.join(DATA, "stat_lines.json"), "w") as f:
        json.dump(out, f, indent=1)

    # --- stats.json extension (FiveM contact mirror, same format) -------
    # Rebuilt from the lines in roster order (deterministic, idempotent);
    # the 36 Match 1 entries are asserted identical to the shipped subset.
    new_girls = {}
    for row in named:
        name = row["girl"]
        ln = lines[name]
        new_girls[name] = {
            "Mass": ln["core"]["Mass"], "Power": ln["core"]["Power"],
            "Speed": ln["core"]["Speed"], "Agility": ln["core"]["Agility"],
            "Tackle": ln["core"]["Tackle"], "Grapple": ln["core"]["Grapple"],
            "BreakTackle": ln["football"]["BreakTackle"],
        }
    for girl in m1:
        want = {k: m1[girl][k] for k in
                ("Mass", "Power", "Speed", "Agility", "Tackle", "Grapple", "BreakTackle")}
        assert new_girls[girl] == want, "36-line preservation broke for " + girl
    stats_doc["girls"] = new_girls
    stats_doc["_extended_2026_12_07"] = (
        "Extended by league/stats/gen_stat_lines.py: the same 7-stat "
        "contact format, now covering every named girl on the roster "
        "(full cards in league/data/stat_lines.json). The original 36 "
        "Match 1 entries above are byte-identical to the shipped file.")
    with open(stats_path, "w") as f:
        json.dump(stats_doc, f, indent=1)

    # --- team_ratings.json (shipped-line snapshot) -----------------------
    def rollup(team_rows, sport):
        starters, bench = [], []
        for row in team_rows:
            ln = lines[row["girl"]]
            (starters if ln["positions"][sport + "_starter"] else bench).append(ln["overall"][sport])
        allv = starters + bench
        avg = lambda a: int(round(sum(a) / len(a))) if a else 0
        return {"starters": avg(starters), "bench": avg(bench), "overall": avg(allv),
                "n_starters": len(starters), "n_bench": len(bench)}
    teams = {}
    for row in named:
        teams.setdefault(row["team"], []).append(row)
    ratings = {"_about": "Team-rating rollups from the SHIPPED stat lines "
                         "(league/data/stat_lines.json): mean position-weighted "
                         "Overall of starters / bench / full squad per sport. "
                         "LeagueData.team_ratings() recomputes this live "
                         "(growth- and re-tune-aware); this file is the "
                         "snapshot the docs and the FiveM pack read.",
               "teams": {}}
    for team in sorted(teams):
        ratings["teams"][team] = {
            "girls": len(teams[team]),
            "basketball": rollup(teams[team], "basketball"),
            "football": rollup(teams[team], "football"),
        }
    with open(os.path.join(DATA, "team_ratings.json"), "w") as f:
        json.dump(ratings, f, indent=1)

    # --- STAT_LINES_GENERATED.md (the docs copy) --------------------------
    md = []
    md.append("# STAT LINES - FULL LEAGUE (generated 2026-12-07)")
    md.append("")
    md.append("Every named girl on the roster: her CURRENT ratings under "
              "STATS_SYSTEM.md (0-100, 50 = league average). The 36 Match 1 "
              "lines are the shipped lines verbatim (matches/match_001/"
              "STAT_LINES.md); the other 67 are generated from each girl's "
              "body + role by `league/stats/gen_stat_lines.py` - body type, "
              "height scale and the evidence for both are listed per girl, "
              "and the generator is deterministic (name-seeded), so this "
              "file reproduces exactly. Potential = her ceiling per stat "
              "(decision 4): Stamina and the sport lines grow toward "
              "theirs through play and drills (decision 6); the physical "
              "core never grows by reps - its smaller headroom is the "
              "Locker build-edit window, the body-change surface. "
              "Overall = the position-weighted rollup (decision 3).")
    md.append("")
    if fallbacks:
        md.append("**POSITION-PRIOR FALLBACKS (no body evidence on file - "
                  "needs a body ruling):** " + ", ".join(sorted(fallbacks)))
        md.append("")
    for team in sorted(teams):
        md.append("## " + team)
        md.append("")
        md.append("| Girl | Mass | Power | Speed | Agility | Catch/Hands | Tackle | Grapple | Stamina | OVR-BB | OVR-FB |")
        md.append("|---|---|---|---|---|---|---|---|---|---|---|")
        for row in teams[team]:
            ln = lines[row["girl"]]
            c = ln["core"]
            md.append("| %s | %d | %d | %d | %d | %d | %d | %d | %d | %d | %d |" % (
                row["girl"], c["Mass"], c["Power"], c["Speed"], c["Agility"],
                c["Catch"], c["Tackle"], c["Grapple"], c["Stamina"],
                ln["overall"]["basketball"], ln["overall"]["football"]))
        md.append("")
        md.append("| Girl | Shot | Handles | Defense | Rebound | Throw | Route | Block | Break-tackle |")
        md.append("|---|---|---|---|---|---|---|---|---|")
        for row in teams[team]:
            ln = lines[row["girl"]]
            b, f = ln["basketball"], ln["football"]
            md.append("| %s | %d | %d | %d | %d | %d | %d | %d | %d |" % (
                row["girl"], b["Shot"], b["Handles"], b["Defense"], b["Rebound"],
                f["Throw"], f["Route"], f["Block"], f["BreakTackle"]))
        md.append("")
        md.append("| Girl | Body | Scale | Evidence |")
        md.append("|---|---|---|---|")
        for row in teams[team]:
            ln = lines[row["girl"]]
            md.append("| %s | %s | %.2f | %s |" % (
                row["girl"], ln["body"]["type"], ln["body"]["height_scale"],
                ln["body"]["evidence"]))
        md.append("")
    with open(os.path.join(DATA, "STAT_LINES_GENERATED.md"), "w") as f:
        f.write("\n".join(md))

    print("stat lines: %d girls (%d preserved Match 1, %d generated)" % (
        len(lines), len(m1), len(lines) - len(m1)))
    print("fallbacks needing a body ruling:", fallbacks if fallbacks else "none")
    print("wrote stat_lines.json, stats.json (extended), team_ratings.json, STAT_LINES_GENERATED.md")
    return 0

if __name__ == "__main__":
    sys.exit(main())
