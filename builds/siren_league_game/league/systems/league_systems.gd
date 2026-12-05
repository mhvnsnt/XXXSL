class_name LeagueSystems
extends RefCounted
## Facade for the league-wide sports systems (league/systems/).
##
## One door for modes: per-sport config (scoring / ranks / venue / season
## format) from sports_systems.json, plus factories for the shared
## engines — LeagueSeason (standings + records + ladders), LeagueMedic
## (Wear & Tear + clearance), LeagueCoach (play-calling / subs /
## timeouts / morale). The announcer (LeagueAnnouncer) and cutscene
## player (LeagueCutscene) are Nodes; scenes create them and can hand
## the announcer to the cutscene player.
##
## Nothing here re-decides anything: formats live in the JSON, the stats
## core lives in STATS_SYSTEM.md, BJJ belts in BJJ_GI_SYSTEM.md.

const SYSTEMS_PATH: String = "res://league/systems/sports_systems.json"

var _cfg: Dictionary = {}


func _init() -> void:
	if FileAccess.file_exists(SYSTEMS_PATH):
		var parsed: Variant = JSON.parse_string(FileAccess.get_file_as_string(SYSTEMS_PATH))
		if parsed is Dictionary:
			_cfg = parsed


func sport_ids() -> Array:
	return (_cfg.get("sports", {}) as Dictionary).keys()


func sport(sport_id: String) -> Dictionary:
	return (_cfg.get("sports", {}) as Dictionary).get(sport_id, {})


func scoring(sport_id: String) -> Dictionary:
	return sport(sport_id).get("scoring", {})


func ranks(sport_id: String) -> Dictionary:
	return sport(sport_id).get("ranks", {})


func venue(sport_id: String) -> Dictionary:
	return sport(sport_id).get("venue", {})


func make_season(sport_id: String, team_ids: Array) -> LeagueSeason:
	var s := LeagueSeason.new()
	s.setup(sport_id, team_ids, sport(sport_id))
	return s


func make_medic() -> LeagueMedic:
	return LeagueMedic.new()


func make_coach(tendencies: Dictionary = {}) -> LeagueCoach:
	return LeagueCoach.new(tendencies)
