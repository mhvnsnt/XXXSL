# TEAM PRESENTATION — how real sports games put the whole team on screen at once, and what we are missing

Written 2026-12-03. Sources: PUBLIC pages and MODDING COMMUNITIES only —
Football Simulator's own Steam page and Steam community modding answers,
FIFA/FC modding community guides (FIFA Editor Tool kit/logo file guides),
NBA 2K and Madden community screens and forums, FiveM script stores and the
Cfx forum (0R Soccer, HKN Football Club, DC Basketball), a Unity
character-select tutorial, and a broadcast lineup-graphics guide
(ScoreCastr). Nothing here comes from any game's private files or code —
every pattern below is described in public by the people who mod or build
these games. Plain words all the way through.

---

## PART 1 — THE STANDARD WAYS A SPORTS GAME SHOWS A FULL TEAM

There are really only seven tricks, and every sports game mixes and matches
them. The big secret is simple: **the "whole team on screen" moment is
almost never the live match.** It is a separate, staged scene or a flat
menu screen, built just for showing the team off.

### 1. The team select screen (menus)
- **What you see:** a list or grid of teams. Each team is one card: logo,
  team name, a few team ratings, and small pictures of the home and away
  jerseys. FIFA's select screen shows the crest, attack/midfield/defense
  ratings, and kit thumbnails side by side. Pick a team, the card flips to
  its players.
- **How it is built:** this is NOT 3D. It is a flat menu fed by a data
  table — one row per team (name, logo picture, colors, ratings) and one
  row per player. The FIFA modding community's whole workflow proves it:
  a custom team = a database row + a logo image file + kit texture files
  with the team's ID in the name. Change the files, the screen changes.
  Football Simulator (our borrow-systems reference) does the same thing in
  the open: its teams, rosters and jerseys are plain **PNG pictures, CSV
  and TXT text files** sitting in the game folder, and the devs say on
  Steam you can edit them to build a whole new set of teams — even the
  game's own logo and loading screens are just picture files.
- **Data it eats:** team name, short name, logo image, 2–3 colors, team
  ratings, one small kit picture per kit (FIFA modders call these
  "minikits" — a tiny flat jersey icon used in menus, separate from the
  real 3D jersey texture).

### 2. The roster / depth-chart screen (menus)
- **What you see:** the whole squad as a table or as player cards.
  NBA 2K's Edit Lineups screen is the cleanest example: the starting five
  as big cards in a top row, the bench as cards in a row under them, each
  card showing the player's picture, position and overall rating — and a
  team overall + team attribute bars (shooting, defense, rebounding…)
  worked out live from whoever is on the cards. Madden's depth chart is
  the football twin: a plain table, positions down the side, starter
  first, then 2nd and 3rd string, with the ratings that matter for that
  position shown next to each name.
- **How it is built:** again a menu over a data table. One row per girl:
  name, position, starter-or-bench, jersey number, stat block, portrait
  picture. The screen just sorts the rows (starters first, by position)
  and draws cards. Team ratings are a rollup — an average of the
  starters' numbers, worked out by formula, not typed in.
- **Data it eats:** per girl — name, position(s) for each sport, jersey
  number, a portrait/headshot picture, her stat block. Per team — the
  rollup formula and the team's colors/logo to dress the screen.

### 3. The starting-lineup intro / walkout (staged 3D scene)
- **What you see:** before the match, the starters come out of a tunnel
  or locker room in a line, or stand in a row while the camera slides
  past them and a graphic names each one. This is the "all 11 on screen"
  shot everybody remembers.
- **How it is built:** ONE scene, loaded once, with ONLY the starters in
  it. Each girl is placed on a fixed spot — a row of invisible markers on
  the ground (formation spots). She plays an idle or walk animation. One
  camera path (a slow slide or orbit) does all the work; the names come
  from a broadcast-style graphic laid over the picture (the broadcast
  guides, e.g. ScoreCastr's, show the graphic is just a table: number,
  name, position, next to the team logo). The FiveM world already sells
  this exact trick: HKN Football Club advertises a "cinematic match
  intro, synced for every player" plus a "locker room team talk and
  walk-out" — in GTA terms that means: teleport the players to one
  interior, line them up, play the walk animation, move the camera.
  No match code is running yet; it is theatre.
- **Data it eats:** the starter list in order, one spot marker per
  position, a walk/idle animation per girl, the intro graphic (logo +
  names), and music/announcer lines if you want them.

### 4. The pre-game huddle / team-talk cinematic (staged 3D scene)
- **What you see:** the team in a circle or packed shoulder-to-shoulder,
  captain in the middle, camera circling, then they break and run out.
