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
const MenuPreviewDriver := preload("res://league/menu_preview.gd")
const MenuCameraDriver := preload("res://league/menu_camera.gd")
const PhotoModeDriver := preload("res://league/photo/photo_mode.gd")
const THUMB_DIR := "res://models/thumbs/"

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
@onready var preview_box: SubViewportContainer = $Margin/VBox/Main/CenterCol/Preview
@onready var roster_panel: PanelContainer = $Margin/VBox/Main/RightCol/RosterPanel
@onready var locker_panel: PanelContainer = $Margin/VBox/Main/RightCol/LockerPanel
@onready var pose_picker: OptionButton = %PosePicker
@onready var spin_toggle: CheckBox = %SpinToggle
@onready var search_edit: LineEdit = %SearchEdit

var _ld # LeagueData autoload
var _turntable: Node3D
var _packages: Array = [] # package Dictionaries, button order
var _focused: Dictionary = {}
var _model_instance: Node3D
var _spin := true
var _camera_rig: MenuCameraRig
var _photo_mode: PhotoMode # pull-and-wire #13: player photo mode on this rig
var _preview_driver: MenuPreview
var _pose_id := MenuPreview.DEFAULT_POSE
var _drag_mode := 0 # 0 none, 1 orbit, 2 pan
var _card_tags: Dictionary = {} # node name -> ON tag Label on her piece card
var _search_text := ""

var _attire: Dictionary = {} # her attire_map entry {sets, pieces, missing}
var _piece_by_node: Dictionary = {} # node name -> piece Dictionary (map)
var _piece_nodes: Dictionary = {} # node name -> MeshInstance3D (live model)
var _external_nodes: Dictionary = {} # node name -> BoneAttachment3D (league gear-library pieces)
var _gear_library: Dictionary = {} # league/data/gear_library.json, loaded lazily
var _season_run: LeagueSeasonRun = null # loaded lazily (champion belt, #11)
var _champion_belt: ChampionBelt = null # belt node on the focused girl, champion only
var _piece_state: Dictionary = {} # node name -> bool (wearable pieces only)
var _checks: Dictionary = {} # node name -> BaseButton (her piece card)
var _unresolved: Array = [] # wearable map pieces not found in the live model
var _stat_spins: Dictionary = {}
var _stat_base: Dictionary = {} # shipped core line

# ------------------------------------------------------------ v2 pass
# MENU/HUD IMPROVEMENT PASS v2 (UI_STUDY.md v2): stat presentation
# (c), team colorway preview (d), roster filter/sort/compare (e),
# accessibility (g) and UI sound (h). All additions are built in code
# below (_build_v2_additions) so the proven v1 shell scene is untouched.
var _section := -1 # current rail section, for bumper tab switching
var _overall_label: Label
var _sport_label: Label
var _radar: RadarChart
var _stat_bars_box: VBoxContainer
var _colorway_btn: CheckBox
var _colorway_on := false
var _colorway_saved: Dictionary = {} # MeshInstance3D -> Array (per-surface original override materials)
var _team_filter: OptionButton
var _body_filter: OptionButton
var _sort_picker: OptionButton
var _roster_view: Array = [] # packages in display order (filter/sort)
var _roster_buttons: Dictionary = {} # slug -> portrait Button
var _compare_overlay: PanelContainer
var _compare_pick_a: OptionButton
var _compare_pick_b: OptionButton
var _compare_stage_a: ModelStage
var _compare_stage_b: ModelStage
var _compare_side_a: VBoxContainer
var _compare_side_b: VBoxContainer

func _ready() -> void:
	_ld = get_node("/root/LeagueData")
	Audio.music(&"menu")
	_build_preview_stage()
	roster_box.columns = 2
	var slugs: Array = _ld.package_slugs()
	for slug in slugs:
		_packages.append(_ld.package_of(String(slug)))
	for bar in [power_bar, speed_bar, health_bar]:
		bar.max_value = 1.0
	_wire_locker_panel()
	_wire_menu_shell()
	_build_v2_additions()
	_rebuild_roster()
	hint_label.text = "Arrows / stick to choose  ·  bumpers (LB/RB) switch sections  ·  pieces are her own files - missing slots show as unavailable  ·  Esc back to the hub"
	if _packages.size() > 0:
		var start := 0
		var want := "laura_matsuda"
		if String(_ld.pending_focus_slug) != "":
			want = String(_ld.pending_focus_slug)
			_ld.pending_focus_slug = ""
		for i in _roster_view.size():
			if String(_roster_view[i].get("slug", "")) == want:
				start = i
				break
		(roster_box.get_child(start) as Button).grab_focus()
		_show_details(_roster_view[start])
	UiPrefs.apply_text_scale(self)

func _process(delta: float) -> void:
	if _preview_driver != null:
		_preview_driver.update(delta)
	if _spin and _drag_mode == 0 and _turntable != null and _model_instance != null:
		_turntable.rotate_y(delta * 0.25)
	if _compare_overlay != null and _compare_overlay.visible:
		if _compare_stage_a != null:
			_compare_stage_a.update(delta)
		if _compare_stage_b != null:
			_compare_stage_b.update(delta)

func _unhandled_input(event: InputEvent) -> void:
	# Photo mode owns input while it is active (and for the exit
	# keypress itself, via just_exited) — Esc must not also leave
	# for the hub, and bumpers must not switch hidden sections.
	if _photo_mode != null and (_photo_mode.is_active() or _photo_mode.just_exited()):
		return
	# Bumper tab switching (v2 accessibility): LB/RB or PageUp/PageDown
	# walk the rail sections; focus lands on the section's first
	# control so the visible focus frame shows where you are.
	if event is InputEventJoypadButton and (event as InputEventJoypadButton).pressed:
		var jb := event as InputEventJoypadButton
		if jb.button_index == JOY_BUTTON_LEFT_SHOULDER:
			_cycle_section(-1)
			get_viewport().set_input_as_handled()
			return
		if jb.button_index == JOY_BUTTON_RIGHT_SHOULDER:
			_cycle_section(1)
			get_viewport().set_input_as_handled()
			return
	if event is InputEventKey and (event as InputEventKey).pressed \
			and not (event as InputEventKey).echo:
		var k := event as InputEventKey
		if k.keycode == KEY_PAGEUP:
			_cycle_section(-1)
			get_viewport().set_input_as_handled()
			return
		if k.keycode == KEY_PAGEDOWN:
			_cycle_section(1)
			get_viewport().set_input_as_handled()
			return
	if event.is_action_pressed("ui_cancel"):
		if _compare_overlay != null and _compare_overlay.visible:
			_close_compare()
			get_viewport().set_input_as_handled()
			return
		get_tree().change_scene_to_file(HUB_SCENE)

func _cycle_section(dir: int) -> void:
	var next := _section + dir
	if next > 5:
		next = -1
	if next < -1:
		next = 5
	show_section(next)
	UiAudio.play("click", self)
	_focus_section_first()

## Move keyboard/controller focus into the freshly shown section, so
## navigation never strands the player on a hidden panel.
func _focus_section_first() -> void:
	var target: Control = null
	if _section < 0:
		var slug := String(_focused.get("slug", ""))
		if _roster_buttons.has(slug):
			target = _roster_buttons[slug]
	else:
		target = _first_focusable(tabs.get_child(_section))
	if target != null:
		target.grab_focus()

