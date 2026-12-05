extends Node
## Creation Suite proof capture (needs a display - run under xvfb).
## Usage: godot --path . res://tests/creation_capture.tscn
## Drives the real creation screen: loads Esau, screenshots her shipped shape,
## maxes three of her OWN dials (Boob Size / Butt Size / Thigh Definition),
## screenshots again, then shows the team builder and roster editor tabs.
## It also exercises the real save paths (variant + team) with PROOF entries,
## then strips those entries back out of the custom_*.json files so the
## shipped data stays clean.

var _frames := 0
var _stage := 0
var _creation # untyped: CreationSuite script methods

func _ready() -> void:
	var ps: PackedScene = load("res://league/creation/creation.tscn")
	_creation = ps.instantiate()
	add_child(_creation)
	_creation.set_turntable(false)
	# Software rendering on this VM is slow; glow off keeps frames moving.
	for we in _creation.find_children("", "WorldEnvironment", true, false):
		(we as WorldEnvironment).environment.glow_enabled = false

func _snap(name: String) -> void:
	var img := get_viewport().get_texture().get_image()
	var path := "res://screenshots/" + name + ".png"
	var err := img.save_png(path)
	print("creation_capture: saved ", path, " err=", err, " size=", img.get_size())

func _process(_delta: float) -> void:
	_frames += 1
	if _stage == 0 and _frames >= 30:
		_stage = 1
		_snap("creation_morph_before")
		_creation.set_dial("Boob Size", 1.0)
		_creation.set_dial("Butt Size", 1.0)
		_creation.set_dial("Thigh Definition", 1.0)
		print("creation_capture: dials applied")
	elif _stage == 1 and _frames >= 50:
		_stage = 2
		_snap("creation_morph_after")
		_creation.save_variant_now("PROOF Esau Dial Test")
		_creation.set_team_builder("Proof Squad", ["Rosa Delgado", "Karlach", "Tifa Lockhart", "Laura Matsuda"])
		_creation.save_team_now("Proof Squad")
		_creation.show_tab(2)
	elif _stage == 2 and _frames >= 70:
		_stage = 3
		_snap("creation_team_builder")
		_creation.show_tab(3)
	elif _stage == 3 and _frames >= 90:
		_stage = 4
		_snap("creation_roster_editor")
		_cleanup_proof_entries()
		print("creation_capture: done")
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
	var tpath := "res://league/data/custom_teams.json"
	if FileAccess.file_exists(tpath):
		var teams: Dictionary = JSON.parse_string(FileAccess.get_file_as_string(tpath))
		teams.erase("Proof Squad")
		var f := FileAccess.open(tpath, FileAccess.WRITE)
		f.store_string(JSON.stringify(teams, "\t"))
		f.close()
	print("creation_capture: proof entries cleaned from custom data")
