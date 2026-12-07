# Match Types & Modes — Wrestling-Style Format Picker, Per Sport

XXXSL design doc, boss's direction 2026-12-06. **Write-up only, no code in this doc's scope.**

## The core idea (boss, 2026-12-06)

Match selection works the way it does in wrestling games: **pick a sport, then pick a match type.** Inside each sport there is a format ladder — 1v1, 2v2, 3v3, small-sided, full team — plus special variants borrowed from real-life small-sided formats and from street games (Blitz: The League, NFL Street, NBA Street, FIFA Street, Mutant Football League). **Single-player ships first** (practice, 1v1 exhibition, ladder/gauntlet) so the game is playable before the 13 team rosters are full; **team formats unlock per team as that team's 18 roster slots fill** (see §8).

Every format below is grounded in a named real-life format or a named game. Nothing is invented without a source; XXXSL twists are layered on top of the grounded format and called out as twists.

League-wide constants that apply to every sport unless a format says otherwise (from the repo's own design layer, README.md / GAME_STATUS_AND_PHASES.md):

- Tackles allowed, fighting allowed — rough, extreme sports, not clean sports.
- Default attire is the bare body (layer 0); every other layer is a swappable part set (PER_PLAYER_IDENTITY.md, corrected default rule).
- Mascot fight is a league-wide interrupt, not a mode of its own: one trigger per team per match, the rep freezes, mascots fight on the field to a KO (45-second cap decides on health), winner earns crowd pop + a speed edge for the next rep, match resumes (MASCOT_FIGHT_SYSTEM.md as summarised in GAME_STATUS_AND_PHASES.md §9; studied from NHL's mascot fight, Mutant Football League's Dirty Tricks, and college mascot modes).
- Combat is a shared engine across sports: the standing fighter (proven in-game) and the grapple graph (11 positions / 28 transitions, tested as data, GAME_STATUS_AND_PHASES.md §7) are the same systems whether a fight breaks out inside a football rep or is the whole match in a combat mode.

---

## 1. The universal ladder and the special-rules vocabulary

Every sport uses the same ladder shape, so menus, AI, and stats stay comparable:

| Rung | Format | What it is everywhere |
|---|---|---|
| 1 | **Duel** | 1v1. The smallest playable loop in every sport. |
| 2 | **Pairs** | 2v2. Adds one link-up/combo partner. |
| 3 | **Trios** | 3v3. The street-game standard size (NBA Street is 3v3; FIBA 3x3 is 3v3). |
| 4 | **Small-sided** | 5v5 or 7v7 depending on the sport's real small-sided format (futsal/beach soccer 5v5, NFL Street 7v7). |
| 5 | **Full** | The sport's full format (11-a-side football/soccer, 5v5 full-court basketball, full team Route Battle). |

Special variants are not separate ladders; they are **rule flags on a rung** (§9 data model). The shared flag vocabulary, each grounded:

- `first_to_x` — race to a points cap instead of a clock. Source: FIBA 3x3 (first to 21 wins early), NFL Street (first to 36), playground 21.
- `gamebreaker` — style/trick plays fill a meter; a full meter fires a one-play/one-possession super state. Source: NBA Street's Gamebreaker (adds to your score, subtracts from the opponent's) and NFL Street's Gamebreaker (offense near-untacklable for a drive, defense forces fumbles; can be cancelled by the opponent's Gamebreaker). [DualShockers street-games retrospective; GameSpot NFL Street impressions]
- `style_points_win` — win by style points instead of/instead of alongside the score. Source: NFL Street Quick Game could be scored in touchdowns or style points.
- `dirty_tricks` — a limited-use trick card per side (offense/defense variants). Source: Mutant Football League Dirty Tricks; XXXSL's version is the already-specced mascot trigger plus per-team tricks, toned to league fiction (no firearms — MFL's shotgun/pistol tricks stay in MFL).
- `late_hits` — hits after the whistle/play are legal and drain a health/stamina pool. Source: NFL Blitz / Blitz: The League (late hits re-added by design), MFL (each hit drains health; a player removed from the game entirely is a roster casualty, and killing all of a team's QBs forces a forfeit — XXXSL uses the *removal/forfeit* logic as an injury-out rule, not death). [Blitz: The League wiki; MFL reviews]
- `clash_meter` — yardage, tackles for loss, scores and turnovers charge a meter that unlocks dirty stiff-arms/dodges/dirty hits. Source: Blitz: The League's Clash system. This is the football-specific sibling of `gamebreaker`.
- `elimination` — scoring (or being scored on) removes a player until one side is gone. Source: FIFA Street's Last Man Standing (each goal removes one of the *scorer's* players; first to score with their last player wins) and wrestling elimination matches.
- `gauntlet` — one fighter/team faces a sequence of fresh opponents, health carrying over. Source: WWE Gauntlet match; arcade ladder tradition.
- `iron_endurance` — most falls/goals/points inside a fixed long clock wins. Source: WWE Iron Man match (most falls in the time limit).
- `last_standing` — win by leaving the opponent unable to answer a 10-count / unable to continue. Source: WWE Last Man Standing; boxing knockdown counts.
- `king_of_court` — winner stays on, challengers rotate in. Source: playground basketball King of the Court; wrestling's King/Queen of the Ring is the tournament cousin.
- `cage_venue` — an enclosed venue variant where the walls/cage are in play (no out of bounds; players can be knocked into walls). Source: NFL Street (walls replace sidelines), five-a-side cage football, MMA's cage, WWE steel cage.
- `mascot_on` — the league mascot-fight interrupt is live in this match (default on for team formats, off for pure duels unless the player turns it on).

