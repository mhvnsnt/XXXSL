extends Control
## XXXSL Creation Suite - forked from 3D Fighter's character select screen
## (modules/fighter3d/scripts/ui/character_select.gd + character_select.tscn,
## MIT) under the boss's ready-made rule: the portrait grid, 3D preview stage,
## info panel and stat bars ARE their screen; the data source is swapped from
## GameState.roster to the unified LeagueData character packages, and the
## Create panel (Morph / Stats / Build Team / Roster tabs) hangs off the same
## layout. The focused girl is the edit target: her OWN GLB shape keys become
## sliders (source-first, MORPH_STANDARD.md), and every save is add-only -
## variants, custom teams and roster overrides land in LeagueData's
## custom_*.json; shipped girls are never rewritten.

const HUB_SCENE := "res://league/hub/hub.tscn"
const HEALTH_SCALE := 1200.0 # 3D Fighter's bar scale, kept
const PORTRAIT_INSET := 5 # px, as in the source screen

const REGION_ORDER := [
	"full_body", "neck", "shoulders", "chest_breasts", "arms_upper",
	"arms_lower", "torso_upper", "torso_mid", "torso_lower", "waist",
	"hips", "butt_glutes", "thighs", "calves",
	"brow", "eyes", "nose", "cheeks", "lips_mouth", "jaw_chin", "ears",
	"face_full", "anatomy", "other",
]
const REGION_LABELS := {
	"full_body": "Full body", "neck": "Neck", "shoulders": "Shoulders",
	"chest_breasts": "Chest / breasts", "arms_upper": "Arms - upper",
	"arms_lower": "Arms - lower", "torso_upper": "Torso - upper",
	"torso_mid": "Torso - mid", "torso_lower": "Torso - lower / belly",
	"waist": "Waist", "hips": "Hips", "butt_glutes": "Butt / glutes",
	"thighs": "Thighs", "calves": "Calves", "brow": "Brow", "eyes": "Eyes",
	"nose": "Nose", "cheeks": "Cheeks", "lips_mouth": "Lips / mouth",
	"jaw_chin": "Jaw / chin", "ears": "Ears", "face_full": "Face - full",
	"anatomy": "Anatomy", "other": "Other dials",
}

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
@onready var tabs: TabContainer = %CreateTabs
@onready var morph_box: VBoxContainer = %MorphBox
@onready var variant_name_edit: LineEdit = %VariantName
@onready var variant_team_picker: OptionButton = %VariantTeam
@onready var stat_grid: GridContainer = %StatGrid
@onready var team_name_edit: LineEdit = %TeamName
@onready var pool_list: ItemList = %PoolList
@onready var squad_list: ItemList = %SquadList
@onready var custom_teams_label: Label = %CustomTeamsLabel
@onready var roster_rows: VBoxContainer = %RosterRows

