# CREATION SUITE — XXXSL Character Creation System

Boss's design principle, built as ordered: **ratings, movesets, creation, and the
roster menu are ONE system.** A single character package per girl drives the
roster menu, the creation screen, and the fights — the way the Bannon repo's 2K
study files do it (caw2k26: part categories + body-morph regions; moveset2k:
situational slots; STATS_SYSTEM.md: the shared 8-stat core + per-sport derived
stats).

Everything on this screen is pulled from game sources already on hand and mixed
into one base (boss's ready-made rule). Hand-built code covers only the true
gaps. Per-piece sources are listed in Part 5.

---

## Part 1 — The character package (one record per girl)

File: `builds/siren_league_game/league/data/character_packages.json`
Built by: `builds/siren_league_game/league/creation/build_packages.py`
(one package per exported girl — 16 today; regenerated from the live sources
every run, never hand-edited).

Each package carries:

- **identity** — id, display name, team (from the 3D Fighter character files /
  league lineups), archetype, description, placeholder color (drives the
  portrait tile tint, same as the source select screen).
- **model** — GLB path, portrait path, source manifest facts (bones mapped,
  shape keys carried vs in source).
- **core stats** — her line from `league/data/stats.json` (the 8 shared core
  stats from STATS_SYSTEM.md, flavor/plain display names).
- **derived stats** — computed per sport from the core line using the
  STATS_SYSTEM Part 5 translation tables (basketball / football / soccer /
  fighting, incl. the fighting health bridge 850 + Mass × 2.5).
- **moveset** — her 3D Fighter character file's move list + the shared grapple
  graph reference (`grapple_graph.json`: positions/transitions she can use).
- **morphs** — summary of her own shape keys in her GLB, grouped into the CAW
  region checklist (Part 3), plus the curated slider map
  (`league/data/morph_map.json`) the creation screen actually wires.
- **outfit slots** — default (as exported) + sports_kit / bikini / nude as
  planned layers per the league display rules.

`LeagueData` (`league/league_data.gd`) loads the packages next to the roster
(146), teams (9) and stat lines (36). The roster menu, this creation screen,
and the fight scenes all read the same package — change a girl in one place
and every screen sees it.

**Add-only law:** creation saves NEVER rewrite the shipped roster/stats.
Custom work lands in three side files only, loaded quietly on top:

- `league/data/custom_variants.json` — saved morph/stat variants (new records,
  originals untouched)
- `league/data/custom_teams.json` — custom teams from the team builder
- `league/data/custom_roster_overrides.json` — roster-editor team moves

Delete a custom file and the game is back to the shipped state.

## Part 2 — The creation screen (what's wired)

Scene: `league/creation/creation.tscn` (generated — do not hand-edit; re-run
the fork tool). Script: `league/creation/creation.gd`.
Fork tool: `league/creation/fork_select_scene.py`.
Reached from the league hub; Esc returns to the hub.

- **Pick a girl** — portrait grid (all 16 exported girls), arrow keys / stick
  or click. Focus = edit target, same flow as the source select screen.
- **Preview stage** — her real GLB on the source stage (spot key light, blue
  rim light, metallic floor disc, turntable, FOV 32 camera). Models load
  through the import cache when present and fall back to a runtime GLB load
  when the cache is missing, so the screen works on this VM today.
- **Info panel** — name, archetype, team, her real description, Power / Speed
  bars from her core line (÷100), Health bar from her fight health (or the
  derived health pool), and her special-moves list from her package.
- **Morph tab** — sliders grouped by body region, wired to her OWN blend
  shapes across every mesh that carries the dial name. Values apply live in
  the viewport. Girls with no dials in their GLB get an honest note naming
  the donor route and her source-key count instead of fake sliders.
- **Stats tab** — SpinBox editors (0–100, the decided rules) over her core
  stat line.
- **Save variant** (on both Morph and Stats tabs) — writes a custom variant
  record (base girl + dial values and/or stat edits) to
  `custom_variants.json`. Add-only.
- **Build Team tab** — pool list ⇄ squad list with Add/Remove; name the team;
  saves to `custom_teams.json`; the team joins the league's team list on next
  boot (custom teams merge into `LeagueData` teams).
- **Roster tab** — one row per girl on the 146-girl roster: name, football
  position, and a per-row team dropdown. Changing a team writes a roster
  override; `LeagueData` rebuilds team lists honoring overrides.

Proof: `builds/siren_league_game/screenshots/creation_morph_before.png`,
`creation_morph_after.png` (Esau: Boob Size / Butt Size / Thigh Definition
0 → 1.0, her own dials), `creation_team_builder.png`,
`creation_roster_editor.png`. Captured by `tests/creation_capture.tscn`,
which also exercised the real variant + team save paths (PROOF entries,
stripped back out after the run).

## Part 3 — Morphing, source-first (MORPH_STANDARD.md)

Dials come from each model's OWN shape keys. Nothing is invented. The full
per-mesh inventory is in `league/data/morph_inventory.json`; the region
checklist is the CAW 12-region list (neck, shoulders, chest/breasts,
upper/lower arms, torso upper/mid/lower, waist, hips, butt/glutes, thighs,
calves) + face parts (brow, eyes, nose, cheeks, lips/mouth, jaw/chin, ears,
full face) + full body / anatomy. DAZ JCM-style names are counted separately
as engine-driven pose correctives, NOT user dials.

### Per-girl shape-key inventory (in her shipped GLB)

| Girl | Targets in GLB | User dials | Pose correctives | Note |
|---|---|---|---|---|
| Thrud | 3,716 | 3,632 | 84 | Richest dial set in the league |
| Cammy | 1,118 | 614 | 504 | |
| Menat | 964 | 416 | 548 | |
| Bayonetta | — | 928 | — | Dial count from manifest parse |
| Malevola | 668 | 660 | — | Source 670 / carried 668 |
| Female Dark Esau | — | 226 | — | Plain legible names ("Boob Size", "Butt Size", "Thigh Definition", "Inflate/Preg") — the proof girl |
| Hsien-Ko | — | 144 | — | |
| Lilith | 31 | 23 | — | |
| Marisa | — | 12 | — | Source 15 / carried 12 |
| Mileena | — | 7 | — | Source 79 / carried 7 |
| Master Raven | — | 3 | — | Outfit keys only |
| Baker | 0 | 0 | 0 | Procedural-only in game today |
| Karlach | 0 | 0 | 0 | No keys in GLB |
| Laura Matsuda | 0 | 0 | 0 | No keys in GLB |
| Selene | 0 | 0 | 0 | No keys in GLB |
| Tifa Lockhart | 0 | 0 | 0 | **Known gap — see below** |

### The Tifa gap (named, with its route)

Tifa's source blend carries **9,187 shape keys across all outfit meshes (807
on the body mesh alone)**; her shipped GLB carries **zero** — the export ran
with morphs off (`GIRL_NO_MORPHS`, GLB size limits on this VM). Fix route:
re-export from her source blend with morphs enabled — a bigger-RAM pass, or
per-outfit split exports. Until then her Morph tab shows the donor note with
her source-key count. She is fully usable everywhere else (stats, moveset,
teams, roster).

