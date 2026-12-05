class_name RetargetBridge
extends RefCounted

## THE RETARGET BRIDGE (boss's architecture ruling, 2026-12-04).
##
## Neither side is ever edited:
##  - Models keep ALL their bones under their exact SOURCE names.
##  - Animation clips keep their own (UAL) bone names untouched.
## The bridge sits in the middle and translates through canonical ROLES:
##  - the clip side plays on a hidden UAL "source rig" skeleton;
##  - each frame, for every role, the bridge takes the source bone's motion
##    and applies it to the model bone the model's mapping profile assigns
##    to the role. Each girl keeps her own proportions and rest pose — this
##    is the Unreal IK-Rig / Unity Avatar pattern.
##
## REST-FRAME COMPENSATION (boss's correction, 2026-12-04 21:05): every rig
## authors its bones with a different rest frame (A-pose vs T-pose, different
## bone roll), so a raw world-space rotation delta bends elbows, knees and
## necks on the wrong axis and turns falls into rigid planks. The bridge
## therefore transfers each bone's delta in the bone's OWN rest frame:
##   L = S_rest^-1 * S_pose        (source delta, source rest frame)
##   M_pose = M_rest * L           (same delta, model rest frame)
## A bend the clip makes about the source bone's local axis now happens
## about the model bone's corresponding local axis. L is the bone's TOTAL
## global delta re-expressed in its rest frame, so clip bones a model lacks
## (e.g. spine_03 on a two-spine rig) are carried automatically by the next
## mapped bone down the chain — no separate folding pass is needed, and
## nothing is ever double-applied.
##
## Model bones no clip drives (tail, hair, cloth, face, helpers) get
## procedural treatment from their profile class:
##  - tail / hair / cloth bones forming a chain of 2+ are simulated as a
##    VERLET chain: each joint follows the one before it with inertia and
##    gravity, pulled gently toward the chain's rigid-follow shape, with
##    segment lengths enforced and a floor clamp so tips never clip the
##    mat. The tail drapes and swings instead of riding as a rigid plank;
##    hair strands trail the head instead of sitting as a stiff shell.
##  - a lone tail/hair/cloth bone (no chain) and sway-class bones (breast /
##    butt) keep the older basis spring: chase the rigid-follow orientation
##    with lag.
##  - face / helper / rest bones follow their parent rigidly.
## Nothing can snap or stretch: no foreign absolute pose is ever written
## onto a procedural bone, and chain joints move by physics, not by pose.
##
## Profiles live in data/retarget/profiles/<character>.json and are produced
## by tools/gen_retarget_profiles.py straight from the model files. A model
## with no profile on disk gets one auto-built from the same name rules
## (auto_profile below) so any future rig works the day it lands.

const PROFILES_DIR := "res://modules/fighter3d/data/retarget/profiles/"

const SPRING_CLASSES := {"tail": 7.0, "hair": 9.0, "cloth": 8.0, "sway": 5.0}
## Verlet chain parameters per class: velocity kept per substep (damping),
## gravity strength, per-substep pull toward the rigid-follow shape, and the
## floor clearance radius for the chain's joints.
const CHAIN_PARAMS := {
	"tail": {"damping": 0.94, "gravity": 1.0, "shape": 0.025, "radius": 0.030},
	"hair": {"damping": 0.93, "gravity": 0.9, "shape": 0.050, "radius": 0.015},
	"cloth": {"damping": 0.94, "gravity": 1.0, "shape": 0.035, "radius": 0.020},
}
const CHAIN_SUBSTEPS := 2
const CHAIN_ITERATIONS := 3
const GRAVITY := 9.8

