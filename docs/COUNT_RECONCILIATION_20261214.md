# COUNT RECONCILIATION — 16 → 8 → 7, and 204 vs 234 (2026-12-14)

Boss asked 2026-12-14 12:26 CST: how did 16 in game become 7, why 204
not 234, what happened to the 30. Every number below is from a primary
file named beside it. No girl was lost; two different things were being
counted, and one model was removed on boss order.

## 16 → 8: sixteen shipped, eight were damaged by our exporter

`builds/siren_league_game/models/` holds exactly 16 shipped GLBs
(verified by directory listing 2026-12-14):
baker, bayonetta, cammy, esau, hsien_ko, karlach, laura_matsuda, lilith,
malevola, marisa, master_raven, menat, mileena, selene, thrud, tifa.

The fleet gate (registry/roster_master.json, state field) splits them:

- **IN-GAME PASS (8):** Baker, Esau, Hsien-Ko, Laura Matsuda, Lilith,
  Marisa, Mileena, Selene.
- **FAIL / REWORK (8):** Bayonetta, Cammy, Karlach (IN-GAME REWORK —
  gate PASS was only against a smaller prep copy; full source floor is
  496 bones / 6,687 keys), Malevola, Master Raven, Menat, Thrud, Tifa
  — each roster row notes "Shipped GLB FAILs the fleet gate —
  re-export queued."

Cause: the Dec-4 model wave went through a homemade exporter that
silently stripped bones/shape keys/textures (Tifa's shipped export lost
all 9,187 shape keys). The girls were never deleted — their damaged
GLBs still sit in models/ and their sources are intact (table below).
They stopped COUNTING when the gate started telling the truth.
16 shipped − 8 damaged = 8 gate-passed. That is the whole drop.

Three more Match-1 girls never shipped at all (too big for this
machine's memory): Lara Croft, Lady Dimitrescu, Millie. They are in
the export queue, not in the 16 and not in the 8.

## 8 → 7: Baker removed on boss order

2026-12-14 12:26 CST boss ordered Day of the Dead Baker out (too low
poly, not good enough for the game; he had said so days earlier).
8 − 1 = **7 in game**: Esau, Hsien-Ko, Laura Matsuda, Lilith, Selene,
Mileena, Marisa. Defect gate 7/7 on the remaining girls. Shadowheart
(boss-approved look) is the replacement; she counts only after export
+ gate PASS + solo proof.

## 204 vs 234: girls owned vs team slots — the 30 are empty slots

- **234 = league slots.** Repo `COUNT_RECONCILIATION.md` (reconciled
  2026-12-06/07): "Full league: 13 teams x 18 = 234 slots." The 13th
  team (Beverly Hills Bunnies) was confirmed Dec 6; older 12-team docs
  are stale. Roster data files held 218 rows (105 named, 113 GAP) at
  Dec 7; rows missing vs 234 = Cutters 17 short + HellHounds 1 short
  − Carolina's 2 spare rows = 16 net.
- **204 = girls owned.** `registry/ROSTER_MASTER.md` +
  `registry/roster_master.json` (2026-12-05): 197 source-library
  manifests (the Gerudo pack entry covers 2 girls) = 198, + Amira
  Haddad, Zuri Bennett, Petra Kovacs, Holly Kringle, Megami (Parvati),
  Tier Harribel = **204 owned**. Verified 2026-12-14: 197 manifest
  files on disk, 204 owned rows in the JSON, 327 total rows
  (204 owned + 121 tracked-not-owned + 2 mascot performers).
- **234 − 204 = 30.** Those are not lost girls. They are league slots
  with no owned girl to put in them yet. Filling every slot needs 30
  more owned girls than we have (the tracked-not-owned pool is 121
  names; the Dec-5 candidate slate of 20 was built for the older
  12-team/216 math and needs re-cutting for 234).

Honest footnote: repo COUNT_RECONCILIATION.md (Dec 6) also carries an
older "184 owned" filed-in-downloads count and says retire the 198
headline. The 204 (Dec 5, source-library scope) is the standing
denominator in current reports; the 184/204 scope difference is a
paperwork conflict between lanes, not 20 missing girls. Either way,
234 is slots, never a girl count.

## The damaged/queued girls — source state 2026-12-14

| Girl | Shipped GLB | Source now | Blend size |
|---|---|---|---|
| Karlach | 22 MB, REWORK | repo chunks `Karlach_model.rar.parts` 48/48 verified | 184 MB |
| Tifa | 85 MB, FAIL | repo chunks: blend 17/17 + textures v11 46/46 verified | 318 MB |
| Bayonetta | 278 MB, FAIL | repo chunks `Bayonetta_model.rar.parts` 10/10 verified | 439 MB |
| Thrud | 266 MB, FAIL | `Thrud_model.rar` LOCAL in downloads/; textures repo chunks 19/19 | 746/420 MB |
| Malevola | 146 MB, FAIL | `Malevola_textures.zip` LOCAL; blend in working-copy record | 30 MB |
| Cammy | 175 MB, FAIL | repo chunks `Cammy_textures.zip.parts` 14/14 verified | 47 MB |
| Menat | 208 MB, FAIL | repo chunks `Menat_model.rar.parts` 21/21 verified | 121 MB |
| Master Raven | 133 MB, FAIL | `Master_Raven_Tekken7_AD8.zip` LOCAL | 37 MB |
| Lara Croft | never shipped | textures mostly repo chunks (sotr 28/28, main outfit 15/15); extras + casual addon LOCAL | ~1.47 GB |
| Lady Dimitrescu | never shipped | repo chunks `Lady-Dimitrescu_model.blend.parts` 90/90 verified | 1.76 GB |
| Millie | never shipped | repo chunks `Millie_model.blend.parts` 29/29 verified | 543 MB |
| Shadowheart | never shipped | repo chunks: model blend 17/17 + textures 25/25 verified | 308 MB |

## Next exports, in order (first ≥3.4 GB RAM window)

1. **Shadowheart** — boss's Baker replacement, slot first (repo chunks).
2. **Master Raven** — 37 MB blend, source local, re-export.
3. **Sojourn** — 40 MB blend, repo chunks `Sojourn_model.zip.parts` 17/17.
4. **Widowmaker** — 47 MB blend, local.
5. **Mercy** — 48 MB blend, local. (Zarya, 50 MB local, is sixth.)

Count moves only on gate PASS + swap-in: 7 → 12 if all five pass.

## UPDATE 2026-12-14 12:45 CST — headline is 236 spots

Boss: stop headlining 204. 234 roster slots + 2 mascot performers
= **236 spots**; 204 owned and 327 tracked are supporting numbers.
In game **7/236**. The 327 are the approved/tracked list;
candidates (slate 20, mascot slate 31) and rejections (Wednesday
Addams, Franceska Mila Rose, Rodeo Belle, etc.) are outside it.
See docs/ACQUISITION_PLAN_20261214.md for the full audit.
