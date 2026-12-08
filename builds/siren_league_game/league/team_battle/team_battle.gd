extends Node3D
## TEAM ROUTE BATTLE — Atlanta Alphas vs Los Angeles HellHounds.
##
## The team-vs-team Route Battle: the Match 1 squads rotate their girls
## through reps (TeamMatch owns rotation/scoring/overtime), contact is
## judged by LeagueContest — the same Grapple-vs-Mass math the FiveM
## league_contact server runs — measured the same way its client
## measures (distance, closing speed = relative velocity along the gap,
## approach angle = defender's motion vs the line to the runner).
##
## Playable AND watchable:
##   * Play a side: you steer your girl (joystick: WASD/arrows/pad —
##     the project's p1_* actions) and press SPACE / J to make your
##     play — the defender's tackle press, the runner's juke.
##   * Watch: AI-vs-AI demo mode plays a full match unattended.
##
## CLI: --mode demo|alphas|hellhounds  --seed N  --autoquit
## (autoquit: at the final whistle, print + save the result and quit —
## that is the headless proof run.)

const LINEUPS_PATH := "res://league/team_battle/match_001_lineups.json"
const MODEL_BY_GIRL := {
	"Laura Matsuda": "res://models/laura_matsuda.glb",
	"Malevola": "res://models/malevola.glb",
}
const BODY_CYCLE := [
	# First stand-in slot is the first REAL game body: the Sk1p Lucia
	# GLB (models/lucia_sk1p.glb, imported in-project). The older cycle
	# entries stay behind her — their binaries are not in this project
	# copy, so those slots still fall back to the disc + label.
	"res://models/lucia_sk1p.glb",
	"res://models/laura_matsuda.glb",
	"res://models/malevola.glb",
	"res://models/cammy.glb",
]
const LUCIA_BODY_PATH := "res://models/lucia_sk1p.glb"
## UAL1 shelf (now materialized — see modules/fighter3d/assets). Its
## clips track Rigify DEF- bones; Lucia's MHX rig carries the same
## base names unprefixed (plus DEF-spine/DEF-chest for the trunk), so
## her clips are retargeted at runtime by bone-name map (below).
const UAL1_LIBRARY: AnimationLibrary = preload("res://modules/fighter3d/assets/animations/UAL1_Standard.glb")
const LUCIA_CLIPS := ["Idle", "Walk", "Jog_Fwd", "Hit_Chest"]
const LUCIA_BONE_MAP := {
	# NOTE: "DEF-hips" is deliberately NOT mapped. The first playthrough
	# screenshot (2026-12-07) showed the UAL Idle driving her MHX hip
	# bone into a full inversion (Rigify and MHX disagree on the hip's
	# rest orientation by ~180 degrees): legs up, head at the disc. Her
	# pelvis keeps its own rest orientation; the limbs animate under it.
	"DEF-spine.002": "DEF-chest",
	"DEF-spine.003": "DEF-chest-1",
	"DEF-neck": "neck",
	"DEF-head": "head",
	"DEF-shoulder.L": "clavicle.L",
	"DEF-shoulder.R": "clavicle.R",
}
# Atlanta navy / HellHounds black, with gold / hellfire accents.
const TEAM_COLORS := [Color(0.13, 0.22, 0.48), Color(0.07, 0.07, 0.08)]
const TEAM_ACCENTS := [Color(0.85, 0.66, 0.22), Color(1.0, 0.30, 0.11)]
const END_ZONE_Z := -16.0
const START_Z := 13.0
const REP_TIMEOUT := 6.0

var tm: TeamMatch
var _rng := RandomNumberGenerator.new()
var human_team := -2 # -2 = menu, -1 = demo, 0/1 = human plays that team
var _autoquit := false
var _seed := 20261203

var rep_phase := "menu" # menu | setup | run | verdict | jumpball | finished
var _phase_t := 0.0
var _pairing: Dictionary = {}
var _attempts := 0
var _press_result: Array = [] # [outcome, detail] once judged
var _verdict_outcome := ""
var _verdict_detail: Dictionary = {}
var _jump_result := ""

# Bodies + movement state
var _atk := {}
var _def := {}
var _atk_vel := Vector3.ZERO
var _def_vel := Vector3.ZERO
var _route_target_x := 0.0
var _route_cut_z := 2.0
var _ai_press_dist := 2.0
var _juke_t := 0.0
var _juke_dir := 1.0
var _stagger_t := 0.0 # defender stagger (whiff / broken tackle)
var _fall := 0.0 # 0 = upright, 1 = fully down (attacker)
var _fall_target := 0.0
var _lift := 0.0 # slam lift height factor on the attacker
var _body_counter := 0
var _model_cache := {}

var _camera: Camera3D
var _hud: Dictionary = {}
var _space_prev := false