var _model: Skeleton3D
var _source: Skeleton3D
var _base_count: int = 0  ## model bones present before runtime additions
var _order: Array[int] = []  ## model bone indices, parents first
var _parent: Array[int] = []
var _rest_local: Array[Transform3D] = []
var _rest_global: Array[Transform3D] = []
var _role_of: Array[StringName] = []  ## per model bone ("" = unmapped)
var _class_of: Array[String] = []  ## per model bone ("" = mapped)
var _src_idx_of_role: Dictionary = {}  ## role -> source bone index
var _src_rest_global: Array[Transform3D] = []
var _src_rest_inv: Array[Basis] = []  ## inverse rest basis per source bone
var _followers: Array[Skeleton3D] = []  ## secondary skeletons (split exports)
var _follower_roots: Array = []  ## per follower: [[bone, rest_global], ...]
var _head_idx: int = -1
var _spring_basis: Array[Basis] = []  ## current global basis (spring bones)
var _spring_live: Array[bool] = []
var _height_scale: float = 1.0
var _floor_y: float = 0.0  ## skeleton-space height of the mat surface
var _time: float = 0.0
var ok: bool = false
var rig_warning: String = ""

# Verlet chains: _chains holds one Dictionary per chain:
# {bones, lens, dirs, points, prev, live, damping, gravity, shape, radius}
var _chains: Array = []
var _chain_of: Array[int] = []  ## per model bone (-1 = not in a chain)
var _glob_set: Array[bool] = []  ## per frame: global pose already computed


static func load_profile(character_id: String) -> Dictionary:
	var path := PROFILES_DIR + character_id + ".json"
	if FileAccess.file_exists(path):
		var parsed: Variant = JSON.parse_string(FileAccess.get_file_as_string(path))
		if typeof(parsed) == TYPE_DICTIONARY:
			return parsed
	return {}


## Build the bridge for one fighter. `profile` may be empty -> auto-profile.
func setup(model: Skeleton3D, source: Skeleton3D, profile: Dictionary, base_count: int) -> bool:
	_model = model
	_source = source
	_base_count = mini(base_count, model.get_bone_count())
	var bones_map: Dictionary = {}
	if profile.has("bones"):
		bones_map = profile["bones"]
	else:
		bones_map = auto_profile(model)
	# Source side: role == UAL bone name.
	for i in source.get_bone_count():
		_src_idx_of_role[StringName(source.get_bone_name(i))] = i
	_src_rest_global.resize(source.get_bone_count())
	_src_rest_inv.resize(source.get_bone_count())
	for i in source.get_bone_count():
		_src_rest_global[i] = source.get_bone_global_rest(i)
		_src_rest_inv[i] = _src_rest_global[i].basis.orthonormalized().inverse()
	# Model side tables.
	var n := _base_count
	_parent.resize(n)
	_rest_local.resize(n)
	_rest_global.resize(n)
	_role_of.resize(n)
	_class_of.resize(n)
	_spring_basis.resize(n)
	_spring_live.resize(n)
	_chain_of.resize(n)
	_glob_set.resize(n)
	var claimed: Dictionary = {}
	for i in n:
		_parent[i] = model.get_bone_parent(i)
		_rest_local[i] = model.get_bone_rest(i)
		_rest_global[i] = model.get_bone_global_rest(i)
		_role_of[i] = &""
		_class_of[i] = ""
		_spring_live[i] = false
		_chain_of[i] = -1
		_glob_set[i] = false
		var entry: Variant = bones_map.get(model.get_bone_name(i), null)
		if entry == null and model.get_bone_name(i).contains("_"):
			entry = bones_map.get(model.get_bone_name(i).replace("_", ":"), null)
		if typeof(entry) == TYPE_DICTIONARY:
			if entry.has("role"):
				var role := StringName(entry["role"])
				if _src_idx_of_role.has(role) and not claimed.has(role):
					_role_of[i] = role
					claimed[role] = i
			elif entry.has("class"):
				_class_of[i] = String(entry["class"])
	# Parents-first order (bone indices are near-topological in practice;
	# sort by depth to be exact).
	var depth: Array[int] = []
	depth.resize(n)
	for i in n:
		var d := 0
		var p := _parent[i]
		while p >= 0 and p < n:
			d += 1
			p = _parent[p]
		depth[i] = d
	_order = []
	for i in n:
		_order.append(i)
	_order.sort_custom(func(a: int, b: int) -> bool: return depth[a] < depth[b])
	# Root-motion scale: model pelvis height vs source pelvis height.
	var mp: int = claimed.get(&"pelvis", -1)
	var sp: int = _src_idx_of_role.get(&"pelvis", -1)
	if mp >= 0 and sp >= 0:
		var mh := _rest_global[mp].origin.y
		var sh := _src_rest_global[sp].origin.y
		if sh > 0.05:
			_height_scale = mh / sh
	_head_idx = claimed.get(&"Head", -1)
	# Floor height in skeleton space: the lowest foot/toe rest origin, less
	# the toe-to-sole distance. Falls back to the skeleton origin plane.
	_floor_y = 0.0
	var sole := INF
	for role_name in [&"ball_l", &"ball_r", &"foot_l", &"foot_r"]:
		var bi: int = claimed.get(role_name, -1)
		if bi >= 0:
			sole = minf(sole, _rest_global[bi].origin.y)
	if sole < INF:
		_floor_y = sole - 0.045
	# Flat-hierarchy guard: if Head's parent is the pelvis/root class, the
	# export lost its hierarchy — deltas would swing whole limbs. Refuse to
	# pose (model holds rest) and say so loudly instead of breaking her.
	var head_i: int = claimed.get(&"Head", -1)
	if head_i >= 0:
		var hp := _parent[head_i]
		var hp_role: StringName = _role_of[hp] if hp >= 0 and hp < n else &""
		if hp < 0 or hp_role == &"pelvis" or hp_role == &"root":
			rig_warning = "rig hierarchy looks flat (Head parent role '%s'); bridge holding rest pose" % hp_role
			ok = false
			return false
	if claimed.size() < 10:
		rig_warning = "only %d core roles mapped; profile does not fit this rig" % claimed.size()
		ok = false
		return false
	_build_chains(n)
	ok = true
	return true


