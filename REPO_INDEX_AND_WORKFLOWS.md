# REPO INDEX AND WORKFLOWS (created 2026-12-03, boss's order)

Every type of document, file, and workflow this project runs on — what it is, where it lives, and whether it's active. If a job on this project needs direction, it reads: BOSS_RULE.md → the rule docs → this index.

## 1. Standing rules (how all work is done)
- BOSS_RULE.md — the user is the boss; direct, respectful, results first, no arguing in circles
- UNBLOCK_RULE.md — a jammed download/access is never "blocked" until alternate routes are tried and named
- READY_MADE_RULE.md — build from finished ready-made things first; hand-build only the gaps
- FULL_PACKAGE_RULE.md — every download includes EVERYTHING the maker ships; missing pieces recorded as MISSING
- PERFECT_BASE_RULE.md — originals read-only; work on copies; every model verified as good as its source before extras
- MORPH_STANDARD.md — per-part dials (size/mass/shape/depth/width) for every body part + full face morph/swap, pulled from source files first
- DISPLAY_AND_DEFAULTS.md — showcase order: sports uniform → bikini (default) → nude → clothed; working renders nude by default; Carolina Clothed's stay clothed as a team until a nude/bikini route exists
- ADD_NOT_REPLACE_RULE.md — every girl installs as a NEW add-on ped, never replacing stock
- SORTING_RULE.md — bikini/nude-swappable = league player; stock fixed = fan/crowd/NPC or clothed team
- ALL_MODELS_PHYSICS_RIGGING.md — special physics for all league models, all rigged to the one league skeleton

## 2. Roster and design documents
- README.md, PLAN.md — the league design (basketball + football, tackles + fighting, layer system)
- LEAGUE_ROSTER_OFFICIAL.md, TAGGED_ROSTER_AB.md, INDIVIDUAL_NAMES.md, FIRST_MAIN_TEAM.md
- TYPES_ROSTER.md (14 types × 4 = 56 slots), TEAMS.md (HellHounds, Mythical, Carolina Clothed's), CAROLINA_CLOTHEDS.md
- GTA5_ROSTER.md, THE_OTHER_10.md, CLOTHING_AND_HAIR_LAYERS.md, BIKINI_NUDE_LAYERS.md, SWAPPABLE_REMOVABLE.md, NUDE_SWAP_HAIR_MATRIX.md, RIGGING_AND_4_BODIES.md
- FULL_ROSTER_COUNT.md — the owned-girls count (137 at last audit; recount owed as new batches file in)
- BUILD_NOTES_MAI.md — per-girl build notes (pattern for future girls)

## 3. Registers (kept current as work lands)
- DOWNLOAD_MANIFEST.md — every downloaded batch, filed
- CHECKSUMS_SHA256.md — SHA-256 for every file, verified against maker pages
- RENDERHUB_QUEUE.md — the freebie queue for the daily auto-run (62 remaining at last run)
- PAID_FINDS.md — paid items, list-only, each with its free equivalent hunt result
- DAZ_PRICE_LIST.md — the 77-product price check ($1,143.49 total, nothing bought)
- GAP_ANALYSIS.md, MODEL_AUDIT.md, COMPLETENESS_AUDIT.md, UNKNOWN_AUDIT.md — what's missing and what state each model is in

## 4. Research and studies
- SLF_STUDY.md — Street League Football systems study (mechanics, modes, builds — the feel benchmark)
- BASE_GAME_RESEARCH.md — candidate bases with verdicts (GTA 5/FiveM = test base; open shelves = long-term base)
- START_THE_GAME.md — the build pipeline and first playable milestone (Rosa Delgado)
- GTA6_AND_UNOFFICIAL_PROJECTS.md, MODEL_SOURCES_RESEARCH.md, PHYSICS_HUNT.md, MORE_FREE_STUFF.md
- Hunt records: MASTER_HUNT_LIST.md, SEARCH_TERMS.md, HOW_TO_FIND_MORE.md, GET_FILES_LIST.md, EXHAUSTIVE_SCREENSHOT_LIST.md, USER_UPLOADS_CATALOG.md, OTHER_PLACES.md, and the VISUAL_HUNT_* / FREE_* / hunt-round files (kept as the evidence trail for every find)

## 5. Workflows (all active)
1. **Download pipeline** — hunt by picture → verify free on the maker's own page → download → verify checksum → file clean in downloads/ → manifest + checksum entries → render queue. $0 checkouts pre-approved; anything priced stops.
2. **Direct-route downloads** — when a site's browser flow jams or its CDN throttles, pull through the site's own direct download links with resume (proven on itch.io and SmutBase).
3. **RenderHub daily auto-run** — cron `renderhub-daily-freebies`, ~11:34 AM America/Chicago daily, next 5 free queue items per day, no asking (auto-run rule). Reports each haul.
4. **Render pipeline** — copies only, nude/front/full-body/hair as authored, matched against source (Perfect Base); batches of ~6; bigger-memory pass queued for heavy files (Chun-Li, Aerith, Eve).
5. **Preview extraction** — renders/all_previews/ + INDEX.md: makers' own in-game pictures pulled from every archive (272 images, 31 models; the rest render in Blender).
6. **Repo pulls** — the boss's own GitHub repos mined into from_repos/ with INDEX.md + MODEL_INVENTORY.md (paused only by GitHub's rate limit; target lists saved there).
7. **Build pipeline** — START_THE_GAME.md: model (copies) → rig to league skeleton (Sollumz) → physics from closest owned donor → outfit layers as component slots → mocap retarget → add-on ped test in GTA 5 on the boss's PC.

## 6. Where the boss rule lives outside the repo
~/MEMORY.md · ~/SOUL.md · ~/AGENTS.md · ~/PROACTIVE_PREFERENCES.md · both goal GOAL.md files (sports league + Bannon) · every task brief written from now on.