# --- Series + roster gate (MATCH_TYPES_AND_MODES.md §9) ---------------
# Formats unlock per team by filled roster slots, read off LeagueData:
#   1 girl -> duels/practice/ladder · 5 -> small-sided + series
#   exhibition · 11+ -> full formats (Team Route Battle) · 18/18 ->
#   league complete, season/tournament play.
const GATE_SMALL_SIDED := 5
const GATE_FULL_FORMAT := 11
const GATE_LEAGUE_COMPLETE := 18
const SERIES_TARGET := 2 # best-of-3: first to 2 match wins
var series_active := false
var series_wins := [0, 0]
var series_over := false
var _series_counted := false
var _gate: Dictionary = {}
var _lucia_lib: AnimationLibrary = null

# ---------------------------------------------------------------- setup

func _ready() -> void:
	_parse_args()
	_gate = _compute_gate()
	print("[TeamBattle] roster gate: ", JSON.stringify(_gate))
	_build_world()
	_build_hud()
	if human_team != -2:
		_start_match()

## Roster-gate state for the two Match 1 teams, counted live from
## LeagueData's roster rows (team names as keyed in roster.json).
func _compute_gate() -> Dictionary:
	var counts := [0, 0]
	var ld = get_node_or_null("/root/LeagueData")
	if ld:
		var tlist: Array = _load_lineups().get("teams", [])
		for i in mini(2, tlist.size()):
			var tname := String((tlist[i] as Dictionary).get("team", ""))
			counts[i] = (ld.girls_of(tname) as Array).size()
	return {
		"counts": counts,
		"small_ok": counts[0] >= GATE_SMALL_SIDED and counts[1] >= GATE_SMALL_SIDED,
		"full_ok": counts[0] >= GATE_FULL_FORMAT and counts[1] >= GATE_FULL_FORMAT,
		"season_ok": counts[0] >= GATE_LEAGUE_COMPLETE and counts[1] >= GATE_LEAGUE_COMPLETE,
	}

func _gate_text() -> String:
	var c: Array = _gate.get("counts", [0, 0])
	return "Roster gate: Alphas %d girls / HellHounds %d girls — full format %s (11+) - series %s (5+) - season %s (18/18)" % [
		int(c[0]), int(c[1]),
		"OPEN" if _gate.get("full_ok", false) else "LOCKED",
		"OPEN" if _gate.get("small_ok", false) else "LOCKED",
		"OPEN" if _gate.get("season_ok", false) else "LOCKED"]

## Team-rating rollup line for the menu: football Overall of the
## starters / full squad for both Match 1 teams, from LeagueData's
## live rollups (league/data/team_ratings.json is the shipped
## snapshot of the same math).
func _ratings_text() -> String:
	var ld = get_node_or_null("/root/LeagueData")
	if ld == null:
		return ""
	var tlist: Array = _load_lineups().get("teams", [])
	if tlist.size() < 2:
		return ""
	var parts: Array = []
	for i in 2:
		var tname := String((tlist[i] as Dictionary).get("team", ""))
		var disp := String((tlist[i] as Dictionary).get("display_name", tname))
		var r: Dictionary = ld.team_ratings(tname)
		var fb: Dictionary = r.get("football", {})
		parts.append("%s — Team Overall %d (starters %d)" % [
			disp, int(fb.get("overall", 0)), int(fb.get("starters", 0))])
	return "TEAM RATINGS  ·  ".join(parts)

func _parse_args() -> void:
	var args := OS.get_cmdline_user_args()
	var i := 0
	while i < args.size():
		match args[i]:
			"--mode":
				if i + 1 < args.size():
					match args[i + 1]:
						"demo": human_team = -1
						"alphas": human_team = 0
						"hellhounds": human_team = 1
					i += 1
			"--seed":
				if i + 1 < args.size():
					_seed = int(args[i + 1])
					i += 1
			"--autoquit":
				_autoquit = true
				Engine.time_scale = 8.0
		i += 1

func _load_lineups() -> Dictionary:
	var text := FileAccess.get_file_as_string(LINEUPS_PATH)
	var parsed: Variant = JSON.parse_string(text)
	return parsed if parsed is Dictionary else {}

func _start_match() -> void:
	# Roster gate (MATCH_TYPES §9): the full team format needs 11+
	# girls available per team. With the live roster (18 / 17) this is
	# open; if signings ever drop a team under the line the mode locks
	# instead of fielding ghosts.
	if not _gate.get("full_ok", false):
		print("[TeamBattle] LOCKED by roster gate: ", JSON.stringify(_gate))
		_banner("LOCKED — roster gate (11+ girls per team)")
		return
	_rng.seed = _seed
	var ld = get_node_or_null("/root/LeagueData")
	# The match judges off the shared 8-stat core (LeagueData's
	# effective lines - growth and re-tunes included), not the old
	# 7-stat FiveM-mirror subset.
	var stats: Dictionary = ld.contact_stats() if ld else {}
	tm = TeamMatch.new(_load_lineups(), stats, _seed)
	_series_counted = false
	_hud["menu"].visible = false
	_hud["final"].visible = false
	# _show_final hid the in-play HUD lines; a rematch/next match
	# restores them (name labels come back in _assign_body).
	for k in ["score", "rep", "pairing", "force", "log"]:
		(_hud[k] as Label).visible = true
	print("[TeamBattle] match start — mode=", human_team, " seed=", _seed,
		" series=", series_active, " ", series_wins)
	_begin_rep()

