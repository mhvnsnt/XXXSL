extends Node3D
## THE ISLAND — XXXSL career hub world (ISLAND_CAREER.md, project root).
##
## The league hub, expanded into a walkable island: districts are the
## sports. You spawn at the Central Plaza (locker room), walk the Kenney
## roads, and each district gate loads that sport's existing mode:
##   Fight Gym  -> modules/fighter3d/scenes/title.tscn
##   Football   -> league/team_battle/team_battle.tscn
##   Mascot     -> league/mascot_fight/mascot_fight.tscn
## Basketball / Pool / Soccer are signed, reserved lots (honest stubs —
## their modes are not built yet, and the island says so on the sign).
##
## UI/HUD follows the boss's pulled-not-hand-built rule: type is the
## project's imported Nunito family, panel treatment follows the fighter
## module's UI + the hub; district signs are the Kenney kit's own
## road-sign props carrying Label3D text. Layout code only glues those
## pulled pieces together.
##
## Career v1: walking into a district for the first time pays +10
## Island Rep, saved to user://island_career.json.
##
## Controls: WASD / arrows / pad (p1_* actions) walk, Shift runs,
## E (or Enter) uses a gate. CLI: --tour runs the scripted proof walk
## (used by tests/island_capture.tscn; also works standalone, where the
## football gate performs a real scene change at the end of the tour).

const KENNEY := "res://assets/venue_kenney/city-kit-roads/"
const UAL1_LIBRARY: AnimationLibrary = preload("res://modules/fighter3d/assets/animations/UAL1_Standard.glb")
const PLAYER_MODEL := "res://models/laura_matsuda.glb"
const SAVE_PATH := "user://island_career.json"
const HUB_SCENE := "res://league/hub/hub.tscn"

# id, display name, sign line 2, pad center, pad size, pad color,
# target scene ("" = reserved lot), gate prompt
const DISTRICTS := [
	{"id": "plaza", "name": "CENTRAL PLAZA", "sub": "Locker Room - Spawn",
		"pos": Vector3(0, 0, 0), "size": 34.0, "color": Color(0.45, 0.43, 0.40),
		"target": "", "prompt": ""},
	{"id": "gym", "name": "FIGHT GYM & DOJO", "sub": "3D Fighter - OPEN",
		"pos": Vector3(-75, 0, -5), "size": 36.0, "color": Color(0.42, 0.30, 0.22),
		"target": "res://modules/fighter3d/scenes/title.tscn",
		"prompt": "E - Enter the Fight Gym"},
	{"id": "football", "name": "FOOTBALL FIELD", "sub": "Team Route Battle - OPEN",
		"pos": Vector3(75, 0, 0), "size": 40.0, "color": Color(0.13, 0.42, 0.16),
		"target": "res://league/team_battle/team_battle.tscn",
		"prompt": "E - Enter Team Route Battle"},
	{"id": "mascot", "name": "MASCOT ARENA", "sub": "Mascot Fights - OPEN",
		"pos": Vector3(-55, 0, 70), "size": 34.0, "color": Color(0.35, 0.20, 0.45),
		"target": "res://league/mascot_fight/mascot_fight.tscn",
		"prompt": "E - Enter the Mascot Arena"},
	{"id": "basketball", "name": "BASKETBALL COURTS", "sub": "Lot reserved - coming soon",
		"pos": Vector3(55, 0, 70), "size": 34.0, "color": Color(0.55, 0.32, 0.15),
		"target": "", "prompt": "Basketball Courts - lot reserved. This mode isn't built yet."},
	{"id": "pool", "name": "POOL COMPLEX", "sub": "Lot reserved - coming soon",
		"pos": Vector3(-55, 0, -70), "size": 34.0, "color": Color(0.15, 0.50, 0.60),
		"target": "", "prompt": "Pool Complex - lot reserved. This mode isn't built yet."},
	{"id": "soccer", "name": "SOCCER PITCH", "sub": "Lot reserved - coming soon",
		"pos": Vector3(55, 0, -70), "size": 36.0, "color": Color(0.20, 0.50, 0.25),
		"target": "", "prompt": "Soccer Pitch - lot reserved. This mode isn't built yet."},
]

