extends Node
## Micro-test: build ONE body via team_battle._make_body, assign the
## Lucia model via _assign_body, place the battle camera at a typical
## rep distance, and screenshot. Shows exactly what the ring looks like
## in-engine next to a stand-in body (disc + label) for contrast.

var _frames := 0
var _tb: Node

func _ready() -> void:
	var ps := load("res://league/team_battle/team_battle.tscn") as PackedScene
	_tb = ps.instantiate()
	add_child(_tb)
	# hide the HUD/field clutter: we build our own stage on the battle
	# scene's field using its own body factory.
	_tb.set("_body_counter", 0)  # BODY_CYCLE[0] is the Lucia GLB
	var atk: Dictionary = _tb.call("_make_body", 0)
	var def: Dictionary = _tb.call("_make_body", 1)
	(atk["root"] as Node3D).position = Vector3(-1.2, 0, 0)
	(def["root"] as Node3D).position = Vector3(1.2, 0, 0)
	_tb.call("_assign_body", atk, {"name": "Lucia Placeholder"}, 0)
	_tb.call("_assign_body", def, {"name": "Standin Girl"}, 1)
	print("[RingView] atk disc_vis=", (atk["disc"] as MeshInstance3D).visible,
		" ring_vis=", (atk["ring"] as MeshInstance3D).visible,
		" model=", atk["model"] != null)
	var cam := Camera3D.new()
	cam.fov = 40.0
	add_child(cam)
	cam.global_position = Vector3(0, 2.2, 5.2)
	cam.look_at(Vector3(0, 0.8, 0), Vector3.UP)
	cam.current = true
	var sun := DirectionalLight3D.new()
	sun.rotation_degrees = Vector3(-50, -30, 0)
	sun.light_energy = 1.4
	add_child(sun)
	var we := WorldEnvironment.new()
	var env := Environment.new()
	env.background_mode = Environment.BG_COLOR
	env.background_color = Color(0.05, 0.05, 0.06)
	env.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
	env.ambient_light_color = Color(0.6, 0.62, 0.65)
	env.ambient_light_energy = 0.8
	we.environment = env
	add_child(we)
	var ground := MeshInstance3D.new()
	var plane := PlaneMesh.new()
	plane.size = Vector2(30, 30)
	ground.mesh = plane
	var gm := StandardMaterial3D.new()
	gm.albedo_color = Color(0.05, 0.35, 0.10)
	ground.material_override = gm
	add_child(ground)

func _process(_delta: float) -> void:
	_frames += 1
	if _frames == 20:
		await RenderingServer.frame_post_draw
		var img := get_viewport().get_texture().get_image()
		img.save_png("res://screenshots/ring_view.png")
		print("[RingView] saved ring_view.png")
		get_tree().quit(0)
