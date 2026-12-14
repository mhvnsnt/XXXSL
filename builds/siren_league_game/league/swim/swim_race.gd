extends Node3D
## SWIM RACES — the Pool Complex race (PULL-AND-WIRE #9).
##
## Pull-first: the water is NOT built here. Every swimmer's root is a
## BoundedBuoyancyBody from the wired Bounded Buoyancy addon
## (addons/bounded_buoyancy/, proven by modules/swimming/swim_test.gd,
## 4/4 PASS) floating on the addon's plain water_level = 0 fallback
## plane. This file is presentation/race glue only — the GAP_AUDIT_V2
## verified no pull ships race presentation: pool + lane markings,
## the countdown, stat-scaled propulsion, finish detection and the
## results board.
##
## Swimmers: girls in LeagueData roster order who have BOTH an
## in-game GLB (MODEL_BY_GIRL below) and a LeagueData stat line. Her
## model goes on the buoyancy body the way team_battle puts a girl on
## her root (_make_body/_assign_body: model instance + billboard name
## label). A girl whose GLB is missing or fails to load gets a
## LABELED CAPSULE instead — named in the scene and in the printout,
## never silent. Her swim animation is the shelf's UAL Swim_Idle_Loop,
## played the island's proven way (island.gd _wire_anim): an
## AnimationPlayer rooted at her skeleton's parent, driving the
## shared UAL1 library's Swim_Idle clip (menu_preview.gd's pose table
## names the same clip for its Swim / Pool pose).
##
## Propulsion is honest physics: a forward FORCE on the buoyancy
## body (apply_central_force), never a position teleport. The force
## drives her toward a target speed scaled by her LeagueData "Speed"
## stat — stats.json carries no swim-specific stat (keys are Mass,
## Power, Speed, Agility, Tackle, Grapple, BreakTackle), so Speed is
## the swim-relevant stat, the same one team_battle's _speed_of reads.
## A soft spring force holds her to her lane centre; the buoyancy
## addon owns floating, drag and righting.

const BB_BODY := preload("res://addons/bounded_buoyancy/bounded_buoyancy_body.gd")
const UAL1_LIBRARY: AnimationLibrary = preload("res://modules/fighter3d/assets/animations/UAL1_Standard.glb")
# The shelf clip is Swim_Idle_Loop (anim_shelf/quaternius_ual/); in
# the shared UAL1 library it plays as "Swim_Idle" (menu_preview.gd).
const SWIM_CLIPS := ["Swim_Idle", "Swim_Idle_Loop"]

# Girl name -> her in-game GLB (res://models/*.glb). Girls not listed
# here (or whose file is gone) race as labeled capsules.
const MODEL_BY_GIRL := {
	"Tifa Lockhart": "res://models/tifa.glb",
	"Laura Matsuda": "res://models/laura_matsuda.glb",
	"Bayonetta": "res://models/bayonetta.glb",
	"Menat": "res://models/menat.glb",
	"Master Raven": "res://models/master_raven.glb",
	"Marisa": "res://models/marisa.glb",
	"Karlach": "res://models/karlach.glb",
	"Mileena": "res://models/mileena.glb",
	"Malevola": "res://models/malevola.glb",
	"Cammy": "res://models/cammy.glb",
	"Hsien-Ko": "res://models/hsien_ko.glb",
	"Thrud": "res://models/thrud.glb",
	# Day of the Dead Baker REMOVED-LOW-QUALITY by boss order 2026-12-14
	# (too low poly). Do not re-add. Replacement: Shadowheart (prep).
}
# Used only when LeagueData has no roster/stat lines at all.
const DEFAULT_SWIMMERS := ["Tifa Lockhart", "Laura Matsuda", "Bayonetta", "Menat"]
const LANE_COLORS := [
	Color(0.90, 0.25, 0.25), Color(0.25, 0.55, 0.95),
	Color(0.95, 0.80, 0.25), Color(0.35, 0.85, 0.45),
	Color(0.75, 0.45, 0.95), Color(0.95, 0.55, 0.25),
	Color(0.30, 0.85, 0.85), Color(0.90, 0.45, 0.65),
]
const LANE_WIDTH := 2.2
const WATER_LEVEL := 0.0
const POOL_FLOOR_Y := -1.6
const SWIMMER_DENSITY := 500.0 # half of water: floats at the surface (swim_test's floater)
const DRIVE_GAIN := 3.0 # 1/s: force pulls her toward her target speed
const MAX_DRIVE_ACCEL := 9.0 # m/s^2 cap on the propulsion force
const LANE_SPRING := 2.0 # 1/s^2 per metre off her lane centre
const LANE_DAMP := 1.5 # 1/s against sideways drift