const PLAZA_GUESTS := [
	{"path": "res://models/malevola.glb", "pos": Vector3(-4.5, 0, -3.0), "face": 0.5, "clip": "Idle_Talking"},
	{"path": "res://models/cammy.glb", "pos": Vector3(4.5, 0, -3.0), "face": -0.5, "clip": "Idle"},
]

var _player: CharacterBody3D
var _player_model: Node3D
var _player_ap: AnimationPlayer
var _anim_walk := ""
var _anim_run := ""
var _cam_rig: Node3D
var _cam: Camera3D
var _cam_yaw := 0.0

var _hud_rep: Label
var _hud_district: Label
var _hud_prompt: Label
var _hud_prompt_panel: PanelContainer
var _hud_toast: Label
var _toast_t := 0.0

var _zone: Dictionary = {} # district dict of the gate we stand in ({} = none)
var _hub_door := false
var _career := {"rep": 0, "visited": {}, "unlocks": []}

# Tour (proof walk) state
var _tour := false
var _tour_step := -1
var _tour_wait := 0.0
var _tour_target := Vector3.ZERO
var _tour_dir := Vector3.ZERO
var _tour_shots: Array = []

func _ready() -> void:
	_load_career()
	_build_environment()
	_build_ground()
	_build_roads()
	for d in DISTRICTS:
		_build_district(d)
	_build_hub_door()
	_build_player()
	for g in PLAZA_GUESTS:
		_place_guest(g)
	_build_hud()
	if OS.get_cmdline_user_args().has("--tour"):
		start_tour()
	print("Island: built. Districts: ", DISTRICTS.size(), " Rep: ", _career["rep"])

# ---------------------------------------------------------------- world

func _build_environment() -> void:
	var sky_mat := ProceduralSkyMaterial.new()
	sky_mat.sky_top_color = Color(0.22, 0.42, 0.72)
	sky_mat.sky_horizon_color = Color(0.72, 0.80, 0.90)
	sky_mat.ground_bottom_color = Color(0.05, 0.10, 0.16)
	sky_mat.ground_horizon_color = Color(0.45, 0.55, 0.62)
	var sky := Sky.new()
	sky.sky_material = sky_mat
	var env := Environment.new()
	env.background_mode = Environment.BG_SKY
	env.sky = sky
	env.ambient_light_source = Environment.AMBIENT_SOURCE_BG
	# Full-energy sky ambient washed every colour out to pale blue in the
	# first proof shots; 0.55 keeps the daylight but restores contrast.
	env.ambient_light_energy = 0.55
	env.tonemap_mode = Environment.TONE_MAPPER_FILMIC
	var we := WorldEnvironment.new()
	we.environment = env
	add_child(we)
	var sun := DirectionalLight3D.new()
	sun.rotation = Vector3(-0.9, 0.35, 0)
	sun.light_energy = 1.25
	sun.shadow_enabled = true
	add_child(sun)

func _flat_box(size: Vector3, pos: Vector3, color: Color) -> MeshInstance3D:
	var mat := StandardMaterial3D.new()
	mat.albedo_color = color
	mat.roughness = 0.95
	var mesh := BoxMesh.new()
	mesh.size = size
	mesh.material = mat
	var mi := MeshInstance3D.new()
	mi.mesh = mesh
	mi.position = pos
	add_child(mi)
	return mi

func _build_ground() -> void:
	# Land mass + surrounding water (it's an island).
	_flat_box(Vector3(250, 1, 250), Vector3(0, -0.51, 0), Color(0.30, 0.42, 0.28))
	_flat_box(Vector3(900, 1, 900), Vector3(0, -1.05, 0), Color(0.05, 0.25, 0.45))
	var floor_body := StaticBody3D.new()
	var shape := CollisionShape3D.new()
	var box := BoxShape3D.new()
	box.size = Vector3(250, 1, 250)
	shape.shape = box
	shape.position = Vector3(0, -0.5, 0)
	floor_body.add_child(shape)
	add_child(floor_body)

func _combined_aabb(n: Node, xform: Transform3D, acc: Array) -> void:
	if n is MeshInstance3D:
		acc.append(xform * (n as MeshInstance3D).get_aabb())
	for c in n.get_children():
		var cx := xform
		if c is Node3D:
			cx = xform * (c as Node3D).transform
		_combined_aabb(c, cx, acc)