func _start_series(side: int) -> void:
	series_active = true
	series_wins = [0, 0]
	series_over = false
	human_team = side
	_start_match()

## REMATCH / NEXT MATCH / NEW SERIES — one flow behind the final
## panel's advance button: same side, fresh seed, series state kept
## (or reset once the series is decided).
func _on_next_pressed() -> void:
	if series_active and series_over:
		series_wins = [0, 0]
		series_over = false
	_seed += 1
	_start_match()

func start_demo(seed_value: int) -> void:
	# Entry point for the capture runner: same demo the menu offers.
	_seed = seed_value
	human_team = -1
	_start_match()

func is_finished() -> bool:
	return rep_phase == "finished"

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
	_camera.position = Vector3(0, 6.0, 21.0)
	_camera.fov = 55.0
	add_child(_camera)
	_camera.look_at(Vector3(0, 0.8, -2.0), Vector3.UP)

	var field_mat := StandardMaterial3D.new()
	field_mat.albedo_color = Color(0.11, 0.36, 0.14)
	field_mat.roughness = 0.95
	var field := MeshInstance3D.new()
	var plane := PlaneMesh.new()
	plane.size = Vector2(30, 44)
	plane.material = field_mat
	field.mesh = plane
	field.position = Vector3(0, 0, -1)
	add_child(field)
	# Yard lines across the field.
	var line_mat := StandardMaterial3D.new()
	line_mat.albedo_color = Color(0.92, 0.92, 0.92)
	line_mat.roughness = 0.9
	for z in [-16.0, -8.0, 0.0, 8.0, 16.0]:
		var line := MeshInstance3D.new()
		var box := BoxMesh.new()
		box.size = Vector3(30, 0.02, 0.18)
		box.material = line_mat
		line.mesh = box
		line.position = Vector3(0, 0.012, z)
		add_child(line)
	# End zone tint the runner attacks.
	var ez_mat := StandardMaterial3D.new()
	ez_mat.albedo_color = Color(0.55, 0.10, 0.08, 0.55)
	ez_mat.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	var ez := MeshInstance3D.new()
	var ez_plane := PlaneMesh.new()
	ez_plane.size = Vector2(30, 5)
	ez_plane.material = ez_mat
	ez.mesh = ez_plane
	ez.position = Vector3(0, 0.006, -18.5)
	add_child(ez)

# ---------------------------------------------------------------- bodies

func _make_body(team_idx: int) -> Dictionary:
	var root := Node3D.new()
	add_child(root)
	var disc := MeshInstance3D.new()
	var cyl := CylinderMesh.new()
	cyl.top_radius = 0.55
	cyl.bottom_radius = 0.55
	cyl.height = 0.04
	var disc_mat := StandardMaterial3D.new()
	disc_mat.albedo_color = TEAM_COLORS[team_idx]
	disc_mat.emission_enabled = true
	disc_mat.emission = TEAM_ACCENTS[team_idx]
	disc_mat.emission_energy_multiplier = 0.35
	cyl.material = disc_mat
	disc.mesh = cyl
	disc.position.y = 0.02
	root.add_child(disc)

	var label := Label3D.new()
	label.pixel_size = 0.008
	label.font_size = 56
	label.modulate = Color(1, 1, 1)
	label.outline_size = 10
	label.outline_modulate = Color(0, 0, 0, 0.85)
	label.billboard = BaseMaterial3D.BILLBOARD_ENABLED
	label.position.y = 2.3
	root.add_child(label)
	return {"root": root, "model": null, "label": label, "bob": 0.0,
		"disc_mat": disc_mat}

func _assign_body(body: Dictionary, girl: Dictionary, team_idx: int) -> void:
	var girl_name := String(girl.get("name", "?"))
	var path: String = MODEL_BY_GIRL.get(girl_name, "")
	if path == "":
		path = BODY_CYCLE[_body_counter % BODY_CYCLE.size()]
		_body_counter += 1
	if body["model"] != null:
		(body["model"] as Node).queue_free()
		body["model"] = null
	body["anim"] = null
	if not _model_cache.has(path):
		_model_cache[path] = load(path)
	var ps := _model_cache[path] as PackedScene
	if ps != null:
		var inst := ps.instantiate()
		body["root"].add_child(inst)
		body["model"] = inst
		if path == LUCIA_BODY_PATH:
			_wire_lucia_anim(body, inst)
	var hs := float(girl.get("height_scale", 1.0))
	(body["root"] as Node3D).scale = Vector3.ONE * hs
	# The disc under her feet carries the team she is fielding for.
	var dm := body["disc_mat"] as StandardMaterial3D
	dm.albedo_color = TEAM_COLORS[team_idx]
	dm.emission = TEAM_ACCENTS[team_idx]
	(body["label"] as Label3D).text = girl_name
	(body["label"] as Label3D).position.y = 2.3 * hs
	(body["label"] as Label3D).visible = true

func _find_skeleton(n: Node) -> Skeleton3D:
	# Same policy as the hub: the body skeleton is the one with a
	# pelvis bone, else the largest.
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