var _ld # LeagueData autoload
var _turntable: Node3D
var _packages: Array = [] # package Dictionaries, button order
var _focused: Dictionary = {}
var _model_instance: Node3D
var _dial_targets: Dictionary = {} # dial name -> Array of [MeshInstance3D, idx]
var _dial_values: Dictionary = {}
var _profile: Dictionary = {} # focused girl's morph bridge profile (role -> her keys)
var _role_values: Dictionary = {} # canonical role -> value currently applied
var _role_sliders: Dictionary = {} # role -> HSlider
var _preset_picker: OptionButton = null
var _preset_entries: Array = [] # parallel to _preset_picker items
var _preset_cover_label: Label = null
var _slider_by_dial: Dictionary = {}
var _stat_spins: Dictionary = {}
var _stat_base: Dictionary = {}
var _spin := true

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
	_wire_create_panel()
	_build_roster_rows()
	_refresh_team_pickers()
	_refresh_pool()
	_refresh_custom_teams_label()
	hint_label.text = "Arrows / stick to choose  ·  her own shape keys are the sliders  ·  Esc back to the hub"
	if _packages.size() > 0:
		var start := 0
		var want := "esau"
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
	_profile = _ld.morph_profile(String(pkg.get("slug", "")))
	var ident: Dictionary = pkg.get("identity", {})
	var stats: Dictionary = pkg.get("stats", {})
	var core: Dictionary = stats.get("core", {})
	name_label.text = String(pkg.get("display_name", "")).to_upper()
	archetype_label.text = "%s - %s" % [String(ident.get("archetype", "")), String(ident.get("team", ""))]
	description_label.text = String(ident.get("description", ""))
	power_bar.value = float(core.get("Power", 0)) / 100.0
	speed_bar.value = float(core.get("Speed", 0)) / 100.0
	var fight: Dictionary = stats.get("fight_layer", {})
	var derived: Dictionary = stats.get("derived", {})
	var health := float(fight.get("max_health", 0))
	if health <= 0.0:
		health = float((derived.get("fighting", {}) as Dictionary).get("health_pool", 0))
	health_bar.value = health / HEALTH_SCALE
	var moves: Array = (pkg.get("moveset", {}) as Dictionary).get("moves", [])
	var lines := PackedStringArray()
	for i in mini(moves.size(), 9):
		lines.append(String(moves[i]).replace("_", " ").capitalize())
	lines.append("Grapple graph: 11 positions / 28 transitions")
	signature_label.text = "\n".join(lines)
	_load_model(pkg)
	_build_morph_controls()
	_build_stat_controls()
	variant_name_edit.text = String(pkg.get("display_name", "")) + " Custom"
	var her_team := String(ident.get("team", ""))
	for i in variant_team_picker.item_count:
		if variant_team_picker.get_item_text(i) == her_team:
			variant_team_picker.select(i)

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
	print("creation: load_model ", pkg.get("display_name"))
	var glb_path := String((pkg.get("model", {}) as Dictionary).get("glb", ""))
	if glb_path == "":
		return
	# Built-body route: her shipped GLB carries no keys, but the wardrobe
	# completion program built her a body with the STD standard dial set -
	# edit THAT body (her profile names it). Shipped GLB is never touched.
	var prof: Dictionary = _ld.morph_profile(String(pkg.get("slug", "")))
	if int((pkg.get("morphs", {}) as Dictionary).get("targets_in_glb", 0)) == 0 and prof.has("built_body_glb"):
		glb_path = String(prof["built_body_glb"])
		print("creation: built body for ", pkg.get("display_name"), " -> ", glb_path)
	if glb_path == _loaded_glb and _model_instance != null:
		return # same girl already on stage - keep her (and her dial state)
	_loaded_glb = glb_path
	if _model_instance != null:
		var old := _model_instance
		_model_instance = null
		if old.get_parent() != null:
			old.get_parent().remove_child(old)
		old.free()
	_dial_targets.clear()
	_dial_values.clear()
	_role_values.clear()
	if ResourceLoader.exists(glb_path):
		var ps: PackedScene = load(glb_path)
		if ps != null:
			_model_instance = ps.instantiate() as Node3D
	if _model_instance == null:
		# Runtime GLB load (no import cache needed - the VM's cache is
		# incomplete; this path also works in exported builds).
		var doc := GLTFDocument.new()
		var state := GLTFState.new()
		if doc.append_from_file(ProjectSettings.globalize_path(glb_path), state) == OK:
			_model_instance = doc.generate_scene(state) as Node3D
	if _model_instance == null:
		return
	_turntable.add_child(_model_instance)
	_play_idle(_model_instance)
	_collect_dials(_model_instance)
	_apply_starting_role_values(pkg)
	print("creation: dial targets=", _dial_targets.size())
	_normalize_height()

# Starting dial values come from the Body Variance Program's assignment
# table (BODY_TYPES.md): registered per girl as starting_role_values in her
# morph mapping profile (or, failing that, her character package). They are
# role values, applied through her own keys like any pack - this editor
# stays the only application layer; there is no second assignment system.
func _apply_starting_role_values(pkg: Dictionary) -> void:
	var start: Dictionary = _profile.get("starting_role_values", {})
	if start.is_empty():
		start = pkg.get("starting_role_values", {})
	if start.is_empty():
		start = (pkg.get("morphs", {}) as Dictionary).get("starting_role_values", {})
	if start.is_empty():
		return
	for role in start.keys():
		var r := String(role)
		if _role_covered(r):
			apply_role(r, float(start[role]))
	print("creation: starting role values for ", pkg.get("display_name"), ": ", start)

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

func _collect_dials(root: Node) -> void:
	for mi in _mesh_instances(root):
		var mesh: Mesh = (mi as MeshInstance3D).mesh
		if mesh == null:
			continue
		for i in mesh.get_blend_shape_count():
			var nm: String = String(mesh.get_blend_shape_name(i))
			if not _dial_targets.has(nm):
				_dial_targets[nm] = []
			_dial_targets[nm].append([mi, i])

# ----------------------------------------------------------------- morphs

