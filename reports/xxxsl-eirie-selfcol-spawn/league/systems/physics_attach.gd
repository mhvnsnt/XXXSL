class_name PhysicsAttach
extends RefCounted
## Industry-standard secondary-motion attach for XXXSL (Godot 4.7.2).
##
## Principle (same as Tekken/Unreal swing bones, WWE 2K hair/cloth chains,
## VRM spring bones): the MODEL ships the bones and skin weights; the ENGINE
## simulates them. Nothing is baked into the mesh and no bones are stripped.
## We only attach a SpringBoneSimulator3D (SkeletonModifier3D) naming each
## shipped chain root, plus SpringBoneCollision shapes on head/torso/pelvis
## so chains collide with the body instead of phasing through it.
##
## NOTE: Godot 4.7 API is indexed settings on ONE simulator node:
##   sim.setting_count = n; sim.set_root_bone_name(i, name);
##   sim.set_stiffness(i, v); sim.set_drag(i, v); sim.set_gravity(i, v);
##   sim.set_radius(i, v)
## WARNING: scaled Skeleton3D breaks spring sim (Godot docs) — spawn
## girls at scale 1 and scale the world/camera, not the model.
## There is no SpringBoneSimulator3D.Setting inner class in 4.7.2
## (verified via ClassDB) — older staged hair_spring.gd code using it
## does not parse and must be replaced by this file.
##
## Single-bone jiggle (breast/pectoral/glute) is NOT a spring chain:
## that is PhysicalBone3D cone-joint territory (collision_rig.gd lane).
## Unskinned cloth props = SoftBody3D. Skinned garments with no cloth
## bones (e.g. Lilith gown/sleeves, body-weighted only) cannot cloth-sim
## until cloth bones + weights are authored/added at import.

const PRESETS := {
	# category: [name substrings, stiffness, drag, gravity, radius]
	"hair": [["hair", "kami", "ponytail", "braid", "twintail", "bangs"], 1.2, 0.35, 0.6, 0.03],
	"wing": [["wing"], 1.0, 0.15, 0.15, 0.05],
	"veil": [["veil"], 0.5, 0.25, 0.8, 0.03],
	# Cloth preset = Dec 14 Lilith cloth-collision tuning (measured:
	# stiffness 0.9/radius 0.03 never registered leg contact, legs
	# clipped through dress; 0.25/0.45/0.7/0.10 = 0 penetration frames).
	"cloth": [["skirt", "loincloth", "cape", "ribbon", "sash", "tassel", "frill", "apron", "flap", "skirt_cloth"], 0.25, 0.45, 0.7, 0.10],
	"tail": [["tail"], 1.4, 0.25, 0.4, 0.04],
}

## Per-model overrides where maker bone names carry no category word.
## Lilith tail chain is literally named Bone, Bone.001 ... Bone.013.
const MODEL_OVERRIDES := {
	"lilith": {"tail": ["Bone"]},
}

static func _category_of(bone_name: String, overrides: Dictionary) -> String:
	var n := bone_name.to_lower()
	for cat in overrides:
		for root in overrides[cat]:
			if bone_name == root or bone_name.begins_with(root + "."):
				return cat
	for cat in PRESETS:
		for sub in PRESETS[cat][0]:
			if sub in n:
				return cat
	return ""

## Branch-aware chain roots: a category bone starts a simulated chain when
## its parent is outside the category, or it is a branch child (parent has
## 2+ category children, e.g. Lilith wing forks). Overlapping parent chain
## still simulates the trunk; branch settings simulate each fork.
static func find_chains(skeleton: Skeleton3D, model_key: String = "") -> Array:
	var overrides: Dictionary = MODEL_OVERRIDES.get(model_key, {})
	var cats: Array[String] = []
	for i in skeleton.get_bone_count():
		cats.append(_category_of(skeleton.get_bone_name(i), overrides))
	var child_count := {}
	for i in skeleton.get_bone_count():
		var p := skeleton.get_bone_parent(i)
		if p >= 0 and cats[i] != "" and cats[p] == cats[i]:
			child_count[p] = child_count.get(p, 0) + 1
	var chains: Array = []
	for i in skeleton.get_bone_count():
		if cats[i] == "":
			continue
		var p := skeleton.get_bone_parent(i)
		var is_root: bool = p < 0 or cats[p] != cats[i]
		var is_branch: bool = p >= 0 and cats[p] == cats[i] and child_count.get(p, 0) >= 2
		if is_root or is_branch:
			# chain length: longest same-category descendant path
			var length := 1
			var frontier: Array = [i]
			while not frontier.is_empty():
				var nxt: Array = []
				for b in frontier:
					for c in skeleton.get_bone_children(b):
						if cats[c] == cats[i]:
							nxt.append(c)
				if nxt.is_empty():
					break
				length += 1
				frontier = nxt
			if length >= 2:  # single bones are jiggle, not springs
				# deepest same-category descendant = chain end; Godot
				# simulates 0 joints unless end_bone_name is set.
				var end_bone := i
				var stack: Array = [[i, 1]]
				var best := 1
				while not stack.is_empty():
					var cur: Array = stack.pop_back()
					if cur[1] > best:
						best = cur[1]
						end_bone = cur[0]
					for c in skeleton.get_bone_children(cur[0]):
						if cats[c] == cats[i]:
							stack.append([c, cur[1] + 1])
				chains.append({"root": skeleton.get_bone_name(i),
						"end": skeleton.get_bone_name(end_bone),
						"category": cats[i], "length": length})
	return chains