## Build (once) the UAL1 library retargeted onto Lucia's MHX rig by
## bone name: explicit map for the trunk/head, "strip the DEF- prefix"
## for everything else her skeleton carries (upper_arm.L, thigh.L,
## f_index.01.L, ...). Tracks whose bone she does not have — and the
## source rig's root track — are dropped, never faked.
func _build_lucia_library(skel: Skeleton3D, model: Node) -> AnimationLibrary:
	if _lucia_lib != null:
		return _lucia_lib
	var lib := AnimationLibrary.new()
	var rel := String(model.get_path_to(skel))
	for clip in LUCIA_CLIPS:
		if not UAL1_LIBRARY.has_animation(clip):
			continue
		var src := UAL1_LIBRARY.get_animation(clip)
		var dst := Animation.new()
		dst.length = src.length
		dst.loop_mode = Animation.LOOP_LINEAR
		for t in src.get_track_count():
			var type := src.track_get_type(t)
			if type != Animation.TYPE_POSITION_3D and type != Animation.TYPE_ROTATION_3D \
					and type != Animation.TYPE_SCALE_3D:
				continue
			var path := String(src.track_get_path(t))
			if not path.contains(":"):
				continue
			var bone := path.get_slice(":", path.get_slice_count(":") - 1)
			if bone == "root":
				continue
			var mapped: String = LUCIA_BONE_MAP.get(bone, "")
			if mapped == "" and bone.begins_with("DEF-"):
				var stripped := bone.trim_prefix("DEF-")
				if skel.find_bone(stripped) != -1:
					mapped = stripped
			if mapped == "" or skel.find_bone(mapped) == -1:
				continue
			var nt := dst.add_track(type)
			dst.track_set_path(nt, NodePath(rel + ":" + mapped))
			for k in src.track_get_key_count(t):
				dst.track_insert_key(nt, src.track_get_key_time(t, k),
					src.track_get_key_value(t, k), src.track_get_key_transition(t, k))
		lib.add_animation(clip, dst)
		print("[TeamBattle] Lucia retarget: ", clip, " -> ", dst.get_track_count(),
			" tracks on her rig")
	_lucia_lib = lib
	return lib

func _wire_lucia_anim(body: Dictionary, inst: Node) -> void:
	var skel := _find_skeleton(inst)
	if skel == null:
		print("[TeamBattle] Lucia body: no Skeleton3D — UAL wiring skipped")
		return
	var lib := _build_lucia_library(skel, inst)
	var ap := AnimationPlayer.new()
	ap.name = "LuciaAnimPlayer"
	inst.add_child(ap)
	ap.root_node = ap.get_path_to(inst)
	ap.add_animation_library("ual1r", lib)
	body["anim"] = ap
	ap.play("ual1r/Idle")
	print("[TeamBattle] Lucia body wired with UAL clips (Idle playing)")

func _set_facing(body: Dictionary, vel: Vector3) -> void:
	if body["model"] == null or vel.length() < 0.2:
		return
	var m := body["model"] as Node3D
	m.rotation.y = lerp_angle(m.rotation.y, atan2(vel.x, vel.z), 0.25)

