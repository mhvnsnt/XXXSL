extends SceneTree
## XXXSL equipped-on-model proof: clicking a part tile attaches the fitted
## piece ON the pilot (shared skeleton + transferred skin weights, the 2K
## method), preview rotate + recolor on the model, walk proves weights.
const OUT := "/home/hatch/workspace/xxxsl-equipped-on-model/captures"
const FRAMES := "/home/hatch/workspace/xxxsl-equipped-on-model/frames"
const THUMBS := "/home/hatch/workspace/xxxsl-creator-thumbs/game-tree/league/data/part_thumbs/"
var recording := false
var frame_no := 0
var holder: Node3D
var slots := {}        # slot_id -> {meshes:[], equipped:bool, btn:Button, state:Label}
var selected := "top"
var status_label: Label

func _record() -> void:
	if not recording: return
	root.get_texture().get_image().save_jpg(FRAMES + "/f%04d.jpg" % frame_no, 0.87)
	frame_no += 1

func _shot(n: String) -> void:
	await process_frame; await process_frame
	print("SHOT ", n, " err=", root.get_texture().get_image().save_png(OUT + "/" + n + ".png"))

func _find(node: Node, type: String, out: Array) -> void:
	if node.is_class(type): out.append(node)
	for c in node.get_children(): _find(c, type, out)

func _load_glb(path: String) -> Node3D:
	var doc := GLTFDocument.new()
	var state := GLTFState.new()
	var err := doc.append_from_file(path, state)
	print("GLB ", path, " err=", err)
	return doc.generate_scene(state) as Node3D

func _hair_scissor(node: Node) -> void:
	if node is MeshInstance3D:
		var mi := node as MeshInstance3D
		for si in mi.get_surface_override_material_count():
			var m := mi.get_active_material(si)
			if m is StandardMaterial3D and ("hair" in m.resource_name.to_lower() or "lash" in m.resource_name.to_lower()):
				var d := (m as StandardMaterial3D).duplicate() as StandardMaterial3D
				d.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA_SCISSOR
				d.alpha_scissor_threshold = 0.08
				mi.set_surface_override_material(si, d)
	for c in node.get_children(): _hair_scissor(c)

## The actual equip: piece meshes (already morph-conformed to Dani's body and
## weight-transferred onto her 338-joint skeleton) become visible ON her.
func equip(slot_id: String, on: bool) -> void:
	var s: Dictionary = slots[slot_id]
	s.equipped = on
	for mi in s.meshes:
		(mi as MeshInstance3D).visible = on
	(s.state as Label).text = "EQUIPPED ON MODEL" if on else "not equipped"
	(s.state as Label).add_theme_color_override("font_color",
		Color(1.0, 0.84, 0.25) if on else Color(0.55, 0.57, 0.62))
	selected = slot_id
	status_label.text = ("Equipped: " if on else "Removed: ") + s.label + "  (slot " + slot_id + ")"
	print("EQUIP ", slot_id, " on=", on, " meshes=", s.meshes.size())

func recolor(slot_id: String, tint: Color) -> void:
	var s: Dictionary = slots[slot_id]
	for mi in s.meshes:
		var m := mi as MeshInstance3D
		for si in m.get_surface_override_material_count():
			var mat := m.get_active_material(si)
			if mat is StandardMaterial3D:
				var d := (mat as StandardMaterial3D).duplicate() as StandardMaterial3D
				d.albedo_color = tint
				m.set_surface_override_material(si, d)
	status_label.text = "Recolour " + s.label + " -> " + tint.to_html(false)
	print("RECOLOUR ", slot_id, " ", tint)

func _style(bg: Color) -> StyleBoxFlat:
	var sb := StyleBoxFlat.new()
	sb.bg_color = bg
	sb.set_corner_radius_all(6)
	sb.set_content_margin_all(8)
	return sb