func _place_prop(path: String, pos: Vector3, rot_y: float, target_len: float, by_height: bool = false) -> Node3D:
	# Instance a Kenney GLB, uniformly scaled so its longest horizontal
	# extent is target_len, base resting on y=0, centered on pos.
	# Upright props (lamps, signs) pass by_height: their meaningful size is
	# their height — scaling them by horizontal extent made 14 m lamp
	# towers and 25 m sign posts in the first proof shots.
	if not ResourceLoader.exists(path):
		print("Island: prop missing: ", path)
		return null
	var ps := load(path) as PackedScene
	if ps == null:
		return null
	var inst := ps.instantiate() as Node3D
	var acc: Array = []
	_combined_aabb(inst, Transform3D.IDENTITY, acc)
	if acc.is_empty():
		add_child(inst)
		inst.position = pos
		return inst
	var aabb: AABB = acc[0]
	for a in acc:
		aabb = aabb.merge(a)
	var long_len: float = maxf(aabb.size.x, aabb.size.z)
	if by_height:
		long_len = aabb.size.y
	var s := 1.0
	if long_len > 0.001:
		s = target_len / long_len
	var basis := Basis.from_euler(Vector3(0, rot_y, 0)).scaled(Vector3.ONE * s)
	var center := basis * aabb.get_center()
	inst.transform = Transform3D(basis, Vector3(
		pos.x - center.x, -s * aabb.position.y, pos.z - center.z))
	add_child(inst)
	return inst

var _long_z_cache := {}

func _prop_long_is_z(path: String) -> bool:
	# Kenney pieces vary: some run long on X, some on Z. Measure once.
	if _long_z_cache.has(path):
		return _long_z_cache[path]
	var result := false
	if ResourceLoader.exists(path):
		var ps := load(path) as PackedScene
		if ps:
			var probe := ps.instantiate()
			var acc: Array = []
			_combined_aabb(probe, Transform3D.IDENTITY, acc)
			if not acc.is_empty():
				var aabb: AABB = acc[0]
				for a in acc:
					aabb = aabb.merge(a)
				result = aabb.size.z > aabb.size.x
			probe.free()
	_long_z_cache[path] = result
	return result

func _road_run(a: Vector2, b: Vector2) -> void:
	# Lay road-straight tiles along a->b, oriented to the segment.
	var dir := b - a
	var length := dir.length()
	if length < 1.0:
		return
	dir = dir / length
	var theta := atan2(-dir.y, dir.x) # maps +X onto (dir.x, dir.y-in-z)
	if _prop_long_is_z(KENNEY + "road-straight.glb"):
		theta += PI * 0.5
	var step := 9.6
	var t := step * 0.5
	while t < length:
		var p := a + dir * t
		_place_prop(KENNEY + "road-straight.glb", Vector3(p.x, 0, p.y), theta, 10.0)
		t += step

func _build_roads() -> void:
	_road_run(Vector2(-100, 0), Vector2(100, 0)) # main street (through plaza)
	_road_run(Vector2(0, -100), Vector2(0, 100)) # cross street
	# District spurs
	_road_run(Vector2(55, 4), Vector2(55, 62))
	_road_run(Vector2(55, -4), Vector2(55, -62))
	_road_run(Vector2(-55, 4), Vector2(-55, 62))
	_road_run(Vector2(-55, -4), Vector2(-55, -62))
	_place_prop(KENNEY + "road-crossroad.glb", Vector3.ZERO, 0.0, 10.5)

func _make_label(text: String, pos: Vector3, size: int, color: Color) -> Label3D:
	var l := Label3D.new()
	l.text = text
	l.font_size = size
	l.pixel_size = 0.006
	l.billboard = BaseMaterial3D.BILLBOARD_ENABLED
	l.modulate = color
	l.outline_size = 12
	l.outline_modulate = Color(0, 0, 0, 0.85)
	l.position = pos
	add_child(l)
	return l

