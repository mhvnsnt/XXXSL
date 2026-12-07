# HANDOFF — XXXSL WIRING

For any agent picking up XXXSL cold. Read this first, then PROGRESS_TO_100.md, then the spec for the job in front of you. Do not re-audit from zero; the audit exists.

## What this is

XXXSL (XXX Sports League, "Sexy Sports Simulator") — NSFW women's multi-sports league game. Repo: **mhvnsnt/XXXSL** (private, Python label, default branch `main`). Hosts: **Godot** (primary, Jolt physics) + **GTA 5 / FiveM** on PC. GTA 6 and unofficial PC projects are documented-only, never hosted. Overall: **≈40%** to finished/playable (GAME_STATUS_AND_PHASES.md, 2026-12-04, boss's proven-working scoring).

## Where everything lives

| Thing | Location |
|---|---|
| Repo | github.com/mhvnsnt/XXXSL (`main`) |
| Repo audit docs (local copies) | `~/workspace/xxxsl-review/docs/` — GAME_STATUS_AND_PHASES, COUNT_RECONCILIATION, SIGNING_PROPOSALS, PUSH_BINARIES, SOURCES_BLOCKED_2026-12-06, MODEL_LOCATION_LEDGER, COMPLETENESS_AUDIT, STUB_AUDIT, etc. |
| Full subagent audit + held-back reconstruction | `~/workspace/xxxsl-review/subagent-audit.md`, `~/workspace/xxxsl-review/held-back-from-screenshots.md` |
| Slot taxonomy research | `~/workspace/xxxsl-review/wwe-tekken-extraction-research.md` |
| **This wiring bundle** | `~/workspace/xxxsl-wiring/` — FITTING_AND_WARDROBE_SYSTEM, ANIMATION_UNIVERSAL_RETARGET_SYSTEM, OPEN_SOURCE_SPORTS_SYSTEMS, PROGRESS_TO_100, AGENTS_ADDITIONS, this file |
| Builder-disk work (NOT in repo, NOT on this machine) | `~/workspace/xxxsl/` **on the builder's machine**: bases/, models-16-audit/, Stars kit v2 `.glb`/`.blend`, 47-part extraction, 68 part `.glb`s, PART_TO_ASSET_MAP.csv, RECOLOR_TABLE.md, EXTRACTION.md, FIXES.md. 132 `.glb`s (~164 MB) + 184 girls' sources staged there. If you cannot see that folder, you do not have the binaries — say so, do not reconstruct them from screenshots. |
| In repo, real | roster.csv/json (146 rows), ~440 Dec 6 images (logos-generated/, teams-kit/, in-game-assets/ incl. Stars proof renders), all text ledgers, builds/ trees (Godot project, FiveM resources, GameplayFootball) |

## Standing rules (boss's, verified from repo docs + the working conversation)

