class_name LeagueGrowth
extends RefCounted
## Growth as play (STATS_SYSTEM.md decisions 4 + 6, with the Wear &
## Tear interaction from decision 7).
##
## The rules, exactly as decided:
##  - Every girl has a Potential ceiling per stat, set by her body +
##    archetype. Growth fills toward the ceiling, NEVER past it.
##  - Skill stats grow with match play and drills. The trainable set is
##    LeagueStats.TRAINABLE: the eight sport lines + Stamina (earned
##    the 2K way, in the gym). Physical core stats do NOT grow - they
##    move only on a body change (a Locker build edit up to their
##    Potential, decisions 4 + 5).
##  - Drills are the between-match activity (the GRF scenario shape,
##    Part 6): each drill prices its fatigue through LeagueMedic and
##    pays XP into its target stats. A medic OUT call refuses the
##    drill; a LIMITED call halves the learning.
##  - Match XP is scaled by the medic's performance_scale at the time
##    she earns it - tired girls learn slower. That is the decided
##    Wear & Tear interaction, not a new rule.
##  - Cap breaker (the 2K pattern, kept rare): a standout match can
##    raise ONE ceiling by +3, once per season per girl.
##
## This class is the rules engine only. State lives in LeagueData
## (league/data/custom_growth.json, add-only - shipped lines are never
## rewritten) as one Dictionary per girl:
##   {ratings: {stat: grown value}, xp: {stat: banked xp},
##    ceiling_bonus: {stat: +3s}, cap_breaks: int}

const XP_PER_POINT := 100
const CAP_BREAK_STEP := 3
const CAP_BREAKS_PER_SEASON := 1
const STANDOUT_CROWD := 12 # her team's crowd pop from her own plays
const STANDOUT_SCORES := 3

## Match performance -> XP. perf keys (all optional counts):
##   reps, scores, breaks (tackles broken), stops (slams/drag-downs by
##   her), catches (jump balls / balls won), crowd (her crowd pop).
const MATCH_XP := {
	"score": {"Shot": 14, "Route": 8},
	"break": {"BreakTackle": 14},
	"stop": {"Defense": 10, "Block": 5},
	"catch": {"Handles": 8},
	"rep": {"Stamina": 3},
}

## The drill shelf. fatigue is priced through LeagueMedic's action
## classes (decision 7 prices); targets pay XP per session.
const DRILLS: Array = [
	{"id": "shooting_ladder", "name": "Shooting Ladder",
		"targets": {"Shot": 30, "Handles": 10}, "fatigue": "sprint", "times": 1,
		"about": "Spot-up and off-the-dribble reps up the ladder."},
	{"id": "handles_lab", "name": "Handles Lab",
		"targets": {"Handles": 30, "Shot": 6}, "fatigue": "sprint", "times": 1,
		"about": "Two-ball work, crossovers, ankle-breaker footwork."},
	{"id": "arm_day", "name": "Arm Day",
		"targets": {"Throw": 30}, "fatigue": "throw", "times": 2,
		"about": "Long toss and deep-out routes - the Cannon workout."},
	{"id": "route_tree", "name": "Route Tree",
		"targets": {"Route": 30, "Stamina": 8}, "fatigue": "sprint", "times": 2,
		"about": "The full route tree at game speed, both sides."},
	{"id": "boards_camp", "name": "Boards Camp",
		"targets": {"Rebound": 28}, "fatigue": "grapple", "times": 1,
		"about": "Box-out wars and second-jump timing."},
	{"id": "weight_room", "name": "Weight Room (technique)",
		"targets": {"Block": 18, "BreakTackle": 18}, "fatigue": "grapple", "times": 2,
		"about": "Sled technique and tackle-breaking balance work - "
			+ "craft, not body: the physical core still only moves "
			+ "with the body (decision 4)."},
	{"id": "film_footwork", "name": "Film + Footwork",
		"targets": {"Defense": 26}, "fatigue": "play", "times": 2,
		"about": "Tape study, then closeout and slide drills."},
	{"id": "conditioning", "name": "Conditioning",
		"targets": {"Stamina": 30}, "fatigue": "sprint", "times": 2,
		"about": "The 2K gym rule: Stamina is EARNED, never given."},
]

static func drill_by_id(drill_id: String) -> Dictionary:
	for d in DRILLS:
		if String(d.get("id", "")) == drill_id:
			return d
	return {}

static func blank_state() -> Dictionary:
	return {"ratings": {}, "xp": {}, "ceiling_bonus": {}, "cap_breaks": 0}

## Her live ceiling for a stat: shipped Potential + cap-breaker steps.
static func ceiling(line: Dictionary, state: Dictionary, stat: String) -> int:
	var pot: Dictionary = line.get("potential", {})
	var base := int(pot.get(stat, LeagueStats.stat_of(line, stat)))
	return base + int((state.get("ceiling_bonus", {}) as Dictionary).get(stat, 0))

## Her current grown value for a stat (shipped value if never grown).
static func current(line: Dictionary, state: Dictionary, stat: String) -> int:
	var ratings: Dictionary = state.get("ratings", {})
	if ratings.has(stat):
		return int(ratings[stat])
	return LeagueStats.stat_of(line, stat)

