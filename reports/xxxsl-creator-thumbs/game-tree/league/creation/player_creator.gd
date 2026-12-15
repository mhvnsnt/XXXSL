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

const DATA_PATH := "res://league/data/player_creator.json"
const CATALOGUE_PATH := "res://league/data/parts_catalogue.json"
const COMPONENTS_PATH := "res://league/data/components.json"
const SAVE_PATH := "user://created_players.json"
const THUMB_DIR := "res://league/data/part_thumbs"
const RECOLOUR_SWATCHES := [["original", Color(1,1,1)], ["crimson", Color(0.85,0.12,0.18)], ["royal_blue", Color(0.15,0.3,0.95)], ["emerald", Color(0.1,0.75,0.4)], ["gold", Color(1.0,0.78,0.16)], ["jet_black", Color(0.08,0.08,0.1)], ["hot_pink", Color(1.0,0.25,0.65)], ["violet", Color(0.55,0.25,0.95)], ["teal", Color(0.1,0.8,0.8)], ["orange", Color(1.0,0.5,0.1)], ["white", Color(0.97,0.97,0.97)]]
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
# Full CAS flow state (start -> save), all saved in the recipe.
var _persona := {"name": "Eirie", "nickname": "", "hometown": "", "team": "Free Agent", "alignment": "Face", "crowd": "Cheer", "weight_class": "Heavyweight", "height_cm": 175, "age": 25}
var _entrance := {"motion": "confident_walk", "music": "none_held", "stage": "league_island", "lighting": "gold_spot", "pyro": "none", "victory": "arms_raised", "champion": "same"}
var _moveset := {"style": "balanced", "signature": "walk_formal", "finisher": "spell_simple", "taunt": "dance_loop", "comeback": "jog_forward", "walk": "walk_loop", "idle": "idle_loop"}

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
var _recipe_picker: OptionButton
var _recipes: Dictionary = {}
var _view := "front"
var _submenu_list: VBoxContainer
var _submenu_buttons: Dictionary = {}
var _name_plate: Label
var _rotate := false
var _thumb_cache: Dictionary = {}
var _content_scroll: ScrollContainer

func _ready() -> void:
	_data = _load_json(DATA_PATH)
	_catalogue = _load_json(CATALOGUE_PATH)
	_components = _load_json(COMPONENTS_PATH)
	_data["creator_phases"] = [
		{"id": "start", "label": "Start", "camera": "front"},
		{"id": "template", "label": "Template", "camera": "front"},
		{"id": "persona", "label": "Name", "camera": "front"},
		{"id": "face", "label": "Face", "camera": "face"},
		{"id": "body", "label": "Body", "camera": "front"},
		{"id": "hair_eyes", "label": "Hair", "camera": "face"},
		{"id": "attire", "label": "Attire", "camera": "front"},
		{"id": "gear", "label": "Gear", "camera": "front"},
		{"id": "accessories", "label": "Extras", "camera": "front"},
		{"id": "entrance", "label": "Entrance", "camera": "front"},
		{"id": "moveset", "label": "Moveset", "camera": "front"},
		{"id": "depth", "label": "Depth", "camera": "front"},
		{"id": "finish", "label": "Save", "camera": "front"},
	]
	_build_ui()
	_build_stage()
	_load_model()
	_apply_all()
	_load_recipes()
	set_phase("start")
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

const CAS_GOLD := Color(1.0, 0.78, 0.16)
const CAS_BG := Color(0.035, 0.04, 0.065)
const CAS_PANEL := Color(0.07, 0.08, 0.12, 0.96)
const CAS_ROW := Color(0.11, 0.12, 0.17)
const CAS_TEXT := Color(0.92, 0.94, 0.98)
const CAS_MUTED := Color(0.62, 0.68, 0.80)

func _cas_style(bg: Color, border: Color = Color(0,0,0,0), bw: int = 0, radius: int = 3) -> StyleBoxFlat:
	var st := StyleBoxFlat.new()
	st.bg_color = bg
	st.border_color = border
	st.set_border_width_all(bw)
	st.set_corner_radius_all(radius)
	st.content_margin_left = 12
	st.content_margin_right = 12
	st.content_margin_top = 7
	st.content_margin_bottom = 7
	return st

func _cas_button(b: Button, selected: bool = false, font_size: int = 16) -> void:
	b.add_theme_font_size_override("font_size", font_size)
	b.add_theme_color_override("font_color", Color(0.05, 0.05, 0.08) if selected else CAS_TEXT)
	b.add_theme_color_override("font_hover_color", Color(0.05, 0.05, 0.08))
	b.add_theme_color_override("font_pressed_color", Color(0.05, 0.05, 0.08))
	b.add_theme_stylebox_override("normal", _cas_style(CAS_GOLD if selected else CAS_ROW))
	b.add_theme_stylebox_override("hover", _cas_style(Color(1.0, 0.86, 0.35)))
	b.add_theme_stylebox_override("pressed", _cas_style(CAS_GOLD))
	b.add_theme_stylebox_override("focus", _cas_style(Color(0,0,0,0), CAS_GOLD, 2))

