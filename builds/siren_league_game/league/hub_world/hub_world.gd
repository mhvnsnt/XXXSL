extends Node3D
const AuthoredMorphsLib := preload("res://league/authored_morphs.gd")
## XXXSL HUB WORLD v2 — WWE 2K island as free-roam career hub
## (user order 2026-12-11; design: HUB_WORLD_DESIGN.md).
## Expands league/island (7 districts) to 14 sport districts on one
## island: walk anywhere GTA/FiveM style, gate prompt starts that
## sport. Open gates load real mode scenes; reserved lots honest.
## Career Rep save shared with island v1. --tour = proof walk.

const UAL1_LIBRARY: AnimationLibrary = preload("res://modules/fighter3d/assets/animations/UAL1_Standard.glb")
const PLAYER_MODEL := "res://models/eirie_baked.glb" # baked UAL clips: Idle/Walk/Sprint (Laura rig incompatible, was A-pose)
const SAVE_PATH := "user://island_career.json"

const DISTRICTS := [
	{"id":"plaza","name":"CENTRAL PLAZA","sub":"Locker - Creator - Spawn","pos":Vector3(0,0,0),"size":36.0,"color":Color(0.34,0.32,0.29),"target":"","prompt":""},
	{"id":"football","name":"FOOTBALL FIELD","sub":"Team Route Battle - OPEN","pos":Vector3(85,0,0),"size":42.0,"color":Color(0.13,0.42,0.16),"target":"res://league/team_battle/team_battle.tscn","prompt":"E - Enter Team Route Battle"},
	{"id":"gym","name":"FIGHT GYM & DOJO","sub":"3D Fighter - OPEN","pos":Vector3(-85,0,-10),"size":38.0,"color":Color(0.42,0.30,0.22),"target":"res://modules/fighter3d/scenes/title.tscn","prompt":"E - Enter the Fight Gym"},
	{"id":"arena","name":"WRESTLING ARENA","sub":"Lot reserved - coming soon","pos":Vector3(-85,0,45),"size":40.0,"color":Color(0.30,0.18,0.42),"target":"","prompt":"Wrestling Arena - lot reserved. This mode isn't built yet."},
	{"id":"mascot","name":"MASCOT ARENA","sub":"Mascot Fights - OPEN","pos":Vector3(-45,0,85),"size":36.0,"color":Color(0.35,0.20,0.45),"target":"res://league/mascot_fight/mascot_fight.tscn","prompt":"E - Enter the Mascot Arena"},
	{"id":"basketball","name":"BASKETBALL COURTS","sub":"Lot reserved - coming soon","pos":Vector3(45,0,85),"size":36.0,"color":Color(0.55,0.32,0.15),"target":"","prompt":"Basketball Courts - lot reserved. This mode isn't built yet."},
	{"id":"soccer","name":"SOCCER PITCH","sub":"Lot reserved - coming soon","pos":Vector3(85,0,55),"size":40.0,"color":Color(0.20,0.50,0.25),"target":"","prompt":"Soccer Pitch - lot reserved. This mode isn't built yet."},
	{"id":"baseball","name":"BASEBALL DIAMOND","sub":"Lot reserved - coming soon","pos":Vector3(85,0,-55),"size":40.0,"color":Color(0.55,0.45,0.28),"target":"","prompt":"Baseball Diamond - lot reserved. This mode isn't built yet."},
	{"id":"tennis_golf","name":"TENNIS & GOLF","sub":"Lot reserved - coming soon","pos":Vector3(45,0,-85),"size":38.0,"color":Color(0.25,0.48,0.38),"target":"","prompt":"Tennis & Golf - lot reserved. This mode isn't built yet."},
	{"id":"pool","name":"POOL COMPLEX","sub":"Lot reserved - coming soon","pos":Vector3(-45,0,-85),"size":38.0,"color":Color(0.15,0.50,0.60),"target":"","prompt":"Pool Complex - lot reserved. This mode isn't built yet."},
	{"id":"beach","name":"BEACH","sub":"Surf - Beach Volleyball - reserved","pos":Vector3(0,0,115),"size":44.0,"color":Color(0.76,0.68,0.45),"target":"","prompt":"Beach - lot reserved. This mode isn't built yet."},
	{"id":"skate","name":"SKATE PARK","sub":"Lot reserved - coming soon","pos":Vector3(-85,0,-55),"size":38.0,"color":Color(0.48,0.48,0.52),"target":"","prompt":"Skate Park - lot reserved. This mode isn't built yet."},
	{"id":"bmx","name":"BMX PARK","sub":"Lot reserved - coming soon","pos":Vector3(-45,0,-45),"size":34.0,"color":Color(0.50,0.36,0.24),"target":"","prompt":"BMX Park - lot reserved. This mode isn't built yet."},
	{"id":"snow","name":"SNOW MOUNTAIN","sub":"Halfpipe - Slopestyle - reserved","pos":Vector3(0,0,-125),"size":48.0,"color":Color(0.88,0.92,0.97),"target":"","prompt":"Snow Mountain - lot reserved. This mode isn't built yet."},
]
const DOORS := [
	{"id":"locker","name":"LOCKER ROOM","pos":Vector3(-6,0,13),"target":"res://league/locker/locker.tscn","prompt":"E - Locker Room"},
	{"id":"creator","name":"CREATE-A-PLAYER","pos":Vector3(6,0,13),"target":"res://league/creation/player_creator.tscn","prompt":"E - Create-A-Player"},
]
const GUESTS := [
	{"path":"res://models/arzu_baked.glb","pos":Vector3(-4.5,0,-3),"face":0.5,"clip":"Idle_Talking"},
	{"path":"res://models/nanami_baked.glb","pos":Vector3(4.5,0,-3),"face":-0.5,"clip":"Idle"},
	{"path":"res://models/anemi_baked.glb","pos":Vector3(0,0,-9),"face":0.0,"clip":"Idle_Talking"},
]
const WALKERS := [
	{"path":"res://models/gymbo-fantasy_baked.glb","a":Vector3(-14,0,14),"b":Vector3(14,0,14)},
]