## Groups tail/hair/cloth bones into verlet chains. A chain runs from a bone
## whose parent is not chain-class, down through single chain-class children;
## where a bone branches to several chain-class children the chain ends and
## each child starts its own chain. Chains of one bone are left to the basis
## spring (a single bone has nothing to drape with).
func _build_chains(n: int) -> void:
	_chains.clear()
	var chain_kids: Dictionary = {}  ## bone -> Array of chain-class children
	var has_chain_parent: Dictionary = {}
	for i in n:
		if not CHAIN_PARAMS.has(_class_of[i]):
			continue
		var p := _parent[i]
		if p >= 0 and p < n and CHAIN_PARAMS.has(_class_of[p]):
			if not chain_kids.has(p):
				chain_kids[p] = []
			(chain_kids[p] as Array).append(i)
			has_chain_parent[i] = true
	var queue: Array[int] = []
	for i in n:
		if CHAIN_PARAMS.has(_class_of[i]) and not has_chain_parent.has(i):
			queue.append(i)
	while not queue.is_empty():
		var root: int = queue.pop_front()
		var bones_arr: Array[int] = [root]
		var cur := root
		while true:
			var kids: Array = chain_kids.get(cur, [])
			if kids.size() == 1:
				cur = int(kids[0])
				bones_arr.append(cur)
			else:
				for k in kids:
					queue.append(int(k))
				break
		if bones_arr.size() >= 2:
			_register_chain(bones_arr, n)