func _build_ui() -> void:
	# WWE 2K CAS editor layout, our own code: top phase tabs, left
	# category/sub-menu list, character large on the right, bottom
	# controller-prompt bar. Deeper systems ride in the same menus.
	set_anchors_preset(Control.PRESET_FULL_RECT)
	var bg := ColorRect.new()
	bg.color = CAS_BG
	bg.set_anchors_preset(Control.PRESET_FULL_RECT)
	add_child(bg)
	var root_box := VBoxContainer.new()
	root_box.set_anchors_preset(Control.PRESET_FULL_RECT)
	root_box.add_theme_constant_override("separation", 0)
	add_child(root_box)

	# --- top bar: title + phase tabs (2K CAS header) ---
	var top := PanelContainer.new()
	top.add_theme_stylebox_override("panel", _cas_style(Color(0.05, 0.055, 0.09), CAS_GOLD, 0))
	root_box.add_child(top)
	var top_row := HBoxContainer.new()
	top_row.add_theme_constant_override("separation", 8)
	top.add_child(top_row)
	var title := Label.new()
	title.text = "CREATE-A-PLAYER"
	title.add_theme_font_size_override("font_size", 22)
	title.add_theme_color_override("font_color", CAS_GOLD)
	top_row.add_child(title)
	var tabs := HBoxContainer.new()
	tabs.add_theme_constant_override("separation", 4)
	tabs.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	tabs.alignment = BoxContainer.ALIGNMENT_CENTER
	top_row.add_child(tabs)
	for phase_v in _data.get("creator_phases", []):
		var phase: Dictionary = phase_v
		var pid := String(phase.get("id", ""))
		var b := Button.new()
		b.text = String(phase.get("label", pid)).to_upper()
		b.pressed.connect(set_phase.bind(pid))
		_cas_button(b, false, 12)
		tabs.add_child(b)
		_phase_buttons[pid] = b
	var back := Button.new()
	back.text = "BACK TO HUB"
	_cas_button(back, false, 14)
	back.pressed.connect(func() -> void: get_tree().change_scene_to_file(HUB_SCENE))
	top_row.add_child(back)
	var stripe := ColorRect.new()
	stripe.color = CAS_GOLD
	stripe.custom_minimum_size = Vector2(0, 3)
	root_box.add_child(stripe)

	var main := HBoxContainer.new()
	main.add_theme_constant_override("separation", 0)
	main.size_flags_vertical = Control.SIZE_EXPAND_FILL
	root_box.add_child(main)

	# --- left CAS menu panel: phase title, sub-menu list, options ---
	var panel := PanelContainer.new()
	panel.custom_minimum_size = Vector2(610, 0)
	panel.size_flags_vertical = Control.SIZE_EXPAND_FILL
	panel.add_theme_stylebox_override("panel", _cas_style(CAS_PANEL))
	main.add_child(panel)
	var panel_box := VBoxContainer.new()
	panel_box.add_theme_constant_override("separation", 7)
	panel.add_child(panel_box)
	_phase_title = Label.new()
	_phase_title.add_theme_font_size_override("font_size", 30)
	_phase_title.add_theme_color_override("font_color", CAS_TEXT)
	panel_box.add_child(_phase_title)
	var crumb := Label.new()
	crumb.text = "CREATE-A-PLAYER  ›  EDIT APPEARANCE"
	crumb.add_theme_font_size_override("font_size", 13)
	crumb.add_theme_color_override("font_color", CAS_GOLD)
	panel_box.add_child(crumb)
	_submenu_list = VBoxContainer.new()
	_submenu_list.add_theme_constant_override("separation", 3)
	panel_box.add_child(_submenu_list)
	# Hidden picker kept for API/test compatibility; list above is the UI.
	_submenu_picker = OptionButton.new()
	_submenu_picker.visible = false
	_submenu_picker.item_selected.connect(func(idx: int) -> void:
		set_submenu(String(_submenu_picker.get_item_metadata(idx))))
	panel_box.add_child(_submenu_picker)
	var divider := ColorRect.new()
	divider.color = Color(0.25, 0.28, 0.38)
	divider.custom_minimum_size = Vector2(0, 2)
	panel_box.add_child(divider)
	var scroll := ScrollContainer.new()
	_content_scroll = scroll
	scroll.horizontal_scroll_mode = ScrollContainer.SCROLL_MODE_DISABLED
	scroll.size_flags_vertical = Control.SIZE_EXPAND_FILL
	panel_box.add_child(scroll)
	_content_box = VBoxContainer.new()
	_content_box.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_content_box.add_theme_constant_override("separation", 6)
	scroll.add_child(_content_box)
	var phase_nav := HBoxContainer.new()
	phase_nav.add_theme_constant_override("separation", 6)
	panel_box.add_child(phase_nav)
	var prev_b := Button.new()
	prev_b.text = "◀  PREV PHASE"
	prev_b.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_cas_button(prev_b, false, 14)
	prev_b.pressed.connect(func() -> void: _step_phase(-1))
	phase_nav.add_child(prev_b)
	var next_b := Button.new()
	next_b.text = "NEXT PHASE  ▶"
	next_b.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_cas_button(next_b, true, 14)
	next_b.pressed.connect(func() -> void: _step_phase(1))
	phase_nav.add_child(next_b)

	# --- right stage: character large, name plate, camera row ---
	var stage_box := VBoxContainer.new()
	stage_box.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	stage_box.size_flags_vertical = Control.SIZE_EXPAND_FILL
	stage_box.add_theme_constant_override("separation", 0)
	main.add_child(stage_box)
	_name_plate = Label.new()
	_name_plate.text = "EIRIE"
	_name_plate.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_name_plate.add_theme_font_size_override("font_size", 26)
	_name_plate.add_theme_color_override("font_color", CAS_TEXT)
	stage_box.add_child(_name_plate)
	var viewport_container := SubViewportContainer.new()
	viewport_container.stretch = true
	viewport_container.size_flags_vertical = Control.SIZE_EXPAND_FILL
	viewport_container.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	stage_box.add_child(viewport_container)
	var viewport := SubViewport.new()
	viewport.name = "CreatorViewport"
	viewport.size = Vector2i(900, 820)
	viewport.render_target_update_mode = SubViewport.UPDATE_ALWAYS
	viewport_container.add_child(viewport)
	viewport.set_meta("is_creator_viewport", true)
	var view_row := HBoxContainer.new()
	view_row.alignment = BoxContainer.ALIGNMENT_CENTER
	view_row.add_theme_constant_override("separation", 5)
	stage_box.add_child(view_row)
	for view_name in ["front", "face", "left", "right", "back"]:
		var b := Button.new()
		b.text = view_name.to_upper()
		_cas_button(b, view_name == "front", 13)
		b.pressed.connect(set_camera_view.bind(view_name))
		view_row.add_child(b)
	var rot := Button.new()
	rot.text = "ROTATE"
	_cas_button(rot, false, 13)
	rot.pressed.connect(func() -> void: _rotate = not _rotate)
	view_row.add_child(rot)

	# --- bottom prompt bar (2K CAS footer) ---
	var footer := PanelContainer.new()
	footer.add_theme_stylebox_override("panel", _cas_style(Color(0.05, 0.055, 0.09)))
	root_box.add_child(footer)
	var foot := VBoxContainer.new()
	foot.add_theme_constant_override("separation", 2)
	footer.add_child(foot)
	var prompts := Label.new()
	prompts.text = "Ⓐ SELECT   Ⓑ BACK   ◀ ▶ SUB-MENU   LB / RB PHASE   RS ROTATE   LT/RT ZOOM   START SAVE   (gamepad wired)"
	prompts.add_theme_font_size_override("font_size", 16)
	prompts.add_theme_color_override("font_color", CAS_TEXT)
	foot.add_child(prompts)
	_status = Label.new()
	_status.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	_status.add_theme_font_size_override("font_size", 13)
	_status.add_theme_color_override("font_color", CAS_MUTED)
	foot.add_child(_status)