var _player: CharacterBody3D
var _player_ap: AnimationPlayer
var _anim_walk := ""
var _anim_run := ""
var _cam_rig: Node3D
var _cam_yaw := 0.0
var _hud_rep: Label
var _hud_district: Label
var _hud_prompt: Label
var _hud_prompt_panel: PanelContainer
var _hud_toast: Label
var _toast_t := 0.0
var _zone: Dictionary = {}
var _career := {"rep":0,"visited":{},"unlocks":[]}
var _cam_free := false
var _tour := false
var _tour_step := -1
var _tour_wait := 0.0
var _tour_dir := Vector3.ZERO

func _ready() -> void:
	_load_career()
	_build_environment()
	_build_ground()
	_build_roads()
	for d in DISTRICTS: _build_district(d)
	_build_player()
	# --proof trims 2 baked girls: hub peak OOMs the 6GB VM cell
	# when neighbouring lanes hold memory (proof9.log). Game runs full.
	var proof_mode := OS.get_cmdline_user_args().has("--proof")
	for g in GUESTS.slice(0, 2) if proof_mode else GUESTS: _place_guest(g)
	if not proof_mode:
		for w in WALKERS: _place_walker(w)
	for d in DOORS: _build_door(d)
	_build_landmarks()
	_place_env_models()
	_build_hud()
	if OS.get_cmdline_user_args().has("--tour"): start_tour()
	if OS.get_cmdline_user_args().has("--proof"): _proof()
	print("HubWorld: built. Districts: ", DISTRICTS.size(), " Rep: ", _career["rep"])

func _build_environment() -> void:
	var sky_mat := ProceduralSkyMaterial.new()
	sky_mat.sky_top_color = Color(0.22,0.42,0.72)
	sky_mat.sky_horizon_color = Color(0.72,0.80,0.90)
	sky_mat.ground_bottom_color = Color(0.05,0.10,0.16)
	sky_mat.ground_horizon_color = Color(0.45,0.55,0.62)
	var sky := Sky.new(); sky.sky_material = sky_mat
	var env := Environment.new()
	env.background_mode = Environment.BG_SKY; env.sky = sky
	env.ambient_light_source = Environment.AMBIENT_SOURCE_BG
	env.ambient_light_energy = 0.55
	env.tonemap_mode = Environment.TONE_MAPPER_FILMIC
	var we := WorldEnvironment.new(); we.environment = env; add_child(we)
	var sun := DirectionalLight3D.new()
	sun.rotation = Vector3(-0.9,0.35,0); sun.light_energy = 1.25
	sun.shadow_enabled = true; add_child(sun)

var _pbr_cache := {}
func _pbr(tex: String, tint: Color, uv_scale: float) -> StandardMaterial3D:
	var key := tex + str(tint) + str(uv_scale)
	if _pbr_cache.has(key): return _pbr_cache[key]
	var mat := StandardMaterial3D.new()
	mat.albedo_color = tint
	var base := "res://assets/env_pbr/" + tex
	if ResourceLoader.exists(base + "_Diffuse.jpg"):
		mat.albedo_texture = load(base + "_Diffuse.jpg")
		mat.uv1_scale = Vector3(uv_scale, uv_scale, uv_scale)
		mat.texture_filter = BaseMaterial3D.TEXTURE_FILTER_LINEAR_WITH_MIPMAPS_ANISOTROPIC
	if ResourceLoader.exists(base + "_nor_gl.jpg"):
		mat.normal_enabled = true; mat.normal_texture = load(base + "_nor_gl.jpg")
	if ResourceLoader.exists(base + "_Rough.jpg"):
		mat.roughness_texture = load(base + "_Rough.jpg"); mat.roughness = 1.0
	_pbr_cache[key] = mat
	return mat

func _tbox(size: Vector3, pos: Vector3, tex: String, tint: Color, uv_scale: float) -> MeshInstance3D:
	var mesh := BoxMesh.new(); mesh.size = size; mesh.material = _pbr(tex, tint, uv_scale)
	var mi := MeshInstance3D.new(); mi.mesh = mesh; mi.position = pos
	add_child(mi); return mi