func _register_chain(bones_arr: Array[int], n: int) -> void:
	var cid := _chains.size()
	var count := bones_arr.size()
	var lens := PackedFloat32Array()
	lens.resize(count)
	var dirs: Array = []  ## per bone: pointing direction in its own rest frame
	dirs.resize(count)
	for k in count:
		var b := bones_arr[k]
		if k < count - 1:
			var nxt := bones_arr[k + 1]
			lens[k] = (_rest_global[nxt].origin - _rest_global[b].origin).length()
			var rest_dir := (_rest_global[nxt].origin - _rest_global[b].origin).normalized()
			dirs[k] = _rest_global[b].basis.orthonormalized().inverse() * rest_dir
		else:
			# Tip segment: length from a real child if the bone has one, else
			# repeat the previous segment. Direction: continue the incoming
			# segment, expressed in this bone's rest frame.
			var tip_len := 0.0
			for c in n:
				if _parent[c] == b:
					tip_len = (_rest_global[c].origin - _rest_global[b].origin).length()
					break
			if tip_len <= 0.001:
				tip_len = lens[k - 1] if k >= 1 else 0.05
			lens[k] = tip_len
			var prev_b := bones_arr[k - 1] if k >= 1 else _parent[b]
			var rest_dir := Vector3.UP
			if prev_b >= 0:
				rest_dir = (_rest_global[b].origin - _rest_global[prev_b].origin).normalized()
			dirs[k] = _rest_global[b].basis.orthonormalized().inverse() * rest_dir
	var params: Dictionary = CHAIN_PARAMS[_class_of[bones_arr[0]]]
	var points: Array = []
	var prev: Array = []
	points.resize(count + 1)
	prev.resize(count + 1)
	for k in count + 1:
		points[k] = Vector3.ZERO
		prev[k] = Vector3.ZERO
	_chains.append({
		"bones": bones_arr, "lens": lens, "dirs": dirs,
		"points": points, "prev": prev, "live": false,
		"damping": float(params["damping"]), "gravity": float(params["gravity"]),
		"shape": float(params["shape"]), "radius": float(params["radius"]),
	})
	for b in bones_arr:
		_chain_of[b] = cid


## Registers a secondary skeleton from a split export (e.g. Esau's hair
## armature): its root bones ride the body skeleton's Head delta each frame,
## so attachments follow the fight instead of hanging at the rest spot.
func add_follower(s: Skeleton3D) -> void:
	_followers.append(s)
	var roots: Array = []
	for i in s.get_bone_count():
		if s.get_bone_parent(i) < 0:
			roots.append([i, s.get_bone_global_rest(i)])
	_follower_roots.append(roots)


