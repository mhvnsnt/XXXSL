extends Node
## Morph preset & pack proof capture (needs a display - run under xvfb).
## Usage: godot --path . res://tests/morph_pack_capture.tscn [-- --girls=cammy,esau]
## Drives the real creation screen through the morph bridge: the SAME pack
## (body_curvy) is applied to each listed girl - Cammy (dial-rich source
## girl), Esau (mid), Karlach (zero shipped keys; her built body carries
## the STD standard dial set) - with a before/after screenshot per girl,
## then the preset list UI. Every action settles 20 frames before its
## screenshot (a same-tick snap captures the previous girl's frame).
## It also exercises the real save path with a PROOF variant (role_values
## ride along), then strips PROOF entries back out of custom_variants.json.
## On this VM, run it in two passes so only two girls share a process:
##   --girls=cammy,esau   then   --girls=karlach --preset_on=esau

var _frames := 0
var _stage := 0
var _creation # untyped: CreationSuite script methods
var _pending_snap := ""
var _settle := 0

const PACK := "body_curvy"
var GIRLS: Array = ["cammy", "esau", "karlach"]
var _preset_on := "esau"

func _ready() -> void:
	for arg in OS.get_cmdline_user_args():
		if arg.begins_with("--girls="):
			GIRLS = arg.trim_prefix("--girls=").split(",")
		elif arg.begins_with("--preset_on="):
			_preset_on = arg.trim_prefix("--preset_on=")
	var ps: PackedScene = load("res://league/creation/creation.tscn")
	_creation = ps.instantiate()
	add_child(_creation)
	_creation.set_turntable(false)
	for we in _creation.find_children("", "WorldEnvironment", true, false):
		(we as WorldEnvironment).environment.glow_enabled = false

func _snap(snap_name: String) -> void:
	var img := get_viewport().get_texture().get_image()
	var path := "res://screenshots/" + snap_name + ".png"
	var err := img.save_png(path)
	print("morph_pack_capture: saved ", path, " err=", err, " size=", img.get_size())

func _process(_delta: float) -> void:
	_frames += 1
	if _pending_snap != "":
		_settle += 1
		if _settle >= 20:
			_snap(_pending_snap)
			_pending_snap = ""
			_settle = 0
		return
	if _frames < 40:
		return
	_frames = 0
	var girl_idx := _stage / 2
	if _stage < GIRLS.size() * 2:
		var slug: String = GIRLS[girl_idx]
		if _stage % 2 == 0:
			_creation.select_girl(slug)
			_pending_snap = "morphpack_%s_before" % slug
		else:
			var result: Dictionary = _creation.apply_pack(PACK)
			print("morph_pack_capture: ", slug, " pack result: ", result)
			if slug == "esau":
				_creation.save_variant_now("PROOF Morph Pack Curvy")
			_pending_snap = "morphpack_%s_after" % slug
		_stage += 1
	elif _stage == GIRLS.size() * 2:
		_stage += 1
		_creation.select_girl(_preset_on)
		_creation.show_tab(0)
		if _creation._preset_picker != null:
			_creation._preset_picker.show_popup()
		_pending_snap = "morphpack_preset_list"
	else:
		_cleanup_proof_entries()
		print("morph_pack_capture: done")
		get_tree().quit(0)

func _cleanup_proof_entries() -> void:
	var vpath := "res://league/data/custom_variants.json"
	if FileAccess.file_exists(vpath):
		var arr: Array = JSON.parse_string(FileAccess.get_file_as_string(vpath))
		var kept: Array = []
		for v in arr:
			if not String((v as Dictionary).get("name", "")).begins_with("PROOF"):
				kept.append(v)
		var f := FileAccess.open(vpath, FileAccess.WRITE)
		f.store_string(JSON.stringify(kept, "\t"))
		f.close()
	print("morph_pack_capture: proof entries cleaned from custom data")
