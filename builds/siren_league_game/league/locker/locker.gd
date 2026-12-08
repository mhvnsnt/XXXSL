extends Control
## XXXSL Locker - forked from the Creation Suite screen, which is itself a
## fork of 3D Fighter's character select (modules/fighter3d/scripts/ui/
## character_select.gd + .tscn, MIT) under the boss's ready-made rule: same
## frame, portrait grid, preview stage and info panel. The Locker is the home
## of the ONE character package: from here her stats re-tune (free in the
## Locker, locked in a series - STATS_SYSTEM.md decision 5), her look is set
## across the THREE mix-and-match systems (attire / accessories / sports
## gear - ATTIRE_SYSTEM.md), her saved full outfits live, and her package -
## ratings, derived sport lines, moveset, morphs, BJJ gi rank
## (BJJ_GI_SYSTEM.md) - is one tab away, with the Creation Suite a button
## away for morphs, teams and roster work.
##
## Pieces exist only where her own GLB carries the mesh (league/data/
## attire_map.json, built from the GLBs by league/locker/
## build_attire_map.py). Standard slots she does not own are shown as
## unavailable rows - never faked. Every save is add-only: locker state
## lands in LeagueData's custom_locker.json; shipped packages never change.

const HUB_SCENE := "res://league/hub/hub.tscn"
const CREATION_SCENE := "res://league/creation/creation.tscn"
const HEALTH_SCALE := 1200.0 # 3D Fighter's bar scale, kept (as creation.gd)
const PORTRAIT_INSET := 5 # px, as in the source screen
const WEARABLE := ["attire", "accessory", "gear"]

@onready var roster_box: GridContainer = %Roster
@onready var viewport: SubViewport = %Viewport
@onready var name_label: Label = %NameLabel
@onready var archetype_label: Label = %ArchetypeLabel
@onready var description_label: Label = %DescriptionLabel
@onready var power_bar: ProgressBar = %PowerBar
@onready var speed_bar: ProgressBar = %SpeedBar
@onready var health_bar: ProgressBar = %HealthBar
@onready var signature_label: Label = %SignatureLabel
@onready var title_label: Label = $Margin/VBox/Title
@onready var hint_label: Label = $Margin/VBox/Hint
@onready var tabs: TabContainer = %LockerTabs
@onready var sets_box: HBoxContainer = %SetsBox
@onready var attire_pieces_box: VBoxContainer = %AttirePieces
@onready var acc_pieces_box: VBoxContainer = %AccPieces
@onready var gear_pieces_box: VBoxContainer = %GearPieces
@onready var outfit_name_edit: LineEdit = %OutfitName
@onready var outfit_list: ItemList = %OutfitList
@onready var outfit_state_label: Label = %OutfitState
@onready var stat_grid: GridContainer = %StatGrid
@onready var lock_label: Label = %LockLabel
@onready var package_box: VBoxContainer = %PackageBox
@onready var comp_box: VBoxContainer = %CompBox

var _ld # LeagueData autoload
var _turntable: Node3D
var _packages: Array = [] # package Dictionaries, button order
var _focused: Dictionary = {}
var _model_instance: Node3D
var _spin := true

var _attire: Dictionary = {} # her attire_map entry {sets, pieces, missing}
var _piece_by_node: Dictionary = {} # node name -> piece Dictionary (map)
var _piece_nodes: Dictionary = {} # node name -> MeshInstance3D (live model)
var _piece_state: Dictionary = {} # node name -> bool (wearable pieces only)
var _checks: Dictionary = {} # node name -> CheckBox
var _unresolved: Array = [] # wearable map pieces not found in the live model
var _stat_spins: Dictionary = {}
var _stat_base: Dictionary = {} # shipped core line

func _ready() -> void:
	_ld = get_node("/root/LeagueData")
	Audio.music(&"menu")
	_build_preview_stage()
	roster_box.columns = 2
	var slugs: Array = _ld.package_slugs()
	for slug in slugs:
		var pkg: Dictionary = _ld.package_of(String(slug))
		_packages.append(pkg)
		roster_box.add_child(_make_portrait_button(pkg))
	for bar in [power_bar, speed_bar, health_bar]:
		bar.max_value = 1.0
	_wire_locker_panel()
	hint_label.text = "Arrows / stick to choose  ·  pieces are her own files - missing slots show as unavailable  ·  Esc back to the hub"
	if _packages.size() > 0:
		var start := 0
		var want := "laura_matsuda"
		if String(_ld.pending_focus_slug) != "":
			want = String(_ld.pending_focus_slug)
			_ld.pending_focus_slug = ""
		for i in _packages.size():
			if String(_packages[i].get("slug", "")) == want:
				start = i
				break
		(roster_box.get_child(start) as Button).grab_focus()
		_show_details(_packages[start])

func _process(delta: float) -> void:
	if _spin and _turntable != null and _model_instance != null:
		_turntable.rotate_y(delta * 0.25)

func _unhandled_input(event: InputEvent) -> void:
	if event.is_action_pressed("ui_cancel"):
		get_tree().change_scene_to_file(HUB_SCENE)

func set_turntable(on: bool) -> void:
	_spin = on
	if _turntable != null:
		_turntable.rotation = Vector3.ZERO

func show_tab(i: int) -> void:
	tabs.current_tab = i

func model_ready() -> bool:
	return _model_instance != null

func resolved_count() -> int:
	return _piece_nodes.size()

func unresolved_count() -> int:
	return _unresolved.size()

# ------------------------------------------------- preview stage (theirs)

