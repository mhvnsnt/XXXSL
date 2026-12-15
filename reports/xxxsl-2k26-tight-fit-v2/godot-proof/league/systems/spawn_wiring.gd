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

## Attach everything. Returns a wiring dict kept by the spawn site:
## {model_key, chains, simulators, identity, self_collision, profile}
static func attach_all(inst: Node, model_key: String = "") -> Dictionary:
	var wiring := {"model_key": model_key, "chains": 0, "simulators": [],
			"identity": null, "self_collision": null, "profile": {}}
	if inst == null:
		return wiring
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
	# 2. Self-collision v2 where the rig matches its fitted colliders.
	if _supports_self_collision(body):
		var sc: SkeletonModifier3D = SelfCollisionV2Lib.new()
		sc.name = "SelfCollisionV2"
		body.add_child(sc)
		wiring["self_collision"] = sc
	else:
		print("SpawnWiring: ", model_key,
				" self-collision skipped (rig not DAZ-named; per-girl fit owed)")
	# 3. Movement identity profile (default stance if no own profile).
	var profile: Dictionary = _load_profiles().get(model_key, {})
	wiring["profile"] = profile
	if not profile.is_empty():
		var mi: SkeletonModifier3D = MovementIdentityLib.new()
		mi.name = "MovementIdentity"
		body.add_child(mi)
		mi.setup(profile)
		wiring["identity"] = mi
	print("SpawnWiring: ", model_key, " chains=", wiring["chains"],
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
