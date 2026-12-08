extends Node3D
## Models showcase: loads every exported girl GLB in models/ plus the pilot
## walk-loop base, spaced in a row on a floor, lit, with a slow orbit camera.
## Open models_showcase.tscn and run the scene (F6) to view interactively.

const MODELS := [
	"res://models/lucia_sk1p.glb",
	"res://models/mandy.glb",
	"res://models/vicki.glb",
	"res://models/lucia_hobossy.glb",
	"res://models/valentina.glb",
	"res://models/pilot_female_walkloop.glb",
]
const SPACING := 2.2

var _pivot: Node3D
var _angle := 0.0

func _ready() -> void:
	_pivot = Node3D.new()
	add_child(_pivot)
	var x := -SPACING * float(MODELS.size() - 1) / 2.0
	for path in MODELS:
		var ps: PackedScene = load(path)
		if ps == null:
			push_warning("showcase: could not load " + path)
			continue
		var inst: Node3D = ps.instantiate()
		inst.position = Vector3(x, 0, 0)
		_pivot.add_child(inst)
		var ap := _find_animation_player(inst)
		if ap != null:
			for anim in ap.get_animation_list():
				if anim.to_lower().contains("walk"):
					ap.play(anim)
					break
		x += SPACING
	var cam := Camera3D.new()
	cam.name = "Camera3D"
	cam.position = Vector3(0, 1.6, 9.5)
	add_child(cam)
	cam.look_at(Vector3(0, 1.0, 0), Vector3.UP)
	cam.current = true

func _process(delta: float) -> void:
	_angle += delta * 0.05
	if _pivot:
		_pivot.rotation.y = sin(_angle) * 0.35

func _find_animation_player(n: Node) -> AnimationPlayer:
	if n is AnimationPlayer:
		return n
	for c in n.get_children():
		var r := _find_animation_player(c)
		if r != null:
			return r
	return null