- **How it is built:** same staged scene as the walkout, different spots:
  the formation spots are a circle instead of a line, everyone plays a
  pump-up idle, one orbit camera. HKN's "locker room team talk" is this
  scene indoors. Street League Football's own presentation leans on the
  same idea at small scale — its modes are built around short staged
  moments (the rep setup, the celebration you picked in the Locker)
  rather than long cinematics.
- **Data it eats:** the circle spot layout, idle/celebration animations,
  the captain flagged (she stands in the middle — for us: Rosa, Karlach).

### 5. The squad photo / team pose screen (staged 3D scene or render)
- **What you see:** the whole team posed together like a yearbook photo —
  two rows, tall girls at the back, captain front and centre, everyone in
  the team kit. Games do this as a photo mode or a posed menu backdrop;
  fighting and character games do the same thing on the select screen.
- **How it is built:** the Unity character-select pattern, scaled up:
  **put every model in ONE scene at once, each standing on her own spot
  (a pedestal or floor marker), all loaded at the same time**, then point
  one camera at them. The well-known Unity tutorial version places all
  the characters in the selection scene in a row and just moves the
  camera (or a highlight) from one to the next — the models are all
  really there, standing in a line, the whole time. For a squad photo you
  skip the cycling: two rows of spots, tallest at the back (height scale
  does this for free in our system), one still camera, done. For us this
  can also be a Blender render — our gallery pipeline already renders one
  girl at a time; a team photo is the same thing with 12–18 girls placed
  in one scene.
- **Data it eats:** every girl's finished model in her team kit, a
  two-row spot layout, the team colors/backdrop, one camera.

### 6. Bench cutaways (live match, cheap version)
- **What you see:** during the game, the camera cuts for two seconds to
  the bench — the subs sitting in a row, reacting. Broadcast presentation
  in NBA 2K / Madden style games lives on these little cuts.
- **How it is built:** the bench girls are not simulated — they are
  loaded, seated on a bench prop at fixed spots beside the court/field,
  playing looping idle/reaction animations. The "cutaway" is just the
  broadcast camera jumping to a pre-set bench camera angle for a moment.
  In FiveM terms: spawn the bench girls as seated peds on the bench
  spots, set a camera, done. The expensive part is never the bench — it
  is having the finished models at all.
- **Data it eats:** bench list, a bench prop + seat spots, 2–3 reaction
  idles, camera angles.

### 7. The lobby / team-pick screen (the FiveM way)
- **What you see:** in GTA/FiveM sports scripts, the "team screen" is a
  web-style overlay (NUI): pick Team A or Team B, see the lobby fill up
  with names and jersey numbers, team colors on the scoreboard. 0R
  Soccer's public feature list is the template: a lobby with invites,
  jersey numbers per player, team colours, a stadium scoreboard, and a
  leaderboard over the recorded stats. DC Basketball (Cfx forum) does the
  same for basketball: saved teams (coach + players + bot fill-ins), team
  uniforms, leagues and saved stats.
- **How it is built:** a small database table (teams, players, numbers,
  colors) + an HTML overlay screen + the scoreboard graphic. The 3D world
  only gets involved when the match starts.
- **Data it eats:** exactly our roster file, turned into a table: team,
  name, number, position, colors, logo.

**The pattern across all seven:** the team is shown from a **table**
(menus, graphics) or from a **staged scene with spot markers** (walkout,
huddle, photo, bench). Nobody shows a team by running the match engine
and hoping the camera finds everyone. If we have the table and the spot
layouts, we can do every one of these.

---

## PART 2 — THE DATA EACH TEAM NEEDS (the full shopping list)

Per team:
1. **Name + short name** (short name goes on scoreboards and crests).
2. **Logo / crest image** — one clean badge picture (PNG). Every menu,
   graphic and jersey chest needs it. FIFA's files show it is a separate
   small image, used everywhere.
3. **Team colors** — primary, secondary, accent (Football Simulator's
   roster files literally store colors as hex codes, and the crest is
   drawn from them).
4. **Jersey kit, per sport** — basketball jersey + shorts; football
   jersey (+ pads/helmet look). Home colors at minimum, away colors as
   the second set. Plus the **minikit**: one small flat picture of each
   jersey for menu screens.
5. **Roster table** — every girl: name, position(s) in both sports,
   starter/bench, **jersey number**, portrait picture, stat block.
6. **Team ratings rollup** — team overall + a few team bars, worked out
   from the starters' stats by formula.
7. **Mascot** — a character (3D model for scenes, or at least a picture
   for graphics).
8. **Home venue** — one court/field assigned as "home", dressed in team
   colors if the venue allows it.