func _box(size: Vector3, pos: Vector3, color: Color, rough := 0.95) -> MeshInstance3D:
	var mat := StandardMaterial3D.new()
	mat.albedo_color = color; mat.roughness = rough
	var mesh := BoxMesh.new(); mesh.size = size; mesh.material = mat
	var mi := MeshInstance3D.new(); mi.mesh = mesh; mi.position = pos
	add_child(mi); return mi

func _build_ground() -> void:
	_tbox(Vector3(320,1,320), Vector3(0,-0.51,0), "grass", Color(0.60,0.76,0.56), 60.0)
	_box(Vector3(1100,1,1100), Vector3(0,-1.05,0), Color(0.05,0.25,0.45), 0.25)
	_tbox(Vector3(320,0.3,26), Vector3(0,-0.2,148), "sand", Color.WHITE, 40.0) # south beach sand
	var body := StaticBody3D.new()
	var cs := CollisionShape3D.new(); var box := BoxShape3D.new()
	box.size = Vector3(320,1,320); cs.shape = box; cs.position = Vector3(0,-0.5,0)
	body.add_child(cs); add_child(body)

func _road(a: Vector2, b: Vector2) -> void:
	var d := b - a; var len := d.length()
	var mi := _tbox(Vector3(len,0.12,9), Vector3((a.x+b.x)/2,-0.02,(a.y+b.y)/2), "asphalt", Color(0.58,0.58,0.62), len/6.0)
	mi.rotation.y = -atan2(d.y,d.x)

func _build_roads() -> void:
	_road(Vector2(-105,0),Vector2(105,0)); _road(Vector2(0,-105),Vector2(0,130))
	for d in DISTRICTS:
		var p: Vector3 = d["pos"]
		if d["id"] in ["plaza","beach","snow"]: continue
		_road(Vector2(p.x,0),Vector2(p.x,p.z))

func _label(text: String, pos: Vector3, size: int, color: Color) -> void:
	var l := Label3D.new(); l.text = text; l.font_size = size
	l.pixel_size = 0.0045; l.billboard = BaseMaterial3D.BILLBOARD_ENABLED
	l.modulate = color; l.outline_size = 12
	l.outline_modulate = Color(0,0,0,0.85); l.position = pos; add_child(l)

func _floodlight(pos: Vector3) -> void:
	var pole := MeshInstance3D.new()
	var cyl := CylinderMesh.new(); cyl.top_radius = 0.12; cyl.bottom_radius = 0.16; cyl.height = 9.0
	var mat := StandardMaterial3D.new(); mat.albedo_color = Color(0.25,0.27,0.30); mat.metallic = 0.7; mat.roughness = 0.4
	cyl.material = mat; pole.mesh = cyl; pole.position = pos + Vector3(0,4.5,0); add_child(pole)
	_box(Vector3(1.6,0.5,0.3), pos + Vector3(0,9.1,0), Color(1,0.98,0.9), 0.3)

func _gate(pos: Vector3, meta: Dictionary, size := Vector3(16,4,16)) -> void:
	var area := Area3D.new(); area.name = "Zone_" + meta["id"]
	var cs := CollisionShape3D.new(); var box := BoxShape3D.new()
	box.size = size; cs.shape = box; cs.position = Vector3(0,2,0)
	area.add_child(cs); area.position = pos; area.set_meta("district", meta)
	area.body_entered.connect(_on_zone_entered.bind(area))
	area.body_exited.connect(_on_zone_exited.bind(area))
	add_child(area)

func _build_district(d: Dictionary) -> void:
	var pos: Vector3 = d["pos"]; var size: float = d["size"]
	var tex := "concrete"
	match d["id"]:
		"plaza": tex = "paving"
		"football","soccer": tex = "grass"
		"beach": tex = "sand"
		"snow": tex = "snow"
		"bmx": tex = "gravel"
	_tbox(Vector3(size+2,0.16,size+2), pos+Vector3(0,-0.07,0), tex, (d["color"] as Color).darkened(0.25).lerp(Color.WHITE,0.45), size/5.0)
	_tbox(Vector3(size,0.18,size), pos+Vector3(0,-0.06,0), tex, (d["color"] as Color).lerp(Color.WHITE,0.42), size/5.0)
	_label(d["name"]+"\n"+d["sub"], pos+Vector3(0,5.4,0), 88, Color.WHITE)
	for cx in [-1.0,1.0]:
		for cz in [-1.0,1.0]:
			_floodlight(pos+Vector3(cx*(size*0.5-1.5),0,cz*(size*0.5-1.5)))
	if d["id"] != "plaza": _gate(pos, d)

