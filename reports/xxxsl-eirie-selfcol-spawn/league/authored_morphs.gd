class_name AuthoredMorphs
extends RefCounted
## Authored morph default weights (2026-12-10 pipeline finding).
##
## Godot imports GLB blend shapes at 0 and ignores the GLB's
## mesh.weights, so a girl whose authored look lives in morphs
## (body shape, head shape, gens shape, eye indent...) spawns as her
## basis shape unless something applies the authored values. The
## values were read straight out of each GLB (mesh.weights paired
## with extras.targetNames) into league/data/authored_morph_profiles.json
## by league/tools/extract_authored_morphs.py. Every spawn site and
## the D0 shooter call apply() right after instantiate().

const PROFILES_PATH := "res://league/data/authored_morph_profiles.json"
static var _profiles: Dictionary = {}
static var _loaded := false

static func _ensure_loaded() -> void:
	if _loaded:
		return
	_loaded = true
	if FileAccess.file_exists(PROFILES_PATH):
		var parsed: Variant = JSON.parse_string(FileAccess.get_file_as_string(PROFILES_PATH))
		if parsed is Dictionary:
			_profiles = (parsed as Dictionary).get("girls", {})

## Slug for a model path, e.g. res://models/lucia_hobossy.glb -> lucia-hobossy.
static func slug_for_path(path: String) -> String:
	_ensure_loaded()
	for slug in _profiles.keys():
		if String((_profiles[slug] as Dictionary).get("file", "")) == path.trim_prefix("res://"):
			return slug
	return ""

## Apply the authored values for `slug` to every mesh under `root`
## that carries a blend shape of that name. Returns how many
## (mesh, shape) pairs were set. Unknown slug / no values = 0.
static func apply(root: Node, slug: String) -> int:
	_ensure_loaded()
	var entry: Dictionary = _profiles.get(slug, {})
	var values: Dictionary = entry.get("values", {})
	if values.is_empty():
		return 0
	var count := 0
	var stack: Array[Node] = [root]
	while not stack.is_empty():
		var n: Node = stack.pop_back()
		if n is MeshInstance3D:
			var mi := n as MeshInstance3D
			if mi.mesh != null:
				for i in mi.mesh.get_blend_shape_count():
					var nm := String(mi.mesh.get_blend_shape_name(i))
					if values.has(nm):
						mi.set_blend_shape_value(i, float(values[nm]))
						count += 1
		for c in n.get_children():
			stack.append(c)
	return count

## Convenience for spawn sites that know the model path, not the slug.
static func apply_for_path(root: Node, path: String) -> int:
	var slug := slug_for_path(path)
	if slug == "":
		return 0
	return apply(root, slug)
