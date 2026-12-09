extends Node
## Siren League shared data layer (autoload "LeagueData").
## Loads the league's own roster + stat lines at boot. This is Layer B of the
## Chimera build: the same roster.json / stats.json the FiveM pack reads,
## poured into this host. Every menu, lobby and mode reads from here.
##
## Creation Suite extension (2026-12-04): the same autoload now also loads the
## unified character packages (league/data/character_packages.json + the morph
## map) and the player's custom layer - custom variants, custom teams and
## roster overrides. The custom layer is ADD-ONLY: shipped roster/stats files
## are never rewritten; creation saves land in league/data/custom_*.json and
## are merged on top at boot.

var roster: Array = []
var stats: Dictionary = {}
var stat_lines: Dictionary = {} # girl name -> full stat line (stat_lines.json)
var growth_profiles: Dictionary = {} # girl name -> growth state (custom_growth.json)
var growth_season := 1
var medic: LeagueMedic = null # shared Wear & Tear book for growth/drills
var _slug_by_league_name: Dictionary = {} # package identity.league_name -> slug
var teams: Dictionary = {} # team name -> Array of roster rows (Dictionary)
var packages: Dictionary = {} # slug -> unified character package (Dictionary)
var morph_map: Dictionary = {} # slug -> region -> Array of dial entries
var morph_profiles: Dictionary = {} # slug -> morph bridge profile (role -> her own keys)
var morph_roles: Dictionary = {} # canonical role -> {group, label, about}
var morph_packs: Array = [] # shared preset packs (role -> value sets)
var components: Array = [] # swappable component packs (league/data/components.json)
var component_applications: Array = [] # recorded per-girl component dial settings (physique lock)
var parts_catalogue: Array = [] # every labeled part (league/data/parts_catalogue.json): attire pieces + components + hard gear, filed by taxonomy slot
var parts_by_slot: Dictionary = {} # taxonomy slot -> Array of part ids (parts_catalogue.json by_slot)
var parts_by_sport: Dictionary = {} # sport tag -> Array of part ids (parts_catalogue.json by_sport): football/basketball/soccer/swimming/golf/fighting/cycling + all_sport/casual meta tags
var custom_variants: Array = []
var custom_teams: Dictionary = {} # team name -> Array of girl names
var roster_overrides: Dictionary = {} # girl name -> team name
var attire_map: Dictionary = {} # slug -> {sets, pieces, missing} (Locker)
var attire_files: Dictionary = {} # slug -> per-girl attire file (league/data/attires/<slug>.json): piece library + reskins
var attire_file_by_girl: Dictionary = {} # girl display name -> attire file (slug bridge: the attire lane's slugs differ from package slugs, e.g. laura vs laura_matsuda)
var locker_profiles: Dictionary = {} # slug -> Locker state (custom_locker.json)
var series_lock := false # STATS_SYSTEM decision 5: builds lock in a series
var pending_focus_slug := "" # screen-to-screen girl hand-off (Locker <-> Creation)

const STAT_LINES_PATH := "res://league/data/stat_lines.json"
const CUSTOM_GROWTH_PATH := "res://league/data/custom_growth.json"
const CUSTOM_VARIANTS_PATH := "res://league/data/custom_variants.json"
const CUSTOM_TEAMS_PATH := "res://league/data/custom_teams.json"
const CUSTOM_OVERRIDES_PATH := "res://league/data/custom_roster_overrides.json"
const ATTIRE_MAP_PATH := "res://league/data/attire_map.json"
const CUSTOM_LOCKER_PATH := "res://league/data/custom_locker.json"