## Pulled PBR env model placement (assets/env_models, Poly Haven CC0).
## scale may be Vector3 for non-uniform (rock peak). Coast rocks mesh
## is 59x3.3x42 m with min-y -1.98, so small scales + y lift needed.
func _env(model: String, pos: Vector3, scale_v: Variant, rot_y := 0.0) -> void:
	var path := "res://assets/env_models/" + model
	if not ResourceLoader.exists(path):
		print("HubWorld: env model missing ", path); return
	var inst := (load(path) as PackedScene).instantiate() as Node3D
	inst.position = pos
	inst.scale = scale_v if scale_v is Vector3 else Vector3.ONE * float(scale_v)
	inst.rotation.y = rot_y
	var stack: Array[Node] = [inst]
	while not stack.is_empty():
		var n0: Node = stack.pop_back()
		if n0 is MeshInstance3D: (n0 as MeshInstance3D).cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		for c0 in n0.get_children(): stack.append(c0)
	if model == ENV_FENCE:
		stack = [inst]
		while not stack.is_empty():
			var cur: Node = stack.pop_back()
			if cur is MeshInstance3D:
				var mi := cur as MeshInstance3D
				for si in mi.mesh.get_surface_count():
					var m := mi.get_active_material(si)
					if m is StandardMaterial3D:
						var dm := (m as StandardMaterial3D).duplicate() as StandardMaterial3D
						dm.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA_SCISSOR
						dm.alpha_scissor_threshold = 0.35
						mi.set_surface_override_material(si, dm)
			for c in cur.get_children(): stack.append(c)
	add_child(inst)

const ENV_TREE := "island_tree_01/island_tree_01_1k.gltf"
const ENV_BENCH := "painted_wooden_bench/painted_wooden_bench_1k.gltf"
const ENV_PLANTER := "planter_box_01/planter_box_01_1k.gltf"
const ENV_FENCE := "modular_chainlink_fence/modular_chainlink_fence_1k.gltf"
const ENV_BARRIER := "concrete_road_barrier/concrete_road_barrier_1k.gltf"
const ENV_ROCKS := "coast_rocks_01/coast_rocks_01_1k.gltf"
const ENV_WHALE := "bronze_whale_statue/bronze_whale_statue_1k.gltf"

func _build_door(d: Dictionary) -> void:
	# Real gate furniture instead of the old flat blue wall slab that
	# filled the spawn foreground: barriers + planters flank the
	# opening, fence panel behind, sign above.
	var p: Vector3 = d["pos"]
	_env(ENV_BARRIER, p+Vector3(-2.6,0,1.2), 1.4, 0.0)
	_env(ENV_BARRIER, p+Vector3(2.6,0,1.2), 1.4, 0.0)
	_env(ENV_PLANTER, p+Vector3(-2.6,0,-0.6), 1.6, 0.0)
	_env(ENV_PLANTER, p+Vector3(2.6,0,-0.6), 1.6, 0.0)
	_label(d["name"], p+Vector3(0,4.2,0), 80, Color(0.9,0.95,1.0))
	_gate(p, d, Vector3(7,4,7))

func _build_landmarks() -> void:
	# Snow peak: real coast-rock massif (stretched tall) + second
	# shoulder + trees, replacing the white procedural pyramid cone.
	_env(ENV_ROCKS, Vector3(0,12.5,-148), Vector3(0.7,7.0,0.7), 0.4)
	_env(ENV_ROCKS, Vector3(-26,4.6,-140), Vector3(0.4,2.6,0.4), 2.2)
	_env(ENV_ROCKS, Vector3(27,3.8,-142), Vector3(0.35,2.1,0.35), 4.0)
	_env(ENV_TREE, Vector3(-14,0,-128), 1.1, 0.7)
	_env(ENV_TREE, Vector3(15,0,-126), 0.9, 2.4)
	# Plaza centrepiece: bronze whale statue on a concrete PBR plinth
	# ringed with planters, replacing the torus + blue box "pool".
	var plinth := MeshInstance3D.new()
	var cyl := CylinderMesh.new(); cyl.top_radius = 3.4; cyl.bottom_radius = 3.8; cyl.height = 0.55
	cyl.material = _pbr("concrete", Color.WHITE, 3.0)
	plinth.mesh = cyl; plinth.position = Vector3(0,0.28,0); add_child(plinth)
	_env(ENV_WHALE, Vector3(0,0.55,0), 2.0, 2.2)
	for a in range(6):
		var ang := TAU * float(a) / 6.0
		_env(ENV_PLANTER, Vector3(sin(ang)*4.6,0,cos(ang)*4.6), 1.5, ang)

func _find_skeleton(n: Node) -> Skeleton3D:
	var best: Skeleton3D = null
	var stack: Array[Node] = [n]
	while not stack.is_empty():
		var cur: Node = stack.pop_back()
		if cur is Skeleton3D:
			var s := cur as Skeleton3D
			if s.find_bone("pelvis") != -1: return s
			if best == null or s.get_bone_count() > best.get_bone_count(): best = s
		for c in cur.get_children(): stack.append(c)
	return best

func _own_ap(inst: Node) -> AnimationPlayer:
	var stack: Array[Node] = [inst]
	while not stack.is_empty():
		var cur: Node = stack.pop_back()
		if cur is AnimationPlayer: return cur
		for c in cur.get_children(): stack.append(c)
	return null

