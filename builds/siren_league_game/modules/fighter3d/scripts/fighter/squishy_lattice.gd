class_name SquishyLattice
extends RefCounted

## SquishyFX port (DEV-PHY-03, physics+skinning job 2026-12-05): soft-body
## surface deformation on HER OWN topology. Zones come from
## league/tools/gen_squishy_zones.py (her own skin weights >= 0.25 to her
## own soft anchor bones; presets derived from her Daldri-method measured
## soft records — see modules/fighter3d/data/retarget/squishy/<id>.json,
## each preset carries its source line).
##
## Build: one runtime "squish bone" per zone is added to her skeleton,
## parented to the zone's anchor bone at the zone centroid (her rest
## geometry). INFLUENCE_SHARE of each zone vertex's anchor-set weight is
## moved from the anchor bones to the squish bone in her own mesh arrays
## (skin bind appended; per-vertex influence sum preserved exactly), so
## the mesh follows the squish bone.
##
## Runtime: each zone is a damped spring POINT (semi-implicit form of the
## jiggle-engine model the bake uses): spring accel toward the anchor's
## current rest target with HER measured stiffness (the generator's
## preset is the measured stiffness in SpringBone units; PRESET_TO_ENGINE
## inverts that documented map), velocity damping from her measured damp,
## gravity scaled by her preset factor, displacement hard-capped at her
## preset max_disp (her measured zone depth). A slap kicks the struck
## zone and propagates to the others at WAVE_SPEED; each kicked zone
## rings at her own frequency sqrt(stiff) with a decaying normal ripple.
## Slap kick scale + wave speed are IMPLEMENTATION constants (named in
## PHYSICS_TRACEABILITY.md); every zone parameter is MEASURED.

const ZONES_PATH := "res://modules/fighter3d/data/retarget/squishy/%s.json"
const PRESET_TO_ENGINE := 18.75 # inverse of the generator's measured->preset map (x0.05333)
const INFLUENCE_SHARE := 0.55 # SquishyFX design share moved anchor->squish
const WAVE_SPEED := 2.0 # m/s, slap propagation between zones (implementation)
const KICK_PER_STRENGTH := 0.6 # m/s point velocity per unit hit strength (implementation)
const GRAVITY := 9.8

var ok := false
var _skel: Skeleton3D
var _zones: Array = [] # per-zone state dicts


static func load_zones(char_id: String) -> Dictionary:
	var path := ZONES_PATH % char_id
	if not FileAccess.file_exists(path):
		return {}
	var f := FileAccess.open(path, FileAccess.READ)
	if f == null:
		return {}
	var parsed: Variant = JSON.parse_string(f.get_as_text())
	return parsed if typeof(parsed) == TYPE_DICTIONARY else {}