### Donor fills (marked as such, never passed off as her own)

Where a girl's own keys are missing, donor dials may fill the gap and are
marked donor-filled in her package:

- **On disk now:** the Girls Morph Pack
  (`downloads/12-the-Girls-Morph-Pack_model.zip`), Donna/Emmy/Laura Character
  Morph pack (`downloads/`), MakeHuman (CC0) installed at `~/makehuman`.
- **Catalogued, hunted/queued — NOT all confirmed on disk:** SY 200, kemel,
  Gymbo, ITF Dev Kit, dankedoo, the Renderosity face-morph shelf (see
  FREE_NUDE_MORPHS.md / MORPH_STANDARD.md). This doc does not claim them as
  in-hand until they are on disk and in a manifest.

## Part 4 — Gaps with routes

1. **Tifa morphs** — re-export with morphs on (above).
2. **Select-screen wallpaper art** — the source scene's wallpaper texture is
   not in this VM's import cache, so the fork keeps the source's ColorRect
   backdrop. Route: one editor import pass on the project restores it (and
   every other missing import — the cache on this VM is incomplete; GLB
   scenes and portrait ctex files are missing, which is why the runtime GLB
   load + loose-image portrait fallback exist in `creation.gd`).
3. **Esau renders untextured** — her GLB ships materials with NO image
   textures (checked in the file: `images: []`). That is her export's known
   gap (texture wiring is on the model finish list), not a creation-screen
   defect; her dials, stats, and moves all work on screen.
4. **Runtime GLB load is slow** (~15 s parse + ~5 s scene build for Esau on
   this throttled VM). With a healthy import cache the normal load path is
   fast; the runtime path is the fallback, not the plan.
5. **Ikemen GO menus** — design lineage only (see Part 5). Its screenpack
   files are MUGEN-format and do not run in Godot; nothing of Ikemen's is
   claimed as running code.

## Part 5 — Where every piece came from (boss's ready-made rule)

| Piece | Source |
|---|---|
| Screen frame, layout, title bar, footer hints | 3D Fighter character select (`modules/fighter3d/scenes/character_select.tscn`), forked by `fork_select_scene.py` |
| Portrait grid + portrait button build, focus flow, info panel, stat bars | 3D Fighter `character_select.gd`, adapted as `creation.gd` |
| Preview stage: tonemap, glow, spot key light, blue rim light, metallic floor disc, turntable, camera | 3D Fighter select stage (unchanged) |
| Menu music + UI sound hooks | 3D Fighter `Audio` autoload (`Audio.music(&"menu")`, UI sfx) |
| Roster editor (one table, a row per girl, per-row team dropdown) | junior-hockey-sim franchise/roster screen pattern |
| Team builder (pool ⇄ squad pick lists) | Route Battle pick pattern (the league's own Route Battle UI flow) |
| Menu-flow conventions (select → confirm → sub-screen) | Ikemen GO / fighting-game select lineage — design reference only; MUGEN screenpack does not run in Godot |
| Morph slider panel, stats editor, variant/team/override save plumbing | Hand-built gap-fill — no source screen covers per-girl blend-shape editing; styled to match the 3D Fighter panel style |
| Wallpaper backdrop art | NOT carried (import-cache gap — Part 4.2); source ColorRect backdrop kept |

Pieces the boss doesn't like get swapped later — that's the point of building
on the ready-made base.