## ARM FIX (2026-12-11, user verdict: arms twisted/pulled into body).
## Root cause, measured on eirie_baked.glb vs UAL1_Standard.glb FK:
## the baked clips carry the UAL T-pose->pose rotation delta applied
## on top of the Genesis A-pose rest (upper arm already 49.5 deg
## below horizontal at rest), so every clip overshoots by exactly
## that 49.5 deg and the arms cross into/through the torso
## (idle lHand x=-0.11, i.e. on the right side; L/R names are NOT
## swapped). Undo the double-applied A-pose drop with a constant
## parent-space correction on the shoulder-bend tracks of every
## baked clip: +49.5 deg about the parent (collar) local X axis,
## same sign both sides because the right collar's local X is
## mirrored (verified headless: idle hands go from x=-0.12/+0.14
## crossed through the torso to x=+0.26/-0.21 at her sides).
## Constant because the error is constant (49.5 deg in
## idle/walk/sprint/talking/dance/punch alike).
## Proper long-term fix is a re-bake with rest-pose compensation;
## this keeps the hub correct for every baked girl meanwhile.
const ARM_FIX_DEG := 49.5
static var _arm_fixed: Dictionary = {}
func _fix_arm_tracks(ap: AnimationPlayer) -> void:
	if ap == null: return
	for lib_name in ap.get_animation_library_list():
		var lib := ap.get_animation_library(lib_name)
		for anim_name in lib.get_animation_list():
			var anim := lib.get_animation(anim_name)
			if _arm_fixed.has(anim.get_instance_id()): continue
			_arm_fixed[anim.get_instance_id()] = true
			for t in anim.get_track_count():
				if anim.track_get_type(t) != Animation.TYPE_ROTATION_3D: continue
				var path := String(anim.track_get_path(t))
				if not (path.ends_with(":lShldrBend") or path.ends_with(":rShldrBend")): continue
				var corr := Quaternion(Vector3.RIGHT, deg_to_rad(ARM_FIX_DEG))
				for k in anim.track_get_key_count(t):
					anim.track_set_key_value(t, k, corr * (anim.track_get_key_value(t, k) as Quaternion))

func _play(inst: Node, clip: String) -> AnimationPlayer:
	var ap := _own_ap(inst)
	_fix_arm_tracks(ap)
	if ap and ap.has_animation(clip):
		var a := ap.get_animation(clip); a.loop_mode = Animation.LOOP_LINEAR
		ap.play(clip); return ap
	ap = _wire_anim(inst, [clip])
	if ap: ap.play("ual1/" + clip)
	return ap

func _wire_anim(inst: Node, clips: Array) -> AnimationPlayer:
	var skel := _find_skeleton(inst)
	if skel == null: return null
	for b in ["pelvis","spine_01","Head","upperarm_l","thigh_l"]:
		if skel.find_bone(b) == -1: return null
	var lib := UAL1_LIBRARY.duplicate(true) as AnimationLibrary
	var ap := AnimationPlayer.new(); ap.name = "AnimPlayer"; inst.add_child(ap)
	ap.root_node = ap.get_path_to(skel.get_parent())
	ap.add_animation_library("ual1", lib)
	for clip in clips:
		if lib.has_animation(clip): lib.get_animation(clip).loop_mode = Animation.LOOP_LINEAR
	return ap

func _build_player() -> void:
	_player = CharacterBody3D.new(); _player.name = "Player"
	var cs := CollisionShape3D.new(); var cap := CapsuleShape3D.new()
	cap.radius = 0.35; cap.height = 1.7; cs.shape = cap; cs.position = Vector3(0,0.85,0)
	_player.add_child(cs); _player.position = Vector3(0,0.1,9); _player.floor_snap_length = 0.4
	add_child(_player)
	var model := (load(PLAYER_MODEL) as PackedScene).instantiate() as Node3D
	_player.add_child(model)
	AuthoredMorphsLib.apply_for_path(model, PLAYER_MODEL)
	_player_ap = _play(model, "Idle")
	_anim_walk = "Walk"; _anim_run = "Sprint"
	print("HubWorld: player anim ", _player_ap != null, " clip=", _player_ap.current_animation if _player_ap else "none")
	_cam_rig = Node3D.new(); _cam_rig.name = "CamRig"; add_child(_cam_rig)
	var cam := Camera3D.new(); cam.position = Vector3(0,4.2,9.5)
	cam.rotation = Vector3(-0.35,0,0); cam.fov = 55.0
	_cam_rig.add_child(cam); _cam_rig.position = _player.position

func _place_guest(g: Dictionary) -> void:
	if not ResourceLoader.exists(g["path"]): return
	var inst := (load(g["path"]) as PackedScene).instantiate() as Node3D
	AuthoredMorphsLib.apply_for_path(inst, String(g["path"]))
	inst.position = g["pos"]; inst.rotation.y = g["face"]; add_child(inst)
	var ap := _play(inst, g["clip"])
	if ap: ap.advance(randf()*2.0)
	print("HubWorld: guest ", g["path"], " clip=", g["clip"], " playing=", ap != null)

