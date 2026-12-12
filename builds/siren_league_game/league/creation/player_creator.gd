extends Control
## XXXSL Create-a-Player — phased build-out.
##
## 2K-style phase flow in our own code, grounded in the held wwe2k-cak
## CAS catalogue structure (50 CAS jtables incl. FACE_PAINT, ELBOW_PADS,
## MAKE_UP, BODY_PAINT_*; payloads Oodle/jsfb-locked, no meshes) plus
## Tekken / DAZ / MakeHuman-MPFB / GNM organisation research. Commercial
## meshes/code are not copied; the system structure is matched.
##
## Template body/face flavour stays underneath player slider offsets.
## Swapped-out originals stay named selectable template pieces.
## Attire/gear/accessories feed from parts_catalogue.json by slot with
## source names, colourways, fitted state and sport tags stated plainly;
## a piece is recorded in the recipe, and mesh-on-pilot rendering only
## happens where a fitted GLB exists (never present unfitted as fitted).
## Zero slots (face paint, elbow pads, swimming/golf/fighting gear,
## football helmet/visor) are named in-UI with their fetch queues.
##
## Template library (Jay 2026-12-11): named templates like WWE 2K
## face/body templates, organized face/body/hair/eyes/skin/clothing/
## accessories/full look. Holds BOTH real wrestler/character templates
## (morphable) AND WWE 2K CAW default male+female bases, plus MPFB/GNM
## sets (league/data/template_library.json). Save-as-template + name
## your template + apply, in game; player saves merge over the seeds
## from user://created_templates.json. Free color change for skin,
## hair, eyes, clothing and accessories on top of preset tints.
## Originals stay original; edits are separate named variants.

const DATA_PATH := "res://league/data/player_creator.json"
const CATALOGUE_PATH := "res://league/data/parts_catalogue.json"
const COMPONENTS_PATH := "res://league/data/components.json"
const SAVE_PATH := "user://created_players.json"
const LIBRARY_PATH := "res://league/data/template_library.json"
const TEMPLATE_SAVE_PATH := "user://created_templates.json"
const HUB_SCENE := "res://league/hub/hub.tscn"

const ATTIRE_SLOTS := ["bras_tops", "underwear", "pants", "shorts", "tights", "outfits", "team_kits"]
const GEAR_SLOTS := ["helmets", "knee_pads", "elbow_pads", "gloves", "footwear", "socks", "arm_sleeves", "upper_arm_bands", "wrist_accessories", "hand_finger_accessories"]
const ACCESSORY_SLOTS := ["head_accessories", "masks", "headwear", "neck_accessories", "upper_body_accessories", "back_accessories", "torso_accessories"]
const SLOT_LABELS := {
	"bras_tops": "Bras / tops", "underwear": "Underwear", "pants": "Pants",
	"shorts": "Shorts", "tights": "Tights", "outfits": "Outfits", "team_kits": "Team kits",
	"helmets": "Helmets", "knee_pads": "Knee pads", "elbow_pads": "Elbow pads",
	"gloves": "Gloves", "footwear": "Footwear", "socks": "Socks",
	"arm_sleeves": "Arm sleeves", "upper_arm_bands": "Upper arm bands",
	"wrist_accessories": "Wrist", "hand_finger_accessories": "Hand / fingers",
	"head_accessories": "Head accessories", "masks": "Masks", "headwear": "Headwear",
	"neck_accessories": "Neck", "upper_body_accessories": "Upper body",
	"back_accessories": "Back", "torso_accessories": "Torso",
	"face_paint": "Face paint", "hairstyles": "Hairstyles",
	"skin_sets": "Skin sets", "body_morphs": "Body morphs", "face_morphs": "Face morphs",
}

var _data: Dictionary = {}
var _catalogue: Dictionary = {}
var _components: Dictionary = {}
var _model: Node3D
var _turntable: Node3D
var _camera: Camera3D
var _status: Label
var _dial_targets: Dictionary = {}
var _mesh_by_name: Dictionary = {}
var _material_surfaces: Dictionary = {}

# Eirie's authored look (user order 2026-12-10): "Keep this body" +
# "Give Eirie this face and hair tho". She is the main testing model;
# her clone is the second testing character (Template phase).
var _test_character := "eirie_main"
var _template_body := "eirie"
var _template_face := "nanami"
var _template_body_strength := 1.0
var _template_face_strength := 1.0
var _face_values: Dictionary = {}
var _body_values: Dictionary = {}
var _swaps := {"iris": "blue", "lashes": "dramatic", "hair": "toulouse_red", "skin_tone": "authored"}
var _parts: Dictionary = {} # slot -> {"id": String, "colourway": String}
var _identity: Dictionary = {} # option id -> bool
var _sport_context := "none"
var _component_strengths: Dictionary = {}
var _phenotype_preset := "none"
var _library: Dictionary = {}
var _user_templates: Dictionary = {} # category -> {name -> entry}
var _colors: Dictionary = {} # skin/hair/eyes/clothing/accessories -> [r,g,b] custom override
var _library_category := "face"
var _applied_bases: Dictionary = {} # caw/mpfb/gnm/wrestler base choices recorded plainly

var _phase := "template"
var _submenu := ""
var _phase_buttons: Dictionary = {}
var _phase_title: Label
var _submenu_picker: OptionButton
var _content_box: VBoxContainer
var _slider_controls: Dictionary = {}
var _template_body_picker: OptionButton
var _template_face_picker: OptionButton
var _swap_pickers: Dictionary = {}
var _recipe_name: LineEdit
var _template_name: LineEdit
var _color_chips: Dictionary = {}
var _recipe_picker: OptionButton
var _recipes: Dictionary = {}
var _view := "front"

func _ready() -> void:
	_data = _load_json(DATA_PATH)
	_library = _load_json(LIBRARY_PATH)
	_load_user_templates()
	_catalogue = _load_json(CATALOGUE_PATH)
	_components = _load_json(COMPONENTS_PATH)
	_build_ui()
	_build_stage()
	_load_model()
	_apply_all()
	_load_recipes()
	set_phase("template")
	_set_status("Eirie, main testing model: body kept, Nanami face, red Toulouse hair, blue iris, dramatic lashes. Work the phases left to right; slider work stays on top when templates change.")

func _load_json(path: String) -> Dictionary:
	if not FileAccess.file_exists(path):
		push_error("PlayerCreator: missing " + path)
		return {}
	var parsed: Variant = JSON.parse_string(FileAccess.get_file_as_string(path))
	return parsed if parsed is Dictionary else {}

func _feature(flag: String) -> bool:
	return bool((_data.get("creator_features", {}) as Dictionary).get(flag, false))

# ------------------------------------------------------------------ UI

