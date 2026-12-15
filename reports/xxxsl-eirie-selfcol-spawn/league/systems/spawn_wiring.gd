class_name SpawnWiring
extends RefCounted
## Central spawn wiring for XXXSL (Dec 14 2026).
##
## Every girl spawned anywhere (hub player/guest/walker, match body,
## creator preview) goes through attach_all() so she always gets:
##   1. PhysicsAttach spring chains (hair/wing/veil/cloth/tail) with
##      body + leg collision spheres and a floor collision plane.
##      Cloth preset is the Dec 14 tuned one (stiffness 0.25, drag
##      0.45, gravity 0.7, joint radius 0.10) that measured zero
##      leg-through-dress penetration frames on Lilith.
##   2. SelfCollisionV2 pose correction (hands/forearms/thighs kept
##      out of her own mesh) — only on rigs carrying the DAZ bone
##      names its mesh-fitted colliders were measured on; other rigs
##      are skipped with a log line until per-girl collider fits land
##      (never guess colliders: v1's wrong-size colliders reported
##      "clear" while hands were 10cm inside the mesh).
##   3. MovementIdentity additive profile (per-girl posture/sway/
##      stride/arm-swing/tempo from league/data/animation_profiles.json)
##      over the shared approved Idle/Walk default stance.
## No bones stripped, clips untouched, model scale must stay 1
## (scaled Skeleton3D breaks SpringBoneSimulator3D — Godot docs;
## height variation belongs in morphs/root, not skeleton scale).
##
## Usage at a spawn site:
##   var wiring := SpawnWiring.attach_all(inst, "lilith")
##   # per frame / on clip change:
##   SpawnWiring.set_mode(wiring, "walk", phase_0_to_1)
## model_key = lowercase girl key used for PhysicsAttach overrides
## and the movement profile lookup; unknown keys get default stance.

const PhysicsAttachLib := preload("res://league/systems/physics_attach.gd")
const SelfCollisionV2Lib := preload("res://league/systems/self_collision_v2.gd")
const MovementIdentityLib := preload("res://league/systems/movement_identity.gd")
const PROFILES_PATH := "res://league/data/animation_profiles.json"

# Bones SelfCollisionV2's colliders were mesh-fitted against (Eirie).
const SELF_COLLISION_BONES := ["hip", "abdomenLower", "abdomenUpper",
	"chestLower", "chestUpper", "lShldrBend", "rShldrBend",
	"lForearmBend", "rForearmBend", "lHand", "rHand",
	"lThighBend", "rThighBend", "lShin", "rShin"]

static var _profiles: Dictionary = {}

static func _load_profiles() -> Dictionary:
	if not _profiles.is_empty():
		return _profiles
	if FileAccess.file_exists(PROFILES_PATH):
		var parsed: Variant = JSON.parse_string(
				FileAccess.get_file_as_string(PROFILES_PATH))
		if parsed is Dictionary:
			_profiles = parsed.get("profiles", {})
	return _profiles

static func skeletons_of(inst: Node) -> Array:
	var out: Array = []
	var stack: Array[Node] = [inst]
	while not stack.is_empty():
		var cur: Node = stack.pop_back()
		if cur is Skeleton3D:
			out.append(cur)
		for c in cur.get_children():
			stack.append(c)
	return out

## The body skeleton = most bones (hair/lash skeletons are smaller).
static func body_skeleton(inst: Node) -> Skeleton3D:
	var best: Skeleton3D = null
	for sk in skeletons_of(inst):
		if best == null or (sk as Skeleton3D).get_bone_count() > best.get_bone_count():
			best = sk
	return best

static func _supports_self_collision(sk: Skeleton3D) -> bool:
	for b in SELF_COLLISION_BONES:
		if sk.find_bone(b) == -1:
			return false
	return true