var _walkers: Array = []
func _place_env_models() -> void:
	# Plaza dressing
	_env(ENV_TREE, Vector3(-16,0,-12), 1.0, 0.4)
	_env(ENV_TREE, Vector3(18,0,-16), 0.8, 2.1)
	_env(ENV_BENCH, Vector3(-6,0,7), 1.4, 3.14)
	_env(ENV_BENCH, Vector3(6,0,7), 1.4, 3.14)
	_env(ENV_BENCH, Vector3(-7,0,-7), 1.4, 0.6)
	_env(ENV_BENCH, Vector3(7,0,-7), 1.4, -0.6)
	_env(ENV_PLANTER, Vector3(-10,0,-6), 1.6, 0.0)
	_env(ENV_PLANTER, Vector3(10,0,-6), 1.6, 0.0)
	# Per-district real props so lots read as places, not pads+signs:
	# fenced courts/fields, barrier-lined skate/BMX/gym, beach rocks.
	for d in DISTRICTS:
		var p: Vector3 = d["pos"]; var half: float = float(d["size"]) * 0.5 - 2.0
		match d["id"]:
			"football","soccer","basketball","tennis_golf","baseball":
				for fx in [-0.45, 0.45]:
					_env(ENV_FENCE, p+Vector3(fx*half*1.4,0.95,-half), 1.3, 0.0)
				_env(ENV_BENCH, p+Vector3(-half+2,0,0), 1.4, 1.57)
				_env(ENV_TREE, p+Vector3(-half,0,half), 0.9, 0.5)
			"gym","arena","mascot","skate","bmx","pool":
				for fx in [-0.5, 0.5]:
					_env(ENV_BARRIER, p+Vector3(fx*half*1.6,0,-half), 1.5, 0.0)
				_env(ENV_FENCE, p+Vector3(-half,0.95,0), 1.3, 1.57)
				_env(ENV_PLANTER, p+Vector3(-half+2,0,half-2), 1.6, 0.0)
			"beach":
				_env(ENV_ROCKS, p+Vector3(-24,0.35,14), 0.18, 0.7)
				_env(ENV_ROCKS, p+Vector3(26,0.3,16), 0.14, 2.4)
				_env(ENV_TREE, p+Vector3(-14,0,-6), 1.0, 0.3)
				_env(ENV_TREE, p+Vector3(14,0,-8), 0.9, 1.8)
				_env(ENV_BENCH, p+Vector3(0,0,-4), 1.4, 3.14)
			"snow":
				_env(ENV_ROCKS, p+Vector3(-16,0.5,8), Vector3(0.2,1.2,0.2), 1.3)
				_env(ENV_ROCKS, p+Vector3(17,0.4,6), Vector3(0.16,0.9,0.16), 3.1)
				_env(ENV_TREE, p+Vector3(-10,0,14), 1.0, 0.9)
				_env(ENV_TREE, p+Vector3(11,0,15), 0.9, 2.2)
	print("HubWorld: env models placed")

func _place_walker(w: Dictionary) -> void:
	if not ResourceLoader.exists(w["path"]): return
	var inst := (load(w["path"]) as PackedScene).instantiate() as Node3D
	AuthoredMorphsLib.apply_for_path(inst, String(w["path"]))
	inst.position = w["a"]; add_child(inst)
	var ap := _play(inst, "Walk")
	_walkers.append({"node":inst,"a":w["a"],"b":w["b"],"t":randf(),"dir":1.0,"ap":ap})
	print("HubWorld: walker ", w["path"], " playing=", ap != null)

func _build_hud() -> void:
	var layer := CanvasLayer.new(); layer.name = "HUD"; add_child(layer)
	var font: Font = null
	if ResourceLoader.exists("res://addons/phantom_camera/fonts/Nunito-Regular.ttf"):
		font = load("res://addons/phantom_camera/fonts/Nunito-Regular.ttf")
	var panel := PanelContainer.new(); panel.position = Vector2(16,16)
	var sb := StyleBoxFlat.new(); sb.bg_color = Color(0.03,0.03,0.05,0.82)
	sb.set_corner_radius_all(8); sb.set_content_margin_all(12)
	panel.add_theme_stylebox_override("panel", sb); layer.add_child(panel)
	var vbox := VBoxContainer.new(); panel.add_child(vbox)
	var title := Label.new(); title.text = "XXXSL - HUB WORLD"
	title.add_theme_font_size_override("font_size",26)
	if font: title.add_theme_font_override("font",font)
	vbox.add_child(title)
	_hud_rep = Label.new(); _hud_rep.add_theme_font_size_override("font_size",18)
	if font: _hud_rep.add_theme_font_override("font",font)
	vbox.add_child(_hud_rep)
	_hud_district = Label.new(); _hud_district.text = "Central Plaza"
	_hud_district.add_theme_font_size_override("font_size",18)
	if font: _hud_district.add_theme_font_override("font",font)
	vbox.add_child(_hud_district); _refresh_rep()
	_hud_prompt_panel = PanelContainer.new()
	_hud_prompt_panel.set_anchors_preset(Control.PRESET_CENTER_BOTTOM)
	_hud_prompt_panel.position = Vector2(-300,-96); _hud_prompt_panel.size = Vector2(600,52)
	var sb2 := StyleBoxFlat.new(); sb2.bg_color = Color(0.03,0.03,0.05,0.85)
	sb2.set_corner_radius_all(8); sb2.set_content_margin_all(10)
	_hud_prompt_panel.add_theme_stylebox_override("panel",sb2)
	_hud_prompt = Label.new(); _hud_prompt.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_hud_prompt.add_theme_font_size_override("font_size",20)
	if font: _hud_prompt.add_theme_font_override("font",font)
	_hud_prompt_panel.add_child(_hud_prompt); _hud_prompt_panel.visible = false
	layer.add_child(_hud_prompt_panel)
	_hud_toast = Label.new(); _hud_toast.set_anchors_preset(Control.PRESET_CENTER_TOP)
	_hud_toast.position = Vector2(-300,90); _hud_toast.size = Vector2(600,40)
	_hud_toast.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_hud_toast.add_theme_font_size_override("font_size",24)
	_hud_toast.modulate = Color(1,0.9,0.4,0)
	if font: _hud_toast.add_theme_font_override("font",font)
	layer.add_child(_hud_toast)