9. **Presentation set** — formation spot layouts (line, circle, photo
   rows, bench seats) per sport, intro graphic layout, walk/idle
   animations, announcer/intro lines.

Per girl (feeds the roster table):
- finished model in the team kit, portrait/headshot render in kit,
  jersey number, stat block filled in, position(s).

---

## PART 3 — WHAT WE HAVE, WHAT IS COMING, WHAT IS MISSING

### We HAVE
- ✅ **Roster tables in words** — TEAMS_FULL_ROSTERS.md: all 8 league
  teams with starters + bench in both sports (87 of 144 slots named).
- ✅ **Stats system draft** — STATS_SYSTEM.md: the full template, the
  derivation rules, and 3 worked examples (Rosa, Brick, Karlach).
- ✅ **Showcase order rule** — DISPLAY_AND_DEFAULTS.md (uniform first,
  then bikini default, nude, clothed) — that is a presentation rule
  already decided.
- ✅ **Some colors** — Cutters (black/red/white), Goths (black/grey/
  pastel purple), Jersey Cheerleaders (Barbie pastel pink/white/hot
  pink).
- ✅ **One mascot, in words** — Jersey Cheerleaders' pink devil with
  black horns, Looney-Tunes style (described in TEAMS.md; no picture or
  model yet).
- ✅ **Generic kits on disk (landed, not yet filed)** — one basketball
  jersey pack (Male & Female Basketball Jersey Pack, six-jerseypack),
  2 cheerleader outfits, 2 coach tracksuits, Weazel News clothing — all
  in the browser-downloads folder from the roles batch. These are
  league-generic, not per-team.
- ✅ **Individual renders** — renders/gallery/ has clean single-girl
  renders for ~17 girls, and renders/all_previews/ holds 272 maker
  preview pictures — raw material for portraits, not yet a portrait set.
- ✅ **Team names for most teams** — HellHounds, Sleepy Hollow Mythics,
  Carolina Clothed's, Salem Witches, Jersey Cheerleaders, Cutters,
  Goths, + the 4 franchise squads.

### IN FLIGHT (already coming, no new work needed)
- ⏳ **Venues** — Sketchfab/CGTrader run has the basketball stadiums,
  courts and the $0 football stadium; the GTA batch has the rooftop
  court MLO. No home venue is ASSIGNED to any team yet (see checklist).
- ⏳ **Roster girls** — 59 GAP slots are being filled by the running
  hunts and download runs.

### WE ARE MISSING — the checklist

