# PROGRESS TO 100% — XXXSL TRACKER

**This is the living tracker. Update the % and Next step in the same commit as the work that changed them. A % only moves on proof (render, test output, live run) — never on "code written" alone.**
Baseline: GAME_STATUS_AND_PHASES.md audit, 2026-12-04, updated with 2026-12-06 counts (COUNT_RECONCILIATION.md, SIGNING_PROPOSALS.md, held-back audit). Scoring rule (boss): 100% = a player can use it, it works, it is finished.
**Overall: ≈40% to a finished, playable XXXSL.** Expansion content starts only after the board is at 100%.

Last updated: 2026-12-06 (wiring bundle created; no percentages changed by it — specs are not proof).

| System | % now | What 100% means | Blocker | Next step |
|---|---|---|---|---|
| Rosters / teams / league data | 75% | 13 teams × 18 = 234 slots all named, signed, with stat lines; roster.csv/json and TEAMS_FULL_ROSTERS.md on the locked team names | 131 net open slots; 103 named; renames not applied to roster data; 4 teams (Jersey, Salem, Portland, Beverly Hills) have no roster rows (72 slots); queued count 48 vs 49 unreconciled; Dani Vega the only named girl with no file | Boss yes/no on SIGNING_PROPOSALS (68 fillable now); apply locked renames to roster.csv/json; add the 72 missing rows; settle 48/49 |
| Godot Team Route Battle | 70% | Player picks the mode in menus and plays a full match end-to-end on the finished model set, with series/rematch | Player-driven full match not done; runs on 15–16 exported girls only; no series wrapper | Player-controlled match end-to-end → hook to finished models → series + rematch → hub menu |
| Stats system | 65% | 8-stat core drives every mode's math; Locker tuning screen; stat lines for all 234; growth in play; team rollups | Godot modes don't all use the core; no Locker; ~131 girls have no stat line | Wire core into all Godot mode math → Locker screen → full-roster stat lines |
| FiveM Route Battle / league_core / league_contact | 60% | Full match played live on the server by real players | Never run live (server, below); one scoring ruling open (defense point on a stop — Godot already does it, flip recommended) | Boss ruling → live run after server is up |
| Downloads / accounts | 55% | Every blocked source landed and filed: Sketchfab (~44 girls + cloth parts), KayKit + UAL 2, DAZ route decided, CGTrader, RigModels/DeviantArt, RenderHub Beatrice | Login-gated accounts (Sketchfab is the big one); itch.io $0 claims; Renderosity email unconfirmed | Browser login pass, free accounts only, in source order (Sketchfab first) |
| Combat (fighting/grapple/wrestling) | 45% | Standing + grapple/ground game playable in a scene, wrestling moves from paired mocap | No playable scene drives the grapple graph (11 positions / 28 transitions are data only) | Grapple scene on the fighter engine after paired clips exist |
| Mascot fight | 40% | Real mascot models fight in a real match, screenshot-proven | Loop coded + headless test only; no screenshot proof; mascot models not built (placeholders) | Capture the fight on screen → build mascot models → trigger inside a real team match |
| Models in game | 35% | All 184 owned girls exported, hashed, defect-free, toggles verified, physics on, in Godot (and GTA peds where routed) | `.glb`/`.blend` binaries are NOT in the repo (builder disk only); only 16 exported; named defects below | Land the binaries (git/web upload, SHA256 into manifests) → defect pass → exports team by team |
| FiveM server / live play | 35% | Server boots with a real key, players join, a full match is played live | `server.cfg` still `cfxk_PASTE_YOUR_KEY_HERE`; nobody has ever played live; Rosa `.ymt` + head mesh and venue MLOs sit on boss's PC | Boss puts the Cfx key in → first live join + match |
| Physics | 35% | Ragdoll + special/soft-body physics on league girls in matches; extension bone sets wired | Proven only on demo puppets (Jolt + ragdoll demo); no league girl has special physics in a match | Ragdoll onto exported girls in team battle → per-girl special physics from her own source files |
| Kits / uniforms / logos / decals | 35% | 144 specced designs produced (home/away/alt, football-cut), gear fitted per FITTING_AND_WARDROBE_SYSTEM, decals (wordmark/name/number) on every kit | Only 12/144 designs produced; football-cut 0; decals 0 hooked up; Stars v2 fit failed (oversized, see fitting spec §8) | Stars v2 re-fit + decals → away/alt run → football-cut master → gear through the fitting QA gates |
| Presentation (HUD/crowd/menus/save) | 30% | Full flow title → team → mode → match → results; crowd in matches; save/career working | No crowd; no full menu flow; no save/career; screens still show the old 146-girl snapshot | Menu flow on finished modes → crowd (Rocketbox MIT bodies) → save/career clean-roomed from the GPL design donor |
| Animations | 30% | Full library (UAL 46 + CMU priority set + paired + signatures) passes on every model with preservation green (see retarget spec §8) | CMU 0/2,514 retargeted; paired 0; KayKit not landed; no signature finishers; FiveM `.ycd` 0 | Pilot 1 (canonical) with UAL 46 → Tifa stress test → CMU pipeline in priority order |
| Sports modes overall | 25% | Route Battle, basketball, full football, soccer (league-wrapped), swimming races, golf all playable league modes | Basketball ~10% paperwork only; full football 0%; soccer ~20% standalone not league; swimming ~25% water only; golf ~15% stub | In order: Route Battle finish → ball/catch + 3v3 → basketball → swimming races → long tail |
| CI / deployment | ~0% | CI actually validates and a build actually deploys | PR #1 open with a DO NOT MERGE instruction (its own body + PUSH_BINARIES.md); CircleCI not connected; no Oracle runner registered; PR ~29 commits behind main | Leave PR #1 open. Revisit only after CircleCI is connected, boss lifts the instruction, and the branch is rebased |