func _refresh_submenu_list() -> void:
	if _submenu_list == null:
		return
	for child in _submenu_list.get_children():
		_submenu_list.remove_child(child)
		child.queue_free()
	_submenu_buttons.clear()
	for i in _submenu_picker.item_count:
		var sid := String(_submenu_picker.get_item_metadata(i))
		var b := Button.new()
		b.text = ("▸  " if sid == _submenu else "    ") + _submenu_picker.get_item_text(i).to_upper()
		b.alignment = HORIZONTAL_ALIGNMENT_LEFT
		b.custom_minimum_size = Vector2(0, 30)
		_cas_button(b, sid == _submenu, 15)
		b.pressed.connect(set_submenu.bind(sid))
		_submenu_list.add_child(b)
		_submenu_buttons[sid] = b

func _process(delta: float) -> void:
	if _rotate and _turntable != null:
		_turntable.rotate_y(delta * 0.7)
	# Right stick rotates the turntable; triggers zoom the camera.
	var rs_x := Input.get_joy_axis(0, JOY_AXIS_RIGHT_X)
	if absf(rs_x) > 0.18 and _turntable != null:
		_turntable.rotate_y(-rs_x * delta * 2.2)
	var zoom := Input.get_joy_axis(0, JOY_AXIS_TRIGGER_RIGHT) - Input.get_joy_axis(0, JOY_AXIS_TRIGGER_LEFT)
	if absf(zoom) > 0.1 and _camera != null:
		_camera.position = _camera.position.move_toward(Vector3(0, _camera.position.y, 0), zoom * delta * 1.6)

func _unhandled_input(event: InputEvent) -> void:
	if event is InputEventJoypadButton and event.pressed:
		match (event as InputEventJoypadButton).button_index:
			JOY_BUTTON_LEFT_SHOULDER: _step_phase(-1)
			JOY_BUTTON_RIGHT_SHOULDER: _step_phase(1)
			JOY_BUTTON_DPAD_LEFT: _step_submenu(-1)
			JOY_BUTTON_DPAD_RIGHT: _step_submenu(1)
			JOY_BUTTON_B: _step_phase(-1)
			JOY_BUTTON_A: _step_submenu(1)
			JOY_BUTTON_START: set_phase("finish"); set_submenu("save_load")
			JOY_BUTTON_Y: _rotate = not _rotate

func _step_submenu(delta: int) -> void:
	var subs := _submenus_for(_phase)
	var ids: Array = []
	for sub in subs: ids.append(String(sub[0]))
	var idx := clampi(ids.find(_submenu) + delta, 0, ids.size() - 1)
	if not ids.is_empty(): set_submenu(String(ids[idx]))

func _unhandled_key_input(event: InputEvent) -> void:
	if event is InputEventKey and event.pressed and not event.echo:
		match (event as InputEventKey).keycode:
			KEY_Q: _step_phase(-1)
			KEY_E: _step_phase(1)
			KEY_R: _rotate = not _rotate

func _heading(box: VBoxContainer, text: String) -> void:
	var l := Label.new()
	l.text = text
	l.add_theme_font_size_override("font_size", 19)
	l.add_theme_color_override("font_color", CAS_GOLD)
	box.add_child(l)

func _note(box: VBoxContainer, text: String) -> void:
	var l := Label.new()
	l.text = text
	l.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	l.add_theme_color_override("font_color", CAS_MUTED)
	l.add_theme_font_size_override("font_size", 13)
	box.add_child(l)