func _first_focusable(root: Node) -> Control:
	if root is BaseButton and (root as BaseButton).focus_mode != Control.FOCUS_NONE \
			and not (root as BaseButton).disabled:
		return root as Control
	if root is SpinBox or root is LineEdit or root is ItemList:
		return root as Control
	for c in root.get_children():
		var found := _first_focusable(c)
		if found != null:
			return found
	return null

## Preview camera input (boss's addition, 2026-12-05): drag on the
## preview = orbit, right-drag / shift-drag = pan, wheel = zoom,
## pinch = zoom — the CAS / CAW viewer pattern. Drags are confined to
## the preview rectangle so panel controls never move the camera.
func _input(event: InputEvent) -> void:
	if _photo_mode != null and _photo_mode.is_active():
		return # photo mode drives the rig itself while it is open
	if _camera_rig == null or preview_box == null:
		return
	if event is InputEventMouseButton:
		var mb := event as InputEventMouseButton
		if not preview_box.get_global_rect().has_point(mb.position):
			if not mb.pressed:
				_drag_mode = 0
			return
		match mb.button_index:
			MOUSE_BUTTON_WHEEL_UP:
				if mb.pressed:
					_camera_rig.zoom(0.9)
			MOUSE_BUTTON_WHEEL_DOWN:
				if mb.pressed:
					_camera_rig.zoom(1.1)
			MOUSE_BUTTON_LEFT, MOUSE_BUTTON_RIGHT, MOUSE_BUTTON_MIDDLE:
				if mb.pressed:
					_drag_mode = 2 if mb.button_index != MOUSE_BUTTON_LEFT or mb.shift_pressed else 1
				else:
					_drag_mode = 0
	elif event is InputEventMouseMotion and _drag_mode != 0:
		var rel := (event as InputEventMouseMotion).relative
		if _drag_mode == 1:
			_camera_rig.orbit(-rel.x * 0.01, rel.y * 0.01)
		else:
			_camera_rig.pan(rel.x, rel.y)
	elif event is InputEventScreenDrag:
		var rel := (event as InputEventScreenDrag).relative
		_camera_rig.orbit(-rel.x * 0.01, rel.y * 0.01)
	elif event is InputEventMagnifyGesture:
		_camera_rig.zoom(1.0 / maxf((event as InputEventMagnifyGesture).factor, 0.01))

func set_turntable(on: bool) -> void:
	_spin = on
	if _turntable != null:
		_turntable.rotation = Vector3.ZERO
	if spin_toggle != null and spin_toggle.button_pressed != on:
		spin_toggle.set_pressed_no_signal(on)

## Rail sections (UI_STUDY.md): -1 = Roster panel, 0..5 = the old
## LockerTabs indices. show_tab keeps its proven meaning for the
## capture harnesses and now also brings the Locker panel forward.
func show_section(i: int) -> void:
	_section = i
	roster_panel.visible = i < 0
	locker_panel.visible = i >= 0
	if i >= 0:
		tabs.current_tab = i
	var rail: Array = [%RailRoster, %RailAttire, %RailAcc, %RailGear, %RailOutfits, %RailStats, %RailPackage]
	for j in rail.size():
		(rail[j] as Button).set_pressed_no_signal(j - 1 == i)

func show_tab(i: int) -> void:
	show_section(i)

# ------------------------------------------------------- pose library

func set_pose(pose_id: String) -> void:
	if not MenuPreview.POSES.has(pose_id):
		return
	_pose_id = pose_id
	if _preview_driver != null:
		_preview_driver.set_pose(pose_id)
	var ids := MenuPreview.pose_ids()
	for i in ids.size():
		if String(ids[i]) == pose_id:
			pose_picker.select(i)
			break

func current_pose() -> String:
	return _preview_driver.current_pose() if _preview_driver != null else _pose_id

func menu_preview() -> MenuPreview:
	return _preview_driver

func orbit_view(deg: float) -> void:
	if _camera_rig != null:
		_camera_rig.set_yaw_degrees(deg)

func reset_view() -> void:
	if _camera_rig != null:
		_camera_rig.reset_view()
	if _turntable != null:
		_turntable.rotation = Vector3.ZERO

func _wire_menu_shell() -> void:
	tabs.set("tabs_visible", false)
	for pose_id in MenuPreview.pose_ids():
		pose_picker.add_item(MenuPreview.pose_label(String(pose_id)))
	pose_picker.select(0)
	pose_picker.item_selected.connect(func(i: int) -> void:
		set_pose(String(MenuPreview.pose_ids()[i])))
	spin_toggle.toggled.connect(func(on: bool) -> void: set_turntable(on))
	(%ResetViewBtn as Button).pressed.connect(reset_view)
	search_edit.text_changed.connect(_on_search_changed)
	var rail: Array = [%RailRoster, %RailAttire, %RailAcc, %RailGear, %RailOutfits, %RailStats, %RailPackage]
	var rail_tips: Array = [
		"Roster: pick a girl (LB/RB switch sections)",
		"Attire: her clothing sets and pieces, from her own files",
		"Accessories: her accessory pieces - independent of attire and gear",
		"Sports gear: helmet, pads, gloves - independent of attire",
		"Outfits: named full looks (all three systems in one save)",
		"Stats: her Overall, radar chart and the free re-tune",
		"Package: her full character package - moveset, morphs, BJJ rank",
	]
	var focus_box := StyleBoxFlat.new()
	focus_box.bg_color = Color(0.14, 0.12, 0.05, 0.95)
	focus_box.set_corner_radius_all(6)
	focus_box.set_border_width_all(3)
	focus_box.border_color = Color(1, 0.85, 0.3)
	for j in rail.size():
		(rail[j] as Button).pressed.connect(show_section.bind(j - 1))
		(rail[j] as Button).pressed.connect(func() -> void: UiAudio.play("click", self))
		(rail[j] as Button).tooltip_text = String(rail_tips[j])
		(rail[j] as Button).add_theme_stylebox_override("focus", focus_box)
	pose_picker.tooltip_text = "Preview pose - shelf clips through the retarget bridge"
	spin_toggle.tooltip_text = "Slow turntable spin on the preview stage"
	(%ResetViewBtn as Button).tooltip_text = "Reset the preview camera"
	search_edit.tooltip_text = "Filter the roster and her piece cards by name"
	# Face-off entry (v2 item b): the versus screen, from the rail.
	var faceoff := Button.new()
	faceoff.text = "FACE-OFF"
	faceoff.tooltip_text = "Versus screen: pick any two girls, compare their cards, then fight"
	faceoff.add_theme_stylebox_override("focus", focus_box)
	faceoff.pressed.connect(_on_faceoff_pressed)
	(rail[0] as Button).get_parent().add_child(faceoff)
	# Photo mode entry (pull-and-wire #13): a PHOTO button on the
	# preview view bar, beside Reset View. It adopts this screen's
	# own MenuCameraRig — see league/photo/photo_mode.gd.
	var photo_btn := Button.new()
	photo_btn.text = "PHOTO"
	photo_btn.tooltip_text = "Photo mode: free camera on this preview, Enter saves a picture to the photos folder"
	photo_btn.add_theme_stylebox_override("focus", focus_box)
	photo_btn.pressed.connect(_on_photo_pressed)
	(%ResetViewBtn as Button).get_parent().add_child(photo_btn)
	show_section(-1)

func _on_photo_pressed() -> void:
	if _photo_mode == null:
		_photo_mode = PhotoModeDriver.new()
		add_child(_photo_mode)
	if _photo_mode.is_active():
		_photo_mode.deactivate()
	else:
		_photo_mode.activate_in_preview(self, preview_box, _camera_rig)

