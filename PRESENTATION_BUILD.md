# PRESENTATION BUILD — setting up the team presentation system

Built 2026-12-03. This is the setup plan that turns TEAM_PRESENTATION.md
(the research: how real sports games show a whole team on screen) into
our build. Plain words. Everything here is built from public patterns,
official modding formats, and our own files — nothing from any game's
private files.

---

## STATUS UPDATE — 2026-12-04 (read this first; it corrects the plan below)

What changed since this plan was written on 2026-12-03:

- **The main team has a name and a locked logo.** The A-Team is now the
  **Atlanta Alphas** (boss's call, 2026-12-03). Logo APPROVED and locked:
  the mean gray wolf with all-white eyes and a foaming mouth, Greek
  Alpha underneath. "The A-Team" stays as the fan nickname; both chants
  live ("A-TEAM!" and "AL-PHAS!"). Checklist row 1 below is superseded.
- **More logos are DONE than the checklist below says.** Approved and
  locked primaries now: Atlanta Alphas, HellHounds (skeleton dog main;
  the throwback is an approved era alternate), Salem Witches
  (black/white/purple witch), Carolina Clothed's (Carolina
  blue/white/navy lady), Sleepy Hollow Mythics primary — plus Cutters,
  Portland Goths, Jersey Cheerleaders from before. 9 of 12 teams have
  approved alpha-cut logos (`logos/ALPHA_LOG.md`). Still missing: the 4
  franchise squads (Overwatch / DOA / Resident Evil / Fighting).
- **The Mythics mascot is SET.** The big pumpkin head is the main
  mascot — a headless figure (witch / headless-horseman style) HOLDING
  a big pumpkin head (boss, 2026-12-04). Other mythical beasts serve as
  era mascots/alternates (Scarecrow, Wraith, Banshee, Gargoyle, Black
  Shuck — briefed, generation queued behind the disk-quota fix).
- **The stats blocker is GONE.** The boss's 8 decisions in
  STATS_SYSTEM.md are DECIDED (2026-12-04, real-game basis): 0–100
  range, size sets physical ceilings, full stat card + position-weighted
  Overall, bounded growth toward a body-set Potential, Locker re-tune
  locked during a series, skills from role/archetype grown by reps,
  stamina ON (Wear & Tear model), one shared core across sports. The 36
  Match 1 stat lines are now CURRENT RATINGS, not provisional. Jersey
  numbers and team-ratings rollups are unblocked work, no longer
  waiting on a decision. The stat-NAMES ruling (basic names vs the
  street-flavor set — Freight/BOOM/Gas/Shake/Mitts/Wreck/Slam/Tank) is
  the boss's personal call and is still open.
- **Selene moved teams.** Selene (Underworld vampire) is on **The
  Cutters** (boss, 2026-12-04), not the HellHounds; her played Match 1
  appearance stays in the match history as provisional, and the
  HellHounds slot is open going forward.
- **Match 1 is PLAYED.** Atlanta Alphas vs HellHounds, 18 girls a side,
  is in `matches/match_001/`. The presentation app and roster table
  predate it — see the refresh note below.
- **Mascots are a game system now**, not just logo art: either side can
  trigger its mascot to run on and fight the other mascot mid-match
  (`MASCOT_FIGHT_SYSTEM.md`; built in the Godot game).
- **The presentation app's dataset is STALE and a refresh is owed.**
  The app (`league-team-presentation`) carries 146 roster rows; the
  master registry now holds **180 owned girls** plus the Match 1
  lineups. Refresh spec: rebuild the app's dataset from
  `MASTER_REGISTRY` + `roster.csv`/`roster.json` + `matches/match_001/`
  (Selene on the Cutters), and re-check every team's logo against the
  approved primaries listed above. Until that refresh lands, treat the
  registry files — not the app — as the source of truth.
