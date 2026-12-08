class_name LeagueStats
extends RefCounted
## The ONE stat core, as code (STATS_SYSTEM.md).
##
## Every mode reads a girl's numbers from here - the same 8-stat core,
## the same translation layer (Part 5), the same position-weighted
## Overall (decision 3), the same flavor display names (Part 4). No
## mode keeps a private ratings table: if a number is not derived by
## this file or stored in league/data/stat_lines.json, it does not
## exist. The Overall WEIGHTS below are mirrored 1:1 in the generator
## (league/stats/gen_stat_lines.py) - tests/stats_build_test.gd
## cross-checks the two against hand-computed Match 1 values.
##
## Display rule (boss, 2026-12-04): flavor name leads, plain meaning
## rides behind the slash - "THICCness / Mass". Overall and Potential
## keep their plain names on both sides.

const CORE_STATS: Array = ["Mass", "Power", "Speed", "Agility",
	"Catch", "Tackle", "Grapple", "Stamina"]
const BASKETBALL_STATS: Array = ["Shot", "Handles", "Defense", "Rebound"]
const FOOTBALL_STATS: Array = ["Throw", "Route", "Block", "BreakTackle"]
## Decision 4: physical core stats never grow by reps - they move only
## on a body change (a Locker build edit, bounded by their Potential).
## These are the lines growth and drills CAN move (Stamina is
## trainable the 2K way: earned in the gym, decision 6 + Part 1B).
const PHYSICAL_CORE: Array = ["Mass", "Power", "Speed", "Agility",
	"Catch", "Tackle", "Grapple"]
const TRAINABLE: Array = ["Stamina", "Shot", "Handles", "Defense",
	"Rebound", "Throw", "Route", "Block", "BreakTackle"]

const DISPLAY := {
	"Mass": "THICCness / Mass",
	"Power": "Truck / Power",
	"Speed": "Run / Speed",
	"Agility": "Shake / Agility",
	"Catch": "Mitts / Catch-Hands",
	"Tackle": "Wreck / Tackle",
	"Grapple": "Catch / Grapple",
	"Stamina": "Stamina / Stamina",
	"Shot": "Splash / Shot",
	"Handles": "Ankles / Handles",
	"Defense": "Clamps / Defense",
	"Rebound": "Boards / Rebound",
	"Throw": "Cannon / Throw",
	"Route": "Separation / Route",
	"Block": "Wall / Block",
	"BreakTackle": "Bulldoze / Break-tackle",
}

const WEIGHTS := {
	"basketball": {
		"PG": {"Mass": .02, "Power": .02, "Speed": .12, "Agility": .14, "Catch": .08, "Tackle": .02, "Grapple": .02, "Stamina": .08,
			"Shot": .12, "Handles": .22, "Defense": .12, "Rebound": .04},
		"SG": {"Mass": .02, "Power": .04, "Speed": .12, "Agility": .12, "Catch": .08, "Tackle": .02, "Grapple": .02, "Stamina": .08,
			"Shot": .20, "Handles": .14, "Defense": .12, "Rebound": .04},
		"SF": {"Mass": .06, "Power": .08, "Speed": .10, "Agility": .10, "Catch": .08, "Tackle": .02, "Grapple": .02, "Stamina": .06,
			"Shot": .14, "Handles": .10, "Defense": .14, "Rebound": .10},
		"PF": {"Mass": .12, "Power": .12, "Speed": .06, "Agility": .06, "Catch": .06, "Tackle": .04, "Grapple": .04, "Stamina": .05,
			"Shot": .08, "Handles": .05, "Defense": .14, "Rebound": .18},
		"C": {"Mass": .14, "Power": .13, "Speed": .04, "Agility": .04, "Catch": .08, "Tackle": .03, "Grapple": .03, "Stamina": .04,
			"Shot": .06, "Handles": .03, "Defense": .16, "Rebound": .22},
	},
	"football": {
		"QB": {"Mass": .04, "Power": .06, "Speed": .08, "Agility": .10, "Catch": .06, "Tackle": .02, "Grapple": .02, "Stamina": .08,
			"Throw": .26, "Route": .10, "Block": .02, "BreakTackle": .16},
		"RB": {"Mass": .08, "Power": .10, "Speed": .16, "Agility": .14, "Catch": .08, "Tackle": .02, "Grapple": .03, "Stamina": .08,
			"Throw": .01, "Route": .06, "Block": .04, "BreakTackle": .20},
		"WR": {"Mass": .02, "Power": .03, "Speed": .18, "Agility": .14, "Catch": .18, "Tackle": .02, "Grapple": .03, "Stamina": .06,
			"Throw": .02, "Route": .22, "Block": .02, "BreakTackle": .08},
		"TE": {"Mass": .12, "Power": .12, "Speed": .06, "Agility": .05, "Catch": .14, "Tackle": .03, "Grapple": .04, "Stamina": .05,
			"Throw": .01, "Route": .10, "Block": .16, "BreakTackle": .12},
		"Line": {"Mass": .18, "Power": .18, "Speed": .02, "Agility": .01, "Catch": .01, "Tackle": .12, "Grapple": .10, "Stamina": .06,
			"Throw": .01, "Route": .01, "Block": .24, "BreakTackle": .06},
	},
}