**Identity (per team)**
- [ ] **A logo/crest for EVERY team (10+ teams, zero logos today).**
  Source: **MAKE** — draw/generate one badge per team from its name +
  colors + mascot (image generation, simple bold badge shapes). No hunt
  needed; logos must be original anyway (a hunted logo would be someone
  else's team).
- [ ] **Colors for the teams that have none:** Atlanta Alphas, HellHounds,
  Sleepy Hollow Mythics, Salem Witches, Carolina Clothed's, and the
  Overwatch / DOA / Resident Evil / Fighting squads.
  Source: **MAKE (a decision, not an asset)** — pick 3 colors per team;
  franchise squads can take their games' signature colors.
- [x] **Main team name:** the **Atlanta Alphas** (boss, 2026-12-03).
  Still open: the Cutters have no city (boss wants an alliteration).
  Source: **MAKE (boss decision).**
- [ ] **Short names / abbreviations** for every team (scoreboard use —
  Football Simulator and FIFA both key everything off these).
  Source: **MAKE** — 3–4 letters per team, decided with the logos.
- [ ] **Mascots for every team except Jersey Cheerleaders** — and the
  Jersey pink devil exists only as words: it needs a picture (for
  graphics) and ideally a model (for scenes).
  Source: **MAKE the picture** with the logos; **HUNT FREE** for a
  cartoon-devil-style 3D model for Jersey; other teams' mascots can
  start as logo art only (real teams' mascots are mostly a picture
  until someone builds the suit).

**Kits**
- [ ] **Per-team jersey designs.** Today: one generic basketball jersey
  pack for the whole league. Real games give EVERY team its own kit —
  that is what makes a team photo read as two teams.
  Source: **MOD from owned assets** — recolor/retexture copies of the
  owned basketball jersey pack per team (team colors + logo on the
  chest + number on the back, texture work on copies per the Perfect
  Base Rule). One template, 10 colorways.
- [ ] **Football kits.** No female football kit (jersey + pads/helmet
  look) is owned at all — the standing gap from MORE_FREE_STUFF.md
  (no legit free one found yet).
  Source: **HUNT FREE** (keep looking) with a **MOD fallback**: build
  the look from GTA clothing components + a helmet prop on copies.
- [ ] **Minikit pictures** (small flat jersey icons for menus).
  Source: **MAKE** — render or draw each finished kit design once,
  front view, flat. Falls out of the kit work for free.
- [ ] **Jersey numbers for every girl.** No roster line in the repo
  carries a number yet, and every screen in Part 1 wants one.
  Source: **MAKE (paperwork)** — assign numbers when the stat sheets
  are filled in; starters get the classic numbers first.

**Roster data**
- [ ] **Stat sheets for the other ~140 girls.** STATS_SYSTEM.md has the
  template and 3 examples; nobody else's block is filled in.
  Source: **MAKE** — fill from body type + dials by the doc's rules,
  after the boss answers its 8 open decisions.
- [ ] **Team ratings rollups** (team overall + bars for the select
  screen). Source: **MAKE** — a formula over the starters' sheets
  (average, like 2K's lineup screen). Needs the stat sheets first.
- [ ] **Portrait set.** No uniform headshots exist — the gallery renders
  are full-body, mixed backgrounds, ~17 girls only.
  Source: **MAKE from owned pipeline** — one headshot render per girl,
  same camera/background, in her team kit, as each girl's build passes
  the Perfect Base check. Interim: crop the extracted maker previews
  (272 on disk) for the girls who have them.
- [ ] **The roster as a machine-readable table** (CSV/JSON). The
  rosters exist as prose; Football Simulator's lesson is that menus eat
  plain text tables (its teams are CSV/TXT files).
  Source: **MAKE** — one CSV per team generated from
  TEAMS_FULL_ROSTERS.md once numbers/stats land. This one file feeds
  the team select, the depth chart, and the intro graphic all at once.

**Presentation scenes (the staged stuff)**
- [ ] **A presentation plan / scene design of our own** — this file is
  the research; the build plan (which of the 7 tricks we do first, in
  FiveM) is not written yet. Recommended order, cheapest first:
  (1) roster CSV + menu screens, (2) squad-photo renders in Blender,
  (3) FiveM walkout scene (spots + camera), (4) bench cutaways,
  (5) huddle cinematic.
  Source: **MAKE** — write it as PRESENTATION_PLAN.md when the boss
  picks the order.
- [ ] **Formation spot layouts** — the marker maps: basketball 5 (court
  spots), football 11 (field line), photo two-row, huddle circle, bench
  seats. Nobody has drawn these for our venues.
  Source: **MAKE** — simple coordinate lists per venue, made when the
  first venue lands and is measured.
- [ ] **Walkout / huddle / bench animations inventoried.** We own big
  mocap packs (Anderson Rohr) and GTA's own animation library, but no
  one has picked which clips play in the intro, huddle and bench scenes.
  Source: **MOD from owned assets** — pick and list clips from owned
  packs + stock GTA idles; no hunt needed for v1.
- [ ] **Intro / announcer lines.** SLF's Boombox (1,000+ announcer
  lines) is the model; we have zero lines written.
  Source: **MAKE** — write a name-call line + one hype line per girl
  (roster table has the names; this is writing, not hunting).
- [ ] **Home venue assignment per team.** Venues are in flight; no team
  has a "home" yet, and venue dressing (colors/banners) is unplanned.
  Source: **MAKE (decision)** once venues land — one line per team in
  TEAMS.md.

---

## SOURCES (all public, read 2026-12-03)
- Football Simulator — Steam store page + Steam community modding
  discussion (devs: teams/rosters/jerseys are editable PNG/CSV/TXT
  files; "in-depth modding system for rosters, jerseys, teams, players").
- FIFA Editor Tool FC 26 kit/logo file guide (oreateai resources) —
  kits stored per team ID, home/away/GK variants, minikits as separate
  2D menu icons in the UI folders.
- NBA 2K MyTEAM Edit Lineups screens (community posts) — starters row,
  bench row, team overall + attribute bars rolled up from the cards.
- Madden depth-chart discussion (EA forums) — position tables ordered
  by depth, position-relevant ratings first.
- FiveM: 0R Soccer (rpscripts) — lobby, jersey numbers, team colours,
  stadium scoreboard, stats leaderboard; HKN Football Club (Tebex) —
  cinematic match intro, locker-room team talk and walk-out, kit
  studio, upload-your-own logos; DC Basketball (Cfx forum) — saved
  teams, uniforms, leagues, saved stats, bot fill-ins.
- Unity character-selection tutorial (gamedevtraum) — all characters
  placed in one scene, selection cycles a camera/highlight across them.
- ScoreCastr lineup-graphics guide — the broadcast starting-lineup
  graphic is a table (number, name, position) plus the team logo.
- SLF_STUDY.md (our own study) — Locker build screen, Boombox
  announcer, rep-based mode presentation.
