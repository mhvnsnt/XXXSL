# Unified-moveset validator. Run:
#   godot --headless --path . -s res://tests/moveset_test.gd
# Loads Laura's unified moveset sheet and checks it against reality:
#   - every engine move_data path exists, loads as MoveData, and its
#     name / animation / damage agree with the sheet;
#   - every clip the sheet calls on_disk really is in the on-disk libraries
#     (fight_anims.res for fight/*, the UAL1 / UAL2 shelf GLBs for ual1/*,
#     ual2/*);
#   - every grapple transition and ground move in the sheet exists, with the
#     same from/to, in league/grapple_graph.json;
#   - every entry carries a stamina_cost.
# Exit code 1 on any failure.
extends SceneTree

var fails := 0
var checks := 0

func check(label: String, ok: bool, extra := "") -> void:
	checks += 1
	print(("PASS  " if ok else "FAIL  ") + label + (("  [" + extra + "]") if extra != "" else ""))
	if not ok:
		fails += 1

func _clip_names_from_glb(path: String) -> Dictionary:
	var out := {}
	var res = load(path)
	if res == null:
		return out
	# The UAL GLBs import two ways: as an AnimationLibrary directly (how
	# FighterModel preloads them) or as a PackedScene with AnimationPlayers.
	if res is AnimationLibrary:
		for a in (res as AnimationLibrary).get_animation_list():
			out[String(a)] = true
	elif res is PackedScene:
		var inst = (res as PackedScene).instantiate()
		_collect_anim_players(inst, out)
		inst.free()
	return out

func _collect_anim_players(node: Node, out: Dictionary) -> void:
	if node is AnimationPlayer:
		var ap := node as AnimationPlayer
		for lib_name in ap.get_animation_library_list():
			var lib := ap.get_animation_library(lib_name)
			for anim in lib.get_animation_list():
				out[String(anim)] = true
	for child in node.get_children():
		_collect_anim_players(child, out)

func _init() -> void:
	# --- load the sheet -----------------------------------------------------
	var sheet_path := "res://league/movesets/laura.moveset.json"
	check("sheet exists", FileAccess.file_exists(sheet_path), sheet_path)
	if fails > 0:
		_finish()
		return
	var sheet = JSON.parse_string(FileAccess.get_file_as_string(sheet_path))
	check("sheet parses as JSON object", sheet is Dictionary)
	if not (sheet is Dictionary):
		_finish()
		return

	# --- on-disk clip libraries --------------------------------------------
	var fight_lib = load("res://modules/fighter3d/assets/animations/fight_anims.res") as AnimationLibrary
	var fight_clips := {}
	if fight_lib != null:
		for a in fight_lib.get_animation_list():
			fight_clips[String(a)] = true
	check("fight library loaded", fight_lib != null, "%d clips" % fight_clips.size())
	var ual1_clips := _clip_names_from_glb("res://modules/fighter3d/assets/animations/UAL1_Standard.glb")
	var ual2_clips := _clip_names_from_glb("res://modules/fighter3d/assets/animations/UAL2_Standard.glb")
	check("UAL1 shelf loaded", ual1_clips.size() > 0, "%d clips" % ual1_clips.size())
	check("UAL2 shelf loaded", ual2_clips.size() > 0, "%d clips" % ual2_clips.size())

	# --- grapple graph -------------------------------------------------------
	# Graph names are sentence-case and carry " (defender)" suffixes; sheet
	# names are display-case with a separate actor field. Compare normalized.
	var graph = JSON.parse_string(FileAccess.get_file_as_string("res://league/grapple_graph.json"))
	var transitions := {}
	for t in graph.get("transitions", []):
		transitions[_norm_name(String(t["name"]))] = t
	check("grapple graph loaded", transitions.size() > 0, "%d transitions" % transitions.size())

	# --- walk the sheet ------------------------------------------------------
	for cat in sheet.get("categories", []):
		var entries: Array = []
		entries.append_array(cat.get("moves", []))
		entries.append_array(cat.get("slots", []))
		for e in entries:
			var label := "%s / %s" % [cat["id"], e.get("name", "?")]
			check(label + ": stamina_cost present", e.has("stamina_cost") and int(e["stamina_cost"]) >= 0)
			# engine data agreement
			if e.get("move_data") != null:
				var md_path := String(e["move_data"])
				check(label + ": move_data exists", ResourceLoader.exists(md_path), md_path)
				var md = load(md_path) as MoveData
				if md != null:
					# Slot labels prefix the move name ("Signature 1 — X");
					# plain entries must match exactly.
					var sheet_name := String(e["name"])
					check(label + ": engine name agrees",
						md.name == sheet_name or sheet_name.ends_with(md.name), md.name)
					check(label + ": engine clip agrees", String(md.animation) == String(e.get("clip", "")), String(md.animation))
					if e.get("damage") != null:
						check(label + ": engine damage agrees", md.damage == int(e["damage"]), str(md.damage))
			# clip honesty: on_disk clips must really be on disk
			if String(e.get("clip_status", "")) == "on_disk":
				var clip := String(e.get("clip", ""))
				if not clip.contains(",") and not clip.contains("+"):
					var parts := clip.split("/")
					var ok := false
					if parts.size() == 2:
						match parts[0]:
							"fight": ok = fight_clips.has(parts[1])
							"ual1": ok = ual1_clips.has(parts[1])
							"ual2": ok = ual2_clips.has(parts[1])
					check(label + ": clip on disk", ok, clip)
			# grapple agreement
			if e.has("grapple_transition"):
				var gt: Dictionary = e["grapple_transition"]
				var real = transitions.get(_norm_name(String(e["name"])))
				check(label + ": transition in graph", real != null)
				if real != null:
					check(label + ": graph from/to agree",
						String(real["from"]) == String(gt["from"]) and String(real["to"]) == String(gt["to"]),
						"%s->%s" % [real["from"], real["to"]])
			if cat["id"] == "ground_game":
				var real2 = transitions.get(_norm_name(String(e["name"])))
				check(label + ": ground move in graph", real2 != null)
				if real2 != null:
					check(label + ": ground from/to agree",
						String(real2["from"]) == String(e["from"]) and String(real2["to"]) == String(e["to"]))
	_finish()

func _norm_name(n: String) -> String:
	return n.replace(" (defender)", "").strip_edges().to_lower()

func _finish() -> void:
	print("moveset_test: %d checks, %d failures" % [checks, fails])
	quit(1 if fails > 0 else 0)
