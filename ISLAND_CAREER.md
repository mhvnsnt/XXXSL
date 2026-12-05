# THE ISLAND — XXXSL Career / Story Hub World

**Boss's directive (2026-12-04 14:43):** career/story mode shaped like WWE 2K's
"The Island" — a walkable world with **our** characters and models — but instead
of factions, the island's districts are **the sports**. You walk around, enter
each sport's area, and run your career there.

**Clean-room note:** the 2K mode is a *structural study only* — hub world,
district quest lines, a rep track, unlocks that travel. Every word, name,
place, model and texture in our island is ours or from our licensed/open
shelf. No 2K assets, files, or text.

---

## 1. The shape of it

One island. One girl (yours — a character package). You spawn at the plaza,
walk the roads, and each district is a sport with its own career chapter line.
Rep earned anywhere spends everywhere: a kit piece won on the football field
can be worn into the fight gym; a move unlocked in the dojo shows up in
Route Battle. The island is the career — the modes we already built are its
rooms.

```
                        N
        [ POOL COMPLEX ]        [ SOCCER PITCH ]
         swimming district       soccer district
                  \                  /
   [ FIGHT GYM ] —— [   CENTRAL PLAZA   ] —— [ FOOTBALL FIELD ]
    dojo district     locker-room spawn       Route Battle district
                  /                  \
      [ MASCOT ARENA ]        [ BASKETBALL COURTS ]
       mascot district          basketball district
```

Roads (Kenney City Kit, CC0) cross at the plaza. Every district gets a
street sign, a colored lot, and a gate zone: walk in, press the prompt,
you're in that sport's mode (or at its reserved lot while the mode is built).

## 2. Districts

| District | Sport | Mode it opens | Status today |
|---|---|---|---|
| Central Plaza | — | Spawn / locker room. Roster board, kit mirror, career save point | **Live in the slice** |
| Fight Gym & Dojo | Fighting / martial arts | 3D Fighter (title → select → fight) | **Live entry** |
| Football Field | American football | Team Route Battle (Alphas vs HellHounds) | **Live entry** |
| Mascot Arena | Mascot fights | Mascot Fight (Route Battle interruption scene) | **Live entry** |
| Basketball Courts | Basketball | 3v3/5v5 mode — not built yet | Stub lot, signed |
| Pool Complex | Swimming | Swim races on Bounded Buoyancy physics (proof scene exists) | Stub lot, signed |
| Soccer Pitch | Soccer | League soccer on the GameplayFootball study — not wired yet | Stub lot, signed |

Stub lots are honest: signage says the lot is reserved, and the career
chapters for those districts are written below but locked until the mode
lands. Nothing on the island pretends to be finished when it isn't.

## 3. Career structure (the Island's shape, our content)

**One career save** per player girl: `user://island_career.json` — rep,
chapter progress per district, unlocks, kit pieces, record (W/L per sport).

