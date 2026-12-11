extends Control
## XXXSL Create-a-Player pilot.
##
## Commercial customizer structure in our own code: template body and
## template face are stored Genesis morph recipes; player feature/body
## slider offsets ride on top, so switching templates keeps the player's
## work and the template flavour stays underneath. Iris, eyelashes and
## hair are separate swap slots. A created player saves as one JSON recipe
## in the player profile (user://created_players.json); signed girls are
## never overwritten.

const DATA_PATH := "res://league/data/player_creator.json"
const SAVE_PATH := "user://created_players.json"
const HUB_SCENE := "res://league/hub/hub.tscn"

var _data: Dictionary = {}
var _model: Node3D
var _turntable: Node3D
var _camera: Camera3D
var _status: Label
var _dial_targets: Dictionary = {} # morph name -> [[MeshInstance3D, blend_shape_index], ...]
var _mesh_by_name: Dictionary = {}
var _material_surfaces: Dictionary = {} # slot -> [[MeshInstance3D, surface, original_material], ...]

# Eirie's authored look (user order 2026-12-10): "Keep this body" +
# "Give Eirie this face and hair tho" — her body unchanged at full
# strength, Nanami face template at full strength, red Toulouse hair,
# blue iris, dramatic lashes.
var _template_body := "eirie"
var _template_face := "nanami"
var _template_body_strength := 1.0
var _template_face_strength := 1.0
var _face_values: Dictionary = {}
var _body_values: Dictionary = {}
var _swaps := {"iris": "blue", "lashes": "dramatic", "hair": "toulouse_red"}
var _slider_controls: Dictionary = {}
var _template_body_picker: OptionButton
var _template_face_picker: OptionButton
var _swap_pickers: Dictionary = {}
var _recipe_name: LineEdit
var _recipe_picker: OptionButton
var _recipes: Dictionary = {}
var _view := "front"

func _ready() -> void:
	_data = _load_json(DATA_PATH)
	_build_ui()
	_build_stage()
	_load_model()
	_apply_all()
	_load_recipes()
	_refresh_recipe_picker()
	_set_status("Pilot ready: Eirie's body kept, Nanami face, red Toulouse hair, blue iris, dramatic lashes. Slider work stays on top when templates change.")

func _load_json(path: String) -> Dictionary:
	if not FileAccess.file_exists(path):
		push_error("PlayerCreator: missing " + path)
		return {}
	var parsed: Variant = JSON.parse_string(FileAccess.get_file_as_string(path))
	return parsed if parsed is Dictionary else {}

# ------------------------------------------------------------------ UI

func _build_ui() -> void:
	set_anchors_preset(Control.PRESET_FULL_RECT)
	var bg := ColorRect.new()
	bg.color = Color(0.055, 0.06, 0.085)
	bg.set_anchors_preset(Control.PRESET_FULL_RECT)
	add_child(bg)

	var margin := MarginContainer.new()
	margin.set_anchors_preset(Control.PRESET_FULL_RECT)
	margin.add_theme_constant_override("margin_left", 22)
	margin.add_theme_constant_override("margin_right", 22)
	margin.add_theme_constant_override("margin_top", 16)
	margin.add_theme_constant_override("margin_bottom", 16)
	add_child(margin)

	var root_box := VBoxContainer.new()
	root_box.add_theme_constant_override("separation", 10)
	margin.add_child(root_box)

	var title_row := HBoxContainer.new()
	root_box.add_child(title_row)
	var title := Label.new()
	title.text = "CREATE-A-PLAYER"
	title.add_theme_font_size_override("font_size", 34)
	title.add_theme_color_override("font_color", Color(1.0, 0.84, 0.28))
	title_row.add_child(title)
	var subtitle := Label.new()
	subtitle.text = "  Template body + face  •  sculpt sliders  •  part swaps  •  save recipe"
	subtitle.add_theme_font_size_override("font_size", 17)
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
	main.add_theme_constant_override("separation", 16)
	main.size_flags_vertical = Control.SIZE_EXPAND_FILL
	root_box.add_child(main)

	var preview_panel := PanelContainer.new()
	preview_panel.custom_minimum_size = Vector2(760, 0)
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
	viewport.size = Vector2i(760, 760)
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

	var panel := PanelContainer.new()
	panel.custom_minimum_size = Vector2(560, 0)
	panel.size_flags_vertical = Control.SIZE_EXPAND_FILL
	main.add_child(panel)
	var tabs := TabContainer.new()
	panel.add_child(tabs)

	tabs.add_child(_build_templates_tab())
	tabs.add_child(_build_slider_tab("Face", _data.get("face_sliders", []), "face"))
	tabs.add_child(_build_slider_tab("Body", _data.get("body_sliders", []), "body"))
	tabs.add_child(_build_swaps_tab())
	tabs.add_child(_build_save_tab())

	_status = Label.new()
	_status.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	_status.add_theme_font_size_override("font_size", 15)
	_status.add_theme_color_override("font_color", Color(0.78, 0.92, 1.0))
	root_box.add_child(_status)