## --- Multi-skeleton remap (Dec 15, Eirie arms/hair lane) ---
## Many girl GLBs carry extra skeleton COPIES (hair, eyelashes) that no
## animation channel drives: hair floats off a bald head in walk, and
## gear fitted against the body skeleton must bind to that skeleton.
## Every spawn therefore remaps, by bone NAME, any skinned mesh that is
## not already on the body (largest) skeleton onto the body skeleton.
## Own meshes (hair/lashes inside the girl GLB) get bind poses reset to
## the body skeleton's global rest inverse; separate gear GLBs keep
## their authored bind poses (tight-fit proven) and only retarget.
static func glb_joint_names(path: String) -> Dictionary:
	var out := {}
	var f := FileAccess.open(path, FileAccess.READ)
	if f == null:
		return out
	var buf := f.get_buffer(f.get_length())
	if buf.size() < 20:
		return out
	var ln := buf.decode_u32(12)
	var parsed: Variant = JSON.parse_string(
			buf.slice(20, 20 + ln).get_string_from_utf8())
	if not (parsed is Dictionary):
		return out
	var nodes: Array = parsed.get("nodes", [])
	var skins: Array = parsed.get("skins", [])
	for n in nodes:
		if n.has("mesh") and n.has("skin"):
			var names: Array = []
			for j in skins[int(n["skin"])].get("joints", []):
				names.append(String(nodes[int(j)].get("name", "")))
			out[String(n.get("name", ""))] = names
	return out

static func _meshes_of(inst: Node) -> Array:
	var out: Array = []
	var stack: Array[Node] = [inst]
	while not stack.is_empty():
		var cur: Node = stack.pop_back()
		if cur is MeshInstance3D:
			out.append(cur)
		for c in cur.get_children():
			stack.append(c)
	return out

## Remap one mesh's binds by name onto the body skeleton.
## reset_bind_pose=true for the girl's own hair/lash meshes,
## false for fitted gear (authored poses kept).
static func remap_mesh(mi: MeshInstance3D, body: Skeleton3D,
		jnames: Array, reset_bind_pose: bool, label: String) -> int:
	if mi.skin == null or jnames.is_empty():
		return -1
	mi.skeleton = mi.get_path_to(body)
	var miss := 0
	for bi in mini(mi.skin.get_bind_count(), jnames.size()):
		var idx := body.find_bone(String(jnames[bi]))
		if idx >= 0:
			mi.skin.set_bind_bone(bi, idx)
			mi.skin.set_bind_name(bi, String(jnames[bi]))
			if reset_bind_pose:
				mi.skin.set_bind_pose(bi,
						body.get_bone_global_rest(idx).affine_inverse())
		else:
			miss += 1
	print("SpawnWiring BINDREMAP ", label, " mesh=", mi.name,
			" binds=", mi.skin.get_bind_count(), " miss=", miss)
	return miss

## Remap the girl's own meshes that sit on skeleton copies (hair,
## eyelashes) onto the animated body skeleton. Returns count remapped.
static func remap_own_meshes(inst: Node, glb_path: String) -> int:
	var body := body_skeleton(inst)
	if body == null or glb_path == "":
		return 0
	var joint_map := glb_joint_names(glb_path)
	var count := 0
	for mi in _meshes_of(inst):
		var m := mi as MeshInstance3D
		if m.skin == null:
			continue
		var cur: Node = m.get_node_or_null(m.skeleton) if m.skeleton != NodePath("") else null
		if cur == body:
			continue
		if remap_mesh(m, body, joint_map.get(String(m.name), []),
				true, "own") >= 0:
			count += 1
	return count

## Remap a separate fitted-gear GLB instance onto the girl's body
## skeleton, keeping authored bind poses.
static func remap_gear(gear: Node, body: Skeleton3D,
		glb_path: String) -> int:
	var joint_map := glb_joint_names(glb_path)
	var count := 0
	for mi in _meshes_of(gear):
		var m := mi as MeshInstance3D
		var jnames: Array = joint_map.get(String(m.name), [])
		if jnames.is_empty() and joint_map.size() > 0:
			jnames = joint_map.values()[0]
		if remap_mesh(m, body, jnames, false, "gear") >= 0:
			count += 1
	return count