func _on_faceoff_pressed() -> void:
	_ld.pending_focus_slug = String(_focused.get("slug", ""))
	UiAudio.play("confirm", self)
	get_tree().change_scene_to_file("res://league/versus/versus.tscn")

func _on_search_changed(text: String) -> void:
	_search_text = text.strip_edges().to_lower()
	_apply_search()

## Fortnite-Locker search (UI_STUDY.md rule 4): one field filters the
## roster grid and every piece card live. Nothing is removed — cards
## that do not match are hidden until the search clears.
func _apply_search() -> void:
	for i in roster_box.get_child_count():
		var pkg: Dictionary = _roster_view[i]
		var hay: String = (String(pkg.get("display_name", "")) + " " + String(pkg.get("slug", ""))).to_lower()
		(roster_box.get_child(i) as Control).visible = _search_text == "" or hay.contains(_search_text)
	for node_name in _checks.keys():
		var p: Dictionary = _piece_by_node.get(node_name, {})
		var hay: String = (String(p.get("label", node_name)) + " " + String(node_name)).to_lower()
		(_checks[node_name] as Control).visible = _search_text == "" or hay.contains(_search_text)
	for b in sets_box.get_children():
		var btn := b as Button
		btn.visible = _search_text == "" or btn.text.to_lower().contains(_search_text)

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

	# Orbit rig (menu_camera.gd) at the old fixed camera's framing:
	# orbit / pan / zoom + turntable, per UI_STUDY.md rule 6.
	_camera_rig = MenuCameraDriver.new()
	viewport.add_child(_camera_rig)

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
	if portrait.texture == null:
		# A missing face is stated, never left as a bare tint (v2 a).
		var noface := Label.new()
		noface.text = "NO PORTRAIT\nON FILE"
		noface.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
		noface.add_theme_font_size_override("font_size", 15)
		noface.add_theme_color_override("font_color", Color(1, 1, 1, 0.75))
		noface.mouse_filter = Control.MOUSE_FILTER_IGNORE
		noface.set_anchors_and_offsets_preset(Control.PRESET_CENTER, Control.PRESET_MODE_MINSIZE, PORTRAIT_INSET)
		button.add_child(noface)
	# Overall badge (v2 c): her headline number rides the tile, the
	# 2K card way. Shipped core line; -1 (no line) shows no badge.
	var ovr := StatPresentation.headline(pkg,
		(pkg.get("stats", {}) as Dictionary).get("core", {}))
	if ovr >= 0:
		var badge := Label.new()
		badge.text = "OVR %d" % ovr
		badge.add_theme_font_size_override("font_size", 15)
		badge.add_theme_color_override("font_color", Color(1, 0.85, 0.3))
		badge.add_theme_constant_override("outline_size", 6)
		badge.add_theme_color_override("font_outline_color", Color(0, 0, 0, 0.9))
		badge.mouse_filter = Control.MOUSE_FILTER_IGNORE
		badge.set_anchors_and_offsets_preset(Control.PRESET_TOP_LEFT, Control.PRESET_MODE_MINSIZE, PORTRAIT_INSET)
		button.add_child(badge)
	button.tooltip_text = "%s - %s. Focus or tap to open her in the Locker." % [
		String(pkg.get("display_name", "")), String((pkg.get("identity", {}) as Dictionary).get("team", ""))]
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
	if not _roster_buttons.has(slug):
		_reset_roster_filters()
		_rebuild_roster()
	if _roster_buttons.has(slug):
		(_roster_buttons[slug] as Button).grab_focus()
		for pkg in _packages:
			if String((pkg as Dictionary).get("slug", "")) == slug:
				_show_details(pkg)
				return

func _show_details(pkg: Dictionary) -> void:
	# A new girl means a new model: any colorway tint belongs to the
	# old one and is restored before she loads (v2 d).
	if _colorway_on:
		_colorway_restore()
		_colorway_on = false
		if _colorway_btn != null:
			_colorway_btn.set_pressed_no_signal(false)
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
	_attach_champion_belt(pkg)
	_init_piece_state()
	_apply_all_pieces()
	_build_attire_tab()
	_build_piece_tab(acc_pieces_box, "accessory")
	_build_piece_tab(gear_pieces_box, "gear")
	_refresh_outfit_list()
	_build_stat_controls()
	_build_package_tab()
	outfit_name_edit.text = String(pkg.get("display_name", "")) + " Look"

## The championship belt in the Locker character view (pull-and-wire
## #11): the season champion — LeagueChampion reading the saved
## LeagueSeasonRun's title ladder, never a hardcoded name — wears
## the ChampionBelt on her model as a scene-level/bone attachment
## (ChampionBelt.present_on, the gear pipeline's own pattern). Every
## other girl gets nothing.
func _attach_champion_belt(pkg: Dictionary) -> void:
	_champion_belt = null
	if _model_instance == null:
		return
	if _season_run == null:
		_season_run = LeagueSeasonRun.new()
		_season_run.load_run()
	_champion_belt = ChampionBelt.present_on(_model_instance,
			String(pkg.get("display_name", "")), String(pkg.get("slug", "")), _season_run)
	if _champion_belt != null:
		name_label.text += " — LEAGUE CHAMPION"


## Test hook: is the championship belt on the focused girl?
func champion_belt_visible() -> bool:
	return _champion_belt != null and _champion_belt.visible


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
	if _preview_driver != null:
		var drv := _preview_driver
		_preview_driver = null
		if drv.get_parent() != null:
			drv.get_parent().remove_child(drv)
		drv.free()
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
	_defect_hide(String(pkg.get("slug", "")))
	if not _setup_menu_preview(pkg):
		_play_idle(_model_instance)
	_resolve_pieces()
	_normalize_height()

## The T-pose fix (ORDER 1): pose her with the fight stack —
## RetargetBridge + NaturalMotion breathing via MenuPreview — instead
## of an animation embedded in her own GLB (her GLBs carry no clips,
## so the old _play_idle left her in raw bind pose). Falls back to
## _play_idle only when the bridge cannot be built for her rig.
func _setup_menu_preview(pkg: Dictionary) -> bool:
	var driver := MenuPreviewDriver.new()
	_turntable.add_child(driver)
	var pid := MenuPreviewDriver.profile_id_for_slug(String(pkg.get("slug", "")))
	if driver.setup(_model_instance, pid):
		_preview_driver = driver
		driver.set_pose(_pose_id)
		return true
	driver.free()
	return false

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
	_external_nodes.clear()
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
		elif String(p.get("external", "")) != "" and _attach_external_piece(p):
			pass # registered in _external_nodes by the attach
		elif String(p.get("system", "")) in WEARABLE:
			_unresolved.append(node_name)
	if not _unresolved.is_empty():
		print("locker: UNRESOLVED pieces for ", _focused.get("slug"), ": ", _unresolved)
	print("locker: pieces resolved=", _piece_nodes.size(), " unresolved=", _unresolved.size())

# ------------------------------------------------- external gear pieces
## Pieces whose mesh is NOT in the girl's own GLB: league gear-library
## pieces (league/data/gear_library.json - helmet, pads, gloves, cleats
## built on the CC0 bases in assets/gear/, see GEAR_BUILD.md). The piece
## scene is instantiated and hung on her skeleton with a BoneAttachment3D,
## then registered in _external_nodes under the piece's attire_map node
## name, so toggles, saved full outfits and the persisted current look
## drive it exactly like an in-GLB piece. Her source bone names are never
## renamed: the library fit names the bone it wants and matching is done
## on the same punctuation-free key as node matching.