func _build_district(d: Dictionary) -> void:
	var pos: Vector3 = d["pos"]
	var size: float = d["size"]
	# Pad + darker skirt so the lot reads as its own place.
	_flat_box(Vector3(size + 3, 0.24, size + 3), pos + Vector3(0, -0.10, 0),
		(d["color"] as Color).darkened(0.35))
	_flat_box(Vector3(size, 0.26, size), pos + Vector3(0, -0.08, 0), d["color"])
	# Street sign (Kenney prop) at the plaza-facing corner + floating name.
	var to_plaza := (Vector3.ZERO - pos)
	to_plaza.y = 0
	var sign_pos := pos + to_plaza.normalized() * (size * 0.5 - 2.0)
	# Sideways offset so the sign never sits dead-centre in the approach view.
	sign_pos += Vector3(-to_plaza.normalized().z, 0, to_plaza.normalized().x) * 4.5
	_place_prop(KENNEY + "road-sign-empty.glb", sign_pos, 0.0, 2.6, true)
	_make_label(d["name"] + "\n" + d["sub"], pos + Vector3(0, 5.2, 0), 110, Color.WHITE)
	# Corner lights.
	for cx in [-1.0, 1.0]:
		for cz in [-1.0, 1.0]:
			_place_prop(KENNEY + "light-square.glb",
				pos + Vector3(cx * (size * 0.5 - 1.5), 0, cz * (size * 0.5 - 1.5)), 0.0, 5.5, true)
	# Gate zone.
	if d["id"] == "plaza":
		return
	var area := Area3D.new()
	area.name = "Zone_" + d["id"]
	var cs := CollisionShape3D.new()
	var box := BoxShape3D.new()
	box.size = Vector3(16, 4, 16)
	cs.shape = box
	cs.position = Vector3(0, 2, 0)
	area.add_child(cs)
	area.position = pos
	area.set_meta("district", d)
	area.body_entered.connect(_on_zone_entered.bind(area))
	area.body_exited.connect(_on_zone_exited.bind(area))
	add_child(area)

func _build_hub_door() -> void:
	# Plaza return door back to the League Hub scene.
	_place_prop(KENNEY + "road-sign-empty.glb", Vector3(3.5, 0, 12.5), 0.0, 2.6, true)
	_make_label("LEAGUE HUB", Vector3(3.5, 4.4, 12.5), 90, Color(0.9, 0.95, 1.0))
	var area := Area3D.new()
	area.name = "Zone_hubdoor"
	var cs := CollisionShape3D.new()
	var box := BoxShape3D.new()
	box.size = Vector3(8, 4, 6)
	cs.shape = box
	cs.position = Vector3(0, 2, 0)
	area.add_child(cs)
	area.position = Vector3(3.5, 0, 12.5)
	area.body_entered.connect(_on_hub_door_entered)
	area.body_exited.connect(_on_hub_door_exited)
	add_child(area)

# ---------------------------------------------------------------- player

func _find_skeleton(n: Node) -> Skeleton3D:
	# Same rule as the hub: the body skeleton carries a pelvis bone,
	# else the largest (hair/outfit rigs ride along in the exports).
	var best: Skeleton3D = null
	var stack: Array[Node] = [n]
	while not stack.is_empty():
		var cur: Node = stack.pop_back()
		if cur is Skeleton3D:
			var s := cur as Skeleton3D
			if s.find_bone("pelvis") != -1:
				return s
			if best == null or s.get_bone_count() > best.get_bone_count():
				best = s
		for c in cur.get_children():
			stack.append(c)
	return best

func _wire_anim(inst: Node, clips: Array) -> AnimationPlayer:
	# Attach an AnimationPlayer driving the model's body skeleton with
	# clips from the shared UAL1 library (hub-proven rooting: root at the
	# skeleton's parent so the pelvis track can't slam the pose).
	var skel := _find_skeleton(inst)
	if skel == null:
		print("Island anim SKIPPED: no Skeleton3D")
		return null
	for b in ["pelvis", "spine_01", "Head", "upperarm_l", "thigh_l"]:
		if skel.find_bone(b) == -1:
			print("Island anim SKIPPED: rig lacks UAL core bone ", b)
			return null
	var lib := UAL1_LIBRARY.duplicate(true) as AnimationLibrary
	var ap := AnimationPlayer.new()
	ap.name = "AnimPlayer"
	inst.add_child(ap)
	ap.root_node = ap.get_path_to(skel.get_parent())
	ap.add_animation_library("ual1", lib)
	for clip in clips:
		if lib.has_animation(clip):
			lib.get_animation(clip).loop_mode = Animation.LOOP_LINEAR
	return ap