func _ready() -> void:
	roster = _load_json_array("res://league/data/roster.json")
	var s: Variant = _load_json("res://league/data/stats.json")
	if s is Dictionary:
		stats = s.get("girls", {})
	var pk: Variant = _load_json("res://league/data/character_packages.json")
	if pk is Dictionary:
		for girl in pk.get("girls", []):
			if girl is Dictionary and girl.has("slug"):
				packages[String(girl["slug"])] = girl
				var league_name := String((girl.get("identity", {}) as Dictionary).get("league_name", ""))
				if league_name != "":
					_slug_by_league_name[league_name] = String(girl["slug"])
	var sl: Variant = _load_json_quiet(STAT_LINES_PATH)
	if sl is Dictionary:
		stat_lines = sl.get("girls", {})
	var gr: Variant = _load_json_quiet(CUSTOM_GROWTH_PATH)
	if gr is Dictionary:
		growth_profiles = gr.get("girls", {})
		growth_season = int(gr.get("season", 1))
	medic = LeagueMedic.new()
	var mm: Variant = _load_json("res://league/data/morph_map.json")
	if mm is Dictionary:
		morph_map = mm
	var mp: Variant = _load_json_quiet("res://league/data/morph_profiles.json")
	if mp is Dictionary:
		morph_profiles = mp.get("girls", {})
	var mr: Variant = _load_json_quiet("res://league/data/morph_roles.json")
	if mr is Dictionary:
		morph_roles = mr.get("roles", {})
	var mpacks: Variant = _load_json_quiet("res://league/data/morph_packs.json")
	if mpacks is Dictionary:
		morph_packs = mpacks.get("packs", [])
	var comp: Variant = _load_json_quiet("res://league/data/components.json")
	if comp is Dictionary:
		components = comp.get("components", [])
		component_applications = comp.get("applications", [])
	var pc: Variant = _load_json_quiet("res://league/data/parts_catalogue.json")
	if pc is Dictionary:
		parts_catalogue = pc.get("parts", [])
		parts_by_slot = pc.get("by_slot", {})
		parts_by_sport = pc.get("by_sport", {})
	custom_variants = _load_json_array_quiet(CUSTOM_VARIANTS_PATH)
	var ct: Variant = _load_json_quiet(CUSTOM_TEAMS_PATH)
	if ct is Dictionary:
		custom_teams = ct
	var ro: Variant = _load_json_quiet(CUSTOM_OVERRIDES_PATH)
	if ro is Dictionary:
		roster_overrides = ro
	var am: Variant = _load_json_quiet(ATTIRE_MAP_PATH)
	if am is Dictionary:
		attire_map = am.get("girls", {})
	# Per-girl attire files (attire lane's feed): piece library with the
	# original/reskin split. Loaded via the index so the Locker can show
	# reskin variants next to the GLB-derived attire map.
	var aidx: Variant = _load_json_quiet("res://league/data/attires/index.json")
	if aidx is Dictionary:
		for entry_v in (aidx.get("girls", []) as Array):
			var slug := String((entry_v as Dictionary).get("slug", ""))
			if slug == "":
				continue
			var af: Variant = _load_json_quiet("res://league/data/attires/%s.json" % slug)
			if af is Dictionary:
				attire_files[slug] = af
				var gname := String((af as Dictionary).get("girl", ""))
				if gname != "":
					attire_file_by_girl[gname] = af
	var lk: Variant = _load_json_quiet(CUSTOM_LOCKER_PATH)
	if lk is Dictionary:
		locker_profiles = lk.get("girls", {})
		series_lock = bool(lk.get("series_lock", false))
	_rebuild_teams()
	print("LeagueData: roster=%d teams=%d stat_lines=%d contact_lines=%d packages=%d variants=%d custom_teams=%d attire_girls=%d locker_profiles=%d growth_profiles=%d morph_profiles=%d morph_packs=%d components=%d attire_files=%d parts=%d" % [roster.size(), teams.size(), stat_lines.size(), stats.size(), packages.size(), custom_variants.size(), custom_teams.size(), attire_map.size(), locker_profiles.size(), growth_profiles.size(), morph_profiles.size(), morph_packs.size(), components.size(), attire_files.size(), parts_catalogue.size()])

func _rebuild_teams() -> void:
	teams.clear()
	for row in roster:
		if row is Dictionary:
			var girl := String(row.get("girl", ""))
			var t := String(roster_overrides.get(girl, row.get("team", "?")))
			if not teams.has(t):
				teams[t] = []
			teams[t].append(row)
	for team_name in custom_teams:
		if not teams.has(team_name):
			teams[team_name] = []
		for girl_name in custom_teams[team_name]:
			var row := find_girl(String(girl_name))
			if row.is_empty():
				row = {"girl": String(girl_name), "team": team_name, "status": "CUSTOM"}
			teams[team_name].append(row)