func _build_preview_stage() -> void:
	var env := Environment.new()
	env.background_mode = Environment.BG_CLEAR_COLOR
	env.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
	env.ambient_light_color = Color(0.5, 0.55, 0.7)
	env.ambient_light_energy = 0.45
	env.tonemap_mode = Environment.TONE_MAPPER_AGX
	env.glow_enabled = true
	var world_env := WorldEnvironment.new()
	world_env.environment = env
	viewport.add_child(world_env)

	var key := SpotLight3D.new()
	key.light_energy = 18.0
	key.spot_range = 10.0
	key.spot_angle = 30.0
	key.shadow_enabled = true
	viewport.add_child(key)
	key.look_at_from_position(Vector3(1.2, 4.5, -2.5), Vector3(0, 0.9, 0))

	var rim := DirectionalLight3D.new()
	rim.light_energy = 1.8
	rim.light_color = Color(0.5, 0.65, 1.0)
	viewport.add_child(rim)
	rim.look_at_from_position(Vector3(-1.0, 2.0, 2.0), Vector3(0, 1.0, 0))

	var floor_mesh := CylinderMesh.new()
	floor_mesh.top_radius = 1.1
	floor_mesh.bottom_radius = 1.1
	floor_mesh.height = 0.06
	var floor_mat := StandardMaterial3D.new()
	floor_mat.albedo_color = Color(0.1, 0.1, 0.13)
	floor_mat.metallic = 0.5
	floor_mat.roughness = 0.3
	floor_mesh.material = floor_mat
	var floor_disc := MeshInstance3D.new()
	floor_disc.mesh = floor_mesh
	floor_disc.position.y = -0.03
	viewport.add_child(floor_disc)

	_turntable = Node3D.new()
	viewport.add_child(_turntable)

	var camera := Camera3D.new()
	camera.fov = 32.0
	viewport.add_child(camera)
	camera.look_at_from_position(Vector3(0, 1.25, -4.8), Vector3(0, 0.95, 0))
	camera.current = true

# ---------------------------------------------- portrait grid (theirs)

func _columns() -> int:
	return 1 if _packages.size() <= 5 else 2

func _pkg_color(pkg: Dictionary) -> Color:
	var c: Array = (pkg.get("display", {}) as Dictionary).get("placeholder_color", [0.3, 0.3, 0.35, 1.0])
	if c.size() >= 3:
		return Color(float(c[0]), float(c[1]), float(c[2]))
	return Color(0.3, 0.3, 0.35)

func _make_portrait_button(pkg: Dictionary) -> Button:
	var button := Button.new()
	var count := maxi(_packages.size(), 1)
	var rows := ceili(float(count) / _columns())
	var side := clampf((760.0 - 18.0 * (rows - 1)) / rows, 110.0, 240.0)
	button.custom_minimum_size = Vector2(side, side)
	button.clip_contents = true
	var portrait := TextureRect.new()
	var ppath := String((pkg.get("model", {}) as Dictionary).get("portrait", ""))
	portrait.texture = _load_texture(ppath)
	portrait.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	portrait.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_COVERED
	portrait.mouse_filter = Control.MOUSE_FILTER_IGNORE
	portrait.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT, Control.PRESET_MODE_MINSIZE, PORTRAIT_INSET)
	button.add_child(portrait)
	var label := Label.new()
	label.text = String(pkg.get("display_name", pkg.get("slug", "?")))
	label.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	label.add_theme_font_size_override("font_size", 22)
	label.add_theme_constant_override("outline_size", 8)
	label.add_theme_color_override("font_outline_color", Color(0, 0, 0, 0.85))
	label.mouse_filter = Control.MOUSE_FILTER_IGNORE
	label.set_anchors_and_offsets_preset(Control.PRESET_BOTTOM_WIDE, Control.PRESET_MODE_MINSIZE, PORTRAIT_INSET)
	label.grow_vertical = Control.GROW_DIRECTION_BEGIN
	button.add_child(label)

	var base := _pkg_color(pkg)
	var normal := StyleBoxFlat.new()
	normal.bg_color = base.darkened(0.7)
	normal.set_corner_radius_all(10)
	normal.set_border_width_all(3)
	normal.border_color = base.darkened(0.3)
	var focused := normal.duplicate() as StyleBoxFlat
	focused.bg_color = base.darkened(0.4)
	focused.set_border_width_all(5)
	focused.border_color = Color(1, 0.85, 0.3)
	button.add_theme_stylebox_override("normal", normal)
	button.add_theme_stylebox_override("hover", focused)
	button.add_theme_stylebox_override("pressed", focused)
	button.add_theme_stylebox_override("focus", focused)

	button.focus_entered.connect(_show_details.bind(pkg))
	button.mouse_entered.connect(func() -> void: button.grab_focus())
	button.pressed.connect(func() -> void:
		Audio.sfx(&"ui_accept", -4.0)
		_show_details(pkg))
	return button

# ---------------------------------------------------------------- details

func select_girl(slug: String) -> void:
	for i in _packages.size():
		if String(_packages[i].get("slug", "")) == slug:
			(roster_box.get_child(i) as Button).grab_focus()
			_show_details(_packages[i])
			return

func _show_details(pkg: Dictionary) -> void:
	_focused = pkg
	var slug := String(pkg.get("slug", ""))
	var ident: Dictionary = pkg.get("identity", {})
	name_label.text = String(pkg.get("display_name", "")).to_upper()
	archetype_label.text = "%s - %s" % [String(ident.get("archetype", "")), String(ident.get("team", ""))]
	description_label.text = String(ident.get("description", ""))
	_refresh_info_bars()
	var moves: Array = (pkg.get("moveset", {}) as Dictionary).get("moves", [])
	var lines := PackedStringArray()
	for i in mini(moves.size(), 9):
		lines.append(String(moves[i]).replace("_", " ").capitalize())
	if lines.is_empty():
		lines.append("Moveset + package: see the Package tab")
	signature_label.text = "\n".join(lines)
	_attire = _ld.attire_of(slug)
	_load_model(pkg)
	_init_piece_state()
	_apply_all_pieces()
	_build_attire_tab()
	_build_piece_tab(acc_pieces_box, "accessory")
	_build_piece_tab(gear_pieces_box, "gear")
	_refresh_outfit_list()
	_build_stat_controls()
	_build_package_tab()
	_build_components_tab()
	outfit_name_edit.text = String(pkg.get("display_name", "")) + " Look"