func _gear_lib() -> Dictionary:
	if _gear_library.is_empty():
		var path := "res://league/data/gear_library.json"
		if FileAccess.file_exists(path):
			var parsed = JSON.parse_string(FileAccess.get_file_as_string(path))
			if parsed is Dictionary:
				_gear_library = parsed
	return _gear_library

func _find_skeletons(root: Node, out: Array) -> void:
	if root is Skeleton3D:
		out.append(root)
	for c in root.get_children():
		_find_skeletons(c, out)

## The skeleton her gear hangs on. Some girls carry more than one
## skeleton (Esau: body + a separate 36-joint hair skeleton that sits
## FIRST in her tree; Cammy: two sub-skeletons) and the first one is
## not the body - gear fits name body bones, so hanging them on the
## first skeleton attached 0/8 for those girls. Same method as the
## Creation Suite's transform layer (creation.gd _setup_transform_
## layer): score every skeleton by how many of the bones we actually
## need resolve on it - her retarget profile's bone names plus the
## gear fits' candidate bones - and keep the best; ties, and the
## no-profile-data case, fall back to the largest skeleton. Never
## just the first.
func _find_skeleton(root: Node) -> Skeleton3D:
	var skeletons: Array = []
	_find_skeletons(root, skeletons)
	if skeletons.is_empty():
		return null
	if skeletons.size() == 1:
		return skeletons[0] as Skeleton3D
	var wanted := _skeleton_wanted_keys()
	var best: Skeleton3D = null
	var best_score := -1
	for skel in skeletons:
		var s := skel as Skeleton3D
		var have: Dictionary = {}
		for i in s.get_bone_count():
			have[_norm_key(s.get_bone_name(i))] = true
		var score := 0
		for k in wanted.keys():
			if have.has(k):
				score += 1
		if score > best_score or (score == best_score and best != null \
				and s.get_bone_count() > best.get_bone_count()):
			best = s
			best_score = score
	return best

## Punctuation-free keys of the bones the picked skeleton must carry:
## her retarget profile's bone names (her own bones, never renamed)
## plus, per gear piece, the effective fit's candidate bones (library
## bone + aliases with her per-girl overrides applied - exactly what
## _attach_external_piece will look up on the returned skeleton).
func _skeleton_wanted_keys() -> Dictionary:
	var wanted: Dictionary = {}
	var slug := String(_focused.get("slug", ""))
	if slug != "":
		var prof_path := "res://modules/fighter3d/data/retarget/profiles/%s.json" % slug
		if FileAccess.file_exists(prof_path):
			var parsed: Variant = JSON.parse_string(FileAccess.get_file_as_string(prof_path))
			if parsed is Dictionary:
				for bone_name in (parsed as Dictionary).get("bones", {}).keys():
					wanted[_norm_key(String(bone_name))] = true
	var lib := _gear_lib()
	var pieces: Dictionary = lib.get("pieces", {})
	var slug_fits: Dictionary = (lib.get("fits", {}) as Dictionary).get(slug, {})
	for gear_id in pieces.keys():
		var fit: Dictionary = (pieces[gear_id] as Dictionary).duplicate()
		if slug_fits.has(gear_id):
			var over: Dictionary = slug_fits[gear_id]
			for k in over.keys():
				fit[k] = over[k]
		var cands: Array = [String(fit.get("bone", ""))]
		cands.append_array(fit.get("bone_aliases", []))
		for cand in cands:
			var key := _norm_key(String(cand))
			if key != "":
				wanted[key] = true
	return wanted

func _attach_external_piece(p: Dictionary) -> bool:
	var node_name := String(p.get("node", ""))
	var gear_id := String(p.get("external", ""))
	var lib := _gear_lib()
	var entry: Dictionary = (lib.get("pieces", {}) as Dictionary).get(gear_id, {})
	if entry.is_empty() or _model_instance == null:
		return false
	var skel := _find_skeleton(_model_instance)
	if skel == null:
		return false
	# Reuse the attachment from an earlier resolve of this same model.
	var attach_name := "GearAttach_" + _norm_key(node_name)
	var existing := skel.find_child(attach_name, false, false)
	if existing != null:
		_external_nodes[node_name] = existing
		return true
	# Fit: library defaults, with per-girl overrides from the library's
	# "fits" block keyed by her slug.
	var fit: Dictionary = entry.duplicate()
	var slug_fits: Dictionary = (lib.get("fits", {}) as Dictionary).get(String(_focused.get("slug", "")), {})
	if slug_fits.has(gear_id):
		var over: Dictionary = slug_fits[gear_id]
		for k in over.keys():
			fit[k] = over[k]
	# Bone: the fit's bone name first, then its aliases.
	var candidates: Array = [String(fit.get("bone", ""))]
	candidates.append_array(fit.get("bone_aliases", []))
	var bone_name := ""
	for cand in candidates:
		var want := _norm_key(String(cand))
		if want == "":
			continue
		for i in skel.get_bone_count():
			if _norm_key(skel.get_bone_name(i)) == want:
				bone_name = skel.get_bone_name(i)
				break
		if bone_name != "":
			break
	if bone_name == "":
		return false
	var model_path := String(fit.get("model", ""))
	var inst: Node3D = null
	if ResourceLoader.exists(model_path):
		var ps: PackedScene = load(model_path)
		if ps != null:
			inst = ps.instantiate() as Node3D
	if inst == null:
		# Same runtime-GLB fallback as the girl models themselves.
		var doc := GLTFDocument.new()
		var state := GLTFState.new()
		if doc.append_from_file(ProjectSettings.globalize_path(model_path), state) == OK:
			inst = doc.generate_scene(state) as Node3D
	if inst == null:
		return false
	var ba := BoneAttachment3D.new()
	ba.name = attach_name
	ba.bone_name = bone_name
	skel.add_child(ba)
	ba.add_child(inst)
	var pos: Array = fit.get("position", [0.0, 0.0, 0.0])
	var rot: Array = fit.get("rotation_degrees", [0.0, 0.0, 0.0])
	if pos.size() == 3:
		inst.position = Vector3(float(pos[0]), float(pos[1]), float(pos[2]))
	if rot.size() == 3:
		inst.rotation_degrees = Vector3(float(rot[0]), float(rot[1]), float(rot[2]))
	inst.scale = Vector3.ONE * float(fit.get("scale", 1.0))
	_external_nodes[node_name] = ba
	return true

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
	_defect_hide(String(_focused.get("slug", "")))

## Defect gate (2026-12-14): artifact planes / duplicate source variants
## never render in the Locker either — same list as the fight side
## (LockerFightApply.ALWAYS_HIDE), applied on load (before height
## normalization, so the 2 m Plane cannot skew her scale) and after
## every piece apply, so no saved look can resurrect them.
func _defect_hide(slug: String) -> void:
	if _model_instance == null:
		return
	var hide_slug: Dictionary = LockerFightApply.ALWAYS_HIDE_BY_SLUG.get(slug, {})
	for mi in _mesh_instances(_model_instance):
		var m := mi as MeshInstance3D
		if LockerFightApply.ALWAYS_HIDE.has(_norm_key(m.name)) or hide_slug.has(_norm_key(m.name)):
			m.visible = false

func _apply_piece(node_name: String) -> void:
	var hide_slug: Dictionary = LockerFightApply.ALWAYS_HIDE_BY_SLUG.get(
		String(_focused.get("slug", "")), {})
	var on := bool(_piece_state.get(node_name, true))
	if LockerFightApply.ALWAYS_HIDE.has(_norm_key(node_name)) or hide_slug.has(_norm_key(node_name)):
		on = false # defect gate wins over any look
	if _external_nodes.has(node_name):
		(_external_nodes[node_name] as Node3D).visible = on
	elif _piece_nodes.has(node_name):
		(_piece_nodes[node_name] as MeshInstance3D).visible = on