static func attach(skeleton: Skeleton3D, model_key: String = "",
		with_body_collision: bool = true) -> Dictionary:
	var chains := find_chains(skeleton, model_key)
	if chains.is_empty():
		return {"chains": chains, "simulator": null}
	var sim := SpringBoneSimulator3D.new()
	sim.name = "PhysicsAttachSprings"
	# ORDER MATTERS (godot#106042): simulator must be a skeleton child
	# BEFORE root/end are set, and bone-index setters work in code where
	# the _name variants may not. Settings before add_child = 0 joints.
	skeleton.modifier_callback_mode_process = Skeleton3D.MODIFIER_CALLBACK_MODE_PROCESS_PHYSICS
	skeleton.add_child(sim)
	sim.setting_count = chains.size()
	for i in chains.size():
		var preset: Array = PRESETS[chains[i].category]
		sim.set_root_bone(i, skeleton.find_bone(chains[i].root))
		sim.set_end_bone(i, skeleton.find_bone(chains[i].end))
		sim.set_stiffness(i, preset[1])
		sim.set_drag(i, preset[2])
		sim.set_gravity(i, preset[3])
		sim.set_radius(i, preset[4])
		# Per-joint values do NOT inherit the setting values without
		# damping curves (verified: joint drag/gravity stayed 0), so
		# write every joint explicitly, softer toward the tip.
		sim.set_individual_config(i, true)
		var jc := sim.get_joint_count(i)
		for j in jc:
			var f := 1.0 - 0.5 * float(j) / maxf(1.0, float(jc - 1))
			sim.set_joint_stiffness(i, j, preset[1] * f)
			sim.set_joint_drag(i, j, preset[2])
			sim.set_joint_gravity(i, j, preset[3])
			sim.set_joint_radius(i, j, preset[4])
	sim.reset()
	if with_body_collision:
		_add_body_collision(skeleton, sim)
	return {"chains": chains, "simulator": sim}

## Body collision so hair/veil/cloth/tail rest ON the body, not through it.
## Sphere/capsule shapes parented to the simulator's skeleton, bound by
## bone_name (SpringBoneCollision*3D standard Godot classes).
static func _add_body_collision(skeleton: Skeleton3D, sim: SpringBoneSimulator3D) -> void:
	var wanted := [
		[["head"], 0.11], [["chest", "spine-1", "spine2"], 0.16],
		[["pelvis", "hips", "hip"], 0.15],
		# Leg colliders (Dec 14 cloth lane): cloth must sense thigh/shin/
		# foot and be pushed by stepping legs, not phased through.
		# Multiple entries per side: every matching bone gets a sphere.
		[["lthighbend", "thigh.bend.l", "thigh.l", "thigh_l", "upperleg.l", "l_thigh"], 0.14],
		[["rthighbend", "thigh.bend.r", "thigh.r", "thigh_r", "upperleg.r", "r_thigh"], 0.14],
		[["lshin", "shin.bend.l", "shin.l", "shin_l", "calf.l", "l_shin"], 0.11],
		[["rshin", "shin.bend.r", "shin.r", "shin_r", "calf.r", "r_shin"], 0.11],
		[["lfoot", "foot.l", "foot_l"], 0.08],
		[["rfoot", "foot.r", "foot_r"], 0.08],
	]
	for entry in wanted:
		for i in skeleton.get_bone_count():
			var n := skeleton.get_bone_name(i).to_lower()
			var hit := false
			for sub in entry[0]:
				if n == sub or n.begins_with(sub + ".") or n.begins_with(sub + "_"):
					hit = true
			if hit:
				var col := SpringBoneCollisionSphere3D.new()
				col.name = "SpringCol_" + skeleton.get_bone_name(i)
				col.bone_name = skeleton.get_bone_name(i)
				col.radius = entry[1]
				# SpringBoneCollision shapes are children of the simulator.
				sim.add_child(col)
				break