@export var swimmer_count := 4
@export var race_length := 25.0 # metres, start wall to finish line
@export var countdown_time := 3.0
@export var auto_start := true

signal race_finished(results: Array)

var phase := "idle" # idle | countdown | racing | finished
var race_time := 0.0
var swimmers: Array = [] # {name, lane, body, speed_stat, target_speed, finished, time}
var _results: Array = [] # finish order: {place, name, lane, time}
var _count_t := 0.0
var _last_count := -1
var _model_cache := {}

var _camera: Camera3D
var _hud: Dictionary = {}
var _referee: LeagueReferee
var _ref: Dictionary = {} # {root, arm (pivot)} — LeagueReferee.build_official
var _ref_arm_t := 0.0

# ---------------------------------------------------------------- setup

func _ready() -> void:
	_build_world()
	_build_pool()
	_build_official()
	_build_swimmers()
	_build_hud()
	if auto_start:
		start_race()

## The field, in LeagueData roster order: the first swimmer_count
## girls who have both a GLB in MODEL_BY_GIRL and a stat line. Falls
## back to DEFAULT_SWIMMERS when LeagueData carries neither.
func pick_swimmers() -> Array:
	var picked: Array = []
	var ld = get_node_or_null("/root/LeagueData")
	if ld != null:
		for row in ld.roster:
			if picked.size() >= swimmer_count:
				break
			if not (row is Dictionary):
				continue
			var girl := String(row.get("girl", ""))
			if MODEL_BY_GIRL.has(girl) and not (ld.stats.get(girl, {}) as Dictionary).is_empty():
				picked.append(girl)
	if picked.is_empty():
		picked = DEFAULT_SWIMMERS.slice(0, mini(swimmer_count, DEFAULT_SWIMMERS.size()))
	return picked

func _speed_stat(girl_name: String) -> float:
	var ld = get_node_or_null("/root/LeagueData")
	if ld != null:
		return float((ld.stats.get(girl_name, {}) as Dictionary).get("Speed", 70))
	return 70.0

## Her target swim speed (m/s) from her Speed stat — the same shape
## as team_battle's _speed_of, gentler: water drag does the rest.
func _target_speed(speed_stat: float) -> float:
	return 0.9 + speed_stat * 0.022

func start_race() -> void:
	_results.clear()
	race_time = 0.0
	for s in swimmers:
		s["finished"] = false
		s["time"] = 0.0
	_count_t = countdown_time
	_last_count = -1
	phase = "countdown" if countdown_time > 0.0 else "racing"
	if phase == "racing":
		_banner("GO!")
	_ref_call(_referee.call_for_swim_start(swimmers.size(), race_length))
	print("[SwimRace] race start — %d swimmers, %.0f m" % [swimmers.size(), race_length])

func is_finished() -> bool:
	return phase == "finished"

## Finish order: [{place, name, lane, time}], fastest first.
func results() -> Array:
	return _results.duplicate()

# ---------------------------------------------------------------- world

func _build_world() -> void:
	var sky_mat := ProceduralSkyMaterial.new()
	sky_mat.sky_top_color = Color(0.10, 0.16, 0.35)
	sky_mat.sky_horizon_color = Color(0.45, 0.42, 0.40)
	sky_mat.ground_bottom_color = Color(0.03, 0.04, 0.03)
	sky_mat.ground_horizon_color = Color(0.30, 0.30, 0.28)
	var sky := Sky.new()
	sky.sky_material = sky_mat
	var env := Environment.new()
	env.background_mode = Environment.BG_SKY
	env.sky = sky
	env.ambient_light_source = Environment.AMBIENT_SOURCE_SKY
	env.tonemap_mode = Environment.TONE_MAPPER_ACES
	var we := WorldEnvironment.new()
	we.environment = env
	add_child(we)
	var sun := DirectionalLight3D.new()
	sun.rotation = Vector3(-0.9, 0.35, 0)
	sun.shadow_enabled = true
	add_child(sun)
	_camera = Camera3D.new()
	_camera.position = Vector3(0, 7.0, race_length * 0.5 + 9.0)
	_camera.fov = 55.0
	add_child(_camera)
	_camera.look_at(Vector3(0, 0.0, -2.0), Vector3.UP)