---

## 2. Football (American) — the league's lead sport

**Repo status it builds on:** Route Battle is the league's one real mode — a football-style 1v1/team rep game, proven AI-vs-AI in Godot (Match 1: HellHounds 5–1) and code-complete headless in FiveM (GAME_STATUS_AND_PHASES.md §2/§3). Full football match is 0%: "No 11-a-side (or 3v3/5v5) league match exists in either host." This ladder is how it grows.

| Format | Basis (source) | XXXSL version |
|---|---|---|
| **1v1 Route Duel** | Route Battle as it already exists in the repo: one receiver route vs one defender per rep, stat contest per rep (measured hit → Tackle vs Break-tackle → Grapple vs Mass → Lift Slam chain, GAME_STATUS_AND_PHASES.md §7). Street-game cousin: NFL Street's 1-on-1 drill tradition in its challenge mode. | Already the shipped loop. First-to-X reps or a rep count; loser of a rep can trigger the fight layer (combat engine) instead of conceding the rep — the league's signature twist. |
| **2v2 / 3v3 Route Battle** | Route Battle's own team form, scaled down; real-life basis is 7-on-7 passing-league football's reduced forms (see 7v7 below) and backyard 3v3 touch/tackle football. | Same rep machine, more routes in the tree; the extra players make the grapple-after-catch chain multiplayer. This is the repo's own stated next step ("then 3v3", GAME_STATUS_AND_PHASES.md §8 steps). |
| **5v5 Flag-style (contact flag)** | Flag football is 5v5 at the LA28 Olympics (IFAF/Olympic format) — real-life small-sided football. | XXXSL runs it as *contact flag*: pulling the flag ends the rep, but the tackle/fight layer stays live between reps. Bridges duel play and 7v7. |
| **7v7 Street** | NFL Street: 7-on-7, iron-man (same players both ways), no kicking/punting, first to 36 points, walls instead of sidelines, style points → Gamebreaker. [GameSpot; DualShockers] | The league's flagship small-sided format. Iron-woman both-ways play suits 18-slot rosters; Gamebreaker becomes a per-player style meter fed by identity moves (PER_PLAYER_IDENTITY.md — tied shirts and visors are presentation, the *moves* are what charge the meter). Venue flag `cage_venue` on (walls in play). |
| **Full 11-a-side** | Regulation football; Blitz: The League ran full-side fictional-league football with 30-yard first downs and the Clash meter. [Blitz: The League wiki] | Long-term rung, unlocks last (§8). Clash meter (`clash_meter`) is the full-format special: dirty hits and dirty stiff-arms are bought with meter, which is how "fighting allowed" is rationed so it stays an event, not the whole game. Late hits (`late_hits`) on. Mascot interrupt on. |

