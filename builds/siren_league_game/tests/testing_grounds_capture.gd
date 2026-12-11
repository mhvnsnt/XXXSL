extends Control
## Eirie testing-grounds proof driver (user order 2026-12-10): Eirie is
## the main test model; Mira is her clone (working name) for skin-tone,
## skin-texture-set, phenotype-feature and parts-swap testing. Asserts
## clone identity, captures variation sets, and proves Eirie's authored
## recipe is untouched after clone work.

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

	# Clone: same recipe as Eirie, different character identity.
	_creator.set_character("mira_test")
	var recipe: Dictionary = _creator.current_recipe_for_test()
	_check(String(recipe.get("character", "")) == "mira_test", "clone character: mira_test")
	_check(String(recipe.get("template_body", "")) == "eirie", "clone body kept: eirie")
	_check(String(recipe.get("template_face", "")) == "nanami", "clone face: nanami")
	_creator.set_camera_view("front")
	await _shot("testing-mira-clone-front.png")
	_creator.set_camera_view("face")
	await _shot("testing-mira-clone-face.png")

	# Skin-tone ladder on the clone (same maps, detail kept).
	for tone in ["porcelain", "light_tan", "golden", "amber_brown", "deep_brown", "rich_deep"]:
		_creator.set_skin_tone(tone)
		_check(String(_creator.current_recipe_for_test().get("skin_tone", "")) == tone, "skin tone " + tone)
		_creator.set_camera_view("face")
		await _shot("testing-tone-" + tone + "-face.png")
	_creator.set_skin_tone("authored_fair")

	# Skin texture sets (held Genesis 8 sets, same UV layout).
	for skin_set in ["arzu", "nanami", "meena", "mukta"]:
		_creator.set_skin_set(skin_set)
		_check(String(_creator.current_recipe_for_test().get("skin_set", "")) == skin_set, "skin set " + skin_set)
		_creator.set_camera_view("face")
		await _shot("testing-skinset-" + skin_set + "-face.png")
	_creator.set_skin_set("eirie_authored")

	# Phenotype feature presets + parts swaps.
	for preset in ["northern_european", "mediterranean", "middle_eastern", "south_asian", "east_asian", "west_african", "latina_mixed"]:
		_creator.apply_phenotype(preset)
		_check(String(_creator.current_recipe_for_test().get("phenotype", "")) == preset, "phenotype " + preset)
		_creator.set_camera_view("face")
		await _shot("testing-phenotype-" + preset + "-face.png")
	_creator.set_camera_view("front")
	await _shot("testing-phenotype-latina-front.png")
	_creator.set_camera_view("left")
	await _shot("testing-phenotype-latina-left.png")
	_creator.set_camera_view("back")
	await _shot("testing-phenotype-latina-back.png")

	# Parts swap on the clone: hair/iris/lashes.
	_creator.set_swap("hair", "toulouse_black")
	_creator.set_swap("iris", "amber")
	_creator.set_swap("lashes", "long")
	_creator.set_camera_view("face")
	await _shot("testing-mira-parts-swap-face.png")

	# Save/load round-trip carries testing-grounds fields.
	_check(_creator.save_recipe("Mira testing grounds"), "save clone recipe")
	_creator.set_character("eirie")
	var eirie_recipe: Dictionary = _creator.current_recipe_for_test()
	_check(String(eirie_recipe.get("character", "")) == "eirie", "back to eirie")
	_check(String(eirie_recipe.get("template_face", "")) == "nanami", "eirie face untouched: nanami")
	_check(String(eirie_recipe.get("skin_tone", "")) == "authored_fair", "eirie skin untouched")
	_check(String(eirie_recipe.get("skin_set", "")) == "eirie_authored", "eirie skin set untouched")
	_creator.set_camera_view("front")
	await _shot("testing-eirie-untouched-front.png")
	_check(_creator.load_recipe("Mira testing grounds"), "load clone recipe")
	_check(String(_creator.current_recipe_for_test().get("character", "")) == "mira_test", "clone recipe reloads as mira_test")

	if _failures.is_empty():
		print("TESTING_GROUNDS_CAPTURE PASS dials=", _creator.dial_count())
	else:
		for failure in _failures:
			push_error("TESTING_GROUNDS_CAPTURE FAIL: " + failure)
		print("TESTING_GROUNDS_CAPTURE FAIL count=", _failures.size())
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
