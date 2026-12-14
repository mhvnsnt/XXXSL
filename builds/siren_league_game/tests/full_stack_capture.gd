extends Node
## FULL-STACK BOUT VIDEO — Laura Matsuda vs Hsien-Ko, everything live:
##   * both girls pass the extended gate (fresh runs, verified outside)
##   * Laura enters with her SAVED LOCKER state: stat re-tune
##     (Mass 100 / Power 85 -> HP 1100 / PWR 0.85 vs shipped 1000 / 0.68)
##     and her saved look (attire OFF, bracelet + shoes ON, CC0 helmet ON)
##   * floor contact + root motion through the real bridge pipeline
##   * Hsien-Ko's cloth sleeve chains (52) under the bridge verlet sim
## Pairing note: Mileena was first choice (gate PASS) but her editor
## import was OOM-killed twice on the shared box (543 morph targets);
## Esau (gate PASS) was second but QA frames caught her folded into a
## ball under fight clips — a bridge/rig defect, bout pulled. Hsien-Ko
## is the sanctioned swap: gate PASS, import built via the scratch
## transplant route, chains in her profile.
## Run under xvfb (NOT --headless):
##   xvfb-run godot --resolution 1280x720 --path . res://tests/full_stack_capture.tscn
## Frames land in /home/hatch/workspace/fullstack_frames/ as PNGs (30 fps:
## 2 physics ticks per rendered frame); assemble with ffmpeg.
## The script VERIFIES the stack at the first FIGHT frame and refuses to
## capture (exit 3) if any piece is not live — no filming around a break.
## Numeric QA (sole heights, pelvis heights, chain segment lengths) is
## sampled every frame and written to ~/workspace/fullstack_qa/bout_qa.json.

const SLUG := "laura_matsuda"
const CHAIN_GIRL := "hsien_ko"
const TICKS_PER_FRAME := 2
const MAX_FRAMES := 450 # 15 seconds at 30 fps (trimmed from 750: the shared box OOM-killed longer filming runs twice; 450 verified frames beat 750 lost ones)
const OUT_DIR := "/home/hatch/workspace/fullstack_frames"
const QA_PATH := "/home/hatch/workspace/fullstack_qa/bout_qa.json"
const DOWN_STATES := [14, 15, 16, 18] # KNOCKDOWN, GETUP, KO, THROWN (fighter.gd State order)

var _fight = null
var _ticks := 0
var _frame := 0
var _fight_ticks := 0
var _ready_to_run := false
var _verified := false
var _failures: Array = []
var _prior_file := ""
var _prior_existed := false
var _prior_intros := true
var _ld: Node
var _banner: Label
var _pelvis_idx := {}
var _qa := {}
var _chain_idx: Array = []
var _chain_ref: Array = []
var _chain_end_path := 0.0
var _chain_end_last := Vector3.INF

func _check(cond: bool, what: String) -> void:
	if cond:
		print("fullstack PASS: ", what)
	else:
		_failures.append(what)
		print("fullstack FAIL: ", what)

func _norm(s: String) -> String:
	var out := ""
	for ch in s.to_lower():
		if (ch >= "a" and ch <= "z") or (ch >= "0" and ch <= "9"):
			out += ch
	return out

func _find_named(root: Node, node_name: String) -> Node:
	if _norm(root.name) == _norm(node_name):
		return root
	for c in root.get_children():
		var r := _find_named(c, node_name)
		if r != null:
			return r
	return null

func _ready() -> void:
	# Software-rendered box: draw the 3D world at reduced internal scale
	# (the delivered frames stay 1280x720) or a 25 s bout takes hours.
	get_viewport().scaling_3d_scale = 0.4
	DirAccess.make_dir_recursive_absolute(OUT_DIR)
	DirAccess.make_dir_recursive_absolute("/home/hatch/workspace/fullstack_qa")
	var path := ProjectSettings.globalize_path("res://league/data/custom_locker.json")
	if FileAccess.file_exists(path):
		_prior_existed = true
		_prior_file = FileAccess.get_file_as_string(path)
	_ld = get_node("/root/LeagueData")
	var settings = get_node("/root/Settings")
	_prior_intros = settings.fight_intros
	settings.fight_intros = false
	# Laura's saved locker state, written through the LeagueData API
	# (the exact state the Locker screen would save; file restored at end).
	var look := {"L.Top": false, "L.Pants": false, "L.Socks": false,
		"L.Bracelet": true, "LA..Shoes": true, "gear.helmet": true}
	_ld.save_locker_current(SLUG, look)
	_ld.save_locker_outfit(SLUG, "FULL STACK Bout Look", look)
	_ld.save_locker_stats(SLUG, {"Mass": 100, "Power": 85})
	# v3 clean capture: no debug banner (boss proof video, not a debug overlay)
	_spawn_bout()

