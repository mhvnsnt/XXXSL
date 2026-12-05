class_name LeagueContest
extends RefCounted
## GDScript port of league_contact/shared/contest.lua (the FiveM pack's
## shared contest math) — same tuning, same rule, so the Godot host and
## the FiveM host judge contact identically:
##
##   "To lift a girl you must be stronger than her Mass is heavy: if her
##    Grapple beats the runner's Mass, the Lift Slam / Suplex works; if
##    not, it turns into a drag-down tackle instead."
##
## And a tackle only happens at all if the defender's Tackle beats the
## runner's Break-tackle. Timing (SLF trick-stick: press the hit at the
## right moment) and closing speed move both margins.
##
## Inputs are MEASUREMENTS taken at the defender's press (distance,
## closing speed, approach angle) plus the two girls' roster stats.
## Pure math: no nodes, no natives — the headless test drives this same
## code the scene plays.
##
## The tuning numbers are OUR design values. The SLF teardown
## (SLF_MECHANICS_FULL.md) checked: SLF has never published its tackle
## thresholds, dive range, or grapple windows — they are on its UNKNOWN
## list — so there are no SLF numbers to copy for these.

const TUNING := {
	"perfect_range": 1.5, # metres at the press: the pocket — full bonus
	"good_range": 2.2, # metres: a solid, on-time hit
	"max_range": 3.0, # metres: a reach — counts, but no timing bonus
	"perfect_bonus": 12,
	"good_bonus": 6,
	"reach_bonus": 0,
	"whiff_angle": 120.0, # degrees off-line: she is already past you
	"speed_bonus_min": -6,
	"speed_bonus_max": 10,
	"max_attempts": 3, # tackle presses per rep (league_contact budget)
}

## Timing quality from the distance at the moment of the press.
## Returns [quality_name, stat_bonus].
static func timing_from_distance(dist: float) -> Array:
	if dist <= TUNING["perfect_range"]:
		return ["perfect", TUNING["perfect_bonus"]]
	if dist <= TUNING["good_range"]:
		return ["good", TUNING["good_bonus"]]
	return ["early", TUNING["reach_bonus"]]

## Speed bonus from closing speed (m/s, positive = closing on her).
static func speed_bonus(closing: float) -> int:
	var raw := (closing - 3.0) * 1.5
	return clampi(int(floor(raw + 0.5)), TUNING["speed_bonus_min"], TUNING["speed_bonus_max"])

## Resolve one slam attempt.
## def_stats: {Tackle, Grapple} (the defender) — from LeagueData stats.json
## atk_stats: {Mass, BreakTackle} (the runner)
## phys: {dist, closing, angle} measured at the press.
## Returns [outcome, detail]:
##   outcome: "slam" | "dragdown" | "broken" | "whiff"
##   detail: {timing, timing_bonus, speed_bonus, tackle_margin,
##            slam_margin, crowd_value, hit_force}
## crowd_value is the highlight worth of the rep's winner (slam 3,
## broken tackle 2 for the runner, drag-down 1). hit_force is the SLF
## hit-force readout: the winning margin of the contact (for a broken
## tackle it is the runner's margin — shown as BREAK FORCE). A whiff
## made no contact, so it has no hit_force.
static func resolve(def_stats: Dictionary, atk_stats: Dictionary, phys: Dictionary) -> Array:
	var detail := {}

	# She is already past you: no contest at all, the attempt whiffs.
	var angle := float(phys.get("angle", 0.0))
	if angle > TUNING["whiff_angle"]:
		detail["timing"] = "whiff"
		detail["crowd_value"] = 0
		return ["whiff", detail]

	var t := timing_from_distance(float(phys.get("dist", 99.0)))
	var timing: String = t[0]
	var timing_bonus: int = t[1]
	var sbonus := speed_bonus(float(phys.get("closing", 0.0)))
	detail["timing"] = timing
	detail["timing_bonus"] = timing_bonus
	detail["speed_bonus"] = sbonus

	# Can she be brought down at all? Tackle vs Break-tackle.
	var tackle_margin := int(def_stats.get("Tackle", 0)) + timing_bonus + sbonus \
		- int(atk_stats.get("BreakTackle", 0))
	detail["tackle_margin"] = tackle_margin
	if tackle_margin < 0:
		detail["crowd_value"] = 2 # the runner's highlight
		detail["hit_force"] = -tackle_margin
		return ["broken", detail]

	# She is going down. Can she be LIFTED? The STATS_SYSTEM rule:
	# Grapple must BEAT the runner's Mass, or the slam is a drag-down.
	var slam_margin := int(def_stats.get("Grapple", 0)) + timing_bonus + sbonus \
		- int(atk_stats.get("Mass", 0))
	detail["slam_margin"] = slam_margin
	if slam_margin > 0:
		detail["crowd_value"] = 3 # the big pop
		detail["hit_force"] = slam_margin
		return ["slam", detail]

	detail["crowd_value"] = 1 # routine stop
	detail["hit_force"] = tackle_margin
	return ["dragdown", detail]
