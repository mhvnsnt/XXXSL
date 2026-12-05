class_name LeagueAnnouncer
extends Node
## The announcer: event-driven commentary for every sport.
##
## Modes fire events (match start, big play, KO, substitution, medic call,
## rank-up, result); this system picks a line from announcer_lines.json,
## puts it out as a caption (signal — the calling scene shows it with its
## OWN presentation, ready-made rule: no screens are built here), and
## speaks it with Piper TTS when the Piper binary + voice are on disk.
##
## Voice: Piper (github.com/rhasspy/piper, MIT) + a Piper voice model
## (en_US-amy-medium via rhasspy/piper-voices). NOTE from the 2026-12-04
## wiring run: the C++ release binary's bundled espeak data crashes in
## this environment ("Phonemes must be one codepoint"); the Python
## piper-tts package (same Piper, matched data) works and is what the
## tools folder carries — a `piper` command with the same CLI flags.
## The fighter/wrestling pulls (3d-fighter, haymaker) set the match
## presentation flow this follows: intro -> action calls -> finish ->
## result. Lines never overlap: a queue drains one at a time.

signal caption(text: String)
signal spoken(text: String)

const LINES_PATH: String = "res://league/systems/announcer_lines.json"
const DEFAULT_PIPER_DIR: String = "/home/hatch/workspace/tools/piper"

var piper_dir: String = DEFAULT_PIPER_DIR
var voice_name: String = "en_US-amy-medium"
var tts_enabled: bool = false

var _lines: Dictionary = {}
var _queue: Array = []
var _speaking: bool = false
var _player: AudioStreamPlayer
var _log: Array = []


func _ready() -> void:
	_load_lines()
	_player = AudioStreamPlayer.new()
	add_child(_player)
	_player.finished.connect(_on_line_finished)
	tts_enabled = _piper_ready()


func _load_lines() -> void:
	if FileAccess.file_exists(LINES_PATH):
		var parsed: Variant = JSON.parse_string(FileAccess.get_file_as_string(LINES_PATH))
		if parsed is Dictionary:
			_lines = parsed


func _piper_ready() -> bool:
	return FileAccess.file_exists(piper_dir + "/piper") \
		and FileAccess.file_exists(piper_dir + "/" + voice_name + ".onnx")


func commentary_log() -> Array:
	return _log.duplicate()


## The one door every mode uses. event examples: "intro", "big_play",
## "ko", "goal", "finish", "score", "result", "rank_up", "substitution",
## "medic_out", "mascot_in", "record", "win", "throw", "rep_win".
func say(sport: String, event: String, context: Dictionary = {}) -> String:
	var template: String = _pick_line(sport, event)
	if template == "":
		return ""
	var text: String = template
	for key in context.keys():
		text = text.replace("{" + key + "}", str(context[key]))
	_log.append(text)
	caption.emit(text)
	_queue.append(text)
	_drain()
	return text


# -- named event helpers (the vocabulary modes actually call) ---------------

func match_intro(sport: String, home: String, away: String, venue: String) -> String:
	return say(sport, "intro", {"home": home, "away": away, "venue": venue})

func big_play(sport: String, girl: String) -> String:
	return say(sport, "big_play", {"girl": girl})

func knockout(sport: String, girl: String) -> String:
	return say(sport, "ko", {"girl": girl})

func result(sport: String, winner: String, loser: String) -> String:
	return say(sport, "result", {"winner": winner, "loser": loser})

func rank_up(girl: String, rank: String) -> String:
	return say("", "rank_up", {"girl": girl, "rank": rank})

func substitution(in_girl: String, out_girl: String) -> String:
	return say("", "substitution", {"in": in_girl, "out": out_girl})

func medic_out(girl: String) -> String:
	return say("", "medic_out", {"girl": girl})


# -- internals ---------------------------------------------------------------

func _pick_line(sport: String, event: String) -> String:
	var bank: Array = []
	var sports: Dictionary = _lines.get("sports", {})
	if sports.has(sport):
		bank = (sports[sport] as Dictionary).get(event, [])
	if bank.is_empty():
		bank = (_lines.get("generic", {}) as Dictionary).get(event, [])
	if bank.is_empty():
		return ""
	return str(bank[randi() % bank.size()])


func _drain() -> void:
	if _speaking or _queue.is_empty():
		return
	var text: String = _queue.pop_front()
	if not tts_enabled:
		spoken.emit(text)  # caption-only mode still reports the line as called
		_drain()
		return
	_speaking = true
	var stamp: String = str(Time.get_ticks_msec())
	var wav: String = "user://announcer_%s.wav" % stamp
	var txt: String = "user://announcer_%s.txt" % stamp
	var f: FileAccess = FileAccess.open(txt, FileAccess.WRITE)
	if f == null:
		_speaking = false
		spoken.emit(text)
		_drain()
		return
	f.store_string(text)
	f.close()
	# Piper reads lines from stdin; OS.execute cannot feed stdin, so the
	# line goes through a temp file with shell redirection. Every path in
	# the command is ours (no event text is ever interpolated into it).
	var cmd: String = "'%s' --model '%s' --output_file '%s' < '%s'" % [
		piper_dir + "/piper",
		piper_dir + "/" + voice_name + ".onnx",
		ProjectSettings.globalize_path(wav),
		ProjectSettings.globalize_path(txt)]
	var out: Array = []
	var code: int = OS.execute("sh", ["-c", cmd], out, false, false)
	if code != 0 or not FileAccess.file_exists(wav):
		_speaking = false
		spoken.emit(text)
		_drain()
		return
	var stream: AudioStreamWAV = AudioStreamWAV.new()
	var bytes: PackedByteArray = FileAccess.get_file_as_bytes(wav)
	# Minimal WAV read: Piper writes 16-bit mono PCM; skip the 44-byte header.
	stream.format = AudioStreamWAV.FORMAT_16_BITS
	stream.mix_rate = 22050
	stream.stereo = false
	if bytes.size() > 44:
		stream.data = bytes.slice(44)
	_player.stream = stream
	_player.play()
	spoken.emit(text)


func _on_line_finished() -> void:
	_speaking = false
	_drain()
