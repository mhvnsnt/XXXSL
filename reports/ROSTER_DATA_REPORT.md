# ROSTER DATA COMPLETION — report (2026-12-07)

Boss's order: finish the roster/team data layer. Items 1–4 researched and
built; item 5 (push) is **staged and waiting on one approval tap** — see
the status block at the bottom.

## 1. LOCKED RENAMES — DONE (in the staged files)

Mapping (TEAMS.md, locked Dec 6, 2026):
- Overwatch Squad → **Cairo Sphinxes**
- Dead or Alive Squad → **Beach Queens**
- Resident Evil Squad → **San Antonio Stars**
- Fighting-Game Squad → **Florida Fighters**

Applied to roster.csv, roster.json and TEAMS_FULL_ROSTERS.md (team
fields, section headings, per-team summary lines, GAP-summary table,
and Mai Shiranui's dual-roster note). Verification: grep for
`Overwatch Squad|Dead or Alive|Resident Evil|Fighting-Game Squad|
Fighting-game squad` across all three files returns **zero**. Pure
franchise descriptors that are not team names were left as written
("DOA5 guest", "Overwatch-style heroines", "all DOA girls" in a
heading parenthetical was changed to the new heading; game titles
untouched). roster.csv's CRLF line endings were preserved.

## 2. MISSING ROSTER ROWS — DONE (in the staged files)

72 rows added, 18 per team, exact existing schema (starters PG–C,
bench, football rotation rows 13–18; GAP rows use girl = "GAP — <type>",
status GAP, the standard "Dual-sport slot (team rule) once filled" /
"NEEDED: …" wording):

- **Salem Witches** — 2 named + 16 GAP. Named from TEAMS.md's
  first-members list: **Shadowheart** (OWNED, SmutBase · Mustard) and
  **Morwenna** (IN FLIGHT, Sketchfab · Atahan3D). The witch-empress row
  stays GAP on purpose: NOCTHERIA is named in TEAMS.md too, but her
  Salem-vs-Mythics dual-team call is the boss's — the row's note says
  exactly that.
- **Portland Goths** — 18 GAP (goth/emo/pastel-goth types from
  SIGNING_PROPOSALS.md §11, incl. two G-O-T-H-I-C pack slots).
- **Jersey Cheerleaders** — 18 GAP (cheer captain/flyer/base/tumbler,
  pop-idol, bright stylized, cheerleader depth; §12).
- **Beverly Hills Bunnies** — 18 GAP (glamour-athlete types; no girl is
  tagged for this team anywhere in the records, §13 — all hunt).

GAP types per team follow SIGNING_PROPOSALS.md §§10–13 and
TEAMS_FULL_ROSTERS.md's GAP-type lists. roster.csv and roster.json agree
row for row (218 each).

## 3. COUNT RECONCILIATION — DONE (in the staged file)

COUNT_RECONCILIATION.md already existed (2026-12-06) and settles
137 vs 198 with full workings: 137 = Dec 3 slot count with 8 girls
double-counted (129 distinct); **198 is retired** (no file supports it;
its own breakdown sums to 197); the authoritative owned count is
**184** (MASTER_REGISTRY row count). This pass updated it for the
fixes: new post-fix roster table in §1, headline numbers corrected,
and open items #1 (renames) and #2 (missing rows) marked RESOLVED
2026-12-07. Still open in it: #3 the queued 48-claimed vs 49-counted
DeviantArt row (unchanged — a registry wording fix, not roster data),
#4 a §9 header label, #5 the retired-198 proof note.

**Authoritative numbers after the fixes (every one traceable):**

| Number | Value | Source |
|---|---|---|
| League slots | 234 (13 × 18) | TEAMS.md / SIGNING_PROPOSALS.md |
| Roster rows | **218** | roster.csv / roster.json, counted after fix |
| Named rows | **105** (83 OWNED, 21 IN FLIGHT, 1 QUEUED) | roster.csv status count |
| GAP rows | **113** | roster.csv status count |
| Rows still missing | 16 net (Cutters 17 short + HellHounds 1 short − Carolina 2 spare) | per-team table in COUNT_RECONCILIATION.md §1 |
| Owned girls (library) | 184 | MASTER_REGISTRY.md row count |
| In flight / queued / not owned | 55 / 48 claimed (49 counted) / 1 (Dani Vega) | MASTER_REGISTRY.md; COUNT_RECONCILIATION.md §4 item 3 |

Per team after fix: Atlanta 18/0, Beach Queens 9 named/9 GAP,
Bunnies 0/18, Cairo 11/7, Carolina 20/0, Florida 12/6, Jersey 0/18,
Goths 0/18, Salem 2/16, San Antonio 5/13, Mythics 10/8, Cutters 1 row,
HellHounds 17 rows (named/GAP split per team in the reconciliation doc).

## 4. DANI VEGA HUNT — the model is identified; the pull route is the RenderHub account run

Who she is (repo records): "Dani Vega" is the working original name for
a fan-made **"Lucia"** model by **Mr shub** on RenderHub — black tank,
denim shorts, red bandana, street type, SF/WR (INDIVIDUAL_NAMES.md #18;
CREATORS.md §15; MASTER_REGISTRY.md §19). She is not in downloads/ and
was never put in RENDERHUB_QUEUE.md — a paperwork gap, not a missing
model.

What exists, verified 2026-12-07:
- **The exact listing: "Lucia GTA 6 Fan-Made 3D Character Model" by
  Mr shub, RenderHub** — recorded in the boss's own screenshot catalog
  (EXHAUSTIVE_SCREENSHOT_LIST.md, item 1864_4) as a **"Free 3D Model"**,
  5.0 stars / 2 ratings, category Characters → Female Characters; the
  screenshot cut the URL off at `renderhub.com/mr-shub/lucia-…`
  (GET_FILES_LIST.md likewise lists her as a free model, "check license
  on the page before download"). Price per the record: **$0**.
  Licence: not stated in any record — must be read on the page at pull
  time (Mr shub's other fan-inspired listings carry "personal use only,
  no commercial use or redistribution" notes, so this check matters).
- **Live check today:** Mr shub's RenderHub store is live (his other
  products fetched fine), but the Lucia page itself did not surface in
  any web search index and could not be fetched directly — search
  engines return his other products and other makers' Lucias only.
  So: the listing existed and was free when the boss screenshotted it;
  its availability *today* can only be confirmed signed-in on
  RenderHub. That is the already-planned RenderHub account run
  (account Fmmgmars, 5 items/day — MASTER_SOURCE_MAP.md route #2),
  which is a browser/sign-in job for the parent, not something this
  pass could complete. Nothing was bought; nothing was downloaded.
- Alternatives found (all **paid → list-only** under the free rule):
  Dawid123123213123 "Lucia Caminos GTA 6 Full Body Rigged" RenderHub
  $53.10; "Lucia Caminos Female Character Rigged" RenderHub $39.00;
  CGTrader "Realistic GTA VI Lucia Caminos" (paid); Dumitas "Lucia for
  Genesis 8 Female" via Patreon shop (paid; outfit matches — black
  tank, bandana, jean shorts); Sketchfab yd3dart Lucia (contact the
  maker, no free download). A free CC-Attribution Sketchfab "Lucia
  From GTA 6 rip" also exists but it is a claimed game rip, not the
  fan-made model, and the league's own GET_FILES_LIST excludes GTA 6
  rip material — not a route.
- Searches run: `"Dani Vega" 3D model download Blender`; `smutbase
  "Dani Vega"`; `renderhub "Mr shub" Lucia`; `renderhub.com mr-shub
  "Lucia" GTA fan made`; `"Lucia" "red bandana" black tank denim
  shorts RenderHub`; `"mr-shub" renderhub lucia OR gta OR bandana`;
  `"Lucia" GTA 6 fan made 3D model RenderHub blender rigged price`;
  plus a direct fetch of a live Mr shub product page. No SmutBase,
  GTA5-Mods or DeviantArt listing for this model exists in any result —
  RenderHub is the only source, exactly as the repo records say.

**Bottom line:** Dani Vega is gettable in principle — one free listing,
one maker, one store — and the only remaining step is confirming and
pulling her inside the signed-in RenderHub run, with the licence read
on the page first. If the page turns out delisted or paid now, she
stays list-only and the slot stays GAP.

## 5. PUSH STATUS — STAGED, WAITING ON ONE APPROVAL

- Local clone edits are complete and verified in
  ~/workspace/xxxsl-git (roster.csv, roster.json,
  TEAMS_FULL_ROSTERS.md, COUNT_RECONCILIATION.md), staged for push at
  ~/workspace/xxxsl-wiring/roster-push/.
- **Git transport from this machine is down**: three `git fetch`
  attempts against origin hung or died silently (the repo is ~1.3 GB
  in .git and main had moved exactly one commit, 2ea448c, which touches
  only builds/ roster copies — no overlap with these files).
- The fallback used all session — the connector's push-files onto main
  — was attempted for commit 1 (the three data files, with the mapping
  note in the message) and its **approval request timed out unanswered
  (approval_expired)**. Per the standing rule it was not retried.
  Commit 2 (COUNT_RECONCILIATION.md) was not attempted after that.
- **Commits landed: none yet.** The moment the approval is granted,
  two pushes land in order: (1) roster.csv + roster.json +
  TEAMS_FULL_ROSTERS.md, (2) COUNT_RECONCILIATION.md — then read-back
  verification via gh api (row count 218, zero old names) closes the
  item. Nothing else is outstanding on this job.