func piece_on(node_name: String) -> bool:
	return bool(_piece_state.get(node_name, false))

## Test hooks for external (gear-library) pieces: did the piece attach to
## her skeleton, and is its attachment currently visible?
func external_attached(node_name: String) -> bool:
	return _external_nodes.has(node_name)

func external_visible(node_name: String) -> bool:
	return _external_nodes.has(node_name) and (_external_nodes[node_name] as Node3D).visible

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
					_sync_check(other)
	_apply_piece(node_name)
	if _checks.has(node_name):
		_sync_check(node_name)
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
			_sync_check(node_name)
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

## Keep a piece card in sync with her state: pressed = on her, and
## the ON tag shows (Fortnite's equipped mark, UI_STUDY.md rule 3).
func _sync_check(node_name: String) -> void:
	if not _checks.has(node_name):
		return
	var on := bool(_piece_state.get(node_name, false))
	(_checks[node_name] as BaseButton).set_pressed_no_signal(on)
	if _card_tags.has(node_name):
		(_card_tags[node_name] as Label).visible = on

func _unavailable_row(box: VBoxContainer, label: String) -> void:
	# Fortnite rule: unowned pieces are greyed cards, never hidden.
	var card := Button.new()
	card.text = label + "\nnot in her files"
	card.custom_minimum_size = Vector2(0, 52)
	card.disabled = true
	card.tooltip_text = "This slot exists in the system, but her own files do not carry the piece. Shown unavailable - never faked."
	box.add_child(card)

## Thumbnail for a piece card, rendered from the actual piece mesh by
## tests/piece_thumbs.gd into models/thumbs/. Missing thumb = the card
## still works, it just shows its label (never a fake picture).
func _piece_thumb(pd: Dictionary) -> Texture2D:
	var node_name := String(pd.get("node", ""))
	var path := ""
	if String(pd.get("external", "")) != "":
		path = THUMB_DIR + "gear/" + String(pd.get("external", "")) + ".png"
	else:
		path = THUMB_DIR + String(_focused.get("slug", "")) + "/" + _norm_key(node_name) + ".png"
	return _load_texture(path)

## One piece = one thumbnail card (UI_STUDY.md rule 3): picture from
## her actual mesh, name under it, gold frame + ON tag when equipped.
## Tap = on her, now (rule 7) — the toggle drives set_piece unchanged.
func _make_piece_card(pd: Dictionary, node_name: String) -> Button:
	var card := Button.new()
	card.toggle_mode = true
	card.clip_contents = true
	card.custom_minimum_size = Vector2(112, 138)
	var label_text := String(pd.get("label", node_name))
	if String(pd.get("group", "")) == "hair":
		label_text += " (hair)"
	card.tooltip_text = label_text
	var thumb := TextureRect.new()
	thumb.texture = _piece_thumb(pd)
	thumb.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	thumb.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_COVERED
	thumb.mouse_filter = Control.MOUSE_FILTER_IGNORE
	thumb.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT, Control.PRESET_MODE_MINSIZE, PORTRAIT_INSET)
	card.add_child(thumb)
	var tag := Label.new()
	tag.text = "ON"
	tag.add_theme_font_size_override("font_size", 14)
	tag.add_theme_color_override("font_color", Color(1, 0.85, 0.3))
	tag.add_theme_constant_override("outline_size", 6)
	tag.add_theme_color_override("font_outline_color", Color(0, 0, 0, 0.9))
	tag.mouse_filter = Control.MOUSE_FILTER_IGNORE
	tag.set_anchors_and_offsets_preset(Control.PRESET_TOP_RIGHT, Control.PRESET_MODE_MINSIZE, PORTRAIT_INSET)
	tag.grow_horizontal = Control.GROW_DIRECTION_BEGIN
	card.add_child(tag)
	_card_tags[node_name] = tag
	var label := Label.new()
	label.text = label_text
	label.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	label.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	label.add_theme_font_size_override("font_size", 13)
	label.add_theme_constant_override("outline_size", 6)
	label.add_theme_color_override("font_outline_color", Color(0, 0, 0, 0.85))
	label.mouse_filter = Control.MOUSE_FILTER_IGNORE
	label.set_anchors_and_offsets_preset(Control.PRESET_BOTTOM_WIDE, Control.PRESET_MODE_MINSIZE, PORTRAIT_INSET)
	label.grow_vertical = Control.GROW_DIRECTION_BEGIN
	card.add_child(label)
	var normal := StyleBoxFlat.new()
	normal.bg_color = Color(0.10, 0.10, 0.13, 0.9)
	normal.set_corner_radius_all(8)
	normal.set_border_width_all(2)
	normal.border_color = Color(0.35, 0.35, 0.4)
	var equipped := normal.duplicate() as StyleBoxFlat
	equipped.bg_color = Color(0.16, 0.13, 0.05, 0.95)
	equipped.set_border_width_all(3)
	equipped.border_color = Color(1, 0.85, 0.3)
	card.add_theme_stylebox_override("normal", normal)
	card.add_theme_stylebox_override("hover", equipped)
	card.add_theme_stylebox_override("pressed", equipped)
	card.add_theme_stylebox_override("focus", equipped)
	card.button_pressed = bool(_piece_state.get(node_name, false))
	tag.visible = card.button_pressed
	if _unresolved.has(node_name):
		label.text = label_text + " [mesh not found in model]"
		card.disabled = true
	card.toggled.connect(_on_piece_toggled.bind(node_name))
	return card

func _build_attire_tab() -> void:
	for c in sets_box.get_children():
		c.queue_free()
	for c in attire_pieces_box.get_children():
		c.queue_free()
	_checks.clear()
	_card_tags.clear()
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
			UiAudio.play("confirm", self)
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
	var grid: GridContainer = null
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
				grid = null
		if grid == null:
			grid = GridContainer.new()
			grid.columns = 3
			grid.add_theme_constant_override("h_separation", 8)
			grid.add_theme_constant_override("v_separation", 8)
			box.add_child(grid)
		var node_name := String(pd.get("node", ""))
		var card := _make_piece_card(pd, node_name)
		grid.add_child(card)
		_checks[node_name] = card
	if not any:
		var l := Label.new()
		l.text = "No %s pieces in her files." % system
		l.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
		box.add_child(l)
	_apply_search()

func _set_label(set_id: String) -> String:
	for s in _attire.get("sets", []):
		if String((s as Dictionary).get("id", "")) == set_id:
			return String((s as Dictionary).get("label", set_id))
	return set_id

func _on_piece_toggled(on: bool, node_name: String) -> void:
	UiAudio.play("equip" if on else "unequip", self)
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
	UiAudio.play("confirm", self)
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
	UiAudio.play("confirm", self)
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
					_sync_check(node_name)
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
			_sync_check(node_name)
	_persist_current()
	_update_outfit_state_label()
	hint_label.text = "Back to her shipped look."

# ------------------------------------------------------------------ stats