- **Still genuinely open for the boss:** colors for the teams without
  set colors, short names for all 12 teams, home venue assignments,
  the Cutters' city (Cleveland / Cincinnati / Chicago shortlist), and
  the stat-names ruling above.

---

## THE BASE STACK — what we build on

Three layers, each one a thing that already exists and already works:

### 1. The data model — Football Simulator's official modding format
Football Simulator (our borrow-systems base) lets modders rebuild the
whole game from plain files in a folder: team pictures are **PNG**
images, rosters are **CSV** text tables, settings are **TXT** files.
That is the model we copy for our own league data:

- **One roster table** — `roster.csv` / `roster.json` (DONE, see below):
  one row per girl per team — team, name, status, basketball position,
  football position, dual-sport note, notes. This one table is the
  single source every screen reads from.
- **One logo picture per team** — PNG/WebP badges in `logos/`.
- **One colors line per team** — primary / secondary / accent, stored
  with the team's checklist below (and later in the table as columns).

### 2. The lobby / presentation pattern — open FiveM sports resources
The FiveM sports scripts modders can buy and read about in public
(**0R Soccer**, **HKN Football Club**, **DC Basketball**) all present
teams the same way, and that is the pattern our game copies:

- A **lobby / team-pick overlay** (a web-style NUI screen over the GTA
  world): pick a team, see the lobby fill with names, jersey numbers
  and team colors — 0R Soccer's public feature list is the template.
- **Saved teams with uniforms and numbers** — DC Basketball's pattern:
  coach + players + bot fill-ins, team uniforms, leagues, saved stats.
- A **cinematic intro + locker-room walk-out** — HKN's pattern:
  teleport the starters to one interior, line them up on spots, play
  the walk, move the camera. Theatre, not match code.
- A **scoreboard dressed in team colors**, fed by the same table.

### 3. Our own staged scenes — spots + one camera
From TEAM_PRESENTATION.md: a team on screen is either a **menu fed by
the table** (select screen, depth chart, intro graphic) or a **staged
scene with spot markers** (walkout line, huddle circle, squad-photo
rows, bench seats). We build the spot layouts once per venue and reuse
them for every team — the girls change, the spots don't.

**How it fits together:** the roster table feeds the team select
screen, the depth chart, and the walkout name graphic. The logos and
colors dress all three. The staged scenes only need the starter list
(read from the same table) plus the spot layouts. One table, three
screens, four scenes.

---

## DELIVERED WITH THIS PLAN — the roster table

- **`roster.csv`** and **`roster.json`** in the project root, generated
  from TEAMS_FULL_ROSTERS.md on 2026-12-03.
- **146 rows:** 8 roster teams × 18 slots = 144, plus Carolina
  Clothed's 2 spare pool girls (her pool is 20).
