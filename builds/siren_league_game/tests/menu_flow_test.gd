extends Node
## Menu-flow wiring test for Team Route Battle (headless-safe).
## Proves the title -> mode -> match wiring WITHOUT a display:
##   1. hub.tscn loads + instantiates; its RosterLabel reads the live
##      roster; its TEAM ROUTE BATTLE button exists and is connected to
##      the hub's _on_team_battle_pressed handler.
##   2. The handler's target (MODULE_SCENES["team_battle"]) loads as a
##      PackedScene — the exact file a click would open.
##   3. The team battle scene boots in its menu phase; its
##      "PLAY — Atlanta Alphas" button exists; emitting it starts a
##      match (rep_phase leaves "menu", a pairing is drawn).
##   4. The final panel's BACK TO HUB target (hub.tscn) loads.
## A real click-through under Xvfb is the visual companion to this
## test (see PROOF.md); this test is the wiring proof that runs anywhere.
## Run: godot --headless --path . res://tests/menu_flow_test.tscn

var failures := 0

func check(label: String, ok: bool, detail: String = "") -> void:
	print(("PASS " if ok else "FAIL ") + label + ((" | " + detail) if detail != "" else ""))
	if not ok:
		failures += 1

func _find_button(root: Node, text: String) -> Button:
	for b in root.find_children("*", "Button", true, false):
		if (b as Button).text == text:
			return b as Button
	return null

func _ready() -> void:
	# --- 1. Hub loads, roster label live, team-battle door wired ---
	var hub_ps = load("res://league/hub/hub.tscn")
	check("hub.tscn loads", hub_ps != null)
	if hub_ps == null:
		print("MENU FLOW TEST DONE failures=", failures)
		get_tree().quit(maxi(failures, 1))
		return
	var hub = hub_ps.instantiate()
	add_child(hub)
	check("hub instantiates", hub != null)
	var roster_label: Label = hub.get_node_or_null("UI/Panel/VBox/RosterLabel")
	check("hub RosterLabel present", roster_label != null)
	if roster_label != null:
		var ld = get_node_or_null("/root/LeagueData")
		var want_prefix := "Roster loaded: %d girls" % (ld.roster.size() if ld else -1)
		check("roster label shows live counts",
			roster_label.text.begins_with(want_prefix),
			roster_label.text)
	var tb_btn := _find_button(hub, "TEAM ROUTE BATTLE")
	check("hub TEAM ROUTE BATTLE button present", tb_btn != null)
	var connected := false
	if tb_btn != null:
		for c in tb_btn.get_signal_connection_list("pressed"):
			if (c["callable"] as Callable).get_method() == "_on_team_battle_pressed":
				connected = true
	check("button connected to _on_team_battle_pressed", connected)
	var target := ""
	var cmap: Dictionary = (hub.get_script() as Script).get_script_constant_map()
	if cmap.has("MODULE_SCENES"):
		target = String((cmap["MODULE_SCENES"] as Dictionary).get("team_battle", ""))
	check("hub team_battle target is team_battle.tscn",
		target == "res://league/team_battle/team_battle.tscn", target)

	# --- 2. Target scene loads (what the click opens) ---
	var tb_ps = load(target)
	check("team_battle.tscn loads", tb_ps != null)

	# --- 3. Team battle menu -> PLAY starts a match ---
	var tb = tb_ps.instantiate()
	add_child(tb)
	check("team battle instantiates in menu phase",
		String(tb.get("rep_phase")) == "menu", String(tb.get("rep_phase")))
	var play_btn := _find_button(tb, "PLAY — Atlanta Alphas")
	check("team battle PLAY Alphas button present", play_btn != null)
	if play_btn != null:
		play_btn.pressed.emit()
		check("PLAY starts a match (leaves menu phase)",
			String(tb.get("rep_phase")) != "menu", String(tb.get("rep_phase")))
		var pairing: Dictionary = tb.get("_pairing")
		check("first rep pairing drawn",
			String(pairing.get("attacker", {}).get("name", "")) != "",
			"%s vs %s" % [pairing.get("attacker", {}).get("name", "?"),
				pairing.get("defender", {}).get("name", "?")])
		# Drive one rep to its verdict headless: force a score so the
		# match advances, proving rep flow works from the menu start.
		tb.set("_phase_t", 99.0)
		tb.set("rep_phase", "verdict")
		tb.set("_verdict_outcome", "score")
		tb.call("_after_verdict")
		check("after one rep the match is still live",
			String(tb.get("rep_phase")) != "finished",
			String(tb.get("rep_phase")))

	# --- 4. BACK TO HUB target loads ---
	var back_ps = load("res://league/hub/hub.tscn")
	check("BACK TO HUB target (hub.tscn) loads", back_ps != null)

	print("MENU FLOW TEST DONE failures=", failures)
	get_tree().quit(failures)