**Island Rep** is the spine track (the Island's rep idea, our numbers):
- +10 first time you walk into a district (discovery)
- Chapter matches pay out by result: win 40, draw 20, loss 10 — playing pays,
  winning pays more
- Rep tiers gate the island, not the girl: Tier 1 (0+) open districts ·
  Tier 2 (150+) night matches + plaza kit mirror · Tier 3 (400+) cross-sport
  challenge cards · Tier 4 (800+) the Grand Slam arc (§5)
- Rep never decays and is never spent — unlocks are earned at tiers, so a
  career only moves forward

**Chapter lines** — each district runs a 5-chapter line in the Island shape
(arrive → rival → test → setback → title shot), written for our roster:

- **Fight Gym — "Earn the Mat"**: spar a stock fighter → face a league girl
  (Mileena) → grapple-chain test (BJJ layer) → revenge match vs the girl who
  beat you → title shot vs Karlach, the gym's champion.
- **Football Field — "Route Runner"**: reps vs the Alphas secondary → first
  Route Battle start → the Karlach SLAM rematch (Match 1 history) → night
  game under Tier-2 lights → the Island Bowl vs the HellHounds' best 11.
- **Mascot Arena — "Crowd Pop"**: trigger your first mascot run-in → win a
  brawl → defend your mascot's pop on the road → mascot ladder → the
  Pumpkin-vs-Skeleton main event (Mythics vs HellHounds mascots).
- **Basketball Courts — "First Five"** *(locked until the mode lands)*:
  playground 1v1 → make the starting five → the Clamps test (defense
  chapter) → Boards war vs Brick → streetball final.
- **Pool Complex — "Lane 4"** *(locked)*: learn the water (buoyancy
  drills) → sprint heats → the current race (physics hazards) → medley
  relay with your team → the Island Swim Crown.
- **Soccer Pitch — "First Touch"** *(locked)*: keepy-uppy trials → small-
  sided games → the Separation chapter (getting open) → derby day → the
  Island Cup final.

**Rivals are our girls**, pulled from the character packages — the same
record that drives the roster menu, creation screen, and fights
(`league/data/character_packages.json`). A chapter never invents a
character; if she's on the island, she's in the registry.

## 4. How the island runs on the systems we already have

- **The girl** = one character package: identity, core stats, derived sport
  stats, moveset, morph dials, outfit slots. Creation-suite variants
  (custom girls) drop straight into a career — the package is the save's
  player record.
- **Stats** = the decided core (STATS_SYSTEM.md): THICCness / Mass,
  Truck / Power, Run / Speed, Shake / Agility, Catch / Grapple,
  Pitch / Strike, Stamina — and each district reads her through the
  **translation layer** (Part 5): the gym reads Pitch/Catch, the field
  reads Cannon/Separation/Wall/Bulldoze, the courts read
  Splash/Ankles/Clamps/Boards, the pool reads Stamina/Run, the pitch
  reads the soccer set. One body, every sport reads it its own way.
- **Growth**: chapter wins add small, bounded stat XP per district,
  capped by her **Potential** (the body-set ceiling from Part 3) — a
  career makes her better at what she does, never into someone else.
  Wear & Tear (Stamina model) carries *inside* a match day only; she
  heals at the plaza between days. No permanent injuries in v1.
- **Movesets** = the unified format (league/movesets): standing strikes
  from 3D Fighter, the BJJ grapple layer, wrestling situational slots —
  chapter rewards unlock slots (a diving move from the gym line equips
  everywhere the moveset travels).
- **The UNLEASHED meter** is the island's crowd energy: highlights in any
  district fill it; cashing it in is a per-mode boost, tuned per district
  through the translation layer.
- **Unlocks travel** (the Island rule): kit pieces, moves, entrances, and
  mascot skins earned in one district are usable in all of them. The
  plaza kit mirror is where you change looks between chapters.

## 5. The Grand Slam arc (Tier 4 endgame)

One chapter that walks the whole island: a title shot in **every**
district, back to back, in the order you choose — gym, field, arena,
courts, pool, pitch — ending at the plaza with the Island Crown ceremony.
It's the career's victory lap and its hardest card: Wear & Tear carries
across the whole arc, so the order you pick is a real decision. Locked
districts join the arc as their modes land; the arc ships with the three
live districts and grows.

## 6. The playable slice (what exists today)

`league/island/island.tscn` — the hub, expanded into the island:

- Walkable island (~240 m across) built from assets already in the
  project: Kenney City Kit roads and props (`assets/venue_kenney/`,
  CC0), ground/lighting in the hub's established style.
- You walk as **Laura Matsuda** (exported league model, UAL idle/walk
  clips on the shared skeleton — same wiring as the hub idles).
  Third-person follow camera. WASD / arrows / pad (the project's p1_*
  actions), Shift runs, **E** enters a gate.
- Gates **live** for Fight Gym (→ 3D Fighter title), Football Field
  (→ Team Route Battle), Mascot Arena (→ Mascot Fight). Plaza has the
  return door to the League Hub.
- Basketball, Pool, and Soccer are **marked, signed stub lots** —
  walking in tells you the lot is reserved; no fake modes behind them.
- Career save v1: discovery rep is real — first entry into each
  district pays +10 Island Rep, shown on the HUD, saved to
  `user://island_career.json`.
- **UI/HUD sources** (boss's rule — pulled, not hand-built): the HUD
  panel, prompt, and banner are styled on the fighter module's own UI
  (its Nunito font family and panel treatment from
  `modules/fighter3d/`), the district street signs are the Kenney kit's
  own road-sign props carrying Label3D text, and the layout language
  (bottom-center prompt, top-left status panel) follows the existing
  hub. New layout code only glues those pieces together.

Proof: `screenshots/island_spawn.png`, `island_gym.png`,
`island_basketball.png` (stub signage), `island_football.png`,
`island_entry_football.png` (the mode loaded from the gate), captured by
`tests/island_capture.tscn`.

## 7. Build order from here

1. **Slice** (this document's §6) — walk, three live gates, three
   signed lots, discovery rep.
2. **Chapter engine** — chapter state in the career save; chapter 1 of
   the gym and field lines playable end-to-end (win/loss writes back,
   rep pays out).
3. **Plaza services** — roster board (LeagueData on a board in-world),
   kit mirror (creation-suite variants), save-point polish.
4. **Districts as modes land** — basketball, swimming, soccer gates go
   live one by one; their chapter lines unlock with them.
5. **Grand Slam arc** once three+ districts run chapters.