func _refresh_info_bars() -> void:
	var slug := String(_focused.get("slug", ""))
	var core: Dictionary = _ld.effective_core(slug)
	power_bar.value = float(core.get("Power", 0)) / 100.0
	speed_bar.value = float(core.get("Speed", 0)) / 100.0
	var derived := _derive(core, _focused_height())
	health_bar.value = float((derived.get("fighting", {}) as Dictionary).get("health_pool", 0)) / HEALTH_SCALE

func _focused_height() -> float:
	return float((_focused.get("model", {}) as Dictionary).get("height_m", 0.0))

func _load_texture(path: String) -> Texture2D:
	if path == "":
		return null
	if ResourceLoader.exists(path):
		return load(path)
	# Import-cache fallback: read the loose image straight off disk.
	var img := Image.new()
	if img.load(ProjectSettings.globalize_path(path)) == OK:
		return ImageTexture.create_from_image(img)
	return null

var _loaded_glb := ""
func _load_model(pkg: Dictionary) -> void:
	print("locker: load_model ", pkg.get("display_name"))
	var glb_path := String((pkg.get("model", {}) as Dictionary).get("glb", ""))
	if glb_path == "":
		return
	if glb_path == _loaded_glb and _model_instance != null:
		_resolve_pieces() # same girl - keep state, re-resolve cheaply
		return
	_loaded_glb = glb_path
	if _model_instance != null:
		var old := _model_instance
		_model_instance = null
		if old.get_parent() != null:
			old.get_parent().remove_child(old)
		old.free()
	if ResourceLoader.exists(glb_path):
		var ps: PackedScene = load(glb_path)
		if ps != null:
			_model_instance = ps.instantiate() as Node3D
	if _model_instance == null:
		# Runtime GLB load (no import cache needed - the VM's cache is
		# incomplete; same fallback as the Creation Suite).
		var doc := GLTFDocument.new()
		var state := GLTFState.new()
		if doc.append_from_file(ProjectSettings.globalize_path(glb_path), state) == OK:
			_model_instance = doc.generate_scene(state) as Node3D
	if _model_instance == null:
		return
	_turntable.add_child(_model_instance)
	_play_idle(_model_instance)
	_resolve_pieces()
	_normalize_height()

func _play_idle(root: Node3D) -> void:
	var ap := _find_animation_player(root)
	if ap == null:
		return
	var names := ap.get_animation_list()
	if names.is_empty():
		return
	var pick := ""
	for n in names:
		if "idle" in String(n).to_lower():
			pick = String(n)
			break
	if pick == "":
		pick = String(names[0])
	var anim := ap.get_animation(pick)
	if anim != null:
		anim.loop_mode = Animation.LOOP_LINEAR
	ap.play(pick)

func _find_animation_player(n: Node) -> AnimationPlayer:
	if n is AnimationPlayer:
		return n
	for c in n.get_children():
		var r := _find_animation_player(c)
		if r != null:
			return r
	return null

func _normalize_height() -> void:
	await get_tree().process_frame
	await get_tree().process_frame
	if _model_instance == null:
		return
	var aabb := AABB()
	var first := true
	var inv := _turntable.global_transform.affine_inverse()
	for mi in _mesh_instances(_model_instance):
		var a: AABB = (inv * mi.global_transform) * mi.get_aabb()
		if first:
			aabb = a
			first = false
		else:
			aabb = aabb.merge(a)
	if first or aabb.size.y <= 0.01:
		return
	var s := 1.78 / aabb.size.y
	_model_instance.scale = Vector3.ONE * s
	_model_instance.position.y = -aabb.position.y * s

func _mesh_instances(root: Node) -> Array:
	var out: Array = []
	if root is MeshInstance3D:
		out.append(root)
	for c in root.get_children():
		out.append_array(_mesh_instances(c))
	return out

# ------------------------------------------------------- piece resolution

func _norm_key(s: String) -> String:
	# The runtime GLTF loader rewrites dotted node names (Laura's "L.Top"
	# arrives as "L_Top"), so matching is done on a punctuation-free key:
	# case and every non-alphanumeric character are ignored on both sides.
	var out := ""
	for ch in s.to_lower():
		if (ch >= "a" and ch <= "z") or (ch >= "0" and ch <= "9"):
			out += ch
	return out

func _resolve_pieces() -> void:
	_piece_by_node.clear()
	_piece_nodes.clear()
	_unresolved.clear()
	for p in _attire.get("pieces", []):
		_piece_by_node[String((p as Dictionary).get("node", ""))] = p
	if _model_instance == null:
		return
	# Index live meshes by node name, trimmed name, mesh resource name and
	# the punctuation-free key of each (see _norm_key).
	var by_key: Dictionary = {}
	for mi in _mesh_instances(_model_instance):
		var m := mi as MeshInstance3D
		by_key[m.name] = m
		by_key[m.name.strip_edges()] = m
		by_key[_norm_key(m.name)] = m
		if m.mesh != null and m.mesh.resource_name != "":
			by_key[m.mesh.resource_name] = m
			by_key[_norm_key(m.mesh.resource_name)] = m
	for node_name in _piece_by_node.keys():
		var p: Dictionary = _piece_by_node[node_name]
		var found: MeshInstance3D = null
		if by_key.has(node_name):
			found = by_key[node_name]
		elif by_key.has(node_name.strip_edges()):
			found = by_key[node_name.strip_edges()]
		elif by_key.has(_norm_key(node_name)):
			found = by_key[_norm_key(node_name)]
		if found != null:
			_piece_nodes[node_name] = found
		elif String(p.get("system", "")) in WEARABLE:
			_unresolved.append(node_name)
	if not _unresolved.is_empty():
		print("locker: UNRESOLVED pieces for ", _focused.get("slug"), ": ", _unresolved)
	print("locker: pieces resolved=", _piece_nodes.size(), " unresolved=", _unresolved.size())