func _build_player() -> void:
	_player = CharacterBody3D.new()
	_player.name = "Player"
	var cs := CollisionShape3D.new()
	var cap := CapsuleShape3D.new()
	cap.radius = 0.35
	cap.height = 1.7
	cs.shape = cap
	cs.position = Vector3(0, 0.85, 0)
	_player.add_child(cs)
	_player.position = Vector3(0, 0.1, 9)
	_player.floor_snap_length = 0.4
	add_child(_player)
	var ps := load(PLAYER_MODEL) as PackedScene
	_player_model = ps.instantiate() as Node3D
	_player.add_child(_player_model)
	_player_ap = _wire_anim(_player_model, ["Idle", "Walk", "Jog_Fwd", "Sprint", "Run"])
	if _player_ap != null:
		var lib := _player_ap.get_animation_library("ual1")
		print("Island: UAL clips available: ", lib.get_animation_list())
		if lib.has_animation("Walk"):
			_anim_walk = "ual1/Walk"
		# UAL1 has no plain "Run": Sprint is its run clip, Jog_Fwd the jog.
		if lib.has_animation("Sprint"):
			_anim_run = "ual1/Sprint"
		elif lib.has_animation("Run"):
			_anim_run = "ual1/Run"
		_player_ap.play("ual1/Idle")
	# Camera rig: yaw follows the player's heading, camera rides behind.
	_cam_rig = Node3D.new()
	_cam_rig.name = "CamRig"
	add_child(_cam_rig)
	_cam = Camera3D.new()
	_cam.position = Vector3(0, 4.2, 9.5)
	_cam.rotation = Vector3(-0.35, 0, 0) # pitched down at the player
	_cam.fov = 55.0
	_cam_rig.add_child(_cam)
	_cam_rig.position = _player.position

func _place_guest(g: Dictionary) -> void:
	if not ResourceLoader.exists(g["path"]):
		print("Island: guest model not present: ", g["path"])
		return
	var inst := (load(g["path"]) as PackedScene).instantiate() as Node3D
	inst.position = g["pos"]
	inst.rotation.y = g["face"]
	add_child(inst)
	var ap := _wire_anim(inst, [g["clip"]])
	if ap != null:
		ap.play("ual1/" + g["clip"])
		ap.advance(randf() * 2.0)
		print("Island: plaza guest idling: ", g["path"], " clip ", g["clip"])

# ---------------------------------------------------------------- HUD

func _build_hud() -> void:
	var layer := CanvasLayer.new()
	layer.name = "HUD"
	add_child(layer)
	var font: Font = null
	if ResourceLoader.exists("res://addons/phantom_camera/fonts/Nunito-Regular.ttf"):
		font = load("res://addons/phantom_camera/fonts/Nunito-Regular.ttf")
	var panel := PanelContainer.new()
	panel.position = Vector2(16, 16)
	var sb := StyleBoxFlat.new()
	sb.bg_color = Color(0.03, 0.03, 0.05, 0.82)
	sb.set_corner_radius_all(8)
	sb.set_content_margin_all(12)
	panel.add_theme_stylebox_override("panel", sb)
	layer.add_child(panel)
	var vbox := VBoxContainer.new()
	vbox.add_theme_constant_override("separation", 4)
	panel.add_child(vbox)
	var title := Label.new()
	title.text = "XXXSL - THE ISLAND"
	title.add_theme_font_size_override("font_size", 26)
	if font:
		title.add_theme_font_override("font", font)
	vbox.add_child(title)
	_hud_rep = Label.new()
	_hud_rep.add_theme_font_size_override("font_size", 18)
	if font:
		_hud_rep.add_theme_font_override("font", font)
	vbox.add_child(_hud_rep)
	_hud_district = Label.new()
	_hud_district.text = "Central Plaza"
	_hud_district.add_theme_font_size_override("font_size", 18)
	if font:
		_hud_district.add_theme_font_override("font", font)
	vbox.add_child(_hud_district)
	_refresh_rep()
	# Bottom-center gate prompt.
	_hud_prompt_panel = PanelContainer.new()
	_hud_prompt_panel.set_anchors_preset(Control.PRESET_CENTER_BOTTOM)
	_hud_prompt_panel.position = Vector2(-260, -96)
	_hud_prompt_panel.size = Vector2(520, 52)
	var sb2 := StyleBoxFlat.new()
	sb2.bg_color = Color(0.03, 0.03, 0.05, 0.85)
	sb2.set_corner_radius_all(8)
	sb2.set_content_margin_all(10)
	_hud_prompt_panel.add_theme_stylebox_override("panel", sb2)
	_hud_prompt = Label.new()
	_hud_prompt.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_hud_prompt.add_theme_font_size_override("font_size", 20)
	if font:
		_hud_prompt.add_theme_font_override("font", font)
	_hud_prompt_panel.add_child(_hud_prompt)
	_hud_prompt_panel.visible = false
	layer.add_child(_hud_prompt_panel)
	# Center toast (rep gains).
	_hud_toast = Label.new()
	_hud_toast.set_anchors_preset(Control.PRESET_CENTER_TOP)
	_hud_toast.position = Vector2(-300, 90)
	_hud_toast.size = Vector2(600, 40)
	_hud_toast.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_hud_toast.add_theme_font_size_override("font_size", 24)
	_hud_toast.modulate = Color(1, 0.9, 0.4, 0)
	if font:
		_hud_toast.add_theme_font_override("font", font)
	layer.add_child(_hud_toast)