func _build_stat_controls() -> void:
	for c in stat_grid.get_children():
		c.queue_free()
	_stat_spins.clear()
	_stat_base = (_focused.get("stats", {}) as Dictionary).get("core", {})
	var effective: Dictionary = _ld.effective_core(String(_focused.get("slug", "")))
	for stat_name in _stat_base.keys():
		var l := Label.new()
		l.text = String(stat_name)
		stat_grid.add_child(l)
		var spin := SpinBox.new()
		spin.min_value = 0
		spin.max_value = 100
		spin.step = 1
		spin.value = float(effective.get(stat_name, _stat_base[stat_name]))
		spin.editable = not _ld.series_lock
		spin.tooltip_text = "%s: 0-100, 50 = league average. The Overall, radar and bars above track the re-tune live." % StatPresentation.flavor(String(stat_name))
		spin.value_changed.connect(func(_v: float) -> void: _refresh_stat_presentation())
		stat_grid.add_child(spin)
		_stat_spins[stat_name] = spin
		var base := Label.new()
		base.text = "(shipped: %d)" % int(_stat_base[stat_name])
		stat_grid.add_child(base)
	if _stat_base.is_empty():
		var l := Label.new()
		l.text = "No stat line on file for her yet."
		stat_grid.add_child(l)
	lock_label.text = "Series lock: ON - builds are locked while a match series runs (STATS_SYSTEM.md)." if _ld.series_lock \
		else "Series lock: OFF - re-tune is free in the Locker."
	(%SaveStatsBtn as Button).disabled = _ld.series_lock
	(%ResetStatsBtn as Button).disabled = _ld.series_lock
	_refresh_stat_presentation()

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
	UiAudio.play("confirm", self)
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
			parts.append("%s %d%s" % [String(k), int(core[k]), "*" if overrides.has(k) else ""])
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

func _on_open_creation() -> void:
	_ld.pending_focus_slug = String(_focused.get("slug", ""))
	get_tree().change_scene_to_file(CREATION_SCENE)

# ================================================================ v2 pass
# Everything below is the MENU/HUD IMPROVEMENT PASS v2 (UI_STUDY.md
# v2). The v1 shell above is untouched except for the hooks these
# builders wire into: roster rebuilds, the stat-controls refresh and
# the piece/set/save sound calls.

func _build_v2_additions() -> void:
	# Settings cluster (g + h): text size + UI sound, under the title.
	var vbox := $Margin/VBox as VBoxContainer
	var settings_bar := UiSettingsBar.make(self)
	vbox.add_child(settings_bar)
	vbox.move_child(settings_bar, 1)

	# Stat presentation block (c) at the head of the Stats section.
	var stats_page := stat_grid.get_parent() as VBoxContainer
	var block := VBoxContainer.new()
	block.name = "StatPresentation"
	_overall_label = Label.new()
	_overall_label.add_theme_font_size_override("font_size", 34)
	_overall_label.add_theme_color_override("font_color", Color(1, 0.85, 0.3))
	_overall_label.tooltip_text = "Her Overall: the mean of her four position-weighted sport overalls (STATS_SYSTEM.md decision 3)"
	block.add_child(_overall_label)
	_sport_label = Label.new()
	_sport_label.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	_sport_label.tooltip_text = "Per-sport overalls, each weighted for her position in that sport"
	block.add_child(_sport_label)
	_radar = RadarChart.new()
	_radar.tooltip_text = "Her core line as a shape. A dashed axis with a dash instead of a number = no line on file for that stat yet - never a made-up value."
	block.add_child(_radar)
	_stat_bars_box = VBoxContainer.new()
	block.add_child(_stat_bars_box)
	stats_page.add_child(block)
	stats_page.move_child(block, 1)

	# Colorway toggle (d) on the preview bar.
	_colorway_btn = CheckBox.new()
	_colorway_btn.text = "TEAM COLORS"
	_colorway_btn.tooltip_text = "Colorway preview: her current look re-dressed in her team's kit colors. Color only - designs and textures stay exactly as her files shipped them."
	_colorway_btn.toggled.connect(_set_colorway)
	pose_picker.get_parent().add_child(_colorway_btn)

	# Roster filter / sort bar (e) above the portrait grid.
	var roster_vbox := roster_box.get_parent().get_parent() as VBoxContainer
	var fbox := VBoxContainer.new()
	fbox.name = "RosterPower"
	var row1 := HBoxContainer.new()
	row1.add_theme_constant_override("separation", 6)
	var tl := Label.new()
	tl.text = "TEAM"
	row1.add_child(tl)
	_team_filter = OptionButton.new()
	_team_filter.add_item("All teams")
	var teams_seen: Array = []
	for pkg in _packages:
		var t := String((pkg.get("identity", {}) as Dictionary).get("team", ""))
		if t != "" and not teams_seen.has(t):
			teams_seen.append(t)
	teams_seen.sort()
	for t in teams_seen:
		_team_filter.add_item(String(t))
	_team_filter.tooltip_text = "Show only one team's girls"
	_team_filter.item_selected.connect(func(_i: int) -> void:
		UiAudio.play("click", self)
		_rebuild_roster())
	row1.add_child(_team_filter)
	var bl := Label.new()
	bl.text = "BODY"
	row1.add_child(bl)
	_body_filter = OptionButton.new()
	_body_filter.add_item("All body types")
	for bc in StatPresentation.BODY_CLASSES:
		_body_filter.add_item(String(bc))
	_body_filter.add_item("Unclassified")
	_body_filter.tooltip_text = "Body type read off her Mass line (STATS_SYSTEM.md Part 2 anchors: Slim 30 / Athletic-Buff 55 / Curvy-Thick 65 / Heavy-Fat 85)"
	_body_filter.item_selected.connect(func(_i: int) -> void:
		UiAudio.play("click", self)
		_rebuild_roster())
	row1.add_child(_body_filter)
	fbox.add_child(row1)
	var row2 := HBoxContainer.new()
	row2.add_theme_constant_override("separation", 6)
	var sl := Label.new()
	sl.text = "SORT"
	row2.add_child(sl)
	_sort_picker = OptionButton.new()
	for s in ["Name", "Overall", "Power", "Speed", "Mass"]:
		_sort_picker.add_item(s)
	_sort_picker.tooltip_text = "Sort the roster grid"
	_sort_picker.item_selected.connect(func(_i: int) -> void:
		UiAudio.play("click", self)
		_rebuild_roster())
	row2.add_child(_sort_picker)
	var compare_btn := Button.new()
	compare_btn.text = "COMPARE"
	compare_btn.tooltip_text = "Two-girl compare view: side-by-side models, overalls, radar charts and stat bars"
	compare_btn.pressed.connect(_open_compare)
	row2.add_child(compare_btn)
	fbox.add_child(row2)
	roster_vbox.add_child(fbox)
	roster_vbox.move_child(fbox, 2)

	# Tooltips for the panel buttons the v1 shell wired in the scene.
	(%SaveOutfitBtn as Button).tooltip_text = "Save her current look (all three systems) under the name above"
	(%ApplyOutfitBtn as Button).tooltip_text = "Put the selected saved outfit on her"
	(%DeleteOutfitBtn as Button).tooltip_text = "Delete the selected saved outfit"
	(%ResetLookBtn as Button).tooltip_text = "Back to her shipped look (her files' defaults)"
	(%SaveStatsBtn as Button).tooltip_text = "Save the re-tune to her locker profile"
	(%ResetStatsBtn as Button).tooltip_text = "Reset every stat to her shipped line and save"
	(%OpenCreationBtn as Button).tooltip_text = "Open the Creation Suite: morphs, part builder, teams, roster"
	outfit_name_edit.tooltip_text = "Name for the outfit being saved"

	_build_compare_overlay()

# ------------------------------------------------------- roster power (e)