func _load_json(path: String) -> Variant:
	if not FileAccess.file_exists(path):
		push_error("LeagueData: missing " + path)
		return null
	var text := FileAccess.get_file_as_string(path)
	var parsed: Variant = JSON.parse_string(text)
	if parsed == null:
		push_error("LeagueData: failed to parse " + path)
	return parsed

func _load_json_quiet(path: String) -> Variant:
	if not FileAccess.file_exists(path):
		return null
	return JSON.parse_string(FileAccess.get_file_as_string(path))

func _load_json_array(path: String) -> Array:
	var v: Variant = _load_json(path)
	return v if v is Array else []

func _load_json_array_quiet(path: String) -> Array:
	var v: Variant = _load_json_quiet(path)
	return v if v is Array else []

func _save_json(path: String, value: Variant) -> bool:
	var f := FileAccess.open(path, FileAccess.WRITE)
	if f == null:
		push_error("LeagueData: cannot write " + path)
		return false
	f.store_string(JSON.stringify(value, "\t"))
	f.close()
	return true

func team_names() -> Array:
	var names := teams.keys()
	names.sort()
	return names

func girls_of(team: String) -> Array:
	return teams.get(team, [])

func girl_stats(girl_name: String) -> Dictionary:
	# The contact line every mode judges from: her effective 8-stat core
	# (STATS_SYSTEM.md - one core, every sport). Falls back to the
	# FiveM-mirror subset in stats.json, then to nothing (callers apply
	# their own league-average policy, as league_contact does).
	return contact_line(girl_name)

## --- Full stat lines (league/data/stat_lines.json) -------------------
## The shipped full card per girl: core 8 + basketball set + football
## set + Potential ceilings + per-sport Overalls. Growth and Locker
## re-tunes layer on top (add-only) in effective_stat_line().

func stat_line(girl_name: String) -> Dictionary:
	return stat_lines.get(girl_name, {})

func growth_state(girl_name: String) -> Dictionary:
	var p: Dictionary = growth_profiles.get(girl_name, {})
	if p.is_empty():
		p = LeagueGrowth.blank_state()
		growth_profiles[girl_name] = p
	return p

func _save_growth() -> bool:
	return _save_json(CUSTOM_GROWTH_PATH,
		{"season": growth_season, "girls": growth_profiles})

## Her LIVE full card: shipped line, growth-grown ratings laid over it,
## then her Locker re-tune overrides (package girls), Overalls
## recomputed from the result. This is the card every screen and mode
## should read.
func effective_stat_line(girl_name: String) -> Dictionary:
	var shipped := stat_line(girl_name)
	if shipped.is_empty():
		return {}
	var line: Dictionary = shipped.duplicate(true)
	var state := growth_state(girl_name)
	var ratings: Dictionary = state.get("ratings", {})
	for stat in ratings.keys():
		for section in ["core", "basketball", "football"]:
			if (line.get(section, {}) as Dictionary).has(stat):
				line[section][stat] = int(ratings[stat])
	var slug := String(_slug_by_league_name.get(girl_name, ""))
	if slug != "":
		var overrides: Dictionary = locker_profile(slug).get("stat_overrides", {})
		for k in overrides.keys():
			if (line.get("core", {}) as Dictionary).has(k):
				line["core"][k] = int(overrides[k])
	return LeagueStats.refresh_overalls(line)

## Her effective Potential ceiling for one stat (growth-aware: includes
## cap-breaker steps). 100 when she has no line on file.
func effective_ceiling(girl_name: String, stat: String) -> int:
	var line := stat_line(girl_name)
	if line.is_empty():
		return 100
	return LeagueGrowth.ceiling(line, growth_state(girl_name), stat)

## The 8-stat core of her effective line ({} when she has no line).
func contact_line(girl_name: String) -> Dictionary:
	var line := effective_stat_line(girl_name)
	if not line.is_empty():
		var out := (line.get("core", {}) as Dictionary).duplicate()
		# Seam fix (Route Battle completion pass, flagged for the stats
		# job): the contact judge (LeagueContest, parity with the FiveM
		# league_contact test) reads BreakTackle off this line, but the
		# new stat model files BreakTackle under the football set, so
		# the core-only line silently fed it 0 and broke all 9 parity
		# cases in team_battle_test. A contact line carries the contact
		# stats: fold BreakTackle in from her football set, same value
		# her shipped line always had.
		if not out.has("BreakTackle"):
			var fb: Dictionary = line.get("football", {})
			if fb.has("BreakTackle"):
				out["BreakTackle"] = fb["BreakTackle"]
		return out
	return (stats.get(girl_name, {}) as Dictionary).duplicate()

