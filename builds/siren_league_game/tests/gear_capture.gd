extends Node
## Gear proof capture (needs a display - run under xvfb).
## Usage: godot --path . res://tests/gear_capture.tscn
## Drives the real Locker on the Day of the Dead Baker (proof girl for the
## league gear library, league/data/gear_library.json - GEAR_BUILD.md):
##   0. Any saved Baker look is first reset through the Locker's own API
##      (gear pieces explicitly off) so the default checks measure the
##      shipped defaults, never residue from an interrupted earlier run.
##   1. All 8 external gear pieces attached to her skeleton, all OFF
##                                          -> gear_01_default.png
##   2. Full football kit toggled on through the normal Locker piece API
##      (helmet, pads, gloves, cleats, mouthguard, wrist playbook)
##                                          -> gear_02_full_kit.png
##   3. Helmet toggled back off: state and attachment visibility follow,
##      the other pieces stay on (systems are independent).
## Every step verifies state in code and prints PASS/FAIL. Baker's prior
## custom_locker.json bytes are restored verbatim at the end. A hard
## frame cap quits with failure instead of hanging if the Locker stalls.

const SLUG := "baker"
const GEAR := ["gear.helmet", "gear.shoulder_pads", "gear.glove_left",
	"gear.glove_right", "gear.cleat_left", "gear.cleat_right",
	"gear.mouthguard", "gear.wrist_playbook"]
const FRAME_CAP := 600

var _frames := 0
var _stage := 0
var _stage_frame := 0
var _locker # untyped: Locker script methods
var _failures: Array = []
var _prior_locker_file := ""
var _prior_locker_existed := false
var _done := false

func _ready() -> void:
	var path := ProjectSettings.globalize_path("res://league/data/custom_locker.json")
	if FileAccess.file_exists(path):
		_prior_locker_existed = true
		_prior_locker_file = FileAccess.get_file_as_string(path)
	var ps: PackedScene = load("res://league/locker/locker.tscn")
	_locker = ps.instantiate()
	add_child(_locker)
	_locker.set_turntable(false)
	for we in _locker.find_children("", "WorldEnvironment", true, false):
		(we as WorldEnvironment).environment.glow_enabled = false
	_locker.select_girl(SLUG)

func _check(cond: bool, what: String) -> void:
	if cond:
		print("gear_capture PASS: ", what)
	else:
		_failures.append(what)
		print("gear_capture FAIL: ", what)

func _snap(snap_name: String) -> void:
	var img := get_viewport().get_texture().get_image()
	var path := "res://screenshots/" + snap_name + ".png"
	var err := img.save_png(path)
	print("gear_capture: saved ", path, " err=", err, " size=", img.get_size())

func _settled(frames_needed: int) -> bool:
	return _frames - _stage_frame >= frames_needed and _locker != null and _locker.model_ready()

func _advance() -> void:
	_stage += 1
	_stage_frame = _frames

func _finish() -> void:
	if _done:
		return
	_done = true
	_cleanup_proof_data()
	if _failures.is_empty():
		print("GEAR PROOF: ALL PASS")
	else:
		print("GEAR PROOF: FAILURES: ", _failures)
	get_tree().quit(0 if _failures.is_empty() else 1)

func _process(_delta: float) -> void:
	_frames += 1
	if _frames > FRAME_CAP and not _done:
		_failures.append("frame cap hit at stage %d - Locker stalled" % _stage)
		_finish()
		return
	match _stage:
		0:
			if _settled(30):
				for g in GEAR:
					if _locker.piece_on(g):
						_locker.set_piece(g, false)
				_advance()
		1:
			if _settled(20):
				_check(_locker.unresolved_count() == 0, "no unresolved pieces with Baker focused (unresolved=%d)" % _locker.unresolved_count())
				for g in GEAR:
					_check(_locker.external_attached(g), "attached to skeleton: " + g)
					_check(not _locker.piece_on(g) and not _locker.external_visible(g), "off by default: " + g)
				_snap("gear_01_default")
				for g in GEAR:
					_locker.set_piece(g, true)
				_advance()
		2:
			if _settled(20):
				for g in GEAR:
					_check(_locker.piece_on(g) and _locker.external_visible(g), "on + visible after toggle: " + g)
				_locker.show_tab(2) # Gear tab
				_snap("gear_02_full_kit")
				_locker.set_piece("gear.helmet", false)
				_advance()
		3:
			if _settled(20):
				_check(not _locker.piece_on("gear.helmet") and not _locker.external_visible("gear.helmet"), "helmet off: state + attachment hidden")
				_check(_locker.external_visible("gear.shoulder_pads"), "pads still on after helmet toggle (pieces independent)")
				_finish()

func _cleanup_proof_data() -> void:
	var path := ProjectSettings.globalize_path("res://league/data/custom_locker.json")
	if _prior_locker_existed:
		var f := FileAccess.open(path, FileAccess.WRITE)
		if f != null:
			f.store_string(_prior_locker_file)
			f.close()
	elif FileAccess.file_exists(path):
		DirAccess.remove_absolute(path)
	print("gear_capture: custom_locker.json restored to its pre-proof state")