func _reset_roster_filters() -> void:
	if _team_filter != null:
		_team_filter.select(0)
	if _body_filter != null:
		_body_filter.select(0)

func _filtered_sorted_packages() -> Array:
	var team := ""
	if _team_filter != null and _team_filter.selected > 0:
		team = _team_filter.get_item_text(_team_filter.selected)
	var body := ""
	if _body_filter != null and _body_filter.selected > 0:
		body = _body_filter.get_item_text(_body_filter.selected)
	var out: Array = []
	for pkg in _packages:
		if team != "" and String((pkg.get("identity", {}) as Dictionary).get("team", "")) != team:
			continue
		if body != "":
			var bc := StatPresentation.body_class(
				_ld.effective_core(String(pkg.get("slug", ""))))
			if body == "Unclassified":
				if bc != "":
					continue
			elif bc != body:
				continue
		out.append(pkg)
	var mode := _sort_picker.selected if _sort_picker != null else 0
	match mode:
		0:
			out.sort_custom(func(a: Dictionary, b: Dictionary) -> bool:
				return String(a.get("display_name", "")) < String(b.get("display_name", "")))
		1:
			out.sort_custom(func(a: Dictionary, b: Dictionary) -> bool:
				return StatPresentation.headline(a, _ld.effective_core(String(a.get("slug", "")))) \
					> StatPresentation.headline(b, _ld.effective_core(String(b.get("slug", "")))))
		2:
			_sort_by_stat(out, "Power")
		3:
			_sort_by_stat(out, "Speed")
		4:
			_sort_by_stat(out, "Mass")
	return out

func _sort_by_stat(pkgs: Array, stat_name: String) -> void:
	pkgs.sort_custom(func(a: Dictionary, b: Dictionary) -> bool:
		var ca: Dictionary = _ld.effective_core(String(a.get("slug", "")))
		var cb: Dictionary = _ld.effective_core(String(b.get("slug", "")))
		return float(ca.get(stat_name, -1)) > float(cb.get(stat_name, -1)))

func _rebuild_roster() -> void:
	for c in roster_box.get_children():
		roster_box.remove_child(c)
		c.free()
	_roster_buttons.clear()
	_roster_view = _filtered_sorted_packages()
	for pkg in _roster_view:
		var b := _make_portrait_button(pkg)
		roster_box.add_child(b)
		_roster_buttons[String(pkg.get("slug", ""))] = b
	_apply_search()

# ------------------------------------------------- stat presentation (c)

## Her core line as the editors currently show it: saved line with
## the spin values laid over, so the Overall, radar and bars track
## the re-tune live before it is saved.
func _live_core() -> Dictionary:
	var core: Dictionary = _ld.effective_core(String(_focused.get("slug", ""))).duplicate()
	for stat_name in _stat_spins.keys():
		core[stat_name] = int((_stat_spins[stat_name] as SpinBox).value)
	return core

func _refresh_stat_presentation() -> void:
	if _overall_label == null or _focused.is_empty():
		return
	var core := _live_core()
	var ovr := StatPresentation.headline(_focused, core)
	_overall_label.text = "OVERALL %d" % ovr if ovr >= 0 \
		else "OVERALL -  (no stat line on file)"
	_sport_label.text = StatPresentation.sport_line(_focused, core)
	_radar.set_data(core)
	for c in _stat_bars_box.get_children():
		_stat_bars_box.remove_child(c)
		c.free()
	_stat_bar_rows(_stat_bars_box, core)
	if not core.has("Catch") or not core.has("Stamina"):
		var gap := Label.new()
		gap.text = "Mitts / Catch-Hands and Stamina / Stamina: no lines on file for her yet (numbered only in STATS_SYSTEM's worked examples) - shown as gaps, never invented."
		gap.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
		gap.add_theme_color_override("font_color", Color(1, 1, 1, 0.55))
		_stat_bars_box.add_child(gap)

## Flavor-named stat bars for a core line, canonical order first.
func _stat_bar_rows(box: VBoxContainer, core: Dictionary) -> void:
	var order: Array = []
	for a in StatPresentation.AXES:
		if core.has(a):
			order.append(a)
	for k in core.keys():
		if not order.has(k):
			order.append(k)
	for stat_name in order:
		var row := HBoxContainer.new()
		row.add_theme_constant_override("separation", 6)
		var l := Label.new()
		l.text = StatPresentation.flavor(String(stat_name))
		l.custom_minimum_size = Vector2(170, 0)
		row.add_child(l)
		var bar := ProgressBar.new()
		bar.min_value = 0
		bar.max_value = 100
		bar.value = float(core[stat_name])
		bar.show_percentage = false
		bar.size_flags_horizontal = Control.SIZE_EXPAND_FILL
		bar.tooltip_text = "%s: %d of 100 (50 = league average)" % [
			StatPresentation.flavor(String(stat_name)), int(core[stat_name])]
		row.add_child(bar)
		var v := Label.new()
		v.text = str(int(core[stat_name]))
		row.add_child(v)
		box.add_child(row)

# ------------------------------------------------------- colorway (d)

func _set_colorway(on: bool) -> void:
	if on == _colorway_on:
		return
	if not on:
		_colorway_restore()
		_colorway_on = false
		UiAudio.play("unequip", self)
		return
	var team := String((_focused.get("identity", {}) as Dictionary).get("team", ""))
	if not TeamColors.has_colors(team):
		hint_label.text = "Team colors: no colors on file for %s - colorway preview unavailable (nothing invented)." % team
		_colorway_btn.set_pressed_no_signal(false)
		return
	var colors := TeamColors.colors_for(team)
	_colorway_saved.clear()
	var tinted := 0
	for node_name in _piece_by_node.keys():
		var p: Dictionary = _piece_by_node[node_name]
		var system := String(p.get("system", ""))
		if not (system in WEARABLE) or String(p.get("group", "")) == "hair":
			continue
		var tint: Color = colors["trim"] if system == "accessory" else colors["primary"]
		var meshes: Array = []
		if _piece_nodes.has(node_name):
			meshes.append(_piece_nodes[node_name])
		elif _external_nodes.has(node_name):
			meshes = _mesh_instances(_external_nodes[node_name])
		for m in meshes:
			tinted += _tint_mesh(m as MeshInstance3D, tint)
	_colorway_on = true
	hint_label.text = "Colorway preview ON: her look in %s colors (%s). Color only - designs and textures untouched. %d surfaces tinted." % [
		team, String(colors.get("source", "")), tinted]
	UiAudio.play("equip", self)

func _tint_mesh(mi: MeshInstance3D, tint: Color) -> int:
	if mi == null or mi.mesh == null or _colorway_saved.has(mi):
		return 0
	var originals: Array = []
	var done := 0
	for i in mi.mesh.get_surface_count():
		var orig := mi.get_surface_override_material(i)
		originals.append(orig)
		var base: Material = orig if orig != null else mi.mesh.surface_get_material(i)
		if base is StandardMaterial3D:
			var dup := (base as StandardMaterial3D).duplicate() as StandardMaterial3D
			# albedo_color MULTIPLIES her texture in Godot - the
			# design and line work ride through; only the color moves.
			dup.albedo_color = tint
			mi.set_surface_override_material(i, dup)
			done += 1
	_colorway_saved[mi] = originals
	return done

func _colorway_restore() -> void:
	for mi in _colorway_saved.keys():
		var m := mi as MeshInstance3D
		if not is_instance_valid(m):
			continue
		var originals: Array = _colorway_saved[mi]
		for i in originals.size():
			m.set_surface_override_material(i, originals[i])
	_colorway_saved.clear()