## {girl name: 8-stat core} for every girl with a line - the dict the
## match modes consume (TeamMatch takes this in its constructor).
func contact_stats() -> Dictionary:
	var out := {}
	for girl_name in stat_lines.keys():
		out[girl_name] = contact_line(String(girl_name))
	for girl_name in stats.keys():
		if not out.has(girl_name):
			out[girl_name] = (stats[girl_name] as Dictionary).duplicate()
	return out

## Team-rating rollups (decision 3's Overall, read at team level):
## mean Overall of starters / bench / full squad per sport, from the
## girls' EFFECTIVE lines - growth and re-tunes move the team number.
func team_ratings(team_name: String) -> Dictionary:
	var rows := girls_of(team_name)
	var out := {"girls": rows.size()}
	for sport in ["basketball", "football"]:
		var starters: Array = []
		var bench: Array = []
		for row in rows:
			var line := effective_stat_line(String((row as Dictionary).get("girl", "")))
			if line.is_empty():
				continue
			var pos: Dictionary = line.get("positions", {})
			var ov := int((line.get("overall", {}) as Dictionary).get(sport, 0))
			if bool(pos.get(sport + "_starter", false)):
				starters.append(ov)
			else:
				bench.append(ov)
		var all: Array = starters + bench
		out[sport] = {
			"starters": _mean_round(starters), "bench": _mean_round(bench),
			"overall": _mean_round(all),
			"n_starters": starters.size(), "n_bench": bench.size(),
		}
	return out

func _mean_round(values: Array) -> int:
	if values.is_empty():
		return 0
	var total := 0
	for v in values:
		total += int(v)
	return LeagueStats.pyround(float(total) / values.size())

## --- Growth as play (decisions 4 + 6 + 7) -----------------------------
## Modes report what a girl DID; LeagueGrowth turns it into XP and
## bounded growth; the medic prices her fatigue into the learning.

func _medic_for(girl_name: String) -> LeagueMedic:
	if medic == null:
		medic = LeagueMedic.new()
	if not medic.has_girl(girl_name):
		var line := effective_stat_line(girl_name)
		medic.register_girl(girl_name,
			LeagueStats.stat_of(line, "Stamina") if not line.is_empty() else 70)
	return medic

## Record one girl's match performance. perf: {reps, scores, breaks,
## stops, catches, crowd} (LeagueGrowth.MATCH_XP). Also settles her
## cap-breaker check. Returns {grew, cap_break} and saves.
func record_match_growth(girl_name: String, perf: Dictionary) -> Dictionary:
	var line := stat_line(girl_name)
	if line.is_empty():
		return {"grew": {}, "cap_break": ""}
	var med := _medic_for(girl_name)
	var state := growth_state(girl_name)
	var grew := LeagueGrowth.award_match_xp(state, line, perf,
		med.performance_scale(girl_name))
	var broken := LeagueGrowth.maybe_cap_break(state, line, perf)
	growth_profiles[girl_name] = state
	_save_growth()
	return {"grew": grew, "cap_break": broken}

## Run one drill session for a girl (LeagueGrowth.DRILLS ids). The
## shared medic gates and prices it. Returns LeagueGrowth's result
## dict and saves on success.
func run_drill(girl_name: String, drill_id: String) -> Dictionary:
	var line := stat_line(girl_name)
	if line.is_empty():
		return {"ok": false, "reason": "no stat line on file", "grew": {}, "xp": {}}
	var drill := LeagueGrowth.drill_by_id(drill_id)
	if drill.is_empty():
		return {"ok": false, "reason": "no such drill", "grew": {}, "xp": {}}
	var med := _medic_for(girl_name)
	var state := growth_state(girl_name)
	var result := LeagueGrowth.run_drill(state, line, drill, med, girl_name)
	if bool(result.get("ok", false)):
		growth_profiles[girl_name] = state
		_save_growth()
	return result

func find_girl(girl_name: String) -> Dictionary:
	for row in roster:
		if row is Dictionary and String(row.get("girl", "")) == girl_name:
			return row
	return {}

