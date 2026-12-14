extends Node
## SOLO-GIRL PERFECT-BASE PROOF (defect gate, 2026-12-14).
## One girl alone, rest pose, 4 angles, low res — proves skin/textures,
## hair seating, whole mesh, proportions BEFORE any bout is filmed.
## Applies the same ALWAYS_HIDE defect list as LockerFightApply so
## artifact planes / duplicate variants cannot sneak into the proof.
## Usage (RAM window only, MemAvailable >= 2.5 GB):
##   SOLO_GIRL=laura_matsuda xvfb-run ~/workspace/tools/godot/Godot_v4.7-stable_linux.x86_64 \
##     --resolution 960x540 --path . res://tests/solo_girl_capture.tscn
## Stills land in ~/workspace/solo_frames/<girl>_angle<N>.jpg.
## Exit 0 = captured; 2 = model load failed; 3 = no meshes visible.

const OUT_DIR := "/home/hatch/workspace/solo_frames"
const ALWAYS_HIDE := ["plane", "lilithbodyfuta", "0bodyfuta",
	"mileenaxhair2", "2hair"]
const HIDE_BY_SLUG := {
	"esau": ["bodydmx", "blank"],
	"hsien_ko": ["blank"],
}

var _girl := "laura_matsuda"
var _angle := 0
var _cam: Camera3D
var _wait := 0


func _norm(s: String) -> String:
	var out := ""
	for ch in s.to_lower():
		if (ch >= "a" and ch <= "z") or (ch >= "0" and ch <= "9"):
			out += ch
	return out


func _ready() -> void:
	var env_girl := OS.get_environment("SOLO_GIRL")
	if env_girl != "":
		_girl = env_girl
	DirAccess.make_dir_recursive_absolute(OUT_DIR)
	var path := "res://models/%s.glb" % _girl
	var doc := GLTFDocument.new()
	var state := GLTFState.new()
	var err := doc.append_from_file(ProjectSettings.globalize_path(path), state)
	if err != OK:
		push_error("solo: append_from_file %s err=%d" % [path, err])
		get_tree().quit(2)
		return
	var inst := doc.generate_scene(state) as Node3D
	if inst == null:
		push_error("solo: generate_scene null for %s" % path)
		get_tree().quit(2)
		return
	add_child(inst)
	var hide_slug: Array = HIDE_BY_SLUG.get(_girl, [])
	var visible_meshes := 0
	var stack: Array = [inst]
	while not stack.is_empty():
		var n: Node = stack.pop_back()
		for c in n.get_children():
			stack.append(c)
		if n is MeshInstance3D:
			var mi := n as MeshInstance3D
			if _norm(mi.name) in ALWAYS_HIDE or _norm(mi.name) in hide_slug:
				mi.visible = false
				print("solo: defect-hide ", mi.name)
			elif mi.visible:
				visible_meshes += 1
	print("solo: %s visible meshes=%d" % [_girl, visible_meshes])
	if visible_meshes == 0:
		get_tree().quit(3)
		return
	# Neutral studio: floor disc, key + fill light, orbiting camera.
	var floor_mi := MeshInstance3D.new()
	var disc := CylinderMesh.new()
	disc.top_radius = 1.2
	disc.bottom_radius = 1.2
	disc.height = 0.02
	floor_mi.mesh = disc
	floor_mi.position = Vector3(0, -0.01, 0)
	add_child(floor_mi)
	var key := DirectionalLight3D.new()
	key.rotation_degrees = Vector3(-45, 30, 0)
	key.light_energy = 1.2
	add_child(key)
	var fill := DirectionalLight3D.new()
	fill.rotation_degrees = Vector3(-20, -120, 0)
	fill.light_energy = 0.5
	add_child(fill)
	_cam = Camera3D.new()
	_cam.fov = 40.0
	add_child(_cam)
	_place_cam()


func _place_cam() -> void:
	var a := deg_to_rad(90.0 * float(_angle))
	_cam.position = Vector3(sin(a) * 3.2, 1.0, cos(a) * 3.2)
	_cam.look_at(Vector3(0, 0.85, 0), Vector3.UP)
	_wait = 0


func _process(_delta: float) -> void:
	if _cam == null:
		return
	_wait += 1
	if _wait < 5: # let the renderer settle after each camera move
		return
	var img := get_viewport().get_texture().get_image()
	var out := "%s/%s_angle%d.jpg" % [OUT_DIR, _girl, _angle]
	var err := img.save_jpg(out, 0.92)
	print("solo: saved %s err=%d" % [out, err])
	_angle += 1
	if _angle >= 4:
		print("solo: DONE %s" % _girl)
		get_tree().quit(0)
		return
	_place_cam()