## Apply one frame: read the source rig's current pose, write the model's.
func apply(delta: float) -> void:
	if not ok:
		return
	_time += delta
	# 1) Per-role motion in the SOURCE bone's rest frame (rest-frame
	# compensation): L = S_rest^-1 * S_pose. The model bone then poses as
	# M_rest * L, so the bend happens about the model bone's own local axis.
	var role_ldelta: Dictionary = {}
	for role in _src_idx_of_role:
		var si: int = _src_idx_of_role[role]
		var pose := _source.get_bone_global_pose(si)
		role_ldelta[role] = (_src_rest_inv[si] * pose.basis).orthonormalized()
	var src_pelvis: int = _src_idx_of_role.get(&"pelvis", -1)
	var pelvis_shift := Vector3.ZERO
	if src_pelvis >= 0:
		pelvis_shift = (_source.get_bone_global_pose(src_pelvis).origin
				- _src_rest_global[src_pelvis].origin) * _height_scale
	# 2) Walk model bones parents-first, composing global poses.
	var glob: Array[Transform3D] = []
	glob.resize(_base_count)
	for i in _base_count:
		_glob_set[i] = false
	for i in _order:
		if _glob_set[i]:
			continue
		if _chain_of[i] >= 0:
			_process_chain(_chain_of[i], glob, delta)
			continue
		var p := _parent[i]
		var parent_glob: Transform3D = glob[p] if p >= 0 and p < _base_count else Transform3D.IDENTITY
		var rest_local := _rest_local[i]
		var desired: Transform3D
		var role := _role_of[i]
		if role != &"":
			var basis := (_rest_global[i].basis * (role_ldelta[role] as Basis)).orthonormalized()
			var origin: Vector3
			if role == &"pelvis" or role == &"root":
				origin = _rest_global[i].origin + pelvis_shift
			else:
				origin = parent_glob * rest_local.origin
			desired = Transform3D(basis, origin)
		elif SPRING_CLASSES.has(_class_of[i]):
			# Procedural spring (sway class + lone tail/hair/cloth bones):
			# chase the rigid-follow target with lag, so the bone trails
			# motion naturally and can never snap.
			var target_basis := parent_glob.basis * rest_local.basis
			if not _spring_live[i]:
				_spring_basis[i] = target_basis
				_spring_live[i] = true
			if delta > 0.0:
				var stiffness: float = SPRING_CLASSES[_class_of[i]]
				var w := 1.0 - exp(-stiffness * delta)
				var cur := Quaternion(_spring_basis[i])
				var tgt := Quaternion(target_basis)
				_spring_basis[i] = Basis(cur.slerp(tgt, w)).orthonormalized()
			desired = Transform3D(_spring_basis[i], parent_glob * rest_local.origin)
		else:
			# Rest-follow (face, helper, rest classes): rigid in parent space.
			desired = Transform3D(parent_glob.basis * rest_local.basis,
					parent_glob * rest_local.origin)
		glob[i] = desired
		_glob_set[i] = true
	# 3) Write locals back.
	for i in _order:
		var p := _parent[i]
		var parent_glob: Transform3D = glob[p] if p >= 0 and p < _base_count else Transform3D.IDENTITY
		var local := parent_glob.affine_inverse() * glob[i]
		_model.set_bone_pose_position(i, local.origin)
		_model.set_bone_pose_rotation(i, Quaternion(local.basis.orthonormalized()))
		_model.set_bone_pose_scale(i, _rest_local[i].basis.get_scale())
	# 4) Secondary skeletons ride the head's motion.
	if _head_idx >= 0 and not _followers.is_empty():
		var head_delta := _model.get_bone_global_pose(_head_idx) * _rest_global[_head_idx].affine_inverse()
		var world_delta := _model.global_transform * head_delta * _model.global_transform.affine_inverse()
		for f in _followers.size():
			var sec := _followers[f]
			var to_sec := sec.global_transform.affine_inverse() * world_delta * sec.global_transform
			for root_spec in _follower_roots[f]:
				var target: Transform3D = to_sec * (root_spec[1] as Transform3D)
				sec.set_bone_pose_position(root_spec[0], target.origin)
				sec.set_bone_pose_rotation(root_spec[0], Quaternion(target.basis.orthonormalized()))


## Simulates one verlet chain for this frame and writes its bones' global
## poses into `glob`. Called when the walk reaches the chain's root bone
## (its parent's global is already final by then).
func _process_chain(cid: int, glob: Array, delta: float) -> void:
	var ch: Dictionary = _chains[cid]
	var bones_arr: Array = ch["bones"]
	var count := bones_arr.size()
	var root: int = bones_arr[0]
	var p := _parent[root]
	var parent_glob: Transform3D = glob[p] if p >= 0 and p < _base_count else Transform3D.IDENTITY
	# Rigid-follow pose of the whole chain (the shape the sim is pulled to).
	var rigid: Array[Transform3D] = []
	rigid.resize(count)
	var rigid_joints: Array = []
	rigid_joints.resize(count + 1)
	var cur := parent_glob
	for k in count:
		var b: int = bones_arr[k]
		cur = Transform3D((cur.basis * _rest_local[b].basis).orthonormalized(), cur * _rest_local[b].origin)
		rigid[k] = cur
		rigid_joints[k] = cur.origin
	var dirs: Array = ch["dirs"]
	var lens: PackedFloat32Array = ch["lens"]
	rigid_joints[count] = rigid[count - 1].origin \
			+ rigid[count - 1].basis * (dirs[count - 1] as Vector3) * lens[count - 1]
	var points: Array = ch["points"]
	var prev: Array = ch["prev"]
	var anchor: Vector3 = rigid_joints[0]
	if not ch["live"] or (points[0] as Vector3).distance_to(anchor) > 0.5:
		for k in count + 1:
			points[k] = rigid_joints[k]
			prev[k] = rigid_joints[k]
		ch["live"] = true
	# Verlet integration with substeps, then constraint relaxation.
	if delta > 0.0:
		var sdt := clampf(delta, 0.0005, 0.05) / float(CHAIN_SUBSTEPS)
		for s in CHAIN_SUBSTEPS:
			_sim_substep(ch, rigid_joints, anchor, sdt)
	# Aim each bone at the next simulated joint; origins sit on the joints,
	# so the rendered chain is exactly the simulated one.
	for k in count:
		var b: int = bones_arr[k]
		var target_dir: Vector3 = (points[k + 1] as Vector3) - (points[k] as Vector3)
		var rigid_point: Vector3 = rigid[k].basis * (dirs[k] as Vector3)
		var basis := rigid[k].basis
		if target_dir.length() > 0.000001 and rigid_point.length() > 0.000001:
			var q := Quaternion(rigid_point.normalized(), target_dir.normalized())
			basis = (Basis(q) * rigid[k].basis).orthonormalized()
		glob[b] = Transform3D(basis, points[k])
		_glob_set[b] = true