func _build_ui() -> void:
	set_anchors_preset(Control.PRESET_FULL_RECT)
	var bg := ColorRect.new()
	bg.color = Color(0.055, 0.06, 0.085)
	bg.set_anchors_preset(Control.PRESET_FULL_RECT)
	add_child(bg)
	var margin := MarginContainer.new()
	margin.set_anchors_preset(Control.PRESET_FULL_RECT)
	margin.add_theme_constant_override("margin_left", 18)
	margin.add_theme_constant_override("margin_right", 18)
	margin.add_theme_constant_override("margin_top", 14)
	margin.add_theme_constant_override("margin_bottom", 14)
	add_child(margin)
	var root_box := VBoxContainer.new()
	root_box.add_theme_constant_override("separation", 10)
	margin.add_child(root_box)

	var title_row := HBoxContainer.new()
	root_box.add_child(title_row)
	var title := Label.new()
	title.text = "CREATE-A-PLAYER"
	title.add_theme_font_size_override("font_size", 32)
	title.add_theme_color_override("font_color", Color(1.0, 0.84, 0.28))
	title_row.add_child(title)
	var subtitle := Label.new()
	subtitle.text = "  Template → Face → Body → Hair & Eyes → Attire → Gear → Accessories → Depth → Finish"
	subtitle.add_theme_font_size_override("font_size", 16)
	subtitle.add_theme_color_override("font_color", Color(0.82, 0.86, 0.95))
	title_row.add_child(subtitle)
	var spacer := Control.new()
	spacer.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	title_row.add_child(spacer)
	var back := Button.new()
	back.text = "Back to hub"
	back.pressed.connect(func() -> void: get_tree().change_scene_to_file(HUB_SCENE))
	title_row.add_child(back)

	var main := HBoxContainer.new()
	main.add_theme_constant_override("separation", 14)
	main.size_flags_vertical = Control.SIZE_EXPAND_FILL
	root_box.add_child(main)

	# Left phase rail (2K-style vertical categories).
	var rail_panel := PanelContainer.new()
	rail_panel.custom_minimum_size = Vector2(196, 0)
	rail_panel.size_flags_vertical = Control.SIZE_EXPAND_FILL
	main.add_child(rail_panel)
	var rail := VBoxContainer.new()
	rail.add_theme_constant_override("separation", 6)
	rail_panel.add_child(rail)
	_heading(rail, "PHASES")
	for phase_v in _data.get("creator_phases", []):
		var phase: Dictionary = phase_v
		var pid := String(phase.get("id", ""))
		var b := Button.new()
		b.text = String(phase.get("label", pid))
		b.alignment = HORIZONTAL_ALIGNMENT_LEFT
		b.pressed.connect(set_phase.bind(pid))
		rail.add_child(b)
		_phase_buttons[pid] = b
	var rail_spacer := Control.new()
	rail_spacer.size_flags_vertical = Control.SIZE_EXPAND_FILL
	rail.add_child(rail_spacer)
	var prev_b := Button.new()
	prev_b.text = "◀ Back"
	prev_b.pressed.connect(func() -> void: _step_phase(-1))
	rail.add_child(prev_b)
	var next_b := Button.new()
	next_b.text = "Next ▶"
	next_b.pressed.connect(func() -> void: _step_phase(1))
	rail.add_child(next_b)

	# Centre stage.
	var preview_panel := PanelContainer.new()
	preview_panel.custom_minimum_size = Vector2(600, 0)
	preview_panel.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	preview_panel.size_flags_vertical = Control.SIZE_EXPAND_FILL
	main.add_child(preview_panel)
	var preview_box := VBoxContainer.new()
	preview_panel.add_child(preview_box)
	var viewport_container := SubViewportContainer.new()
	viewport_container.stretch = true
	viewport_container.size_flags_vertical = Control.SIZE_EXPAND_FILL
	preview_box.add_child(viewport_container)
	var viewport := SubViewport.new()
	viewport.name = "CreatorViewport"
	viewport.size = Vector2i(720, 760)
	viewport.render_target_update_mode = SubViewport.UPDATE_ALWAYS
	viewport_container.add_child(viewport)
	viewport.set_meta("is_creator_viewport", true)
	var view_row := HBoxContainer.new()
	view_row.alignment = BoxContainer.ALIGNMENT_CENTER
	preview_box.add_child(view_row)
	for view_name in ["front", "face", "left", "right", "back"]:
		var b := Button.new()
		b.text = view_name.capitalize()
		b.pressed.connect(set_camera_view.bind(view_name))
		view_row.add_child(b)

	# Right sub-menu panel.
	var panel := PanelContainer.new()
	panel.custom_minimum_size = Vector2(580, 0)
	panel.size_flags_vertical = Control.SIZE_EXPAND_FILL
	main.add_child(panel)
	var panel_box := VBoxContainer.new()
	panel_box.add_theme_constant_override("separation", 8)
	panel.add_child(panel_box)
	_phase_title = Label.new()
	_phase_title.add_theme_font_size_override("font_size", 24)
	_phase_title.add_theme_color_override("font_color", Color(1.0, 0.84, 0.28))
	panel_box.add_child(_phase_title)
	_submenu_picker = OptionButton.new()
	_submenu_picker.item_selected.connect(func(idx: int) -> void:
		_submenu = String(_submenu_picker.get_item_metadata(idx))
		_rebuild_content())
	panel_box.add_child(_submenu_picker)
	var scroll := ScrollContainer.new()
	scroll.horizontal_scroll_mode = ScrollContainer.SCROLL_MODE_DISABLED
	scroll.size_flags_vertical = Control.SIZE_EXPAND_FILL
	panel_box.add_child(scroll)
	_content_box = VBoxContainer.new()
	_content_box.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_content_box.add_theme_constant_override("separation", 8)
	scroll.add_child(_content_box)

	_status = Label.new()
	_status.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	_status.add_theme_font_size_override("font_size", 15)
	_status.add_theme_color_override("font_color", Color(0.78, 0.92, 1.0))
	root_box.add_child(_status)

func _heading(box: VBoxContainer, text: String) -> void:
	var l := Label.new()
	l.text = text
	l.add_theme_font_size_override("font_size", 19)
	l.add_theme_color_override("font_color", Color(1.0, 0.84, 0.28))
	box.add_child(l)

func _note(box: VBoxContainer, text: String) -> void:
	var l := Label.new()
	l.text = text
	l.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	l.add_theme_color_override("font_color", Color(0.78, 0.82, 0.9))
	box.add_child(l)

func _picker_row(box: VBoxContainer, label_text: String, entries: Array, selected_id: String, callback: Callable) -> OptionButton:
	var row := HBoxContainer.new()
	var label := Label.new()
	label.text = label_text
	label.custom_minimum_size = Vector2(150, 0)
	row.add_child(label)
	var picker := OptionButton.new()
	picker.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	for i in entries.size():
		var entry: Dictionary = entries[i]
		picker.add_item(String(entry.get("label", entry.get("id", "?"))), i)
		picker.set_item_metadata(i, String(entry.get("id", "")))
		if String(entry.get("id", "")) == selected_id:
			picker.select(i)
	picker.item_selected.connect(func(idx: int) -> void:
		callback.call(String(picker.get_item_metadata(idx))))
	row.add_child(picker)
	box.add_child(row)
	return picker

func _strength_row(box: VBoxContainer, label_text: String, value: float, callback: Callable) -> void:
	var row := HBoxContainer.new()
	var label := Label.new()
	label.text = label_text
	label.custom_minimum_size = Vector2(150, 0)
	row.add_child(label)
	var slider := HSlider.new()
	slider.min_value = 0.0
	slider.max_value = 1.0
	slider.step = 0.01
	slider.value = value
	slider.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	slider.value_changed.connect(func(v: float) -> void: callback.call(v))
	row.add_child(slider)
	box.add_child(row)

# ------------------------------------------------------------- phases

func phase_ids() -> Array:
	var ids: Array = []
	for phase_v in _data.get("creator_phases", []):
		ids.append(String((phase_v as Dictionary).get("id", "")))
	return ids

func current_phase() -> String:
	return _phase

func _step_phase(delta: int) -> void:
	var ids := phase_ids()
	var idx := clampi(ids.find(_phase) + delta, 0, ids.size() - 1)
	set_phase(String(ids[idx]))

func set_phase(phase_id: String) -> void:
	_phase = phase_id
	for pid in _phase_buttons.keys():
		(_phase_buttons[pid] as Button).modulate = Color(1.25, 1.1, 0.55) if pid == phase_id else Color.WHITE
	var label := phase_id
	var camera := "front"
	for phase_v in _data.get("creator_phases", []):
		var phase: Dictionary = phase_v
		if String(phase.get("id", "")) == phase_id:
			label = String(phase.get("label", phase_id))
			camera = String(phase.get("camera", "front"))
	if _phase_title != null:
		_phase_title.text = label.to_upper()
	set_camera_view(camera)
	var subs := _submenus_for(phase_id)
	_submenu_picker.clear()
	for i in subs.size():
		_submenu_picker.add_item(String(subs[i][1]), i)
		_submenu_picker.set_item_metadata(i, String(subs[i][0]))
	_submenu = String(subs[0][0]) if not subs.is_empty() else ""
	if _submenu_picker.item_count > 0:
		_submenu_picker.select(0)
	_rebuild_content()

func _groups(entries: Array) -> Array:
	var seen: Array = []
	for entry_v in entries:
		var g := String((entry_v as Dictionary).get("group", ""))
		if g != "" and g not in seen:
			seen.append(g)
	return seen

func _submenus_for(phase_id: String) -> Array:
	match phase_id:
		"template":
			return [["library", "Template library"], ["body_face", "Body + face templates"], ["testing", "Testing characters"], ["phenotype", "Phenotype presets"]]
		"face":
			var subs: Array = [["all", "All face sliders"]]
			for g in _groups(_data.get("face_sliders", [])):
				subs.append([g, g])
			return subs
		"body":
			var subs: Array = [["all", "All body sliders"]]
			for g in _groups(_data.get("body_sliders", [])):
				subs.append([g, g])
			return subs
		"hair_eyes":
			return [["hair", "Hair"], ["iris", "Eyes / iris"], ["lashes", "Eyelashes"], ["brows", "Brows"], ["face_paint", "Face paint"], ["skin", "Skin tone + skin sets"]]
		"attire":
			var subs: Array = []
			for slot in ATTIRE_SLOTS:
				subs.append([slot, _slot_label(slot) + " (" + str(_slot_count(slot)) + ")"])
			subs.append(["identity", "Per-player identity"])
			return subs
		"gear":
			var subs: Array = [["sport", "Sport context + defaults"]]
			for slot in GEAR_SLOTS:
				subs.append([slot, _slot_label(slot) + " (" + str(_slot_count(slot)) + ")"])
			subs.append(["sport_gaps", "Sport gear gaps (fetch queue)"])
			return subs
		"accessories":
			var subs: Array = []
			for slot in ACCESSORY_SLOTS:
				subs.append([slot, _slot_label(slot) + " (" + str(_slot_count(slot)) + ")"])
			return subs
		"depth":
			return [["components", "Component dial sets"], ["swap_library", "Swap-out library"], ["sources", "Deeper sources"]]
		"finish":
			return [["save_load", "Name / save / load"], ["summary", "Full summary"], ["coverage", "Coverage audit"]]
	return [["main", "Main"]]

func set_submenu(submenu_id: String) -> void:
	_submenu = submenu_id
	for i in _submenu_picker.item_count:
		if String(_submenu_picker.get_item_metadata(i)) == submenu_id:
			_submenu_picker.select(i)
			break
	_rebuild_content()

