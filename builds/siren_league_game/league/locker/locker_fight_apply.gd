class_name LockerFightApply
extends RefCounted
## Fight-side reader for Locker state — the DEV-UI-01 fix.
##
## The 2K-package rule (LOCKER.md / STATS_SYSTEM.md): what you build in
## the Locker is what enters the match. Before this wiring, bouts read
## only the shipped CharacterData resources; the saved locker state in
## LeagueData (league/data/custom_locker.json) never reached the ring.
##
## Two halves, both hooked from the fighter module with one line each:
##   * Stats — Fighter.setup() calls effective_character_data(): when
##     her locker profile carries stat re-tune overrides, the bout runs
##     on a DUPLICATE of her CharacterData whose fight numbers are
##     re-derived from her live core line (LeagueData.effective_core).
##     The shipped resource is never mutated, so the roster, select
##     screens and other matches keep the shipped line. Derivation is
##     the STATS_SYSTEM bridge the shipped .tres files already follow:
##     health pool = 850 + Mass x 2.5, power/speed ratings = core / 100,
##     locomotion speeds scale with the speed-rating ratio so her
##     shipped tuning survives proportionally.
##   * Look — FighterModel.build() calls apply_look(): her saved
##     current look (attire / accessories / sports gear, the three
##     independent systems of ATTIRE_SYSTEM.md) is laid over the spawned
##     model: in-GLB pieces toggle by the same node matching the Locker
##     screen uses, gear-library pieces attach to her skeleton with
##     BoneAttachment3D exactly as the Locker attaches them. Pieces she
##     does not own are never faked; unresolved pieces are reported.
##
## Everything null-safes when the LeagueData autoload is absent (tool
## scenes run the fighter module without it): no locker state, no-op.

const WEARABLE := ["attire", "accessory", "gear"]
const GEAR_LIBRARY_PATH := "res://league/data/gear_library.json"

## Defect gate (2026-12-14): nodes that must NEVER render, whatever the
## look — exporter artifacts and duplicate source variants. "Plane" is
## a 2 m backdrop quad baked into Mileena/Marisa; "blank*" are Esau /
## Hsien-Ko clamped-variant duplicate bodies; the Futa bodies duplicate
## the Fem/Female body in the same space; Esau keeps ONE body set (the
## complex-tail variant, BodyHDTail + its blank with the eyes) and the
## plain Body set hides; Mileena/Marisa keep ONE hair each. Keys are
## punctuation-free node names (see _norm_key).
const ALWAYS_HIDE := {
	"plane": true,
	"lilithbodyfuta": true, "0bodyfuta": true,
	"mileenaxhair2": true, "2hair": true,
}
const ALWAYS_HIDE_BY_SLUG := {
	"esau": {"bodydmx": true, "blank": true},
	"hsien_ko": {"blank": true},
}

static var _gear_library: Dictionary = {}

# ------------------------------------------------------------ LeagueData

static func _ld() -> Node:
	var tree := Engine.get_main_loop() as SceneTree
	if tree == null or tree.root == null:
		return null
	return tree.root.get_node_or_null("LeagueData")

## Her league slug for a bout CharacterData: the fighter id IS the slug
## for every league girl except Laura (fighter id "laura", package slug
## "laura_matsuda"); the general rule is the model file — the package
## whose GLB the bout resource points at is hers. Stock 3D Fighter
## characters have no package and return "".
static func slug_for_character(data: CharacterData) -> String:
	var ld := _ld()
	if ld == null or data == null:
		return ""
	if not (ld.package_of(String(data.id)) as Dictionary).is_empty():
		return String(data.id)
	if data.model_scene != null:
		var glb := data.model_scene.resource_path
		for slug in ld.package_slugs():
			var pkg: Dictionary = ld.package_of(String(slug))
			if String((pkg.get("model", {}) as Dictionary).get("glb", "")) == glb:
				return String(slug)
	return ""

# ---------------------------------------------------------------- stats

static func _pyround(x: float) -> int:
	# Python round() is half-even; matches locker.gd's derivation.
	var f := floorf(x)
	var d := x - f
	if d < 0.5:
		return int(f)
	if d > 0.5:
		return int(f) + 1
	return int(f) if int(f) % 2 == 0 else int(f) + 1