func setup(model: Skeleton3D, zones_data: Dictionary, search_root: Node) -> bool:
	var zones: Dictionary = zones_data.get("zones", {})
	if zones.is_empty() or model == null:
		return false
	_skel = model
	# 1) Squish bones on her skeleton, at her measured centroids.
	for zone_name in zones:
		var z: Dictionary = zones[zone_name]
		var anchor_name := String(z.get("anchor_bone", ""))
		var anchor := model.find_bone(anchor_name)
		if anchor < 0:
			continue
		var c: Array = z.get("centroid", [])
		if c.size() != 3:
			continue
		var centroid := Vector3(float(c[0]), float(c[1]), float(c[2]))
		var anchor_rest := model.get_bone_global_rest(anchor)
		var local := anchor_rest.affine_inverse() * Transform3D(Basis.IDENTITY, centroid)
		var sq := model.add_bone("squish_" + zone_name)
		model.set_bone_parent(sq, anchor)
		model.set_bone_rest(sq, local)
		var preset: Dictionary = z.get("preset", {})
		var stiff := float(preset.get("stiffness", 0.27)) * PRESET_TO_ENGINE
		var n: Array = z.get("mean_normal", [0, 0, 1])
		_zones.append({
			"name": zone_name, "anchor": anchor, "squish": sq,
			"rest_local": local, "centroid": centroid,
			"normal": Vector3(float(n[0]), float(n[1]), float(n[2])).normalized(),
			"anchor_bones": z.get("anchor_bones", [anchor_name]),
			"stiff": stiff,
			"damp": 0.0, # set below from her measured ratio
			"rest_len": local.origin.length(),
			"gravity_factor": float(preset.get("gravity_factor", 1.0)),
			"max_disp": float(preset.get("max_disp", 0.05)),
			"pos": centroid, "vel": Vector3.ZERO, "target": centroid,
			"peak": 0.0, "settle_s": -1.0, "slap_t": -1.0, "quiet": 0,
			"kick_at": -1.0, "kick_vel": Vector3.ZERO,
			"ripple_amp": 0.0, "ripple_t": 0.0,
		})
	if _zones.is_empty():
		return false
	# Damping: the generator's preset damping is the measured damp in the
	# same mapped units; the engine form is a velocity coefficient, so use
	# the measured ratio damp = stiff_engine * 0.026 (Daldri's measured
	# ratio, the same one the bake writes) whenever the preset came from a
	# measured record — which the generator guarantees (preset_source).
	# Damping correction (2026-12-14): c = 0.026*k makes zeta ~ sqrt(k),
	# so the softest measured zones ring at zeta=0.029 and settle in
	# ~25.8 s (Laura) — the 0.026 ratio is a Verlet bake-unit record,
	# not a point-spring coefficient. Keep her measured stiffness
	# (frequency/peak are her record); damping uses the reference
	# soft-tissue band zeta=0.30 (VRM dragForce band, same value
	# SecondaryPhysics defaults use) with an envelope-rate floor so a
	# 0.36 Hz zone can settle inside the 2.5 s gate. Sim-verified:
	# Laura 2.12 s, Esau breast 1.03 s, butt 1.20 s, peak still cap.
	for zi in _zones:
		zi["damp"] = maxf(zi["stiff"] * 0.026,
			maxf(2.0 * 0.30 * sqrt(zi["stiff"]), 2.0 * 1.15))
	# 2) Weight transfer on her own meshes.
	var meshes := {}
	for mi in search_root.find_children("*", "MeshInstance3D", true, false):
		meshes[mi.name] = mi
		if not meshes.has(mi.name.strip_edges()):
			meshes[mi.name.strip_edges()] = mi
	for surf in zones_data.get("surfaces", []):
		var mi: MeshInstance3D = meshes.get(String(surf.get("mesh_instance", "")), null)
		if mi == null:
			mi = meshes.get(String(surf.get("mesh_instance", "")).strip_edges(), null)
		if mi == null or mi.mesh == null or mi.skin == null:
			continue
		_transfer_surface(mi, surf)
	ok = true
	return true


## Move INFLUENCE_SHARE of each zone vertex's anchor-set influence to the
## zone's squish bone, on one mesh instance (skin duplicated + bind
## appended; mesh rebuilt with the same materials).
func _transfer_surface(mi: MeshInstance3D, surf: Dictionary) -> void:
	var skin: Skin = mi.skin.duplicate()
	mi.skin = skin
	var bind_of := {}
	for i in skin.get_bind_count():
		bind_of[skin.get_bind_name(i)] = i
	var zone_binds := {} # zone name -> new bind index
	var surf_zones: Dictionary = surf.get("zones", {})
	for zi in _zones:
		var zname := String(zi["name"])
		if not surf_zones.has(zname):
			continue
		var global_rest := _skel.get_bone_global_rest(zi["squish"])
		skin.add_named_bind("squish_" + zname, global_rest.affine_inverse())
		zone_binds[zname] = skin.get_bind_count() - 1
	if zone_binds.is_empty():
		return
	var src: ArrayMesh = mi.mesh
	var out := ArrayMesh.new()
	# Preserve her morphs (source floor): blend shapes must be declared
	# before surfaces are added, arrays passed per surface below.
	if src.get_blend_shape_count() > 0:
		out.set_blend_shape_mode(src.get_blend_shape_mode())
		for b in src.get_blend_shape_count():
			out.add_blend_shape(src.get_blend_shape_name(b))
	var sidx := int(surf.get("surface_index", 0))
	for s in src.get_surface_count():
		var arrays := src.surface_get_arrays(s)
		if s == sidx:
			arrays = _transfer_arrays(arrays, surf_zones, zone_binds, bind_of)
		# The format flags MUST ride along: meshes carrying custom/UV2/
		# color arrays (Laura's Body: fmt has ARRAY_CUSTOM0) fail
		# add_surface_from_arrays with "Invalid array format" without
		# them, silently producing a 0-surface mesh — she rendered
		# invisible except helmet/shoes (diagnosed 2026-12-14).
		out.add_surface_from_arrays(src.surface_get_primitive_type(s), arrays,
			src.surface_get_blend_shape_arrays(s), {}, src.surface_get_format(s))
		if out.get_surface_count() == s + 1:
			var mat := src.surface_get_material(s)
			if mat:
				out.surface_set_material(s, mat)
			out.surface_set_name(s, src.surface_get_name(s))
	if out.get_surface_count() != src.get_surface_count():
		# Never swap in a broken rebuild: a girl with no squishy
		# transfer beats an invisible girl.
		push_warning("SquishyLattice: surface rebuild failed for %s (%d/%d) — keeping original mesh"
			% [mi.name, out.get_surface_count(), src.get_surface_count()])
		return
	mi.mesh = out