func _build_ui() -> void:
	var layer := CanvasLayer.new(); root.add_child(layer)
	var panel := PanelContainer.new()
	panel.position = Vector2(14, 14); panel.size = Vector2(330, 872)
	panel.add_theme_stylebox_override("panel", _style(Color(0.05, 0.05, 0.08, 0.92)))
	layer.add_child(panel)
	var vb := VBoxContainer.new()
	vb.add_theme_constant_override("separation", 10)
	panel.add_child(vb)
	var title := Label.new(); title.text = "CREATE A SUPERSTAR"
	title.add_theme_font_size_override("font_size", 24)
	title.add_theme_color_override("font_color", Color(1, 0.84, 0.25))
	vb.add_child(title)
	var sub := Label.new(); sub.text = "ATTIRE  ·  click a part = worn on Dani"
	sub.add_theme_color_override("font_color", Color(0.8, 0.82, 0.88))
	vb.add_child(sub)
	var defs := [
		["top", "Bikini Top (pleated)", "attire_dani_vega_bra.png"],
		["bottom", "Bikini Bottom (pleated)", "attire_dani_vega_panties.png"],
		["shoulders", "Shoulder Pads", "attire_lilith_lilith_shoulderpads.png"],
		["knees", "Knee Pads", "cgt-knee-pads.png"],
	]
	for d in defs:
		var row := HBoxContainer.new()
		row.add_theme_constant_override("separation", 10)
		vb.add_child(row)
		var img := Image.load_from_file(THUMBS + d[2])
		var tr := TextureRect.new()
		if img: tr.texture = ImageTexture.create_from_image(img)
		tr.custom_minimum_size = Vector2(74, 74)
		tr.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
		tr.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_COVERED
		row.add_child(tr)
		var col := VBoxContainer.new(); row.add_child(col)
		var btn := Button.new(); btn.text = d[1]
		btn.custom_minimum_size = Vector2(205, 40)
		var sid: String = d[0]
		btn.pressed.connect(func() -> void: equip(sid, not slots[sid].equipped))
		col.add_child(btn)
		var state := Label.new(); state.text = "not equipped"
		col.add_child(state)
		slots[sid] = {"label": d[1], "meshes": [], "equipped": false, "btn": btn, "state": state}
	var cl := Label.new(); cl.text = "COLOUR (selected part, on model)"
	cl.add_theme_color_override("font_color", Color(0.8, 0.82, 0.88))
	vb.add_child(cl)
	var sw := HBoxContainer.new(); sw.add_theme_constant_override("separation", 8)
	vb.add_child(sw)
	for c in [Color(1, 1, 1), Color(0.85, 0.1, 0.16), Color(0.1, 0.35, 0.95),
			Color(0.05, 0.75, 0.35), Color(0.55, 0.15, 0.85), Color(0.08, 0.08, 0.1)]:
		var b := Button.new(); b.custom_minimum_size = Vector2(42, 42)
		b.add_theme_stylebox_override("normal", _style(c))
		var cc: Color = c
		b.pressed.connect(func() -> void: recolor(selected, cc))
		sw.add_child(b)
	status_label = Label.new(); status_label.text = "Pilot: Dani Vega"
	status_label.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	vb.add_child(status_label)
	var prompt := Label.new()
	prompt.text = "A Equip/Remove   Y Rotate   Start Done"
	prompt.add_theme_color_override("font_color", Color(0.6, 0.62, 0.68))
	vb.add_child(prompt)