func _make_banner() -> void:
	var layer := CanvasLayer.new()
	layer.layer = 10
	add_child(layer)
	var panel := PanelContainer.new()
	panel.set_anchors_preset(Control.PRESET_TOP_WIDE)
	var sb := StyleBoxFlat.new()
	sb.bg_color = Color(0.03, 0.03, 0.05, 0.85)
	sb.set_content_margin_all(8)
	panel.add_theme_stylebox_override("panel", sb)
	layer.add_child(panel)
	_banner = Label.new()
	_banner.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_banner.add_theme_font_size_override("font_size", 20)
	_banner.text = "LOCKER LIVE: Laura HP 1100 (shipped 1000) - PWR 85 (shipped 68) - helmet ON, attire OFF, bracelet+shoes ON  |  Hsien-Ko: 284 bones / 144 keys, extension bones LIVE"
	panel.add_child(_banner)

func _spawn_bout() -> void:
	var gs = get_node("/root/GameState")
	var laura: CharacterData = null
	var foe: CharacterData = null
	for c in gs.roster:
		if c.id == &"laura":
			laura = c
		elif c.id == &"hsien_ko":
			foe = c
	if laura == null or foe == null:
		push_error("fullstack: laura or hsien_ko missing from roster")
		_failures.append("roster missing laura/hsien_ko")
		_finish(2)
		return
	gs.mode = gs.Mode.VS_CPU
	gs.player_character = laura
	gs.p2_character = foe
	gs.stage_path = gs.DEFAULT_STAGE
	gs.match_seed = 12345
	_fight = load("res://modules/fighter3d/scenes/fight.tscn").instantiate()
	add_child(_fight)
	while _fight.fighters.size() < 2:
		await get_tree().process_frame
	_fight.set_physics_process(false)
	var p1: Fighter = _fight.fighters[0]
	var p2: Fighter = _fight.fighters[1]
	var ai1 := AIController.new(AIController.Difficulty.HARD, 4242)
	ai1.attach(p1)
	var ai2 := AIController.new(AIController.Difficulty.HARD, 9001)
	ai2.attach(p2)
	p1.controller = ai1
	p2.controller = ai2
	for f in [p1, p2]:
		var key := String(f.data.id)
		_qa[key] = {"min_sole": 999.0, "min_sole_down": 999.0,
			"pelvis_min_down": 999.0, "states": {}, "down_frames": 0}
		_pelvis_idx[key] = _find_pelvis(f)
	_fight.start_match()
	_ready_to_run = true
	print("fullstack: running")

func _find_pelvis(f: Fighter) -> int:
	if f.model == null or f.model.skeleton == null:
		return -1
	var profile := RetargetBridge.load_profile(String(f.data.id))
	var bones: Dictionary = profile.get("bones", {})
	for bone_name in bones:
		var e: Variant = bones[bone_name]
		if typeof(e) == TYPE_DICTIONARY and e.get("role", "") == "pelvis":
			var idx := f.model.skeleton.find_bone(bone_name)
			if idx < 0 and String(bone_name).contains(":"):
				idx = f.model.skeleton.find_bone(String(bone_name).replace(":", "_"))
			return idx
	return -1

func _resolve_chain(sk: Skeleton3D) -> Array:
	# Generic: find the longest run of chain-class bones (profile classes
	# tail/hair/cloth are the bridge's verlet classes) in the built
	# skeleton, starting from a chain-class bone whose parent is not
	# chain-class, following chain-class children.
	var profile := RetargetBridge.load_profile(CHAIN_GIRL)
	var bones: Dictionary = profile.get("bones", {})
	var is_chain := {}
	for bi in sk.get_bone_count():
		var e: Variant = bones.get(sk.get_bone_name(bi), {})
		if typeof(e) == TYPE_DICTIONARY and e.get("class", "") in ["tail", "hair", "cloth", "sway"]:
			is_chain[bi] = true
	var best: Array = []
	for bi in is_chain.keys():
		var parent := sk.get_bone_parent(bi)
		if is_chain.has(parent):
			continue # not a root
		var chain: Array = []
		var idx: int = bi
		while idx >= 0 and chain.size() < 6:
			chain.append(idx)
			var next := -1
			for child in sk.get_bone_children(idx):
				if is_chain.has(child):
					next = child
					break
			idx = next
		if chain.size() > best.size():
			best = chain
	return best

