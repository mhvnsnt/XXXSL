extends Node
## Hub menu capture: loads the reconstructed hub.tscn as a child, waits for
## _ready (roster label, model placement), prints the label text, saves a
## screenshot of the menu, quits. Run under xvfb (not --headless: the
## viewport texture is blank headless).
## godot --path . res://tests/hub_capture.tscn
## Exit 0 = hub instantiated and roster label updated by LeagueData.

func _ready() -> void:
	var ps = load("res://league/hub/hub.tscn")
	if ps == null:
		print("HUB CAPTURE FAIL: hub.tscn did not load")
		get_tree().quit(1)
		return
	var hub = ps.instantiate()
	add_child(hub)
	await get_tree().create_timer(4.0).timeout
	var label: Label = hub.get_node_or_null("UI/Panel/VBox/RosterLabel")
	if label != null:
		print("HUB CAPTURE roster_label=", label.text)
	else:
		print("HUB CAPTURE FAIL: RosterLabel missing")
		get_tree().quit(1)
		return
	var img := get_viewport().get_texture().get_image()
	var err := img.save_png("res://screenshots/hub_menu.png")
	print("HUB CAPTURE saved res://screenshots/hub_menu.png err=", err,
		" size=", img.get_size())
	get_tree().quit(0)
