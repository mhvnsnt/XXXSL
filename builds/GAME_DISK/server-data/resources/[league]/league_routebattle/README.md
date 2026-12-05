# league_routebattle — Route Battle 1v1 (the mode + scorekeeper)

The Route Battle state machine and the league's single source of truth
for score. Other resources (league_contact today, the ball/catch
resource tomorrow) decide WHAT happened on a rep and report it here;
this resource decides whether the report counts and keeps the match.

## The rules, as implemented (SLF Route Battle)

From `SLF_STUDY.md` + the full teardown `SLF_MECHANICS_FULL.md`
(DOCUMENTED items cite SLF's own store/patch notes):

- **8 reps**, attacker/defender **swap every 2 reps** (each girl gets
  4 reps on offense, 4 on defense).
- **First to 5 wins**, the moment she gets there.
- If the reps run out, the **leader wins**.
- **Tie after 8 reps → overtime: sudden-death JUMP BALLS** (DOCUMENTED
  — SLF App Store 0.1.5: "First to 5 wins. Tied? Sudden-death jump
  balls, draw after 5."). The first jump ball either girl wins — a
  catch for the receiver, a stop for the corner — takes the match. A
  jump ball nobody secures is reported `'dead'`; after
  **5 dead jump balls the match is a DRAW** (`Config.OvertimeReps`).
  A draw is a real result here, like it is in SLF: no winner, no
  celebration.
- A slotted player who **leaves mid-match forfeits** — the other girl
  wins on the spot.
- Every score and every match win fires the winner's **signature
  celebration** from `data/signatures.json`.

## The report contract

Reports arrive through the client export
`exports.league_routebattle:ReportOutcome(result)` and are re-checked
on the server — the reporter must be the right role:

| Report | Who may file it | Meaning |
|---|---|---|
| `'score'` | the attacker only | she scored the rep (in OT: she won the jump ball — and the match) |
| `'stop'` | the defender only | she stopped the rep (in OT: she won the jump ball — and the match) |
| `'dead'` | either player, **overtime only** | a jump ball nobody secured; replays the jump ball, or ends the match as a draw on the 5th |

Wrong-role and out-of-phase reports are silently rejected, so a buggy
or cheating caller cannot corrupt the score. Manual F7/F8 keys are the
fallback reporting route (`Config.ManualOutcomeKeys`, OFF by default
now that league_contact reports real contact outcomes — never run
both at once).

## Team mode (Match 1 squads) — `Config.TeamMode`

Off by default. Set `Config.TeamMode = true` in `config.lua` and the
two slots become the two **teams** from `data/match_001.json` —
Atlanta Alphas vs The HellHounds:

- **Joining:** a player's league_core pick must be one of the two
  Match 1 teams, with a girl who is actually on that team's football
  squad; the second player cannot take the same team. Bad picks are
  rejected with a notify, exactly like a bad report.
- **Rotation:** on every rep the server fields each team's next girl
  for her role — an independent pointer per team per role walking the
  football squad (starters, then bench, wrapping). The attacker draws
  from her team's attack pointer, the defender from hers, so rep 1 is
  the headline pairing (Rosa Delgado attacking into Karlach) and no
  girl repeats until her pointer comes back around. The current girls
  ride the normal state broadcast and the `repStart` event, and the
  celebration on a score/win is the fielded girl's signature.
- **What does NOT change:** scoring, role checks, the swap cadence,
  overtime jump balls + the draw, and forfeit are the 1v1 rules,
  untouched — the server stays the only scorekeeper. In particular a
  `'stop'` still scores nobody here. The Godot host's team mode
  (`builds/siren_league_game/league/team_battle/`) scores a stop as a
  point for the defending team, following SLF's documented
  every-rep-a-point rule (0.1.3); adopting that here is the same open
  decision the tuning pass flagged, and it is deliberately **not**
  folded into this extension.
- **Client note:** the server broadcasts the fielded girls, but the
  clients still wear the ped of the girl each player picked in
  league_core. Swapping each player's ped to the fielded girl at
  `repStart` is a client/league_core follow-up, not part of this
  server extension.

Headless test: `lua5.4 builds/fivem_league_v1/tests/test_routebattle_team.lua`
— team-taken and off-squad join rejections, the rotation order across
a full 8-rep match (headline pairing first), and the winner being the
girl fielded on the decisive rep.

## Next mode rule to add: the 7-yard catch rule

**DOCUMENTED — SLF 0.1.3:** *"a 7-yard catch rule ends short-route
cheese"* — a catch made too close to the line (inside 7 yards) does
not count; the route has to actually go downfield.

**Not implemented yet, on purpose.** Judging it needs the catch
*position* at the moment of the catch, which only exists once the
ball/catch resource is built (the chain's next mode work after
contact). When that resource lands, the rule goes in at rep
resolution: a `'score'` report carries the catch depth, and a catch
inside 7 yards is ruled no-catch instead of a point. Until then there
is no catch system to attach it to — it is noted here so it is not
forgotten, and it is **not** faked in the meantime.

Related, also waiting on the ball/catch resource (teardown §4):
positional catches (hands meet ball — no catch roll), the
face-the-ball control, one-handed catches, and SLF's soft pass
interference (only clear early contact is flagged, 0.1.3).

## Files

| File | Job |
|---|---|
| `config.lua` | Rules (reps, swap, target, jump-ball cap), manual-key fallback toggle, celebration anim map + fallbacks |
| `server/main.lua` | The state machine: join/start, role-checked reports, overtime jump balls + draw, forfeit, celebrations, `GetMatchState` / `GetSignature` exports |
| `client/main.lua` | HUD bridge (incl. the HIT FORCE readout fed by league_contact), celebration playback, `ReportOutcome` / `SpawnBall` exports, `/rbjoin` `/rbstart` `/rbreset` |
| `html/` | The scorebar HUD: score, rep / jump-ball counter, hit force flash |
| `data/signatures.json` | All 87 girls' signature moves (celebrations) |
| `data/match_001.json` | The Match 1 data (Atlanta Alphas vs HellHounds) |

Headless test: `lua5.4 builds/fivem_league_v1/tests/test_routebattle.lua`
— drives the real server file through regulation wins, role-check
rejections, a tied match into jump balls, the 5-dead-jump-ball draw,
decisive jump balls both ways, and a forfeit.