1. **Proven-working scoring.** A % moves only on proof: a real 3D render, a test output, a live run. Code written ≠ done. No concept images unless the boss asks — **real 3D renders only**.
2. **Count parts, not combinations.** A picker producing 901 combinations built 0 things. Report parts, girls, clips — never combinations.
3. **Free first, CC0/CC-BY shipping only.** Shipping stack: MakeHuman (CC0 exports) + Quaternius (CC0) + Blender + Godot. Genesis 9 is renders/reference only (Interactive Licence is $50 base + $50 per extra product — do not buy). Mixamo is a service, not a library (no raw redistribution).
4. **No commercial rips in the repo, ever** (repo's own PUSH_BINARIES.md): no WWE 2K26 files, no Tekken GLBs, no Def Jam ISO, no commercial rip of any kind, no `.env`/credentials. WWE/Tekken contribute **public slot taxonomy and styles only** (see the taxonomy research). Hairstyle/clothing *styles* are catalogued; their meshes/code are not taken.
5. **Model quality bar (Sketchfab rule):** rigged, nude-capable/bare-body default, high quality, all capabilities the default models have or better. No statues, no unrigged, no low quality. Hero sources: already-owned real game models passing that bar (SmutBase/Mustard class sources).
6. **Originals read-only, work on copies** (PERFECT_BASE_RULE). Add, don't replace (ADD_NOT_REPLACE_RULE). Every landed binary gets a SHA256 in its manifest.
7. **Preservation law:** no model ever loses bones, shape keys, morphs, physics/special physics, or textures as a side effect of animation, fitting, or export work. Preservation checklist before/after, per model (retarget spec §5). Any unexplained delta = fail + rollback.
8. **Fitting law:** no uniform whole-piece scaling. Landmark/segment fitting only (fitting spec §3). A piece is fitted when it passes all 8 QA gates, not when it looks fine in Blender.
9. **Sorting rule:** bikini/nude-swappable = league player; stock fixed = fan/crowd/NPC or clothed team. Carolina Clothed's stay clothed until a nude/bikini route exists.
10. **Signings are the boss's call.** SIGNING_PROPOSALS.md proposes; nobody is assigned until the boss says yes. Paid candidates get free substitutes hunted, never bought quietly. FREE ONLY rule on all sourcing.
11. **PR #1: DO NOT MERGE.** Its own body and PUSH_BINARIES.md say so. CircleCI is not connected; no runner exists.
12. **Report the board.** Every working-conversation update carries the current percentages from PROGRESS_TO_100.md. Expansion content only after 100%.

## Order of work (stabilisation-first, do not reorder)

1. **Binaries land.** Get the staged `.glb`/`.blend` files from the builder disk into the repo / a reachable disk (git clone + copy + commit, or GitHub web upload folder by folder — the connector is text-only and cannot push binaries). SHA256 everything, update manifests/ledgers. Nothing downstream is verifiable until this happens.
2. **Pilot model animations.** Canonical base first (UAL 46 universal proof), then Tifa as the preservation stress test (bigger-RAM re-export with her ~5,300 shape keys first). Retarget spec §§5–6.
3. **Universal retarget.** CMU pipeline in priority order (locomotion → Route Battle → grapple/throw → sport → tail), paired clips, signatures, FiveM `.ycd` exports.
4. **Fitting system live.** Stars v2 re-fit + decals as the proof case, then the wardrobe backlog (fitting spec §8).
5. **16-model defect pass + exports.** Ledger in PROGRESS_TO_100.md; then Match 1's missing 21; then the 184 long tail, team by team.
6. **Kits complete.** Decals on home kits → away/alt → football-cut → gear through QA gates.
7. **FiveM live.** Boss's Cfx key → first live match → scoring ruling applied. Plus roster data fixes (locked renames into roster.csv/json, 72 missing rows, 48/49 queued count) whenever the boss gives the write go-ahead.
8. **Then, and only then:** other sports modes, presentation shell (crowd/menus/save), expansion.

## Boss-only gates (do not try to route around these)

FiveM Cfx licence key · Rosa's `.ymt` + stock head mesh and venue MLOs (boss's PC) · CodeWalker go-ahead tap · FiveM scoring ruling · CircleCI OAuth tap · signing yes/no picks · any purchase (none are authorised; free only).

## Known traps

- Connector pushes **text only** — any job reported "done" that involved binaries and went through the connector did not land. Verify in the repo before believing a report (the bases/ and models-16-audit/ jobs never landed; their absence is verified).
- `concept_art/` in the repo is an INDEX.md whose listed images are not in the folder. References that *do* exist: `teams-kit/<team>/` reference pieces + `reference-images-20-outfit-audit.md` at root.
- Counts in older docs are stale: owned = **184** (not 198, not 137); exported = **16** (Dec 4 audit said 15, Selene is the 16th); league = **13 teams × 18 = 234 slots, 103 named**.
- GameplayFootball's licence differs by copy (Unlicense original vs Apache-2.0 fork) — check the vendored copy before reusing code (OPEN_SOURCE_SPORTS_SYSTEMS.md).
- KayKit rigs have no finger bones. Baker's rig cannot take shared clips. Selene's 55-part body breaks hide-based wardrobe slots. These are logged limitations, not bugs to "fix" by deleting things.

## Picture-first + no-hostage rules (boss, 2026-12-06)
- Candidates are ALWAYS shown with pictures in the same message they are mentioned. Never text-only lists about visual things.
- Every handoff/ledger/audit doc from every session is pushed to main the same session (see TOP_LEVEL_STANDARD.md rule 30/33 in AGENTS_ADDITIONS.md). The full session record for Dec 6 2026 is in HELD_BACK_FROM_SCREENSHOTS.md and REPO_AUDIT_2026-12-06.md in this repo.