func _refresh_rep() -> void:
	if _hud_rep:
		_hud_rep.text = "Island Rep: %d" % int(_career["rep"])

func _toast(msg: String) -> void:
	_hud_toast.text = msg
	_hud_toast.modulate = Color(1, 0.9, 0.4, 1)
	_toast_t = 2.6
	print("Island: ", msg)

# ---------------------------------------------------------------- career

func _load_career() -> void:
	if FileAccess.file_exists(SAVE_PATH):
		var parsed: Variant = JSON.parse_string(FileAccess.get_file_as_string(SAVE_PATH))
		if parsed is Dictionary:
			_career = parsed
			if not _career.has("visited"):
				_career["visited"] = {}

func _save_career() -> void:
	var f := FileAccess.open(SAVE_PATH, FileAccess.WRITE)
	if f:
		f.store_string(JSON.stringify(_career))
		f.close()

# ---------------------------------------------------------------- zones

func _on_zone_entered(body: Node3D, area: Area3D) -> void:
	if body != _player:
		return
	var d: Dictionary = area.get_meta("district")
	_zone = d
	_hud_district.text = String(d["name"]).capitalize()
	_hud_prompt.text = d["prompt"]
	_hud_prompt_panel.visible = d["prompt"] != ""
	var visited: Dictionary = _career["visited"]
	if not visited.has(d["id"]):
		visited[d["id"]] = true
		_career["rep"] = int(_career["rep"]) + 10
		_save_career()
		_refresh_rep()
		_toast("+10 Island Rep - %s discovered" % String(d["name"]).capitalize())

func _on_zone_exited(body: Node3D, _area: Area3D) -> void:
	if body != _player:
		return
	_zone = {}
	_hud_prompt_panel.visible = _hub_door
	if _hub_door:
		_hud_prompt.text = "E - League Hub"
	else:
		_hud_district.text = "The Island"

func _on_hub_door_entered(body: Node3D) -> void:
	if body != _player:
		return
	_hub_door = true
	_hud_prompt.text = "E - League Hub"
	_hud_prompt_panel.visible = true

func _on_hub_door_exited(body: Node3D) -> void:
	if body != _player:
		return
	_hub_door = false
	_hud_prompt_panel.visible = not _zone.is_empty()

func _unhandled_input(event: InputEvent) -> void:
	if event is InputEventKey and event.pressed and not event.echo:
		var k := (event as InputEventKey).keycode
		if k == KEY_E or k == KEY_ENTER or k == KEY_KP_ENTER:
			_try_interact()

func _try_interact() -> void:
	if _hub_door:
		_travel(HUB_SCENE, "hub")
		return
	if _zone.is_empty():
		return
	var target: String = _zone.get("target", "")
	if target == "":
		return # reserved lot: the prompt already says so, nothing to enter
	_travel(target, _zone["id"])