func package_of(slug: String) -> Dictionary:
	return packages.get(slug, {})

func package_slugs() -> Array:
	var slugs := packages.keys()
	slugs.sort()
	return slugs

func morph_profile(slug: String) -> Dictionary:
	return morph_profiles.get(slug, {})

func morph_pack(pack_id: String) -> Dictionary:
	for p in morph_packs:
		if p is Dictionary and String(p.get("id", "")) == pack_id:
			return p
	return {}

func effective_team(girl_name: String) -> String:
	if roster_overrides.has(girl_name):
		return String(roster_overrides[girl_name])
	var row := find_girl(girl_name)
	if not row.is_empty():
		return String(row.get("team", ""))
	for team_name in custom_teams:
		if (custom_teams[team_name] as Array).has(girl_name):
			return team_name
	return ""

## --- Creation Suite saves (add-only: these only ever touch custom_*.json) ---

func save_custom_variant(variant: Dictionary) -> bool:
	custom_variants.append(variant)
	if _save_json(CUSTOM_VARIANTS_PATH, custom_variants):
		return true
	custom_variants.pop_back()
	return false

func save_custom_team(team_name: String, members: Array) -> bool:
	var had := custom_teams.has(team_name)
	var old: Variant = custom_teams.get(team_name)
	custom_teams[team_name] = members.duplicate()
	if _save_json(CUSTOM_TEAMS_PATH, custom_teams):
		_rebuild_teams()
		return true
	if had:
		custom_teams[team_name] = old
	else:
		custom_teams.erase(team_name)
	return false

func save_roster_override(girl_name: String, team_name: String) -> bool:
	var had := roster_overrides.has(girl_name)
	var old: Variant = roster_overrides.get(girl_name)
	roster_overrides[girl_name] = team_name
	if _save_json(CUSTOM_OVERRIDES_PATH, roster_overrides):
		_rebuild_teams()
		return true
	if had:
		roster_overrides[girl_name] = old
	else:
		roster_overrides.erase(girl_name)
	return false

## --- Locker state (add-only: only ever touches custom_locker.json) ---
## One profile per girl: her re-tuned stat overrides (STATS_SYSTEM decision
## 5: free in the Locker, locked in a series), her current piece states
## across the three attire systems, and her saved full outfits
## (ATTIRE_SYSTEM.md). Shipped packages are never rewritten.

func attire_of(slug: String) -> Dictionary:
	return attire_map.get(slug, {})

## The per-girl attire file (piece library + reskin variants), or {}
## when the attire lane has not built one for her yet. Falls back to
## the girl-name bridge when the caller's slug is a package slug.
func attire_file_of(slug: String) -> Dictionary:
	if attire_files.has(slug):
		return attire_files[slug]
	var pkg: Dictionary = packages.get(slug, {})
	var league_name := String((pkg.get("identity", {}) as Dictionary).get("league_name", ""))
	if league_name != "" and attire_file_by_girl.has(league_name):
		return attire_file_by_girl[league_name]
	return {}

## Recorded component applications for one girl (slug), from
## components.json — the physique-lock record the menus read.
func component_applications_for(slug: String) -> Array:
	var out: Array = []
	for app_v in component_applications:
		if String((app_v as Dictionary).get("girl", "")) == slug:
			out.append(app_v)
	return out

## One component pack by id, or {}.
func component_by_id(component_id: String) -> Dictionary:
	for c_v in components:
		if String((c_v as Dictionary).get("id", "")) == component_id:
			return c_v
	return {}

## One catalogue part by id ("attire:<slug>:<piece_id>",
## "component:<id>", "cgt-..."), or {}.
func part_by_id(part_id: String) -> Dictionary:
	for p_v in parts_catalogue:
		if String((p_v as Dictionary).get("id", "")) == part_id:
			return p_v
	return {}

## All catalogue parts filed under one taxonomy slot
## (docs/PARTS_TAXONOMY.md slot keys, e.g. "helmets", "knee_pads").
func parts_in_slot(slot: String) -> Array:
	var out: Array = []
	for p_v in parts_catalogue:
		if String((p_v as Dictionary).get("slot", "")) == slot:
			out.append(p_v)
	return out

