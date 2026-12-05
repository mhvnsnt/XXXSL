# Back end — stock characters from pulled games

`stock_characters_backend.json` is the central registry for every character
that shipped inside a game we pulled. The boss's ruling (2026-12-04): those
characters go to the **back end** — creator/reference material, moveset and
animation templates, test dummies, and choosable extras in test modes. The
league's front roster is always our own girls; **no stock character is a
league member** and none appears in `league/data/roster.json`.

Registered so far (35 characters):

| Game | Count | Registry | What they're for |
|---|---|---|---|
| 3d-fighter | 8 | `modules/fighter3d/data/reference_roster.json` (+ `STOCK_FIGHTERS_REFERENCE.md`) | Fighter-build templates (heavy/grappler/counter/… archetypes) + playable test opponents in the fighter module |
| Haymaker | 13 | this file | Boxing opponent-pattern templates (tell/impact/recover books) for the league boxing ladder + test opponents in the haymaker module |
| Super Bash Folds | 14 | `modules/super_bash_folds/data/backend_roster.json` | CC0 fighter-pack-as-data format reference + choosable extras in test/brawl modes |

Games whose clones ship **no** stock characters (engines only, or data-only
squads) are listed in the registry too, with the reason — nothing is silently
skipped. The boss's own repos (Infinity-Fighter, ragdoll-wrestler,
Wrestli6game-3, breakbones, western-heart/Megami) are his own IP in their own
repos and are not registered here.

The load test (`tests/load_test.gd`) parses this registry and checks: every
registered character carries `role: "reference"`, the per-game counts match
the module registries, and no registered id collides with a league roster
entry.