func _run() -> void:
	DirAccess.make_dir_recursive_absolute(OUT)
	DirAccess.make_dir_recursive_absolute(FRAMES)
	var world := Node3D.new(); root.add_child(world)
	var env := WorldEnvironment.new(); var e := Environment.new()
	e.background_mode = Environment.BG_COLOR; e.background_color = Color(0.10, 0.11, 0.14)
	e.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
	e.ambient_light_color = Color(0.82, 0.84, 0.90); e.ambient_light_energy = 0.8
	e.tonemap_mode = Environment.TONE_MAPPER_ACES
	env.environment = e; world.add_child(env)
	var sun := DirectionalLight3D.new(); sun.rotation_degrees = Vector3(-50, -30, 0)
	sun.light_energy = 1.15; sun.shadow_enabled = true; world.add_child(sun)
	var floor_mi := MeshInstance3D.new(); var plane := PlaneMesh.new()
	plane.size = Vector2(40, 40)
	var fm := StandardMaterial3D.new(); fm.albedo_color = Color(0.24, 0.25, 0.29)
	plane.material = fm; floor_mi.mesh = plane; world.add_child(floor_mi)
	var cam := Camera3D.new(); cam.fov = 38.0; world.add_child(cam)
	cam.look_at_from_position(Vector3(0.55, 1.08, -3.55), Vector3(0.55, 0.92, 0), Vector3.UP)

	holder = Node3D.new(); holder.position = Vector3(0.55, 0, 0); holder.rotation.y = PI
	world.add_child(holder)
	var inst := _load_glb("res://models/dani_anim.glb")
	holder.add_child(inst)
	_hair_scissor(inst)
	var skels: Array = []; _find(inst, "Skeleton3D", skels)
	var skel: Skeleton3D = null
	for s in skels:
		if skel == null or (s as Skeleton3D).get_bone_count() > skel.get_bone_count(): skel = s
	print("PILOT Dani bones=", skel.get_bone_count())
	var gear := _load_glb("res://models/dani_gear_hq.glb")
	holder.add_child(gear)
	var gmeshes: Array = []; _find(gear, "MeshInstance3D", gmeshes)
	_build_ui()
	for mi in gmeshes:
		var m := mi as MeshInstance3D
		m.skeleton = m.get_path_to(skel)   # shared skeleton: 2K method
		var mat_name := ""
		var mat := m.get_active_material(0)
		if mat: mat_name = mat.resource_name.to_lower()
		var n := m.name.to_lower()
		var slot_id := ""
		if "tops" in mat_name: slot_id = "top"
		elif "pants" in mat_name: slot_id = "bottom"
		elif "shoulder" in n: slot_id = "shoulders"
		elif "knee" in n: slot_id = "knees"
		print("GEAR mesh=", m.name, " mat=", mat_name, " slot=", slot_id)
		if slot_id != "":
			slots[slot_id].meshes.append(m)
			m.visible = false
	var aps: Array = []; _find(inst, "AnimationPlayer", aps)
	var ap: AnimationPlayer = aps[0]
	for clip in ["Idle_Loop", "Walk_Loop"]:
		for a in ap.get_animation_list():
			if a.ends_with(clip): ap.get_animation(a).loop_mode = Animation.LOOP_LINEAR
	ap.play("Idle_Loop")
	for t in 40: await physics_frame

	# Start: bikini worn, pads not yet (never bare in proof)
	equip("top", true); equip("bottom", true)
	for t in 20: await physics_frame
	await _shot("01-bikini-worn-on-model")

	recording = true
	# Click shoulder pads tile -> attaches on model
	(slots["shoulders"].btn as Button).pressed.emit()
	for t in 45: await physics_frame; _record()
	await _shot("02-shoulder-pads-equipped")
	# Click knee pads tile
	(slots["knees"].btn as Button).pressed.emit()
	for t in 45: await physics_frame; _record()
	await _shot("03-knee-pads-equipped")
	# Recolour top crimson while worn
	selected = "top"
	recolor("top", Color(0.85, 0.1, 0.16))
	for t in 30: await physics_frame; _record()
	await _shot("04-top-recoloured-on-model")
	# Rotate preview full turn
	for i in 90:
		holder.rotation.y += TAU / 90.0
		await physics_frame; _record()
	await _shot("05-rotated-back-to-front")
	# Walk: weights carry every piece with the body
	ap.play("Walk_Loop")
	for t in 150: await physics_frame; _record()
	await _shot("06-walking-all-pieces-worn")
	ap.play("Idle_Loop")
	# Remove + re-equip shoulder pads to prove toggle on model
	(slots["shoulders"].btn as Button).pressed.emit()
	for t in 30: await physics_frame; _record()
	await _shot("07-shoulder-pads-removed")
	(slots["shoulders"].btn as Button).pressed.emit()
	for t in 30: await physics_frame; _record()
	await _shot("08-shoulder-pads-back-on")
	recording = false
	var ok := true
	for sid in slots:
		if not slots[sid].equipped or slots[sid].meshes.is_empty(): ok = false
	print("EQUIP_ON_MODEL ", "PASS" if ok else "FAIL", " frames=", frame_no)
	quit(0 if ok else 1)

func _initialize() -> void:
	_run()
