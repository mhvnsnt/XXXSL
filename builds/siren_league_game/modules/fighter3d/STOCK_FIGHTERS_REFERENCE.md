# Stock Fighters — Back-End Reference Roster

The eight fighters that ship with the upstream 3d-fighter game (clintcan/3d-fighter,
MIT). They are registered in [`data/reference_roster.json`](data/reference_roster.json)
with `role: "reference"`: **back-end test and build-reference fighters only.** None of
them are league members, none appear in the league data layer (roster.csv / roster.json),
and the league's front roster in this module is our own girls (starting with Laura
Matsuda, `data/characters/laura.tres`).

They stay playable inside the fighter module on purpose: they are the working examples
every league girl's fighter build is measured against, and the sparring partners the
module is tested with.

## How a fighter is built in this engine (the template our girls follow)

- One `CharacterData` resource per fighter in `data/characters/<id>.tres`: identity
  (id, name, archetype, description, select order), visuals (portrait, base-body model,
  hair, outfit meshes/colors), quotes, training combo trials, and stats.
- One `MoveData` resource per move in `data/moves/<id>/*.tres`: input string, animation,
  frame data (startup / active / recovery), damage, hit/block stun, hitstop, knockback,
  and special flags (launcher, knockdown, multi-hit, invuln frames, super).
- **Every fighter shares the same 12 normals** — jab, straight, mid kick, roundhouse,
  crouch jab, low kick, uppercut, sweep, jump jab, jump hammer, jump kick, flying kick —
  then gets 5–9 signature moves on top. A league girl's build is exactly this: shared
  normals + her own signature set.
- **Supers are two resources**: a `236236P/K` opener (`super_move = true`, many small
  hits) that chains via `followup` into a `~<name>_finish` resource carrying the big
  damage payload. Valka is the exception — one single-hit super.
- Inputs use numpad notation with the game's button names: `6` = forward, `2` = down,
  `236` = quarter-circle forward, `623` = dragon-punch motion, `63214` = half-circle
  back; `LP/HP/LK/HK` = light/heavy punch/kick, `j.` = in the air, `~` = followup-only.
- Frame data below is startup/active/recovery in frames at 60 ticks/sec. Where a move
  resource omits a field, the engine default applies (startup 5, active 3, recovery 10,
  damage 50); stats marked † are the `CharacterData` defaults for the same reason.

Shared stat line for reference: health is out of ~1000; `weight` scales knockback
received (heavier = pushed less); throw damage is the flat grab payoff.

---

## Aelia — Knight (select order 1)

> "Armoured knight. Wades through your attacks on super armour and hits back with
> gauntlet and plate."

| Health | Walk | Dash | Weight | Throw dmg | Power | Speed |
|---|---|---|---|---|---|---|
| 1050 | 1.85 | 5.0 | 1.20 | 140 | 0.80 | 0.35 |

The armour template: slowest-but-one feet, second-heaviest body, and a kit built around
trading — Shield Rush charges through the mid-range and Rising Gauntlet is her launching
anti-air. Her own mesh rides the game skeleton (not the shared base body).

| Signature move | Input | Dmg | Frames | Notes |
|---|---|---|---|---|
| Gauntlet Drive | 6HP | 95 | 14/3/20 | armoured-feeling command heavy |
| Spur Rake | 6LK | 45 | 8/3/14 | fast low command poke |
| Shield Rush | 236P | 90 | 14/14/21 | long active frames — a moving wall |
| Rising Gauntlet | 623P | 100 | 6/10/16 | launcher / anti-air |
| Hammerfall | 214P | 120 | 20/4/22 | slow overhead, knockdown |
| **Emerald Oath** (super) | 236236P | 30 ×5 hits | 6/30/24 | followup finisher: 200 dmg, knockdown |

## Brutus — Power (select order 2)

> "Slow, heavy hitter. Every connected blow hurts, and he shrugs off knockback."

| Health | Walk | Dash | Weight | Throw dmg | Power | Speed |
|---|---|---|---|---|---|---|
| 1100 | 1.5 | 4.5 | 1.30 | 160 | 0.95 | 0.25 |