func _pose_body(body: Dictionary, running: bool, delta: float) -> void:
	var root := body["root"] as Node3D
	if running:
		body["bob"] = float(body["bob"]) + delta * 11.0
		root.position.y = absf(sin(float(body["bob"]))) * 0.06
	elif body == _atk:
		root.position.y = 0.0
	# The real body (Lucia) plays her retargeted UAL clips: jog while
	# the rep runs, idle otherwise. Other bodies keep the disc bob.
	var ap = body.get("anim")
	if ap != null and is_instance_valid(ap):
		var want := "ual1r/Jog_Fwd" if running else "ual1r/Idle"
		if (ap as AnimationPlayer).current_animation != want:
			(ap as AnimationPlayer).play(want)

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
	_hud["score"] = _mk_label(top, 34)
	_hud["rep"] = _mk_label(top, 22)
	_hud["pairing"] = _mk_label(top, 20)
	_hud["force"] = _mk_label(top, 26)
	(_hud["force"] as Label).add_theme_color_override("font_color", Color(1.0, 0.75, 0.25))

	var banner := _mk_label(layer, 44)
	banner.set_anchors_preset(Control.LayoutPreset.PRESET_VCENTER_WIDE)
	banner.offset_top = -140
	_hud["banner"] = banner

	var log_label := _mk_label(layer, 15, HORIZONTAL_ALIGNMENT_LEFT)
	log_label.set_anchors_preset(Control.LayoutPreset.PRESET_BOTTOM_LEFT)
	log_label.offset_left = 14
	log_label.offset_top = -120
	log_label.offset_bottom = -10
	_hud["log"] = log_label

	var press_btn := Button.new()
	press_btn.text = "TACKLE / JUKE"
	press_btn.add_theme_font_size_override("font_size", 26)
	press_btn.set_anchors_preset(Control.LayoutPreset.PRESET_BOTTOM_RIGHT)
	press_btn.offset_left = -240
	press_btn.offset_top = -110
	press_btn.offset_right = -24
	press_btn.offset_bottom = -30
	press_btn.visible = false
	press_btn.pressed.connect(_on_press_button)
	layer.add_child(press_btn)
	_hud["press"] = press_btn

	# --- start menu ---
	var menu := CenterContainer.new()
	menu.set_anchors_preset(Control.LayoutPreset.PRESET_FULL_RECT)
	layer.add_child(menu)
	var mv := VBoxContainer.new()
	mv.add_theme_constant_override("separation", 12)
	menu.add_child(mv)
	var title := _mk_label(mv, 40)
	title.text = "TEAM ROUTE BATTLE"
	var sub := _mk_label(mv, 20)
	sub.text = "Atlanta Alphas vs Los Angeles HellHounds — Match 1 squads"
	for spec in [["PLAY — Atlanta Alphas", 0], ["PLAY — Los Angeles HellHounds", 1],
			["WATCH — AI vs AI Demo", -1]]:
		var b := Button.new()
		b.text = spec[0]
		b.add_theme_font_size_override("font_size", 24)
		var side: int = spec[1]
		b.pressed.connect(func() -> void:
			human_team = side
			_start_match())
		mv.add_child(b)
	# Series play (best-of-3) — an exhibition wrapper per
	# MATCH_TYPES_AND_MODES §9; gated at the small-sided line (5+).
	for spec in [["SERIES — Atlanta Alphas (Best of 3)", 0],
			["SERIES — Los Angeles HellHounds (Best of 3)", 1]]:
		var b := Button.new()
		b.text = spec[0]
		b.add_theme_font_size_override("font_size", 20)
		var side: int = spec[1]
		b.pressed.connect(func() -> void: _start_series(side))
		b.disabled = not _gate.get("small_ok", false)
		mv.add_child(b)
	var gate_note := _mk_label(mv, 14)
	gate_note.text = _gate_text()
	# Team-rating rollups (LeagueData.team_ratings - decision 3's
	# Overall read at team level, live from the girls' effective lines).
	var ratings_note := _mk_label(mv, 15)
	ratings_note.text = _ratings_text()
	_hud["ratings"] = ratings_note
	var note := _mk_label(mv, 15)
	note.text = "Steer: WASD / arrows / pad stick — Make your play: SPACE or J"
	_hud["menu"] = menu

	# --- final panel ---
	var final := CenterContainer.new()
	final.set_anchors_preset(Control.LayoutPreset.PRESET_FULL_RECT)
	final.visible = false
	layer.add_child(final)
	var fv := VBoxContainer.new()
	fv.add_theme_constant_override("separation", 8)
	final.add_child(fv)
	_hud["final_title"] = _mk_label(fv, 38)
	_hud["final_detail"] = _mk_label(fv, 20)
	_hud["final_series"] = _mk_label(fv, 20)
	(_hud["final_series"] as Label).add_theme_color_override(
		"font_color", Color(1.0, 0.75, 0.25))
	var flog := _mk_label(fv, 15)
	flog.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	flog.custom_minimum_size = Vector2(760, 0)
	_hud["final_log"] = flog
	# One advance button, three jobs (see _on_next_pressed): REMATCH
	# in single play, NEXT MATCH inside a series, NEW SERIES once a
	# series is decided. (Replaces the old PLAY AGAIN scene reload,
	# which threw the player's side away and landed back on the menu.)
	var next_btn := Button.new()
	next_btn.text = "REMATCH"
	next_btn.add_theme_font_size_override("font_size", 22)
	next_btn.pressed.connect(_on_next_pressed)
	fv.add_child(next_btn)
	_hud["next_btn"] = next_btn
	var back := Button.new()
	back.text = "BACK TO HUB"
	back.add_theme_font_size_override("font_size", 22)
	back.pressed.connect(func() -> void:
		get_tree().change_scene_to_file("res://league/hub/hub.tscn"))
	fv.add_child(back)
	_hud["final"] = final

func _refresh_hud() -> void:
	if tm == null:
		return
	var r := tm.result()
	var prefix := ""
	if series_active:
		prefix = "SERIES %d-%d • " % [series_wins[0], series_wins[1]]
	(_hud["score"] as Label).text = prefix + "%s  %d — %d  %s" % [
		tm.team_display(0).to_upper(), r["scores"][0], r["scores"][1],
		tm.team_display(1).to_upper()]
	if _pairing.is_empty():
		(_hud["rep"] as Label).text = ""
		(_hud["pairing"] as Label).text = ""
	else:
		if _pairing["overtime"]:
			(_hud["rep"] as Label).text = "JUMP BALL %d — SUDDEN DEATH" % _pairing["ot_rep"]
		else:
			(_hud["rep"] as Label).text = "REP %d OF %d — %s BALL" % [
				_pairing["rep"], TeamMatch.MAX_REPS,
				tm.team_display(_pairing["attacker_team"])]
		(_hud["pairing"] as Label).text = "%s runs • %s defends" % [
			String(_pairing["attacker"].get("name", "?")),
			String(_pairing["defender"].get("name", "?"))]
	var lines: Array = r["log"]
	var tail: Array = lines.slice(maxi(0, lines.size() - 4))
	(_hud["log"] as Label).text = "\n".join(PackedStringArray(tail))

func _banner(text: String) -> void:
	(_hud["banner"] as Label).text = text

