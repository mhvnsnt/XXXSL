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
var teams: Dictionary = {} # team name -> Array of roster rows (Dictionary)
var packages: Dictionary = {} # slug -> unified character package (Dictionary)
var morph_map: Dictionary = {} # slug -> region -> Array of dial entries
var morph_profiles: Dictionary = {} # slug -> morph bridge profile (role -> her own keys)
var morph_roles: Dictionary = {} # canonical role -> {group, label, about}
var morph_packs: Array = [] # shared preset packs (role -> value sets)
var custom_variants: Array = []
var custom_teams: Dictionary = {} # team name -> Array of girl names
var roster_overrides: Dictionary = {} # girl name -> team name
var attire_map: Dictionary = {} # slug -> {sets, pieces, missing} (Locker)
var locker_profiles: Dictionary = {} # slug -> Locker state (custom_locker.json)
var series_lock := false # STATS_SYSTEM decision 5: builds lock in a series
var pending_focus_slug := "" # screen-to-screen girl hand-off (Locker <-> Creation)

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
	var lk: Variant = _load_json_quiet(CUSTOM_LOCKER_PATH)
	if lk is Dictionary:
		locker_profiles = lk.get("girls", {})
		series_lock = bool(lk.get("series_lock", false))
	_rebuild_teams()
	print("LeagueData: roster=%d teams=%d stat_lines=%d packages=%d variants=%d custom_teams=%d attire_girls=%d locker_profiles=%d morph_profiles=%d morph_packs=%d" % [roster.size(), teams.size(), stats.size(), packages.size(), custom_variants.size(), custom_teams.size(), attire_map.size(), locker_profiles.size(), morph_profiles.size(), morph_packs.size()])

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
	return stats.get(girl_name, {})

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

## Her live core line: shipped package line with Locker re-tune overrides
## laid over it. This is the line every screen should read.
func effective_core(slug: String) -> Dictionary:
	var pkg := package_of(slug)
	var core: Dictionary = (pkg.get("stats", {}) as Dictionary).get("core", {})
	var out := core.duplicate()
	var overrides: Dictionary = locker_profile(slug).get("stat_overrides", {})
	for k in overrides.keys():
		out[k] = overrides[k]
	return out
