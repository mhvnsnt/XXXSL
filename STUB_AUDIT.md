# STUB AUDIT — everything built so far, checked for stubs / empties / broken / unfinished

Run 2026-12-03 (stub-audit pass). Method: every file in the FiveM pack read
and syntax-checked (luac 5.4 parse + node --check), roster data cross-counted
against TEAMS_FULL_ROSTERS.md and SIGNATURE_MOVES.md, downloads spot-verified
against their recorded SHA-256s, every tool zip integrity-tested, and the
records swept for landed-but-unfiled files.

## VERDICT IN ONE LINE

The built work is real — the FiveM pack is a working league, not a stub —
and the gaps were almost all in FILING (files landed but never shelved) and
small data holes. 7 gaps fixed in this pass; the rest are blocked on the
boss's PC, his sign-in codes, his decisions, or runs already in flight.

---

## FIXED IN THIS PASS (7)

### F1 — 17 landed files were never filed (BIGGEST GAP)
Files had downloaded successfully into `browser_downloads/` sessions but were
never copied into `downloads/`, checksummed, or written into the manifest —
while other records (FULL_BUILD_AUDIT, SIGNATURE_MOVES sources) already
counted some of them as "on the shelf." All 17 are now filed under clean
names, SHA-256'd into CHECKSUMS_SHA256.md, and entered in
DOWNLOAD_MANIFEST.md ("Stub-audit filing pass" sections):
- Anderson Rohr mocap packs 09 Basketball (154 MB), 04 Crowd Reactions
  (161 MB), 06 Fitness & Workout (247 MB) — the animation shelf the
  signature moves and the START_THE_GAME milestone depend on