func _scroll_tab(tab_name: String) -> Array:
	var scroll := ScrollContainer.new()
	scroll.name = tab_name
	scroll.horizontal_scroll_mode = ScrollContainer.SCROLL_MODE_DISABLED
	var box := VBoxContainer.new()
	box.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	box.add_theme_constant_override("separation", 8)
	scroll.add_child(box)
	return [scroll, box]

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

func _build_templates_tab() -> Control:
	var parts := _scroll_tab("Templates")
	var box: VBoxContainer = parts[1]
	_heading(box, "TEMPLATE BODY")
	_note(box, "The starting body flavour. Your body-slider offsets stay on top when you switch.")
	_template_body_picker = _picker_row(box, "Body template", _data.get("template_bodies", []), _template_body, set_template_body)
	_strength_row(box, "Body strength", _template_body_strength, func(v: float) -> void:
		_template_body_strength = v
		_apply_templates())
	_heading(box, "TEMPLATE FACE")
	_note(box, "The starting face flavour, independent from the body template. Face sculpt offsets stay on top.")
	_template_face_picker = _picker_row(box, "Face template", _data.get("template_faces", []), _template_face, set_template_face)
	_strength_row(box, "Face strength", _template_face_strength, func(v: float) -> void:
		_template_face_strength = v
		_apply_templates())
	_heading(box, "PILOT")
	_note(box, "Genesis 8 Female pilot built from Eirie's documented recipe, with Arzu, Nanami, Anemi, Meena, Mukta and Gymbo shape templates on the same base. Pilot skin is Eirie's; iris, lashes and hair swap separately.")
	var reset := Button.new()
	reset.text = "Reset slider offsets (keep templates + swaps)"
	reset.pressed.connect(reset_offsets)
	box.add_child(reset)
	return parts[0]

func _build_slider_tab(tab_name: String, entries: Array, kind: String) -> Control:
	var parts := _scroll_tab(tab_name)
	var box: VBoxContainer = parts[1]
	_note(box, "Offsets ride on top of the selected template. Range -50 to +100, matching the dial library.")
	var current_group := ""
	for entry_v in entries:
		var entry: Dictionary = entry_v
		var group := String(entry.get("group", ""))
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
		slider.value = 0.0
		slider.size_flags_horizontal = Control.SIZE_EXPAND_FILL
		var slider_id := String(entry.get("id", ""))
		slider.value_changed.connect(func(v: float) -> void:
			set_slider(kind, slider_id, v / 100.0, false))
		row.add_child(slider)
		_slider_controls[kind + ":" + slider_id] = slider
		box.add_child(row)
	return parts[0]

func _build_swaps_tab() -> Control:
	var parts := _scroll_tab("Swaps")
	var box: VBoxContainer = parts[1]
	_heading(box, "EYES / IRIS")
	_note(box, "Iris design and colour swap on the eye material. Eye shape stays in Face sliders.")
	_swap_pickers["iris"] = _picker_row(box, "Iris", (_data.get("swaps", {}) as Dictionary).get("iris", []), String(_swaps["iris"]), func(id: String) -> void: set_swap("iris", id))
	_heading(box, "EYELASHES")
	_note(box, "Genesis eyelash mesh styles: natural, curled, long, dramatic, or none.")
	_swap_pickers["lashes"] = _picker_row(box, "Eyelashes", (_data.get("swaps", {}) as Dictionary).get("lashes", []), String(_swaps["lashes"]), func(id: String) -> void: set_swap("lashes", id))
	_heading(box, "HAIR")
	_note(box, "Toulouse hair fitted to the Genesis head and conformed to template/face morphs, with colour variants or bald.")
	_swap_pickers["hair"] = _picker_row(box, "Hair", (_data.get("swaps", {}) as Dictionary).get("hair", []), String(_swaps["hair"]), func(id: String) -> void: set_swap("hair", id))
	return parts[0]

func _build_save_tab() -> Control:
	var parts := _scroll_tab("Save")
	var box: VBoxContainer = parts[1]
	_heading(box, "SAVE RECIPE")
	_note(box, "Saves template body/face, strengths, every slider offset and every swap as one reloadable recipe. Signed girls are never overwritten.")
	_recipe_name = LineEdit.new()
	_recipe_name.text = "My Created Player"
	_recipe_name.placeholder_text = "Created player name"
	box.add_child(_recipe_name)
	var save := Button.new()
	save.text = "Save created player"
	save.pressed.connect(func() -> void: save_recipe(_recipe_name.text))
	box.add_child(save)
	_heading(box, "LOAD RECIPE")
	_recipe_picker = OptionButton.new()
	box.add_child(_recipe_picker)
	var load_button := Button.new()
	load_button.text = "Load selected recipe"
	load_button.pressed.connect(func() -> void:
		if _recipe_picker.item_count > 0 and _recipe_picker.selected >= 0:
			load_recipe(String(_recipe_picker.get_item_metadata(_recipe_picker.selected))))
	box.add_child(load_button)
	return parts[0]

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