## Attach everything. Returns a wiring dict kept by the spawn site:
## {model_key, chains, simulators, identity, self_collision, profile,
##  remapped}
## glb_path = the girl GLB's res:// path, needed for the multi-
## skeleton remap; pass it at every spawn site.
static func attach_all(inst: Node, model_key: String = "",
		glb_path: String = "") -> Dictionary:
	var wiring := {"model_key": model_key, "chains": 0, "simulators": [],
			"identity": null, "self_collision": null, "profile": {},
			"remapped": 0}
	if inst == null:
		return wiring
	# 0. Multi-skeleton remap FIRST, so hair/lashes ride the animated
	#    body skeleton (never float off a bald head in walk).
	wiring["remapped"] = remap_own_meshes(inst, glb_path)
	# 1. Spring physics on EVERY skeleton (body, hair, lashes...),
	#    floor plane so chains rest on the ground, never through it.
	for sk in skeletons_of(inst):
		var res: Dictionary = PhysicsAttachLib.attach(sk, model_key, true)
		wiring["chains"] = int(wiring["chains"]) + res.chains.size()
		if res.simulator != null:
			wiring["simulators"].append(res.simulator)
			if ClassDB.class_exists("SpringBoneCollisionPlane3D"):
				var pc: Node3D = ClassDB.instantiate("SpringBoneCollisionPlane3D")
				pc.name = "SpringCol_Floor"
				res.simulator.add_child(pc)
	var body := body_skeleton(inst)
	if body == null:
		print("SpawnWiring: ", model_key, " no skeleton, physics only")
		return wiring
	# 2. Movement identity profile FIRST (posture/sway), so the
	#    self-collision correction below is the final pose layer and
	#    nothing re-poses arms back into the hips after it.
	var profile: Dictionary = _load_profiles().get(model_key, {})
	wiring["profile"] = profile
	if not profile.is_empty():
		var mi: SkeletonModifier3D = MovementIdentityLib.new()
		mi.name = "MovementIdentity"
		body.add_child(mi)
		mi.setup(profile)
		wiring["identity"] = mi
	# 3. Self-collision v2 LAST where the rig matches its fitted
	#    colliders. Dec 15 tuning, by eye: margin -0.018 still read
	#    as arms phasing through hips; +0.006 chicken-winged the
	#    elbows up. -0.004 (4mm flesh contact) + capped correction
	#    keeps a natural hang with hands visibly outside the mesh.
	if _supports_self_collision(body):
		var sc: SkeletonModifier3D = SelfCollisionV2Lib.new()
		sc.name = "SelfCollisionV2"
		sc.margin = -0.004
		sc.max_shoulder_deg = 24.0
		sc.max_elbow_deg = 16.0
		sc.max_leg_deg = 4.0
		body.add_child(sc)
		wiring["self_collision"] = sc
	else:
		print("SpawnWiring: ", model_key,
				" self-collision skipped (rig not DAZ-named; per-girl fit owed)")
	print("SpawnWiring: ", model_key, " chains=", wiring["chains"],
			" remapped=", wiring["remapped"],
			" self_collision=", wiring["self_collision"] != null,
			" identity=", wiring["identity"] != null)
	return wiring

## Drive identity mode/phase + clip tempo from the locomotion driver.
## phase = walk cycle 0..1 (from clip position / length).
static func set_mode(wiring: Dictionary, mode: String, phase: float = 0.0) -> void:
	var mi: Variant = wiring.get("identity")
	if mi != null and is_instance_valid(mi):
		mi.mode = mode
		mi.phase = phase

static func tempo_of(wiring: Dictionary) -> float:
	return float((wiring.get("profile", {}) as Dictionary).get("tempo", 1.0))