func _rebuild_content() -> void:
	if _content_box == null:
		return
	for child in _content_box.get_children():
		_content_box.remove_child(child)
		child.queue_free()
	_slider_controls.clear()
	_template_body_picker = null
	_template_face_picker = null
	_swap_pickers.clear()
	_recipe_name = null
	_recipe_picker = null
	_template_name = null
	_color_chips.clear()
	match _phase:
		"template": _build_template_content()
		"face": _build_slider_content("face", _data.get("face_sliders", []))
		"body": _build_slider_content("body", _data.get("body_sliders", []))
		"hair_eyes": _build_hair_eyes_content()
		"attire", "gear", "accessories": _build_catalogue_content()
		"depth": _build_depth_content()
		"finish": _build_finish_content()

func _build_template_content() -> void:
	var box := _content_box
	if _submenu == "library":
		_build_library_content()
	elif _submenu == "testing":
		_heading(box, "TESTING CHARACTERS")
		_note(box, "Eirie is the main testing model. Her clone is the second testing character, under a different name, for skin-tone variations, facial features across phenotypes, and parts swapping. Similar body unless parts/textures are switched.")
		_picker_row(box, "Testing character", _data.get("test_characters", []), _test_character, set_test_character)
		for entry_v in _data.get("test_characters", []):
			var entry: Dictionary = entry_v
			_note(box, String(entry.get("label", "")) + ": " + String(entry.get("note", "")))
	elif _submenu == "phenotype":
		_heading(box, "PHENOTYPE PRESETS")
		_note(box, "Feature bundles over the template, organised like MakeHuman/MPFB macro phenotype sliders. Presets set slider offsets; your own slider work after that stays yours. Deeper macro targets are in the fetch queue (Depth phase).")
		_picker_row(box, "Preset", _data.get("phenotype_presets", []), _phenotype_preset, apply_phenotype_preset)
	else:
		_heading(box, "TEMPLATE BODY")
		_note(box, "The starting body flavour. Body-slider offsets stay on top when you switch.")
		_template_body_picker = _picker_row(box, "Body template", _data.get("template_bodies", []), _template_body, set_template_body)
		_strength_row(box, "Body strength", _template_body_strength, func(v: float) -> void:
			_template_body_strength = v
			_apply_templates())
		_heading(box, "TEMPLATE FACE")
		_note(box, "Independent from the body template. Swapped-out originals stay selectable as named pieces: Eirie's original face is here, Nanami is her default.")
		_template_face_picker = _picker_row(box, "Face template", _data.get("template_faces", []), _template_face, set_template_face)
		_strength_row(box, "Face strength", _template_face_strength, func(v: float) -> void:
			_template_face_strength = v
			_apply_templates())
		var reset := Button.new()
		reset.text = "Reset slider offsets (keep templates + swaps)"
		reset.pressed.connect(reset_offsets)
		box.add_child(reset)

# ------------------------------------------------------- template library

func library_categories() -> Array:
	return _library.get("categories", [])

func library_entries(category: String) -> Array:
	var out: Array = []
	for entry_v in _library.get("entries", []):
		var entry: Dictionary = entry_v
		if String(entry.get("category", "")) == category:
			out.append(entry)
	# Clothing/accessories entries are generated from the parts catalogue
	# so the library never drifts from the 338 held pieces.
	var catalogue_slots: Array = ((_library.get("catalogue_categories", {}) as Dictionary).get(category, []))
	for slot_v in catalogue_slots:
		for part_v in _slot_pieces(String(slot_v)):
			var part: Dictionary = part_v
			out.append({
				"id": "part:" + String(part.get("id", "")),
				"label": String(part.get("name", "?")) + " (" + _slot_label(String(slot_v)) + ")",
				"category": category, "klass": "character",
				"status": "in game, fitted: " + String(part.get("fitted_state", "?")),
				"source": String(part.get("source", "")),
				"apply": {"part_slot": String(slot_v), "part_id": String(part.get("id", ""))},
			})
	var mine: Dictionary = _user_templates.get(category, {})
	var names := mine.keys()
	names.sort()
	for template_name in names:
		out.append(mine[template_name])
	return out

## Library opens on the CURRENT look, which on startup is Eirie's saved
## default (Nanami face, red Toulouse hair, blue iris, dramatic lashes;
## Jay Dec 11 17:08). Never open on the first listed entry: that put
## "Eirie - original face" in the picker as if it were the default.
func _library_selected_entry_id(entries: Array) -> String:
	var want := ""
	match _library_category:
		"face":
			want = "nanami_face_default_note" if _template_face == "nanami" else _template_face
		"body":
			want = "body_" + _template_body
		"hair":
			want = "hair_" + String(_swaps.get("hair", "toulouse_red"))
		"eyes":
			want = "iris_" + String(_swaps.get("iris", "blue"))
		"skin":
			want = "skin_tone_" + String(_swaps.get("skin_tone", "authored"))
		"full_look":
			want = "eirie_new_look"
	for entry_v in entries:
		if String((entry_v as Dictionary).get("id", "")) == want:
			return want
	return String((entries[0] as Dictionary).get("id", "")) if not entries.is_empty() else ""

func _build_library_content() -> void:
	var box := _content_box
	_heading(box, "TEMPLATE LIBRARY")
	_note(box, "Named templates like WWE 2K face/body templates: real wrestler/character templates and WWE 2K CAW default male+female bases, plus MPFB/GNM sets. Pick a category, apply a template, or save what you have made as your own named template. Originals stay original; your edits save as separate named variants.")
	_picker_row(box, "Category", library_categories(), _library_category, func(id: String) -> void:
		_library_category = id
		_rebuild_content())
	var entries := library_entries(_library_category)
	_heading(box, _library_category.replace("_", " ").to_upper() + " TEMPLATES (" + str(entries.size()) + ")")
	var picker_entries: Array = []
	for entry_v in entries:
		var entry: Dictionary = entry_v
		picker_entries.append({"id": String(entry.get("id", "")), "label": String(entry.get("label", "?")) + "  [" + String(entry.get("klass", "")).replace("_", " ") + "]"})
	var selected_id := _library_selected_entry_id(entries)
	var picker := _picker_row(box, "Template", picker_entries, selected_id, func(_id: String) -> void: pass)
	var apply_button := Button.new()
	apply_button.text = "Apply selected template"
	apply_button.pressed.connect(func() -> void:
		if picker.item_count > 0 and picker.selected >= 0:
			apply_template(_library_category, String(picker.get_item_metadata(picker.selected))))
	box.add_child(apply_button)
	var detail := _entry_by_id(entries, selected_id)
	if not detail.is_empty():
		_note(box, "Selected (current look / Eirie default on open): " + String(detail.get("label", "")) + " — " + String(detail.get("status", "")) + ". " + String(detail.get("source", "")))
	_heading(box, "SAVE AS TEMPLATE")
	_note(box, "Saves the current " + _library_category.replace("_", " ") + " as your named template. It joins this category list and stays yours; nothing original is overwritten.")
	_template_name = LineEdit.new()
	_template_name.placeholder_text = "Name your template"
	_template_name.text = "My " + _library_category.replace("_", " ") + " template"
	box.add_child(_template_name)
	var save_button := Button.new()
	save_button.text = "Save as template"
	save_button.pressed.connect(func() -> void:
		save_as_template(_library_category, _template_name.text)
		_rebuild_content())
	box.add_child(save_button)
	var delete_button := Button.new()
	delete_button.text = "Delete my selected template"
	delete_button.pressed.connect(func() -> void:
		if picker.item_count > 0 and picker.selected >= 0:
			delete_user_template(_library_category, String(picker.get_item_metadata(picker.selected)))
			_rebuild_content())
	box.add_child(delete_button)
	_heading(box, "COLORS")
	for slot_v in _library.get("color_slots", []):
		var slot: Dictionary = slot_v
		_color_row(box, String(slot.get("id", "")), String(slot.get("label", "")))

func _color_row(box: VBoxContainer, slot: String, label_text: String) -> void:
	var row := HBoxContainer.new()
	var label := Label.new()
	label.text = label_text
	label.custom_minimum_size = Vector2(150, 0)
	row.add_child(label)
	var chip := ColorRect.new()
	chip.custom_minimum_size = Vector2(34, 22)
	chip.color = current_color(slot)
	row.add_child(chip)
	_color_chips[slot] = chip
	var picker := ColorPickerButton.new()
	picker.text = "Change"
	picker.color = current_color(slot)
	picker.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	picker.color_changed.connect(func(c: Color) -> void: set_color(slot, c))
	row.add_child(picker)
	var clear := Button.new()
	clear.text = "Preset"
	clear.pressed.connect(func() -> void:
		clear_color(slot)
		_rebuild_content())
	row.add_child(clear)
	box.add_child(row)