func _wire_create_panel() -> void:
	(%SaveVariantBtn as Button).pressed.connect(_on_save_variant)
	(%SaveStatsBtn as Button).pressed.connect(_on_save_variant)
	(%ResetBtn as Button).pressed.connect(_on_reset_dials)
	(%SaveTeamBtn as Button).pressed.connect(_on_save_team)
	(%AddBtn as Button).pressed.connect(_on_add_to_squad)
	(%RemoveBtn as Button).pressed.connect(_on_remove_from_squad)

func _build_morph_controls() -> void:
	for c in morph_box.get_children():
		c.queue_free()
	_slider_by_dial.clear()
	_role_sliders.clear()
	_preset_entries.clear()
	_preset_picker = null
	var slug := String(_focused.get("slug", ""))
	_profile = _ld.morph_profile(slug)
	var girl_map: Dictionary = _ld.morph_map.get(slug, {})
	if _dial_targets.is_empty():
		var l := Label.new()
		var morphs: Dictionary = _focused.get("morphs", {})
		l.text = "No shape keys in her exported GLB (source keys on file: %d).\nHer dials take the donor route - see CREATION_SUITE.md." % int(morphs.get("shape_keys_in_source", 0))
		l.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
		morph_box.add_child(l)
		return
	_build_preset_bar(slug)
	_build_role_controls()
	if girl_map.is_empty():
		return
	for region in REGION_ORDER:
		if not girl_map.has(region):
			continue
		var usable: Array = []
		for d in girl_map[region]:
			if _dial_targets.has(String((d as Dictionary).get("name", ""))):
				usable.append(d)
		if usable.is_empty():
			continue
		var head := Label.new()
		head.text = String(REGION_LABELS.get(region, region)).to_upper()
		head.add_theme_font_size_override("font_size", 16)
		head.add_theme_color_override("font_color", Color(1, 0.85, 0.3))
		morph_box.add_child(head)
		for d in usable:
			var dial_name := String((d as Dictionary).get("name", ""))
			var row := HBoxContainer.new()
			var nl := Label.new()
			nl.text = dial_name
			nl.custom_minimum_size = Vector2(200, 0)
			nl.add_theme_font_size_override("font_size", 12)
			row.add_child(nl)
			var slider := HSlider.new()
			slider.min_value = 0
			slider.max_value = 100
			slider.step = 1
			slider.value = float(_dial_values.get(dial_name, 0.0)) * 100.0
			slider.size_flags_horizontal = Control.SIZE_EXPAND_FILL
			slider.value_changed.connect(_on_dial_changed.bind(dial_name))
			row.add_child(slider)
			_slider_by_dial[dial_name] = slider
			morph_box.add_child(row)

# ------------------------------------------------------- presets & packs

func _role_covered(role: String) -> bool:
	var entries: Array = (_profile.get("roles", {}) as Dictionary).get(role, [])
	for e in entries:
		if _dial_targets.has(String((e as Dictionary).get("key", ""))):
			return true
	return false

func _build_preset_bar(slug: String) -> void:
	var head := Label.new()
	head.text = "PRESETS & PACKS"
	head.add_theme_font_size_override("font_size", 16)
	head.add_theme_color_override("font_color", Color(1, 0.85, 0.3))
	morph_box.add_child(head)
	var row := HBoxContainer.new()
	_preset_picker = OptionButton.new()
	_preset_picker.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	for pack in _ld.morph_packs:
		if not (pack is Dictionary):
			continue
		_preset_picker.add_item("Pack: %s (%s)" % [String(pack.get("name", "")), String(pack.get("kind", "")).replace("_", " ")])
		_preset_entries.append({"kind": "pack", "id": String(pack.get("id", ""))})
	for v in _ld.custom_variants:
		if not (v is Dictionary):
			continue
		var vd: Dictionary = v
		if String(vd.get("base_slug", "")) == slug:
			_preset_picker.add_item("My preset: %s" % String(vd.get("name", "")))
			_preset_entries.append({"kind": "variant", "data": vd})
		elif not (vd.get("role_values", {}) as Dictionary).is_empty():
			_preset_picker.add_item("My preset: %s (from %s, portable roles)" % [String(vd.get("name", "")), String(vd.get("base_name", ""))])
			_preset_entries.append({"kind": "variant", "data": vd})
	_preset_picker.item_selected.connect(_on_preset_selected)
	row.add_child(_preset_picker)
	var apply_btn := Button.new()
	apply_btn.text = "Apply"
	apply_btn.pressed.connect(_on_apply_preset)
	row.add_child(apply_btn)
	morph_box.add_child(row)
	_preset_cover_label = Label.new()
	_preset_cover_label.add_theme_font_size_override("font_size", 12)
	morph_box.add_child(_preset_cover_label)
	if _preset_entries.size() > 0:
		_on_preset_selected(0)

