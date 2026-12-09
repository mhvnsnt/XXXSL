extends Node
## Parts catalogue feed test (headless). Run:
##   godot --headless --path . res://tests/parts_catalogue_test.tscn
## Proves the parts catalogue (league/data/parts_catalogue.json) is USABLE
## through LeagueData, not just present on disk:
##   1. LeagueData carries every part the feed file holds, with the
##      by_slot index intact.
##   2. The hard-gear slots are populated (helmets / knee_pads from the
##      CGTrader masters) and the proof-fitted gear resolves to Lucia.
##   3. Per-girl lookup returns her own attire pieces.
## Assertions are data-driven: expected counts are read from the feed
## file itself, so the test survives catalogue regeneration.
## Prints PASS/FAIL lines and exits with the failure count.

var failures := 0

func check(label: String, ok: bool, detail: String = "") -> void:
	print(("PASS " if ok else "FAIL ") + label + ((" | " + detail) if detail != "" else ""))
	if not ok:
		failures += 1

func _ready() -> void:
	var ld = get_node("/root/LeagueData")
	var raw: Variant = JSON.parse_string(
		FileAccess.get_file_as_string("res://league/data/parts_catalogue.json"))
	check("feed file parses", raw is Dictionary)
	var feed: Dictionary = raw if raw is Dictionary else {}
	var feed_parts: Array = feed.get("parts", [])
	var feed_counts: Dictionary = (feed.get("counts", {}) as Dictionary).get("by_slot", {})

	check("LeagueData parts catalogue loaded", ld.parts_catalogue.size() == feed_parts.size(),
		"%d vs feed %d" % [ld.parts_catalogue.size(), feed_parts.size()])
	check("LeagueData parts total > 300", ld.parts_catalogue.size() > 300,
		str(ld.parts_catalogue.size()))
	check("by_slot index loaded", ld.parts_by_slot.size() > 0,
		str(ld.parts_by_slot.size()))

	for slot in ["helmets", "knee_pads", "hairstyles", "team_kits", "bras_tops", "footwear"]:
		check("slot populated: " + slot,
			ld.parts_in_slot(slot).size() == int(feed_counts.get(slot, 0))
			and ld.parts_in_slot(slot).size() > 0,
			str(ld.parts_in_slot(slot).size()))

	var helmet: Dictionary = ld.part_by_id("cgt-sport-cycling-helmet")
	check("helmet part resolves", not helmet.is_empty())
	check("helmet filed under helmets", String(helmet.get("slot", "")) == "helmets")
	check("helmet proof-fitted to Lucia (Sk1p)",
		(helmet.get("fitted_bodies", []) as Array).has("lucia_sk1p"),
		str(helmet.get("fitted_bodies", [])))
	var pads: Dictionary = ld.part_by_id("cgt-knee-pads")
	check("knee pads proof-fitted to Lucia (Sk1p)",
		(pads.get("fitted_bodies", []) as Array).has("lucia_sk1p"),
		str(pads.get("fitted_bodies", [])))

	var mei_parts: Array = ld.parts_for_girl("mei")
	check("Mei's own pieces resolve", mei_parts.size() == 31, str(mei_parts.size()))
	var lucia_parts: Array = ld.parts_for_girl("lucia_sk1p")
	check("Lucia carries her 7 own pieces + 2 proof fits", lucia_parts.size() == 9,
		str(lucia_parts.size()))
	check("hair library in hairstyles slot",
		not ld.part_by_id("component:cartoon-hair-50plus").is_empty()
		and String(ld.part_by_id("component:cartoon-hair-50plus").get("slot", "")) == "hairstyles")
	check("kit template flagged template-only",
		String(ld.part_by_id("cgt-soccer-kit-template").get("fitted_state", "")) == "template_only_never_fitted")

	print("PARTS CATALOGUE TEST DONE failures=", failures)
	get_tree().quit(failures)
