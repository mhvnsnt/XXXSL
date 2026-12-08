extends Node
## Headless load/instantiation test for the Siren League wiring.
## Run: godot --headless --path . res://tests/load_test.tscn
## Prints PASS/FAIL lines and exits with the failure count.

var failures := 0

func check(label: String, ok: bool, detail: String = "") -> void:
	print(("PASS " if ok else "FAIL ") + label + ((" | " + detail) if detail != "" else ""))
	if not ok:
		failures += 1

func _ready() -> void:
	# --- League data layer ---
	var ld = get_node("/root/LeagueData")
	check("LeagueData roster rows", ld.roster.size() == 157, str(ld.roster.size())) # 157 after the 2026-12-08 signings (was 146)
	var csv := FileAccess.get_file_as_string("res://league/data/roster.csv")
	var csv_rows := 0
	for line in csv.split("\n"):
		var t := line.strip_edges()
		if t != "" and not t.begins_with("team,"):
			csv_rows += 1
	check("roster.csv rows == roster.json rows", csv_rows == ld.roster.size(),
		"%d vs %d" % [csv_rows, ld.roster.size()])
	check("LeagueData teams", ld.teams.size() == 11, str(ld.teams.size())) # roster.json carries 11 teams (was 9 before the 2026-12-08 roster rebuild)
	check("LeagueData stat lines", ld.stats.size() == 103, str(ld.stats.size())) # stats.json contact set extended 36 -> 103 by gen_stat_lines.py (full 117 lines live in stat_lines.json)
	var laura_stats: Dictionary = ld.girl_stats("Laura Matsuda")
	check("Laura stat line", int(laura_stats.get("Grapple", 0)) == 65, str(laura_stats))

	# --- Grapple graph (BJJGraph-modelled design data) ---
	var gg = JSON.parse_string(FileAccess.get_file_as_string("res://league/grapple_graph.json"))
	check("grapple graph parses", gg is Dictionary)
	if gg is Dictionary:
		check("grapple graph positions", gg.get("positions", []).size() >= 10, str(gg.get("positions", []).size()))
		check("grapple graph transitions", gg.get("transitions", []).size() >= 20, str(gg.get("transitions", []).size()))

	# --- Module scenes load + instantiate ---
	for p in [
		"res://league/hub/hub.tscn",
		"res://modules/fighter3d/scenes/title.tscn",
		"res://modules/fighter3d/scenes/fight.tscn",
		"res://modules/fighter3d/scenes/character_select.tscn",
		"res://modules/haymaker/scenes/main.tscn",
		"res://modules/ragdoll_demo/demo.tscn",
		"res://modules/ragdoll_demo/character.tscn",
		"res://scenes/golf_stub.tscn",
	]:
		var ps = load(p)
		check("load " + p, ps != null)
		if ps != null:
			var inst = ps.instantiate()
			check("instantiate " + p, inst != null)
			if inst != null:
				inst.free()

	# --- Laura is a real fighter-roster entry ---
	var cd = load("res://modules/fighter3d/data/characters/laura.tres")
	check("laura CharacterData loads", cd != null)
	if cd != null:
		check("laura name", cd.display_name == "Laura Matsuda", cd.display_name)
		check("laura moves wired", cd.moves.size() >= 10, str(cd.moves.size()))
		check("laura model wired", cd.model_scene != null)
	var gs = get_node("/root/GameState")
	var in_roster := false
	for c in gs.roster:
		if c.id == &"laura":
			in_roster = true
	check("GameState roster includes laura", in_roster, "roster size %d" % gs.roster.size())

	# --- Quaternius UAL animation shelf (CC0) ---
	var ual = load("res://anim_shelf/quaternius_ual/Animation Library[Standard]/Godot/AnimationLibrary_Godot_Standard.glb")
	check("Quaternius UAL (Godot GLB) loads", ual != null)
	if ual != null:
		var inst = ual.instantiate()
		var players: Array[Node] = inst.find_children("*", "AnimationPlayer", true, false)
		var anim_count := 0
		for pl in players:
			var ap := pl as AnimationPlayer
			if ap != null:
				anim_count += ap.get_animation_list().size()
		check("Quaternius UAL has animations", anim_count > 0, str(anim_count))
		inst.free()

	# --- Bounded Buoyancy (swimming water layer, MIT) ---
	for p in [
		"res://addons/bounded_buoyancy/demo/demo.tscn",
		"res://addons/bounded_buoyancy/demo/demo_waves.tscn",
	]:
		var ps = load(p)
		check("load " + p, ps != null)
		if ps != null:
			var inst = ps.instantiate()
			check("instantiate " + p, inst != null)
			if inst != null:
				inst.free()
	var bb_script = load("res://addons/bounded_buoyancy/bounded_buoyancy_body.gd")
	check("BoundedBuoyancyBody script loads", bb_script != null)
	if bb_script != null:
		var bb = bb_script.new()
		check("BoundedBuoyancyBody is a RigidBody3D", bb is RigidBody3D)
		bb.free()

	# --- Back-end stock-character registry (pulled games' own characters) ---
	var reg = JSON.parse_string(FileAccess.get_file_as_string("res://backend/stock_characters_backend.json"))
	check("backend registry parses", reg is Dictionary)
	if reg is Dictionary:
		var total := 0
		var all_reference := true
		var league_names := {}
		for row in ld.roster:
			league_names[str(row.get("name", "")).to_lower()] = true
		var collision := false
		for g in reg.get("games", []):
			total += int(g.get("count", 0))
			for c in g.get("characters", []):
				if str(c.get("role", "")) != "reference":
					all_reference = false
				if league_names.has(str(c.get("id", "")).replace("_", " ")):
					collision = true
		check("backend registry characters registered", total == 35, str(total))
		check("backend characters all role=reference", all_reference)
		check("no backend id collides with a league girl", not collision)

	# --- Super Bash Folds fighter-pack data (back-end roster) ---
	var sbf = JSON.parse_string(FileAccess.get_file_as_string("res://modules/super_bash_folds/data/backend_roster.json"))
	check("super-bash-folds backend roster parses", sbf is Dictionary)
	if sbf is Dictionary:
		check("super-bash-folds fighters", sbf.get("fighters", []).size() == 14,
			str(sbf.get("fighters", []).size()))
	var sbf_schema = JSON.parse_string(FileAccess.get_file_as_string("res://modules/super_bash_folds/data/fighter.schema.json"))
	check("super-bash-folds fighter schema parses", sbf_schema is Dictionary)

	# --- UAL bone standard on a wave girl (animation mapping bridge) ---
	var laura_glb = load("res://models/laura_matsuda.glb")
	check("laura GLB loads", laura_glb != null)
	if laura_glb != null:
		var inst = laura_glb.instantiate()
		var skels: Array[Node] = inst.find_children("*", "Skeleton3D", true, false)
		check("laura GLB has a skeleton", skels.size() > 0, str(skels.size()))
		if skels.size() > 0:
			var skel := skels[0] as Skeleton3D
			var missing: Array[String] = []
			for bone in ["pelvis", "spine_01", "spine_02", "spine_03", "neck_01", "Head",
					"clavicle_l", "upperarm_l", "lowerarm_l", "hand_l",
					"clavicle_r", "upperarm_r", "lowerarm_r", "hand_r",
					"thigh_l", "calf_l", "foot_l", "thigh_r", "calf_r", "foot_r",
					"ball_l", "ball_r"]:
				if skel.find_bone(bone) == -1:
					missing.append(bone)
			check("laura skeleton carries all 22 UAL core bones", missing.is_empty(),
				"missing: " + str(missing))
		inst.free()

	print("LOAD TEST DONE failures=", failures)
	get_tree().quit(failures)