func current_color(slot: String) -> Color:
	var custom: Array = _colors.get(slot, [])
	if custom.size() >= 3:
		return Color(float(custom[0]), float(custom[1]), float(custom[2]))
	match slot:
		"skin":
			var e := _entry_by_id((_data.get("swaps", {}) as Dictionary).get("skin_tone", []), String(_swaps.get("skin_tone", "authored")))
			var t: Array = e.get("tint", [1, 1, 1])
			return Color(float(t[0]), float(t[1]), float(t[2]))
		"hair":
			var e2 := _entry_by_id((_data.get("swaps", {}) as Dictionary).get("hair", []), String(_swaps.get("hair", "toulouse_red")))
			var t2: Array = e2.get("tint", [1, 1, 1])
			return Color(float(t2[0]), float(t2[1]), float(t2[2]))
		"eyes":
			var e3 := _entry_by_id((_data.get("swaps", {}) as Dictionary).get("iris", []), String(_swaps.get("iris", "blue")))
			var t3: Array = e3.get("tint", [1, 1, 1])
			return Color(float(t3[0]), float(t3[1]), float(t3[2]))
	return Color.WHITE

func set_color(slot: String, color: Color) -> void:
	_colors[slot] = [color.r, color.g, color.b]
	if slot in ["clothing", "accessories"]:
		for part_slot in _parts.keys():
			var is_clothing := String(part_slot) in ATTIRE_SLOTS
			if (slot == "clothing") == is_clothing:
				(_parts[part_slot] as Dictionary)["color"] = [color.r, color.g, color.b]
	_apply_colors()
	if _color_chips.has(slot) and is_instance_valid(_color_chips[slot]):
		(_color_chips[slot] as ColorRect).color = color
	var fitted: int = (_material_surfaces.get(slot, []) as Array).size()
	_set_status(slot.capitalize() + " color set" + (" on the model." if fitted > 0 else " (recorded + preview chip; no fitted piece on the pilot yet, applies when the piece is fitted)."))

func clear_color(slot: String) -> void:
	_colors.erase(slot)
	_apply_all()
	_set_status(slot.capitalize() + " color back to preset.")

func _apply_colors() -> void:
	_apply_swaps()
	for slot in ["clothing", "accessories"]:
		var custom: Array = _colors.get(slot, [])
		if custom.size() >= 3:
			_tint_materials(slot, custom)

func _template_slice(category: String) -> Dictionary:
	match category:
		"face":
			return {"template_face": _template_face, "template_face_strength": _template_face_strength,
				"face_sliders": _face_values.duplicate(), "phenotype_preset": _phenotype_preset,
				"colors": {"eyes": _colors.get("eyes", [])}}
		"body":
			return {"template_body": _template_body, "template_body_strength": _template_body_strength,
				"body_sliders": _body_values.duplicate()}
		"hair":
			return {"swap_slot": "hair", "swap_id": String(_swaps.get("hair", "")),
				"colors": {"hair": _colors.get("hair", [])}}
		"eyes":
			return {"swaps": {"iris": String(_swaps.get("iris", "")), "lashes": String(_swaps.get("lashes", ""))},
				"colors": {"eyes": _colors.get("eyes", [])}}
		"skin":
			return {"swap_slot": "skin_tone", "swap_id": String(_swaps.get("skin_tone", "authored")),
				"colors": {"skin": _colors.get("skin", [])}}
		"clothing", "accessories":
			var slots: Array = ATTIRE_SLOTS if category == "clothing" else GEAR_SLOTS + ACCESSORY_SLOTS
			var parts: Dictionary = {}
			for slot in slots:
				if _parts.has(slot):
					parts[slot] = (_parts[slot] as Dictionary).duplicate(true)
			return {"parts": parts, "colors": {category: _colors.get(category, [])}}
		"full_look":
			return {"recipe": recipe_dict("template")}
	return {}

func save_as_template(category: String, template_name: String) -> bool:
	template_name = template_name.strip_edges()
	if template_name == "":
		template_name = "My " + category.replace("_", " ") + " template"
	if not _user_templates.has(category):
		_user_templates[category] = {}
	(_user_templates[category] as Dictionary)[template_name] = {
		"id": "user:" + category + ":" + template_name,
		"label": template_name, "category": category, "klass": "user",
		"sex": "any", "status": "my saved template", "morphable": true,
		"source": "saved in game " + Time.get_date_string_from_system(),
		"apply": _template_slice(category),
	}
	var ok := _write_user_templates()
	_set_status("Saved template '" + template_name + "' in " + category.replace("_", " ") + "." if ok else "Template save failed.")
	return ok

func delete_user_template(category: String, entry_id: String) -> bool:
	var mine: Dictionary = _user_templates.get(category, {})
	for template_name in mine.keys():
		if String((mine[template_name] as Dictionary).get("id", "")) == entry_id:
			mine.erase(template_name)
			_write_user_templates()
			_set_status("Deleted my template '" + String(template_name) + "'.")
			return true
	_set_status("Only your own saved templates can be deleted; library originals stay.")
	return false

func _load_user_templates() -> void:
	_user_templates.clear()
	if FileAccess.file_exists(TEMPLATE_SAVE_PATH):
		var parsed: Variant = JSON.parse_string(FileAccess.get_file_as_string(TEMPLATE_SAVE_PATH))
		if parsed is Dictionary:
			_user_templates = parsed

func _write_user_templates() -> bool:
	var f := FileAccess.open(TEMPLATE_SAVE_PATH, FileAccess.WRITE)
	if f == null:
		return false
	f.store_string(JSON.stringify(_user_templates, "\t"))
	f.close()
	return true

func apply_template(category: String, entry_id: String) -> bool:
	var entry := _entry_by_id(library_entries(category), entry_id)
	if entry.is_empty():
		_set_status("Template not found: " + entry_id)
		return false
	var a: Dictionary = entry.get("apply", {})
	var label := String(entry.get("label", entry_id))
	if a.has("caw_base") or a.has("mpfb_base") or a.has("gnm_base") or a.has("wrestler_template"):
		for key in ["caw_base", "mpfb_base", "gnm_base", "wrestler_template"]:
			if a.has(key):
				_applied_bases[key] = String(a[key])
		_set_status(label + ": slot chosen and recorded. " + String(entry.get("status", "")) + " — morphs/colors keep working on the current base until that base file lands; nothing faked.")
		return true
	if a.has("recipe"):
		_apply_recipe_dict(a["recipe"])
	elif a.has("test_character"):
		set_test_character(String(a["test_character"]))
	if a.has("template_face"):
		set_template_face(String(a["template_face"]))
	if a.has("template_face_strength"):
		_template_face_strength = float(a["template_face_strength"])
	if a.has("template_body"):
		set_template_body(String(a["template_body"]))
	if a.has("template_body_strength"):
		_template_body_strength = float(a["template_body_strength"])
	if a.has("phenotype_preset"):
		apply_phenotype_preset(String(a["phenotype_preset"]))
	# Saved sliders land after the preset so a named template restores
	# exactly what was saved, preset included.
	if a.has("face_sliders"):
		_face_values = (a["face_sliders"] as Dictionary).duplicate()
	if a.has("body_sliders"):
		_body_values = (a["body_sliders"] as Dictionary).duplicate()
	if a.has("swap_slot"):
		set_swap(String(a["swap_slot"]), String(a.get("swap_id", "")))
	if a.has("swaps"):
		for slot in (a["swaps"] as Dictionary).keys():
			set_swap(String(slot), String((a["swaps"] as Dictionary)[slot]))
	if a.has("part_slot"):
		select_part(String(a["part_slot"]), String(a.get("part_id", "")))
	if a.has("parts"):
		for slot in (a["parts"] as Dictionary).keys():
			_parts[slot] = ((a["parts"] as Dictionary)[slot] as Dictionary).duplicate(true)
	if a.has("skin_set"):
		_applied_bases["skin_set"] = String(a["skin_set"])
	if a.has("colors"):
		for slot in (a["colors"] as Dictionary).keys():
			var c: Array = (a["colors"] as Dictionary)[slot]
			if c.size() >= 3:
				_colors[slot] = c.duplicate()
	_apply_all()
	_apply_colors()
	_set_status("Applied template: " + label + " (" + String(entry.get("status", "")) + "). Slider work and colors stay editable on top.")
	return true

func _build_slider_content(kind: String, entries: Array) -> void:
	var box := _content_box
	_note(box, "Offsets ride on top of the selected template. Range -50 to +100, matching the dial library.")
	var values: Dictionary = _face_values if kind == "face" else _body_values
	var current_group := ""
	for entry_v in entries:
		var entry: Dictionary = entry_v
		var group := String(entry.get("group", ""))
		if _submenu != "all" and group != _submenu:
			continue
		if group != current_group:
			current_group = group
			_heading(box, group.to_upper())
		var row := HBoxContainer.new()
		var label := Label.new()
		label.text = String(entry.get("label", entry.get("id", "")))
		label.custom_minimum_size = Vector2(190, 0)
		label.add_theme_font_size_override("font_size", 14)
		row.add_child(label)
		var slider := HSlider.new()
		slider.min_value = float(entry.get("min", -0.5)) * 100.0
		slider.max_value = float(entry.get("max", 1.0)) * 100.0
		slider.step = 1.0
		slider.value = float(values.get(String(entry.get("id", "")), 0.0)) * 100.0
		slider.size_flags_horizontal = Control.SIZE_EXPAND_FILL
		var slider_id := String(entry.get("id", ""))
		slider.value_changed.connect(func(v: float) -> void:
			set_slider(kind, slider_id, v / 100.0, false))
		row.add_child(slider)
		_slider_controls[kind + ":" + slider_id] = slider
		box.add_child(row)