func _box(size: Vector3, pos: Vector3, mat: Material, parent: Node) -> MeshInstance3D:
	var mi := MeshInstance3D.new()
	var box := BoxMesh.new()
	box.size = size
	box.material = mat
	mi.mesh = box
	mi.position = pos
	parent.add_child(mi)
	return mi

func _mat(color: Color, rough := 0.9) -> StandardMaterial3D:
	var m := StandardMaterial3D.new()
	m.albedo_color = color
	m.roughness = rough
	return m

func _build_pool() -> void:
	var width := swimmer_count * LANE_WIDTH
	var depth := race_length + 6.0
	# Pool shell: floor + deck, with a static body so nothing falls
	# through the floor (the buoyancy bodies float long before it).
	var shell := StaticBody3D.new()
	shell.name = "PoolShell"
	add_child(shell)
	var floor_shape := CollisionShape3D.new()
	var floor_box := BoxShape3D.new()
	floor_box.size = Vector3(width + 4.0, 0.2, depth + 4.0)
	floor_shape.shape = floor_box
	floor_shape.position = Vector3(0, POOL_FLOOR_Y - 0.1, 0)
	shell.add_child(floor_shape)
	for side in [-1.0, 1.0]:
		var wall_shape := CollisionShape3D.new()
		var wall_box := BoxShape3D.new()
		wall_box.size = Vector3(0.2, 3.0, depth + 4.0)
		wall_shape.shape = wall_box
		wall_shape.position = Vector3(side * (width * 0.5 + 0.1), 0.0, 0)
		shell.add_child(wall_shape)
	var floor_mat := _mat(Color(0.05, 0.25, 0.45))
	_box(Vector3(width + 4.0, 0.1, depth + 4.0), Vector3(0, POOL_FLOOR_Y - 0.05, 0), floor_mat, self)
	var deck_mat := _mat(Color(0.55, 0.58, 0.60))
	_box(Vector3(width + 6.0, 0.1, depth + 8.0), Vector3(0, POOL_FLOOR_Y - 0.16, 0), deck_mat, self)
	# Water surface: one translucent sheet at the addon's water level.
	var water_mat := _mat(Color(0.15, 0.45, 0.75, 0.45), 0.25)
	water_mat.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	var water := MeshInstance3D.new()
	var wplane := PlaneMesh.new()
	wplane.size = Vector2(width, depth)
	wplane.material = water_mat
	water.mesh = wplane
	water.position = Vector3(0, WATER_LEVEL, 0)
	add_child(water)
	# Lane markings: a white line on the pool floor under each lane
	# centre, a floating rope on each lane boundary, and the finish
	# line across every lane at FINISH_Z.
	var line_mat := _mat(Color(0.92, 0.92, 0.92))
	for lane in swimmer_count:
		_box(Vector3(0.18, 0.02, race_length), Vector3(_lane_x(lane), POOL_FLOOR_Y + 0.06, 0), line_mat, self)
	for b in swimmer_count + 1:
		var rope_mat := _mat(LANE_COLORS[b % LANE_COLORS.size()])
		_box(Vector3(0.09, 0.09, race_length), Vector3(_lane_x(0) - LANE_WIDTH * 0.5 + b * LANE_WIDTH, 0.03, 0), rope_mat, self)
	var finish_mat := _mat(Color(0.95, 0.20, 0.20))
	finish_mat.emission_enabled = true
	finish_mat.emission = Color(0.95, 0.20, 0.20)
	finish_mat.emission_energy_multiplier = 0.4
	_box(Vector3(width, 0.04, 0.3), Vector3(0, POOL_FLOOR_Y + 0.07, finish_z()), finish_mat, self)
	_box(Vector3(width, 0.05, 0.12), Vector3(0, 0.04, finish_z()), finish_mat, self)

# ---------------------------------------------------------------- starter