func _picker_row(box: VBoxContainer, label_text: String, entries: Array, selected_id: String, callback: Callable) -> OptionButton:
	var row := HBoxContainer.new()
	var label := Label.new()
	label.text = label_text
	label.custom_minimum_size = Vector2(170, 0)
	label.add_theme_font_size_override("font_size", 15)
	label.add_theme_color_override("font_color", CAS_TEXT)
	row.add_child(label)
	var picker := OptionButton.new()
	picker.add_theme_font_size_override("font_size", 15)
	picker.add_theme_color_override("font_color", CAS_TEXT)
	picker.add_theme_stylebox_override("normal", _cas_style(CAS_ROW))
	picker.add_theme_stylebox_override("hover", _cas_style(Color(0.16, 0.17, 0.24)))
	picker.custom_minimum_size = Vector2(0, 36)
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
	label.custom_minimum_size = Vector2(250, 0)
	label.clip_text = true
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
		_cas_button(_phase_buttons[pid] as Button, pid == phase_id, 15)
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
	_refresh_submenu_list()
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
		"start":
			return [["new_edit", "New / edit superstar"], ["load_edit", "Load saved edit"], ["randomize", "Randomize"], ["exit", "Exit to hub"]]
		"persona":
			return [["identity_card", "Name / nickname / hometown"], ["team_alignment", "Team / alignment / crowd"], ["measurements", "Height / weight class / age"]]
		"entrance":
			return [["motion_music", "Entrance motion + music"], ["stage_lighting", "Stage / lighting / pyro"], ["victory", "Victory + champion entrance"]]
		"moveset":
			return [["style", "Fighting style"], ["signature", "Signature + finisher"], ["taunts_walk", "Taunts / walk / idle"]]
		"template":
			return [["testing", "Testing characters"], ["body_face", "Body + face templates"], ["phenotype", "Phenotype presets"]]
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
			return [["hair", "Hair"], ["iris", "Eyes / iris"], ["lashes", "Eyelashes"], ["brows", "Brows"], ["face_paint", "Face paint / makeup"], ["skin", "Skin tone + skin sets"]]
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
			return [["save_load", "Save edit"], ["summary", "Full summary"], ["coverage", "Coverage audit"], ["confirm_exit", "Confirm + exit"]]
	return [["main", "Main"]]

func set_submenu(submenu_id: String) -> void:
	_submenu = submenu_id
	for i in _submenu_picker.item_count:
		if String(_submenu_picker.get_item_metadata(i)) == submenu_id:
			_submenu_picker.select(i)
			break
	_refresh_submenu_list()
	_rebuild_content()
	if _content_scroll != null:
		_content_scroll.scroll_vertical = 0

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
	match _phase:
		"start": _build_start_content()
		"persona": _build_persona_content()
		"entrance": _build_entrance_content()
		"moveset": _build_moveset_content()
		"template": _build_template_content()
		"face": _build_slider_content("face", _data.get("face_sliders", []))
		"body": _build_slider_content("body", _data.get("body_sliders", []))
		"hair_eyes": _build_hair_eyes_content()
		"attire", "gear", "accessories": _build_catalogue_content()
		"depth": _build_depth_content()
		"finish": _build_finish_content()


func _big_button(box: VBoxContainer, text: String, cb: Callable, selected: bool = false) -> void:
	var b := Button.new()
	b.text = text
	b.alignment = HORIZONTAL_ALIGNMENT_LEFT
	b.custom_minimum_size = Vector2(0, 44)
	_cas_button(b, selected, 17)
	b.pressed.connect(cb)
	box.add_child(b)

func _text_row(box: VBoxContainer, label_text: String, key: String, store: Dictionary) -> void:
	var row := HBoxContainer.new()
	var label := Label.new()
	label.text = label_text
	label.custom_minimum_size = Vector2(170, 0)
	label.add_theme_color_override("font_color", CAS_TEXT)
	row.add_child(label)
	var edit := LineEdit.new()
	edit.text = String(store.get(key, ""))
	edit.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	edit.text_changed.connect(func(t: String) -> void:
		store[key] = t
		if key == "name" and _name_plate != null: _name_plate.text = t.to_upper())
	row.add_child(edit)
	box.add_child(row)

func _load_selected_edit() -> void:
	if _recipe_picker != null and _recipe_picker.item_count > 0 and _recipe_picker.selected >= 0:
		load_recipe(String(_recipe_picker.get_item_metadata(_recipe_picker.selected)))
		set_phase("template")

func _delete_selected_edit() -> void:
	if _recipe_picker != null and _recipe_picker.item_count > 0 and _recipe_picker.selected >= 0:
		delete_recipe(String(_recipe_picker.get_item_metadata(_recipe_picker.selected)))

func _save_and_exit() -> void:
	save_recipe(String(_persona.get("name", "My Created Player")))
	get_tree().change_scene_to_file(HUB_SCENE)

func _thumb_sanitize(id: String) -> String:
	var out := ""
	for ch in id:
		out += ch if (ch >= "a" and ch <= "z") or (ch >= "A" and ch <= "Z") or (ch >= "0" and ch <= "9") or ch in "-_" else "_"
	return out

func _thumb_texture(part_id: String) -> Texture2D:
	if part_id == "":
		return null
	if _thumb_cache.has(part_id):
		return _thumb_cache[part_id]
	var path := THUMB_DIR + "/" + _thumb_sanitize(part_id) + ".png"
	var tex: Texture2D = null
	if FileAccess.file_exists(path):
		var img := Image.load_from_file(ProjectSettings.globalize_path(path))
		if img != null and not img.is_empty():
			tex = ImageTexture.create_from_image(img)
	_thumb_cache[part_id] = tex
	return tex

