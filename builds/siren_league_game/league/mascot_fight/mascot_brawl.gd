class_name MascotBrawl
extends RefCounted
## Mascot brawl — pure fight logic for the mascot-fight mini-game
## (MASCOT_FIGHT_SYSTEM.md, project root). No nodes: the wrapper scene
## (mascot_fight.gd) owns the bodies and the roaming; this class owns
## the fight itself — HP, attack cadence, damage, KO, and the decision.
##
## The combat model mirrors the fighter module's CharacterData fields
## (max_health / damage profile / attack interval from
## modules/fighter3d/data/mascot_roster.json): a 1,000 HP pool, hits in
## the module's damage ranges, first to empty the other's pool wins.
## Per the adopted Mascot Mashup principle the two mascots are
## near-equals; flavor differs, power barely does.
##
## COSTUME LAYER (boss's ruling, 2026-12-04): each mascot is a costume
## with a performer underneath, tracked by MascotCostumeDamage — staged
## piece damage (loose -> hanging -> off) on every hit. TWO win paths:
## the straight KO above, or the reveal finish (head + body pieces off
## reveals the performer; finish pressure then ends it). Stripping is an
## option, never a requirement — the KO path is never gated on costume
## state, and the fight runs to a finish either way. win_by reports
## "ko" | "reveal" | "decision".
##
## Movement is the scene's business; the scene reports the distance
## between the mascots each tick and this class says who swings, who
## gets hit, and when it's over.

const TIME_CAP := 45.0 # seconds; at the cap, more health remaining wins
const ATTACK_RANGE := 1.6 # metres — inside this, a ready mascot swings

var fighters: Array = [] # [{id, name, hp, max_hp, dmg_min, dmg_max, interval, cooldown}]
var costumes: Array = [] # [MascotCostumeDamage] — parallel to fighters
var elapsed := 0.0
var over := false
var winner := -1 # fighter index, -1 while undecided
var win_by := "" # "ko" | "reveal" | "decision"
var log_lines: Array = []
var _rng := RandomNumberGenerator.new()

## specs: the "mascots" array from mascot_roster.json (each with a
## "brawl" block). Order is preserved: index 0 vs index 1.
func _init(specs: Array, rng_seed: int = 0) -> void:
	_rng.seed = rng_seed if rng_seed != 0 else 20261204
	for spec in specs:
		var b: Dictionary = spec.get("brawl", {})
		var max_hp := int(spec.get("max_health", 1000))
		fighters.append({
			"id": String(spec.get("id", "?")),
			"name": String(spec.get("display_name", "?")),
			"hp": max_hp,
			"max_hp": max_hp,
			"dmg_min": int(b.get("damage_min", 45)),
			"dmg_max": int(b.get("damage_max", 85)),
			"interval": float(b.get("attack_interval", 0.8)),
			"cooldown": randf_start(),
		})
		costumes.append(MascotCostumeDamage.new(spec.get("costume", {}), rng_seed + costumes.size() + 1))

func randf_start() -> float:
	# Stagger the first swings so the brawl doesn't open in sync.
	return _rng.randf_range(0.25, 0.6)

## Advance the fight. distance = current metres between the mascots.
## Returns an array of event dicts for the scene to play:
##   {"type": "hit", "attacker": i, "target": j, "damage": d, "hp": h}
##   {"type": "piece_loose"|"piece_hanging"|"piece_off", ...} (costume)
##   {"type": "revealed", "target": j, "performer": {...}}     (costume)
##   {"type": "ko", "winner": i, "loser": j}
##   {"type": "reveal_finish", "winner": i, "loser": j}
##   {"type": "decision", "winner": i}
func tick(delta: float, distance: float) -> Array:
	var events: Array = []
	if over:
		return events
	elapsed += delta
	for i in fighters.size():
		fighters[i]["cooldown"] = float(fighters[i]["cooldown"]) - delta
	if distance <= ATTACK_RANGE:
		for i in fighters.size():
			var f: Dictionary = fighters[i]
			if float(f["cooldown"]) <= 0.0 and not over:
				f["cooldown"] = float(f["interval"]) * _rng.randf_range(0.85, 1.15)
				var j := 1 - i
				var rolled := _roll_damage(f)
				var dmg: int = rolled[0]
				var heavy: bool = rolled[1]
				fighters[j]["hp"] = maxi(0, int(fighters[j]["hp"]) - dmg)
				events.append({"type": "hit", "attacker": i, "target": j,
					"damage": dmg, "hp": int(fighters[j]["hp"])})
				log_lines.append("%s hits %s for %d (%d HP left)" % [
					f["name"], fighters[j]["name"], dmg, int(fighters[j]["hp"])])
				# Costume layer: the same hit works on the outfit.
				for cev in (costumes[j] as MascotCostumeDamage).apply_hit(dmg, heavy):
					cev["target"] = j
					events.append(cev)
					match String(cev.get("type", "")):
						"piece_loose":
							log_lines.append("%s's %s is knocked loose!" % [fighters[j]["name"], cev["name"]])
						"piece_hanging":
							log_lines.append("%s's %s hangs by a thread!" % [fighters[j]["name"], cev["name"]])
						"piece_off":
							log_lines.append("%s's %s comes OFF!" % [fighters[j]["name"], cev["name"]])
						"revealed":
							log_lines.append("The costume is stripped — %s's performer is revealed!" % fighters[j]["name"])
						"reveal_finish":
							over = true
							winner = i
							win_by = "reveal"
							events.append({"type": "reveal_finish", "winner": i, "loser": j})
							log_lines.append("%s finishes the revealed performer — %s is done!" % [f["name"], fighters[j]["name"]])
				if not over and int(fighters[j]["hp"]) <= 0:
					over = true
					winner = i
					win_by = "ko"
					events.append({"type": "ko", "winner": i, "loser": j})
					log_lines.append("%s KNOCKS OUT %s!" % [f["name"], fighters[j]["name"]])
	if not over and elapsed >= TIME_CAP:
		over = true
		win_by = "decision"
		winner = 0 if int(fighters[0]["hp"]) >= int(fighters[1]["hp"]) else 1
		events.append({"type": "decision", "winner": winner})
		log_lines.append("Time! %s takes it on health, %d to %d" % [
			fighters[winner]["name"], int(fighters[0]["hp"]), int(fighters[1]["hp"])])
	return events

func _roll_damage(f: Dictionary) -> Array:
	var dmg := _rng.randi_range(int(f["dmg_min"]), int(f["dmg_max"]))
	# Signature swings: one hit in eight comes out heavy.
	var heavy := _rng.randf() < 0.125
	if heavy:
		dmg = int(round(dmg * 1.5))
	return [dmg, heavy]

func hp_fraction(idx: int) -> float:
	var f: Dictionary = fighters[idx]
	return float(f["hp"]) / float(maxi(1, int(f["max_hp"])))

## The fight as one dict (for logs / test assertions).
func result() -> Dictionary:
	return {
		"over": over,
		"winner": winner,
		"winner_id": String(fighters[winner]["id"]) if winner >= 0 else "",
		"win_by": win_by,
		"elapsed": elapsed,
		"hp": [int(fighters[0]["hp"]), int(fighters[1]["hp"])] if fighters.size() == 2 else [],
		"costumes": [(costumes[0] as MascotCostumeDamage).state(),
			(costumes[1] as MascotCostumeDamage).state()] if costumes.size() == 2 else [],
		"log": log_lines.duplicate(),
	}
