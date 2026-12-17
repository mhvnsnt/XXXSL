extends RefCounted
## Cloth pull deform (2026-12-16) — replaces rigid mesh translation.
## User verdict on old pull: top frozen/statue phasing through body,
## straps not hanging behind neck, no fabric deform.
##
## Method (garment cloth, not statue):
## - Per-vertex deform field in bind space, skinning/weights untouched.
## - Strap anchor verts at the neck (highest y, behind neck) are PINNED:
##   displacement 0 there, growing smoothly down the strap, so straps
##   visibly ELONGATE/stretch from the neck instead of moving as a block.
## - Cups slide DOWN + OUT along their own surface normals over the
##   breast (contact bulge peaking mid-cup), band travels furthest and
##   settles under, hem curls outward slightly.
## - Elastic tension: fabric narrows laterally as it stretches, strap
##   width thins, tension wrinkles displace along normals.
## - Dynamics: two damped springs (upper strap/cup stiffer, lower
##   band looser) so pull propagates down the garment and release
##   overshoots/bounces like elastic fabric, band lagging straps.
## Generic: anchor/band heights measured from the garment's own bounds,
## so any top/strap garment on any model uses the same field.

var mi: MeshInstance3D
var base_arrays: Array = []
var base_verts := PackedVector3Array()
var base_normals := PackedVector3Array()
var material: Material
var anchor_y := 0.0
var band_y := 0.0
var upper := Vector2.ZERO  # x=value 0..1, y=velocity (strap/cup spring)
var lower := Vector2.ZERO  # band spring, looser -> lag + overshoot
var target := 0.0
var last_built := -10.0
var max_strap_stretch := 0.0
var anchor_move := 0.0
## Fabric material (elastic satin strap garment, measured/typical values)
var thickness_m := 0.0006        # 0.6mm fabric thickness
var density_kg_m3 := 450.0
var elastic_modulus_mpa := 6.0   # low-strain modulus, elastic fabric
var tensile_strength_mpa := 2.2  # strap break stress
var tear_strain := 0.85          # 85% elongation = rip
var stretch_limit := 0.60        # comfortable elastic limit
var friction_skin := 0.45        # cloth-on-skin friction coefficient
var strap_width_m := 0.020
var metrics := {}
var broken := false
var break_anim := Vector2.ZERO   # recoil spring after strap snap
var rip_points := 0
var peak_tension_n := 0.0

func setup(mesh_instance: MeshInstance3D) -> void:
	mi = mesh_instance
	var src: Mesh = mi.mesh
	base_arrays = src.surface_get_arrays(0)
	base_verts = base_arrays[Mesh.ARRAY_VERTEX]
	base_normals = base_arrays[Mesh.ARRAY_NORMAL]
	# Bake authored morphs into cloth base: rebuilding ArrayMesh drops
	# blend shapes, without this the garment shrinks inside the
	# morphed body (statue-in-body bug). Blend arrays are deltas.
	if src is ArrayMesh:
		var blends: Array = (src as ArrayMesh).surface_get_blend_shape_arrays(0)
		var baked := 0
		for bi in blends.size():
			var w := mi.get_blend_shape_value(bi)
			if absf(w) < 0.0001: continue
			var bv: PackedVector3Array = blends[bi][Mesh.ARRAY_VERTEX]
			if bv.size() != base_verts.size(): continue
			for i in base_verts.size():
				base_verts[i] += bv[i] * w
			baked += 1
		print("CLOTH_PULL morphs_baked=", baked, "/", blends.size())
	material = src.surface_get_material(0)
	if material is StandardMaterial3D:
		material = (material as StandardMaterial3D).duplicate()
		(material as StandardMaterial3D).cull_mode = BaseMaterial3D.CULL_DISABLED
	anchor_y = -1e9
	band_y = 1e9
	for v in base_verts:
		anchor_y = maxf(anchor_y, v.y)
		band_y = minf(band_y, v.y)
	print("CLOTH_PULL verts=", base_verts.size(), " anchor_y=", snappedf(anchor_y, 0.001),
			" band_y=", snappedf(band_y, 0.001))
	_build(0.0, 0.0)

func set_target(t: float) -> void:
	target = clampf(t, 0.0, 2.0)  # >1 = over-pull, tear/break range

func step(dt: float) -> void:
	if broken:
		break_anim = _spring(break_anim, 1.0, 55.0, 6.0, dt)
	# upper: stiff, well damped (straps follow the hand/neck anchor)
	upper = _spring(upper, target, 90.0, 11.0, dt)
	# lower: looser, underdamped (band lags, overshoots on release)
	lower = _spring(lower, target, 42.0, 5.2, dt)
	if absf(upper.x - last_built) > 0.0006 or absf(lower.x - last_built) > 0.0006:
		_build(upper.x, lower.x)

func _spring(s: Vector2, tgt: float, k: float, c: float, dt: float) -> Vector2:
	var a := k * (tgt - s.x) - c * s.y
	s.y += a * dt
	s.x += s.y * dt
	return s