func thumb_state(part_id: String) -> String:
	return "rendered" if _thumb_texture(part_id) != null else "no_render_held"

func _on_tile_pressed(slot: String, eid: String) -> void:
	# 2K CAS flow: click equips instantly and previews; colour menu and
	# CONFIRM -> next slot sit under the grid.
	select_part(slot, eid)
	_rebuild_content()
	# 2K flow: clicking a part moves you into its preview/colour menu.
	call_deferred("_scroll_to_preview")

func _scroll_to_preview() -> void:
	await get_tree().process_frame
	await get_tree().process_frame
	if _content_scroll != null:
		_content_scroll.scroll_vertical = int(_content_scroll.get_v_scroll_bar().max_value)

func _confirm_next() -> void:
	var subs := _submenus_for(_phase)
	var ids: Array = []
	for sub in subs:
		ids.append(String(sub[0]))
	var idx := ids.find(_submenu)
	if idx >= 0 and idx < ids.size() - 1:
		set_submenu(String(ids[idx + 1]))
	else:
		_step_phase(1)

func _build_start_content() -> void:
	var box := _content_box
	match _submenu:
		"load_edit":
			_heading(box, "LOAD SAVED EDIT")
			_recipe_picker = OptionButton.new()
			box.add_child(_recipe_picker)
			_refresh_recipe_picker()
			_big_button(box, "LOAD SELECTED EDIT  ▶", _load_selected_edit)
			_big_button(box, "DELETE SELECTED EDIT", _delete_selected_edit)
		"randomize":
			_heading(box, "RANDOMIZE")
			_note(box, "Random template flavour, sliders, swaps and part picks. Bare default stays available; nothing signed is overwritten.")
			_big_button(box, "🎲  RANDOMIZE EVERYTHING", func() -> void: randomize_all())
		"exit":
			_heading(box, "EXIT")
			_big_button(box, "SAVE + EXIT TO HUB", _save_and_exit)
			_big_button(box, "EXIT WITHOUT SAVING", func() -> void: get_tree().change_scene_to_file(HUB_SCENE))
		_:
			_heading(box, "CREATE-A-SUPERSTAR")
			_note(box, "Full flow, start to save: Template › Name › Face › Body › Hair › Attire › Gear › Extras › Entrance › Moveset › Depth › Save. LB/RB or Q/E move phases, D-pad ◀▶ sub-menus, right stick rotates, Start jumps to Save.")
			_big_button(box, "NEW SUPERSTAR  ▶", func() -> void: set_phase("template"), true)
			_big_button(box, "EDIT CURRENT  ▶", func() -> void: set_phase("persona"))
			_big_button(box, "LOAD SAVED EDIT  ▶", func() -> void: set_submenu("load_edit"))
			_big_button(box, "RANDOMIZE  ▶", func() -> void: set_submenu("randomize"))

func randomize_all() -> void:
	var rng := RandomNumberGenerator.new()
	rng.randomize()
	for e_v in _data.get("face_sliders", []):
		_face_values[String((e_v as Dictionary).get("id", ""))] = rng.randf_range(-0.6, 0.6)
	for e_v in _data.get("body_sliders", []):
		_body_values[String((e_v as Dictionary).get("id", ""))] = rng.randf_range(-0.5, 0.5)
	for slot in ATTIRE_SLOTS + GEAR_SLOTS + ACCESSORY_SLOTS:
		var pieces := _slot_pieces(slot)
		if not pieces.is_empty() and rng.randf() < 0.6:
			select_part(slot, String((pieces[rng.randi_range(0, pieces.size() - 1)] as Dictionary).get("id", "")))
	_apply_all()
	_set_status("Randomized. Work the phases to make her yours, then Save.")
	set_phase("template")

func _build_persona_content() -> void:
	var box := _content_box
	match _submenu:
		"team_alignment":
			_heading(box, "TEAM / ALIGNMENT / CROWD")
			_picker_row(box, "Team", [{"id": "Free Agent", "label": "Free Agent"}, {"id": "HellHounds", "label": "HellHounds"}, {"id": "Beach Queens", "label": "Beach Queens"}, {"id": "Mythics", "label": "Mythics"}, {"id": "Cairo", "label": "Cairo"}, {"id": "Florida", "label": "Florida"}, {"id": "San Antonio", "label": "San Antonio"}, {"id": "Cutters", "label": "Cutters"}], String(_persona.get("team", "Free Agent")), func(id: String) -> void: _persona["team"] = id)
			_picker_row(box, "Alignment", [{"id": "Face", "label": "Face (crowd favourite)"}, {"id": "Heel", "label": "Heel (villain)"}, {"id": "Tweener", "label": "Tweener"}], String(_persona.get("alignment", "Face")), func(id: String) -> void: _persona["alignment"] = id)
			_picker_row(box, "Crowd reaction", [{"id": "Cheer", "label": "Cheer"}, {"id": "Boo", "label": "Boo"}, {"id": "Mixed", "label": "Mixed"}, {"id": "Silence", "label": "Silence"}], String(_persona.get("crowd", "Cheer")), func(id: String) -> void: _persona["crowd"] = id)
		"measurements":
			_heading(box, "MEASUREMENTS")
			_strength_row(box, "Height (cm x100)", float(_persona.get("height_cm", 175)) / 100.0, func(v: float) -> void: _persona["height_cm"] = int(v * 100.0))
			_picker_row(box, "Weight class", [{"id": "Cruiserweight", "label": "Cruiserweight"}, {"id": "Heavyweight", "label": "Heavyweight"}, {"id": "Super Heavyweight", "label": "Super Heavyweight"}], String(_persona.get("weight_class", "Heavyweight")), func(id: String) -> void: _persona["weight_class"] = id)
			_note(box, "Height records in the recipe and scales her in matches; body shape itself is Body phase sliders, never overwritten here.")
		_:
			_heading(box, "NAME / PERSONA")
			_text_row(box, "Ring name", "name", _persona)
			_text_row(box, "Nickname", "nickname", _persona)
			_text_row(box, "Hometown", "hometown", _persona)
			_note(box, "Name plate above the stage updates live. The save slot takes this name.")