## The 16 exported models — defect ledger (all must be zero for Models = 100%)

"In-game" today = exported once on the builder's disk + manifest in repo. None has physics; none has verified toggles. Full per-girl unblock: land `.blend` + `.glb`, SHA256 both, verify toggles + renders (bare / kit / one swap), physics pass, push `.glb`.

| Girl | Defect(s) blocking her |
|---|---|
| Tifa Lockhart | ~5,300 shape keys not exported (747 MB write died — needs bigger-RAM machine); otherwise 5 hair meshes, 12+ outfit sets |
| Master Raven | Missing spine_02/03 (mid-spine stiff); 8 hair meshes, 4 outfit sets |
| Cammy | Renders pale/white in game (material); two pelvis bones |
| Day of the Dead Baker | 25-bone stylised rig — cannot take shared clips; nude-capable UNKNOWN |
| Female Dark Esau | Outfit fused into body mesh (no separate outfit); file size mismatch 36.5 vs 28.3 MB; flat shading |
| Hsien-Ko | Two skeletons in one file; 18/22 core bones; partial bone map |
| Lilith v2 | No hair mesh; size mismatch 20.0 vs 41.1 MB; bone count mismatch 698 vs 289; some arm textures absent |
| Selene | No hair mesh; no separate outfit (bare body = 55 body-part meshes, hiding leaves holes); rig built Dec 4 from Poser data; `.glb` + `.glb.import` not in repo at last import pass |
| Malevola | One outfit texture genuinely missing; 1 outfit set |
| Thrud | TorsoB texture not in `.glb`; big file not proven to import (editor OOM); 5 outfit sets |
| Marisa | Costume reads light grey in check render; 2 outfit sets |
| Laura Matsuda | 1 outfit set; clean re-export still owed (older wiring map conflict — fight proof says clip-driven) |
| Karlach | 1 outfit set |
| Mileena | 1 outfit set; 2 hair meshes |
| Bayonetta | No named defect beyond the universal ones (no physics, no verified toggles) |
| Menat | No named defect beyond the universal ones |

Match 1 context: 21 of 36 Match 1 slots were never exported at the Dec 4 audit (4 too big for builder RAM: Millie, Lilith REWORK, Lara Croft, Lady Dimitrescu; Wonder Woman corrupt source; 16 with no Blender-ready source, 8 of them waiting on the CodeWalker go-ahead).

## Counters (update these numbers, not just the %)

- Girls owned (files on disk): **184** · Named candidates tracked: ~289 · Roster rows: 146 (103 named / 43 GAP)
- League slots filled: **103 / 234 (44%)** · Signing proposals fillable: 68 · Still needing a hunt: ~61–63
- Models exported: **16** (Dec 4 audit said 15; Selene is the 16th) · Models with physics: **0** · Models with verified toggles: **0**
- CMU clips retargeted: **0 / 2,514** · UAL clips playing: **46** · Paired clips: **0** · FiveM `.ycd`: **0**
- Kit designs produced: **12 / 144** · Gear parts verified (builder disk, not repo): 47 · Part-map rows: 34 HAVE / 1 BLOCKED (warm-up jacket)
- Binaries in repo: the Dec 6 image wave only (~440 images + text). Staged `.glb`s on builder disk: 132 (~164 MB) at last count — **0 confirmed landed since**
- Live FiveM matches played: **0**