## The starter/official (pull-and-wire #8 extension): the same
## LeagueReferee who works Route Battle and the fight stage, here
## on a starter's block at the start wall. She PRESENTS the race —
## the countdown numbers, finish detection and times stay the
## race's own; her call book (league/systems/referee.gd) only names
## them on the REF: line while she raises her arm. Her figure is
## LeagueReferee.build_official(), the shared striped build.
func _build_official() -> void:
	_referee = LeagueReferee.new()
	# Starter's block: a plinth at the start wall whose top sits
	# just above the water, centred behind the lanes.
	var block_mat := _mat(Color(0.85, 0.85, 0.88))
	_box(Vector3(1.4, 1.85, 1.1), Vector3(0, POOL_FLOOR_Y + 0.925, start_z() + 1.6), block_mat, self)
	_ref = LeagueReferee.build_official()
	var root := _ref["root"] as Node3D
	root.position = Vector3(0, POOL_FLOOR_Y + 1.85, start_z() + 1.6)
	root.rotation.y = PI # face down the pool, toward the finish
	add_child(root)

func _ref_call(text: String) -> void:
	if text == "" or not _hud.has("ref"):
		return
	# Subtitles setting (#24): arm raise still happens; text is gated.
	(_hud["ref"] as Label).text = ("REF: " + text) if Settings.subtitles else ""
	_ref_arm_t = 1.6

func _lane_x(lane: int) -> float:
	return (float(lane) - float(swimmer_count - 1) * 0.5) * LANE_WIDTH

func start_z() -> float:
	return race_length * 0.5

func finish_z() -> float:
	return -race_length * 0.5

# ---------------------------------------------------------------- swimmers

func _build_swimmers() -> void:
	var names := pick_swimmers()
	for lane in names.size():
		var girl := String(names[lane])
		var body: RigidBody3D = BB_BODY.new()
		body.name = "Swimmer%d_%s" % [lane + 1, girl.replace(" ", "_")]
		body.density = SWIMMER_DENSITY
		body.water_level = WATER_LEVEL
		body.water_density = 1000.0
		# Lanes stay lanes: no rolling or yawing out of them; bobbing
		# and the addon's righting moment still run free.
		body.axis_lock_angular_x = true
		body.axis_lock_angular_y = true
		body.axis_lock_angular_z = true
		var shape := CollisionShape3D.new()
		var capsule := CapsuleShape3D.new()
		capsule.radius = 0.35
		capsule.height = 1.7
		shape.shape = capsule
		body.add_child(shape)
		body.position = Vector3(_lane_x(lane), 0.1, start_z())
		add_child(body)
		var has_model := _assign_model(body, girl, lane)
		var speed := _speed_stat(girl)
		swimmers.append({
			"name": girl, "lane": lane, "body": body,
			"speed_stat": speed, "target_speed": _target_speed(speed),
			"finished": false, "time": 0.0, "has_model": has_model,
		})
		print("[SwimRace] lane %d: %s — %s, Speed %d, target %.2f m/s" % [
			lane + 1, girl, "model " + String(MODEL_BY_GIRL.get(girl, "")) if has_model else "LABELED CAPSULE (no GLB)",
			int(speed), _target_speed(speed)])

## Put her GLB on the body (team_battle's _assign_body pattern) and
## start her swim clip; returns false when she races as a capsule.
func _assign_model(body: RigidBody3D, girl: String, lane: int) -> bool:
	# Her name rides over her either way (team_battle's label).
	var label := Label3D.new()
	label.pixel_size = 0.008
	label.font_size = 56
	label.modulate = Color(1, 1, 1)
	label.outline_size = 10
	label.outline_modulate = Color(0, 0, 0, 0.85)
	label.billboard = BaseMaterial3D.BILLBOARD_ENABLED
	label.position.y = 1.35
	label.text = girl
	body.add_child(label)
	var path: String = MODEL_BY_GIRL.get(girl, "")
	var ps: PackedScene = null
	if path != "" and ResourceLoader.exists(path):
		if not _model_cache.has(path):
			_model_cache[path] = load(path)
		ps = _model_cache[path] as PackedScene
	if ps == null:
		# Labeled capsule: named in the printout in _build_swimmers
		# and by the name label above — never a silent stand-in.
		var cap := MeshInstance3D.new()
		var cap_mesh := CapsuleMesh.new()
		cap_mesh.radius = 0.35
		cap_mesh.height = 1.7
		var cap_mat := _mat(LANE_COLORS[lane % LANE_COLORS.size()])
		cap_mesh.material = cap_mat
		cap.mesh = cap_mesh
		body.add_child(cap)
		return false
	var inst := ps.instantiate() as Node3D
	inst.position.y = -0.85 # her feet at the capsule's foot
	inst.rotation.y = PI # glTF faces +Z; the race runs toward -Z
	body.add_child(inst)
	_wire_swim_anim(inst, girl)
	return true

