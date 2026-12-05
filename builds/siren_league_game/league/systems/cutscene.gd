class_name LeagueCutscene
extends Node
## Cutscene sequencer: intro face-offs, victory celebrations, KO beats,
## and rank-up / belt moments — assembled from clips that already exist
## on the animation shelf and the announcer, never hand-animated.
##
## The calling scene owns the cameras and the models; this node owns the
## ORDER and the TIMING. Scenes connect to step_started and move their
## own camera to the named shot ("wide", "faceoff_close", ...). Clips are
## played through each role's AnimationPlayer — for league girls those
## players sit behind the retarget bridge, so a cutscene clip moves a
## girl exactly the way a fight clip does.
##
## Presets live in cutscenes.json next to this file.

signal step_started(step: Dictionary)
signal sequence_finished(sequence_id: String)

const PRESETS_PATH: String = "res://league/systems/cutscenes.json"

var announcer: LeagueAnnouncer = null

var _presets: Dictionary = {}
var _running: bool = false


func _ready() -> void:
	if FileAccess.file_exists(PRESETS_PATH):
		var parsed: Variant = JSON.parse_string(FileAccess.get_file_as_string(PRESETS_PATH))
		if parsed is Dictionary:
			_presets = (parsed as Dictionary).get("sequences", {})


func has_sequence(sequence_id: String) -> bool:
	return _presets.has(sequence_id)


## players: role name -> AnimationPlayer (may be {} for a callout-only run)
## context: slots for the announcer lines ({home, away, venue, girl, rank...})
func play(sequence_id: String, players: Dictionary = {}, context: Dictionary = {}) -> void:
	if _running or not _presets.has(sequence_id):
		return
	_running = true
	var steps: Array = (_presets[sequence_id] as Dictionary).get("steps", [])
	for step in steps:
		step_started.emit(step)
		var role: String = str(step.get("role", ""))
		var clip: String = str(step.get("clip", ""))
		if clip != "" and players.has(role) and players[role] is AnimationPlayer:
			(players[role] as AnimationPlayer).play(clip)
		if announcer != null and step.has("callout"):
			announcer.say(str(context.get("sport", "")), str(step["callout"]), context)
		var hold: float = float(step.get("hold", 1.0))
		if hold > 0.0:
			await get_tree().create_timer(hold).timeout
	_running = false
	sequence_finished.emit(sequence_id)