The heavy template — the stat ceiling of the roster: most health, most weight, highest
power rating and throw damage, worst mobility. This is the build our heavy girls
(Brick's class) get measured against.

| Signature move | Input | Dmg | Frames | Notes |
|---|---|---|---|---|
| Overhead Smash | 6HP | 130 | 20/4/24 | biggest single normal-tier hit, knockdown |
| Heavy Boot | 6HK | 100 | 12/4/22 | long-range command heavy |
| Bull Charge | 236P | 120 | 14/16/18 | travelling shoulder |
| Earthquake | 214P | 110 | 16/6/24 | ground slam, knockdown |
| **Titan Rush** (super) | 236236P | 40 ×4 hits | 6/24/26 | followup finisher: 220 dmg, knockdown |

## Jin — Kicker (select order 4)

> "Tae Kwon Do kicker. Controls the space at kick range and punishes anyone who
> steps in."

| Health | Walk | Dash | Weight | Throw dmg | Power | Speed |
|---|---|---|---|---|---|---|
| 980 | 2.2 | 6.5 | 0.95 | 110 | 0.60 | 0.65 |

The range-control template: every signature is a kick, several with long reach or
multi-hit pressure. His moveset is also the one Laura's league build currently borrows
as its placeholder set.

| Signature move | Input | Dmg | Frames | Notes |
|---|---|---|---|---|
| Axe Kick | 6HK | 100 | 16/4/18 | overhead kick |
| Push Kick | 6LK | 55 | 9/3/16 | space-making poke |
| Spinning Back Kick | 236K | 90 | 14/3/20 | advancing spin kick |
| Tornado Kick | 623K | 50 | 4/14/14 | 2 hits, launcher |
| **Hurricane Kicks** (super) | 236236K | 24 ×7 hits | 5/30/22 | followup finisher: 130 dmg, knockdown |

## Kenji — Balanced (select order 3)

> "An all-rounder with solid pokes and reliable combos. Medium speed, medium damage."

| Health | Walk | Dash | Weight | Throw dmg | Power | Speed |
|---|---|---|---|---|---|---|
| 1000† | 2.0† | 6.0† | 1.00† | 120† | 0.55 | 0.55 |

The all-rounder template — and the roster's only true projectile (Ki Blast). If a
league girl has no strong archetype yet, this is the stat block she starts from.

| Signature move | Input | Dmg | Frames | Notes |
|---|---|---|---|---|
| Advancing Straight | 6HP | 90 | 12/3/18 | lunging command heavy |
| Snap Kick | 6LK | 40 | 5/2/14 | fastest command move in the game |
| Ki Blast | 236P | 70 | 10/1/27 | projectile — the only one on the roster |
| Rising Dragon | 623P | 110 | 4/12/14 | launcher / anti-air |
| **Dragon Barrage** (super) | 236236P | 28 ×6 hits | 6/30/24 | followup finisher: 140 dmg, launcher |

## Lian — Counter (select order 5)

> "Wing Chun master. Holds the centre line, rattles off chain punches, and turns any
> careless strike into a throw."

| Health | Walk | Dash | Weight | Throw dmg | Power | Speed |
|---|---|---|---|---|---|---|
| 980 | 2.0† | 6.2 | 0.95 | 115 | 0.50† | 0.60 |

The counter/stance template: Still Water is a 3-frame-startup counter stance, Willow
Step is a 0-damage evasive step, and Chain Punch is a 3-hit rekka-style poke. Her super
is the most hits on the roster (10).

| Signature move | Input | Dmg | Frames | Notes |
|---|---|---|---|---|
| Chain Punch | 6LP | 14 | 5/7/12 | 3 hits — rapid centre-line punches |
| Double Palm | 6HP | 85 | 11/3/18 | two-handed strike |
| Still Water | 214P | 120 | 3/14/20 | counter stance — fastest startup in the game |
| Willow Step | 214K | 0 | 4/14/8 | evasive movement, no damage |
| Inch Palm | 236P | 110 | 13/3/20 | one-inch punch, knockdown |
| **Thousand Hands** (super) | 236236P | 22 ×10 hits | 5/30/20 | followup finisher: 150 dmg, knockdown |

## Mira — Brawler (select order 6)

> "Manila street brawler. Strings punches into flip kicks, and powers up with Lakas
> Stance until her rushes hit like a typhoon."

| Health | Walk | Dash | Weight | Throw dmg | Power | Speed |
|---|---|---|---|---|---|---|
| 1000† | 2.3 | 7.0 | 0.92 | 115 | 0.55 | 0.75 |

The stance/power-up template — the biggest moveset on the roster (21 moves). Lakas
Stance is a 0-damage install that unlocks the MAX version of her super (170 dmg
finisher instead of 130). She is also the Night Market stage's home fighter.

| Signature move | Input | Dmg | Frames | Notes |
|---|---|---|---|---|
| Tapik | 6LP | 40 | 6/2/10† | quick slap poke |
| Sipa Flip | 6HK | 85 | 9/4/24 | flip kick, launcher |
| Lawin Drop | j.2K | 60 | 5/30/4 | air-to-ground dive kick |
| Bagyo Rush | 236P | 36 | 10/18/22 | 3-hit rushing punches |
| Lawin Rise | 623K | 90 | 4/10/16 | rising kick, launcher |
| Lakas Stance | 214P | 0 | 14/1/10† | power-up install — unlocks the MAX super |
| **Huling Hagupit** (super) | 236236P | 26 ×8 hits | 6/34/22 | finisher: 130 dmg — or 170 dmg (MAX) from Lakas Stance |

## Rhea — Rushdown (select order 7)

> "Lightning-fast pressure fighter. Quick jabs and relentless offense, but takes
> hits hard."

| Health | Walk | Dash | Weight | Throw dmg | Power | Speed |
|---|---|---|---|---|---|---|
| 960 | 2.6 | 7.5 | 0.85 | 100 | 0.35 | 0.90 |

The speed template: fastest walk and dash on the roster, lightest body, lowest health
and power — the glass-cannon end of the stat spread, and the reference for our
speed-class girls.

| Signature move | Input | Dmg | Frames | Notes |
|---|---|---|---|---|
| Rushing Hook | 6HP | 70 | 10/3/20 | fast lunging heavy |
| Step Kick | 6LK | 40 | 7/3/12 | quick advancing poke |
| Gale Slide | 236K | 70 | 8/16/14 | low travelling slide, knockdown |
| Crescent Rise | 623K | 85 | 4/10/14 | rising kick, launcher |
| **Tempest Kicks** (super) | 236236K | 24 ×7 hits | 5/32/24 | followup finisher: 120 dmg, launcher |

## Valka — Grappler (select order 8)

> "Towering wrestler. Walks you down, spins through fireballs, and grabs anyone who
> just blocks."

| Health | Walk | Dash | Weight | Throw dmg | Power | Speed |
|---|---|---|---|---|---|---|
| 1050 | 1.8 | 5.0 | 1.15 | 150 | 0.80 | 0.40 |

The grappler template — the closest reference for our wrestling builds: a half-circle
command grab (Valkyrie Slam) as a regular special, an anti-projectile spinning lariat,
and the roster's only single-hit super, which is also its biggest single damage number.

| Signature move | Input | Dmg | Frames | Notes |
|---|---|---|---|---|
| Shoulder Tackle | 6HP | 85 | 12/4/20 | armoured advance |
| Knee Lift | 6LK | 70 | 8/3/18 | launcher |
| Valkyrie Slam | 63214P | 135 | 8/3/36 | command grab — huge recovery on whiff |
| Spinning Lariat | 623P | 45 | 7/32/20 | 3 hits, launcher, spins through projectiles |
| **Thunder Valkyrie** (super) | 236236P | 240 | 7/4/34 | single-hit super — biggest hit in the game |

---

## Notes for league builds

- **Archetype coverage:** Knight (armour/trade), Power, Balanced, Kicker, Counter,
  Brawler (install), Rushdown, Grappler — eight of the shapes our girls' fighting
  builds will take. A new league fighter starts by copying the nearest reference
  fighter's stat block and signature-move *structure*, then gets her own moves.
- **Damage economy:** normals-tier signatures run 40–135 dmg, supers total roughly
  250–400 across their hits, health pools 960–1100. League stats (Mass/Power/Speed/
  Grapple) should be mapped into this economy, not pasted over it.
- **Attribution:** these fighters and their data are the upstream game's own work
  (code MIT, original assets CC BY 4.0 — see `LICENSE` / `LICENSE-ASSETS.md` in this
  module). They are reference material, never re-badged as league creations.
