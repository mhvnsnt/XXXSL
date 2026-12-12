# HANDOFF — BJJ mode (2026-12-11, Jay: clinch perfect, more BJJ, playable mode)

## Added in this landing
- `builds/siren_league_game/league/modes/bjj/bjj_mode.gd` + `bjj_mode.json` — BJJ match controller: state machine over `league/grapple_graph.json` (14 positions/70 transitions/21 submissions), IBJJF points (takedown/sweep/knee-on-belly 2, pass 3, mount/back 4) with 3s stabilization, advantages, penalties, belt clock 300–600s, submission lock + 3s escape window, stamina, limb injury states, camera presets, GrappleMap clip lookup (49/70 pose-backed, 21 clip_owed).
- `builds/siren_league_game/tests/check_bjj_mode.gd` — headless check, 71/71 PASS (seeded walk standing→takedown→pass→side→mount→armbar tap, 9–0).
- `review/bjj-mode/` — 7 paired proofs (takedown, guard pass, side control, mount, back take, sweep, armbar) MP4+still, audit/manifest/README. Same paired-root GrappleMap method as clinch proof Jay approved.
- `docs/HANDOFF-BJJ-MODE.md` — this file.

## Do not duplicate
- GrappleMap data/mapping already pulled: combat-gaps-fix worker-b (601 positions, 1,485 transitions, 566 mapped). Clip lookup generated from it (`build_clip_lookup.py` in staging).
- Grapple graph is the existing one; BJJ mode builds on it, no second graph.

## Hook-only / owed (next parts for other lanes)
- Animation playback: lookup/flags only; retargeted clips for 70 transitions owed (21 need example/pose first; scramble/Americana/straight ankle lock no GrappleMap source).
- Physics: impulse/torque signals + register_hook payloads; active-ragdoll/spring consumer owed (movement/soft-body lanes).
- Scene wiring: mat, posed textured models, HUD, input/AI over legal_transitions(); Lucia clay-white skin fault in proofs (textured rerun owed).
- Tuning contest/stamina/escape numbers in play.

## Board
Combat code stays 35% until load-counted in game scene; paired clips: 8 paired proofs exist (clinch + 7), recount owed before row moves off 0%.