func _build_entrance_content() -> void:
	var box := _content_box
	match _submenu:
		"stage_lighting":
			_heading(box, "STAGE / LIGHTING / PYRO")
			_picker_row(box, "Stage", [{"id": "league_island", "label": "League island hub"}, {"id": "arena", "label": "Arena"}, {"id": "beach", "label": "Beach"}, {"id": "gym", "label": "Fight gym"}], String(_entrance.get("stage", "league_island")), func(id: String) -> void: _entrance["stage"] = id)
			_picker_row(box, "Lighting", [{"id": "gold_spot", "label": "Gold spotlight"}, {"id": "strobe", "label": "Strobe"}, {"id": "blackout_reveal", "label": "Blackout reveal"}, {"id": "sunset", "label": "Sunset"}], String(_entrance.get("lighting", "gold_spot")), func(id: String) -> void: _entrance["lighting"] = id)
			_picker_row(box, "Pyro", [{"id": "none", "label": "None"}, {"id": "sparks", "label": "Sparks"}, {"id": "flames", "label": "Flames"}, {"id": "confetti", "label": "Confetti"}], String(_entrance.get("pyro", "none")), func(id: String) -> void: _entrance["pyro"] = id)
		"victory":
			_heading(box, "VICTORY + CHAMPION ENTRANCE")
			_picker_row(box, "Victory pose", [{"id": "arms_raised", "label": "Arms raised"}, {"id": "dance_loop", "label": "Dance loop"}, {"id": "spell_simple", "label": "Spell cast"}, {"id": "fold_arms", "label": "Fold arms"}], String(_entrance.get("victory", "arms_raised")), func(id: String) -> void: _entrance["victory"] = id)
			_picker_row(box, "Champion entrance", [{"id": "same", "label": "Same as normal"}, {"id": "belt_raise", "label": "Belt raise"}, {"id": "pyro_walk", "label": "Pyro walk"}], String(_entrance.get("champion", "same")), func(id: String) -> void: _entrance["champion"] = id)
		_:
			_heading(box, "ENTRANCE MOTION + MUSIC")
			_picker_row(box, "Motion", [{"id": "confident_walk", "label": "Confident walk"}, {"id": "walk_formal", "label": "Formal walk"}, {"id": "jog_forward", "label": "Jog in"}, {"id": "crouch_forward", "label": "Predator crouch"}, {"id": "dance_loop", "label": "Dance in"}], String(_entrance.get("motion", "confident_walk")), func(id: String) -> void: _entrance["motion"] = id)
			_picker_row(box, "Music", [{"id": "none_held", "label": "None held yet (fetch queue)"}, {"id": "crowd_only", "label": "Crowd only"}], String(_entrance.get("music", "none_held")), func(id: String) -> void: _entrance["music"] = id)
			_note(box, "Entrance plays in hub/match intros from these picks. Music tracks are a named fetch queue, not faked.")

func _build_moveset_content() -> void:
	var box := _content_box
	match _submenu:
		"signature":
			_heading(box, "SIGNATURE + FINISHER")
			_picker_row(box, "Signature", [{"id": "walk_formal", "label": "Formal walk"}, {"id": "spell_simple", "label": "Spell simple"}, {"id": "dance_loop", "label": "Dance loop"}], String(_moveset.get("signature", "walk_formal")), func(id: String) -> void: _moveset["signature"] = id)
			_picker_row(box, "Finisher", [{"id": "spell_simple", "label": "Spell simple"}, {"id": "crouch_forward", "label": "Predator crouch"}, {"id": "jog_forward", "label": "Charging jog"}], String(_moveset.get("finisher", "spell_simple")), func(id: String) -> void: _moveset["finisher"] = id)
			_picker_row(box, "Comeback", [{"id": "jog_forward", "label": "Jog forward"}, {"id": "dance_loop", "label": "Dance loop"}], String(_moveset.get("comeback", "jog_forward")), func(id: String) -> void: _moveset["comeback"] = id)
		"taunts_walk":
			_heading(box, "TAUNTS / WALK / IDLE")
			_picker_row(box, "Taunt", [{"id": "dance_loop", "label": "Dance loop"}, {"id": "fold_arms", "label": "Fold arms"}, {"id": "talking_phone", "label": "Talking phone"}], String(_moveset.get("taunt", "dance_loop")), func(id: String) -> void: _moveset["taunt"] = id)
			_picker_row(box, "Walk", [{"id": "walk_loop", "label": "Walk loop"}, {"id": "walk_formal", "label": "Formal lady walk"}, {"id": "walk_carry", "label": "Carry walk"}, {"id": "zombie_walk", "label": "Zombie walk"}], String(_moveset.get("walk", "walk_loop")), func(id: String) -> void: _moveset["walk"] = id)
			_picker_row(box, "Idle stance", [{"id": "idle_loop", "label": "Idle loop"}, {"id": "fold_arms", "label": "Fold arms"}, {"id": "lantern", "label": "Lantern idle"}, {"id": "ninja_idle", "label": "Ninja idle"}], String(_moveset.get("idle", "idle_loop")), func(id: String) -> void: _moveset["idle"] = id)
			_note(box, "Walk/idle picks feed movement identity at spawn; per-girl real clips, not one shared walk.")
		_:
			_heading(box, "FIGHTING STYLE")
			_picker_row(box, "Style", [{"id": "balanced", "label": "Balanced"}, {"id": "striker", "label": "Striker"}, {"id": "grappler", "label": "Grappler"}, {"id": "high_flyer", "label": "High flyer"}, {"id": "powerhouse", "label": "Powerhouse"}, {"id": "technician", "label": "Technician"}], String(_moveset.get("style", "balanced")), func(id: String) -> void: _moveset["style"] = id)
			_note(box, "Style biases stats growth and AI tendencies; signature/finisher/taunts in the sub-menus.")

