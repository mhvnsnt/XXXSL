extends Node
## Locker data-feed test (headless). Run:
##   godot --headless --path . res://tests/locker_components_test.tscn
## Proves the components + attires feeds are USABLE in the Locker, not
## just loaded by LeagueData:
##   1. LeagueData carries the components library (25 packs), the
##      recorded applications, and the per-girl attire files (25).
##   2. The Locker scene has a Components tab; focusing Menat shows
##      her recorded pilot application; focusing Mei shows her piece
##      library + reskin summary from her attire file.
## Prints PASS/FAIL lines and exits with the failure count.

var failures := 0

func check(label: String, ok: bool, detail: String = "") -> void:
	print(("PASS " if ok else "FAIL ") + label + ((" | " + detail) if detail != "" else ""))
	if not ok:
		failures += 1

func _tab_text(locker: Node) -> String:
	var parts := PackedStringArray()
	for l in locker.find_children("*", "Label", true, false):
		parts.append((l as Label).text)
	return "\n".join(parts)

func _ready() -> void:
	var ld = get_node("/root/LeagueData")
	check("LeagueData components library loaded", ld.components.size() == 25, str(ld.components.size()))
	check("LeagueData component applications loaded", ld.component_applications.size() >= 1,
		str(ld.component_applications.size()))
	check("LeagueData attire files loaded", ld.attire_files.size() == 25, str(ld.attire_files.size()))
	check("Menat has a recorded application", ld.component_applications_for("menat").size() == 1)
	check("component lookup by id works", String(ld.component_by_id("sy200-g8").get("name", "")).contains("SY 200"))
	check("Mei attire file carries reskins", (ld.attire_file_of("mei").get("selectable_summary", {}) as Dictionary).get("reskin_variants", 0) == 62)
	check("LeagueData packages cover 26 girls", ld.packages.size() == 26, str(ld.packages.size()))
	check("Mei has a character package", ld.packages.has("mei"))

	var ps = load("res://league/locker/locker.tscn")
	check("locker.tscn loads", ps != null)
	var locker = ps.instantiate()
	add_child(locker)
	await get_tree().process_frame
	await get_tree().process_frame
	var tabs: Array = locker.find_children("*", "TabContainer", true, false)
	check("locker has a tab container", tabs.size() > 0)
	if tabs.size() > 0:
		var tc := tabs[0] as TabContainer
		var titles := PackedStringArray()
		for i in tc.get_tab_count():
			titles.append(tc.get_tab_title(i))
		check("Components tab exists", titles.has("Components"), ", ".join(titles))
	locker.select_girl("menat")
	await get_tree().process_frame
	var t1 := _tab_text(locker)
	check("Menat focus shows her recorded dial", t1.contains("PBMSY200GlutesSize"), "")
	check("Components tab lists the library", t1.contains("COMPONENT LIBRARY (25 packs)"))
	locker.select_girl("marisa")
	await get_tree().process_frame
	var t2 := _tab_text(locker)
	check("Marisa focus shows reskin summary", t2.contains("reskin variants: 26"), "")
	locker.select_girl("laura_matsuda")
	await get_tree().process_frame
	var t3 := _tab_text(locker)
	check("Laura focus bridges package slug -> attire file (laura)", t3.contains("reskin variants: 44"), "")
	locker.select_girl("mei")
	await get_tree().process_frame
	var t4 := _tab_text(locker)
	check("Mei focus shows her name (package focus works)", t4.contains("MEI"), "")
	check("Mei focus shows her reskin summary", t4.contains("reskin variants: 62"), "")
	print("LOCKER COMPONENTS TEST DONE failures=", failures)
	get_tree().quit(failures)
