extends Node
## Jolt physics proof (headless). Run:
##   godot --headless --path . res://tests/physics_jolt_test.tscn
##   1. The project's configured 3D physics engine is Jolt.
##   2. A RigidBody3D dropped over a StaticBody3D floor falls under
##      gravity and comes to rest on the floor (the engine is actually
##      simulating, not just named in project.godot).
##   3. A CharacterBody3D (the fighter/battle body type) falls and
##      lands via move_and_slide.
## Prints PASS/FAIL lines and exits with the failure count.

var failures := 0

func check(label: String, ok: bool, detail: String = "") -> void:
	print(("PASS " if ok else "FAIL ") + label + ((" | " + detail) if detail != "" else ""))
	if not ok:
		failures += 1

func _ready() -> void:
	var engine_name := String(ProjectSettings.get_setting("physics/3d/physics_engine", ""))
	check("configured 3D physics engine is Jolt", engine_name == "Jolt Physics", engine_name)

	var world := Node3D.new()
	add_child(world)
	var floor_body := StaticBody3D.new()
	var floor_shape := CollisionShape3D.new()
	var box := BoxShape3D.new()
	box.size = Vector3(20, 1, 20)
	floor_shape.shape = box
	floor_body.add_child(floor_shape)
	floor_body.position = Vector3(0, -0.5, 0)
	world.add_child(floor_body)

	var rb := RigidBody3D.new()
	var rb_shape := CollisionShape3D.new()
	var rb_box := BoxShape3D.new()
	rb_box.size = Vector3.ONE
	rb_shape.shape = rb_box
	rb.add_child(rb_shape)
	rb.position = Vector3(0, 6, 0)
	world.add_child(rb)

	var cb := CharacterBody3D.new()
	var cb_shape := CollisionShape3D.new()
	var cap := CapsuleShape3D.new()
	cap.radius = 0.35
	cap.height = 1.7
	cb_shape.shape = cap
	cb.add_child(cb_shape)
	cb.position = Vector3(3, 6, 0)
	world.add_child(cb)

	var start_y := rb.position.y
	# 150 physics ticks at 60 Hz = 2.5 s of simulation.
	for i in 150:
		await get_tree().physics_frame
		if cb.is_inside_tree():
			cb.velocity = Vector3(0, -9.8, 0)
			cb.move_and_slide()
	check("rigid body fell under gravity", rb.position.y < start_y - 1.0,
		"y %.2f -> %.2f" % [start_y, rb.position.y])
	check("rigid body rests on the floor", abs(rb.position.y - 0.5) < 0.15,
		"rest y=%.3f" % rb.position.y)
	check("rigid body settled (near-zero velocity)", rb.linear_velocity.length() < 0.25,
		"|v|=%.3f" % rb.linear_velocity.length())
	check("character body landed on the floor", cb.is_on_floor() and cb.position.y < 1.2,
		"y=%.3f on_floor=%s" % [cb.position.y, str(cb.is_on_floor())])
	print("PHYSICS JOLT TEST DONE failures=", failures)
	get_tree().quit(failures)