## The CharacterData the bout should run on: `data` itself when she has
## no locker re-tune; a duplicate carrying the re-derived fight numbers
## when she does. The applied numbers ride on the duplicate as metadata
## ("locker_applied") so tests and proof captures can read them back.
static func effective_character_data(data: CharacterData) -> CharacterData:
	var ld := _ld()
	if ld == null or data == null:
		return data
	var slug := slug_for_character(data)
	if slug == "":
		return data
	var overrides: Dictionary = ld.locker_profile(slug).get("stat_overrides", {})
	if overrides.is_empty():
		return data
	var core: Dictionary = ld.effective_core(slug)
	var dup := data.duplicate() as CharacterData
	var applied := {"slug": slug, "overrides": overrides.duplicate()}
	if overrides.has("Mass") and core.has("Mass"):
		dup.max_health = _pyround(850.0 + float(core["Mass"]) * 2.5)
		applied["max_health"] = dup.max_health
	if overrides.has("Power") and core.has("Power"):
		dup.power_rating = clampf(float(core["Power"]) / 100.0, 0.0, 1.0)
		applied["power_rating"] = dup.power_rating
	if overrides.has("Speed") and core.has("Speed"):
		var new_rating := clampf(float(core["Speed"]) / 100.0, 0.0, 1.0)
		if data.speed_rating > 0.001:
			var ratio := new_rating / data.speed_rating
			dup.walk_speed = data.walk_speed * ratio
			dup.back_walk_speed = data.back_walk_speed * ratio
			dup.dash_speed = data.dash_speed * ratio
		dup.speed_rating = new_rating
		applied["speed_rating"] = dup.speed_rating
	dup.set_meta("locker_applied", applied)
	print("LockerFightApply: %s enters with locker re-tune %s -> health %d, power %.2f, speed %.2f"
		% [slug, str(overrides), dup.max_health, dup.power_rating, dup.speed_rating])
	return dup

## The locker numbers a bout CharacterData carries ({} = shipped line).
static func applied_report(data: CharacterData) -> Dictionary:
	if data != null and data.has_meta("locker_applied"):
		return data.get_meta("locker_applied")
	return {}

# ----------------------------------------------------------------- look

static func _norm_key(s: String) -> String:
	# Same punctuation-free matching as the Locker screen: the runtime
	# GLTF loader rewrites dotted node names ("L.Top" arrives as
	# "L_Top"), so case and non-alphanumerics are ignored on both sides.
	var out := ""
	for ch in s.to_lower():
		if (ch >= "a" and ch <= "z") or (ch >= "0" and ch <= "9"):
			out += ch
	return out

static func _mesh_instances(root: Node) -> Array:
	var out: Array = []
	if root is MeshInstance3D:
		out.append(root)
	for c in root.get_children():
		out.append_array(_mesh_instances(c))
	return out

static func _gear_lib() -> Dictionary:
	if _gear_library.is_empty() and FileAccess.file_exists(GEAR_LIBRARY_PATH):
		var parsed: Variant = JSON.parse_string(FileAccess.get_file_as_string(GEAR_LIBRARY_PATH))
		if parsed is Dictionary:
			_gear_library = parsed
	return _gear_library

## Lay her saved locker look over a spawned bout model. `body_root` is
## the model's own GLB instance (FighterModel's body — never the hidden
## retarget rig), `skeleton` her body skeleton for gear attachments.
## Returns a report Dictionary: {applied, slug, set, on, off,
## unresolved, externals}. When she HAS a saved look, state per piece
## = her saved current over the attire map's defaults — exactly the
## state the Locker screen opens with. When she has NO saved look,
## the attire map's defaults ARE her baseline look and are applied:
## "model as built" rendered every source variant stacked at once
## (duplicate bodies, both outfit sets, both hairs, artifact planes —
## the 2026-12-14 defect hunt), which is never a look anyone chose.
## Artifact / duplicate-variant nodes (ALWAYS_HIDE) hide under every
## look, saved or not.
static func apply_look(body_root: Node, skeleton: Skeleton3D, data: CharacterData) -> Dictionary:
	var report := {"applied": false, "slug": "", "set": 0, "on": 0, "off": 0,
		"unresolved": [], "externals": [], "defect_hidden": []}
	if body_root == null:
		return report
	# Defect gate first, unconditionally: artifact / duplicate-variant
	# nodes must never render even when LeagueData is absent, the slug
	# does not resolve, or she has no attire map. (2026-12-14 fix: the
	# hide used to sit behind those early returns, so a missing locker
	# state rendered every variant stacked — the defect itself.)
	var ld := _ld()
	var slug := slug_for_character(data) if data != null else ""
	report["slug"] = slug
	var hide_slug_early: Dictionary = ALWAYS_HIDE_BY_SLUG.get(slug, {})
	for mi in _mesh_instances(body_root):
		var m := mi as MeshInstance3D
		if ALWAYS_HIDE.has(_norm_key(m.name)) or hide_slug_early.has(_norm_key(m.name)):
			m.visible = false
			(report["defect_hidden"] as Array).append(m.name)
	if ld == null or data == null or slug == "":
		return report
	var attire: Dictionary = ld.attire_of(slug)
	var pieces: Array = attire.get("pieces", [])
	if pieces.is_empty():
		return report
	var current: Dictionary = ld.locker_profile(slug).get("current", {})
	# Index her live meshes the same way the Locker screen does.
	var by_key: Dictionary = {}
	var hide_slug: Dictionary = ALWAYS_HIDE_BY_SLUG.get(slug, {})
	for mi in _mesh_instances(body_root):
		var m := mi as MeshInstance3D
		by_key[m.name] = m
		by_key[m.name.strip_edges()] = m
		by_key[_norm_key(m.name)] = m
		if m.mesh != null and m.mesh.resource_name != "":
			by_key[m.mesh.resource_name] = m
			by_key[_norm_key(m.mesh.resource_name)] = m
		# Defect gate: artifacts / duplicate variants never render
		# (already hidden above; re-assert without double-reporting).
		if ALWAYS_HIDE.has(_norm_key(m.name)) or hide_slug.has(_norm_key(m.name)):
			m.visible = false
	for p in pieces:
		var piece := p as Dictionary
		if String(piece.get("system", "")) not in WEARABLE:
			continue # body pieces are her, not a look choice
		var node_name := String(piece.get("node", ""))
		var on := bool(current.get(node_name, bool(piece.get("default_on", true))))
		if ALWAYS_HIDE.has(_norm_key(node_name)) or hide_slug.has(_norm_key(node_name)):
			on = false # defect gate wins over any look
		report["set"] = int(report["set"]) + 1
		if on:
			report["on"] = int(report["on"]) + 1
		else:
			report["off"] = int(report["off"]) + 1
		var found: MeshInstance3D = null
		if by_key.has(node_name):
			found = by_key[node_name]
		elif by_key.has(node_name.strip_edges()):
			found = by_key[node_name.strip_edges()]
		elif by_key.has(_norm_key(node_name)):
			found = by_key[_norm_key(node_name)]
		if found != null:
			found.visible = on
		elif String(piece.get("external", "")) != "" and skeleton != null:
			var attach := _attach_external(body_root, skeleton, slug, piece)
			if attach != null:
				attach.visible = on
				(report["externals"] as Array).append(node_name)
			else:
				(report["unresolved"] as Array).append(node_name)
		else:
			(report["unresolved"] as Array).append(node_name)
	report["applied"] = true
	print("LockerFightApply: %s locker look in the ring — %d pieces set (%d on, %d off), externals %s, unresolved %s"
		% [slug, int(report["set"]), int(report["on"]), int(report["off"]),
			str(report["externals"]), str(report["unresolved"])])
	return report