func _on_preset_selected(idx: int) -> void:
	if _preset_cover_label == null or idx < 0 or idx >= _preset_entries.size():
		return
	var entry: Dictionary = _preset_entries[idx]
	var roles: Dictionary = {}
	if String(entry.get("kind", "")) == "pack":
		roles = (_ld.morph_pack(String(entry.get("id", ""))).get("roles", {}) as Dictionary)
	else:
		roles = ((entry.get("data", {}) as Dictionary).get("role_values", {}) as Dictionary)
	if roles.is_empty():
		_preset_cover_label.text = "Her own saved dial set (raw keys - same girl only)."
		return
	var covered := 0
	for role in roles.keys():
		if _role_covered(String(role)):
			covered += 1
	_preset_cover_label.text = "Covers %d of %d roles on her." % [covered, roles.size()]

func _on_apply_preset() -> void:
	if _preset_picker == null or _preset_entries.is_empty():
		return
	var idx := _preset_picker.selected
	if idx < 0 or idx >= _preset_entries.size():
		return
	var entry: Dictionary = _preset_entries[idx]
	if String(entry.get("kind", "")) == "pack":
		apply_pack(String(entry.get("id", "")))
	else:
		apply_variant(entry.get("data", {}))

func apply_role(role: String, value: float) -> void:
	_role_values[role] = value
	var entries: Array = (_profile.get("roles", {}) as Dictionary).get(role, [])
	for e in entries:
		var key := String((e as Dictionary).get("key", ""))
		if _dial_targets.has(key):
			set_dial(key, clampf(value * float((e as Dictionary).get("scale", 1.0)), 0.0, 1.0))

func _set_role_slider(role: String, value: float) -> void:
	if _role_sliders.has(role):
		(_role_sliders[role] as HSlider).set_value_no_signal(value * 100.0)

func apply_pack(pack_id: String) -> Dictionary:
	var pack: Dictionary = _ld.morph_pack(pack_id)
	if pack.is_empty():
		return {}
	var applied := {}
	var skipped: Array = []
	var roles: Dictionary = pack.get("roles", {})
	for role in roles.keys():
		var r := String(role)
		if _role_covered(r):
			var v := float(roles[role])
			_set_role_slider(r, v)
			apply_role(r, v)
			applied[r] = v
		else:
			skipped.append(r)
	hint_label.text = "Pack '%s' applied: %d roles on her%s." % [String(pack.get("name", pack_id)), applied.size(), ("; not covered: " + ", ".join(PackedStringArray(skipped))) if skipped.size() > 0 else ""]
	print("creation: pack ", pack_id, " applied=", applied, " skipped=", skipped)
	return {"applied": applied, "skipped": skipped}

func apply_variant(variant: Dictionary) -> Dictionary:
	var applied := {}
	var role_values: Dictionary = variant.get("role_values", {})
	if not role_values.is_empty():
		for role in role_values.keys():
			var r := String(role)
			if _role_covered(r):
				var v := float(role_values[role])
				_set_role_slider(r, v)
				apply_role(r, v)
				applied[r] = v
		hint_label.text = "Preset '%s' applied through roles: %d on her." % [String(variant.get("name", "")), applied.size()]
		return {"applied_roles": applied}
	if String(variant.get("base_slug", "")) == String(_focused.get("slug", "")):
		var morphs: Dictionary = variant.get("morph_values", {})
		for k in morphs.keys():
			if _dial_targets.has(String(k)):
				set_dial(String(k), float(morphs[k]))
				applied[String(k)] = float(morphs[k])
		hint_label.text = "Preset '%s' applied: %d of her own dials." % [String(variant.get("name", "")), applied.size()]
	return {"applied_keys": applied}

func _on_role_changed(value: float, role: String) -> void:
	apply_role(role, value / 100.0)