## Bank XP into one trainable stat and convert it to rating points,
## bounded by the ceiling. Returns the number of points gained.
## Physical core stats refuse XP by rule (decision 4).
static func apply_xp(state: Dictionary, line: Dictionary, stat: String, amount: int) -> int:
	if not LeagueStats.TRAINABLE.has(stat) or amount <= 0:
		return 0
	var xp: Dictionary = state.get("xp", {})
	var ratings: Dictionary = state.get("ratings", {})
	var banked := int(xp.get(stat, 0)) + amount
	var value := current(line, state, stat)
	var cap := ceiling(line, state, stat)
	var gained := 0
	while banked >= XP_PER_POINT and value < cap:
		banked -= XP_PER_POINT
		value += 1
		gained += 1
	if value >= cap:
		banked = mini(banked, XP_PER_POINT - 1) # no hoarding past the cap
	xp[stat] = banked
	if gained > 0:
		ratings[stat] = value
	state["xp"] = xp
	state["ratings"] = ratings
	return gained

## Award match XP from a performance line. medic_scale is the girl's
## LeagueMedic performance_scale at earning time (1.0 when fresh or
## unregistered). Returns {stat: points gained} for the stats that grew.
static func award_match_xp(state: Dictionary, line: Dictionary, perf: Dictionary,
		medic_scale: float = 1.0) -> Dictionary:
	var grants := {}
	_add_event_xp(grants, "score", int(perf.get("scores", 0)))
	_add_event_xp(grants, "break", int(perf.get("breaks", 0)))
	_add_event_xp(grants, "stop", int(perf.get("stops", 0)))
	_add_event_xp(grants, "catch", int(perf.get("catches", 0)))
	_add_event_xp(grants, "rep", int(perf.get("reps", 0)))
	var grew := {}
	for stat in grants.keys():
		var amount := int(round(float(grants[stat]) * clampf(medic_scale, 0.0, 1.0)))
		var gained := apply_xp(state, line, stat, amount)
		if gained > 0:
			grew[stat] = gained
	return grew

static func _add_event_xp(grants: Dictionary, event: String, times: int) -> void:
	if times <= 0:
		return
	var table: Dictionary = MATCH_XP.get(event, {})
	for stat in table.keys():
		grants[stat] = int(grants.get(stat, 0)) + int(table[stat]) * times

## Run one drill session. medic may be null (no fatigue interaction);
## when the girl is registered with the medic, clearance gates the
## session: OUT refuses, LIMITED halves XP, and the session's fatigue
## price is exerted either way (she did the work or tried to).
## Returns {ok, reason, grew: {stat: points}, xp: {stat: xp granted}}.
static func run_drill(state: Dictionary, line: Dictionary, drill: Dictionary,
		medic: LeagueMedic = null, girl_id: String = "") -> Dictionary:
	if drill.is_empty():
		return {"ok": false, "reason": "no such drill", "grew": {}, "xp": {}}
	var scale := 1.0
	if medic != null and girl_id != "" and medic.has_girl(girl_id):
		var clear: Dictionary = medic.clearance(girl_id)
		if String(clear.get("status", "")) == "OUT":
			return {"ok": false, "reason": "medic OUT - " + String(clear.get("reason", "")),
				"grew": {}, "xp": {}}
		if String(clear.get("status", "")) == "LIMITED":
			scale = 0.5
		medic.exert(girl_id, String(drill.get("fatigue", "play")),
			int(drill.get("times", 1)))
	var grew := {}
	var granted := {}
	var targets: Dictionary = drill.get("targets", {})
	for stat in targets.keys():
		var amount := int(round(float(targets[stat]) * scale))
		granted[stat] = amount
		var gained := apply_xp(state, line, stat, amount)
		if gained > 0:
			grew[stat] = gained
	return {"ok": true, "reason": "LIMITED - half learning (medic)" if scale < 1.0 else "full session",
		"grew": grew, "xp": granted}

## The cap breaker: a standout match raises ONE ceiling by +3 - her
## most-trained trainable stat - once per season (decision 4).
## Returns the stat raised, or "" when she did not earn one.
static func maybe_cap_break(state: Dictionary, line: Dictionary, perf: Dictionary) -> String:
	if int(state.get("cap_breaks", 0)) >= CAP_BREAKS_PER_SEASON:
		return ""
	if int(perf.get("crowd", 0)) < STANDOUT_CROWD and int(perf.get("scores", 0)) < STANDOUT_SCORES:
		return ""
	var xp: Dictionary = state.get("xp", {})
	var best := ""
	var best_xp := -1
	for stat in LeagueStats.TRAINABLE:
		# A breaker only makes sense where she is already AT the ceiling.
		if current(line, state, stat) >= ceiling(line, state, stat):
			var banked := int(xp.get(stat, 0))
			if banked > best_xp:
				best_xp = banked
				best = stat
	if best == "":
		return ""
	var bonus: Dictionary = state.get("ceiling_bonus", {})
	bonus[best] = int(bonus.get(best, 0)) + CAP_BREAK_STEP
	state["ceiling_bonus"] = bonus
	state["cap_breaks"] = int(state.get("cap_breaks", 0)) + 1
	return best
