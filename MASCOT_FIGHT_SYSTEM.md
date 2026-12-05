# MASCOT FIGHT SYSTEM — study + what we adopt

Boss's feature (2026-12-04): during a match, either side can TRIGGER
its team's mascot to run onto the field and fight the other team's
mascot — midfield or roaming the field — until one mascot wins. Then
the match resumes where it left off. Mascots also get era versions
(mascot-set job), and the pumpkin-head figure is the Mythics' main
mascot.

Study rule (same as every study in this project): public sources and
design only — how the systems work, never their files or code.

## What the real games do

### NHL 25 Arcade+ — "Angry Mascot" (the closest match to the boss's idea)
EA's NHL Arcade mode earns power-ups during play (landing body checks,
raining shots), and one of them is **Angry Mascot**: you summon your
own club's mascot onto the ice mid-game and it runs wild smashing the
opposing team, "opening up the ice for great counterattacks or helping
out on defense" (EA NHL 25 Seasons Deep Dive, Season 2). The mascot is
a temporary, triggered game-changer — not a player, not a mode — and
its value is the swing it creates, not points of its own.
Sources: ea.com NHL 25 Seasons Deep Dive (Season 2); Yardbarker and
Bleeding Cool coverage of NHL Arcade+.

### Mutant Football League — Dirty Tricks + Post-Play Mayhem
MFL gives each team one-shot **Dirty Tricks** to fire mid-game (Bribe
the Ref, bombs, Ginormous) — a limited-use trigger you spend when it
matters most — and **Post-Play Mayhem**: after the whistle, players
keep brawling until somebody stops it. A team can also win outright by
**eliminating** the other side, so the fight itself is a legitimate
win condition inside the game's logic. The lesson: a triggered
interruption reads as *part of the match*, and scarcity (one shot)
keeps it special.
Sources: Xbox store listing; Shacknews Dynasty Edition coverage.

### College Football 26/27 — Mascot Mash-Up (classic NCAA + CFB 27)
The old NCAA Football mascot games return as CFB 27's **Mascot
Mashup**: a standalone mode where every player on the field is a
mascot and **every mascot is rated 99 OVR** — no ratings gap, the
contest is pure execution and chaos. Mascots are also a *collection*:
you unlock a school's mascot by winning with that school (120
playable). The lessons: (1) mascots fight/play as **equals** — flavor
differs, power doesn't; (2) mascots are identity pieces you collect
and show off, which is exactly our era-mascot structure.
Sources: EA CFB 27 Mascot Mashup Deep Dive; EA help "Unlock mascots";
Operation Sports coverage.

### NHL Threes (NHL 19–22)
Mascots are playable in the no-rules 3-on-3 arcade mode — body-check
freely, no penalties. Reinforces the same point: when mascots are on,
the rules loosen and the hitting is the show.
Source: RealSport101 NHL 22 guide; PhillyVoice NHL 20 beta coverage.

## What we adopt (Siren League Mascot Fight)

1. **Trigger (NHL Angry Mascot + MFL Dirty Trick):** each team holds
   **ONE mascot trigger per match**. Either side can fire it during a
   live rep — winning or losing, no score condition. One shot per team
   keeps it an event (MFL scarcity) instead of a spam button.
2. **The interruption is the match pausing, not ending:** the rep
   freezes exactly where it stands; both mascots run in from their
   sidelines; the fight happens on the field; when it's decided, the
   mascots leave and **the same rep resumes from the frozen state**.
3. **Fight (CFB equal-ratings principle, fighter-module combat
   model):** mascots brawl as near-equals — same 1,000 HP pool class
   as the fighter module's CharacterData fighters, flavor-different
   damage profiles — roaming the whole field, not planted in a ring
   (the boss: "fight in the middle of the field or go around the
   field"). It runs until a **KO** (a 45-second cap decides it on
   remaining health if nobody falls). Mascots are registered in the
   fighter module's back end (`modules/fighter3d/data/
   mascot_roster.json`, role `mascot` — creator/back-end class, same
   pattern as `reference_roster.json`), and the official mascot models
   swap into the same slots when the mascot-set art lands.
4. **What the winner earns (NHL's "swing", scored our way):** no
   match point — Route Battle scoring stays the girls' game. The
   winner earns **+3 crowd pop** for its team (the same currency a
   clean slam earns in TeamMatch) and **momentum**: its team's girls
   run +12% faster for the next rep. Glory, noise, and a real but
   bounded edge — never the score itself.
5. **Presentation:** the winner celebrates on the field before
   leaving; the loser is carried off flat. The HUD keeps both mascot
   health bars visible for the whole fight so the crowd can follow it.

## Sources (ready-made rule — pull, don't hand-build)

- **Fight HUD** (health bars, name plates, timer, announcements):
  the fighter module's own `modules/fighter3d/scenes/ui/hud.tscn` +
  `scripts/ui/fight_hud.gd` (3d-fighter, MIT), instantiated as-is.
  Its binding API takes Fighter objects, which mascots are not, so a
  thin adapter in mascot_fight.gd drives the scene's own named bar /
  label / timer nodes and calls its public announce()/set_timer_
  text(). That adapter is the only glue; if the module grows a
  generic combatant binding, the adapter goes away.
- **Menu, field, camera, score HUD:** Team Route Battle's own —
  mascot_fight.gd extends team_battle.gd and re-draws nothing.
  Trigger state rides Team Battle's score line.
- **Combat model:** the fighter module's CharacterData fields
  (max_health / damage / throw_damage), via mascot_roster.json.
- **Mascot bodies — HAND-BUILT GAP:** no source on hand (repo,
  pulls, Kenney/Quaternius CC0 shelves) carries a pumpkin-head
  horseman or a skeleton dog, so the in-game bodies are primitive
  builds in the mascots' art style. The official mascot-set models
  are the named swap-in (recorded per mascot in mascot_roster.json).

## Where it lives

- `builds/siren_league_game/league/mascot_fight/mascot_brawl.gd` —
  pure fight logic (HP, damage, KO, decision), unit-testable.
- `builds/siren_league_game/league/mascot_fight/mascot_fight.gd` —
  the wrapper scene script: extends Team Route Battle, adds the
  trigger / enter / fight / celebrate / resume loop without touching
  the sibling-owned team_battle files.
- `builds/siren_league_game/league/mascot_fight/mascot_fight.tscn` —
  play it here (menu, playable, or AI-vs-AI demo).
- Tests: `tests/mascot_fight_test.tscn` (headless full loop),
  `tests/mascot_fight_capture.tscn` (screenshots under xvfb).