- **87 named girls** — 66 OWNED, 20 IN FLIGHT (download run named in
  each row's notes), 1 QUEUED (Zero Gravity Alien, RenderHub queue).
- **59 GAP rows** — each keeps the needed body type / look in its
  notes field, so the table doubles as the hunt list.
- Columns: team, girl, status, basketball_position, football_position,
  dual_sport_note, notes.
- Still to add to the table later: jersey numbers, stat blocks,
  portrait paths (see Step 1 needs).

---

## THE BUILD ORDER — five steps, cheapest first

### Step 1 — Roster table + menu screens (team select, depth chart, lobby)
The menus come first because they eat only data and pictures — no
finished 3D models needed.
**Needs:**
- ✅ Roster table — DONE (`roster.csv` / `roster.json`, this delivery).
- Logo files from `logos/` — 4 of 12 teams DONE (Jersey Cheerleaders,
  Cutters, Portland Goths, HellHounds); the rest generate the same way
  once names/colors are set (see per-team checklist).
- Team colors per team — set for Cutters, Goths, Jersey Cheerleaders;
  OPEN for the other 9 (boss picks; franchise squads can take their
  games' signature colors).
- Short names (3–4 letters) per team — ALL OPEN (boss decisions, made
  with the logos; scoreboards and the table key off these).
- Jersey numbers for every girl — OPEN paperwork; assigned when the
  stat sheets are filled in, starters get the classic numbers first.
- **Stat sheets — UNBLOCKED 2026-12-04:** the boss's 8 decisions in
  STATS_SYSTEM.md are DECIDED (see the status update at the top). The
  36 Match 1 sheets exist as current ratings; filling the remaining
  sheets, jersey numbers, and the team-ratings rollups (average of
  starters, like 2K's lineup screen) is open WORK now, not a decision.
- Minikit pictures (small flat jersey icons for the select screen) —
  fall out of the kit work in Step 2 for free.

### Step 2 — Squad-photo renders in Blender
One scene, every girl on her own spot, two rows (tall at the back —
height scale does this for free), team kit on, one camera. Our gallery
pipeline already renders one girl at a time; this is the same thing
with 12–18 girls placed at once. Doubles as the portrait source: crop
headshots from the same renders for the Step 1 cards.
**Needs:**
- Finished models in team kit — girls land team by team (Perfect Base
  Rule: verified against source before extras go on).
- **Colorways from UNIFORMS_AND_FIT.md** — every team gets Home /
  Away / Alternate from its team colors; workflow = fitted base kit →
  recolor copies per team (texture work only) → logo + number decals →
  filed under `uniforms/<team>/home|away|alt` for all 4 body types.
  Cutters, Goths and Jersey Cheerleaders roll first (colors set); the
  base white kit is built first either way, so no time is lost.
- A two-row spot layout per team photo (simple coordinate list).
- Interim portraits: crop the 272 extracted maker previews already on
  disk for girls who have them.

### Step 3 — FiveM walkout scene (starting-lineup intro)
Teleport the starters to one interior/court, line them on formation
spots, walk/idle animations, one sliding camera, name graphic laid
over (number + name + position + team logo — read straight from the
roster table).
**Needs:**
- A home venue per team (venues are IN FLIGHT — Sketchfab/CGTrader run
  + rooftop court MLO; no team has a home ASSIGNED yet — see checklist).
- Formation spot layouts per venue: basketball 5 court spots, football
  11 field line — drawn once the first venue lands and is measured.
- Walk/idle clips picked from owned mocap (Anderson Rohr packs) + stock
  GTA idles — inventory and pick list still to write.
- Intro lines: one name-call + one hype line per girl (writing, from
  the roster table's names).

### Step 4 — Bench cutaways
Bench girls seated on a bench prop at fixed seat spots beside the
court/field, looping idle/reaction animations; the "cut" is a preset
camera angle.
**Needs:** bench list per team (already in the roster table), a bench
prop + seat spots per venue, 2–3 reaction idles picked from owned
packs, camera angles saved per venue.

### Step 5 — Huddle cinematic
Same staged scene as the walkout, spots in a circle, captain in the
middle (Rosa, Karlach, and each team's named captain), pump-up idles,
one orbit camera, then the break.
**Needs:** circle spot layout per venue, captain flag per team (in the
roster notes), celebration/pump-up clips picked from owned mocap.

---

## PER-TEAM SETUP CHECKLIST

Status key: ✅ DONE · 🔓 OPEN (boss decision) · 🛠 OPEN (work) ·
⏳ IN FLIGHT. "Roster" = her rows in roster.csv.

### 1. Main League A-Team
| Item | State |
|---|---|
| Name | 🔓 OPEN — no name yet (boss to name) |
| Short name | 🔓 OPEN — waits on the name |
| Colors | 🔓 OPEN |
| Logo | 🛠 OPEN — generated once name + colors are set |
| Mascot | 🔓 OPEN |
| Home venue | 🛠 OPEN — venue in flight, none assigned |
| Roster | 8 of 18 named (10 GAP — filled by builds: Fitness 01/02, Tennis first) |

### 2. The HellHounds
| Item | State |
|---|---|
| Name | ✅ DONE |
| Short name | 🔓 OPEN |
| Colors | 🔓 OPEN — the logo art runs hellfire red / black / bone white, but the boss hasn't set team colors |
| Logo | ✅ DONE — `logos/media-generation-logo-hellhounds-0-3b00f975-9ba8-4818-9e28-8bf18d2a5987.webp` |
| Mascot | 🛠 OPEN — demon hound exists as logo art only; no mascot pick/model |
| Home venue | 🛠 OPEN — none assigned |
| Roster | 12 of 18 named (2 OWNED, 10 IN FLIGHT, 6 GAP) |

### 3. Sleepy Hollow Mythics
| Item | State |
|---|---|
| Name | ✅ DONE — Sleepy Hollow Mythics (New York, boss picked 2026-12-03) |
| Short name | 🔓 OPEN |
| Colors | 🔓 OPEN |
| Logo | 🛠 OPEN — not generated yet |
| Mascot | 🔓 OPEN — headless horseman is the town theme; not yet set as mascot |
| Home venue | 🛠 OPEN — none assigned |
| Roster | 10 of 18 named (3 OWNED, 6 IN FLIGHT, 1 QUEUED, 8 GAP — the 14 Mythical hunt finds fill most gaps once downloaded) |

### 4. Carolina Clothed's
| Item | State |
|---|---|
| Name | ✅ DONE |
| Short name | 🔓 OPEN |
| Colors | 🔓 OPEN |
| Logo | 🛠 OPEN — not generated yet |
| Mascot | 🔓 OPEN |
| Home venue | 🛠 OPEN — none assigned |
| Roster | ✅ COMPLETE — 20 of 20 OWNED (18 slots + 2 spare) |

### 5. Overwatch Squad
| Item | State |
|---|---|
| Name | ✅ DONE |
| Short name | 🔓 OPEN |
| Colors | 🔓 OPEN — can take the game's signature colors |
| Logo | 🛠 OPEN — not generated yet (must be our own badge, not the game's) |
| Mascot | 🔓 OPEN |
| Home venue | 🛠 OPEN — none assigned |
| Roster | 11 of 18 named (9 OWNED, 2 IN FLIGHT, 7 GAP) |

### 6. Dead or Alive Squad
| Item | State |
|---|---|
| Name | ✅ DONE |
| Short name | 🔓 OPEN |
| Colors | 🔓 OPEN — can take the game's signature colors |
| Logo | 🛠 OPEN — not generated yet (our own badge) |
| Mascot | 🔓 OPEN |
| Home venue | 🛠 OPEN — none assigned |
| Roster | 9 of 18 named (9 OWNED, 9 GAP) |

### 7. Resident Evil Squad
| Item | State |
|---|---|
| Name | ✅ DONE |
| Short name | 🔓 OPEN |
| Colors | 🔓 OPEN — can take the game's signature colors |
| Logo | 🛠 OPEN — not generated yet (our own badge) |
| Mascot | 🔓 OPEN |
| Home venue | 🛠 OPEN — none assigned |
| Roster | 5 of 18 named (4 OWNED, 1 IN FLIGHT, 13 GAP — thinnest team) |

### 8. Fighting-Game Squad
| Item | State |
|---|---|
| Name | ✅ DONE |
| Short name | 🔓 OPEN |
| Colors | 🔓 OPEN — can take signature colors |
| Logo | 🛠 OPEN — not generated yet (our own badge) |
| Mascot | 🔓 OPEN |
| Home venue | 🛠 OPEN — none assigned |
| Roster | 12 of 18 named (11 OWNED, 1 IN FLIGHT, 6 GAP; basketball 12 already full) |

### 9. The Cutters
| Item | State |
|---|---|
| Name | ✅ DONE (team name) — 🔓 city OPEN: boss wants an alliteration (Cleveland / Cincinnati / Chicago Cutters offered) |
| Short name | 🔓 OPEN |
| Colors | ✅ DONE — black, red, and white |
| Logo | ✅ DONE — `logos/media-generation-logo-cutters-0-218b5569-95c5-4f38-ab46-4240df246ae0.webp` |
| Mascot | 🔓 OPEN |
| Home venue | 🛠 OPEN — none assigned |
| Roster | 🛠 NOT STARTED — 12 hunt finds (VISUAL_HUNT_ALT_TEAMS.md) not yet rostered; no rows in roster.csv yet |

### 10. Portland Goths
| Item | State |
|---|---|
| Name | ✅ DONE — Portland Goths |
| Short name | 🔓 OPEN |
| Colors | ✅ DONE — black and grey, with pastel purple |
| Logo | ✅ DONE — `logos/media-generation-logo-portland-goths-0-fc93420a-03cb-4907-86bb-ece68973537e.webp` |
| Mascot | 🔓 OPEN |
| Home venue | 🛠 OPEN — none assigned |
| Roster | 🛠 NOT STARTED — 14 hunt finds not yet rostered; no rows in roster.csv yet |

### 11. Salem Witches
| Item | State |
|---|---|
| Name | ✅ DONE — Salem Witches (Salem, Massachusetts) |
| Short name | 🔓 OPEN |
| Colors | 🔓 OPEN |
| Logo | 🛠 OPEN — not generated yet |
| Mascot | 🔓 OPEN |
| Home venue | 🛠 OPEN — none assigned |
| Roster | 🛠 FORMING — first members named (Morwenna, NOCTHERIA, Shadowheart) + 14 hunt finds; no full roster yet, no rows in roster.csv yet |

### 12. Jersey Cheerleaders
| Item | State |
|---|---|
| Name | ✅ DONE — Jersey Cheerleaders (boss set 2026-12-03) |
| Short name | 🔓 OPEN |
| Colors | ✅ DONE — Barbie pastel pink, white, and hot pink |
| Logo | ✅ DONE — `logos/media-generation-logo-jersey-cheerleaders-0-d7a40305-ee59-4af3-9124-5188573f6635.webp` |
| Mascot | ✅ DONE as words + logo art — pink devil with black horns, Looney-Tunes style (3D model still to hunt for scenes) |
| Home venue | 🛠 OPEN — none assigned |
| Roster | 🛠 NOT STARTED — no rows in roster.csv yet |

---

## CHECKLIST TOTALS (12 teams)

- **Names:** 11 of 12 set — only the main A-team is unnamed; the
  Cutters' city is also open.
- **Short names:** 0 of 12 — all open (boss decisions, made with logos).
- **Colors:** 3 of 12 set (Cutters, Portland Goths, Jersey
  Cheerleaders).
- **Logos:** 4 of 12 done (HellHounds, Cutters, Portland Goths, Jersey
  Cheerleaders) — all in `logos/`.
- **Mascots:** 1 of 12 set (Jersey's pink devil, words + logo art).
- **Home venues:** 0 of 12 assigned — venues are in flight; assignment
  is one line per team in TEAMS.md once they land.
- **Rosters in the table:** 8 of 12 teams (the 4 newest teams —
  Cutters, Goths, Salem Witches, Jersey Cheerleaders — get rows as
  their girls land and are assigned spots).

## WHAT UNBLOCKS WHAT (for the boss) — updated 2026-12-04
1. ~~Name the A-team~~ DONE (Atlanta Alphas, logo locked). **Pick the
   Cutters' city** → their short name can be made.
2. ~~Answer the 8 stats decisions~~ DONE 2026-12-04 → stat sheets,
   jersey numbers, and rollups are work items now. The remaining boss
   call in this area is the **stat-names ruling** (basic vs street
   flavor).
3. **Pick colors for the teams still without set colors** → their
   colorways (Step 2) can be finished. (Franchise-squad logos are the
   only logos still missing.)
4. **Venues landing** → home assignments, then spot layouts for
   Steps 3–5.
