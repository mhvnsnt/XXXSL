# COUNT RECONCILIATION — XXXSL rosters, registry, and the audit

Reconciled 2026-12-06 from the files at main, HEAD `161924a` (Dec 6, 17:10 CST).
Updated 2026-12-07: open items #1 and #2 fixed in the data files (locked
renames applied; 72 missing roster rows added) — see the post-fix table
in §1 and the resolved items in §4.
Read: FULL_ROSTER_COUNT.md, MASTER_REGISTRY.md, TEAMS_FULL_ROSTERS.md,
LEAGUE_ROSTER_OFFICIAL.md, roster.csv, roster.json (counted row by row
from the files themselves, not from the old docs' arithmetic).
Also checked: TAGGED_ROSTER_AB.md, MODEL_AUDIT.md.
Nothing pushed, nothing merged, no repo files changed — this file is
staged for the parent to land after checking.

## THE TRUE NUMBERS GOING FORWARD

- **Girls owned (files on disk, distinct girls): 184**
- **In flight (a download run already has her): 55**
- **Queued (RenderHub queue + DeviantArt list): 48 entries claimed, 49 counted — see open item #3**
- **Not owned (named in records only): 1 — Dani Vega**
- **Named girls tracked in total: 288 claimed, 289 counted — see open item #3**
- **Roster rows in roster.csv / roster.json: 218 rows — 105 named, 113 GAP**
  (was 146 rows / 103 named / 43 GAP until the 2026-12-07 fix below)
- **Full league: 13 teams x 18 = 234 slots — 105 named (45%), 129 to fill**
- **Pass tryouts today (A-tag): 8 girls**

## 1. THE ROSTER TABLE (counted from roster.csv / roster.json — the two files agree exactly, row for row)

### POST-FIX TABLE — 2026-12-07 (current truth)

On 2026-12-07 the two open items #1 and #2 below were fixed in the data
files: the locked Dec 6 renames were applied to roster.csv, roster.json
and TEAMS_FULL_ROSTERS.md, and the four row-less teams got their 18-row
blocks. Recount from the fixed files:

| Team | Rows | Named | GAP |
|---|---|---|---|
| Atlanta Alphas | 18 | 18 | 0 |
| Beach Queens (was Dead or Alive Squad) | 18 | 9 | 9 |
| Beverly Hills Bunnies | 18 | 0 | 18 |
| Cairo Sphinxes (was Overwatch Squad) | 18 | 11 | 7 |
| Carolina Clothed's | 20 | 20 | 0 |
| Florida Fighters (was Fighting-Game Squad) | 18 | 12 | 6 |
| Jersey Cheerleaders | 18 | 0 | 18 |
| Portland Goths | 18 | 0 | 18 |
| Salem Witches | 18 | 2 | 16 |
| San Antonio Stars (was Resident Evil Squad) | 18 | 5 | 13 |
| Sleepy Hollow Mythics | 18 | 10 | 8 |
| The Cutters | 1 | 1 | 0 |
| The HellHounds | 17 | 17 | 0 |
| **TOTAL in roster.csv/json** | **218** | **105** | **113** |

Named by status: **83 OWNED, 21 IN FLIGHT, 1 QUEUED** (105 = 83 + 21 + 1).
The 72 added rows: Salem Witches 18 (Shadowheart OWNED and Morwenna
IN FLIGHT named from TEAMS.md's first-members list; the witch-empress
row stays GAP because NOCTHERIA's Salem-vs-Mythics dual-team call is
the boss's), Portland Goths 18 GAP, Jersey Cheerleaders 18 GAP,
Beverly Hills Bunnies 18 GAP. GAP types per team follow
SIGNING_PROPOSALS.md §§10–13 and TEAMS_FULL_ROSTERS.md's GAP-type lists.
Rows still missing against the 234 slots: 16 net — Cutters 17 short +
HellHounds 1 short − Carolina's 2 spare rows (234 − 218 = 16). Those
two partial blocks are a separate fix from the four no-row teams.

### PRE-FIX TABLE — 2026-12-06 (kept for the record)

| Team (name as written in roster.csv — old names, see note) | Rows | Named | GAP |
|---|---|---|---|
| Atlanta Alphas | 18 | 18 | 0 |
| Carolina Clothed's | 20 | 20 | 0 |
| Dead or Alive Squad (= Beach Queens) | 18 | 9 | 9 |
| Fighting-Game Squad (= Florida Fighters) | 18 | 12 | 6 |
| Overwatch Squad (= Cairo Sphinxes) | 18 | 11 | 7 |
| Resident Evil Squad (= San Antonio Stars) | 18 | 5 | 13 |
| Sleepy Hollow Mythics | 18 | 10 | 8 |
| The Cutters | 1 | 1 | 0 |
| The HellHounds | 17 | 17 | 0 |
| **TOTAL in roster.csv/json** | **146** | **103** | **43** |

Named by status: **82 OWNED, 20 IN FLIGHT, 1 QUEUED** (103 = 82 + 20 + 1).
So of the 103 named, 82 are actually on disk and 21 are still coming.

Four teams have NO rows at all in roster.csv/json (72 slots):
Jersey Cheerleaders (0 girls), Salem Witches (0 owned), Portland Goths
(0 owned), Beverly Hills Bunnies (no roster data).
The other missing rows: Cutters 17 short + HellHounds 1 short, less
Carolina's 2 spare rows = 16. Check: 72 + 16 = 88 missing rows, and
234 - 146 = 88. It adds up.

Thinnest first for hunting: San Antonio Stars 5/18, Beach Queens 9/18,
Mythics 10/18, Cairo Sphinxes 11/18, Florida Fighters 12/18.
Cutters 1/18, Jersey 0/18, Salem 0 owned, Portland 0 owned.

Note: roster.csv/json still use the OLD franchise-squad team names
(Dead or Alive, Overwatch, Resident Evil, Fighting-Game). The Dec 6
rename commit (eb9b0ba) renamed the team docs but did NOT update
roster.csv, roster.json, or TEAMS_FULL_ROSTERS.md. The rename still
needs applying to the data files, or the data files will keep
disagreeing with the team docs.

## 2. THE LIBRARY TABLE (counted from MASTER_REGISTRY.md — verified by direct table-row count: 184 owned rows)

| Group | Count |
|---|---|
| SmutBase Blender originals | 50 |
| More Blender originals landed Dec 3 | 16 |
| SFM-format girls | 3 |
| DAZ girls (RenderHub) | 9 |
| Atlanta Alphas (stock GTA) | 8 |
| Nivinha modded stock peds | 16 |
| Sims 4 girls | 4 |
| Named candidate peds (new girls only) | 2 |
| GTA add-on peds Batch 6 (new girls only) | 6 |
| GTA add-on peds Batch 7 | 11 |
| GTA add-on peds Batch 8 | 6 |
| Ped Collection girls | 25 |
| Carolina stock pool girls | 12 |
| itch.io free batch | 4 |
| K/DA ALL OUT pack | 5 |
| Landed but unfiled (Katarin, Selene Underworld, Paloma) | 3 |
| Rocketbox extras (Amira, Zuri) | 2 |
| Muscular + fat extras (Petra, Holly) | 2 |
| **OWNED total** | **184** |

Nude split of the 184 owned (counted from the registry's own nude
column): YES 102, BUILD 49, UNKNOWN 32, NO 1 (Petra — clothed kit only).
102 + 49 + 32 + 1 = 184. It adds up.

In flight: 55 (Batch D direct route 11 + Sketchfab/CGTrader run 44).
Queued: 48 entries claimed (33 RenderHub characters + 15 DeviantArt
entries) — but the DeviantArt table in the registry lists 16 rows,
so the counted total is 49 entries; see open item #3.
Not owned: 1 (Dani Vega).
Not counted as girls (correctly left out): 12 the Girls morph pack
(face morphs, not girls), Vocaloid skinpack (11 peds, unnamed in
records), morph-only queue items, the Mp Male gym-legs file, the Fat
Peds Pack (all 4 male).

## 3. EVERY OLD NUMBER, EXPLAINED

### "137 owned" (FULL_ROSTER_COUNT.md, Dec 3) — true for its date and its rules, but it is NOT the same count as 184
That file counted 137 SLOTS, and 8 of those slots are the same girl
counted twice:
- Named candidate peds: Ada Wong and Mai Shiranui are listed there AND
  in the Blender 50 (their second format) — 2 doubles.
- Batch 6: 2B, Lara Croft, and Jill Valentine are listed there AND in
  the Blender 50 (their GTA ped format) — 3 doubles.
- Ped Collection 2021: a second set of Summer Brooks' Beach 01 ped,
  the Hooker 02 set, and the Bartender 01 set are each counted there AND
  in their first section — 3 doubles.
So FULL_ROSTER_COUNT.md holds **129 distinct girls**, not 137.
Its own section sums (50+5+8+15+4+4+9+11+6+25) do add to 137, and its
nude split (YES 89 / BUILD 47 / UNKNOWN 1) also adds to 137 — the
arithmetic inside the file is right, the file just counts 8 girls twice.
Corrected distinct split: YES 82, BUILD 46, UNKNOWN 1 (= 129).

### "184 owned" (MASTER_REGISTRY.md, Dec 3 + Dec 4 extras) — the true number
184 - 129 = 55 girls, and every one of the 55 is accounted for:
- 16 more Blender originals landed Dec 3 (Assumi, Draenei, Gemma,
  Julie, Master Raven, FemHawke, Ingrid, Nualia, Caldreth, Malevola,
  Lady Dimitrescu, Mileena, Mei, Frieren, Midna, Zarya)
- 3 SFM girls (Hsien-Ko, Nani Pelekai, Female Dark Esau)
- 4 more DAZ girls (Selene HXD, Donna Ricci, Emmy Kessler, Laura Venn)
- 1 more Nivinha ped (Janet Pruitt)
- 3 more Ped Collection girls the old count missed (Yoga, Runner,
  Skater — Sana Iqbal, Zoe Lindgren, Romy Castellano)
- 12 Carolina stock-pool girls who have no mod file and so were never
  in the 137 (Fitness 01/02, SouCent 03, FatBla, FatCult, FatWhite,
  SouCent M, GenHot 01, Princess, Golfer, SouCent 01, SouCent 02)
- 4 itch.io girls (Pippa, Raven, Wren, Huntress)
- 5 K/DA pack girls (Ahri, Akali, Evelynn, Kai'Sa, Seraphine)
- 3 landed-but-unfiled girls (Katarin, Selene Underworld, Paloma)
- 2 Rocketbox girls landed Dec 4 (Amira Haddad, Zuri Bennett)
- 2 muscular/fat extras landed Dec 4 (Petra Kovacs, Holly Kringle)
16+3+4+1+3+12+4+5+3+2+2 = 55. It adds up exactly.
In plain words: the 137 was a Dec 3 snapshot that only counted girls
with mod files in its audit sections. The 184 is the same library after
the Dec 3 landings, the stock pool girls with no mod file, and the
Dec 4 extras — with the double-counts removed.

### "198 owned" (Dec 4 audit, GAME_STATUS_AND_PHASES.md §12) — RETIRE IT
No file at main supports 198. The audit's own breakdown does not even
add to it: 72 + 124 + 1 = 197, not 198 — the audit is off by one inside
its own sentence. The itemized registry count is 184 (verified by
direct row count), and MODEL_AUDIT.md holds no 198 total either
(its only "198" is 198 .ytd files inside one pack listing).
The registry itself mentions a "headline library count" of 198 before
the Rocketbox/Petra landings, when its own owned count was 180 — a gap
of 18 that no file explains. Most likely the audit counted files on
disk anywhere (including unfiled/partial landings) while the registry
counts distinct girls filed in downloads/ — but that is an inference,
not something the files prove. Use **184** going forward. What would
settle the 18 for good: a fresh physical listing of downloads/ plus
browser_downloads/ counting distinct girls on disk.

### "72 READY, 124 PARTIAL, 1 NO-SOURCE" (Dec 4 audit) — RETIRE IT TOO
Same problem: the parts sum to 197, not 198, and the split matches
nothing in the files. The registry's real split is YES 102 / BUILD 49 /
UNKNOWN 32 / NO 1. The words READY and PARTIAL are not defined in any
file read. Do not use 72/124 again until someone says what READY and
PARTIAL actually mean and shows the list.

### "146 rows, 87 named, 59 GAP" (Dec 4 audit §12) — the audit is wrong, the roster files are right
roster.csv and roster.json both say **146 rows, 103 named, 43 GAP**,
and TEAMS_FULL_ROSTERS.md (Dec 3) already said 103 named / 43 GAP —
so the roster was 103 before the audit was written. The difference is
exactly 16, and 16 is exactly the number of provisional Match-1
signings: 10 Atlanta call-ups (Tifa, Laura, Bayonetta, Menat, Marisa,
Jinx, Master Raven, Black Widow, Lara Croft, Wonder Woman) + 6
HellHounds signings (She-Hulk, Thrud, Lady Dimitrescu, Female Dark
Esau, Evelynn, Selene). The audit almost certainly counted those 16
provisional girls as unfilled, because their permanent tryout builds
are still owed — but the audit never says that, so this is an inference
from the arithmetic, flagged as such. Use **103 named / 43 GAP**.

### "288 named girls tracked" (MASTER_REGISTRY.md totals) — 289 by direct count
184 owned + 55 in flight + 48 queued + 1 not owned = 288, as the file
says. But see open item #3: the DeviantArt table lists 16 rows, not
15, so the counted queued total is 49 and the counted grand total is
289. The file's own 48/288 is right only if one DeviantArt row does
not count — and the file never says which one.

### "198 → 200 → 202 headline library count" (MASTER_REGISTRY.md §§20–21) — RETIRE WITH THE 198
The Rocketbox 2 and Petra/Holly 2 are real and are already inside the
184. The true owned sequence is 180 → 182 → 184. The 198/200/202
headline inherits the unexplained 198, so it goes with it.

### "8 pass tryouts today" — CONFIRMED, no discrepancy
TAGGED_ROSTER_AB.md A-tag lists exactly 8: MP Female, Beach 01,
Beach 02, Topless 01, Stripper 01, Stripper 02, StripperLite,
Bodybuilder. LEAGUE_ROSTER_OFFICIAL.md lists the same 8 as the
immediate qualifiers. No conflict anywhere.

### "12 teams / 144 slots" vs "13 teams / 234 slots" — both are right, for different dates
The Dec 3–4 docs were built for 12 teams (144 roster slots, 144 kit
designs). The 13th team, Beverly Hills Bunnies, was confirmed Dec 6.
Going forward it is 13 teams, 234 slots, 156 kit designs. Any doc that
still says 12 teams / 144 is stale, not wrong for its date.

## 4. OPEN ITEMS (small, named, each with its fix)

1. **RESOLVED 2026-12-07 — Roster data files carried the old team
   names.** The Dec 6 locked renames (Beach Queens / Cairo Sphinxes /
   San Antonio Stars / Florida Fighters) are now applied to
   roster.csv, roster.json, and TEAMS_FULL_ROSTERS.md; a grep for the
   four old squad names across all three files returns zero. Mapping:
   Overwatch Squad = Cairo Sphinxes, Dead or Alive Squad = Beach
   Queens, Resident Evil Squad = San Antonio Stars, Fighting-Game
   Squad = Florida Fighters (TEAMS.md, locked Dec 6, 2026).
2. **RESOLVED 2026-12-07 — Four teams had no roster rows at all.**
   Jersey Cheerleaders, Salem Witches, Portland Goths, Beverly Hills
   Bunnies now have their 18 rows each in roster.csv/json (72 rows
   added; roster files now cover all 13 teams). Still open as a
   separate item: the Cutters (1 of 18 rows) and the HellHounds
   (17 of 18 rows) partial blocks — 18 rows short, 16 net against
   Carolina's 2 spare rows.
3. **Queued count is 48 or 49 — one DeviantArt row unexplained.**
   The registry's §18 DeviantArt table lists 16 rows (Claudia,
   E-Girl Vamp 2.0, Bloody Queen, Satanic Witch, Werewolf Girl,
   Ikumi Pastel Goth, G-O-T-H-I-C Pack Girls, TDA Pastel Girl,
   Pastel Winter Aoki, Arisa, AliSato Witch, TDA Witches Pack,
   Witch Meen, Female Plus 2.0, Ella, Kameo) but the header and totals
   say 15 entries. Fix: one line saying which row is the extra one
   (or that the header should read 16), then queued = 49 and grand
   total = 289.
4. **Registry §9 header says "9 girls" but the section holds 8.**
   Batch 6's table has 6 rows; with Jill's and Lara's second formats
   that is 8 distinct girls, not 9. The extra 1 is most likely the
   second fan-made Lucia ped model counted as a girl, against the
   section's own "2 models, 1 girl" note. Fix: change the header to 8.
   The 184 total is still right — this is a label error only.
5. **The audit's 198 (and the 18 behind it) is unexplained.**
   Retired above. If anyone wants it back, the proof owed is a fresh
   physical listing of downloads/ + browser_downloads/ naming the 14
   girls the registry does not count (198 - 184 = 14).

## 5. SOURCES USED
- FULL_ROSTER_COUNT.md (Dec 3) — 137 slots, YES 89 / BUILD 47 / UNKNOWN 1
- MASTER_REGISTRY.md (Dec 3, §§20–21 Dec 4) — 184 owned, 55 in flight,
  48 queued, 1 not owned, 288 tracked
- TEAMS_FULL_ROSTERS.md (Dec 3) — 103 named / 43 GAP, per-team GAP types
- LEAGUE_ROSTER_OFFICIAL.md (Dec 2) — the 8 immediate qualifiers
- roster.csv + roster.json (main @ 161924a) — 146 rows, counted directly:
  103 named (82 OWNED, 20 IN FLIGHT, 1 QUEUED), 43 GAP
- TAGGED_ROSTER_AB.md (Dec 2) — A-tag 8 confirmed
- MODEL_AUDIT.md — checked, holds no competing total
- GAME_STATUS_AND_PHASES.md §12 (Dec 4 audit) — the 198 / 72 / 124 / 1
  and 87 / 59 figures being corrected here
