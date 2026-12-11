extends Control
## Eirie new-look proof driver (user order 2026-12-10): body kept,
## Nanami face default, red Toulouse hair, blue iris, dramatic lashes.
## Asserts the startup recipe, captures all angles, and proves her
## original face is still selectable as eirie_original_face.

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

	var recipe: Dictionary = _creator.current_recipe_for_test()
	_check(String(recipe.get("template_body", "")) == "eirie", "body kept: eirie")
	_check(absf(float(recipe.get("template_body_strength", 0.0)) - 1.0) < 0.001, "body full strength")
	_check(String(recipe.get("template_face", "")) == "nanami", "face default: nanami")
	_check(absf(float(recipe.get("template_face_strength", 0.0)) - 1.0) < 0.001, "face full strength")
	var swaps: Dictionary = recipe.get("swaps", {})
	_check(String(swaps.get("hair", "")) == "toulouse_red", "hair: toulouse_red")
	_check(String(swaps.get("iris", "")) == "blue", "iris: blue")
	_check(String(swaps.get("lashes", "")) == "dramatic", "lashes: dramatic")

	_creator.set_camera_view("front")
	await _shot("eirie-newlook-front.png")
	_creator.set_camera_view("face")
	await _shot("eirie-newlook-face.png")
	_creator.set_camera_view("left")
	await _shot("eirie-newlook-left.png")
	_creator.set_camera_view("right")
	await _shot("eirie-newlook-right.png")
	_creator.set_camera_view("back")
	await _shot("eirie-newlook-back.png")

	# Original face still selectable as a named template piece, then back.
	_creator.set_template_face("eirie_original_face")
	_check(String(_creator.current_recipe_for_test().get("template_face", "")) == "eirie_original_face", "original face selectable")
	_creator.set_camera_view("face")
	await _shot("eirie-original-face-selectable.png")
	_creator.set_template_face("eirie") # old-recipe alias
	_check(String(_creator.current_recipe_for_test().get("template_face", "")) == "eirie_original_face", "old eirie alias resolves")
	_creator.set_template_face("nanami")

	if _failures.is_empty():
		print("EIRIE_NEWLOOK_CAPTURE PASS dials=", _creator.dial_count())
	else:
		for failure in _failures:
			push_error("EIRIE_NEWLOOK_CAPTURE FAIL: " + failure)
		print("EIRIE_NEWLOOK_CAPTURE FAIL count=", _failures.size())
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
