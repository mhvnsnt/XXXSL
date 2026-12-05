extends SceneTree

const PhysicsExportDataScript = preload("res://modules/openfairway/tools/shot_calibration/physics_export_data.gd")

## Headless JSON exporter for all shot files using PhysicsAdapter simulation.
## Auto-discovers all *.json files in res://modules/openfairway/assets/data/ (skips non-shot files).
## Usage: godot --headless --script tools/shot_calibration/export_physics_json.gd
## Optional: godot --headless --script tools/shot_calibration/export_physics_json.gd -- --output=res://modules/openfairway/assets/data/calibration/physics.json

func _init() -> void:
	var exporter = PhysicsExportDataScript.new()
	var rows := exporter.collect_rows()
	var output_path := exporter.resolve_output_path(PhysicsExportDataScript.DEFAULT_JSON_OUTPUT_PATH)
	var error := exporter.write_json(rows, output_path)
	if error != OK:
		quit(1)
		return

	printerr("Wrote physics JSON to %s" % output_path)
	quit()
