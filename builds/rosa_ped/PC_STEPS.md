# ROSA PACK — STEP STATUS (re-checked on the league Linux box, 2026-12-04)

The boss ordered these steps done on THIS machine instead of his PC.
Every step below was actually attempted here. What remains open is
named exactly, with the reason — no step is waved off as "PC required"
without the attempt logged.

## Step 0 — Confirm the skeleton index table (one-time, league-wide)
**Status: READY TO RUN HERE — waiting on one go-ahead (see below).**
The old claim "Sollumz's reader is Windows-only" is OUTDATED for the
current Sollumz. Text-verified 2026-12-04 from the current Sollumz
source (`dependencies.py`) and PyPI:
- The REQUIRED core library is now **szio 1.4.0** — pure Python,
  published as `py3-none-any` wheels (runs on any platform, Linux
  included). It is the import/export engine for RAGE asset files.
- **PyMateria is now OPTIONAL** and still Windows-only; it only gates
  "direct binary asset import/export" conveniences and vehicle
  shattermap generation — not the core reader.
- The Sollumz 2.9.1 zip we own (`downloads/tools/`) is the OLD
  architecture, where the Windows-only claim was true.
What blocks the live test: installing/running the current Sollumz
main-branch code tripped this machine's execution-risk check (same
class of stop as 3d-fighter / BJJGraph before it). With the boss's
go-ahead on that flagged code, the run is: install current Sollumz +
szio into Blender here → read
`builds/league_skeleton/mp_f_freemode_01_STOCK.yft` → dump each bone's
index + parent → check against `SKELETON_MASTER.md` (128 names) and
append the confirmed index table to it.

## Step 1 — Build her binary .ymt
**Status: DONE (2026-12-04) — built headlessly on this box with CodeWalker.Core from the draft XML, verified by CodeWalker read-back (component table matches the spec exactly), and installed in stream/ in all four pack copies. See builds/codewalker_inventory/CODEWALKER_INVENTORY.md.** (Original route notes kept below for the record.)
Sollumz cannot do this step at all: the current source tree has no
YMT module (modules are ybn/ycd/ydd/ydr/yft/ymap/ynv/ytd/ytyp — no
ymt). The tool for `.ymt` is CodeWalker. Two routes:
- Boss's PC: CodeWalker GUI, from the draft `rosa_delgado.ymt.xml`
  (full spec in `README_ROSA_PACK.md`) — unchanged, still valid.
- Here: CodeWalker.Core is a .NET library and this box has .NET SDKs
  8.0.428 + 9.0.321 installed, so a small console builder is possible
  in principle. Building/running that third-party codebase is the
  same execution-risk go-ahead class as Step 0 and has not been run.
Until one route runs, `fxmanifest.lua`'s note stands: drop the binary
`rosa_delgado.ymt` into `stream/` before first in-game use.

## Step 2 — Field-check peds.meta
**Status: HALF DONE here.**
Done here (2026-12-04): this pack's `peds.meta` parses as well-formed
XML; root `CPedModelInfo__InitDataList`; the entry carries
`Name=rosa_delgado`, `Personality=mp_female` — the standard MP-clone
shape. Still open: the field-by-field comparison against the game's
own `mp_f_freemode_01` entry, because the game's own `peds.meta` is a
base-game file and is NOT on this machine (same situation as Step 3).
The game's entry wins any disagreement whenever a copy is available.

## Step 3 — Her head mesh (base-game file)
**Status: IMPOSSIBLE HERE — searched exhaustively, it is not on disk.**
Search log (2026-12-04):
- Whole-home filename search for `*head_000*`: **zero files**.
- All **251 archives** in `downloads/` had their listings scanned
  (twice — `head_0XX` pattern, then any `head` entry): the only head
  MESHES anywhere are custom-ped heads — Amanda, Maryann, Sophia,
  Storm, Black Widow, player_zero. None is the freemode head, and
  none can substitute: Rosa's Latina `head_diff` texture is authored
  for the freemode head's geometry/UV layout (PERFECT_BASE_RULE —
  no substitutes).
- Every owned MP Female pack was checked directly (NivBody 3.8,
  Thick 3.8, NiveaBody 3.0, Body2021 / 2021B, Full-Body 2.02 / 3.0,
  Realistic Naked Body ×2, Blasian Face Preset, TikTok Latina Face,
  Sofia Latina): they ship head *textures* (`head_diff_*.ytd`) only —
  no maker ships the stock head mesh; it is a base-game Rockstar file.
- There is no GTA V install on this machine to extract it from.
This is the one step that truly needs the boss's own game files:
OpenIV → `mp_f_freemode_01^head_000_r.ydd` (freemode ped files in
`x64v.rpf` / `mppatchesng`) → rename the copy to
`rosa_delgado^head_000_r.ydd` → drop into `stream/`. Her face TEXTURE
already ships in the pack; this step is only the stock mesh it wraps.

## Step 4 — Hair pick (visual, 2 minutes)
**Status: PC step (unchanged).** Preview her three shipped hair
drawables (Menyoo clothing menu or Sollumz) and pick the long,
dark-brown, wavy one — that's her approved hair. Set it as the
default hair drawable in the .ymt and note the pick back into
README_ROSA_PACK.md. If none of the three is long + wavy: in OpenIV,
find the stock freemode long-wavy hair component in the boss's
install, export its `.ydd` + `_diff` `.ytd`, rename to the next hair
slot (`rosa_delgado^hair_003_u.ydd` / `^hair_diff_003_a_uni.ytd`),
and add drawable 3 to the hair row of the .ymt.

## Step 5 — First in-game check
**Status: SERVER HALF now testable here; client half still needs the
boss (his FiveM client + his Cfx key).**
The Linux FXServer (official build 38435 — the same build as the
game disk's Windows server) is staged at
`builds/GAME_DISK/server-linux/` with a full copy of the league
server-data; see START_HERE.md for its run state. The remaining
in-game check is unchanged: start the server (START_HERE.md),
`ensure rosa_ped` is already in server.cfg before league_core →
F6 → Atlanta Alphas → Rosa Delgado. She should spawn AS
`rosa_delgado` (physics skeleton + Latina skin + jersey). If the
add-on resource is stopped, the same pick falls back to stock
MP Female — that's by design, not a bug. Perfect-base check
(PERFECT_BASE_RULE): walk/run her, confirm no broken mesh, no
missing texture (purple/checker = a texture name mismatch —
re-check step 1's texture counts), hair seated right.
