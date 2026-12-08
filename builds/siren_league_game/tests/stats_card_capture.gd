extends Node
## Full stat card capture (needs a display - run under xvfb):
##   xvfb-run godot --path . --rendering-driver opengl3 \
##       res://tests/stats_card_capture.tscn
## Opens the real Locker on Laura Matsuda, shows the Stats tab (the
## full card: flavor-named core with ceiling-bounded re-tune spins,
## her sport lines with ceilings, her Overalls), re-tunes Power to
## its ceiling and saves, then shows the Package tab (Overall +
## Potential + Growth sections). Screenshots land in screenshots/.
## NOTE: Laura's package GLB is not in this project's models/ (only
## its .import stub is), so the preview stage stands empty here - the
## card, the tabs and the save path are what this capture proves.
## custom_locker.json is restored to its prior bytes at the end.

const SLUG := "laura_matsuda"

var _frames := 0
var _stage := 0
var _stage_frame := 0
var _locker
var _failures: Array = []
var _prior_file := ""
var _prior_existed := false

func _ready() -> void:
	var path := ProjectSettings.globalize_path("res://league/data/custom_locker.json")
	if FileAccess.file_exists(path):
		_prior_existed = true
		_prior_file = FileAccess.get_file_as_string(path)
	var ps: PackedScene = load("res://league/locker/locker.tscn")
	_locker = ps.instantiate()
	add_child(_locker)
	_locker.set_turntable(false)
	for we in _locker.find_children("", "WorldEnvironment", true, false):
		(we as WorldEnvironment).environment.glow_enabled = false
	_locker.select_girl(SLUG)

func _check(cond: bool, what: String) -> void:
	if cond:
		print("stats_card_capture PASS: ", what)
	else:
		_failures.append(what)
		print("stats_card_capture FAIL: ", what)

func _snap(snap_name: String) -> void:
	var img := get_viewport().get_texture().get_image()
	var path := "res://screenshots/" + snap_name + ".png"
	var err := img.save_png(path)
	print("stats_card_capture: saved ", path, " err=", err, " size=", img.get_size())

func _advance() -> void:
	_stage += 1
	_stage_frame = _frames

func _process(_delta: float) -> void:
	_frames += 1
	match _stage:
		0:
			if _frames - _stage_frame >= 40:
				_locker.show_tab(4) # Stats
				_advance()
		1:
			if _frames - _stage_frame >= 25:
				_check(_locker.stat_value("Power") == 68, "Stats tab: Power spin reads shipped 68")
				_check(_locker.stat_value("Catch") >= 0, "Stats tab: Mitts / Catch-Hands spin present (full 8-stat core)")
				_snap("locker_stats_full_card")
				var ld = get_node("/root/LeagueData")
				var ceiling: int = ld.effective_ceiling("Laura Matsuda", "Power")
				_check(ceiling > 68, "Power ceiling (%d) sits above the shipped 68 - body + archetype headroom" % ceiling)
				_locker.set_stat("Power", ceiling)
				_check(_locker.save_stats_now(), "ceiling-bound re-tune saves")
				_check(int(ld.effective_core(SLUG).get("Power", 0)) == ceiling,
					"effective Power = her ceiling (%d) after save" % ceiling)
				_advance()
		2:
			if _frames - _stage_frame >= 25:
				_snap("locker_stats_retuned")
				_locker.show_tab(5) # Package
				_advance()
		3:
			if _frames - _stage_frame >= 25:
				_snap("locker_package_card")
				_restore()
				if _failures.is_empty():
					print("STATS CARD CAPTURE: ALL PASS")
				else:
					print("STATS CARD CAPTURE: FAILURES: ", _failures)
				get_tree().quit(0 if _failures.is_empty() else 1)

func _restore() -> void:
	var path := ProjectSettings.globalize_path("res://league/data/custom_locker.json")
	if _prior_existed:
		var f := FileAccess.open(path, FileAccess.WRITE)
		f.store_string(_prior_file)
		f.close()
	elif FileAccess.file_exists(path):
		DirAccess.remove_absolute(path)
	print("stats_card_capture: custom_locker.json restored to its pre-capture state")
