extends Node3D
## Render an actual thumbnail of every catalogue part whose mesh is held
## in a girl attire GLB: isolate the part's object mesh(es), frame them,
## shoot 320x320. Output: league/data/part_thumbs/<sanitized id>.png
## plus a manifest JSON mapping part id -> thumb path / state.
## Args (after --): optional girl filter, e.g. -- dani_vega
const OUT_DIR := "res://league/data/part_thumbs"
const MANIFEST := "/home/hatch/workspace/xxxsl-creator-thumbs/part_thumbs_manifest.json"
var _cam: Camera3D
var _manifest: Dictionary = {}

func _ready() -> void:
	var env := Environment.new()
	env.background_mode = Environment.BG_COLOR
	env.background_color = Color(0.075, 0.085, 0.13)
	env.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
	env.ambient_light_color = Color(0.78, 0.82, 0.95)
	env.ambient_light_energy = 0.55
	env.tonemap_mode = Environment.TONE_MAPPER_AGX
	var we := WorldEnvironment.new()
	we.environment = env
	add_child(we)
	var key := DirectionalLight3D.new()
	key.rotation_degrees = Vector3(-42, -30, 0)
	key.light_energy = 1.25
	add_child(key)
	var fill := DirectionalLight3D.new()
	fill.rotation_degrees = Vector3(-15, 140, 0)
	fill.light_energy = 0.45
	fill.light_color = Color(0.65, 0.75, 1.0)
	add_child(fill)
	var rim := DirectionalLight3D.new()
	rim.rotation_degrees = Vector3(-25, 180, 0)
	rim.light_energy = 0.7
	rim.light_color = Color(1.0, 0.85, 0.55)
	add_child(rim)
	_cam = Camera3D.new()
	_cam.fov = 32.0
	_cam.near = 0.01
	_cam.far = 60.0
	add_child(_cam)
	_cam.current = true
	await _run()
	get_tree().quit(0)

func _norm(name: String) -> String:
	var out := ""
	for ch in name.to_lower():
		out += ch if (ch >= "a" and ch <= "z") or (ch >= "0" and ch <= "9") else "_"
	return out.strip_edges().trim_prefix("_").trim_suffix("_")

func _sanitize(id: String) -> String:
	var out := ""
	for ch in id:
		out += ch if (ch >= "a" and ch <= "z") or (ch >= "A" and ch <= "Z") or (ch >= "0" and ch <= "9") or ch in "-_" else "_"
	return out