# ------------------------------------------------------------ piece state

func _init_piece_state() -> void:
	_piece_state.clear()
	for node_name in _piece_by_node.keys():
		var p: Dictionary = _piece_by_node[node_name]
		if String(p.get("system", "")) in WEARABLE:
			_piece_state[node_name] = bool(p.get("default_on", true))
	var saved: Dictionary = _ld.locker_profile(String(_focused.get("slug", ""))).get("current", {})
	for node_name in saved.keys():
		if _piece_state.has(node_name):
			_piece_state[node_name] = bool(saved[node_name])

func _apply_all_pieces() -> void:
	for node_name in _piece_state.keys():
		_apply_piece(node_name)

func _apply_piece(node_name: String) -> void:
	if _piece_nodes.has(node_name):
		(_piece_nodes[node_name] as MeshInstance3D).visible = bool(_piece_state.get(node_name, true))

func piece_on(node_name: String) -> bool:
	return bool(_piece_state.get(node_name, false))

## Set one piece on/off, live on the model, and persist her current look.
func set_piece(node_name: String, on: bool, persist := true) -> void:
	if not _piece_state.has(node_name):
		return
	_piece_state[node_name] = on
	# Hairstyle exclusivity: one style at a time (her other styles' pieces
	# are components of a different look, per the attire map's style tags).
	var p: Dictionary = _piece_by_node.get(node_name, {})
	if on and String(p.get("group", "")) == "hair":
		var style := String(p.get("style", ""))
		for other in _piece_state.keys():
			var op: Dictionary = _piece_by_node.get(other, {})
			if other != node_name and String(op.get("group", "")) == "hair" \
					and String(op.get("style", "")) != style:
				_piece_state[other] = false
				_apply_piece(other)
				if _checks.has(other):
					(_checks[other] as CheckBox).set_pressed_no_signal(false)
	_apply_piece(node_name)
	if _checks.has(node_name):
		(_checks[node_name] as CheckBox).set_pressed_no_signal(on)
	if persist:
		_persist_current()
	_update_outfit_state_label()

func _persist_current() -> void:
	_ld.save_locker_current(String(_focused.get("slug", "")), _piece_state)

## Apply an attire set: that set's pieces on, her other attire off.
## Accessories and gear are NOT touched (the systems are independent).
func apply_set(set_id: String) -> void:
	for node_name in _piece_state.keys():
		var p: Dictionary = _piece_by_node[node_name]
		if String(p.get("system", "")) != "attire":
			continue
		_piece_state[node_name] = set_id != "nude" and String(p.get("set", "")) == set_id
		_apply_piece(node_name)
		if _checks.has(node_name):
			(_checks[node_name] as CheckBox).set_pressed_no_signal(bool(_piece_state[node_name]))
	_persist_current()
	_update_outfit_state_label()

# -------------------------------------------------------------- tabs build

func _wire_locker_panel() -> void:
	(%SaveOutfitBtn as Button).pressed.connect(_on_save_outfit)
	(%ApplyOutfitBtn as Button).pressed.connect(_on_apply_outfit)
	(%DeleteOutfitBtn as Button).pressed.connect(_on_delete_outfit)
	(%ResetLookBtn as Button).pressed.connect(_on_reset_look)
	(%SaveStatsBtn as Button).pressed.connect(_on_save_stats)
	(%ResetStatsBtn as Button).pressed.connect(_on_reset_stats)
	(%OpenCreationBtn as Button).pressed.connect(_on_open_creation)

func _section_label(box: VBoxContainer, text: String) -> void:
	var head := Label.new()
	head.text = text
	head.add_theme_font_size_override("font_size", 16)
	head.add_theme_color_override("font_color", Color(1, 0.85, 0.3))
	box.add_child(head)

func _unavailable_row(box: VBoxContainer, label: String) -> void:
	var cb := CheckBox.new()
	cb.text = label + " - not in her files"
	cb.disabled = true
	cb.tooltip_text = "This slot exists in the system, but her own files do not carry the piece. Shown unavailable - never faked."
	box.add_child(cb)

func _build_attire_tab() -> void:
	for c in sets_box.get_children():
		c.queue_free()
	for c in attire_pieces_box.get_children():
		c.queue_free()
	_checks.clear()
	var sets: Array = _attire.get("sets", [])
	if sets.is_empty():
		var l := Label.new()
		l.text = "No attire pieces in her exported GLB - she has no clothing meshes in her file (see Package tab). Nothing is faked."
		l.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
		attire_pieces_box.add_child(l)
	for s in sets:
		var b := Button.new()
		b.text = String((s as Dictionary).get("label", ""))
		var sid := String((s as Dictionary).get("id", ""))
		b.pressed.connect(func() -> void:
			Audio.sfx(&"ui_accept", -4.0)
			apply_set(sid))
		sets_box.add_child(b)
	_build_piece_rows(attire_pieces_box, "attire")
	var missing: Array = (_attire.get("missing", {}) as Dictionary).get("attire", [])
	for m in missing:
		_unavailable_row(attire_pieces_box, String(m))