## Play the UAL swim clip on her model — island.gd's _wire_anim
## approach: an AnimationPlayer rooted at the skeleton's parent (so
## the pelvis track can't slam the pose), clips from the shared UAL1
## library. A rig without the UAL core bones keeps her model but no
## clip, and says so in the printout.
func _wire_swim_anim(inst: Node, girl: String) -> void:
	var skel: Skeleton3D = null
	var best: Skeleton3D = null
	for cand in inst.find_children("*", "Skeleton3D", true, false):
		var s := cand as Skeleton3D
		if s.find_bone("pelvis") != -1:
			skel = s
			break
		if best == null or s.get_bone_count() > best.get_bone_count():
			best = s
	if skel == null:
		skel = best
	if skel == null:
		print("[SwimRace] anim SKIPPED for %s: no Skeleton3D" % girl)
		return
	for b in ["pelvis", "spine_01", "Head", "upperarm_l", "thigh_l"]:
		if skel.find_bone(b) == -1:
			print("[SwimRace] anim SKIPPED for %s: rig lacks UAL core bone %s" % [girl, b])
			return
	var lib := UAL1_LIBRARY.duplicate(true) as AnimationLibrary
	var clip := ""
	for c in SWIM_CLIPS:
		if lib.has_animation(c):
			clip = c
			break
	if clip == "":
		print("[SwimRace] anim SKIPPED for %s: UAL1 library has no swim clip" % girl)
		return
	lib.get_animation(clip).loop_mode = Animation.LOOP_LINEAR
	var ap := AnimationPlayer.new()
	ap.name = "AnimPlayer"
	inst.add_child(ap)
	ap.root_node = ap.get_path_to(skel.get_parent())
	ap.add_animation_library("ual1", lib)
	ap.play("ual1/" + clip)
	ap.advance(float(swimmers.size()) * 0.37) # lanes out of phase

# ---------------------------------------------------------------- HUD

func _mk_label(parent: Node, size: int, align := HORIZONTAL_ALIGNMENT_CENTER) -> Label:
	var l := Label.new()
	l.horizontal_alignment = align
	l.add_theme_font_size_override("font_size", size)
	l.add_theme_color_override("font_shadow_color", Color(0, 0, 0, 0.9))
	l.add_theme_constant_override("shadow_offset_x", 2)
	l.add_theme_constant_override("shadow_offset_y", 2)
	parent.add_child(l)
	return l

func _build_hud() -> void:
	var layer := CanvasLayer.new()
	add_child(layer)
	var top := VBoxContainer.new()
	top.set_anchors_preset(Control.LayoutPreset.PRESET_TOP_WIDE)
	top.offset_top = 10
	layer.add_child(top)
	_hud["title"] = _mk_label(top, 34)
	(_hud["title"] as Label).text = "SWIM RACE — POOL COMPLEX"
	_hud["clock"] = _mk_label(top, 22)
	_hud["ref"] = _mk_label(top, 20)
	(_hud["ref"] as Label).add_theme_color_override("font_color", Color(1.0, 0.95, 0.6))

	var banner := _mk_label(layer, 52)
	banner.set_anchors_preset(Control.LayoutPreset.PRESET_VCENTER_WIDE)
	banner.offset_top = -160
	_hud["banner"] = banner

	# --- results board (team_battle's final panel pattern) ---
	var final := CenterContainer.new()
	final.set_anchors_preset(Control.LayoutPreset.PRESET_FULL_RECT)
	final.visible = false
	layer.add_child(final)
	var fv := VBoxContainer.new()
	fv.add_theme_constant_override("separation", 8)
	final.add_child(fv)
	_hud["final_title"] = _mk_label(fv, 38)
	_hud["final_detail"] = _mk_label(fv, 22)
	var back := Button.new()
	back.text = "BACK TO HUB"
	back.add_theme_font_size_override("font_size", 22)
	back.pressed.connect(func() -> void:
		get_tree().change_scene_to_file("res://league/hub/hub.tscn"))
	fv.add_child(back)
	_hud["final"] = final

func _banner(text: String) -> void:
	if _hud.has("banner"):
		(_hud["banner"] as Label).text = text

func _refresh_clock() -> void:
	if not _hud.has("clock"):
		return
	var lines: Array = []
	for r in _results:
		lines.append("%d. %s — %.2f s" % [int(r["place"]), String(r["name"]), float(r["time"])])
	var head := "RACE %.2f s" % race_time if phase == "racing" else ""
	(_hud["clock"] as Label).text = head + (("\n" + "\n".join(PackedStringArray(lines))) if not lines.is_empty() else "")