func _build_hair_eyes_content() -> void:
	var box := _content_box
	var swaps: Dictionary = _data.get("swaps", {})
	match _submenu:
		"hair":
			_heading(box, "HAIR")
			_note(box, "Toulouse hair fitted to the Genesis head and conformed to template/face morphs, colour variants or bald. Eirie's original hair stays selectable. More styles sit in the parts library (Cartoon Hair 50+ component, Tekken hair shelf) and fit per body next.")
			_swap_pickers["hair"] = _picker_row(box, "Hair", swaps.get("hair", []), String(_swaps["hair"]), func(id: String) -> void: set_swap("hair", id))
			_color_row(box, "hair", "Hair color")
			if _feature("phase2_catalogue"):
				_build_part_picker(box, "hairstyles")
		"iris":
			_heading(box, "EYES / IRIS")
			_note(box, "Iris design and colour swap on the eye material. Eye shape stays in Face sliders. Captivating Gaze texture library joins from the RenderHub lane once consumed.")
			_swap_pickers["iris"] = _picker_row(box, "Iris", swaps.get("iris", []), String(_swaps["iris"]), func(id: String) -> void: set_swap("iris", id))
			_color_row(box, "eyes", "Eye color")
		"lashes":
			_heading(box, "EYELASHES")
			_note(box, "Genesis eyelash mesh styles: natural (Eirie original), curled, long, dramatic, or none.")
			_swap_pickers["lashes"] = _picker_row(box, "Eyelashes", swaps.get("lashes", []), String(_swaps["lashes"]), func(id: String) -> void: set_swap("lashes", id))
		"brows":
			_build_gap_card(box, "brows")
		"face_paint":
			_build_gap_card(box, "face_paint")
		"skin":
			_heading(box, "SKIN TONE (TESTING TINTS)")
			_note(box, "Tint over the authored skin maps for tone testing on Eirie and her clone. Real skin-set swaps replace the maps; held skin sets are listed below and recorded in the recipe.")
			_swap_pickers["skin_tone"] = _picker_row(box, "Skin tone", swaps.get("skin_tone", []), String(_swaps.get("skin_tone", "authored")), func(id: String) -> void: set_swap("skin_tone", id))
			_color_row(box, "skin", "Skin color")
			_heading(box, "ANATOMY TEXTURE")
			_note(box, "Areola/vagina/skin-detail texture options. Authored Eirie anatomy is in game and tints with skin tone; other sets are named options with status in the data - map swap wiring owed where noted, nothing faked.")
			_swap_pickers["anatomy_texture"] = _picker_row(box, "Anatomy texture", swaps.get("anatomy_texture", []), String(_swaps.get("anatomy_texture", "authored_eirie")), func(id: String) -> void: set_swap("anatomy_texture", id))
			if _feature("phase2_catalogue"):
				_build_part_picker(box, "skin_sets")

func _build_gap_card(box: VBoxContainer, gap_id: String) -> void:
	var gap: Dictionary = (_data.get("gap_slots", {}) as Dictionary).get(gap_id, {})
	_heading(box, String(gap.get("label", gap_id)).to_upper() + " — EMPTY SLOT, PRIORITY FILL")
	_note(box, "Held today: " + str(int(gap.get("held", 0))) + " pieces. Nothing is faked in this slot; the fetch queue below is the fill job, organised the way 2K/Tekken organise theirs, as the starting base to build and tweak on top of.")
	_note(box, "Organisation: " + String(gap.get("organisation", "")))
	_heading(box, "FETCH QUEUE (BEST FREE / TOP-LEVEL FIRST)")
	for item_v in gap.get("fetch_queue", []):
		_note(box, "• " + String(item_v))
	_note(box, "Free/$0 priority stands. Paid items need explicit buy words. Claimed pieces land in the repo with source names and wire into this menu.")

func _slot_label(slot: String) -> String:
	return String(SLOT_LABELS.get(slot, slot.replace("_", " ").capitalize()))

func _slot_pieces(slot: String) -> Array:
	var out: Array = []
	for part_v in _catalogue.get("parts", []):
		var part: Dictionary = part_v
		if String(part.get("slot", "")) == slot:
			out.append(part)
	return out

func _slot_count(slot: String) -> int:
	return _slot_pieces(slot).size()

func _part_by_id(part_id: String) -> Dictionary:
	for part_v in _catalogue.get("parts", []):
		var part: Dictionary = part_v
		if String(part.get("id", "")) == part_id:
			return part
	return {}

func _build_catalogue_content() -> void:
	var box := _content_box
	if not _feature("phase2_catalogue"):
		_heading(box, "CATALOGUE PHASE")
		_note(box, "Attire, gear and accessories feed from the parts catalogue by slot in the next build phase.")
		return
	if _submenu == "identity":
		_heading(box, "PER-PLAYER IDENTITY")
		_note(box, "Same team colours/jersey family as the base kit, every player varies her look. Toggles save in the recipe.")
		for opt_v in _data.get("identity_options", []):
			var opt: Dictionary = opt_v
			var oid := String(opt.get("id", ""))
			var check := CheckBox.new()
			check.text = String(opt.get("label", oid))
			check.button_pressed = bool(_identity.get(oid, false))
			check.toggled.connect(func(on: bool) -> void: set_identity(oid, on))
			box.add_child(check)
		return
	if _submenu == "sport":
		_heading(box, "SPORT CONTEXT")
		_note(box, "Per-sport correct base gear. Cross-sport swaps stay player choice on the shelves, never the base. The cycling helmet is cycling gear only, never football.")
		_picker_row(box, "Sport", _data.get("sport_contexts", []), _sport_context, set_sport_context)
		var layer: Dictionary = (_catalogue.get("sport_layer", {}) as Dictionary).get(_sport_context, {})
		if not layer.is_empty():
			_note(box, String(layer.get("base_note", "")))
			_note(box, "Tagged pieces held: " + str(int(layer.get("tagged_parts", 0))) + ". Default parts: " + str(layer.get("default_parts", [])))
		return
	if _submenu == "sport_gaps":
		for gap_id in ["swimming", "golf", "fighting", "football_helmet_visor"]:
			_build_gap_card(box, gap_id)
		return
	_build_part_picker(box, _submenu)
	if _submenu == "elbow_pads":
		_build_gap_card(box, "elbow_pads")

func _build_part_picker(box: VBoxContainer, slot: String) -> void:
	var pieces := _slot_pieces(slot)
	_heading(box, _slot_label(slot).to_upper() + " (" + str(pieces.size()) + " HELD)")
	_note(box, "Bare body is the league default; None is always available. Pieces list by source name with fitted state and sport tags. A selection records in the recipe; mesh-on-pilot rendering only where a fitted GLB exists, never present unfitted as fitted.")
	var entries: Array = [{"id": "", "label": "None"}]
	for part_v in pieces:
		var part: Dictionary = part_v
		var who := String(part.get("girl_name", part.get("maker", "")))
		entries.append({"id": String(part.get("id", "")), "label": String(part.get("name", "?")) + (" — " + who if who != "" else "")})
	var selected: Dictionary = _parts.get(slot, {})
	_picker_row(box, _slot_label(slot), entries, String(selected.get("id", "")), func(id: String) -> void:
		select_part(slot, id)
		_rebuild_content())
	var part := _part_by_id(String(selected.get("id", "")))
	if not part.is_empty():
		var colourways: Array = [{"id": "original", "label": "Original"}]
		for i in int(part.get("reskin_variants", 0)):
			colourways.append({"id": "reskin_" + str(i + 1), "label": "Reskin variant " + str(i + 1)})
		if bool(part.get("team_kit_variant", false)):
			colourways.append({"id": "team_kit", "label": "Team kit colourway"})
		_picker_row(box, "Colourway", colourways, String(selected.get("colourway", "original")), func(id: String) -> void:
			set_colourway(slot, id))
		_color_row(box, "clothing" if slot in ATTIRE_SLOTS else "accessories",
			"Clothing color" if slot in ATTIRE_SLOTS else "Accessory color")
		_note(box, "Source: " + String(part.get("source", part.get("manifest", ""))))
		_note(box, "Fitted: " + String(part.get("fitted_state", "?")) + " on " + str(part.get("fitted_bodies", [])) + " | Sports: " + str(part.get("sports", [])) + " | Default for: " + str(part.get("sport_default_for", [])))
		_note(box, "Licence recorded: " + String(part.get("licence", "")))