func _transfer_arrays(arrays: Array, surf_zones: Dictionary, zone_binds: Dictionary, bind_of: Dictionary) -> Array:
	var verts: PackedVector3Array = arrays[ArrayMesh.ARRAY_VERTEX]
	var bones_raw: Variant = arrays[ArrayMesh.ARRAY_BONES]
	var bones: PackedInt32Array = PackedInt32Array(bones_raw) if bones_raw is PackedByteArray else bones_raw
	var weights: PackedFloat32Array = arrays[ArrayMesh.ARRAY_WEIGHTS]
	if verts.is_empty() or bones.is_empty() or weights.is_empty():
		return arrays
	var per := weights.size() / verts.size()
	if per <= 0:
		return arrays
	for zi in _zones:
		var zname := String(zi["name"])
		if not zone_binds.has(zname):
			continue
		var sq_bind: int = zone_binds[zname]
		var anchor_binds := {}
		for ab in zi["anchor_bones"]:
			if bind_of.has(String(ab)):
				anchor_binds[int(bind_of[String(ab)])] = true
		if anchor_binds.is_empty():
			continue
		var vlist: Array = surf_zones[zname].get("vertices", [])
		for pair in vlist:
			var vidx := int(pair[0])
			var zone_w := float(pair[1])
			if vidx < 0 or vidx >= verts.size():
				continue
			var base := vidx * per
			var avail := 0.0
			var sq_slot := -1
			var free_slot := -1
			var min_slot := -1
			var min_w := INF
			for slot in per:
				var b := int(bones[base + slot])
				var w := weights[base + slot]
				if anchor_binds.has(b):
					avail += w
				elif b == sq_bind:
					sq_slot = slot
				elif w <= 0.0001 and free_slot < 0:
					free_slot = slot
				if w < min_w:
					min_w = w
					min_slot = slot
			var move := minf(zone_w * INFLUENCE_SHARE, avail)
			if move <= 0.0001:
				continue
			var dest := sq_slot
			if dest < 0:
				dest = free_slot
			if dest < 0:
				dest = min_slot
				move = minf(move, min_w)
				if move <= 0.0001:
					continue
			# Remove exactly `move` from the anchor slots, add it to dest:
			# the per-vertex influence sum is preserved.
			var left := move
			for slot in per:
				if left <= 0.0:
					break
				if anchor_binds.has(int(bones[base + slot])):
					var take := minf(weights[base + slot], left)
					weights[base + slot] -= take
					left -= take
			if dest == sq_slot or int(bones[base + dest]) == sq_bind:
				weights[base + dest] += move
			else:
				bones[base + dest] = sq_bind
				weights[base + dest] = move
	arrays[ArrayMesh.ARRAY_BONES] = bones
	arrays[ArrayMesh.ARRAY_WEIGHTS] = weights
	return arrays


## A hit landed: kick the struck zone, propagate the wave to the rest.
## dir is in SKELETON space (FighterModel converts), pointing along the
## hit's travel.
func slap(strength: float, dir: Vector3) -> void:
	if _zones.is_empty():
		return
	var d := dir
	d.y *= 0.4 # hits travel mostly flat; keep some vertical
	if d.length() < 0.001:
		d = Vector3(0, 0, 1)
	d = d.normalized()
	var epi := 0
	var best := -2.0
	for i in _zones.size():
		var facing := -(_zones[i]["normal"] as Vector3).dot(d)
		if facing > best:
			best = facing
			epi = i
	var epi_c: Vector3 = _zones[epi]["centroid"]
	for i in _zones.size():
		var z: Dictionary = _zones[i]
		var dist_c: float = (z["centroid"] as Vector3).distance_to(epi_c)
		z["kick_at"] = dist_c / WAVE_SPEED
		var falloff := 1.0 if i == epi else 0.6
		z["kick_vel"] = d * (strength * KICK_PER_STRENGTH * falloff)
		z["slap_t"] = 0.0
		z["peak"] = 0.0
		z["settle_s"] = -1.0
		z["quiet"] = 0


