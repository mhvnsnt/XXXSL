extends Node
## Locker proof capture (needs a display - run under xvfb).
## Usage: godot --path . res://tests/locker_capture.tscn
## Drives the real Locker screen end to end on Laura Matsuda (her GLB is
## small and carries all three systems: attire Top/Pants/Socks, accessory
## Bracelet, gear Shoes):
##   1. shipped look on stage            -> locker_01_default.png
##   2. Attire set = Nude                -> locker_02_attire_off.png
##      (attire off; bracelet + shoes stay ON - systems are independent)
##   3. bracelet + shoes toggled off     -> locker_03_pieces_off.png
##   4. default set back on, bracelet on, save full outfit "PROOF Ring Look"
##                                       -> locker_04_outfit_saved.png
##   5. Stats tab: Power 68 -> 85, Save Re-tune
##                                       -> locker_05_stats_retuned.png
##   6. Locker freed and re-entered fresh: outfit, current look and the
##      re-tuned Power all still there  -> locker_06_reentered.png
## Every step verifies state in code and prints PASS/FAIL. The PROOF data is
## stripped back out of custom_locker.json at the end (the file's prior
## bytes are restored verbatim), so shipped data stays clean.

const SLUG := "laura_matsuda"
const PROOF_OUTFIT := "PROOF Ring Look"

var _frames := 0
var _stage := 0
var _stage_frame := 0
var _locker # untyped: Locker script methods
var _failures: Array = []
var _prior_locker_file := ""
var _prior_locker_existed := false

func _ready() -> void:
	var path := ProjectSettings.globalize_path("res://league/data/custom_locker.json")
	if FileAccess.file_exists(path):
		_prior_locker_existed = true
		_prior_locker_file = FileAccess.get_file_as_string(path)
	_spawn_locker()

func _spawn_locker() -> void:
	var ps: PackedScene = load("res://league/locker/locker.tscn")
	_locker = ps.instantiate()
	add_child(_locker)
	_locker.set_turntable(false)
	for we in _locker.find_children("", "WorldEnvironment", true, false):
		(we as WorldEnvironment).environment.glow_enabled = false
	_locker.select_girl(SLUG)

func _check(cond: bool, what: String) -> void:
	if cond:
		print("locker_capture PASS: ", what)
	else:
		_failures.append(what)
		print("locker_capture FAIL: ", what)

func _snap(snap_name: String) -> void:
	var img := get_viewport().get_texture().get_image()
	var path := "res://screenshots/" + snap_name + ".png"
	var err := img.save_png(path)
	print("locker_capture: saved ", path, " err=", err, " size=", img.get_size())

func _settled(frames_needed: int) -> bool:
	return _frames - _stage_frame >= frames_needed and _locker != null and _locker.model_ready()

func _advance() -> void:
	_stage += 1
	_stage_frame = _frames

func _process(_delta: float) -> void:
	_frames += 1
	match _stage:
		0:
			if _settled(30):
				_check(_locker.unresolved_count() == 0, "all Laura pieces resolved in the live model (unresolved=%d)" % _locker.unresolved_count())
				_check(_locker.piece_on("L.Top") and _locker.piece_on("L.Bracelet") and _locker.piece_on("LA..Shoes"), "shipped look: top, bracelet, shoes all on")
				_snap("locker_01_default")
				_locker.apply_set("nude")
				_advance()
		1:
			if _settled(20):
				_check(not _locker.piece_on("L.Top") and not _locker.piece_on("L.Pants"), "nude set: attire pieces off")
				_check(_locker.piece_on("L.Bracelet") and _locker.piece_on("LA..Shoes"), "independence: bracelet + shoes stayed on with attire off")
				_snap("locker_02_attire_off")
				_locker.set_piece("L.Bracelet", false)
				_locker.set_piece("LA..Shoes", false)
				_advance()
		2:
			if _settled(20):
				_check(not _locker.piece_on("L.Bracelet") and not _locker.piece_on("LA..Shoes"), "piece toggles: bracelet + shoes off")
				_locker.show_tab(1) # Accessories tab shows the off toggle
				_snap("locker_03_pieces_off")
				_locker.apply_set("default")
				_locker.set_piece("L.Bracelet", true)
				_check(_locker.save_outfit_now(PROOF_OUTFIT), "save full outfit")
				_locker.show_tab(3)
				_advance()
		3:
			if _settled(20):
				var ld = get_node("/root/LeagueData")
				var outfits: Array = ld.locker_profile(SLUG).get("outfits", [])
				var found := false
				for o in outfits:
					if String((o as Dictionary).get("name", "")) == PROOF_OUTFIT:
						found = true
				_check(found, "outfit '%s' present in her locker profile" % PROOF_OUTFIT)
				_snap("locker_04_outfit_saved")
				_locker.show_tab(4)
				_locker.set_stat("Power", 85)
				_check(_locker.save_stats_now(), "save re-tune")
				_advance()
		4:
			if _settled(20):
				var ld = get_node("/root/LeagueData")
				_check(int(ld.effective_core(SLUG).get("Power", 0)) == 85, "effective Power is 85 after re-tune")
				_check(int((ld.package_of(SLUG).get("stats", {}) as Dictionary).get("core", {}).get("Power", 0)) == 68, "shipped package Power untouched (68)")
				_snap("locker_05_stats_retuned")
				# Exit the Locker entirely, then re-enter fresh.
				remove_child(_locker)
				_locker.free()
				_locker = null
				_advance()
		5:
			if _frames - _stage_frame >= 10:
				_spawn_locker()
				_advance()
		6:
			if _settled(30):
				_check(_locker.piece_on("L.Top"), "re-entered: attire back on (saved current look)")
				_check(_locker.piece_on("L.Bracelet"), "re-entered: bracelet on")
				_check(not _locker.piece_on("LA..Shoes"), "re-entered: shoes still off, as left")
				_check(_locker.stat_value("Power") == 85, "re-entered: Power spin reads 85")
				var outfits: Array = get_node("/root/LeagueData").locker_profile(SLUG).get("outfits", [])
				_check(outfits.size() >= 1, "re-entered: saved outfit still listed")
				_locker.show_tab(0)
				_snap("locker_06_reentered")
				_cleanup_proof_data()
				if _failures.is_empty():
					print("LOCKER PROOF: ALL PASS")
				else:
					print("LOCKER PROOF: FAILURES: ", _failures)
				get_tree().quit(0 if _failures.is_empty() else 1)

func _cleanup_proof_data() -> void:
	var path := ProjectSettings.globalize_path("res://league/data/custom_locker.json")
	if _prior_locker_existed:
		var f := FileAccess.open(path, FileAccess.WRITE)
		f.store_string(_prior_locker_file)
		f.close()
	elif FileAccess.file_exists(path):
		DirAccess.remove_absolute(path)
	print("locker_capture: custom_locker.json restored to its pre-proof state")