# ---------------------------------------------------------------- rep flow

func _begin_rep() -> void:
	_pairing = tm.start_rep()
	_attempts = 0
	_press_result = []
	_verdict_outcome = ""
	_juke_t = 0.0
	_stagger_t = 0.0
	_fall = 0.0
	_fall_target = 0.0
	_lift = 0.0
	if _atk.is_empty():
		_atk = _make_body(0)
		_def = _make_body(1)
	_assign_body(_atk, _pairing["attacker"], _pairing["attacker_team"])
	_assign_body(_def, _pairing["defender"], _pairing["defender_team"])
	# Disc colors follow the team actually fielding the girl.
	_atk_vel = Vector3.ZERO
	_def_vel = Vector3.ZERO
	(_atk["root"] as Node3D).position = Vector3(_rng.randf_range(-2.0, 2.0), 0, START_Z)
	(_def["root"] as Node3D).position = Vector3(_rng.randf_range(-3.0, 3.0), 0, -2.0)
	_set_model_rotation(_atk, PI) # attacker faces downfield (-Z)
	_set_model_rotation(_def, 0.0)
	_route_target_x = _rng.randf_range(-5.0, 5.0)
	_route_cut_z = _rng.randf_range(0.0, 4.0)
	var def_stats := tm.girl_stats(String(_pairing["defender"].get("name", "")))
	_ai_press_dist = clampf(2.6 - (float(def_stats.get("Agility", 70)) - 50.0) * 0.012 \
		+ _rng.randf() * 0.4, 1.2, 2.9)
	_phase_t = 0.0
	rep_phase = "jumpball" if _pairing["overtime"] else "setup"
	(_hud["force"] as Label).text = ""
	_banner("JUMP BALL" if _pairing["overtime"] else
		"REP %d" % _pairing["rep"])
	_refresh_hud()
	_update_press_button()

func _set_model_rotation(body: Dictionary, yaw: float) -> void:
	if body["model"] != null:
		(body["model"] as Node3D).rotation.y = yaw

func _update_press_button() -> void:
	var human_in: bool = human_team >= 0 and rep_phase == "run" and (
		_pairing.get("attacker_team", -1) == human_team or
		_pairing.get("defender_team", -1) == human_team)
	(_hud["press"] as Button).visible = human_in

func _on_press_button() -> void:
	_human_press()

func _speed_of(girl_name: String) -> float:
	var s := tm.girl_stats(girl_name)
	return 3.2 + float(s.get("Speed", 70)) * 0.045

func _process(delta: float) -> void:
	if tm == null:
		return
	_phase_t += delta
	match rep_phase:
		"setup":
			if _phase_t >= 0.9:
				rep_phase = "run"
				_phase_t = 0.0
				_banner("")
				_update_press_button()
		"run":
			_run_rep(delta)
		"verdict":
			_verdict_anim(delta)
			if _phase_t >= 1.7:
				_after_verdict()
		"jumpball":
			_jumpball_anim(delta)
			if _phase_t >= 1.15 and _jump_result == "":
				_jump_result = tm.resolve_jump_ball()
				_show_jump_verdict()
			if _phase_t >= 2.2:
				tm.report_jump_ball(_jump_result)
				_jump_result = ""
				_refresh_hud()
				if tm.phase == "finished":
					_show_final()
				else:
					_begin_rep()
	# Camera drift toward the action.
	if not _atk.is_empty():
		var mid: Vector3 = ((_atk["root"] as Node3D).position
			+ (_def["root"] as Node3D).position) * 0.5
		var target := Vector3(mid.x * 0.35, 6.0, clampf(mid.z + 9.0, 12.0, 21.0))
		_camera.position = _camera.position.lerp(target, 0.04)
		_camera.look_at(Vector3(mid.x * 0.5, 0.8, mid.z - 2.0), Vector3.UP)

func _steer_input() -> Vector2:
	return Input.get_vector("p1_left", "p1_right", "p1_up", "p1_down")

func _press_edge() -> bool:
	var space := Input.is_key_pressed(KEY_SPACE)
	var edge := (space and not _space_prev) or Input.is_action_just_pressed("p1_lk")
	_space_prev = space
	return edge