## Gear-library pieces (helmet, pads, gloves, cleats...) are not in her
## GLB: hang the library scene on her skeleton with a BoneAttachment3D,
## the Locker screen's own method (league/locker/locker.gd). Her source
## bone names are never renamed — the fit names the bone it wants and
## matching runs on the punctuation-free key.
static func _attach_external(body_root: Node, skeleton: Skeleton3D, slug: String, piece: Dictionary) -> BoneAttachment3D:
	var node_name := String(piece.get("node", ""))
	var gear_id := String(piece.get("external", ""))
	var lib := _gear_lib()
	var entry: Dictionary = (lib.get("pieces", {}) as Dictionary).get(gear_id, {})
	if entry.is_empty():
		return null
	var attach_name := "GearAttach_" + _norm_key(node_name)
	var existing := skeleton.find_child(attach_name, false, false)
	if existing != null:
		return existing as BoneAttachment3D
	var fit: Dictionary = entry.duplicate()
	var slug_fits: Dictionary = (lib.get("fits", {}) as Dictionary).get(slug, {})
	if slug_fits.has(gear_id):
		var over: Dictionary = slug_fits[gear_id]
		for k in over.keys():
			fit[k] = over[k]
	var candidates: Array = [String(fit.get("bone", ""))]
	candidates.append_array(fit.get("bone_aliases", []))
	var bone_name := ""
	for cand in candidates:
		var want := _norm_key(String(cand))
		if want == "":
			continue
		for i in skeleton.get_bone_count():
			if _norm_key(skeleton.get_bone_name(i)) == want:
				bone_name = skeleton.get_bone_name(i)
				break
		if bone_name != "":
			break
	if bone_name == "":
		return null
	var model_path := String(fit.get("model", ""))
	var inst: Node3D = null
	if ResourceLoader.exists(model_path):
		var ps: PackedScene = load(model_path)
		if ps != null:
			inst = ps.instantiate() as Node3D
	if inst == null:
		var doc := GLTFDocument.new()
		var state := GLTFState.new()
		if doc.append_from_file(ProjectSettings.globalize_path(model_path), state) == OK:
			inst = doc.generate_scene(state) as Node3D
	if inst == null:
		return null
	var ba := BoneAttachment3D.new()
	ba.name = attach_name
	ba.bone_name = bone_name
	skeleton.add_child(ba)
	ba.add_child(inst)
	var pos: Array = fit.get("position", [0.0, 0.0, 0.0])
	var rot: Array = fit.get("rotation_degrees", [0.0, 0.0, 0.0])
	if pos.size() == 3:
		inst.position = Vector3(float(pos[0]), float(pos[1]), float(pos[2]))
	if rot.size() == 3:
		inst.rotation_degrees = Vector3(float(rot[0]), float(rot[1]), float(rot[2]))
	inst.scale = Vector3.ONE * float(fit.get("scale", 1.0))
	return ba
