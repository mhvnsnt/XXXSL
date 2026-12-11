# XXXSL Hub World — Design + Build Start (2026-12-11)

User order (Dec 11, verbatim substance): take the WWE 2K island and make
it the hub; free-roam GTA/FiveM style; walk around the world, go to any
sport and start it; main career / free-roam mode; meshes FiveM code +
Lyra + 2K island + all the sports games being pulled from; stages and
arenas for all of it; document everything; get working on it.

## What already existed (found, not rebuilt)

`league/island/island.gd` (689 lines) is a working walkable island:
Central Plaza spawn, Kenney roads, 6 districts (Fight Gym, Football,
Mascot Arena open; Basketball/Pool/Soccer reserved lots), gate zones
loading real mode scenes, career Rep +10 per district discovery saved
to `user://island_career.json`, Laura player with UAL1 walk/run, plaza
guests, scripted `--tour` proof walk with captures. `league/hub/` is
the menu hub. This lane expands that foundation into the full hub
world instead of starting over.

Honest style note: the island's Kenney road kit is low-poly toy style,
under the user's quality floor (KayKit banned Dec 9, Street League
level minimum). Prototype v2 keeps layout/code, swaps dressing to
PBR pieces (Poly Haven CC0 pulled this lane) and marks Kenney props
for replacement.

## Hub layout (island, districts are the sports)

One island, ring road + cross streets, Central Plaza at the middle.
Every sport is a physical place you walk to; the gate prompt starts
that sport's mode. Reserved lots say so on the sign until built.

| District | Place | Mode target | State |
|---|---|---|---|
| Central Plaza | Locker room, creator, spawn | locker.tscn / player_creator.tscn | OPEN |
| Football Field | Street League field, walls | team_battle.tscn (Route Battle) | OPEN |
| Fight Gym & Dojo | Gym + ring | fighter3d title | OPEN |
| Mascot Arena | Costume arena | mascot_fight.tscn | OPEN |
| Wrestling Arena | 2K-style arena, ramp, titantron | reserved | LOT |
| Basketball Courts | Street courts | reserved | LOT |
| Soccer Pitch | Street pitch | reserved | LOT |
| Pool Complex | Olympic pool, diving | reserved | LOT |
| Beach | Surf, beach volleyball | reserved | LOT |
| Skate Park | Bowls, rails, vert | reserved | LOT |
| BMX Park | Dirt + park | reserved | LOT |
| Snow Mountain | Halfpipe, slopestyle (north peak) | reserved | LOT |
| Baseball Diamond | Street diamond | reserved | LOT |
| Tennis / Golf | Courts + driving range | reserved | LOT |

Layout rules: plaza center; team sports east/west on main street;
water south (pool + beach on the shore); snow north peak visible from
spawn as the landmark; skate/BMX west side street-culture block;
arena + gym together as the combat block. Every district: pad, sign,
gate zone, floodlights, district colour, minimap label, fast-travel
unlock after first visit.

## Career / free-roam flow

1. Spawn plaza as your created girl (creator recipe), locker + creator
   doors on the plaza.
2. Walk anywhere; district discovery pays Island Rep (existing v1).
3. Gate prompt -> mode select for that sport (1v1/2v2/3v3/team/street
   specials per match-type rule) -> match -> results feed stats
   growth (already wired) -> return to the gate you entered.
4. Deca-style league across sports: team pick affects every sport,
   fatigue carries between events, season standings + playoffs.
5. Mario & Sonic medal circuits + Dream Event variants per sport;
   Wii-style skill rating per sport; Street style-points economy
   spends in locker/creator.
6. NPC girls from rosters idle/walk districts (plaza guests proven);
   rivalries trigger challenge prompts at gates.
7. Real-time cutscenes in-engine, interruptible (standing rule).

## How the systems mesh

- **FiveM code (60%)**: match/session logic pattern — free-roam world
  with instanced mode sessions entered from the world; recovered Lua
  maps to Godot mode scenes per district gate.
- **Lyra (UE sample pattern)**: modular game-feature plugins = each
  sport a self-contained feature (mode scene + gear + animations)
  registered to a district; hub loads features, never hard-wires them.
- **2K island**: hub-as-place structure, locker/creator/arena doors,
  persona/attire slots; structure studied, implementation ours.
- **Sports pulls**: Street League physics body in every sport;
  Skate Flick-it; snow edge physics; Wave Race water; judged-event
  framework (skate/BMX/surf/diving/gymnastics).
- **Creator/locker/parts**: plaza doors; gear pieces fitted per body
  (fit matrix held); attire options with D0 default.
- **Stats**: match results -> growth -> hub HUD + records book.

## Environment pieces pulled this lane (FREE)

Poly Haven CC0 glTF 1k (registry.json with hashes): coast rocks,
bermuda grass, fir tree, concrete road barrier, bronze whale statue.
Next pulls: palm/beach, stadium seating, floodlights, skate ramps,
pool tiles (ambientCG CC0), CGTrader free arena/stage pieces via
browser (saved login). Every piece separate, reskinnable, no-colour
base + decal zones per piece rule.

## Prototype v2 (this lane)

`league/hub_world/hub_world.gd` + `.tscn` in the game tree (staged
copies here): expanded 14-district island, ring + cross roads,
district pads/signs/gates, plaza locker + creator doors, career Rep
save shared with island v1, HUD with district + rep + prompt, Laura
player UAL1 walk/run, plaza guests, `--tour` proof walk saving
captures. Open gates load real scenes; reserved lots honest.

## Ranked next

1. Replace Kenney dressing with PBR pieces; stadium/arena shells per
   district (football + wrestling first).
2. Mode-select panel at gates (match types) + return-to-gate.
3. Basketball + soccer modes (reserved lots with gear already held).
4. NPC roster girls per district + rival challenge prompts.
5. Minimap + fast travel; day cycle; crowd audio.
6. Skate park geometry + Flick-it prototype; snow peak terrain.