static func display_name(stat: String) -> String:
	return String(DISPLAY.get(stat, stat))

static func pyround(x: float) -> int:
	# Python round() is half-even; the generator and build_packages.py
	# both speak it, so the GDScript side matches it exactly.
	var f := floorf(x)
	var d := x - f
	if d < 0.5:
		return int(f)
	if d > 0.5:
		return int(f) + 1
	return int(f) if int(f) % 2 == 0 else int(f) + 1

## Any one stat off a full line, whichever set it lives in.
static func stat_of(line: Dictionary, stat: String) -> int:
	for section in ["core", "basketball", "football"]:
		var sec: Dictionary = line.get(section, {})
		if sec.has(stat):
			return int(sec[stat])
	return 0

static func has_stat(line: Dictionary, stat: String) -> bool:
	for section in ["core", "basketball", "football"]:
		if (line.get(section, {}) as Dictionary).has(stat):
			return true
	return false

## The 16 stored stats as one flat card.
static func full_card(line: Dictionary) -> Dictionary:
	var out := {}
	for section in ["core", "basketball", "football"]:
		var sec: Dictionary = line.get(section, {})
		for k in sec.keys():
			out[k] = int(sec[k])
	return out

static func weights_for(sport: String, pos_token: String) -> Dictionary:
	var tabs: Dictionary = WEIGHTS.get(sport, {})
	if tabs.has(pos_token):
		return tabs[pos_token]
	# Flex / bench / rotation girls: the mean of the position tables,
	# normalised - the same fallback the generator uses.
	var keys := {}
	for t in tabs.values():
		for k in (t as Dictionary).keys():
			keys[k] = true
	var out := {}
	var total := 0.0
	for k in keys.keys():
		var s := 0.0
		for t in tabs.values():
			s += float((t as Dictionary).get(k, 0.0))
		out[k] = s / tabs.size()
		total += out[k]
	for k in out.keys():
		out[k] = float(out[k]) / total
	return out

## Decision 3: Overall is a POSITION-WEIGHTED rollup of core + the
## sport's own set - never a plain average.
static func overall(line: Dictionary, sport: String, pos_token: String) -> int:
	var w := weights_for(sport, pos_token)
	var total := 0.0
	for k in w.keys():
		total += float(w[k]) * stat_of(line, String(k))
	return pyround(total)

static func refresh_overalls(line: Dictionary) -> Dictionary:
	var pos: Dictionary = line.get("positions", {})
	var ov: Dictionary = line.get("overall", {})
	ov["basketball"] = overall(line, "basketball", String(pos.get("basketball", "Flex")))
	ov["football"] = overall(line, "football", String(pos.get("football", "Flex")))
	line["overall"] = ov
	return line

## Part 5 translation layer - fighting reads the core most directly and
## converts to the 3d-fighter's raw numbers at the door (decision 8).
static func derive_fighting(core: Dictionary) -> Dictionary:
	var out := {}
	if core.has("Mass"):
		out["health_pool"] = pyround(850.0 + float(core["Mass"]) * 2.5)
		out["weight"] = 0.5 + float(core["Mass"]) / 100.0 * 0.8
	if core.has("Power") and core.has("Agility"):
		out["Pitch / Strike"] = pyround((float(core["Power"]) + float(core["Agility"])) / 2.0)
	if core.has("Power"):
		out["throw_damage"] = pyround(float(core["Power"]) * 1.6)
	if core.has("Grapple"):
		out["Catch / Grapple"] = int(core["Grapple"])
	return out

## Part 5 translation layer - soccer (EA FC's six families read off our
## core; the skill input is her stored basketball skill line, the
## Handles/Shot idea at her feet, exactly as Part 5 words it).
static func derive_soccer(line: Dictionary) -> Dictionary:
	var core: Dictionary = line.get("core", {})
	var out := {}
	if core.has("Speed") and core.has("Agility"):
		out["Pace"] = pyround((float(core["Speed"]) + float(core["Agility"])) / 2.0)
		out["Dribbling"] = pyround((float(core["Agility"]) + stat_of(line, "Handles")) / 2.0)
	if core.has("Power"):
		out["Finish"] = pyround((float(core["Power"]) + stat_of(line, "Shot")) / 2.0)
	out["Passing"] = pyround((stat_of(line, "Handles") + float(core.get("Agility", 0))) / 2.0)
	if core.has("Tackle") and core.has("Agility"):
		out["Defending"] = pyround((float(core["Tackle"]) + float(core["Agility"])) / 2.0)
	if core.has("Mass") and core.has("Power") and core.has("Stamina"):
		out["Physical"] = pyround((float(core["Mass"]) + float(core["Power"]) + float(core["Stamina"])) / 3.0)
	return out
