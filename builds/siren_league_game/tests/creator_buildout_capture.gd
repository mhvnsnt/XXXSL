extends Control
## Creator build-out proof driver: phased flow, catalogue slots, zero
## slots, sport defaults, identity, depth, recipe round-trip, Eirie
## main + clone testing characters. Captures creator2-* per phase.

const OUT_DIR := "/home/hatch/workspace/xxxsl-review/signings2"

var _creator: Control
var _failures: Array[String] = []

func _ready() -> void:
	set_anchors_preset(Control.PRESET_FULL_RECT)
	var packed: PackedScene = load("res://league/creation/player_creator.tscn")
	_creator = packed.instantiate()
	_creator.set_anchors_preset(Control.PRESET_FULL_RECT)
	add_child(_creator)
	await _settle()

	_check(_creator.dial_count() == 69, "dials=69")
	var recipe: Dictionary = _creator.current_recipe_for_test()
	_check(String(recipe.get("template_body", "")) == "eirie", "Eirie body kept")
	_check(String(recipe.get("template_face", "")) == "nanami", "Nanami face default")
	_check(String((recipe.get("swaps", {}) as Dictionary).get("hair", "")) == "toulouse_red", "red hair")
	_check(_creator.phase_ids().size() == 9, "9 phases")

	# Phase 1: flow + layout captures.
	_creator.set_phase("template")
	await _shot("creator2-phase1-template.png")
	_creator.set_phase("face")
	await _shot("creator2-phase1-face.png")
	_creator.set_phase("body")
	await _shot("creator2-phase1-body.png")
	_creator.set_phase("hair_eyes")
	await _shot("creator2-phase1-hair-eyes.png")

	# Template switch preserves slider offsets; original face selectable.
	_creator.set_slider("face", "eye_size", 0.4)
	_creator.set_template_face("eirie_original_face")
	_check(absf(float((_creator.current_recipe_for_test().get("face_sliders", {}) as Dictionary).get("eye_size", 0.0)) - 0.4) < 0.001, "offsets preserved on template switch")
	_creator.set_template_face("nanami")
	_creator.set_slider("face", "eye_size", 0.0)

	# Clone testing character: skin tone differs, body similar.
	_creator.set_test_character("eirie_clone")
	var clone: Dictionary = _creator.current_recipe_for_test()
	_check(String((clone.get("swaps", {}) as Dictionary).get("skin_tone", "")) == "deep_warm", "clone skin tone")
	_check(String(clone.get("template_body", "")) == "eirie", "clone similar body")
	_creator.set_phase("template")
	await _shot("creator2-clone-testing.png")
	_creator.set_test_character("eirie_main")

	# Phase 2: catalogue attire/gear/accessories.
	_creator.set_phase("attire")
	await _shot("creator2-phase2-attire.png")
	_creator.select_part("bras_tops", String((_creator._slot_pieces("bras_tops")[0] as Dictionary).get("id", "")))
	_creator.set_colourway("bras_tops", "original")
	_creator.set_identity("crop_top", true)
	_creator.set_phase("gear")
	await _shot("creator2-phase2-gear.png")
	_creator.set_sport_context("cycling")
	var parts: Dictionary = _creator.current_recipe_for_test().get("parts", {})
	_check(String((parts.get("helmets", {}) as Dictionary).get("id", "")) == "cgt-sport-cycling-helmet", "cycling default helmet applied")
	_creator.set_sport_context("football")
	parts = _creator.current_recipe_for_test().get("parts", {})
	_check(String((parts.get("helmets", {}) as Dictionary).get("id", "")) == "cgt-sport-cycling-helmet", "football does not steal cycling helmet as default (player choice stays recorded)")
	_creator.set_phase("accessories")
	await _shot("creator2-phase2-accessories.png")

	# Phase 3: coverage audit + zero slots named.
	var cov: Dictionary = _creator.coverage_summary()
	_check(int(cov.get("total_parts", 0)) == 338, "catalogue 338 parts")
	_check(int((cov.get("by_slot", {}) as Dictionary).get("face_paint", -1)) == 0, "face_paint zero named")
	_check(int((cov.get("by_slot", {}) as Dictionary).get("elbow_pads", -1)) == 0, "elbow_pads zero named")
	_creator.set_phase("hair_eyes")
	_creator.set_submenu("face_paint")
	await _shot("creator2-phase3-face-paint-gap.png")
	_creator.set_phase("gear")
	_creator.set_submenu("sport_gaps")
	await _shot("creator2-phase3-sport-gaps.png")
	_creator.set_phase("finish")
	_creator.set_submenu("coverage")
	await _shot("creator2-phase3-coverage.png")
	_creator.set_submenu("summary")
	await _shot("creator2-phase3-summary.png")

	# Phase 4: depth.
	_creator.set_component_strength("sy200-g8", 0.5)
	_creator.set_phase("depth")
	await _shot("creator2-phase4-depth.png")
	_creator.set_submenu("sources")
	await _shot("creator2-phase4-sources.png")

	# Recipe round-trip incl. parts/identity/sport/components.
	_check(_creator.save_recipe("Creator Buildout Test"), "recipe save")
	_creator.select_part("bras_tops", "")
	_creator.set_identity("crop_top", false)
	_check(_creator.load_recipe("Creator Buildout Test"), "recipe load")
	var loaded: Dictionary = _creator.current_recipe_for_test()
	_check((loaded.get("parts", {}) as Dictionary).has("bras_tops"), "recipe parts round-trip")
	_check(bool((loaded.get("identity", {}) as Dictionary).get("crop_top", false)), "recipe identity round-trip")
	_check(_creator.delete_recipe("Creator Buildout Test"), "recipe delete")

	_creator.set_phase("template")
	_creator.set_camera_view("front")
	await _shot("creator2-final-front.png")
	_creator.set_camera_view("face")
	await _shot("creator2-final-face.png")

	if _failures.is_empty():
		print("CREATOR_BUILDOUT_CAPTURE PASS dials=", _creator.dial_count())
	else:
		for failure in _failures:
			push_error("CREATOR_BUILDOUT_CAPTURE FAIL: " + failure)
		print("CREATOR_BUILDOUT_CAPTURE FAIL count=", _failures.size())
	get_tree().quit(0 if _failures.is_empty() else 1)

func _check(condition: bool, label: String) -> void:
	if condition:
		print("PASS ", label)
	else:
		_failures.append(label)
		print("FAIL ", label)

func _settle() -> void:
	for i in 8:
		await get_tree().process_frame

func _shot(file_name: String) -> void:
	await _settle()
	DirAccess.make_dir_recursive_absolute(OUT_DIR)
	var image := get_viewport().get_texture().get_image()
	var path := OUT_DIR + "/" + file_name
	var err := image.save_png(path)
	_check(err == OK, "capture " + file_name)
	print("CAPTURE ", path, " ", image.get_width(), "x", image.get_height())
