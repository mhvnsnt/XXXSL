extends Node
## Island proof capture (needs a display - run under xvfb, NOT --headless).
## Usage: godot --path . res://tests/island_capture.tscn
## Hosts the island in the "island_host" group: the island's tour walks
## plaza -> fight gym -> basketball lot -> football gate and saves its
## own shots; when the tour uses the football gate, the island calls
## request_mode_load() here instead of changing scene, so this runner
## swaps in the real Team Route Battle scene and screenshots it as
## island_entry_football.png. One run proves: walkable island, two+
## districts on screen, and a gate that loads its mode.

var _entered := false

func _ready() -> void:
	add_to_group("island_host")
	var ps = load("res://league/island/island.tscn")
	if ps == null:
		push_error("island_capture: island scene failed to load")
		get_tree().quit(3)
		return
	var inst = ps.instantiate()
	add_child(inst)
	inst.start_tour()
	print("island_capture: island hosted, tour started")

func request_mode_load(path: String, district_id: String) -> void:
	if _entered:
		return
	_entered = true
	print("island_capture: gate entry district=", district_id, " -> ", path)
	for c in get_children():
		remove_child(c)
		c.queue_free()
	await get_tree().create_timer(0.6).timeout
	var ps = load(path)
	if ps == null:
		push_error("island_capture: mode failed to load: " + path)
		get_tree().quit(4)
		return
	add_child(ps.instantiate())
	await get_tree().create_timer(5.0).timeout
	await RenderingServer.frame_post_draw
	var img := get_viewport().get_texture().get_image()
	var err := img.save_png("res://screenshots/island_entry_football.png")
	print("island_capture: saved res://screenshots/island_entry_football.png err=", err, " size=", img.get_size())
	get_tree().quit(0 if err == OK else 5)