func _build_piece_tab(box: VBoxContainer, system: String) -> void:
	for c in box.get_children():
		c.queue_free()
	_build_piece_rows(box, system)
	var missing: Array = (_attire.get("missing", {}) as Dictionary).get(system, [])
	for m in missing:
		_unavailable_row(box, String(m))

func _build_piece_rows(box: VBoxContainer, system: String) -> void:
	var any := false
	var last_set := ""
	for p in _attire.get("pieces", []):
		var pd := p as Dictionary
		if String(pd.get("system", "")) != system:
			continue
		any = true
		if system == "attire":
			var sid := String(pd.get("set", ""))
			if sid != last_set:
				last_set = sid
				_section_label(box, _set_label(sid).to_upper())
		var node_name := String(pd.get("node", ""))
		var cb := CheckBox.new()
		cb.text = String(pd.get("label", node_name))
		if String(pd.get("group", "")) == "hair":
			cb.text += " (hair)"
		cb.button_pressed = bool(_piece_state.get(node_name, false))
		if _unresolved.has(node_name):
			cb.text += " [mesh not found in model]"
			cb.disabled = true
		cb.toggled.connect(_on_piece_toggled.bind(node_name))
		box.add_child(cb)
		_checks[node_name] = cb
	if not any:
		var l := Label.new()
		l.text = "No %s pieces in her files." % system
		l.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
		box.add_child(l)

func _set_label(set_id: String) -> String:
	for s in _attire.get("sets", []):
		if String((s as Dictionary).get("id", "")) == set_id:
			return String((s as Dictionary).get("label", set_id))
	return set_id

func _on_piece_toggled(on: bool, node_name: String) -> void:
	set_piece(node_name, on)

# ---------------------------------------------------------------- outfits

func _refresh_outfit_list() -> void:
	outfit_list.clear()
	var outfits: Array = _ld.locker_profile(String(_focused.get("slug", ""))).get("outfits", [])
	for o in outfits:
		outfit_list.add_item(String((o as Dictionary).get("name", "")))
	_update_outfit_state_label()

func _update_outfit_state_label() -> void:
	if not is_inside_tree():
		return
	var on_count := 0
	for k in _piece_state.keys():
		if bool(_piece_state[k]):
			on_count += 1
	outfit_state_label.text = "On her now: %d of %d pieces. Current look auto-saves; name it here to keep it as a full outfit." % [on_count, _piece_state.size()]

func _on_save_outfit() -> void:
	save_outfit_now(outfit_name_edit.text)

func save_outfit_now(outfit_name: String) -> bool:
	if outfit_name.strip_edges() == "":
		outfit_name = String(_focused.get("display_name", "")) + " Look"
	var ok: bool = _ld.save_locker_outfit(String(_focused.get("slug", "")), outfit_name, _piece_state)
	hint_label.text = ("Saved full outfit '%s' (all three systems)." % outfit_name) if ok else "Outfit save FAILED - see console."
	_refresh_outfit_list()
	return ok

func _on_apply_outfit() -> void:
	var sel := outfit_list.get_selected_items()
	if sel.is_empty():
		return
	apply_outfit_now(outfit_list.get_item_text(sel[0]))

func apply_outfit_now(outfit_name: String) -> bool:
	var outfits: Array = _ld.locker_profile(String(_focused.get("slug", ""))).get("outfits", [])
	for o in outfits:
		if String((o as Dictionary).get("name", "")) == outfit_name:
			var pieces: Dictionary = (o as Dictionary).get("pieces", {})
			for node_name in _piece_state.keys():
				if pieces.has(node_name):
					_piece_state[node_name] = bool(pieces[node_name])
				_apply_piece(node_name)
				if _checks.has(node_name):
					(_checks[node_name] as CheckBox).set_pressed_no_signal(bool(_piece_state[node_name]))
			_persist_current()
			_update_outfit_state_label()
			hint_label.text = "Applied full outfit '%s'." % outfit_name
			return true
	return false

func _on_delete_outfit() -> void:
	var sel := outfit_list.get_selected_items()
	if sel.is_empty():
		return
	var nm := outfit_list.get_item_text(sel[0])
	if _ld.delete_locker_outfit(String(_focused.get("slug", "")), nm):
		hint_label.text = "Deleted outfit '%s'." % nm
	_refresh_outfit_list()

func _on_reset_look() -> void:
	for node_name in _piece_state.keys():
		var p: Dictionary = _piece_by_node[node_name]
		_piece_state[node_name] = bool(p.get("default_on", true))
		_apply_piece(node_name)
		if _checks.has(node_name):
			(_checks[node_name] as CheckBox).set_pressed_no_signal(bool(_piece_state[node_name]))
	_persist_current()
	_update_outfit_state_label()
	hint_label.text = "Back to her shipped look."

# ------------------------------------------------------------------ stats

func _grid_header(text: String) -> void:
	var l := Label.new()
	l.text = text
	l.add_theme_font_size_override("font_size", 15)
	l.add_theme_color_override("font_color", Color(1, 0.85, 0.3))
	stat_grid.add_child(l)
	stat_grid.add_child(Label.new())
	stat_grid.add_child(Label.new())

func _grid_readonly_row(stat_name: String, value: int, ceiling: int) -> void:
	var l := Label.new()
	l.text = LeagueStats.display_name(stat_name)
	stat_grid.add_child(l)
	var v := Label.new()
	v.text = "%d" % value
	stat_grid.add_child(v)
	var c := Label.new()
	c.text = "(ceiling: %d)" % ceiling
	stat_grid.add_child(c)