func _build_role_controls() -> void:
	var roles_map: Dictionary = _profile.get("roles", {})
	if roles_map.is_empty():
		return
	var head := Label.new()
	head.text = "ROLE DIALS - HER OWN KEYS, BY ROLE"
	head.add_theme_font_size_override("font_size", 16)
	head.add_theme_color_override("font_color", Color(1, 0.85, 0.3))
	morph_box.add_child(head)
	var order := {"body": 0, "face": 1, "expression": 2, "anatomy": 3}
	var role_names: Array = roles_map.keys()
	role_names.sort_custom(func(a: String, b: String) -> bool:
		var ga := String((_ld.morph_roles.get(a, {}) as Dictionary).get("group", "zzz"))
		var gb := String((_ld.morph_roles.get(b, {}) as Dictionary).get("group", "zzz"))
		if order.get(ga, 9) != order.get(gb, 9):
			return order.get(ga, 9) < order.get(gb, 9)
		return a < b)
	for role in role_names:
		var r := String(role)
		var entries: Array = roles_map[r]
		var usable := 0
		for e in entries:
			if _dial_targets.has(String((e as Dictionary).get("key", ""))):
				usable += 1
		if usable == 0:
			continue
		var meta: Dictionary = _ld.morph_roles.get(r, {})
		var row := HBoxContainer.new()
		var nl := Label.new()
		nl.text = "%s (%d)" % [String(meta.get("label", r)), usable]
		nl.custom_minimum_size = Vector2(200, 0)
		nl.add_theme_font_size_override("font_size", 12)
		row.add_child(nl)
		var slider := HSlider.new()
		slider.min_value = 0
		slider.max_value = 100
		slider.step = 1
		slider.value = float(_role_values.get(r, 0.0)) * 100.0
		slider.size_flags_horizontal = Control.SIZE_EXPAND_FILL
		slider.value_changed.connect(_on_role_changed.bind(r))
		row.add_child(slider)
		_role_sliders[r] = slider
		morph_box.add_child(row)

func _on_dial_changed(value: float, dial_name: String) -> void:
	set_dial(dial_name, value / 100.0, false)

func set_dial(dial_name: String, value: float, update_slider := true) -> void:
	_dial_values[dial_name] = value
	for t in _dial_targets.get(dial_name, []):
		(t[0] as MeshInstance3D).set_blend_shape_value(int(t[1]), value)
	if update_slider and _slider_by_dial.has(dial_name):
		(_slider_by_dial[dial_name] as HSlider).set_value_no_signal(value * 100.0)

func _on_reset_dials() -> void:
	for dial_name in _dial_values.keys():
		set_dial(String(dial_name), 0.0)
	_dial_values.clear()
	_role_values.clear()
	for role in _role_sliders.keys():
		(_role_sliders[role] as HSlider).set_value_no_signal(0.0)
	hint_label.text = "Dials reset to her shipped shape."

# ------------------------------------------------------------------ stats

func _build_stat_controls() -> void:
	for c in stat_grid.get_children():
		c.queue_free()
	_stat_spins.clear()
	_stat_base = (_focused.get("stats", {}) as Dictionary).get("core", {})
	for stat_name in _stat_base.keys():
		var l := Label.new()
		l.text = String(stat_name)
		stat_grid.add_child(l)
		var spin := SpinBox.new()
		spin.min_value = 0
		spin.max_value = 100
		spin.step = 1
		spin.value = float(_stat_base[stat_name])
		stat_grid.add_child(spin)
		_stat_spins[stat_name] = spin
		var base := Label.new()
		base.text = "(shipped: %d)" % int(_stat_base[stat_name])
		stat_grid.add_child(base)
	if _stat_base.is_empty():
		var l := Label.new()
		l.text = "No stat line on file for her yet."
		stat_grid.add_child(l)

func _stat_overrides() -> Dictionary:
	var out := {}
	for stat_name in _stat_spins.keys():
		var v := int((_stat_spins[stat_name] as SpinBox).value)
		if v != int(_stat_base.get(stat_name, v)):
			out[stat_name] = v
	return out

# ------------------------------------------------------------- variant save

func _on_save_variant() -> void:
	save_variant_now(variant_name_edit.text)