func _build_depth_content() -> void:
	var box := _content_box
	if not _feature("phase4_depth"):
		_heading(box, "DEPTH PHASE")
		_note(box, "Component dial sets, swap-out library and deeper sources land in the depth build phase.")
		return
	match _submenu:
		"components":
			_heading(box, "COMPONENT DIAL SETS (ADDITIVE)")
			_note(box, "Components apply additively, never overwriting her own keys. Strength records in the recipe; SY200 dials already drive Face/Body sliders on this pilot. Art Theory / Alternative Genders / Adya / Gina / Captivating Gaze join once the RenderHub lane's packs are consumed.")
			for comp_v in _components.get("components", []):
				var comp: Dictionary = comp_v
				var cid := String(comp.get("id", ""))
				_strength_row(box, String(comp.get("name", cid)), float(_component_strengths.get(cid, 0.0)), func(v: float) -> void:
					set_component_strength(cid, v))
				_note(box, String(comp.get("maker", "")) + " | " + str(comp.get("category", [])) + " | " + String(comp.get("status", "")))
		"swap_library":
			_heading(box, "SWAP-OUT LIBRARY")
			_note(box, "Anything swapped out is saved as a named selectable template piece, organised like 2K, always gettable-back-to and usable on other models. Originals are never lost.")
			_note(box, "• Eirie — original face (template face, selectable in Template phase)")
			_note(box, "• Eirie — original hair, Toulouse authored (Hair & Eyes)")
			_note(box, "• Eirie — original iris (Hair & Eyes)")
			_note(box, "• Eirie — original lashes, natural (Hair & Eyes)")
			_note(box, "• Authored skin (skin tone slot)")
			for entry_v in _data.get("template_bodies", []):
				_note(box, "• Template body: " + String((entry_v as Dictionary).get("label", "")))
			for entry_v in _data.get("template_faces", []):
				_note(box, "• Template face: " + String((entry_v as Dictionary).get("label", "")))
		"sources":
			_heading(box, "DEEPER CUSTOMIZATION SOURCES")
			_note(box, "Studied structure vs implemented code, stated plainly. Fetch queue runs under the go-pull-it rule: top-level, decoded/extracted, landed in repo.")
			for src_v in _data.get("deeper_sources", []):
				var src: Dictionary = src_v
				_note(box, "• " + String(src.get("name", "")) + " — " + String(src.get("state", "")) + " | Use: " + String(src.get("use", "")))

func _build_finish_content() -> void:
	var box := _content_box
	match _submenu:
		"save_load":
			_heading(box, "SAVE RECIPE")
			_note(box, "Saves templates, strengths, every slider offset, swaps, attire/gear/accessory selections with colourways, identity toggles, sport context and component strengths as one reloadable recipe. Signed girls are never overwritten.")
			_recipe_name = LineEdit.new()
			_recipe_name.text = "My Created Player"
			_recipe_name.placeholder_text = "Created player name"
			box.add_child(_recipe_name)
			var save := Button.new()
			save.text = "Save created player"
			save.pressed.connect(func() -> void: save_recipe(_recipe_name.text))
			box.add_child(save)
			_heading(box, "LOAD / DELETE RECIPE")
			_recipe_picker = OptionButton.new()
			box.add_child(_recipe_picker)
			_refresh_recipe_picker()
			var load_button := Button.new()
			load_button.text = "Load selected recipe"
			load_button.pressed.connect(func() -> void:
				if _recipe_picker.item_count > 0 and _recipe_picker.selected >= 0:
					load_recipe(String(_recipe_picker.get_item_metadata(_recipe_picker.selected))))
			box.add_child(load_button)
			var delete_button := Button.new()
			delete_button.text = "Delete selected recipe"
			delete_button.pressed.connect(func() -> void:
				if _recipe_picker.item_count > 0 and _recipe_picker.selected >= 0:
					delete_recipe(String(_recipe_picker.get_item_metadata(_recipe_picker.selected))))
			box.add_child(delete_button)
		"summary":
			_heading(box, "FULL SUMMARY")
			_note(box, summary_text())
		"coverage":
			if not _feature("phase3_coverage"):
				_heading(box, "COVERAGE AUDIT")
				_note(box, "Slot-by-slot coverage audit lands in the coverage build phase.")
			else:
				_heading(box, "COVERAGE AUDIT (EVERY SLOT)")
				_note(box, coverage_text())

func summary_text() -> String:
	var lines: Array[String] = []
	lines.append("Testing character: " + _test_character)
	lines.append("Template body: " + _template_body + " @ " + str(_template_body_strength))
	lines.append("Template face: " + _template_face + " @ " + str(_template_face_strength))
	lines.append("Phenotype preset: " + _phenotype_preset)
	lines.append("Face offsets: " + str(_face_values))
	lines.append("Body offsets: " + str(_body_values))
	lines.append("Swaps: " + str(_swaps))
	lines.append("Sport context: " + _sport_context)
	lines.append("Identity: " + str(_identity))
	lines.append("Parts:")
	if _parts.is_empty():
		lines.append("  (none selected — bare default)")
	for slot in _parts.keys():
		var sel: Dictionary = _parts[slot]
		var part := _part_by_id(String(sel.get("id", "")))
		lines.append("  " + _slot_label(String(slot)) + ": " + String(part.get("name", sel.get("id", ""))) + " [" + String(sel.get("colourway", "original")) + "] fitted=" + String(part.get("fitted_state", "?")))
	lines.append("Component strengths: " + str(_component_strengths))
	lines.append("Custom colors: " + str(_colors))
	lines.append("Chosen bases (CAW/MPFB/GNM/wrestler): " + str(_applied_bases))
	for category_v in library_categories():
		var cid := String((category_v as Dictionary).get("id", ""))
		lines.append("Template library " + cid + ": " + str(library_entries(cid).size()) + " templates")
	return "\n".join(lines)

func coverage_summary() -> Dictionary:
	var counts: Dictionary = (_catalogue.get("counts", {}) as Dictionary).get("by_slot", {})
	return {
		"total_parts": int((_catalogue.get("counts", {}) as Dictionary).get("total", 0)),
		"by_slot": counts.duplicate(),
		"by_sport": ((_catalogue.get("counts", {}) as Dictionary).get("by_sport", {}) as Dictionary).duplicate(),
		"zero_slots": ["face_paint", "elbow_pads"],
		"sport_zero": ["swimming", "golf", "fighting"],
		"football_helmet_visor": 0,
	}

func coverage_text() -> String:
	var cov := coverage_summary()
	var lines: Array[String] = []
	lines.append("Catalogue parts held: " + str(cov["total_parts"]))
	var by_slot: Dictionary = cov["by_slot"]
	var slots := by_slot.keys()
	slots.sort()
	for slot in slots:
		var n := int(by_slot[slot])
		lines.append(_slot_label(String(slot)) + ": " + str(n) + ("  ← EMPTY, priority fill" if n == 0 else ""))
	lines.append("Sport gear held: " + str(cov["by_sport"]))
	lines.append("Football helmet/visor: 0 held, priority fill. Kit colourways owed: 39.")
	lines.append("Every slot above is reachable in Attire / Gear / Accessories / Hair & Eyes. Empties name their fetch queue in-UI.")
	return "\n".join(lines)

# ---------------------------------------------------------------- stage

func _build_stage() -> void:
	var viewport: SubViewport = find_child("CreatorViewport", true, false)
	var env := Environment.new()
	env.background_mode = Environment.BG_COLOR
	env.background_color = Color(0.82, 0.86, 0.92)
	env.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
	env.ambient_light_color = Color(0.72, 0.76, 0.88)
	env.ambient_light_energy = 0.75
	env.tonemap_mode = Environment.TONE_MAPPER_AGX
	var world_env := WorldEnvironment.new()
	world_env.environment = env
	viewport.add_child(world_env)
	var key := DirectionalLight3D.new()
	key.rotation_degrees = Vector3(-48, -28, 0)
	key.light_energy = 1.05
	key.shadow_enabled = true
	viewport.add_child(key)
	var fill := DirectionalLight3D.new()
	fill.rotation_degrees = Vector3(-18, 135, 0)
	fill.light_energy = 0.32
	fill.light_color = Color(0.65, 0.75, 1.0)
	viewport.add_child(fill)
	var floor_mesh := MeshInstance3D.new()
	var disc := CylinderMesh.new()
	disc.top_radius = 1.05
	disc.bottom_radius = 1.05
	disc.height = 0.05
	var floor_mat := StandardMaterial3D.new()
	floor_mat.albedo_color = Color(0.62, 0.66, 0.72)
	floor_mat.metallic = 0.35
	floor_mat.roughness = 0.35
	disc.material = floor_mat
	floor_mesh.mesh = disc
	floor_mesh.position.y = -0.025
	viewport.add_child(floor_mesh)
	_turntable = Node3D.new()
	_turntable.name = "CreatorTurntable"
	viewport.add_child(_turntable)
	_camera = Camera3D.new()
	_camera.fov = 34.0
	viewport.add_child(_camera)
	_camera.current = true
	set_camera_view("front")

func set_camera_view(view_name: String) -> void:
	_view = view_name
	if _camera == null:
		return
	match view_name:
		"face":
			_camera.position = Vector3(0, 1.66, 0.82)
			_camera.look_at(Vector3(0, 1.62, 0), Vector3.UP)
		"left":
			_camera.position = Vector3(-4.4, 1.0, 0)
			_camera.look_at(Vector3(0, 0.95, 0), Vector3.UP)
		"right":
			_camera.position = Vector3(4.4, 1.0, 0)
			_camera.look_at(Vector3(0, 0.95, 0), Vector3.UP)
		"back":
			_camera.position = Vector3(0, 1.0, -4.6)
			_camera.look_at(Vector3(0, 0.95, 0), Vector3.UP)
		_:
			_camera.position = Vector3(0, 1.02, 4.6)
			_camera.look_at(Vector3(0, 0.95, 0), Vector3.UP)