func _build_stat_controls() -> void:
	for c in stat_grid.get_children():
		c.queue_free()
	_stat_spins.clear()
	var slug := String(_focused.get("slug", ""))
	var league_name := String((_focused.get("identity", {}) as Dictionary).get("league_name", ""))
	# The full card comes from the ONE stat core (league/data/
	# stat_lines.json): the shipped line is the base, her live values
	# (growth + re-tunes) sit in the spins, and every spin is bounded
	# by her Potential ceiling - her body sets it (decisions 4 + 5).
	var line: Dictionary = _ld.stat_line(league_name)
	var live: Dictionary = _ld.effective_stat_line(league_name)
	if not line.is_empty():
		_stat_base = (line.get("core", {}) as Dictionary).duplicate()
	else:
		_stat_base = (_focused.get("stats", {}) as Dictionary).get("core", {})
	var effective: Dictionary = _ld.effective_core(slug)
	_grid_header("CORE LINE - re-tune (free, ceiling-bound)")
	for stat_name in LeagueStats.CORE_STATS:
		if not _stat_base.has(stat_name):
			continue
		var ceiling: int = _ld.effective_ceiling(league_name, String(stat_name))
		var l := Label.new()
		l.text = LeagueStats.display_name(String(stat_name))
		stat_grid.add_child(l)
		var spin := SpinBox.new()
		spin.min_value = 0
		spin.max_value = ceiling
		spin.step = 1
		spin.value = clampf(float(effective.get(stat_name, _stat_base[stat_name])), 0.0, float(ceiling))
		spin.editable = not _ld.series_lock
		stat_grid.add_child(spin)
		_stat_spins[stat_name] = spin
		var base := Label.new()
		base.text = "(shipped: %d · ceiling: %d)" % [int(_stat_base[stat_name]), ceiling]
		stat_grid.add_child(base)
	if _stat_base.is_empty():
		var l := Label.new()
		l.text = "No stat line on file for her yet."
		stat_grid.add_child(l)
	if not line.is_empty():
		# Her sport lines are NOT spun here - they grow by play and
		# drills (decision 6); the card shows them live with ceilings.
		_grid_header("BASKETBALL LINE - grows by play + drills")
		for stat_name in LeagueStats.BASKETBALL_STATS:
			_grid_readonly_row(String(stat_name),
				LeagueStats.stat_of(live, String(stat_name)),
				_ld.effective_ceiling(league_name, String(stat_name)))
		_grid_header("FOOTBALL LINE - grows by play + drills")
		for stat_name in LeagueStats.FOOTBALL_STATS:
			_grid_readonly_row(String(stat_name),
				LeagueStats.stat_of(live, String(stat_name)),
				_ld.effective_ceiling(league_name, String(stat_name)))
		_grid_header("OVERALL (position-weighted - decision 3)")
		var pos: Dictionary = live.get("positions", {})
		var ov: Dictionary = live.get("overall", {})
		var lb := Label.new()
		lb.text = "Overall - Basketball (%s)" % String(pos.get("basketball", ""))
		stat_grid.add_child(lb)
		var vb := Label.new()
		vb.text = "%d" % int(ov.get("basketball", 0))
		stat_grid.add_child(vb)
		stat_grid.add_child(Label.new())
		var lf := Label.new()
		lf.text = "Overall - Football (%s)" % String(pos.get("football", ""))
		stat_grid.add_child(lf)
		var vf := Label.new()
		vf.text = "%d" % int(ov.get("football", 0))
		stat_grid.add_child(vf)
		stat_grid.add_child(Label.new())
	var lock_text := "Series lock: ON - builds are locked while a match series runs (STATS_SYSTEM.md)." if _ld.series_lock \
		else "Series lock: OFF - re-tune is free in the Locker."
	var state: Dictionary = _ld.growth_state(league_name)
	var ratings: Dictionary = state.get("ratings", {})
	if not ratings.is_empty():
		var grown := PackedStringArray()
		for stat_name in ratings.keys():
			grown.append("%s +%d" % [LeagueStats.display_name(String(stat_name)),
				int(ratings[stat_name]) - LeagueStats.stat_of(line, String(stat_name))])
		lock_text += "\nGrown by play: " + " · ".join(grown)
	lock_label.text = lock_text
	(%SaveStatsBtn as Button).disabled = _ld.series_lock
	(%ResetStatsBtn as Button).disabled = _ld.series_lock

func _stat_overrides_from_spins() -> Dictionary:
	var out := {}
	for stat_name in _stat_spins.keys():
		var v := int((_stat_spins[stat_name] as SpinBox).value)
		if v != int(_stat_base.get(stat_name, v)):
			out[stat_name] = v
	return out

func set_stat(stat_name: String, value: int) -> void:
	if _stat_spins.has(stat_name):
		(_stat_spins[stat_name] as SpinBox).value = value

func stat_value(stat_name: String) -> int:
	if _stat_spins.has(stat_name):
		return int((_stat_spins[stat_name] as SpinBox).value)
	return int(_stat_base.get(stat_name, 0))

func _on_save_stats() -> void:
	save_stats_now()

func save_stats_now() -> bool:
	if _ld.series_lock:
		hint_label.text = "Series lock is ON - re-tune is closed until the series ends."
		return false
	var ok: bool = _ld.save_locker_stats(String(_focused.get("slug", "")), _stat_overrides_from_spins())
	hint_label.text = "Re-tune saved to her locker profile - sport lines re-derived." if ok else "Re-tune save FAILED - see console."
	_refresh_info_bars()
	_build_package_tab()
	return ok

func _on_reset_stats() -> void:
	for stat_name in _stat_spins.keys():
		(_stat_spins[stat_name] as SpinBox).value = float(_stat_base.get(stat_name, 0))
	save_stats_now()

# ------------------------------------------------- derivation (STATS_SYSTEM
# Part 5 translation layer - a 1:1 port of build_packages.py derived(), so a
# Locker re-tune re-derives her sport lines instantly, same numbers as the
# package build. Python round() is half-even; _pyround matches it.)