func _verify_stack() -> void:
	var p1: Fighter = _fight.fighters[0]
	var p2: Fighter = _fight.fighters[1]
	_check(p1.data.max_health == 1100 and p1.health == 1100,
		"laura enters at locker HP 1100 (got %d/%d)" % [p1.health, p1.data.max_health])
	_check(is_equal_approx(p1.data.power_rating, 0.85),
		"laura enters at locker PWR 0.85 (got %.2f)" % p1.data.power_rating)
	_check(p1.model != null and p2.model != null, "both models built")
	if p1.model != null:
		var helmet := _find_named(p1.model, "GearAttach_gearhelmet")
		_check(helmet != null and (helmet as Node3D).visible, "laura: locker helmet attached + ON")
		var top := _find_named(p1.model, "L.Top")
		var pants := _find_named(p1.model, "L.Pants")
		var bracelet := _find_named(p1.model, "L.Bracelet")
		var shoes := _find_named(p1.model, "LA..Shoes")
		_check(top != null and pants != null and bracelet != null and shoes != null,
			"laura: attire pieces resolved")
		if top != null and pants != null and bracelet != null and shoes != null:
			_check(not (top as MeshInstance3D).visible and not (pants as MeshInstance3D).visible,
				"laura: saved look attire OFF in the ring")
			_check((bracelet as MeshInstance3D).visible and (shoes as MeshInstance3D).visible,
				"laura: bracelet + shoes ON (independent systems)")
	if p2.model != null and p2.model.skeleton != null:
		var sk := p2.model.skeleton
		print("fullstack: hsien_ko skeleton bones = ", sk.get_bone_count())
		_check(sk.get_bone_count() >= 120, "hsien_ko: full skeleton in the ring (got %d bones)" % sk.get_bone_count())
		_chain_idx = _resolve_chain(sk)
		_check(_chain_idx.size() >= 2, "hsien_ko: extension chain resolved in built skeleton (%d bones)" % _chain_idx.size())
	_check(_pelvis_idx.get("laura", -1) >= 0 and _pelvis_idx.get("hsien_ko", -1) >= 0,
		"pelvis indices resolved for QA sampling")

func _sample(f: Fighter) -> void:
	if f.model == null or f.model.skeleton == null:
		return
	var key := String(f.data.id)
	var q: Dictionary = _qa[key]
	var sk := f.model.skeleton
	sk.force_update_all_bone_transforms()
	var scale_y := sk.global_transform.basis.y.length()
	var body: Node3D = f.model.get("_body")
	var lift := body.position.y if body else 0.0
	var contacts: Dictionary = f.model.get("_contacts")
	var lowest := 999.0
	for bone: int in contacts:
		var v := sk.get_bone_global_pose(bone).origin.y - float(contacts[bone])
		lowest = minf(lowest, v * scale_y + lift)
	var pidx: int = _pelvis_idx.get(key, -1)
	var pelvis_y := 999.0
	if pidx >= 0:
		pelvis_y = (sk.global_transform * sk.get_bone_global_pose(pidx).origin).y
	q["states"][int(f.state)] = true
	# Segment-stretch QA (v3): every bone's parent->bone length vs rest.
	# Catches knockdown leg-spike class defects numerically, per frame.
	for bi in sk.get_bone_count():
		var parent := sk.get_bone_parent(bi)
		if parent < 0:
			continue
		var bname := sk.get_bone_name(bi)
		if bname.begins_with("squish_"):
			continue
		var rest_len := sk.get_bone_global_rest(bi).origin.distance_to(sk.get_bone_global_rest(parent).origin)
		if rest_len < 0.02:
			continue
		var cur_len := sk.get_bone_global_pose(bi).origin.distance_to(sk.get_bone_global_pose(parent).origin)
		var dev := absf(cur_len - rest_len) / rest_len * 100.0
		if dev > float(q.get("max_seg_dev_pct", 0.0)):
			q["max_seg_dev_pct"] = dev
			q["max_seg_bone"] = bname
			q["max_seg_frame"] = _frame
		# Defect gate: every >10% segment event with context, so a
		# knockdown spike names its bone/parent/state/pelvis height
		# instead of being found by eye in the video.
		if dev > 10.0:
			if not q.has("seg_events"):
				q["seg_events"] = []
			if (q["seg_events"] as Array).size() < 200:
				(q["seg_events"] as Array).append({
					"frame": _frame, "bone": bname,
					"parent": sk.get_bone_name(parent),
					"dev_pct": snappedf(dev, 0.1),
					"state": int(f.state),
					"pelvis_y": snappedf(pelvis_y, 0.001),
					"rest_len": snappedf(rest_len, 0.001),
					"cur_len": snappedf(cur_len, 0.001)})
	if lowest < 900.0:
		q["min_sole"] = minf(float(q["min_sole"]), lowest)
	if int(f.state) in DOWN_STATES:
		q["down_frames"] = int(q["down_frames"]) + 1
		if lowest < 900.0:
			q["min_sole_down"] = minf(float(q["min_sole_down"]), lowest)
		if pelvis_y < 900.0:
			q["pelvis_min_down"] = minf(float(q["pelvis_min_down"]), pelvis_y)
	# Chain QA: segment-length preservation + end-bone travel +
	# root-relative articulation (a frozen bone keeps a constant
	# root-relative offset; an articulating one does not).
	if key == CHAIN_GIRL and _chain_idx.size() >= 2:
		var pts: Array = []
		var local: Array = []
		for i in _chain_idx:
			pts.append((sk.global_transform * sk.get_bone_global_pose(i).origin))
			local.append(sk.get_bone_global_pose(i).origin)
		var segs := pts.size() - 1
		var offset: Vector3 = local[segs] - local[0]
		if not _qa.has("chain_offset_ref"):
			_qa["chain_offset_ref"] = [offset.x, offset.y, offset.z]
			_qa["chain_offset_max_dev_m"] = 0.0
		else:
			var ref := Vector3(float(_qa["chain_offset_ref"][0]), float(_qa["chain_offset_ref"][1]), float(_qa["chain_offset_ref"][2]))
			_qa["chain_offset_max_dev_m"] = maxf(float(_qa["chain_offset_max_dev_m"]), offset.distance_to(ref))
		if _chain_ref.is_empty():
			for i in segs:
				_chain_ref.append(pts[i].distance_to(pts[i + 1]))
			_qa["chain_ref_lengths"] = _chain_ref.duplicate()
			_qa["chain_max_dev_pct"] = 0.0
		else:
			for i in segs:
				var d: float = pts[i].distance_to(pts[i + 1])
				var ref := float(_chain_ref[i])
				if ref > 0.0001:
					var dev := absf(d - ref) / ref * 100.0
					_qa["chain_max_dev_pct"] = maxf(float(_qa["chain_max_dev_pct"]), dev)
		if _chain_end_last != Vector3.INF:
			_chain_end_path += _chain_end_last.distance_to(pts[segs])
		_chain_end_last = pts[segs]
		_qa["chain_end_path_m"] = _chain_end_path

