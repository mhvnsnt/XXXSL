# HIGH-ROW CLOSEOUT REPORT — Stats, Route Battle, Mascot, Downloads check

Date: 2026-12-09 (America/Chicago). Lane: close the highest board rows
to 100% first (user's order). Work happened in the Godot project
(`builds/siren_league_game/`); every claim below names its test run.
Test logs are kept in the goal's working files
(`hidden_files/highrow/`), never in temp storage.

## What was actually missing (found by reading the code, not the board)

1. **Stats growth never fired in a real match.** The growth rules and
   the function that hands out XP after a match existed, but nothing
   ever called that function. The match only kept score per TEAM, so
   there was no per-girl record to hand out XP from. A girl could play
   a hundred matches and never grow.
2. **Mascot costume damage was invisible.** The mascot fight's rules
   engine tracks the costumes coming apart piece by piece (loose,
   hanging, off, performer revealed, reveal finish) and reports every
   stage — but the on-field scene ignored every one of those reports.
   Costumes never showed damage, pieces never came off, the reveal
   finish was announced as a plain "DECISION".
3. **Route Battle** had the same hole as (1): its matches ended
   without settling growth. Everything else on that row was already
   proven.
4. **Downloads records were stale** in the acquisition inventory:
   Mukta still said "not fetched" after her file arrived; Meena's
   queue row said the same after she was already in the repo; Arzu,
   Nanami and the two Gymbo morphs (all in the repo since Dec 8) had
   no rows at all; the DAZ base pack had no row.

## What was done

- **TeamMatch now keeps a per-girl performance record** (reps played,
  scores, tackles broken, stops, jump-ball catches, crowd pop from her
  own plays) next to the team score it already kept. Team scores and
  rules did not change.
- **At the final whistle, a match settles growth**: each girl's record
  goes to the league data, which hands out XP, grows ratings toward
  (never past) her Potential ceilings, checks her once-a-season
  cap-breaker, and saves it all to `league/data/custom_growth.json`.
  The grown numbers are live immediately: the next match is judged off
  the grown lines, and team ratings are worked out from those same
  grown lines. Practice matches settle nothing — practice keeps no
  record, by the design's own rule. The final panel names any growth.
- **The mascot scene now plays the costume events**: a loose piece
  wobbles, a hanging piece droops, a piece that comes off drops on the
  field and stays there until the fight ends, the reveal gets its
  announcement, and a reveal finish gets its own headline instead of
  "DECISION". Bodies are rebuilt whole for every fight. (The performer
  under the costume still waits on the boss's picks and her model —
  that part did not change.)
- **Acquisition inventory corrected** (see the Downloads verdict).

## Proof (all run headless on Godot 4.7.2, Dec 9)

| Test | Result |
|---|---|
| stats_live_loop_test (NEW) | **23 PASS / 0 FAIL** — practice duel settles nothing (growth file byte-identical); live duel matches: per-girl record covers both girls and accounts for the points; XP banked and the saved file matches memory exactly; after 7 matches Karlach grew (Shot to 73, BreakTackle to 86) inside her ceilings; her grown values show on her effective line; team ratings match a hand recomputation from the grown lines exactly |
| mascot_fight_test | **25 PASS / 0 FAIL** (was 20/0; the 5 new checks cover the costume events reaching the field: piece map present, piece_off drops the piece, piece_hanging droops it, costume states in the fight result) |
| team_battle_test | 33 PASS / 0 FAIL (no regression from the new per-girl record) |
| stats_build_test | 276 PASS / 0 FAIL |
| formats_ladder_test | 21 PASS / 0 FAIL |
| menu_flow_test | 14 PASS / 0 FAIL |
| series_gate_test | 13 PASS / 0 FAIL |
| locker_components_test | 17 PASS / 0 FAIL |
| sports_systems_test | 41 PASS / 1 FAIL — the one failure is the known open question below, unchanged on purpose |

One working note: the game project's import cache (`.godot/`) had been
wiped by the disk cleanup, so no test could even start until the
project was re-imported. That cost this lane most of its wall time;
the re-import is done and the cache is back.

## Per-row verdicts

- **Stats: CLOSED to 100%.** Everything the row covers is now proven,
  including the live match loop (play → XP → growth → saved → ratings
  move). The one nearby open item is NOT a stats gap and was NOT
  touched: after rest, legs at 32% — the test expects the medic to rule
  a girl OUT, the shipped rule says LIMITED (OUT only at 25%). That is
  the boss's call; one line changes either way once he makes it.
- **Route Battle: CLOSED to 100%** as a feature. What is left for the
  mode is not feature work: more girl bodies in the match (the Models
  row) and visual polish (the Presentation row).
- **Mascot fight: feature code CLOSED; the row stays at 85%** because
  what remains was never code: the two fighting mascots are still
  hand-built stand-ins until the real mascot models land (Models work),
  and the performer under each costume is the boss's pick (two picks
  are already confirmed in the registry; the two fighting teams' are
  still open).
- **Downloads: board evidence corrected and the row moved 63% → 70%**
  on a recount from the repo itself: 150 entries under
  `binaries-pieces/binaries-pieces/`, about 110 of them girls' file
  sets (at the last board writing it was 53 entries / ~37 sets), 134
  inventory sheets. Eirie is in the repo (her board text still said
  her download was "in purchase review" — wrong, corrected). Today's
  four RenderHub gets are all in the repo: Bimbo Lips (commit
  735f9de), and Mukta, Anemi, Zhi landed by the RenderHub lane with
  hashes matching the downloaded zips exactly (f9665ca7…, 91376776…,
  f4640ea4…). The DAZ base pack is 7 of 9 files in the repo; the two
  big core files (female ~476 MB, male ~501 MB) are still being pulled
  by the main chat's DAZ work — the female core is the one file every
  Genesis 8 girl's first render waits on. Inventory fixes landed with
  this report: Mukta and Meena rows corrected, rows added for Arzu,
  Nanami, Meena, both Gymbo morphs, Anemi, Zhi, Bimbo Lips, and the
  DAZ base pack. The inventory's old per-section count table is still
  stale in sections this lane did not touch — flagged in AGENT_COMMS
  for the offload lane's final reconciliation rather than rewritten
  from partial knowledge.

## Side observation (not this lane's row)

`ual2-standard-glb` is now in the repo (landed by another lane while
this one ran), so the fighting module's missing animation file may no
longer be missing — the combat lane's re-run of the load/moveset tests
will say what clears. Also: the local `custom_growth.json` on this
machine carries banked XP from earlier test runs (it is working state,
not in the repo); this lane's test restored it byte-for-byte when done.