func _pyround(x: float) -> int:
	var f := floorf(x)
	var d := x - f
	if d < 0.5:
		return int(f)
	if d > 0.5:
		return int(f) + 1
	return int(f) if int(f) % 2 == 0 else int(f) + 1

func _derive(core: Dictionary, height_m: float) -> Dictionary:
	var out := {}
	var g := func(k: String) -> Variant: return core.get(k)
	if g.call("Mass") != null:
		out["fighting"] = {"health_pool": _pyround(850.0 + float(g.call("Mass")) * 2.5)}
	if g.call("Power") != null and g.call("Agility") != null:
		if not out.has("fighting"):
			out["fighting"] = {}
		out["fighting"]["Pitch / Strike"] = _pyround((float(g.call("Power")) + float(g.call("Agility"))) / 2.0)
	if g.call("Grapple") != null:
		if not out.has("fighting"):
			out["fighting"] = {}
		out["fighting"]["Catch / Grapple"] = int(g.call("Grapple"))
	if g.call("Speed") != null and g.call("Agility") != null:
		var pace := _pyround((float(g.call("Speed")) + float(g.call("Agility"))) / 2.0)
		out["football"] = {"Separation / Route": pace}
		out["soccer"] = {"Pace": pace}
	if g.call("Mass") != null and g.call("Power") != null:
		var wall := _pyround((float(g.call("Mass")) + float(g.call("Power"))) / 2.0)
		if not out.has("football"):
			out["football"] = {}
		out["football"]["Wall / Block"] = wall
		var bt := 0.0
		if g.call("BreakTackle") != null:
			bt = (float(g.call("Mass")) + float(g.call("Power")) + float(g.call("BreakTackle"))) / 3.0
		else:
			bt = (float(g.call("Mass")) + float(g.call("Power"))) / 2.0
		out["football"]["Bulldoze / Break-tackle"] = _pyround(bt)
		if not out.has("soccer"):
			out["soccer"] = {}
		out["soccer"]["Physical"] = wall
	if g.call("Agility") != null and height_m > 0.0:
		out["basketball"] = {"Clamps / Defense": int(g.call("Agility"))}
		if g.call("Mass") != null:
			out["basketball"]["Boards / Rebound"] = int(g.call("Mass"))
	return out

# --------------------------------------------------------------- package tab

func _pkg_label(text: String, header := false) -> void:
	var l := Label.new()
	l.text = text
	l.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	if header:
		l.add_theme_font_size_override("font_size", 16)
		l.add_theme_color_override("font_color", Color(1, 0.85, 0.3))
	package_box.add_child(l)

func _build_package_tab() -> void:
	for c in package_box.get_children():
		c.queue_free()
	var slug := String(_focused.get("slug", ""))
	var ident: Dictionary = _focused.get("identity", {})
	_pkg_label("CHARACTER PACKAGE", true)
	_pkg_label("%s - %s" % [String(_focused.get("display_name", "")), String(ident.get("team", ""))])
	_pkg_label("Football: %s · Basketball: %s" % [String(ident.get("football_position", "")), String(ident.get("basketball_position", ""))])
	var core: Dictionary = _ld.effective_core(slug)
	var overrides: Dictionary = _ld.locker_profile(slug).get("stat_overrides", {})
	_pkg_label("CORE LINE (live - * = re-tuned in the Locker)", true)
	if core.is_empty():
		_pkg_label("No stat line on file for her yet.")
	else:
		var parts := PackedStringArray()
		for k in core.keys():
			parts.append("%s %d%s" % [LeagueStats.display_name(String(k)), int(core[k]), "*" if overrides.has(k) else ""])
		_pkg_label(" · ".join(parts))
	_pkg_label("DERIVED SPORT LINES (from her live core line)", true)
	var derived := _derive(core, _focused_height())
	if derived.is_empty():
		_pkg_label("Nothing derivable yet.")
	for sport in ["fighting", "football", "basketball", "soccer"]:
		if derived.has(sport):
			var parts := PackedStringArray()
			for k in (derived[sport] as Dictionary).keys():
				parts.append("%s %d" % [String(k), int(derived[sport][k])])
			_pkg_label("%s: %s" % [sport.capitalize(), " · ".join(parts)])
	var league_name := String(ident.get("league_name", ""))
	var full_line: Dictionary = _ld.effective_stat_line(league_name)
	if not full_line.is_empty():
		_pkg_label("OVERALL + POTENTIAL (decisions 3 + 4)", true)
		var pos: Dictionary = full_line.get("positions", {})
		var ov: Dictionary = full_line.get("overall", {})
		_pkg_label("Overall: Basketball %d (%s) · Football %d (%s)" % [
			int(ov.get("basketball", 0)), String(pos.get("basketball", "")),
			int(ov.get("football", 0)), String(pos.get("football", ""))])
		var room := PackedStringArray()
		for stat_name in LeagueStats.TRAINABLE:
			var cur := LeagueStats.stat_of(full_line, String(stat_name))
			var cap: int = _ld.effective_ceiling(league_name, String(stat_name))
			if cap > cur:
				room.append("%s %d -> %d" % [LeagueStats.display_name(String(stat_name)), cur, cap])
		_pkg_label("Room to grow (play + drills fill toward the ceiling): " + (" · ".join(room) if not room.is_empty() else "none - she is at her ceilings"))
		_pkg_label("Physical core (THICCness / Mass, Truck / Power, Run / Speed, Shake / Agility, Mitts / Catch-Hands, Wreck / Tackle, Catch / Grapple) never grows by reps: it moves only on a body change - a Locker build edit, up to the ceiling above.")
		_pkg_label("GROWTH (decision 6)", true)
		var gstate: Dictionary = _ld.growth_state(league_name)
		var gratings: Dictionary = gstate.get("ratings", {})
		if gratings.is_empty():
			_pkg_label("No growth yet - match play and drills grow her sport lines toward the ceilings above.")
		else:
			var gparts := PackedStringArray()
			for stat_name in gratings.keys():
				gparts.append("%s +%d" % [LeagueStats.display_name(String(stat_name)),
					int(gratings[stat_name]) - LeagueStats.stat_of(_ld.stat_line(league_name), String(stat_name))])
			_pkg_label("Grown: " + " · ".join(gparts) + " · Cap breaks used: %d" % int(gstate.get("cap_breaks", 0)))
	var moveset: Dictionary = _focused.get("moveset", {})
	_pkg_label("MOVESET", true)
	_pkg_label("3D Fighter character file + league grapple graph (%s). Situational slots per STATS_SYSTEM.md; edit in the Creation Suite." % String(moveset.get("grapple_graph", "league/grapple_graph.json")).get_file())
	var morphs: Dictionary = _focused.get("morphs", {})
	_pkg_label("MORPHS", true)
	_pkg_label("Her own dials in GLB: %d (source keys on file: %d). Morph sliders live in the Creation Suite." % [int(morphs.get("user_dials", 0)), int(morphs.get("shape_keys_in_source", 0))])
	_pkg_label("WARDROBE (from her own files)", true)
	var counts := {"attire": 0, "accessory": 0, "gear": 0}
	for p in _attire.get("pieces", []):
		var sysname := String((p as Dictionary).get("system", ""))
		if counts.has(sysname):
			counts[sysname] += 1
	_pkg_label("Attire pieces: %d · Accessories: %d · Gear: %d · Sets: %d (incl. Nude)" % [counts["attire"], counts["accessory"], counts["gear"], (_attire.get("sets", []) as Array).size()])
	_pkg_label("BJJ - GI RANK", true)
	var bjj: Dictionary = _focused.get("bjj", {})
	if bjj.is_empty():
		_pkg_label("No rank record in her package.")
	else:
		_pkg_label("Belt: %s, %d stripe(s) · Gi record: %d W / %d L" % [String(bjj.get("belt", "White")), int(bjj.get("stripes", 0)), int(bjj.get("gi_wins", 0)), int(bjj.get("gi_losses", 0))])
		_pkg_label(String(bjj.get("note", "")))
	_pkg_label("BJJ Gi (the uniform attire for BJJ): not in her files - gi play unlocks when a gi mesh exists for her. Shown unavailable, never faked.")

