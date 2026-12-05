extends Node3D
## Swimming wiring proof for the Bounded Buoyancy module (addons/bounded_buoyancy/).
## Builds three BoundedBuoyancyBody spheres over a plain water_level = 0 plane
## (the addon's no-water-node fallback path) and steps real physics:
##   - "floater" (density 500, half of water) dropped from 3 m -> must settle at the surface
##   - "riser"   (density 100) started 3 m under water        -> must rise to the surface
##   - "sinker"  (density 3000) dropped from 3 m               -> must sink well below
## Run: godot --headless --path . res://modules/swimming/swim_test.tscn
## Prints PASS/FAIL lines and exits with the failure count.

const RUN_FRAMES := 360 # 6 s of physics at 60 fps
const BB_BODY := preload("res://addons/bounded_buoyancy/bounded_buoyancy_body.gd")

var failures := 0
var _frames := 0
var _bodies := {}

func check(label: String, ok: bool, detail: String = "") -> void:
	print(("PASS " if ok else "FAIL ") + label + ((" | " + detail) if detail != "" else ""))
	if not ok:
		failures += 1

func _make_body(body_name: String, density: float, pos: Vector3) -> RigidBody3D:
	var body: RigidBody3D = BB_BODY.new()
	body.name = body_name
	body.density = density
	body.water_level = 0.0
	body.water_density = 1000.0
	var shape := CollisionShape3D.new()
	var sphere := SphereShape3D.new()
	sphere.radius = 0.5
	shape.shape = sphere
	body.add_child(shape)
	body.position = pos
	add_child(body)
	return body

func _ready() -> void:
	_bodies["floater"] = _make_body("floater", 500.0, Vector3(-3, 3, 0))
	_bodies["riser"] = _make_body("riser", 100.0, Vector3(0, -3, 0))
	_bodies["sinker"] = _make_body("sinker", 3000.0, Vector3(3, 3, 0))
	check("three buoyancy bodies built", _bodies.size() == 3)

func _physics_process(_delta: float) -> void:
	_frames += 1
	if _frames < RUN_FRAMES:
		return
	var floater: Node3D = _bodies["floater"]
	var riser: Node3D = _bodies["riser"]
	var sinker: Node3D = _bodies["sinker"]
	check("floater settles at the surface", absf(floater.position.y) < 0.6,
		"y=%.2f (dropped from 3.0, water at 0)" % floater.position.y)
	check("riser rises to the surface", riser.position.y > -0.6 and riser.position.y < 1.0,
		"y=%.2f (started at -3.0)" % riser.position.y)
	check("sinker sinks", sinker.position.y < -5.0,
		"y=%.2f (dropped from 3.0)" % sinker.position.y)
	print("SWIM TEST DONE failures=", failures)
	get_tree().quit(failures)