func save_variant_now(variant_name: String) -> bool:
	if variant_name.strip_edges() == "":
		variant_name = String(_focused.get("display_name", "")) + " Custom"
	var team := ""
	if variant_team_picker.item_count > 0 and variant_team_picker.selected >= 0:
		team = variant_team_picker.get_item_text(variant_team_picker.selected)
	var morphs := {}
	for k in _dial_values.keys():
		if float(_dial_values[k]) > 0.001:
			morphs[k] = _dial_values[k]
	var role_vals := {}
	for r in _role_values.keys():
		if float(_role_values[r]) > 0.001:
			role_vals[r] = _role_values[r]
	var variant := {
		"id": variant_name.to_lower().replace(" ", "_").replace("-", "_"),
		"name": variant_name,
		"base_slug": String(_focused.get("slug", "")),
		"base_name": String(_focused.get("display_name", "")),
		"team": team,
		"morph_values": morphs,
		"role_values": role_vals,
		"stat_overrides": _stat_overrides(),
		"created_with": "XXXSL Creation Suite v1 (3D Fighter select fork)",
	}
	var ok: bool = _ld.save_custom_variant(variant)
	hint_label.text = ("Saved variant '%s' into the shared data layer." % variant_name) if ok else "Variant save FAILED - see console."
	return ok

# ------------------------------------------------- team builder (Route
# Battle pick pattern: pool on one side, your squad on the other)

func _refresh_pool() -> void:
	pool_list.clear()
	for row in _ld.roster:
		pool_list.add_item(String((row as Dictionary).get("girl", "")))

func _list_names(list: ItemList) -> Array:
	var out: Array = []
	for i in list.item_count:
		out.append(list.get_item_text(i))
	return out

func _on_add_to_squad() -> void:
	for i in pool_list.get_selected_items():
		var nm := pool_list.get_item_text(i)
		if not _list_names(squad_list).has(nm):
			squad_list.add_item(nm)

func _on_remove_from_squad() -> void:
	var sel := squad_list.get_selected_items()
	sel.reverse()
	for i in sel:
		squad_list.remove_item(i)

func set_team_builder(team_name: String, members: Array) -> void:
	team_name_edit.text = team_name
	squad_list.clear()
	for m in members:
		squad_list.add_item(String(m))

func _on_save_team() -> void:
	save_team_now(team_name_edit.text)

func save_team_now(team_name: String) -> bool:
	var members := _list_names(squad_list)
	if team_name.strip_edges() == "" or members.is_empty():
		hint_label.text = "A custom team needs a name and at least one girl."
		return false
	var ok: bool = _ld.save_custom_team(team_name, members)
	hint_label.text = ("Saved custom team '%s' (%d girls) - it shows up in the roster menu." % [team_name, members.size()]) if ok else "Team save FAILED - see console."
	_refresh_custom_teams_label()
	_refresh_team_pickers()
	return ok

func _refresh_custom_teams_label() -> void:
	if _ld.custom_teams.is_empty():
		custom_teams_label.text = "No custom teams yet."
		return
	var parts: Array = []
	for t in _ld.custom_teams.keys():
		parts.append("%s (%d)" % [String(t), (_ld.custom_teams[t] as Array).size()])
	custom_teams_label.text = "Custom teams: " + ", ".join(parts)

func _refresh_team_pickers() -> void:
	variant_team_picker.clear()
	for n in _ld.team_names():
		variant_team_picker.add_item(String(n))

# --------------------------------------- roster editor (junior-hockey-sim
# pattern: one table, a row per girl, team edited in place in her row)

func _build_roster_rows() -> void:
	for row in _ld.roster:
		var girl := String((row as Dictionary).get("girl", ""))
		var h := HBoxContainer.new()
		h.add_theme_constant_override("separation", 6)
		var nl := Label.new()
		nl.text = girl
		nl.custom_minimum_size = Vector2(190, 0)
		nl.add_theme_font_size_override("font_size", 13)
		h.add_child(nl)
		var pl := Label.new()
		pl.text = String((row as Dictionary).get("football_position", ""))
		pl.custom_minimum_size = Vector2(110, 0)
		pl.add_theme_font_size_override("font_size", 12)
		h.add_child(pl)
		var picker := OptionButton.new()
		picker.custom_minimum_size = Vector2(170, 0)
		var current: String = String(_ld.effective_team(girl))
		for n in _ld.team_names():
			picker.add_item(String(n))
		for i in picker.item_count:
			if picker.get_item_text(i) == current:
				picker.select(i)
		picker.item_selected.connect(_on_roster_row_team.bind(girl, picker))
		h.add_child(picker)
		roster_rows.add_child(h)

func _on_roster_row_team(idx: int, girl: String, picker: OptionButton) -> void:
	var team := picker.get_item_text(idx)
	var ok: bool = _ld.save_roster_override(girl, team)
	hint_label.text = ("Moved %s to %s (override saved; shipped roster untouched)." % [girl, team]) if ok else "Move FAILED - see console."