func _refresh_rep() -> void:
	if _hud_rep: _hud_rep.text = "Island Rep: %d" % int(_career["rep"])

func _toast(msg: String) -> void:
	_hud_toast.text = msg; _hud_toast.modulate = Color(1,0.9,0.4,1); _toast_t = 2.6
	print("HubWorld: ", msg)

func _load_career() -> void:
	if FileAccess.file_exists(SAVE_PATH):
		var parsed: Variant = JSON.parse_string(FileAccess.get_file_as_string(SAVE_PATH))
		if parsed is Dictionary:
			_career = parsed
			if not _career.has("visited"): _career["visited"] = {}

func _save_career() -> void:
	var f := FileAccess.open(SAVE_PATH, FileAccess.WRITE)
	if f: f.store_string(JSON.stringify(_career)); f.close()

func _on_zone_entered(body: Node3D, area: Area3D) -> void:
	if body != _player: return
	var d: Dictionary = area.get_meta("district"); _zone = d
	_hud_district.text = String(d["name"]).capitalize()
	_hud_prompt.text = d["prompt"]; _hud_prompt_panel.visible = d["prompt"] != ""
	var visited: Dictionary = _career["visited"]
	if not visited.has(d["id"]):
		visited[d["id"]] = true; _career["rep"] = int(_career["rep"]) + 10
		_save_career(); _refresh_rep()
		_toast("+10 Island Rep - %s discovered" % String(d["name"]).capitalize())

func _on_zone_exited(body: Node3D, _area: Area3D) -> void:
	if body != _player: return
	_zone = {}; _hud_prompt_panel.visible = false; _hud_district.text = "Hub World"

func _unhandled_input(event: InputEvent) -> void:
	if event is InputEventKey and event.pressed and not event.echo:
		var k := (event as InputEventKey).keycode
		if k == KEY_E or k == KEY_ENTER or k == KEY_KP_ENTER: _try_interact()

func _try_interact() -> void:
	if _zone.is_empty(): return
	var target: String = _zone.get("target","")
	if target == "": return
	print("HubWorld: gate -> ", target, " (", _zone["id"], ")")
	get_tree().change_scene_to_file(target)

func _physics_process(delta: float) -> void:
	var input_dir := Vector3.ZERO
	if _tour: input_dir = _tour_dir
	else:
		var v := Input.get_vector("p1_left","p1_right","p1_up","p1_down")
		input_dir = Vector3(v.x,0,v.y)
	var running := Input.is_physical_key_pressed(KEY_SHIFT) or _tour
	var speed := 11.0 if (running and input_dir != Vector3.ZERO) else 5.2
	var vel := _player.velocity
	if input_dir != Vector3.ZERO:
		var dir := input_dir.normalized()
		vel.x = dir.x*speed; vel.z = dir.z*speed
		_player.rotation.y = lerp_angle(_player.rotation.y, atan2(dir.x,dir.z), 1.0-pow(0.0001,delta))
	else:
		vel.x = move_toward(vel.x,0.0,speed); vel.z = move_toward(vel.z,0.0,speed)
	vel.y = -22.0*delta if not _player.is_on_floor() else -0.5
	_player.velocity = vel; _player.move_and_slide()
	if _player_ap:
		var want := "Idle"
		if input_dir != Vector3.ZERO: want = _anim_run if (running and _anim_run != "") else _anim_walk
		if want != "" and _player_ap.current_animation != want: _player_ap.play(want)
	if not _cam_free:
		_cam_yaw = lerp_angle(_cam_yaw, _player.rotation.y, 1.0-pow(0.001,delta))
		_cam_rig.position = _player.position; _cam_rig.rotation.y = _cam_yaw