**Football specials:** Gamebreaker Drive (7v7, `gamebreaker`), Clash Rules (full, `clash_meter`), Last Girl Standing reps (1v1, `elimination` across a rep series — lose a rep, your next girl comes in, wrestling Survivor Series logic), Iron Woman (7v7, `iron_endurance`: most TDs in 12 minutes).

---

## 3. Basketball

**Repo status:** ~10% — rosters, positions and stats exist; no court, no mode, no shot mechanic in play (GAME_STATUS_AND_PHASES.md §8). PLAN.md leaves basketball rules/game length an open boss question; this ladder answers it with the real formats.

| Format | Basis (source) | XXXSL version |
|---|---|---|
| **1v1** | Playground 1-on-1 and the game of **21** (each player for herself, score to 21) — NBA Street's core game was "a 3-on-3 version of 21." [DualShockers] | 1v1 to 11 or 21 (`first_to_x`), winner's ball / make-it-take-it as a match option (both are real streetball conventions). Full-contact: checks can escalate to the fight layer — repo rule "tackles allowed, fighting allowed" applied to the court. |
| **2v2** | Streetball standard; NBA Street Vol. 2's pickup structure. | Half-court, `first_to_x` 21. |
| **3v3 FIBA** | **FIBA 3x3, the Olympic format:** half-court, one basket, 3 + 1 sub, **10 minutes or first to 21**, 1 point inside the arc / 2 outside, 12-second shot clock, overtime = first to score 2. [FIBA 3x3 rules of the game] | Run it **as written** — it is the fastest real format in the sport and the natural first *team* basketball mode. XXXSL twist is only the contact level: hard fouls are part of play and a foul-out sends the player to the fight layer for the possession instead of the bench, once per match. |
| **3v3 Street** | NBA Street: 3v3 on street courts, trick moves fill the Gamebreaker meter; Gamebreaker scores and *removes* points from the opponent; NBA Homecourt's Gamebreaker Battle mode scored *only* via Gamebreakers. [DualShockers] | The arcade twin of FIBA 3x3: same court, `gamebreaker` on, style points tracked. Gamebreaker Battle variant: points only count on Gamebreaker plays. |
| **5v5 full court** | Regulation basketball (the repo's roster/positions paperwork assumes it). | Full rung; unlocks with full team availability like football's 11-a-side. Quarters shortened to street length by default (4 × 6 min) — a presentation choice, flagged as XXXSL's own, since PLAN.md leaves game length open. |
| **King of the Court** | Playground winner-stays format; also a named NBA Street Vol. 2 side mode tradition (King of the Court / dunk contests sat alongside its main modes). | Single-player gold (§8): your girl holds the court against a rotating queue of challengers, 1v1 to 3 points each, health/stamina carries — the basketball face of `king_of_court` + `gauntlet`. |
| **HORSE / trick-shot duel** | Playground HORSE — the oldest named shot-matching game in the sport. | 1v1 palate cleanser and tutorial vehicle: teaches the shot mechanic with zero defence. Also the safest first basketball build (no AI defence needed). |

---

## 4. Soccer

**Repo status:** ~20% — an open-source soccer game (GameplayFootball, see OPEN_SOURCE_SPORTS_SYSTEMS.md for its split licence) builds and plays standalone but "is not our league"; Godot soccer engines are design reference (GAME_STATUS_AND_PHASES.md §8).

| Format | Basis (source) | XXXSL version |
|---|---|---|
| **1v1 Street Duel** | FIFA Street's 1v1 panna/street duels: small cage, score by goals *or* by nutmeg (panna) — a panna is an instant-win "KO" in FIFA Street's street duel tradition. | Cage venue (`cage_venue`), first to 3 goals or one clean panna ends it. The soccer duel loop: smallest playable soccer mode, one girl + one keeper-bot or 1v1 open-goal. |
| **2v2 / 3v3 cage** | Five-a-side cage football (boards + netting, ball always live) and FIFA Street's small-sided street matches. [5-a-side vs futsal guide] | Walls in play, no throw-ins (ball rebounds), rolling contact; tackles can spill into the fight layer per league rule. |
| **5v5 Futsal** | **FIFA futsal, the official small game:** 5 a side (4 + keeper), 2 × 20 minutes with a stopped clock, low-bounce ball, unlimited rolling subs, no offside, accumulated team fouls (from the 6th team foul, every foul is a direct free kick). [FIFA Futsal Laws, via format summaries] | Run close to the laws — the stopped clock and rolling subs make it the best *team* soccer starter: short, dense, and an 18-slot roster can rotate fully. |
| **5v5 Beach** | **FIFA beach soccer:** 5 a side, 3 × 12-minute periods, sand pitch, no offside, unlimited subs, all fouls are direct free kicks taken by the fouled player. [FIFA Beach Soccer World Cup format summaries] | The league's showcase variant: barefoot on sand is the one format where the bare-body default attire rule and the venue are the same picture. Period structure (3 × 12) gives natural mascot-interrupt slots between periods. |
| **7v7** | 7-a-side is the standard recreational/youth transition format (smaller pitch, ~2 × 30 min). [format summaries] | Middle rung between futsal and full; the GameplayFootball donor engine's natural team size for a first league-wrapped match. |
| **11-a-side full** | Regulation association football (IFAB Laws). | Final rung, unlocks last. XXXSL twist stays the contact layer + mascot interrupt; offside and the rest of the Laws stay real so it reads as football. |
| **Last Girl Standing** | **FIFA Street's Last Man Standing:** every goal removes one player from the *scoring* team; you win by scoring with your last remaining player. | `elimination` flag on 4v4: the purest street special in the set, and a great equaliser mode for uneven rosters early in the roster build-out. |

---

## 5. Combat — standing fighting & boxing

**Repo status:** standing fighting works in-game (Laura fights for real, on camera); haymaker boxing is proven at load level, girls enter it as data only (GAME_STATUS_AND_PHASES.md §7). Wrestling flavour is design reference (boss's own repos: ragdoll-wrestler, Wrestli6game-3, Infinity-Fighter, Brutal-Fist).

| Format | Basis (source) | XXXSL version |
|---|---|---|
| **Exhibition fight (1v1)** | Fighting-game versus standard (rounds, first to take X rounds — Street Fighter/Tekken convention) and boxing's round structure. | The combat engine as-is, best-of-3 rounds. **This is build-order #1 (§10).** |
| **Boxing rules** | Boxing: rounds + 10-count knockdowns; the repo's haymaker model is the donor. | `last_standing` flag: knockdowns use the 10-count; three knockdowns in a round ends it (the classic three-knockdown rule used in many real commissions). |
| **MMA rules** | UFC format: 3 × 5-minute rounds (5 for title fights), striking + grappling + submissions in one ruleset. | The bridge mode: standing engine + grapple graph in one match, which is exactly the repo's stated combat step ("grapple scene on the fighter engine… takedown → position → finish, on screen"). |
| **Gauntlet** | WWE Gauntlet match: entrants come in sequence, winner of each fall stays in against the next fresh opponent. | Single-player ladder face (§8): your girl vs the league, health carrying between falls. |
| **Iron Woman** | WWE Iron Man match: most falls inside a fixed clock (classically 60, here 10–15). | `iron_endurance` on the exhibition fight. |
| **Last Girl Standing** | WWE Last Man Standing: win only when the opponent can't answer the 10-count. | `last_standing`, no rounds, no points. |
| **Elimination / Rumble** | WWE elimination matches and the Royal Rumble (timed entrants, over-the-top-rope elimination). | 4–8 girl free-for-all for events; ring-out or pin/sub elimination as a flag. Long-tail — needs the wrestling ring venue that ASSET_GAPS.md lists as missing/gettable. |
| **King/Queen of the Ring (tournament)** | WWE's King of the Ring single-elimination tournament. | The single-player campaign skeleton (§8) wears this name inside combat and lends its bracket to every other sport's ladder. |

---

## 6. BJJ / grappling

**Repo status:** the grapple graph exists as tested data — **11 positions, 28 transitions** — with no playable scene driving it yet (GAME_STATUS_AND_PHASES.md §7). BJJ is inherently 1v1, so its "ladder" is rulesets and match structures, not team sizes — which is precisely why it is a first-ship candidate (§10).

| Format | Basis (source) | XXXSL version |
|---|---|---|
| **Submission-only + EBI overtime** | **The Eddie Bravo Invitational (EBI):** no-gi, submission-only, no points and no judges; if regulation ends without a submission, overtime gives each grappler one attacking and one defending round from a chosen start (back control with seatbelt, or spiderweb/armbar position) — fastest finish wins, else fastest escape, else total ride time decides. [bjj.tv ruleset comparison; Smoothcomp EBI-rules events] | **The BJJ default.** It maps 1:1 onto the repo's grapple graph: positions are graph nodes, the OT starts are just two named nodes (back control, spiderweb). No points system to build, no judges to simulate — the smallest complete ruleset in the whole doc. |
| **Points (IBJJF-style)** | IBJJF points: takedowns, sweeps, guard passes, knee-on-belly, mounts and back control score set values; advantages break ties. | The "sport" variant for players who want scoring; the graph already knows the positions, points are a table hung on nodes. Ships after sub-only. |
| **ADCC-style** | ADCC: points live only in the second half of the match, negative points for guard pulling in the points phase, overtime if tied. [bjj.tv comparison] | The prestige variant; same graph, different scoring clock. |
| **Combat Jiu-Jitsu** | **CJJ (Eddie Bravo's format on the EBI base):** no-gi sub-only grappling where, once either athlete is grounded, open-palm strikes to body and face are legal for both; standing is grappling-only; 10-minute round; EBI overtime decides ties. [RollBook CJJ explainer; JiuJitsuLegacy] | **The most XXXSL format in this entire document** — it is grappling with the league's "fighting allowed" rule already written into a real rulebook. Palm strikes ride the standing engine's strike set; the grounded check is a graph state. Flagship BJJ special. |
| **Quintet (team grappling)** | **Quintet (Kazushi Sakuraba's promotion):** 5v5 team grappling — winner stays on, a draw eliminates *both* grapplers, team wins when the other team is out of members; total team weight classes cap the sides. | The BJJ team rung: gives grappling a team format without inventing one, and winner-stays is `king_of_court` logic the engine already needs elsewhere. Unlocks when a team can field 5 (§8). |
| **Superfight / superfight card** | The pro-grappling superfight tradition (Metamoris and successors): single marquee 1v1 matches on a card, sub-only, longer clocks. | Event wrapper for the ladder's top end and for cutscene-led rivalry matches (REALTIME_CUTSCENE_SYSTEM.md interrupts apply: a superfight can be crashed). |

---

## 7. Wrestling shows (the presentation sport)

**Repo status:** design references only (GAME_STATUS_AND_PHASES.md §7/§8, "wrestling shows… ~5%"). Wrestling is where the match-type *menu itself* comes from, so its formats are specced here as the league's event layer rather than a separate engine: a wrestling show is combat-engine matches (§5) wearing these structures, in the ring venue.

- **Singles / tag (2v2) / trios (3v3)** — the base card matches; tag rules (one legal girl per side, tags at the corner) are wrestling's own pairs format.
- **Gauntlet, Iron Woman, Last Girl Standing, Elimination, Rumble** — as §5; in wrestling dress they are the same flags.
- **Cage match** — WWE steel cage: win by pin/submission or escaping the cage; venue flag `cage_venue` with an escape win condition added.
- **Tournament (Queen of the Ring)** — single-elimination bracket across a show; the campaign structure (§8).

## 8. The long tail (named in the repo, formats only)

GAME_STATUS_AND_PHASES.md §8 names these as design/donor stage; they get formats here so the data model (§9) already covers them, but they build last.

- **Swimming races** — real format is the individual medley/relay structure of competitive swimming; repo status: water physics proven (Bounded Buoyancy vendored), no swimmer or race rules yet. Ladder: 1v1 duel race → 4-girl heat → 4× relay (the relay is swimming's team rung). XXXSL twist: the contact rule becomes *lane interference as a foul-flag*, the one sport where fighting is a penalty, not a feature — that contrast is the joke and the design.
- **Track** — real formats: sprint heats (100 m), and the relay. Ladder: 1v1 match race → heat of 4–8 → 4× relay. Kenney Racing Kit track pieces are the gettable venue (ASSET_GAPS.md).
- **Golf** — real formats: stroke play, match play (hole-by-hole), skins (each hole carries a prize, ties carry over). Repo status: flight physics proven, no course. Skins is the natural 1v1/small-group format and the only long-tail mode that is pure data (no new animation sets).

---

## 9. Single-player structure and the unlock model

The boss's requirement: playable **before** full teams exist, team play arriving as rosters fill. Four layers, all of them standard structures from the sources above:

1. **Practice / Dojo** — free training per sport: football rep machine vs a dummy defender, basketball HORSE and shooting drills, soccer panna cage vs a keeper bot, combat training mode (fighting-game standard), grappling position drills (start from any of the 11 graph positions — the drill menu *is* the graph). No unlocks, no stakes. Source pattern: fighting-game training modes and NBA Street's pickup tutorials.
2. **Exhibition** — any unlocked format, any available girls, player vs AI or AI vs AI (Route Battle already proved AI-vs-AI end-to-end). This is where formats get tested before they enter the ladder.
3. **The Ladder (campaign)** — one structure per sport, wearing each sport's own name:
   - Combat/BJJ: **Queen of the Ring bracket + Gauntlet** — beat the league's girls in sequence, health carrying on the gauntlet rungs.
   - Basketball: **King of the Court** — hold the court against the rotating queue.
   - Football: **NFL Challenge pattern** (NFL Street's challenge mode: a created side works through a series of challenges against league teams, unlocking venues, plays and stat points as it goes). [GameSpot NFL Street impressions]
   - Soccer: **Last Girl Standing circuit** — elimination specials as the progression spine.
   Ladder wins are the league's stat/XP faucet (the repo's stat core is shared across modes, GAME_STATUS_AND_PHASES.md §8: basketball is to run "on the same stat core" as Route Battle).
4. **Unlock rule (the roster gate)** — formats unlock **per team, by filled slots**, read straight off roster data:
   - 1 girl available → duels, practice, ladder (all sports).
   - 2–3 → pairs and trios exhibition.
   - 5 → small-sided team formats for that team (futsal/beach 5v5, Quintet, FIBA 3x3 needs only 4: 3 + 1 sub).
   - 7 → 7v7 street football.
   - 11+ → full formats; **18/18 → the team is "league complete"** and enters season/tournament play.
   A team with a partial roster can still be *played against* in small formats with its named girls plus generic fill-ins at the missing rungs — but its full-format unlock waits for the real 18. This keeps every signing (SIGNING_PROPOSALS.md) visibly moving a progress bar the player can feel.

**Season/show layer (post-unlock):** once ≥2 teams are league-complete in a sport, that sport gets its show: a wrestling-style card (undercard duels → mid-card small-sided → main-event full format), which is also where the mascot fight and cutscene interrupts (REALTIME_CUTSCENE_SYSTEM.md) are staged.

---

## 10. Data model — a match type is data, both hosts read the same file

One definition per match type, stored once (repo JSON, alongside `roster.json`), loaded by the Godot project and the FiveM resources alike — the same pattern Route Battle already uses for its state machine. Fields:

| Field | Type | Meaning |
|---|---|---|
| `id` | string | Stable key, e.g. `football_7v7_street_gamebreaker`. Never reused. |
| `sport` | enum | `football` / `basketball` / `soccer` / `combat` / `grappling` / `wrestling` / `swimming` / `track` / `golf` |
| `format_name` | string | Display name ("7v7 Street", "FIBA 3x3", "CJJ Superfight"). |
| `side_size` | int | Players per side on the field/mat (1, 2, 3, 5, 7, 11). |
| `squad_needed` | int | Roster slots that must be filled to unlock (side_size + subs the format uses; FIBA 3x3 = 4). Drives §9's gate. |
| `venue` | string | Venue id; `cage: true` folds into `flags` below instead of a second field. |
| `clock` | object | `{type: "timed" \| "first_to" \| "rounds" \| "periods" \| "none", length_s, periods, target_score, round_s, rounds}` — covers FIBA's 10-min-or-21, EBI's regulation + OT, boxing rounds, beach soccer's 3 × 12. |
| `win_conditions` | array of enum | `score`, `ko`, `submission`, `pin`, `count_out`, `forfeit_roster`, `elimination_last`, `ride_time`, `decision_points` — a format lists every way it can end (MMA lists ko/submission/decision; CJJ deliberately omits decision_points). |
| `flags` | array of enum | The §1 vocabulary: `gamebreaker`, `clash_meter`, `style_points_win`, `dirty_tricks`, `late_hits`, `elimination`, `gauntlet`, `iron_endurance`, `last_standing`, `king_of_court`, `cage_venue`, `mascot_on`. |
| `contact_level` | enum | `sport` (normal fouls), `rough` (tackles/fighting allowed, league default), `fight_layer` (a foul can drop into the combat engine), `combat_only` (the fight *is* the match). |
| `grapple_ruleset` | enum or null | `ebi_sub_only`, `ibjjf_points`, `adcc`, `cjj`, null for non-grappling. |
| `unlock` | object | `{min_teams_complete: int, ladder: string \| null, boss_gate: string \| null}` — e.g. full 11-a-side needs 2 league-complete teams; anything the boss must rule on (the open FiveM Route Battle scoring ruling is the model) names the gate instead of silently defaulting. |
| `hosts` | object | `{godot: bool, fivem: bool}` — which hosts implement it, so a mode specced once isn't assumed to exist in both. |

Worked examples (abbreviated):

```json
{ "id": "basketball_3v3_fiba", "sport": "basketball", "format_name": "FIBA 3x3",
  "side_size": 3, "squad_needed": 4, "venue": "half_court",
  "clock": {"type": "first_to", "length_s": 600, "target_score": 21},
  "win_conditions": ["score"], "flags": ["mascot_on"],
  "contact_level": "fight_layer", "grapple_ruleset": null,
  "unlock": {"min_teams_complete": 0, "ladder": "king_of_court"}, "hosts": {"godot": true, "fivem": false} }

{ "id": "grappling_1v1_cjj", "sport": "grappling", "format_name": "Combat Jiu-Jitsu Superfight",
  "side_size": 1, "squad_needed": 1, "venue": "mat",
  "clock": {"type": "timed", "length_s": 600},
  "win_conditions": ["submission", "ko", "ride_time"], "flags": [],
  "contact_level": "combat_only", "grapple_ruleset": "cjj",
  "unlock": {"min_teams_complete": 0, "ladder": "queen_of_ring"}, "hosts": {"godot": true, "fivem": true} }
```

---

## 11. Build order — what ships first and why

The boss's test: *start seeing the game working instead of it just being data and code.* Order is by smallest complete playable loop on top of what already works (GAME_STATUS_AND_PHASES.md statuses), each step naming its needs.

1. **1v1 Combat exhibition + BJJ sub-only (EBI) scene — ship together, first.**
   Why: both are 1v1 (zero roster gate), the standing fighter already works on camera, and the grapple graph (11 positions / 28 transitions) is tested data that only lacks a playable scene — the repo's own combat step is literally "grapple scene on the fighter engine." EBI rules need no points system and no judges. Together they deliver the league's MMA-format bridge (striking + ground in one match) as the first new playable thing.
   Needs: 2 girl models in the Godot game (the intake models are the candidates), the grapple graph wired to a scene, strike/submission clips from the retarget pipeline, physics on (cloth/hair), a mat venue (simple). No team anything.
2. **1v1 Route Duel as a *player* mode (menus in front of the proven rep machine).**
   Why: Route Battle is the most-proven system in the repo (AI-vs-AI full match played; FiveM code passes headless tests) and its 1v1 form is the football duel. Lane C's merge (plan verified clean) puts the player-driven hub flow into main; this step hangs the duel on it.
   Needs: Lane C merged, one receiver + one defender model in game, the 7-yard/catch play layer the repo names next, menu flow.
3. **Basketball HORSE → 1v1 → FIBA 3x3, in that order.**
   Why: HORSE needs a shot mechanic and nothing else (no defence AI) — it proves the one mechanic basketball is missing (GAME_STATUS_AND_PHASES.md: "no shot mechanic in play") at the lowest cost; 1v1 adds defence; FIBA 3x3 is the first team mode in any ball sport because it needs only 4 girls per side and a half-court.
   Needs: court venue, ball physics, shot mechanic, then the 3x3 rules as written.
4. **7v7 Street football (Gamebreaker on).**
   Why: the flagship small-sided football format; iron-woman both-ways play means one 7-girl squad per side, reachable long before 11-a-side; Gamebreaker is a meter + one state, cheap on top of the rep/match machine.
   Needs: steps 1–2's models/clips in the match engine, 7 per side, walls venue.
5. **Soccer: panna cage duel → futsal 5v5.**
   Why: the duel is one girl and a cage; futsal is the team rung with the friendliest real laws (rolling subs forgive thin squads). The GameplayFootball donor plays standalone today but is not league-wrapped — wrapping waits until the duel proves the league's own soccer feel, per the repo's stabilization order.
   Needs: cage venue, ball, keeper AI for the duel; futsal court + stopped-clock rules for 5v5.
6. **Full formats and the long tail, in repo order:** 11-a-side football (Clash rules) and 5v5 basketball as squads complete; beach soccer as the showcase variant; swimming races on the finished water; wrestling shows once the ring venue lands; golf skins and track as data-only fillers.

**What does *not* change:** the repo's stabilization order still governs the systems underneath (Route Battle finished first among team systems, ball/catch play, then 3v3 — GAME_STATUS_AND_PHASES.md §8). This doc orders the *player-facing modes* on top of those systems; where the two orders meet (steps 2 and 4), the system order wins.

---

## Sources

- FIBA 3x3 rules of the game (10 min / first to 21 / 1-and-2 scoring / 12-second clock / OT first to 2): https://www.fiba.basketball/en/news/fcom-3x3-v2-inside-fiba-3x3-rules-of-the-game and the official short rules: http://www.basketball.org.hk/images/referee/2021/FIBA-3x3-Basketball-Rules-Short.pdf
- NBA Street / NFL Street (Gamebreaker, style points, 3v3-of-21, 7v7 first-to-36, walls, Gamebreaker Battle): https://www.dualshockers.com/nfl-nba-games-need-to-go-back-to-the-streets/?amp ; NFL Street impressions (7v7, no kicking, Gamebreaker per drive, NFL Challenge): https://www.gamespot.com/articles/nfl-street-impressions/1100-6071303/
- Blitz: The League (Clash meter, dirty hits, 30-yard first downs, late hits): https://blitztheleague.fandom.com/wiki/Blitz:_The_League
- Mutant Football League (Dirty Tricks, late hits draining health, roster-casualty forfeit, hazards): https://waytoomany.games/2018/01/19/review-mutant-football-league-xbox-one/ ; https://squallsnake.com/review-mutant-league-football-2018-xbox-one/
- EBI rules (sub-only, OT back-control/spiderweb starts, fastest finish/escape, ride time): https://bjj.tv/ibjjf-vs-adcc-vs-cji-vs-ebi-rulesets/
- Combat Jiu-Jitsu (grounded open-palm strikes, 10-minute round, EBI OT, no points/judges): https://rollbook.app/blog/combat-jiu-jitsu-rules-explained/ ; https://jiujitsulegacy.com/bjj-lifestyle/combat-jiu-jitsu-rules/
- Futsal & beach soccer formats (futsal 5v5, 2 × 20 stopped clock, accumulated fouls; beach 5v5, 3 × 12, no offside, unlimited subs): https://www.etalenter.com/competitions/sports/association-football/ ; https://www.etalenter.com/competitions/sports/beach-soccer/ ; https://5asider.com/guides/five-a-side-vs-futsal
- Repo grounding: GAME_STATUS_AND_PHASES.md (mode statuses, grapple graph 11/28, mascot system, stabilization order), README.md (league constants, layer system), PLAN.md (open rules questions), ASSET_GAPS.md (missing venues: ring, pool, track), OPEN_SOURCE_SPORTS_SYSTEMS.md (GameplayFootball licence split — study/wrap decisions follow it).
- Named without a fetched page (standard, verifiable formats): WWE match types (Gauntlet, Iron Man, Last Man Standing, Royal Rumble, King/Queen of the Ring, steel cage), UFC round structure, IBJJF and ADCC points systems, Quintet's winner-stays 5v5 team grappling, IFAF/Olympic 5v5 flag football (LA28), FIFA Street's Last Man Standing and panna duel tradition, playground 21 / HORSE / King of the Court.