func _comp_label(text: String, header := false) -> void:
	var l := Label.new()
	l.text = text
	l.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	if header:
		l.add_theme_font_size_override("font_size", 16)
		l.add_theme_color_override("font_color", Color(1, 0.85, 0.3))
	comp_box.add_child(l)

## Components tab: her recorded component applications (the physique-
## lock record) + the full swappable library from components.json +
## her attire file's piece-library / reskin summary (attires feed).
func _build_components_tab() -> void:
	for c in comp_box.get_children():
		c.queue_free()
	var slug := String(_focused.get("slug", ""))
	_comp_label("HER COMPONENT APPLICATIONS", true)
	var apps: Array = _ld.component_applications_for(slug)
	if apps.is_empty():
		_comp_label("None recorded for her. Applications are additive shape-key dials, proven per girl before they are recorded here (pilot: Menat).")
	for app_v in apps:
		var app: Dictionary = app_v
		var comp: Dictionary = _ld.component_by_id(String(app.get("component_id", "")))
		_comp_label("%s — dial %s at %.2f (range %s) · %s" % [
			String(comp.get("name", app.get("component_id", ""))),
			String(app.get("dial", "")), float(app.get("value", 0.0)),
			str(app.get("range", [])), String(app.get("status", ""))])
		_comp_label("  method: %s" % String(app.get("method", "")))
	_comp_label("COMPONENT LIBRARY (%d packs)" % _ld.components.size(), true)
	for c_v in _ld.components:
		var c: Dictionary = c_v
		var cats := PackedStringArray()
		for cat_v in (c.get("category", []) as Array):
			cats.append(String(cat_v))
		var bases := PackedStringArray()
		for b_v in (c.get("target_bases", []) as Array):
			bases.append(String(b_v))
		_comp_label("%s — %s · %s · bases %s · dial %s · %s" % [
			String(c.get("name", "")), String(c.get("maker", "")),
			"/".join(cats), "/".join(bases), str(c.get("dial_range", [])),
			String(c.get("status", ""))])
	var afile: Dictionary = _ld.attire_file_of(slug)
	_comp_label("PIECE LIBRARY + RESKINS (her attire file)", true)
	if afile.is_empty():
		_comp_label("No per-girl attire file built for her yet (league/data/attires/). Her GLB attire map on the Attire tab is the record until it lands.")
	else:
		var sum: Dictionary = afile.get("selectable_summary", {})
		_comp_label("Original attires: %d · original pieces: %d · reskin variants: %d · reskin attires: %d · team uniform: %d · pending pieces: %d" % [
			int(sum.get("original_attires", 0)), int(sum.get("original_pieces", 0)),
			int(sum.get("reskin_variants", 0)), int(sum.get("reskin_attires", 0)),
			int(sum.get("uniform", 0)), int(sum.get("pending_pieces", 0))])
		for ra_v in (afile.get("reskin_attires", []) as Array):
			_comp_label("  reskin: %s" % String((ra_v as Dictionary).get("label", "")))

func _on_open_creation() -> void:
	_ld.pending_focus_slug = String(_focused.get("slug", ""))
	get_tree().change_scene_to_file(CREATION_SCENE)