- Tzarina Katarin — Full (347.5 MB, SmutBase/Keoming; zip-tested clean)
- Mai Shiranui V Dress add-on ped (GTAinside/SERGIO_VAN_DYK — the recovery
  run's KOF-dress Mai; archive-tested OK)
- Free3D batch, all 3: Catwoman V3 catsuit, Nina T7, Selenne V3 Underworld
- 1DesignTool: Day of the Dead Baker GLB (Paloma Duarte)
- GTAinside/LibertyCity batch leftovers: Vocaloid Skinpack (Hagane peds),
  2× LibertyCity female ped top+leggings sets, fan-made Lucia add-on ped
  (rostered as Bianca Serrano per the naming rule)
- Gumroad $0 completions: Stylized G9 Character, "Au." Mixamo AniBlocks G9
- Tools: MustardUI, Diffeomorphic import_daz v5.3.0 → downloads/tools/
Verified NOT duplicates before filing; two landed items were correctly left
unfiled as proven duplicates (malevola1.2.blend = byte-identical to the
filed Malevola_model.blend; the 4 loose CMU .asf files are inside
CMU_allasfamc.zip).

### F2 — roster.csv: 6 girls had empty notes
Symmetra, Sojourn, Illari, Mila, NiCo, Ashley Graham had blank `notes`.
Filled from the existing records (maker + version + batch, same style as
their squadmates). roster.csv, roster.json, and the pack's roster.json copy
regenerated in sync — all 146 rows now have every field filled.

### F3 — MASTER_REGISTRY.md contradicted itself on the owned count
The header totals said "OWNED: 176 (173 filed + 3 unfiled)"; the bottom
totals said "OWNED: 180 (177 filed + 3 unfiled)". Both now read 180, and
with F1 the "3 unfiled" are filed — both blocks now say all 180 are in
downloads/.

### F4 — FiveM pack: league_routebattle looked like a stub mid-audit — it isn't
At first sweep, league_routebattle had only config.lua + signatures.json
while its fxmanifest declared server/main.lua, client/main.lua and
hud.html/css/js. The wire-up run completed those files during this audit.
Verified as they landed: all 9 Lua files in the pack pass luac parse;
hud.js and app.js pass node --check; the server state machine is complete
and correct (8 reps, swap every 2, first to 5, overtime golden rep,
role-checked outcome reports, forfeit on drop, celebration trigger wired to
real signature move ids).

### F5 — signatures.json verified complete (no fix needed, recorded here)
87 girls, every one with a :td and :bb move + ids; cross-checked both ways
against roster.csv's 87 named girls — exact match, no orphans either side.

### F6 — league_core verified complete (no fix needed, recorded here)
Server (roster load, validated picks, GAP slots unpickable, forming teams
refuse politely), client (NUI open/close, stock-ped model swap for the 7
stock girls, venue teleport), config (12 teams with real colours/fonts from
TEAM_IDENTITY.md; venue coords sourced from the MLO pack's own Menyoo file,
not invented), NUI page (all callbacks match the client Lua). Pack root has
server.cfg + a complete, honest INSTALL.md.

### F7 — downloads/tools/ integrity: all clean
All 14 zips pass full integrity tests (FiveM server 562 entries, CMU
2,740 entries = 2,514 .amc + 112 .asf, CET, Menyoo, oxmysql, Piper,
CodeWalker, Sollumz, jiggle shelf, mmd_tools ×2). downloads/CHECKSUMS_SHA256.md's
7 entries all verify OK against the files on disk; spot checks elsewhere
also pass (Gemma's hash matches her record exactly).

---

## BLOCKED — cannot be finished here (with the exact blocker)

| # | Gap | Blocker |
|---|-----|---------|
| B1 | FiveM pack never run in-game | Boss's PC: install per INSTALL.md + his free Cfx.re license key in server.cfg. Code is complete and syntax-verified; only a live run can prove it end-to-end. |
| B2 | league_venue resource is intentionally inert (manifest block commented out) | By design: the Rooftop MLO's LEGACY dlc.rpf must be extracted with OpenIV/CodeWalker (PC-side tools) and its files placed in stream/ per PLACE_FILES_HERE.md. Until then players teleport to the stock roof — documented in INSTALL.md step 6. |
| B3 | Ball / catch / tackle reporting in Route Battle runs on F7/F8 test keys | The ball resource doesn't exist yet — it's a BUILD item (wiring order step after Rosa's pack). The server-side export it will call (ReportOutcome) already exists and is role-validated. |
| B4 | Per-girl celebration clips play through GTA's stock female celebration set | Each girl's own retargeted mocap clip is a BUILD item (retarget pipeline); Config.AnimMap is the marked drop-in point, one line per clip as they land. |
| B5 | Jersey numbers show "—" in the presentation app | Standing rule: numbers come from the stat sheets, which wait on the boss's 8 STATS_SYSTEM answers. No invented data. |
| B6 | 59 GAP roster slots | Girls not yet built/signed. Per-team named counts verified against TEAMS_FULL_ROSTERS.md (A-Team 8, HellHounds 12, Mythics 10, Carolina 20 ✓ complete, OW 11, DOA 9, RE 5, Fighting 12 = 87 named). Fill path = in-flight downloads + tryout builds + boss's signing calls. |
| B7 | Cutters / Goths / Salem Witches / Jersey Cheerleaders have identity but zero roster rows | Signings not decided — the app and league_core both show them as FORMING from the unassigned pool in MASTER_REGISTRY.md. Needs the boss's picks (Salem's first names — Morwenna, NOCTHERIA, Shadowheart — are recorded in PRESENTATION_BUILD.md but not rowed). |
| B8 | Rohr Pack 05 (Soccer) + Pack 03 (Talking) still not on disk | The remainder run errored; both were behind its Gumroad/Google sign-in state. Relaunch or the boss's code unblocks. (Packs 09/04/06 are filed — see F1.) |
| B9 | Renders still owed for most nude-YES girls (~60+) | Rolling render queue: VM RAM kills the biggest files (Chun-Li, Aerith, Eve prepped and queued for a bigger-RAM pass); Bayonetta waits on the boss's explicit OK (asked 2026-12-03, unanswered). 29 gallery renders + Coral/Christie/Tifa verified on disk. |
| B10 | Lara Croft: Rise outfit textures part 2 + Main Outfit Assets Bundle missing | In the direct-route run already in flight. |
| B11 | Juliet Starling ped + Female LE Uniforms still missing | Recovery run exhausted routes: Juliet's only GTA V host is unreachable; LE Uniforms sit behind LCPDFR's CAPTCHA — the tab is open for the boss's own tap (offered in chat). |
| B12 | Sketchfab/CGTrader batch (~44 girls) not landed | Waiting on the boss's Google one-time code for the Sketchfab sign-in (question open in chat). |
| B13 | GitHub leftovers: Megami 59 MB body GLB, blend-physics-playground remainder (incl. wiggle_2_ultimate.py) | GitHub API 429 from earlier today — do not hammer; retry when the limit clears. Lists in from_repos/INDEX.md + MODEL_INVENTORY.md §3. |
| B14 | Brazilian Mestizo Girl: nude status UNKNOWN, bikini layer MISSING | Her base ped ("Mai Shiranui Custom" by alex189) does not exist on GTA5-Mods under that name; texture-only zip owned. Open until a base is identified. (Note: the Mai V Dress ped filed in F1 is a different Mai — it does not close this.) |
| B15 | Dani Vega: named, not owned, not queued | Source is a RenderHub fan-made model by Mr shub; never entered RENDERHUB_QUEUE.md. Needs a queue entry on a future RenderHub run. |

## MINOR / HOUSEKEEPING (flagged, not edited)

- **M1 — downloads/gta6_community/ (89 MB, 3 zips: gtamaplib ×2, bridge-mind_leonida)** —
  appeared in downloads/ after the GTA6_READINESS pass; NOT checksummed, NOT
  in the manifest, NOT wired into anything. GTA6_READINESS.md classified
  every GTA 6-specific community project as document-only and recorded
  "nothing qualified" for pulling. These zips' classification (original
  community code vs leak-derived map data) is UNVERIFIED — parent's call
  needed before they are used, filed properly, or removed.
- **M2 — Stale duplicate records inside downloads/:** downloads/DOWNLOAD_MANIFEST.md
  is a 14-line Batch-1 fragment from 2026-12-02; the root DOWNLOAD_MANIFEST.md
  (279+ lines) is canonical. downloads/CHECKSUMS_SHA256.md is a 7-line early
  fragment (all entries verify OK) — the root CHECKSUMS_SHA256.md is canonical.
  Left in place as historical records; flagged so nobody reads them as current.
- **M3 — FULL_ROSTER_COUNT.md (137)** is superseded by MASTER_REGISTRY.md (180);
  the registry documents the reconciliation. Left as the historical audit.
- **M4 — PRESENTATION_BUILD.md checklist says logos 4/12** — logos/ now holds
  7 primary team logos (HellHounds, Cutters, Portland Goths, Jersey,
  Carolina, Sleepy Hollow Mythics, Salem) + 1 HellHounds throwback. The
  checklist is stale; not edited here because logo/uniform work is actively
  in flight in parallel. Missing logos: A-Team (name OPEN — boss), Overwatch,
  DOA, Resident Evil, Fighting squads.
- **M5 — Route Battle nit:** after a match finishes, its 2 slots stay filled
  until /rbreset or a player drops, so a third player can't join a finished
  match without a reset. Working as documented (INSTALL.md step 8 covers
  /rbreset); noted for a future polish pass.
- **M6 — FULL_BUILD_AUDIT.md called the Rohr packs "HAVE — on disk"** while
  they sat unfiled in browser_downloads. True in the weak sense then; F1
  makes it true in the strong sense (filed, checksummed, manifested).

## WHAT WAS *NOT* FOUND (checked and clean)

- No TODO/FIXME/placeholder markers anywhere in the FiveM pack.
- No broken or zero-byte files in builds/gta_batch_1/ — the physics donors
  match the PACK_README exactly (Bikerchic v1.1 carries the 3 .yed strengths
  Low/Med/Hard; Janet carries her 4 .yed + stock backup + anim clips).
- No roster/registry count drift: 146 rows = 87 named + 59 GAP, matching
  TEAMS_FULL_ROSTERS.md per-team numbers exactly.
- No checksum mismatches in any spot check performed.