func _process(delta: float) -> void:
	if _toast_t > 0.0:
		_toast_t -= delta
		if _toast_t <= 0.0: _hud_toast.modulate.a = 0.0
	for wk in _walkers:
		wk["t"] = float(wk["t"]) + delta * 0.045 * float(wk["dir"])
		if float(wk["t"]) > 1.0: wk["t"] = 1.0; wk["dir"] = -1.0
		if float(wk["t"]) < 0.0: wk["t"] = 0.0; wk["dir"] = 1.0
		var node := wk["node"] as Node3D
		var a: Vector3 = wk["a"]; var b: Vector3 = wk["b"]
		node.position = a.lerp(b, float(wk["t"]))
		var d := (b - a) * float(wk["dir"])
		node.rotation.y = atan2(d.x, d.z)
	if _tour: _tour_process(delta)

func _proof_cam(pos: Vector3, look: Vector3) -> void:
	_cam_free = true
	_cam_rig.position = Vector3.ZERO; _cam_rig.rotation = Vector3.ZERO
	var cam := _cam_rig.get_child(0) as Camera3D
	cam.position = pos; cam.look_at(look, Vector3.UP)

func _proof() -> void:
	await get_tree().create_timer(1.5).timeout
	_save_shot("hubworld_pbr_idle")
	await get_tree().create_timer(0.4).timeout
	# Close-up: player idle, front (arm-fix proof)
	_player.position = Vector3(0,0.1,6); _player.rotation.y = 0.0
	_proof_cam(Vector3(0,1.35,9.4), Vector3(0,1.05,6))
	await get_tree().create_timer(0.7).timeout
	_save_shot("hubfix_player_idle_close")
	await get_tree().create_timer(0.4).timeout
	# Close-up: guest arzu Idle_Talking, front three-quarter
	_proof_cam(Vector3(-3.2,1.4,0.4), Vector3(-4.5,1.0,-3))
	await get_tree().create_timer(0.7).timeout
	_save_shot("hubfix_guest_talking_close")
	await get_tree().create_timer(0.4).timeout
	# Walk: restore follow cam, player walks north past guests
	_cam_free = false
	var cam := _cam_rig.get_child(0) as Camera3D
	cam.position = Vector3(0,4.2,9.5); cam.rotation = Vector3(-0.35,0,0)
	_player.position = Vector3(0,0.1,9); _player.rotation.y = PI; _cam_yaw = PI
	_tour = true; _tour_dir = Vector3(0,0,-1)
	await get_tree().create_timer(2.2).timeout
	_save_shot("hubworld_pbr_walk")
	_tour_dir = Vector3.ZERO; _tour = false
	await get_tree().create_timer(0.4).timeout
	# Close-up: player walk cycle frozen front three-quarter
	_player.position = Vector3(2.5,0.1,6); _player.rotation.y = 0.4
	_player_ap.play("Walk"); _player_ap.advance(0.45); _player_ap.pause()
	_proof_cam(Vector3(3.9,1.35,9.2), Vector3(2.5,1.0,6))
	await get_tree().create_timer(0.5).timeout
	_save_shot("hubfix_player_walk_close")
	await get_tree().create_timer(0.4).timeout
	# Wide hub from raised south-east: districts + structures
	_proof_cam(Vector3(38,26,52), Vector3(0,0,-20))
	await get_tree().create_timer(0.7).timeout
	_save_shot("hubfix_hub_wide")
	await get_tree().create_timer(0.4).timeout
	print("HubWorld: PROOF DONE player_clip=", _player_ap.current_animation if _player_ap else "none")
	get_tree().quit()

func start_tour() -> void:
	_tour = true; _tour_step = 0; _tour_wait = 1.2
	print("HubWorld: tour started")

func _tour_process(delta: float) -> void:
	var steps := [
		{"wait":0.0,"shot":"hubworld_pbr_idle"},
		{"go":Vector3(0,0,-6),"shot":"hubworld_pbr_walk"},
		{"go":Vector3(45,0,79),"shot":"hubworld_basketball"},
		{"go":Vector3(0,0,109),"shot":"hubworld_beach"},
		{"go":Vector3(-79,0,-10),"shot":"hubworld_gym"},
		{"go":Vector3(0,0,-95),"shot":"hubworld_snow_view"},
		{"go":Vector3(79,0,0),"shot":"hubworld_football"},
		{"go":Vector3(85,0,0),"enter":true},
	]
	if _tour_step < 0 or _tour_step >= steps.size():
		_tour_dir = Vector3.ZERO; return
	if _tour_wait > 0.0:
		_tour_wait -= delta; _tour_dir = Vector3.ZERO; return
	var step: Dictionary = steps[_tour_step]
	if step.has("go"):
		var to: Vector3 = step["go"]
		var flat := Vector3(to.x-_player.position.x,0,to.z-_player.position.z)
		if flat.length() > 1.6: _tour_dir = flat.normalized(); return
		_tour_dir = Vector3.ZERO
	if step.has("shot"): _save_shot(step["shot"])
	if step.has("enter"):
		_tour = false; print("HubWorld: tour at football gate; entering")
		_try_interact(); return
	_tour_step += 1; _tour_wait = 1.4

func _save_shot(name_: String) -> void:
	await RenderingServer.frame_post_draw
	var img := get_viewport().get_texture().get_image()
	var path := "res://screenshots/" + name_ + ".png"
	print("HubWorld: shot ", path, " err=", img.save_png(path), " size=", img.get_size())
