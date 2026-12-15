extends Control
## Proof: part tiles are actual renders; click equips + previews;
## recolour swatch tints preview; CONFIRM advances to next slot.
const OUT := "/home/hatch/workspace/xxxsl-creator-thumbs/captures"
const FRAMES := "/home/hatch/workspace/xxxsl-creator-thumbs/frames"
var _c: Control
var _frame := 0
var _fails: Array[String] = []

func _ready() -> void:
	set_anchors_preset(Control.PRESET_FULL_RECT)
	_c = load("res://league/creation/player_creator.tscn").instantiate()
	_c.set_anchors_preset(Control.PRESET_FULL_RECT)
	add_child(_c)
	await _settle(25)
	_check(_c.thumb_state("attire:dani_vega:bra") == "rendered", "dani bra thumb rendered")
	_check(_c.thumb_state("attire:dani_vega:top") == "rendered", "dani top thumb rendered")
	# Attire grid with picture tiles
	_c.set_phase("attire")
	_c.set_submenu("bras_tops")
	await _settle(15)
	await _shot("01-attire-grid-pictures.png")
	await _video_frames(8)
	# Click a tile: equips + big preview + recolour menu
	_c._on_tile_pressed("bras_tops", "attire:dani_vega:bra")
	await _settle(15)
	_check(String((_c._parts.get("bras_tops", {}) as Dictionary).get("id", "")) == "attire:dani_vega:bra", "click equips part")
	await _shot("02-equipped-preview.png")
	await _video_frames(8)
	# Recolour crimson: preview tints, recipe records colourway
	_c.set_colourway("bras_tops", "crimson")
	_c._rebuild_content()
	await _settle(15)
	_check(String((_c._parts.get("bras_tops", {}) as Dictionary).get("colourway", "")) == "crimson", "recolour recorded")
	await _shot("03-recoloured-crimson.png")
	await _video_frames(8)
	# Confirm -> next slot (underwear grid, picture tiles)
	_c._confirm_next()
	await _settle(15)
	_check(_c._submenu == "underwear", "confirm advances to next slot")
	await _shot("04-next-slot-underwear.png")
	await _video_frames(8)
	# Gear + extras grids
	_c.set_phase("gear")
	_c.set_submenu("footwear")
	await _settle(15)
	await _shot("05-gear-footwear-grid.png")
	await _video_frames(8)
	_c.set_phase("accessories")
	_c.set_submenu("head_accessories")
	await _settle(15)
	await _shot("06-extras-head-grid.png")
	await _video_frames(8)
	# Save round-trip keeps part + colourway
	_check(_c.save_recipe("Thumbs Test"), "save edit")
	_check(_c.load_recipe("Thumbs Test"), "load edit")
	_check(String((_c._parts.get("bras_tops", {}) as Dictionary).get("colourway", "")) == "crimson", "colourway round-trip")
	_c.delete_recipe("Thumbs Test")
	print("CREATOR_THUMBS_CAPTURE ", "PASS" if _fails.is_empty() else "FAIL " + str(_fails), " frames=", _frame)
	get_tree().quit(0 if _fails.is_empty() else 1)

func _check(ok: bool, label: String) -> void:
	print(("PASS " if ok else "FAIL ") + label)
	if not ok: _fails.append(label)

func _settle(n: int) -> void:
	for i in n:
		await get_tree().process_frame

func _shot(name: String) -> void:
	DirAccess.make_dir_recursive_absolute(OUT)
	var img := get_viewport().get_texture().get_image()
	var err := img.save_png(OUT + "/" + name)
	_check(err == OK, "capture " + name)
	print("CAPTURE ", name, " ", img.get_width(), "x", img.get_height())

func _video_frames(n: int) -> void:
	DirAccess.make_dir_recursive_absolute(FRAMES)
	for i in n:
		await _settle(4)
		var img := get_viewport().get_texture().get_image()
		img.resize(1280, 720)
		img.save_png(FRAMES + "/f%04d.png" % _frame)
		_frame += 1