func _travel(target: String, district_id: String) -> void:
	print("Island: gate -> ", target, " (district: ", district_id, ")")
	var hosts := get_tree().get_nodes_in_group("island_host")
	if not hosts.is_empty():
		hosts[0].call("request_mode_load", target, district_id)
	else:
		get_tree().change_scene_to_file(target)

# ---------------------------------------------------------------- loop

func _physics_process(delta: float) -> void:
	var input_dir := Vector3.ZERO
	if _tour:
		input_dir = _tour_dir
	else:
		var v := Input.get_vector("p1_left", "p1_right", "p1_up", "p1_down")
		input_dir = Vector3(v.x, 0, v.y)
	var running := Input.is_physical_key_pressed(KEY_SHIFT) or _tour
	var speed := 10.0 if (running and input_dir != Vector3.ZERO) else 5.2
	var vel := _player.velocity
	if input_dir != Vector3.ZERO:
		var dir := input_dir.normalized()
		vel.x = dir.x * speed
		vel.z = dir.z * speed
		var target_yaw := atan2(dir.x, dir.z)
		_player.rotation.y = lerp_angle(_player.rotation.y, target_yaw, 1.0 - pow(0.0001, delta))
	else:
		vel.x = move_toward(vel.x, 0.0, speed)
		vel.z = move_toward(vel.z, 0.0, speed)
	if not _player.is_on_floor():
		vel.y -= 22.0 * delta
	else:
		vel.y = -0.5
	_player.velocity = vel
	_player.move_and_slide()
	_update_anim(input_dir != Vector3.ZERO, running)
	_update_camera(delta)

func _update_anim(moving: bool, running: bool) -> void:
	if _player_ap == null:
		return
	var want := "ual1/Idle"
	if moving:
		if running and _anim_run != "":
			want = _anim_run
		elif _anim_walk != "":
			want = _anim_walk
		elif _anim_run != "":
			want = _anim_run
	if _player_ap.current_animation != want:
		_player_ap.play(want)

func _update_camera(delta: float) -> void:
	var target_yaw := _player.rotation.y
	_cam_yaw = lerp_angle(_cam_yaw, target_yaw, 1.0 - pow(0.001, delta))
	_cam_rig.position = _player.position
	_cam_rig.rotation.y = _cam_yaw

func _process(delta: float) -> void:
	if _toast_t > 0.0:
		_toast_t -= delta
		if _toast_t <= 0.0:
			_hud_toast.modulate.a = 0.0
	if _tour:
		_tour_process(delta)

# ---------------------------------------------------------------- tour

func start_tour() -> void:
	_tour = true
	_tour_step = 0
	_tour_wait = 1.2
	_tour_shots = []
	print("Island: tour started")

func _tour_process(delta: float) -> void:
	# Waypoint script for the proof walk. Shots land in res://screenshots/.
	var steps := [
		{"wait": 0.0, "shot": "island_spawn"},
		{"go": Vector3(-69, 0, -5), "shot": "island_gym"},
		{"go": Vector3(49, 0, 64), "shot": "island_basketball"},
		{"go": Vector3(69, 0, 0), "shot": "island_football"},
		{"go": Vector3(75, 0, 0), "enter": true},
	]
	if _tour_step < 0 or _tour_step >= steps.size():
		_tour_dir = Vector3.ZERO
		return
	if _tour_wait > 0.0:
		_tour_wait -= delta
		_tour_dir = Vector3.ZERO
		return
	var step: Dictionary = steps[_tour_step]
	if step.has("go"):
		var to: Vector3 = step["go"]
		var flat := Vector3(to.x - _player.position.x, 0, to.z - _player.position.z)
		if flat.length() > 1.6:
			_tour_dir = flat.normalized()
			return
		_tour_dir = Vector3.ZERO
	if step.has("shot"):
		_save_shot(step["shot"])
		_tour_shots.append(step["shot"])
	if step.has("enter"):
		_tour = false
		print("Island: tour reached the football gate; entering for real")
		_try_interact()
		return
	_tour_step += 1
	_tour_wait = 1.4

func _save_shot(name_: String) -> void:
	await RenderingServer.frame_post_draw
	var img := get_viewport().get_texture().get_image()
	var path := "res://screenshots/" + name_ + ".png"
	var err := img.save_png(path)
	print("Island: saved shot ", path, " err=", err, " size=", img.get_size())