func _load_model() -> void:
	var path := String((_data.get("pilot", {}) as Dictionary).get("model", "res://models/creator_pilot_eirie.glb"))
	if ResourceLoader.exists(path):
		var ps: PackedScene = load(path)
		if ps != null:
			_model = ps.instantiate() as Node3D
	if _model == null:
		var doc := GLTFDocument.new()
		var state := GLTFState.new()
		if doc.append_from_file(ProjectSettings.globalize_path(path), state) == OK:
			_model = doc.generate_scene(state) as Node3D
	if _model == null:
		_set_status("Creator pilot model failed to load: " + path)
		push_error("PlayerCreator: model failed to load " + path)
		return
	_turntable.add_child(_model)
	_collect_model_parts(_model)
	print("PlayerCreator: meshes=", _mesh_by_name.keys(), " dials=", _dial_targets.size())

func _collect_model_parts(root: Node) -> void:
	var stack: Array[Node] = [root]
	while not stack.is_empty():
		var node: Node = stack.pop_back()
		for child in node.get_children():
			stack.append(child)
		if node is MeshInstance3D:
			var mi := node as MeshInstance3D
			_mesh_by_name[mi.name] = mi
			if mi.mesh != null:
				for i in mi.mesh.get_blend_shape_count():
					var morph_name := String(mi.mesh.get_blend_shape_name(i))
					if not _dial_targets.has(morph_name):
						_dial_targets[morph_name] = []
					_dial_targets[morph_name].append([mi, i])
				for surface in mi.mesh.get_surface_count():
					var mat := mi.get_surface_override_material(surface)
					if mat == null:
						mat = mi.mesh.surface_get_material(surface)
					if mat == null:
						continue
					var mat_name := mat.resource_name
					var slot := ""
					if "Irises" in mat_name or "Pupils" in mat_name:
						slot = "iris"
					elif "Eyelashes" in mat_name:
						slot = "lashes"
					elif "Hair" in mat_name or mat_name.begins_with("Base-"):
						slot = "hair"
					elif "Top" in mat_name or "Shirt" in mat_name or "Pants" in mat_name or "Skirt" in mat_name or "Dress" in mat_name or "Outfit" in mat_name or "Cloth" in mat_name or "Jersey" in mat_name or "Shorts" in mat_name or "Bra" in mat_name:
						slot = "clothing"
					elif "Hat" in mat_name or "Glasses" in mat_name or "Necklace" in mat_name or "Belt" in mat_name or "Wrist" in mat_name or "Knee" in mat_name or "Elbow" in mat_name or "Glove" in mat_name or "Shoe" in mat_name or "Boot" in mat_name or "Mask" in mat_name or "Helmet" in mat_name:
						slot = "accessories"
					elif mat_name.begins_with("Torso") or mat_name.begins_with("Face") or mat_name.begins_with("Lips") or mat_name.begins_with("Legs") or mat_name.begins_with("Arms") or mat_name.begins_with("EyeSocket") or mat_name.begins_with("Fingernails") or mat_name.begins_with("Toenails"):
						slot = "skin_tone"
					if slot != "":
						if not _material_surfaces.has(slot):
							_material_surfaces[slot] = []
						_material_surfaces[slot].append([mi, surface, mat])

# ------------------------------------------------------------- applying

var _missing_dial_warned: Dictionary = {}

func _set_morph(key: String, value: float) -> void:
	if not _dial_targets.has(key):
		# Loud, not silent: a stand-in GLB without tpl_face_nanami showed
		# Eirie's baked old face while state said Nanami (Dec 11 proof).
		if not _missing_dial_warned.has(key):
			_missing_dial_warned[key] = true
			push_warning("Creator pilot GLB is missing dial " + key + " - picture will NOT match the selected template. Use creator_pilot_eirie.glb (69 dials).")
		return
	for target in _dial_targets.get(key, []):
		(target[0] as MeshInstance3D).set_blend_shape_value(int(target[1]), value)

func _entry_by_id(entries: Array, id: String) -> Dictionary:
	for entry_v in entries:
		var entry: Dictionary = entry_v
		if String(entry.get("id", "")) == id:
			return entry
	return {}

func _apply_templates() -> void:
	for entry_v in _data.get("template_bodies", []):
		var entry: Dictionary = entry_v
		_set_morph(String(entry.get("key", "")), _template_body_strength if String(entry.get("id", "")) == _template_body else 0.0)
	for entry_v in _data.get("template_faces", []):
		var entry: Dictionary = entry_v
		_set_morph(String(entry.get("key", "")), _template_face_strength if String(entry.get("id", "")) == _template_face else 0.0)

func _apply_sliders() -> void:
	for entry_v in _data.get("face_sliders", []):
		var entry: Dictionary = entry_v
		_set_morph(String(entry.get("key", "")), float(_face_values.get(String(entry.get("id", "")), 0.0)))
	for entry_v in _data.get("body_sliders", []):
		var entry: Dictionary = entry_v
		_set_morph(String(entry.get("key", "")), float(_body_values.get(String(entry.get("id", "")), 0.0)))

func _tint_materials(slot: String, tint: Array) -> void:
	var color := Color(float(tint[0]), float(tint[1]), float(tint[2])) if tint.size() >= 3 else Color.WHITE
	for item in _material_surfaces.get(slot, []):
		var mi := item[0] as MeshInstance3D
		var surface := int(item[1])
		var original := item[2] as Material
		var mat := mi.get_surface_override_material(surface)
		if mat == null or mat == original:
			mat = original.duplicate()
			mi.set_surface_override_material(surface, mat)
		if mat is BaseMaterial3D:
			(mat as BaseMaterial3D).albedo_color = color

func _apply_swaps() -> void:
	var swaps: Dictionary = _data.get("swaps", {})
	var iris := _entry_by_id(swaps.get("iris", []), String(_swaps.get("iris", "authored")))
	_tint_materials("iris", iris.get("tint", [1, 1, 1]))
	var skin := _entry_by_id(swaps.get("skin_tone", []), String(_swaps.get("skin_tone", "authored")))
	_tint_materials("skin_tone", skin.get("tint", [1, 1, 1]))
	var hair_entry := _entry_by_id(swaps.get("hair", []), String(_swaps.get("hair", "toulouse_authored")))
	_tint_materials("hair", hair_entry.get("tint", [1, 1, 1]))
	# Free color overrides ride on top of preset tints.
	for pair in [["eyes", "iris"], ["skin", "skin_tone"], ["hair", "hair"]]:
		var custom: Array = _colors.get(pair[0], [])
		if custom.size() >= 3:
			_tint_materials(pair[1], custom)
	for mesh_name in _mesh_by_name.keys():
		if "Hair" in String(mesh_name):
			(_mesh_by_name[mesh_name] as MeshInstance3D).visible = not bool(hair_entry.get("hidden", false))
	var lash_entry := _entry_by_id(swaps.get("lashes", []), String(_swaps.get("lashes", "natural")))
	for morph_name in ["PHMEyelashesCurl", "PHMEyelashesLengthUpper", "PHMEyelashesLengthLower", "PHMEyelashesTopPoint"]:
		_set_morph(morph_name, float((lash_entry.get("morphs", {}) as Dictionary).get(morph_name, 0.0)))
	for mesh_name in _mesh_by_name.keys():
		if "Eyelashes" in String(mesh_name):
			(_mesh_by_name[mesh_name] as MeshInstance3D).visible = not bool(lash_entry.get("hidden", false))

func _apply_all() -> void:
	_apply_templates()
	_apply_sliders()
	_apply_swaps()

func set_test_character(id: String) -> void:
	var entry := _entry_by_id(_data.get("test_characters", []), id)
	if entry.is_empty():
		return
	_test_character = id
	var recipe: Dictionary = entry.get("recipe", {})
	_template_body = String(recipe.get("template_body", "eirie"))
	_template_face = String(recipe.get("template_face", "nanami"))
	_template_body_strength = float(recipe.get("template_body_strength", 1.0))
	_template_face_strength = float(recipe.get("template_face_strength", 1.0))
	_face_values = (recipe.get("face_sliders", {}) as Dictionary).duplicate()
	_body_values = (recipe.get("body_sliders", {}) as Dictionary).duplicate()
	_swaps = (recipe.get("swaps", {}) as Dictionary).duplicate()
	_phenotype_preset = "none"
	_apply_all()
	_set_status("Testing character: " + String(entry.get("label", id)) + ".")
	_rebuild_content()

func apply_phenotype_preset(id: String) -> void:
	var preset := _entry_by_id(_data.get("phenotype_presets", []), id)
	if preset.is_empty():
		return
	_phenotype_preset = id
	_face_values = (preset.get("face", {}) as Dictionary).duplicate()
	_body_values = (preset.get("body", {}) as Dictionary).duplicate()
	_apply_sliders()
	_set_status("Phenotype preset: " + String(preset.get("label", id)) + ".")