func _build_template_content() -> void:
	var box := _content_box
	if _submenu == "testing":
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
		var value_label := Label.new()
		value_label.text = str(int(slider.value))
		value_label.custom_minimum_size = Vector2(44, 0)
		value_label.horizontal_alignment = HORIZONTAL_ALIGNMENT_RIGHT
		value_label.add_theme_color_override("font_color", CAS_GOLD)
		slider.value_changed.connect(func(v: float) -> void:
			value_label.text = str(int(v))
			set_slider(kind, slider_id, v / 100.0, false))
		row.add_child(slider)
		row.add_child(value_label)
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
			if _feature("phase2_catalogue"):
				_build_part_picker(box, "hairstyles")
		"iris":
			_heading(box, "EYES / IRIS")
			_note(box, "Iris design and colour swap on the eye material. Eye shape stays in Face sliders. Captivating Gaze texture library joins from the RenderHub lane once consumed.")
			_swap_pickers["iris"] = _picker_row(box, "Iris", swaps.get("iris", []), String(_swaps["iris"]), func(id: String) -> void: set_swap("iris", id))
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
	_note(box, "Pick by picture, like 2K: every tile is a render of the actual part. Click equips and previews it; recolour below, then CONFIRM moves to the next slot. Bare body is the league default; None is always available.")
	var entries: Array = [{"id": "", "label": "None (bare)"}]
	for part_v in pieces:
		var part: Dictionary = part_v
		var who := String(part.get("girl_name", part.get("maker", "")))
		entries.append({"id": String(part.get("id", "")), "label": String(part.get("name", "?")) + (" — " + who if who != "" else "")})
	var selected: Dictionary = _parts.get(slot, {})
	var grid := GridContainer.new()
	grid.columns = 3
	grid.add_theme_constant_override("h_separation", 6)
	grid.add_theme_constant_override("v_separation", 6)
	box.add_child(grid)
	for entry_v in entries:
		var entry: Dictionary = entry_v
		var eid := String(entry.get("id", ""))
		var is_sel: bool = eid == String(selected.get("id", ""))
		var tile := Button.new()
		tile.custom_minimum_size = Vector2(178, 196)
		tile.clip_contents = true
		_cas_button(tile, is_sel, 12)
		tile.pressed.connect(_on_tile_pressed.bind(slot, eid))
		var vb := VBoxContainer.new()
		vb.set_anchors_preset(Control.PRESET_FULL_RECT)
		vb.add_theme_constant_override("separation", 2)
		vb.mouse_filter = Control.MOUSE_FILTER_IGNORE
		tile.add_child(vb)
		var tex := _thumb_texture(eid)
		if tex != null:
			var pic := TextureRect.new()
			pic.texture = tex
			pic.custom_minimum_size = Vector2(166, 140)
			pic.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
			pic.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_COVERED
			pic.mouse_filter = Control.MOUSE_FILTER_IGNORE
			if is_sel:
				pic.modulate = _selected_tint(slot)
			vb.add_child(pic)
		else:
			var pic_label := Label.new()
			pic_label.text = "○" if eid == "" else "NO RENDER\nmesh not in\ngame tree yet"
			pic_label.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
			pic_label.vertical_alignment = VERTICAL_ALIGNMENT_CENTER
			pic_label.custom_minimum_size = Vector2(166, 140)
			pic_label.add_theme_font_size_override("font_size", 30 if eid == "" else 14)
			pic_label.add_theme_color_override("font_color", CAS_MUTED)
			pic_label.mouse_filter = Control.MOUSE_FILTER_IGNORE
			vb.add_child(pic_label)
		var name_label := Label.new()
		name_label.text = String(entry.get("label", "?")).left(44)
		name_label.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
		name_label.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
		name_label.add_theme_font_size_override("font_size", 12)
		name_label.add_theme_color_override("font_color", Color(0.05, 0.05, 0.08) if is_sel else CAS_TEXT)
		name_label.mouse_filter = Control.MOUSE_FILTER_IGNORE
		vb.add_child(name_label)
		grid.add_child(tile)
	var part := _part_by_id(String(selected.get("id", "")))
	if not part.is_empty():
		_heading(box, "EQUIPPED PREVIEW")
		var preview := TextureRect.new()
		preview.texture = _thumb_texture(String(selected.get("id", "")))
		preview.custom_minimum_size = Vector2(320, 320)
		preview.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
		preview.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
		preview.modulate = _selected_tint(slot)
		box.add_child(preview)
		_note(box, String(part.get("name", "")) + " — " + String(part.get("girl_name", part.get("maker", ""))))
		_heading(box, "RECOLOUR")
		var swatch_row := HBoxContainer.new()
		swatch_row.add_theme_constant_override("separation", 4)
		box.add_child(swatch_row)
		for sw in RECOLOUR_SWATCHES:
			var sw_id := String(sw[0])
			var sw_col: Color = sw[1]
			var b := Button.new()
			b.custom_minimum_size = Vector2(42, 42)
			b.tooltip_text = sw_id.replace("_", " ").capitalize()
			var is_cur: bool = String(selected.get("colourway", "original")) == sw_id
			b.add_theme_stylebox_override("normal", _cas_style(sw_col, CAS_GOLD if is_cur else Color(0.4, 0.42, 0.5), 3 if is_cur else 1))
			b.add_theme_stylebox_override("hover", _cas_style(sw_col.lightened(0.15), CAS_GOLD, 2))
			b.add_theme_stylebox_override("pressed", _cas_style(sw_col, CAS_GOLD, 3))
			b.pressed.connect(func() -> void:
				set_colourway(slot, sw_id)
				_rebuild_content())
			swatch_row.add_child(b)
		var colourways: Array = [{"id": "original", "label": "Original"}]
		for i in int(part.get("reskin_variants", 0)):
			colourways.append({"id": "reskin_" + str(i + 1), "label": "Reskin variant " + str(i + 1)})
		if bool(part.get("team_kit_variant", false)):
			colourways.append({"id": "team_kit", "label": "Team kit colourway"})
		_picker_row(box, "Colourway", colourways, String(selected.get("colourway", "original")) if String(selected.get("colourway", "original")) in ["original", "team_kit"] or String(selected.get("colourway", "")).begins_with("reskin_") else "original", func(id: String) -> void:
			set_colourway(slot, id)
			_rebuild_content())
		_note(box, "Source: " + String(part.get("source", part.get("manifest", ""))))
		_note(box, "Fitted: " + String(part.get("fitted_state", "?")) + " on " + str(part.get("fitted_bodies", [])) + " | Sports: " + str(part.get("sports", [])) + " | Default for: " + str(part.get("sport_default_for", [])))
		_note(box, "Licence recorded: " + String(part.get("licence", "")))
	_big_button(box, "CONFIRM  ▶  NEXT SLOT", _confirm_next, true)

