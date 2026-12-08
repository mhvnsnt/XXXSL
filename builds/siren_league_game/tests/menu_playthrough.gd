extends SceneTree
## Bootstrap for the menu playthrough proof. Run under Xvfb:
##   xvfb-run godot --display-driver x11 --rendering-driver opengl3 \
##     --path . -s res://tests/menu_playthrough.gd
## Adds the driver node to the root (so it survives scene changes),
## then boots the game's real main scene — the hub — exactly as a
## player launch does. The driver takes it from there.

func _init() -> void:
	call_deferred("_boot")

func _boot() -> void:
	var driver = load("res://tests/menu_playthrough_driver.gd").new()
	driver.name = "MenuPlaythroughDriver"
	root.add_child(driver)
	change_scene_to_file("res://league/hub/hub.tscn")
