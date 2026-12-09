# GAME DISK — Contents & Inventory

The game disk lives at `builds/GAME_DISK/` — a complete, ready-to-copy FiveM
server install. Copy the whole folder to the boss's PC and follow
`builds/GAME_DISK/START_HERE.md`.

**Total size: ~211 MB** (server program 190 MB + server-data 2.3 MB + addons/kits ~18 MB + START_HERE). Updated 2026-12-03: kit batch 1 staged into `addons/kits/`. **Kit batch 2 added 2026-12-03 (asset-completion job): all 12 teams' home kits now staged (see the kit row below); addons/kits is now ~109 MB and the disk total grows accordingly.**

## What IS on the game disk

| Piece | Where | Notes |
|---|---|---|
| FiveM server program | `GAME_DISK/server/` | Official Cfx.re artifacts, build **38435 (Recommended)**, extracted from the owned zip in `downloads/tools/`. `FXServer.exe` + **txAdmin bundled** (`citizen/system_resources/monitor/`). |
| FiveM server — LINUX | `GAME_DISK/server-linux/` | **NEW 2026-12-04.** Official Linux FXServer, build **38435** (same build as the Windows server), staged on the league Linux box + a working copy of server-data. **Boot-tested here: the server starts, finds all 10 resources, and stops only at the placeholder license key** (`Could not authenticate server license key... does not exist` — the expected healthy failure). Binaries are local-only, tracked by the archive SHA-256 in `server-linux/README_LINUX.md`; the boot log is `server-linux/RUN_TEST_2026-12-04.log`. Only remaining step: paste a real Cfx key (boss's account) into its server.cfg. |
| Server config | `GAME_DISK/server-data/server.cfg` | League hostname/project set; start order oxmysql → rosa_ped → league_core → league_routebattle → league_contact (league_venue line present, commented until the map files are placed). Only edits needed: the Cfx license key line (tied to the boss's Cfx account — the one step that needs his signed-in browser), and later the database password line. The Linux test copy of this config is what the 2026-12-04 boot test ran. |
| league_core | `server-data/resources/[league]/league_core/` | The full roster data (146 rows, `data/roster.json`), team-pick screen, all 12 teams with real colors/fonts. fxmanifest present. |
| league_routebattle | `server-data/resources/[league]/league_routebattle/` | Route Battle 1v1 — complete match logic (8 reps, swap every 2, first to 5, overtime sudden-death jump balls with a draw after 5, role-checked scoring, forfeit) + `data/signatures.json` (all 87 girls' signature moves) + **`data/match_001.json` — the Match 1 data (Atlanta Alphas vs HellHounds: rosters, lineups, provisional stats, mode order)**. fxmanifest present. Manual F7/F8 outcome keys now default OFF (fallback toggle in its config) — league_contact reports real outcomes. |
| league_contact | `server-data/resources/[league]/league_contact/` | **NEW (step 2).** The contact physics: defender trick input (G key) → measured hit (distance / closing speed / angle) → server judges it by roster stats (Tackle vs Break-tackle, then Grapple vs Mass per STATS_SYSTEM.md) → clean Lift Slam / drag-down / broken tackle, with the runner's ped ragdolling on a real physics impulse. Reports through league_routebattle's ReportOutcome export; routebattle stays the scorekeeper. `data/stats.json` = the 36 Match 1 girls' stat lines. fxmanifest present. |
| league_venue | `server-data/resources/[league]/league_venue/` | Skeleton only (fxmanifest + `PLACE_FILES_HERE.md`) — see "not on it" below. |
| oxmysql | `server-data/resources/oxmysql/` | v2.14.4 (MIT), the database bridge. fxmanifest present. Not required to run v1 (match state is in memory); wired for future stats/career saving. |
| Kit texture batches 1 + 2 | `GAME_DISK/addons/kits/` | **Batch 1 staged 2026-12-03; batch 2 added 2026-12-03 (asset-completion job).** ALL 12 teams' home kits: Atlanta Alphas (a) + HellHounds (b) from batch 1; Mythics (c), Carolina Clothed's (d, jersey only — team rule, no bikini), Cutters (e), Portland Goths (f), Salem Witches (g), Jersey Cheerleaders (h), Overwatch (i), DOA (j), Resident Evil (k), Fighting-Game (l) from batch 2. Each folder: jersey texture + bikini base (11 of 12), mesh copies, previews, per-kit `KIT_README.md`; decal-placement mocks for the 6 batch-2 teams that have an approved alpha logo. Copied from `builds/kits/`; installs as MP Female clothing add-ons alongside a girl's ped/clothing pack. Same caveat: the master textures' baked-in placeholder art is replaced in the decal/art pass with real team wordmarks + per-girl names/numbers. Full audit: `ASSET_GAPS.md`. |
| Run guide | `GAME_DISK/START_HERE.md` | Exact PC steps: get free Cfx key → paste it → start FXServer → F8 `connect localhost:30120` → `/rbjoin` + `/rbstart`. Now also documents where the kits live and install. |

## Verification (done at assembly, 2026-12-03; re-run after kit staging, 2026-12-03)

- Every resource has its `fxmanifest.lua`: league_core ✓, league_routebattle ✓, league_contact ✓, league_venue ✓, oxmysql ✓, rosa_ped ✓.
- Every name in server.cfg's `ensure` lines matches a real folder: oxmysql ✓, rosa_ped ✓, league_core ✓, league_routebattle ✓, league_contact ✓ (league_venue is commented out until its files are placed).
- All JSON in the pack parses: `roster.json` ✓, `match_001.json` ✓, `signatures.json` ✓, league_contact `stats.json` ✓.
- league_contact: all Lua passes `luac`; the contest math passes a 9-case headless test (Brick vs light runner, light defender vs Karlach, even matchups, whiff; hit-force values asserted) — `builds/fivem_league_v1/tests/test_contact_contest.lua`.
- league_routebattle: all Lua passes `luac`; the state machine passes a 27-check headless test (role-check rejections, regulation win, tie → jump balls → draw after 5 dead, decisive jump balls both ways, forfeit) — `builds/fivem_league_v1/tests/test_routebattle.lua`.
- txAdmin confirmed bundled inside the server artifacts ✓.
- Kit batch 1 staged: all 16 files from `builds/kits/` present under `addons/kits/` (2 kit folders, meshes + textures + previews + READMEs) ✓.
- Kit batch 2 staged (2026-12-03): 10 more kit folders copied from `builds/kits/` — 12 team folders total under `addons/kits/`; every batch-2 .ytd round-trip verified at production (system segment byte-identical to its master; decoded color samples on target) ✓.

## What is NOT on the game disk yet — and why

| Missing piece | Reason |
|---|---|
| **Finished ped packs** | Rosa's pack folder IS on the disk (`server-data/resources/[league]/rosa_ped/` — stream files + peds.meta + draft .ymt.xml), but two pieces are still missing from it: the binary `rosa_delgado.ymt` and her stock head mesh (a base-game file that is not on the league box — full status in `builds/rosa_ped/PC_STEPS.md`, re-checked 2026-12-04). Every other girl's pack is still to be built. Until a girl's finished pack exists, she plays with the player's normal look; picks/matches/celebrations already treat her as herself. |
| **Rooftop Eclipse Tower MLO map files** in league_venue | By design: the map files are extracted from the owned MLO pack with OpenIV **on the boss's PC** — exact steps are in `league_venue/PLACE_FILES_HERE.md`. The venue teleport already uses the real rooftop coordinates from the MLO's own placement file. |
| **Per-girl celebration animation clips (.ycd)** | The retarget pipeline (mocap → league skeleton → .ycd) hasn't run yet. The game falls back to GTA's own female celebration anims; each girl's real clip drops into the pack's AnimMap by move id when built. |
| **A database** | oxmysql is on the disk, but no MySQL/MariaDB server or saved data ships with it — v1 keeps match state in memory by design. |
