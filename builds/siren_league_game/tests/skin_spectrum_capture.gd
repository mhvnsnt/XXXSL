extends Control
## Eirie skin tone spectrum proof (Jay Dec 11 17:57): STOP showing old
## face. Every picture = new approved Nanami face + red Toulouse hair.
## Same authored skin texture across 16 named natural tones, saved as
## skin templates in the library. Anatomy texture picker shown too.

const OUT_DIR := "/home/hatch/workspace/xxxsl-work/skin-spectrum/proof"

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
	_check(String(recipe.get("template_face", "")) == "nanami", "default face is Nanami (never old face)")
	_check(_creator.has_dial("tpl_face_nanami"), "pilot GLB carries tpl_face_nanami")
	var tones: Array = []
	var anatomy: Array = []
	for e_v in _creator.library_entries("skin"):
		var e: Dictionary = e_v
		if String(e.get("id", "")).begins_with("skin_tone_"):
			tones.append(e)
		if String(e.get("id", "")).begins_with("anatomy_"):
			anatomy.append(e)
	_check(tones.size() == 16, "16 skin tone templates saved (got %d)" % tones.size())
	_check(anatomy.size() == 12, "12 anatomy texture options saved (got %d)" % anatomy.size())
	_creator.set_phase("hair_eyes")
	_creator.set_submenu("skin")
	_creator.set_camera_view("front")
	for e_v in tones:
		var e: Dictionary = e_v
		_check(_creator.apply_template("skin", String(e["id"])), "apply " + String(e["id"]))
		_creator.set_camera_view("front")
		await _shot(String(e["id"]).replace("skin_tone_", "") + ".png")
	# Anatomy picker visible at authored tone, then deepest tone.
	_creator.apply_template("skin", "skin_tone_authored")
	_creator.set_camera_view("front")
	await _shot("anatomy-picker-authored.png")
	if _failures.is_empty():
		print("SKIN_SPECTRUM_CAPTURE PASS tones=", tones.size(), " anatomy=", anatomy.size())
	else:
		print("SKIN_SPECTRUM_CAPTURE FAIL count=", _failures.size())
	get_tree().quit(0 if _failures.is_empty() else 1)

func _check(condition: bool, label: String) -> void:
	if condition:
		print("PASS ", label)
	else:
		_failures.append(label)
		print("FAIL ", label)

func _settle() -> void:
	for i in 4:
		await get_tree().process_frame

func _shot(file_name: String) -> void:
	await _settle()
	DirAccess.make_dir_recursive_absolute(OUT_DIR)
	var image := get_viewport().get_texture().get_image()
	var path := OUT_DIR + "/" + file_name
	_check(image.save_png(path) == OK, "capture " + file_name)
	print("CAPTURE ", path)