# ---------------------------------------------------------------- race flow

func _process(delta: float) -> void:
	if phase == "countdown":
		_count_t -= delta
		var n := int(ceil(_count_t))
		if n != _last_count and n > 0:
			_last_count = n
			_banner(str(n))
		if _count_t <= 0.0:
			phase = "racing"
			race_time = 0.0
			_banner("GO!")
			_ref_call(_referee.call_for_swim_go())
	elif phase == "racing" and _hud.has("banner") and race_time > 0.8:
		_banner("")
	# The starter's signal arm (team_battle's referee motion).
	if not _ref.is_empty():
		if _ref_arm_t > 0.0:
			_ref_arm_t -= delta
		var arm := _ref["arm"] as Node3D
		arm.rotation.z = lerpf(arm.rotation.z, -2.5 if _ref_arm_t > 0.0 else 0.0, 0.25)
	_refresh_clock()
	# Camera drifts with the field's midpoint, team_battle style.
	if not swimmers.is_empty() and _camera != null:
		var mid := Vector3.ZERO
		for s in swimmers:
			mid += (s["body"] as Node3D).global_position
		mid /= float(swimmers.size())
		var target := Vector3(mid.x * 0.35, 7.0, clampf(mid.z + 10.0, -race_length * 0.5 + 6.0, race_length * 0.5 + 9.0))
		_camera.position = _camera.position.lerp(target, 0.04)
		_camera.look_at(Vector3(mid.x * 0.5, 0.0, mid.z - 2.0), Vector3.UP)

func _physics_process(delta: float) -> void:
	if phase != "racing":
		return
	race_time += delta
	for s in swimmers:
		if bool(s["finished"]):
			continue
		var body := s["body"] as RigidBody3D
		var mass := body.own_mass if body.own_mass > 0.0 else 60.0
		# Propulsion: a forward force driving her toward her target
		# speed (Speed-stat scaled), capped — a force on the buoyancy
		# body, never a teleport. Water drag (the addon's) resists it.
		var forward_speed := -body.linear_velocity.z
		var drive := clampf(float(s["target_speed"]) - forward_speed, -1.0, 1.0) \
			* DRIVE_GAIN * mass
		drive = clampf(drive, -MAX_DRIVE_ACCEL * mass, MAX_DRIVE_ACCEL * mass)
		# Lane spring: a soft force back to her lane centre.
		var dx := _lane_x(int(s["lane"])) - body.global_position.x
		var fx := (dx * LANE_SPRING - body.linear_velocity.x * LANE_DAMP) * mass
		body.apply_central_force(Vector3(fx, 0.0, -drive))
		# Finish detection: her body crosses the finish line.
		if body.global_position.z <= finish_z():
			s["finished"] = true
			s["time"] = race_time
			var entry := {"place": _results.size() + 1, "name": String(s["name"]),
				"lane": int(s["lane"]) + 1, "time": race_time}
			_results.append(entry)
			_ref_call(_referee.call_for_swim_finish(int(entry["place"]),
				String(entry["name"]), int(entry["lane"]), race_time))
			print("[SwimRace] finish %d: %s (lane %d) — %.2f s" % [
				int(entry["place"]), String(entry["name"]), int(entry["lane"]), race_time])
	if _results.size() == swimmers.size() and not swimmers.is_empty():
		_finish_race()

func _finish_race() -> void:
	phase = "finished"
	_ref_call(_referee.call_for_swim_final(_results))
	_banner("%s WINS!" % String(_results[0]["name"]))
	# Plain results print (no announcer): the race's own record.
	print("[SwimRace] RESULTS — %.0f m swim" % race_length)
	for r in _results:
		print("[SwimRace] %d. %s — %.2f s" % [int(r["place"]), String(r["name"]), float(r["time"])])
	(_hud["final_title"] as Label).text = "RESULTS — %s WINS" % String(_results[0]["name"]).to_upper()
	var lines: Array = []
	for r in _results:
		lines.append("%d.  %s  (lane %d)  —  %.2f s" % [
			int(r["place"]), String(r["name"]), int(r["lane"]), float(r["time"])])
	(_hud["final_detail"] as Label).text = "\n".join(PackedStringArray(lines))
	(_hud["final"] as Control).visible = true
	race_finished.emit(_results.duplicate())