func _run_rep(delta: float) -> void:
	var atk_root := _atk["root"] as Node3D
	var def_root := _def["root"] as Node3D
	var atk_name := String(_pairing["attacker"].get("name", ""))
	var def_name := String(_pairing["defender"].get("name", ""))
	var human_atk: bool = human_team >= 0 and _pairing["attacker_team"] == human_team
	var human_def: bool = human_team >= 0 and _pairing["defender_team"] == human_team

	# --- attacker movement ---
	var atk_desired := Vector3(0, 0, -1)
	if atk_root.position.z <= _route_cut_z:
		var cut := Vector3(_route_target_x - atk_root.position.x, 0, -6).normalized()
		atk_desired = cut
	if human_atk:
		var iv := _steer_input()
		if iv.length() > 0.1:
			atk_desired = Vector3(iv.x, 0, iv.y).normalized()
		if _press_edge():
			_do_juke()
	elif _juke_t <= 0.0 and _rng.randf() < delta * 0.5:
		_do_juke() # AI runners juke on their own sometimes
	var atk_speed := _speed_of(atk_name)
	if _juke_t > 0.0:
		_juke_t -= delta
		atk_desired = (atk_desired + Vector3(_juke_dir * 1.4, 0, 0)).normalized()
		atk_speed *= 1.12
	_atk_vel = _atk_vel.move_toward(atk_desired * atk_speed, 26.0 * delta)
	atk_root.position += _atk_vel * delta
	atk_root.position.x = clampf(atk_root.position.x, -13.0, 13.0)
	_set_facing(_atk, _atk_vel)
	_pose_body(_atk, true, delta)

	# --- defender movement ---
	var lead := atk_root.position + _atk_vel * 0.30
	var def_desired := (lead - def_root.position)
	def_desired.y = 0
	def_desired = def_desired.normalized() if def_desired.length() > 0.05 else Vector3(0, 0, 1)
	if human_def:
		var iv2 := _steer_input()
		if iv2.length() > 0.1:
			def_desired = Vector3(iv2.x, 0, iv2.y).normalized()
		if _press_edge():
			_human_press()
	var def_speed := _speed_of(def_name) * 1.04
	if _stagger_t > 0.0:
		_stagger_t -= delta
		def_speed *= 0.35
	_def_vel = _def_vel.move_toward(def_desired * def_speed, 30.0 * delta)
	def_root.position += _def_vel * delta
	def_root.position.x = clampf(def_root.position.x, -13.5, 13.5)
	def_root.position.z = clampf(def_root.position.z, -17.0, 15.0)
	_set_facing(_def, _def_vel)
	_pose_body(_def, true, delta)

	# --- AI defender press ---
	var dist := atk_root.position.distance_to(def_root.position)
	if not human_def and _attempts < LeagueContest.TUNING["max_attempts"]:
		if dist <= _ai_press_dist and _stagger_t <= 0.0:
			_defender_press()

	# --- end zone / timeout ---
	if atk_root.position.z <= END_ZONE_Z:
		_verdict_outcome = "score"
		_verdict_detail = {}
		rep_phase = "verdict"
		_phase_t = 0.0
		_banner("TOUCHDOWN — %s scores!" % atk_name)
		(_hud["press"] as Button).visible = false
	elif _phase_t >= REP_TIMEOUT:
		_verdict_outcome = "score"
		_verdict_detail = {}
		rep_phase = "verdict"
		_phase_t = 0.0
		_banner("%s ran free — never touched!" % atk_name)
		(_hud["press"] as Button).visible = false

func _do_juke() -> void:
	_juke_t = 0.32
	_juke_dir = -1.0 if _rng.randf() < 0.5 else 1.0

func _human_press() -> void:
	if rep_phase != "run":
		return
	if human_team >= 0 and _pairing.get("defender_team", -1) == human_team:
		if _attempts < LeagueContest.TUNING["max_attempts"]:
			_defender_press()
	elif human_team >= 0 and _pairing.get("attacker_team", -1) == human_team:
		_do_juke()

## The defender makes her play: measure the moment exactly the way
## league_contact's client measures, then let LeagueContest judge it.
func _defender_press() -> void:
	var atk_root := _atk["root"] as Node3D
	var def_root := _def["root"] as Node3D
	var to_runner := atk_root.position - def_root.position
	var dist := to_runner.length()
	if dist > LeagueContest.TUNING["max_range"]:
		# Pressed too early, out of range: a felt whiff, no attempt
		# judged (mirrors the FiveM client's out-of-range stumble).
		_stagger_t = 0.6
		_banner("Too early — she swings at air!")
		return
	_attempts += 1
	var dir := to_runner / dist
	var closing := (_def_vel - _atk_vel).dot(dir)
	var angle := 0.0
	if _def_vel.length() > 0.5:
		var d := clampf(_def_vel.normalized().dot(dir), -1.0, 1.0)
		angle = rad_to_deg(acos(d))
	var def_stats := tm.girl_stats(String(_pairing["defender"].get("name", "")))
	var atk_stats := tm.girl_stats(String(_pairing["attacker"].get("name", "")))
	var phys := {"dist": dist, "closing": closing, "angle": angle}
	if _juke_t > 0.0:
		phys["angle"] = angle + 40.0 # she bit on the juke
	var res := LeagueContest.resolve(def_stats, atk_stats, phys)
	var outcome: String = res[0]
	var detail: Dictionary = res[1]
	if outcome == "whiff":
		_stagger_t = 0.6
		_banner("WHIFF — %s is past her!" % String(_pairing["attacker"].get("name", "")))
		return
	_verdict_outcome = outcome
	_verdict_detail = detail
	rep_phase = "verdict"
	_phase_t = 0.0
	(_hud["press"] as Button).visible = false
	var def_name := String(_pairing["defender"].get("name", ""))
	var atk_name := String(_pairing["attacker"].get("name", ""))
	match outcome:
		"slam":
			_banner("CLEAN SLAM! %s puts %s down!" % [def_name, atk_name])
			_fall_target = 1.0
			_lift = 1.0
		"dragdown":
			_banner("DRAG-DOWN. %s hauls %s down." % [def_name, atk_name])
			_fall_target = 1.0
		"broken":
			_banner("BROKEN TACKLE! %s slips %s!" % [atk_name, def_name])
			_stagger_t = 99.0 # she is beat; the runner goes in
	if detail.has("hit_force"):
		var what := "BREAK FORCE" if outcome == "broken" else "HIT FORCE"
		(_hud["force"] as Label).text = "%s %d" % [what, int(detail["hit_force"])]