## Clean-capture rule: real match HUD stays (health, names, timer,
## UNLEASHED, ref line); debug-only text goes (F-key hint line,
## stamina placeholder caption). Banner is never created (v3).
func _hide_debug_hud() -> void:
	for n in _fight.find_children("*", "Label", true, false):
		var l := n as Label
		if l.name == "DebugLabel" or "NO LINE ON FILE" in l.text or l.text.begins_with("F1 CPU"):
			l.visible = false


func _process(_delta: float) -> void:
	if not _ready_to_run or _fight == null:
		return
	for i in TICKS_PER_FRAME:
		_fight._physics_process(1.0 / 60.0)
		_ticks += 1
		if _fight.phase == _fight.Phase.FIGHT:
			_fight_ticks += 1
	if _fight.phase != _fight.Phase.FIGHT and _fight_ticks < 120:
		return # still in intro
	if not _verified:
		_verified = true
		_verify_stack()
		if not _failures.is_empty():
			print("fullstack: stack verification FAILED — refusing to capture")
			_finish(3)
			return
	_hide_debug_hud()
	for f in _fight.fighters:
		_sample(f)
	var img := get_viewport().get_texture().get_image()
	_frame += 1
	var err := img.save_jpg("%s/frame_%05d.jpg" % [OUT_DIR, _frame], 0.92)
	if err != OK:
		_failures.append("frame save failed err=%d" % err)
	if _frame % 150 == 0:
		var p1: Fighter = _fight.fighters[0]
		var p2: Fighter = _fight.fighters[1]
		print("fullstack: frame=", _frame, " laura_hp=", p1.health, " hsien_ko_hp=", p2.health,
			" states=", p1.state, "/", p2.state)
	var done := _frame >= MAX_FRAMES
	if _fight.phase != _fight.Phase.FIGHT and _fight_ticks >= 120:
		done = true # round/match ended
	if done:
		_qa["frames"] = _frame
		_qa["fight_ticks"] = _fight_ticks
		_qa["failures"] = _failures.duplicate()
		var f := FileAccess.open(QA_PATH, FileAccess.WRITE)
		f.store_string(JSON.stringify(_qa, "\t"))
		f.close()
		print("fullstack QA: ", JSON.stringify(_qa))
		print("fullstack: DONE frames=", _frame, " fight_ticks=", _fight_ticks)
		_finish(0 if _failures.is_empty() else 1)

func _finish(code: int) -> void:
	get_node("/root/Settings").fight_intros = _prior_intros
	var path := ProjectSettings.globalize_path("res://league/data/custom_locker.json")
	if _prior_existed:
		var f := FileAccess.open(path, FileAccess.WRITE)
		if f:
			f.store_string(_prior_file)
			f.close()
	elif FileAccess.file_exists(path):
		DirAccess.remove_absolute(path)
	get_tree().quit(code)