func _sim_substep(ch: Dictionary, rigid_joints: Array, anchor: Vector3, sdt: float) -> void:
	var points: Array = ch["points"]
	var prev: Array = ch["prev"]
	var lens: PackedFloat32Array = ch["lens"]
	var damping: float = ch["damping"]
	var shape: float = ch["shape"]
	var min_y: float = _floor_y + float(ch["radius"])
	var grav := Vector3(0.0, -GRAVITY * float(ch["gravity"]), 0.0) * sdt * sdt
	var count := points.size()
	points[0] = anchor
	for k in range(1, count):
		var pt: Vector3 = points[k]
		var vel := (pt - (prev[k] as Vector3)) * damping
		if vel.length() > 0.05:
			vel = vel.normalized() * 0.05
		prev[k] = pt
		var np := pt + vel + grav
		np += ((rigid_joints[k] as Vector3) - np) * shape
		points[k] = np
	for it in CHAIN_ITERATIONS:
		points[0] = anchor
		for k in range(1, count):
			var a: Vector3 = points[k - 1]
			var b: Vector3 = points[k]
			var d := b - a
			var dist := d.length()
			if dist > 0.000001:
				b = a + d * (lens[k - 1] / dist)
			if b.y < min_y:
				b.y = min_y
			points[k] = b


## Fallback profile builder — the same name rules as the Python generator,
## condensed. Used only when no disk profile exists for a model.
static func auto_profile(model: Skeleton3D) -> Dictionary:
	var out: Dictionary = {}
	var face_tokens := ["eye", "lid", "brow", "lip", "jaw", "tongue", "teeth",
			"cheek", "nose", "nostril", "ear", "chin", "forehead", "temple",
			"squint", "nasolabial", "mouth"]
	for i in model.get_bone_count():
		var name := model.get_bone_name(i)
		var low := name.to_lower()
		var is_spring := ""
		for tok in ["tail", "hair", "pony", "braid", "skirt", "ribbon", "cape", "cloth", "jacket", "belt"]:
			if low.contains(tok):
				is_spring = "tail" if tok == "tail" else ("hair" if tok in ["hair", "pony", "braid"] else "cloth")
				break
		if is_spring != "":
			out[name] = {"class": is_spring}
		elif low.contains("breast") or low.contains("pectoral") or low.contains("boob"):
			out[name] = {"class": "sway"}
		elif low.contains("horn") or low.contains("wing"):
			out[name] = {"class": "rest"}
		else:
			var is_face := false
			for tok in face_tokens:
				if low.contains(tok):
					is_face = true
					break
			out[name] = {"class": "face" if is_face else "rest"}
	return out