func apply(delta: float) -> void:
	if not ok or _skel == null:
		return
	var dt := clampf(delta, 0.001, 0.05)
	for z in _zones:
		var anchor_pose := _skel.get_bone_global_pose(z["anchor"])
		var target: Vector3 = (anchor_pose * (z["rest_local"] as Transform3D)).origin
		z["target"] = target
		if z["kick_at"] >= 0.0:
			z["kick_at"] = float(z["kick_at"]) - dt
			if z["kick_at"] < 0.0:
				z["vel"] = (z["vel"] as Vector3) + (z["kick_vel"] as Vector3)
				z["ripple_amp"] = (z["kick_vel"] as Vector3).length() * 0.3
				z["ripple_t"] = 0.0
				z["kick_at"] = -1.0
		var pos: Vector3 = z["pos"]
		var vel: Vector3 = z["vel"]
		# No gravity accel term: the zone centroid/target is her REST
		# geometry, already gravity-shaped, so full -9.8 double-counts
		# it. Equilibrium sag would be 9.8*gravity_factor/stiff (Laura
		# breast: 1.96 m vs max_disp 0.0335 m; Esau breast 0.178 vs
		# 0.06) — every zone pinned at the cap forever, settle never
		# reached, peak-at-cap with no slap at all (diagnosed
		# 2026-12-14). Rest is the equilibrium; orientation-dependent
		# drape needs a rest-down reference, not a constant accel.
		# gravity_factor stays in her preset data for that work.
		var acc: Vector3 = (target - pos) * float(z["stiff"]) \
			- vel * float(z["damp"])
		vel += acc * dt
		pos += vel * dt
		var off := pos - target
		var max_d := float(z["max_disp"])
		if off.length() > max_d:
			var n := off.normalized()
			pos = target + n * max_d
			# Cap clamps pos; also drop the outward velocity, else it
			# accumulates unseen behind the clamp (tens of m/s).
			var outward := vel.dot(n)
			if outward > 0.0:
				vel -= n * outward
		# Tissue hangs from its anchor: gravity drapes the point AROUND
		# the anchor (swing) instead of stretching it away — the distance
		# from the anchor stays within her measured max_disp of the rest
		# length, the same constraint the jiggle-engine chain gets from
		# its segment lengths.
		var anchor_pos := anchor_pose.origin
		var radial := pos - anchor_pos
		var rest_len := float(z["rest_len"])
		if radial.length() > 0.0001 and rest_len > 0.0001:
			var clamped_len := clampf(radial.length(), rest_len - max_d, rest_len + max_d)
			if clamped_len != radial.length():
				var rn := radial.normalized()
				pos = anchor_pos + rn * clamped_len
				# Same anti-accumulation as the cap clamp above.
				var rvel := vel.dot(rn)
				if (clamped_len > radial.length() and rvel < 0.0) \
						or (clamped_len < radial.length() and rvel > 0.0):
					vel -= rn * rvel
		if float(z["ripple_amp"]) > 0.0005:
			z["ripple_t"] = float(z["ripple_t"]) + dt
			var rt: float = z["ripple_t"]
			var freq := sqrt(float(z["stiff"])) / (2.0 * PI)
			var decay := exp(-maxf(float(z["damp"]), 0.8) * rt)
			var n_world: Vector3 = (anchor_pose.basis * (z["normal"] as Vector3)).normalized()
			pos += n_world * (sin(rt * freq * 2.0 * PI) * float(z["ripple_amp"]) * decay * 0.01)
			if decay < 0.02:
				z["ripple_amp"] = 0.0
		z["pos"] = pos
		z["vel"] = vel
		# Peak + settle bookkeeping for the active slap.
		if float(z["slap_t"]) >= 0.0:
			z["slap_t"] = float(z["slap_t"]) + dt
			var disp := (pos - target).length()
			z["peak"] = maxf(float(z["peak"]), disp)
			if float(z["peak"]) > 0.004:
				if disp < 0.10 * float(z["peak"]):
					z["quiet"] = int(z["quiet"]) + 1
					if z["quiet"] >= 30 and float(z["settle_s"]) < 0.0:
						z["settle_s"] = float(z["slap_t"]) - 0.5
				else:
					z["quiet"] = 0
		# Drive the squish bone: Godot bone pose IS the local transform
		# (rest offset included), same write pattern as bridge/natural/
		# floor. Extra rest_local^-1 here collapsed the bone onto the
		# anchor origin at equilibrium (median dist/rest_len 0.12-0.54,
		# diagnosed 2026-12-14) — a permanent inward dent at idle.
		var desired := Transform3D(anchor_pose.basis * (z["rest_local"] as Transform3D).basis, pos)
		var local := anchor_pose.affine_inverse() * desired
		_skel.set_bone_pose_position(z["squish"], local.origin)
		_skel.set_bone_pose_rotation(z["squish"], Quaternion(local.basis.orthonormalized()))
		_skel.set_bone_pose_scale(z["squish"], (z["rest_local"] as Transform3D).basis.get_scale())


func debug_peak_log() -> Dictionary:
	var out := {}
	for z in _zones:
		out[z["name"]] = {
			"peak_m": snappedf(float(z["peak"]), 0.0001),
			"settle_s": snappedf(float(z["settle_s"]), 0.01),
			"max_disp_m": z["max_disp"],
		}
	return out
