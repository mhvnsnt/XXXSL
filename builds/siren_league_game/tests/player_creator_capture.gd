extends Control
## Create-a-player proof driver: drives the real screen through template,
## slider, swap, camera and save/load states and captures each stage.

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
	_check(_creator.dial_count() >= 60, "creator dial count >= 60, got %d" % _creator.dial_count())

	_creator.set_camera_view("front")
	await _shot("creator-01-default-eirie-front.png")
	_creator.set_camera_view("face")
	await _shot("creator-02-default-eirie-face.png")

	# Player offsets first, then switch templates: offsets must survive.
	_creator.set_slider("face", "eye_size", 0.45)
	_creator.set_slider("face", "nose_width", -0.25)
	_creator.set_slider("face", "lip_upper", 0.55)
	_creator.set_slider("face", "lip_lower", 0.55)
	_creator.set_slider("face", "jaw_narrow", 0.35)
	_creator.set_slider("face", "cheekbones", 0.5)
	_creator.set_slider("face", "brow_lower", 0.3)
	_creator.set_slider("body", "breast_size", 0.45)
	_creator.set_slider("body", "glutes_size", 0.5)
	_creator.set_slider("body", "hips_size", 0.35)
	_creator.set_slider("body", "waist_sides", -0.3)
	_creator.set_slider("body", "thigh_thickness", 0.4)
	_creator.set_template_body("gymbo_fantasy")
	_creator.set_template_face("nanami")
	var recipe: Dictionary = _creator.current_recipe_for_test()
	_check(String(recipe.get("template_body", "")) == "gymbo_fantasy", "body template switched")
	_check(String(recipe.get("template_face", "")) == "nanami", "face template switched")
	_check(absf(float((recipe.get("face_sliders", {}) as Dictionary).get("lip_upper", 0.0)) - 0.55) < 0.001, "face offsets survive template switch")
	_check(absf(float((recipe.get("body_sliders", {}) as Dictionary).get("glutes_size", 0.0)) - 0.5) < 0.001, "body offsets survive template switch")
	_creator.set_camera_view("front")
	await _shot("creator-03-template-plus-offsets-front.png")
	_creator.set_camera_view("face")
	await _shot("creator-04-template-plus-offsets-face.png")

	_creator.set_swap("iris", "blue")
	_creator.set_swap("lashes", "dramatic")
	_creator.set_swap("hair", "toulouse_red")
	await _shot("creator-05-swaps-face.png")
	_creator.set_camera_view("left")
	await _shot("creator-06-custom-left.png")
	_creator.set_camera_view("right")
	await _shot("creator-07-custom-right.png")
	_creator.set_camera_view("back")
	await _shot("creator-08-custom-back.png")

	_check(_creator.save_recipe("Creator Proof Player"), "recipe saves")
	_creator.reset_offsets()
	_creator.set_template_body("eirie")
	_creator.set_template_face("eirie")
	_creator.set_swap("iris", "authored")
	_creator.set_swap("lashes", "natural")
	_creator.set_swap("hair", "toulouse_authored")
	_check(_creator.load_recipe("Creator Proof Player"), "recipe loads")
	var loaded: Dictionary = _creator.current_recipe_for_test()
	_check(String(loaded.get("template_body", "")) == "gymbo_fantasy", "loaded body template")
	_check(String((loaded.get("swaps", {}) as Dictionary).get("hair", "")) == "toulouse_red", "loaded hair swap")
	_check(absf(float((loaded.get("body_sliders", {}) as Dictionary).get("hips_size", 0.0)) - 0.35) < 0.001, "loaded body slider")
	_creator.set_camera_view("front")
	await _shot("creator-09-recipe-reloaded-front.png")

	if _failures.is_empty():
		print("PLAYER_CREATOR_CAPTURE PASS dials=", _creator.dial_count())
	else:
		for failure in _failures:
			push_error("PLAYER_CREATOR_CAPTURE FAIL: " + failure)
		print("PLAYER_CREATOR_CAPTURE FAIL count=", _failures.size())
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