func _verdict_anim(delta: float) -> void:
	# The fall / lift plays on the attacker's model; a scored runner
	# keeps running into the end zone.
	_fall = move_toward(_fall, _fall_target, delta * 3.2)
	if _atk.is_empty():
		return
	var m := _atk["model"] as Node3D
	if m != null:
		m.rotation.x = -1.35 * _fall
		if _lift > 0.0 and _fall < 0.5:
			(_atk["root"] as Node3D).position.y = sin(_fall * PI) * 0.9
	if _verdict_outcome == "score" or _verdict_outcome == "broken":
		var root := _atk["root"] as Node3D
		root.position += Vector3(0, 0, -3.2) * delta
		_pose_body(_atk, true, delta)

func _after_verdict() -> void:
	tm.report_contact(_verdict_outcome, _verdict_detail)
	_verdict_outcome = ""
	_refresh_hud()
	if tm.phase == "finished":
		_show_final()
	else:
		_begin_rep()

func _jumpball_anim(delta: float) -> void:
	# Both girls under the ball at midfield, hopping for it.
	var t := _phase_t
	var hop := absf(sin(t * 7.0)) * 0.45
	if not _atk.is_empty():
		(_atk["root"] as Node3D).position = Vector3(-0.8, hop, -4.0)
		(_def["root"] as Node3D).position = Vector3(0.8, hop * 0.9, -4.0)
		_set_model_rotation(_atk, PI * 0.5)
		_set_model_rotation(_def, -PI * 0.5)

func _show_jump_verdict() -> void:
	var atk_name := String(_pairing["attacker"].get("name", ""))
	var def_name := String(_pairing["defender"].get("name", ""))
	match _jump_result:
		"catch":
			_banner("%s comes down with it!" % atk_name)
		"stop":
			_banner("%s wins it for the defense!" % def_name)
		"dead":
			_banner("Nobody secures it — dead ball.")

func _show_final() -> void:
	rep_phase = "finished"
	var r := tm.result()
	var title := ""
	if r["draw"]:
		title = "DRAW"
	else:
		title = "%s WIN" % String(r["winner_name"]).to_upper()
	# Series bookkeeping (best-of-3): a drawn match scores no series
	# point; the first side to SERIES_TARGET match wins takes it.
	var series_line := ""
	if series_active:
		if not _series_counted:
			_series_counted = true
			if not r["draw"]:
				series_wins[r["winner"]] += 1
				if series_wins[r["winner"]] >= SERIES_TARGET:
					series_over = true
		if series_over:
			title = "SERIES — %s TAKE IT %d-%d" % [
				String(r["winner_name"]).to_upper(),
				series_wins[0], series_wins[1]]
			series_line = "Series final: %s %d — %d %s (best of 3)" % [
				tm.team_display(0), series_wins[0], series_wins[1],
				tm.team_display(1)]
		else:
			series_line = "Series: %s %d — %d %s (first to %d takes it)" % [
				tm.team_display(0), series_wins[0], series_wins[1],
				tm.team_display(1), SERIES_TARGET]
	(_hud["final_series"] as Label).text = series_line
	var nb := _hud["next_btn"] as Button
	if series_active and series_over:
		nb.text = "NEW SERIES"
	elif series_active:
		nb.text = "NEXT MATCH — SERIES %d-%d" % [series_wins[0], series_wins[1]]
	else:
		nb.text = "REMATCH"
	# The final panel is a full-rect overlay: hide the in-play HUD lines
	# (score / rep / pairing / force / log) so they don't print through
	# the final text — and hide the two girls' floating 3D name labels,
	# which otherwise print across the middle of the final screen.
	for k in ["score", "rep", "pairing", "force", "log"]:
		(_hud[k] as Label).visible = false
	(_hud["press"] as Button).visible = false
	if not _atk.is_empty():
		(_atk["label"] as Label3D).visible = false
	if not _def.is_empty():
		(_def["label"] as Label3D).visible = false
	(_hud["final_title"] as Label).text = title
	(_hud["final_detail"] as Label).text = "Final %d-%d • %s • Crowd pop %d-%d" % [
		r["scores"][0], r["scores"][1], String(r["win_reason"]),
		r["crowd"][0], r["crowd"][1]]
	(_hud["final_log"] as Label).text = "\n".join(PackedStringArray(r["log"]))
	(_hud["final"] as Control).visible = true
	_banner("")
	print("[TeamBattle] FINAL ", JSON.stringify(r))
	if _autoquit:
		var f := FileAccess.open("user://team_battle_result.json", FileAccess.WRITE)
		if f:
			f.store_string(JSON.stringify(r, "\t"))
		get_tree().quit(0)