func _selected_tint(slot: String) -> Color:
	var cw := String((_parts.get(slot, {}) as Dictionary).get("colourway", "original"))
	for sw in RECOLOUR_SWATCHES:
		if String(sw[0]) == cw:
			return sw[1]
	return Color.WHITE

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
				_strength_row(box, String(comp.get("name", cid)).left(36), float(_component_strengths.get(cid, 0.0)), func(v: float) -> void:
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
			_recipe_name.text = String(_persona.get("name", "My Created Player"))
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
		"confirm_exit":
			_heading(box, "CONFIRM + EXIT")
			_note(box, summary_text())
			_big_button(box, "SAVE EDIT + EXIT TO HUB", _save_and_exit, true)
			_big_button(box, "BACK TO START MENU", func() -> void: set_phase("start"))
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
	lines.append("Persona: " + str(_persona))
	lines.append("Entrance: " + str(_entrance))
	lines.append("Moveset: " + str(_moveset))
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
	env.background_color = Color(0.075, 0.085, 0.12)
	env.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
	env.ambient_light_color = Color(0.72, 0.76, 0.88)
	env.ambient_light_energy = 0.42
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
	floor_mat.albedo_color = Color(0.13, 0.14, 0.19)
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
					if "Irises" in mat_name:
						slot = "iris"
					elif "Eyelashes" in mat_name:
						slot = "lashes"
					elif "Hair" in mat_name or mat_name.begins_with("Base-"):
						slot = "hair"
					elif mat_name.begins_with("Torso") or mat_name.begins_with("Face") or mat_name.begins_with("Lips") or mat_name.begins_with("Legs") or mat_name.begins_with("Arms") or mat_name.begins_with("EyeSocket") or mat_name.begins_with("Fingernails") or mat_name.begins_with("Toenails"):
						slot = "skin_tone"
					if slot != "":
						if not _material_surfaces.has(slot):
							_material_surfaces[slot] = []
						_material_surfaces[slot].append([mi, surface, mat])

# ------------------------------------------------------------- applying

func _set_morph(key: String, value: float) -> void:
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
		"recipe_version": 2,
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
		"persona": _persona.duplicate(),
		"entrance": _entrance.duplicate(),
		"moveset": _moveset.duplicate(),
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
	_persona = (recipe.get("persona", _persona) as Dictionary).duplicate()
	_entrance = (recipe.get("entrance", _entrance) as Dictionary).duplicate()
	_moveset = (recipe.get("moveset", _moveset) as Dictionary).duplicate()
	if _name_plate != null: _name_plate.text = String(_persona.get("name", "EIRIE")).to_upper()
	if _recipe_name != null:
		_recipe_name.text = recipe_name
	_apply_all()
	_rebuild_content()
	_set_status("Loaded recipe '%s'." % recipe_name)
	return true

func dial_count() -> int:
	return _dial_targets.size()

func current_recipe_for_test() -> Dictionary:
	return recipe_dict(_recipe_name.text if _recipe_name != null else "Test")