## All catalogue parts carrying one sport tag (parts_catalogue.json
## sport layer: the SPORTS families plus the all_sport / casual meta
## tags). This is the filter the uniform-selection and customization
## menus use per sport (docs/CUSTOMIZATION_MENUS.md).
func parts_in_sport(sport: String) -> Array:
	var out: Array = []
	for p_v in parts_catalogue:
		if ((p_v as Dictionary).get("sports", []) as Array).has(sport):
			out.append(p_v)
	return out

## The parts that are one sport's correct BASE gear
## (sport_default_for contains the sport). Strict by the user's rule:
## each sport has its own base gear and a cross-sport piece is never
## the base — e.g. the cycling helmet defaults cycling only, never
## football. Uniform selection applies these first, then the team kit.
func parts_default_for_sport(sport: String) -> Array:
	var out: Array = []
	for p_v in parts_catalogue:
		if ((p_v as Dictionary).get("sport_default_for", []) as Array).has(sport):
			out.append(p_v)
	return out

## All catalogue parts fitted to one girl: her own attire pieces plus
## any recorded cross-girl fits (e.g. proof-fitted hard gear).
func parts_for_girl(slug: String) -> Array:
	var out: Array = []
	for p_v in parts_catalogue:
		if ((p_v as Dictionary).get("fitted_bodies", []) as Array).has(slug):
			out.append(p_v)
	return out

func locker_profile(slug: String) -> Dictionary:
	var p: Dictionary = locker_profiles.get(slug, {})
	if p.is_empty():
		p = {"stat_overrides": {}, "current": {}, "outfits": []}
		locker_profiles[slug] = p
	return p

func _save_locker() -> bool:
	return _save_json(CUSTOM_LOCKER_PATH,
		{"series_lock": series_lock, "girls": locker_profiles})

func save_locker_profile(slug: String) -> bool:
	return _save_locker()

func save_locker_stats(slug: String, overrides: Dictionary) -> bool:
	var p := locker_profile(slug)
	var old: Variant = p.get("stat_overrides", {})
	p["stat_overrides"] = overrides.duplicate()
	if _save_locker():
		return true
	p["stat_overrides"] = old
	return false

func save_locker_current(slug: String, pieces: Dictionary) -> bool:
	var p := locker_profile(slug)
	var old: Variant = p.get("current", {})
	p["current"] = pieces.duplicate()
	if _save_locker():
		return true
	p["current"] = old
	return false

func save_locker_outfit(slug: String, outfit_name: String, pieces: Dictionary) -> bool:
	var p := locker_profile(slug)
	var outfits: Array = p.get("outfits", [])
	var old: Array = outfits.duplicate()
	var entry := {"name": outfit_name, "pieces": pieces.duplicate()}
	var replaced := false
	for i in outfits.size():
		if String((outfits[i] as Dictionary).get("name", "")) == outfit_name:
			outfits[i] = entry
			replaced = true
	if not replaced:
		outfits.append(entry)
	p["outfits"] = outfits
	if _save_locker():
		return true
	p["outfits"] = old
	return false

func delete_locker_outfit(slug: String, outfit_name: String) -> bool:
	var p := locker_profile(slug)
	var outfits: Array = p.get("outfits", [])
	var old: Array = outfits.duplicate()
	var kept: Array = []
	for o in outfits:
		if String((o as Dictionary).get("name", "")) != outfit_name:
			kept.append(o)
	p["outfits"] = kept
	if _save_locker():
		return true
	p["outfits"] = old
	return false

## Her live core line: the shipped FULL stat line's core (league/data/
## stat_lines.json - the one core for every girl, package or not) with
## Locker re-tune overrides laid over it. Falls back to the package's
## own core for a girl with no stat line on file. This is the line
## every screen should read.
func effective_core(slug: String) -> Dictionary:
	var pkg := package_of(slug)
	var league_name := String((pkg.get("identity", {}) as Dictionary).get("league_name", ""))
	var line := effective_stat_line(league_name) if league_name != "" else {}
	var out: Dictionary
	if not line.is_empty():
		out = (line.get("core", {}) as Dictionary).duplicate()
	else:
		out = ((pkg.get("stats", {}) as Dictionary).get("core", {}) as Dictionary).duplicate()
	var overrides: Dictionary = locker_profile(slug).get("stat_overrides", {})
	for k in overrides.keys():
		out[k] = overrides[k]
	return out
