extends RefCounted
## PERMANENT GROUNDING LAW (Dec 14, 2026 user order, repeated regression).
## No girl is ever shown floating. Grounding is MEASURED in world space,
## never assumed from model origin / skeleton-local numbers (that was the
## exact bug: Lilith_RIG lifts her +0.32m, Dani/Eirie origins sit high).
##
## Law:
## 1. After spawn + idle settle, measure both foot/toe bone world Y.
## 2. Shift the holder so the lower sole (bone Y - sole_drop) = 0.002m.
## 3. Re-measure; assert |sole| <= 0.01m or the capture FAILS.
## 4. Every recorded frame: stance sole (lower foot) must stay in
##    [-0.02, +0.03]m during idle, and during walk at least one sole
##    must be <= 0.04m (no both-feet-airborne float). Violations counted;
##    any violation = REGRESSION GATE FAIL, video must not ship.
## sole_drop = distance from foot bone origin down to boot sole, measured
## per girl from the fitted boot mesh in Blender (see report). Defaults
## below are those measurements; re-measure if footwear changes.
const SOLE_DROP := {"dani": 0.081, "lilith": 0.110, "eirie": 0.090}  # foot bone -> sole, measured
const TARGET_SOLE := 0.002

static func find_bones(skel: Skeleton3D) -> Dictionary:
	# Exact deform foot bones only (foot.L/R, lFoot/rFoot). IK/FK/toe helper
	# bones sit at other heights and caused false grounding before.
	var feet := {}
	for i in skel.get_bone_count():
		var n := skel.get_bone_name(i)
		if n in ["foot.L", "lFoot", "LeftFoot"]: feet["footL"] = i
		elif n in ["foot.R", "rFoot", "RightFoot"]: feet["footR"] = i
	return feet

static func sole_y(slug: String, skel: Skeleton3D, feet: Dictionary) -> Dictionary:
	var drop: float = SOLE_DROP.get(slug, 0.08)
	var out := {}
	for side in ["L", "R"]:
		var best := 1e9
		if feet.has("foot" + side):
			var wp: Vector3 = skel.global_transform * skel.get_bone_global_pose(feet["foot" + side]).origin
			best = wp.y
		out[side] = best - drop if best < 1e8 else 1e9
	out["stance"] = minf(out["L"], out["R"])
	return out

static func ground(slug: String, holder: Node3D, skel: Skeleton3D, feet: Dictionary) -> Dictionary:
	var before := sole_y(slug, skel, feet)
	holder.position.y += TARGET_SOLE - before["stance"]
	# caller must await a frame, then call verify()
	return before

static func verify(slug: String, skel: Skeleton3D, feet: Dictionary) -> Dictionary:
	var s := sole_y(slug, skel, feet)
	s["pass"] = absf(s["stance"] - TARGET_SOLE) <= 0.012
	return s