# --------------------------------------------------------- compare (e)

func _build_compare_overlay() -> void:
	_compare_overlay = PanelContainer.new()
	_compare_overlay.name = "CompareOverlay"
	_compare_overlay.set_anchors_preset(Control.PRESET_FULL_RECT)
	_compare_overlay.visible = false
	add_child(_compare_overlay)
	var cv := VBoxContainer.new()
	cv.add_theme_constant_override("separation", 8)
	_compare_overlay.add_child(cv)
	var header := HBoxContainer.new()
	var title := Label.new()
	title.text = "COMPARE - TWO-GIRL CARD"
	title.add_theme_font_size_override("font_size", 22)
	title.add_theme_color_override("font_color", Color(1, 0.85, 0.3))
	header.add_child(title)
	var spacer := Control.new()
	spacer.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	header.add_child(spacer)
	var close_btn := Button.new()
	close_btn.text = "CLOSE (Esc)"
	close_btn.tooltip_text = "Close the compare view"
	close_btn.pressed.connect(_close_compare)
	header.add_child(close_btn)
	cv.add_child(header)
	var pickers := HBoxContainer.new()
	pickers.add_theme_constant_override("separation", 8)
	_compare_pick_a = OptionButton.new()
	_compare_pick_b = OptionButton.new()
	for pkg in _packages:
		_compare_pick_a.add_item(String(pkg.get("display_name", "")))
		_compare_pick_b.add_item(String(pkg.get("display_name", "")))
	_compare_pick_a.tooltip_text = "Left girl"
	_compare_pick_b.tooltip_text = "Right girl"
	_compare_pick_a.item_selected.connect(func(_i: int) -> void:
		UiAudio.play("click", self)
		_compare_rebuild_side(0))
	_compare_pick_b.item_selected.connect(func(_i: int) -> void:
		UiAudio.play("click", self)
		_compare_rebuild_side(1))
	pickers.add_child(_compare_pick_a)
	var vs := Label.new()
	vs.text = "VS"
	vs.add_theme_font_size_override("font_size", 20)
	pickers.add_child(vs)
	pickers.add_child(_compare_pick_b)
	var swap_btn := Button.new()
	swap_btn.text = "SWAP"
	swap_btn.tooltip_text = "Swap the two girls"
	swap_btn.pressed.connect(func() -> void:
		var a := _compare_pick_a.selected
		_compare_pick_a.select(_compare_pick_b.selected)
		_compare_pick_b.select(a)
		UiAudio.play("click", self)
		_compare_rebuild_side(0)
		_compare_rebuild_side(1))
	pickers.add_child(swap_btn)
	cv.add_child(pickers)
	var content := HBoxContainer.new()
	content.add_theme_constant_override("separation", 12)
	content.size_flags_vertical = Control.SIZE_EXPAND_FILL
	cv.add_child(content)
	_compare_side_a = _make_compare_side(content)
	_compare_side_b = _make_compare_side(content)

func _make_compare_side(parent: HBoxContainer) -> VBoxContainer:
	var side := VBoxContainer.new()
	side.add_theme_constant_override("separation", 6)
	side.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	parent.add_child(side)
	var svc := SubViewportContainer.new()
	svc.custom_minimum_size = Vector2(360, 300)
	svc.size_flags_vertical = Control.SIZE_EXPAND_FILL
	svc.name = "StageBox"
	side.add_child(svc)
	var info := VBoxContainer.new()
	info.name = "Info"
	side.add_child(info)
	return side

func _compare_viewport(side_box: VBoxContainer) -> SubViewport:
	var svc := side_box.get_node("StageBox") as SubViewportContainer
	var vp := svc.get_node_or_null("StageViewport") as SubViewport
	if vp == null:
		vp = SubViewport.new()
		vp.name = "StageViewport"
		vp.size = Vector2i(640, 480)
		svc.add_child(vp)
	return vp

func _open_compare() -> void:
	if _packages.size() < 2:
		return
	var a := 0
	for i in _packages.size():
		if String(_packages[i].get("slug", "")) == String(_focused.get("slug", "")):
			a = i
			break
	_compare_pick_a.select(a)
	_compare_pick_b.select((a + 1) % _packages.size())
	_compare_overlay.visible = true
	UiAudio.play("click", self)
	_compare_rebuild_side(0)
	_compare_rebuild_side(1)
	UiPrefs.apply_text_scale(self) # compare info labels are built late

func _close_compare() -> void:
	_compare_overlay.visible = false
	UiAudio.play("back", self)

func _compare_rebuild_side(side: int) -> void:
	var side_box := _compare_side_a if side == 0 else _compare_side_b
	var vp := _compare_viewport(side_box)
	var stage: ModelStage = _compare_stage_a if side == 0 else _compare_stage_b
	if stage == null:
		stage = ModelStage.build_into(vp)
		ModelStage.add_camera(vp, Vector3(0, 1.05, -3.05), Vector3(0, 0.92, 0))
		if side == 0:
			_compare_stage_a = stage
		else:
			_compare_stage_b = stage
	var pkg: Dictionary = _packages[(_compare_pick_a if side == 0 else _compare_pick_b).selected]
	stage.clear()
	stage.add_girl(pkg, Vector3.ZERO, 0.0)
	stage.set_pose_all("idle")
	_fill_compare_info(side)

func _fill_compare_info(side: int) -> void:
	var side_box := _compare_side_a if side == 0 else _compare_side_b
	var info := side_box.get_node("Info") as VBoxContainer
	for c in info.get_children():
		info.remove_child(c)
		c.free()
	var pkg: Dictionary = _packages[(_compare_pick_a if side == 0 else _compare_pick_b).selected]
	var other: Dictionary = _packages[(_compare_pick_b if side == 0 else _compare_pick_a).selected]
	var slug := String(pkg.get("slug", ""))
	var core: Dictionary = _ld.effective_core(slug)
	var other_core: Dictionary = _ld.effective_core(String(other.get("slug", "")))
	var name_l := Label.new()
	name_l.text = String(pkg.get("display_name", "")).to_upper()
	name_l.add_theme_font_size_override("font_size", 20)
	name_l.add_theme_color_override("font_color", Color(1, 0.85, 0.3))
	info.add_child(name_l)
	var ident: Dictionary = pkg.get("identity", {})
	var sub := Label.new()
	sub.text = "%s - %s" % [String(ident.get("archetype", "")), String(ident.get("team", ""))]
	sub.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	info.add_child(sub)
	var ovr := StatPresentation.headline(pkg, core)
	var ovr_l := Label.new()
	ovr_l.text = "OVERALL %d" % ovr if ovr >= 0 else "OVERALL -  (no stat line on file)"
	ovr_l.add_theme_font_size_override("font_size", 24)
	info.add_child(ovr_l)
	var sport := Label.new()
	sport.text = StatPresentation.sport_line(pkg, core)
	sport.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	info.add_child(sport)
	var radar := RadarChart.new()
	radar.set_data(core, other_core)
	info.add_child(radar)
	_stat_bar_rows(info, core)
	var bjj: Dictionary = pkg.get("bjj", {})
	var bjj_l := Label.new()
	if bjj.is_empty():
		bjj_l.text = "BJJ: no rank record in her package."
	else:
		bjj_l.text = "BJJ: %s belt, %d stripe(s) - gi record %d W / %d L" % [
			String(bjj.get("belt", "White")), int(bjj.get("stripes", 0)),
			int(bjj.get("gi_wins", 0)), int(bjj.get("gi_losses", 0))]
	info.add_child(bjj_l)