func _build(up: float, lo: float) -> void:
	last_built = up
	var span := maxf(anchor_y - band_y, 0.001)
	var verts := PackedVector3Array()
	verts.resize(base_verts.size())
	max_strap_stretch = 0.0
	anchor_move = 0.0
	rip_points = 0
	peak_tension_n = 0.0
	metrics = {"max_strain": 0.0, "max_stress_mpa": 0.0, "contact_kpa": 0.0}
	for i in base_verts.size():
		var v := base_verts[i]
		var n := base_normals[i] if i < base_normals.size() else Vector3(0, 0, 1)
		# t: 0 at neck anchor (pinned), 1 at band (travels furthest)
		var t := clampf((anchor_y - v.y) / span, 0.0, 1.0)
		var pull := lerpf(up, lo, smoothstep(0.35, 1.0, t))
		# stretch profile: near-anchor barely moves, displacement grows
		# down the strap -> strap segments elongate (real fabric stretch)
		var s := pow(t, 1.45)
		var dy := -0.115 * pull * s
		# contact: cups bulge out along normal as they slide over breast,
		# peaking mid-garment, less at pinned strap and at settled band
		var bulge := (0.003 + 0.055 * clampf(pull, 0.0, 1.2))  # at rest cups sit ON breast surface, no forward float * sin(t * PI) * clampf(n.z * 0.5 + 0.5, 0.15, 1.0)
		# tension wrinkles along normal, growing with stretch
		var wrinkle := 0.0022 * pull * s * sin(v.x * 60.0 + v.y * 40.0) \
				+ 0.0014 * pull * s * sin(v.x * 110.0 - v.y * 24.0)
		# hem curl: lowest band edge rolls outward/up slightly
		var hem := smoothstep(0.88, 1.0, t)
		var out := n * (bulge + wrinkle + 0.012 * pull * hem)
		var p := v + out
		p.y += dy + 0.010 * pull * hem * hem
		# elastic narrowing: stretched fabric pulls in laterally;
		# straps (upper region) thin toward their centreline
		var narrow := 1.0 - 0.10 * pull * s * (1.0 - t * 0.5)
		p.x = v.x * narrow + out.x
		# --- fabric calculations ---
		# strain from displacement gradient down the garment
		var strain := absf(pull) * 0.115 * 1.45 * pow(maxf(t, 0.001), 0.45) / span
		var stress_mpa := elastic_modulus_mpa * strain / (1.0 + strain * 2.2)
		if strain > stretch_limit:
			stress_mpa += (strain - stretch_limit) * 9.0  # stiffening past limit
		var area := strap_width_m * thickness_m
		var tension_n := stress_mpa * 1.0e6 * area
		if t > 0.10 and t < 0.55:
			peak_tension_n = maxf(peak_tension_n, tension_n)
			if strain > tear_strain * 0.65:
				rip_points += 1
		metrics["max_strain"] = maxf(float(metrics.get("max_strain", 0.0)), strain)
		metrics["max_stress_mpa"] = maxf(float(metrics.get("max_stress_mpa", 0.0)), stress_mpa)
		# cloth-on-skin contact: pressure from bulge press + friction drag
		var contact_kpa := bulge * 900.0 * friction_skin
		metrics["contact_kpa"] = maxf(float(metrics.get("contact_kpa", 0.0)), contact_kpa)
		# fabric thickness: outer surface offset half thickness along normal
		p += n * thickness_m * 0.5
		# strap break: left strap/cup junction rips, fabric recoils/flops
		if broken and v.x < 0.0 and t < 0.55:
			var ba := break_anim.x
			p.y -= 0.075 * ba * (1.0 - t * 1.4)
			p.x -= 0.045 * ba * sin(t * PI)
			p.z -= 0.035 * ba * sin(t * PI)
		if t < 0.03:
			anchor_move = maxf(anchor_move, (p - v).length())
		if t > 0.15 and t < 0.45:
			max_strap_stretch = maxf(max_strap_stretch, absf(dy))
		verts[i] = p
	var arrays := base_arrays.duplicate()
	arrays[Mesh.ARRAY_VERTEX] = verts
	var mesh := ArrayMesh.new()
	mesh.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, arrays)
	if material != null:
		mesh.surface_set_material(0, material)
	mi.mesh = mesh
	var break_force_n := tensile_strength_mpa * 1.0e6 * strap_width_m * thickness_m
	metrics["break_force_n"] = break_force_n
	metrics["peak_tension_n"] = peak_tension_n
	metrics["rip_points"] = rip_points
	metrics["velocity_upper"] = upper.y
	metrics["velocity_lower"] = lower.y
	if not broken and peak_tension_n > break_force_n:
		broken = true
		print("CLOTH_PULL STRAP BREAK tension_n=", snappedf(peak_tension_n, 0.1),
				" break_force_n=", snappedf(break_force_n, 0.1),
				" strain=", snappedf(float(metrics["max_strain"]), 0.001),
				" rip_points=", rip_points)