func set_template_body(id: String) -> void:
	_template_body = id
	_apply_templates()
	_sync_picker(_template_body_picker, id)
	_set_status("Body template: %s. Body slider offsets kept on top." % id.capitalize())

func set_template_face(id: String) -> void:
	if id == "eirie":
		id = "eirie_original_face"
	_template_face = id
	_apply_templates()
	_sync_picker(_template_face_picker, id)
	_set_status("Face template: %s. Face sculpt offsets kept on top." % id.capitalize())

func set_slider(kind: String, id: String, value: float, update_control := true) -> void:
	if kind == "face":
		_face_values[id] = value
	else:
		_body_values[id] = value
	_apply_sliders()
	if update_control:
		var control: HSlider = _slider_controls.get(kind + ":" + id)
		if control != null:
			control.set_value_no_signal(value * 100.0)

func set_swap(slot: String, id: String) -> void:
	_swaps[slot] = id
	_apply_swaps()
	_sync_picker(_swap_pickers.get(slot), id)
	_set_status("%s swap: %s." % [slot.capitalize(), id.replace("_", " ").capitalize()])

func select_part(slot: String, part_id: String) -> void:
	if part_id == "":
		_parts.erase(slot)
		_set_status(_slot_label(slot) + ": None (bare default).")
		return
	_parts[slot] = {"id": part_id, "colourway": "original"}
	var part := _part_by_id(part_id)
	_set_status(_slot_label(slot) + ": " + String(part.get("name", part_id)) + " recorded (fitted: " + String(part.get("fitted_state", "?")) + ").")

func set_colourway(slot: String, colourway: String) -> void:
	if _parts.has(slot):
		(_parts[slot] as Dictionary)["colourway"] = colourway
		_set_status(_slot_label(slot) + " colourway: " + colourway + ".")

func set_identity(option_id: String, on: bool) -> void:
	_identity[option_id] = on
	_set_status("Identity " + option_id.replace("_", " ") + ": " + ("on" if on else "off") + ".")

func set_sport_context(sport: String) -> void:
	_sport_context = sport
	var layer: Dictionary = (_catalogue.get("sport_layer", {}) as Dictionary).get(sport, {})
	for part_id_v in layer.get("default_parts", []):
		var part := _part_by_id(String(part_id_v))
		if not part.is_empty():
			select_part(String(part.get("slot", "")), String(part_id_v))
	_set_status("Sport context: " + sport + ". Per-sport defaults applied; cross-sport pieces stay selectable on their shelves.")
	if _phase == "gear" and _submenu == "sport":
		_rebuild_content()

func set_component_strength(component_id: String, value: float) -> void:
	_component_strengths[component_id] = value

func reset_offsets() -> void:
	_face_values.clear()
	_body_values.clear()
	_phenotype_preset = "none"
	for control_v in _slider_controls.values():
		(control_v as HSlider).set_value_no_signal(0.0)
	_apply_sliders()
	_set_status("Slider offsets reset. Templates and swaps kept.")

func _sync_picker(picker: OptionButton, id: String) -> void:
	if picker == null or not is_instance_valid(picker):
		return
	for i in picker.item_count:
		if String(picker.get_item_metadata(i)) == id:
			picker.select(i)
			return

func _set_status(text: String) -> void:
	if _status != null:
		_status.text = text
	print("PlayerCreator: ", text)

# -------------------------------------------------------------- recipes

func recipe_dict(recipe_name: String) -> Dictionary:
	return {
		"recipe_version": 3,
		"name": recipe_name,
		"pilot": String((_data.get("pilot", {}) as Dictionary).get("id", "eirie")),
		"test_character": _test_character,
		"template_body": _template_body,
		"template_face": _template_face,
		"template_body_strength": _template_body_strength,
		"template_face_strength": _template_face_strength,
		"phenotype_preset": _phenotype_preset,
		"face_sliders": _face_values.duplicate(),
		"body_sliders": _body_values.duplicate(),
		"swaps": _swaps.duplicate(),
		"parts": _parts.duplicate(true),
		"identity": _identity.duplicate(),
		"sport_context": _sport_context,
		"component_strengths": _component_strengths.duplicate(),
		"colors": _colors.duplicate(true),
		"applied_bases": _applied_bases.duplicate(),
	}

func _load_recipes() -> void:
	_recipes.clear()
	if FileAccess.file_exists(SAVE_PATH):
		var parsed: Variant = JSON.parse_string(FileAccess.get_file_as_string(SAVE_PATH))
		if parsed is Dictionary:
			_recipes = parsed

func _refresh_recipe_picker() -> void:
	if _recipe_picker == null or not is_instance_valid(_recipe_picker):
		return
	_recipe_picker.clear()
	var names := _recipes.keys()
	names.sort()
	for recipe_name in names:
		var idx := _recipe_picker.item_count
		_recipe_picker.add_item(String(recipe_name), idx)
		_recipe_picker.set_item_metadata(idx, String(recipe_name))

func _write_recipes() -> bool:
	var f := FileAccess.open(SAVE_PATH, FileAccess.WRITE)
	if f == null:
		return false
	f.store_string(JSON.stringify(_recipes, "\t"))
	f.close()
	return true

func save_recipe(recipe_name: String) -> bool:
	recipe_name = recipe_name.strip_edges()
	if recipe_name == "":
		recipe_name = "My Created Player"
	_recipes[recipe_name] = recipe_dict(recipe_name)
	if not _write_recipes():
		_set_status("Recipe save failed: cannot open player profile save.")
		return false
	_refresh_recipe_picker()
	_sync_picker(_recipe_picker, recipe_name)
	_set_status("Saved recipe '%s' to the player profile." % recipe_name)
	return true

func delete_recipe(recipe_name: String) -> bool:
	_load_recipes()
	if not _recipes.has(recipe_name):
		return false
	_recipes.erase(recipe_name)
	var ok := _write_recipes()
	_refresh_recipe_picker()
	_set_status("Deleted recipe '%s'." % recipe_name)
	return ok

func load_recipe(recipe_name: String) -> bool:
	_load_recipes()
	var recipe: Dictionary = _recipes.get(recipe_name, {})
	if recipe.is_empty():
		_set_status("Recipe not found: " + recipe_name)
		return false
	_test_character = String(recipe.get("test_character", "eirie_main"))
	_template_body = String(recipe.get("template_body", "eirie"))
	_template_face = String(recipe.get("template_face", "nanami"))
	if _template_face == "eirie":
		_template_face = "eirie_original_face"
	_template_body_strength = float(recipe.get("template_body_strength", 1.0))
	_template_face_strength = float(recipe.get("template_face_strength", 1.0))
	_phenotype_preset = String(recipe.get("phenotype_preset", "none"))
	_face_values = (recipe.get("face_sliders", {}) as Dictionary).duplicate()
	_body_values = (recipe.get("body_sliders", {}) as Dictionary).duplicate()
	_swaps = (recipe.get("swaps", {}) as Dictionary).duplicate()
	if not _swaps.has("skin_tone"):
		_swaps["skin_tone"] = "authored"
	_parts = (recipe.get("parts", {}) as Dictionary).duplicate(true)
	_identity = (recipe.get("identity", {}) as Dictionary).duplicate()
	_sport_context = String(recipe.get("sport_context", "none"))
	_component_strengths = (recipe.get("component_strengths", {}) as Dictionary).duplicate()
	_colors = (recipe.get("colors", {}) as Dictionary).duplicate(true)
	_applied_bases = (recipe.get("applied_bases", {}) as Dictionary).duplicate()
	if _recipe_name != null:
		_recipe_name.text = recipe_name
	_apply_all()
	_apply_colors()
	_rebuild_content()
	_set_status("Loaded recipe '%s'." % recipe_name)
	return true

func _apply_recipe_dict(recipe: Dictionary) -> void:
	_template_body = String(recipe.get("template_body", _template_body))
	_template_face = String(recipe.get("template_face", _template_face))
	if _template_face == "eirie":
		_template_face = "eirie_original_face"
	_template_body_strength = float(recipe.get("template_body_strength", 1.0))
	_template_face_strength = float(recipe.get("template_face_strength", 1.0))
	_face_values = (recipe.get("face_sliders", {}) as Dictionary).duplicate()
	_body_values = (recipe.get("body_sliders", {}) as Dictionary).duplicate()
	var recipe_swaps: Dictionary = recipe.get("swaps", {})
	for slot in recipe_swaps.keys():
		_swaps[slot] = String(recipe_swaps[slot])
	if recipe.has("parts"):
		_parts = (recipe.get("parts", {}) as Dictionary).duplicate(true)
	if recipe.has("colors"):
		_colors = (recipe.get("colors", {}) as Dictionary).duplicate(true)
	_apply_all()
	_apply_colors()

func dial_count() -> int:
	return _dial_targets.size()

func has_dial(key: String) -> bool:
	return _dial_targets.has(key)

func current_recipe_for_test() -> Dictionary:
	return recipe_dict(_recipe_name.text if _recipe_name != null else "Test")