func set_template_body(id: String) -> void:
	_template_body = id
	_apply_templates()
	_sync_picker(_template_body_picker, id)
	_set_status("Body template: %s. Body slider offsets kept on top." % id.capitalize())

func set_template_face(id: String) -> void:
	# Eirie's original face is the named template piece
	# eirie_original_face; old recipes saying "eirie" still resolve.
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

func reset_offsets() -> void:
	_face_values.clear()
	_body_values.clear()
	for control_v in _slider_controls.values():
		(control_v as HSlider).set_value_no_signal(0.0)
	_apply_sliders()
	_set_status("Slider offsets reset. Templates and swaps kept.")

func _sync_picker(picker: OptionButton, id: String) -> void:
	if picker == null:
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
		"recipe_version": 1,
		"name": recipe_name,
		"pilot": String((_data.get("pilot", {}) as Dictionary).get("id", "eirie")),
		"template_body": _template_body,
		"template_face": _template_face,
		"template_body_strength": _template_body_strength,
		"template_face_strength": _template_face_strength,
		"face_sliders": _face_values.duplicate(),
		"body_sliders": _body_values.duplicate(),
		"swaps": _swaps.duplicate(),
	}

func _load_recipes() -> void:
	_recipes.clear()
	if FileAccess.file_exists(SAVE_PATH):
		var parsed: Variant = JSON.parse_string(FileAccess.get_file_as_string(SAVE_PATH))
		if parsed is Dictionary:
			_recipes = parsed

func _refresh_recipe_picker() -> void:
	if _recipe_picker == null:
		return
	_recipe_picker.clear()
	var names := _recipes.keys()
	names.sort()
	for recipe_name in names:
		var idx := _recipe_picker.item_count
		_recipe_picker.add_item(String(recipe_name), idx)
		_recipe_picker.set_item_metadata(idx, String(recipe_name))

func save_recipe(recipe_name: String) -> bool:
	recipe_name = recipe_name.strip_edges()
	if recipe_name == "":
		recipe_name = "My Created Player"
	_recipes[recipe_name] = recipe_dict(recipe_name)
	var f := FileAccess.open(SAVE_PATH, FileAccess.WRITE)
	if f == null:
		_set_status("Recipe save failed: cannot open player profile save.")
		return false
	f.store_string(JSON.stringify(_recipes, "\t"))
	f.close()
	_refresh_recipe_picker()
	_sync_picker(_recipe_picker, recipe_name)
	_set_status("Saved recipe '%s' to the player profile." % recipe_name)
	return true

func load_recipe(recipe_name: String) -> bool:
	_load_recipes()
	var recipe: Dictionary = _recipes.get(recipe_name, {})
	if recipe.is_empty():
		_set_status("Recipe not found: " + recipe_name)
		return false
	_template_body = String(recipe.get("template_body", "eirie"))
	_template_face = String(recipe.get("template_face", "nanami"))
	if _template_face == "eirie":
		_template_face = "eirie_original_face"
	_template_body_strength = float(recipe.get("template_body_strength", 1.0))
	_template_face_strength = float(recipe.get("template_face_strength", 1.0))
	_face_values = (recipe.get("face_sliders", {}) as Dictionary).duplicate()
	_body_values = (recipe.get("body_sliders", {}) as Dictionary).duplicate()
	_swaps = (recipe.get("swaps", {}) as Dictionary).duplicate()
	for key in _slider_controls.keys():
		var parts := String(key).split(":", false, 1)
		var values: Dictionary = _face_values if parts[0] == "face" else _body_values
		(_slider_controls[key] as HSlider).set_value_no_signal(float(values.get(parts[1], 0.0)) * 100.0)
	_sync_picker(_template_body_picker, _template_body)
	_sync_picker(_template_face_picker, _template_face)
	for slot in _swap_pickers.keys():
		_sync_picker(_swap_pickers[slot], String(_swaps.get(slot, "")))
	if _recipe_name != null:
		_recipe_name.text = recipe_name
	_apply_all()
	_set_status("Loaded recipe '%s'." % recipe_name)
	return true

func dial_count() -> int:
	return _dial_targets.size()

func current_recipe_for_test() -> Dictionary:
	return recipe_dict(_recipe_name.text if _recipe_name != null else "Test")
