extends Node
## Wait until a demo body has a real model, dump its indicator state,
## and save a viewport screenshot at that moment.

var _tb: Node
var _frames := 0

func _ready() -> void:
	Engine.time_scale = 6.0
	var ps := load("res://league/team_battle/team_battle.tscn") as PackedScene
	_tb = ps.instantiate()
	add_child(_tb)
	_tb.call("start_demo", 20261203)

func _process(_delta: float) -> void:
	_frames += 1
	if _frames < 30:
		return
	for key in ["_atk", "_def"]:
		var b: Variant = _tb.get(key)
		if b is Dictionary and (b as Dictionary).get("model") != null:
			var d := b as Dictionary
			var disc := d.get("disc") as MeshInstance3D
			var ring := d.get("ring") as MeshInstance3D
			var label := d.get("label") as Label3D
			print("[RingProbe2] ", key,
				" has_model=true",
				" disc_vis=", disc.visible if disc else "?",
				" ring_vis=", ring.visible if ring else "?",
				" label_vis=", label.visible if label else "?",
				" girl=", label.text if label else "?")
			await RenderingServer.frame_post_draw
			var img := get_viewport().get_texture().get_image()
			img.save_png("res://screenshots/ring_probe.png")
			print("[RingProbe2] saved ring_probe.png")
			get_tree().quit(0)
			return
	if _frames > 20000:
		print("[RingProbe2] TIMEOUT no model body found")
		get_tree().quit(1)