func _run() -> void:
	DirAccess.make_dir_recursive_absolute(ProjectSettings.globalize_path(OUT_DIR))
	if FileAccess.file_exists(MANIFEST):
		var prev: Variant = JSON.parse_string(FileAccess.get_file_as_string(MANIFEST))
		if prev is Dictionary:
			_manifest = prev
	var filter_girl := ""
	var args := OS.get_cmdline_user_args()
	if args.size() > 0:
		filter_girl = args[0]
	var cat: Dictionary = JSON.parse_string(FileAccess.get_file_as_string("res://league/data/parts_catalogue.json"))
	var by_girl: Dictionary = {}
	for part_v in cat.get("parts", []):
		var part: Dictionary = part_v
		var girl := String(part.get("girl", ""))
		if girl == "":
			_manifest[String(part["id"])] = {"state": "no_girl_mesh", "slot": part.get("slot", "")}
			continue
		if filter_girl != "" and girl != filter_girl:
			continue
		if not by_girl.has(girl):
			by_girl[girl] = []
		by_girl[girl].append(part)
	var rendered := 0
	var failed := 0
	for girl in by_girl.keys():
		var alias: String = "laura_matsuda" if girl == "laura" else girl
		# Attire GLBs are the light geometry source; only Lilith's textured
		# GLB carries the same objects with maps at sane size.
		var candidates: Array = []
		if girl == "lilith":
			candidates.append("res://models/lilith_textured.glb")
		candidates.append("res://models/attires/%s_attires.glb" % girl)
		var roots: Array = []
		var meshes: Dictionary = {}
		var all_meshes: Array = []
		for glb in candidates:
			if not FileAccess.file_exists(glb):
				continue
			var doc := GLTFDocument.new()
			var state := GLTFState.new()
			if doc.append_from_file(ProjectSettings.globalize_path(glb), state) != OK:
				continue
			var root := doc.generate_scene(state) as Node3D
			add_child(root)
			roots.append(root)
			var stack: Array[Node] = [root]
			while not stack.is_empty():
				var n: Node = stack.pop_back()
				for c in n.get_children():
					stack.append(c)
				if n is MeshInstance3D:
					all_meshes.append(n)
					var key := _norm(String(n.name))
					if not meshes.has(key):
						meshes[key] = [n]
		if roots.is_empty():
			for part_v in by_girl[girl]:
				_manifest[String(part_v["id"])] = {"state": "no_attire_glb", "slot": part_v.get("slot", ""), "girl": girl}
				failed += 1
			print("THUMB no glb ", girl)
			continue
		await get_tree().process_frame
		for part_v in by_girl[girl]:
			var part: Dictionary = part_v
			var pid := String(part["id"])
			if FileAccess.file_exists(OUT_DIR + "/" + _sanitize(pid) + ".png"):
				_manifest[pid] = {"state": "rendered", "slot": part.get("slot", ""), "girl": girl, "thumb": OUT_DIR + "/" + _sanitize(pid) + ".png"}
				rendered += 1
				continue
			var objs: Array = part.get("objects", [])
			var targets: Array = []
			for o in objs:
				for mi in meshes.get(_norm(String(o)), []):
					targets.append(mi)
			if targets.is_empty():
				_manifest[pid] = {"state": "object_not_found", "slot": part.get("slot", ""), "girl": girl}
				failed += 1
				continue
			for mi in all_meshes:
				(mi as MeshInstance3D).visible = mi in targets
			var aabb := AABB()
			var first := true
			for mi_v in targets:
				var mi := mi_v as MeshInstance3D
				var box: AABB = mi.global_transform * mi.get_aabb()
				aabb = box if first else aabb.merge(box)
				first = false
			if aabb.size.length() < 0.0001:
				_manifest[pid] = {"state": "empty_aabb", "slot": part.get("slot", ""), "girl": girl}
				failed += 1
				continue
			var center := aabb.get_center()
			var radius: float = maxf(aabb.size.length() * 0.5, 0.02)
			var dist: float = radius / tan(deg_to_rad(_cam.fov * 0.5)) * 1.12
			var dir := Vector3(0.38, 0.22, 1.0).normalized()
			_cam.position = center + dir * dist
			_cam.look_at(center, Vector3.UP)
			await RenderingServer.frame_post_draw
			await RenderingServer.frame_post_draw
			var img := get_viewport().get_texture().get_image()
			img.resize(320, 320, Image.INTERPOLATE_LANCZOS)
			var fname := _sanitize(pid) + ".png"
			var err := img.save_png(ProjectSettings.globalize_path(OUT_DIR) + "/" + fname)
			if err == OK:
				_manifest[pid] = {"state": "rendered", "slot": part.get("slot", ""), "girl": girl, "thumb": OUT_DIR + "/" + fname}
				rendered += 1
			else:
				_manifest[pid] = {"state": "save_failed", "slot": part.get("slot", ""), "girl": girl}
				failed += 1
		for r in roots:
			remove_child(r)
			r.queue_free()
		await get_tree().process_frame
		print("THUMB girl done ", girl, " rendered=", rendered, " failed=", failed)
	var f := FileAccess.open(MANIFEST, FileAccess.WRITE)
	f.store_string(JSON.stringify(_manifest, "\t"))
	f.close()
	print("PART_THUMB_RENDER done rendered=", rendered, " failed=", failed, " manifest=", _manifest.size())
