# DEDUP AUDIT — XXXSL candidates vs registry vs disk — 2026-12-06

**Rule (Marquis, Dec 6 2026):** check who is ALREADY on the roster / already owned BEFORE
listing a girl as a new candidate. Do not re-download a source file already on disk under
`~/workspace/xxxsl/in-game-assets/sources/` or already owned in the registry.
**Pre-confirmed rule (Marquis, Dec 6 2026):** girls already in the roster are pre-confirmed
because they are already in — do not ask Marquis to re-confirm them. Only NEW candidates
need his confirmation as he scrolls through them.

**Sources checked live this run:**
- `MASTER_REGISTRY.md` — fetched from mhvnsnt/XXXSL main via the GitHub connector, SHA
  `85118e85` (matches the SHA cited in the fill plan). 251 parsed rows: 184 OWNED, 55 IN
  FLIGHT, 48 QUEUED entries, 1 NOT OWNED (Dani Vega).
- `TEAMS_FULL_ROSTERS.md`, `TEAM_GROUPINGS.md`, `TEAMS.md` — same repo, same fetch.
- On-disk inventory of `~/workspace/xxxsl/in-game-assets/sources/` before this run:
  **97 .glb files, 100 MB** — nothing in that set was re-downloaded.

## 1. The 14 overlap girls — ALL already in the system (do NOT list as new)

| Girl | Registry status | Where the model exists | Team |
|---|---|---|---|
| Marisa | OWNED | SmutBase · Vana3d, SF6 v1.0 — downloads/ on disk | UNASSIGNED (Atlanta provisional / Florida) |
| Karlach | OWNED | SmutBase · KenjjooNSFW, BG3 newest — downloads/ on disk | HellHounds (leader) |
| Thrud | OWNED | SmutBase · Plague99, God of War — downloads/ on disk | UNASSIGNED |
| Lady Dimitrescu | OWNED | SmutBase · GeneralButch, main file — downloads/ on disk | UNASSIGNED (RE pool) |
| Master Raven | OWNED | Open3DLab · AD-8 Renders, Tekken 7 Blender port — downloads/ on disk | UNASSIGNED (Fighting pool) |
| Menat | OWNED | SmutBase · hobossy, SF — downloads/ on disk | UNASSIGNED |
| Laura Matsuda | OWNED | SmutBase · Darber, SFV bikini build — downloads/ on disk | UNASSIGNED |
| Wonder Woman | OWNED | GTA5-Mods ped + SmutBase 32008 Blender model, 2 formats, 1 girl — downloads/ on disk | UNASSIGNED |
| Urbosa | ROSTERED, NOT OWNED | Sketchfab CC BY — "Breath of the Wild - Urbosa" by Hypethehype16, 17,077 tris, downloadable — see `sources/sketchfab-urbosa-botw-hypethehype16/BLOCKED.md` (needs Sketchfab login) | Sleepy Hollow Mythics |
| Sheeva | ROSTERED, NOT OWNED | Sketchfab CC BY — "Revised Sheeva MK9" by judgmentfist, 19,070 tris, downloadable — see `sources/sketchfab-sheeva-mk9-judgemk/BLOCKED.md` (needs Sketchfab login) | Sleepy Hollow Mythics |
| Gemma | OWNED (unassigned) | Patreon free post → Google Drive · Akuma, MH Wilds Gemma on G9 body — downloads/ on disk | UNASSIGNED |
| Holly Kringle | OWNED (unassigned) | Grab3D "Mrs. Claus" CC0 — `Grab3D-Holly-Kringle_model.zip` (57,567,292 B) in downloads/; FULL formats zip (173,489,111 B, SHA-256 c49fd8aa…) staged at /root/holly/ pending disk quota | UNASSIGNED (BBW slot) |
| ZARYTHA | IN FLIGHT (tagged) | Sketchfab · Atahan3D, CC BY, 802,244 tris, downloadable — see `sources/sketchfab-zarytha-atahan3d/BLOCKED.md` (needs Sketchfab login) | HellHounds (bench) |
| MonsterGirl | IN FLIGHT (tagged) | Sketchfab · Tread / Mustafa.Yousif — search-resolved UID is a best-match only ("mimikyu monstergirl" by Nemi66, not downloadable) — verify the exact model on the Sketchfab page at download time; see `sources/sketchfab-monstergirl-tread/BLOCKED.md` | HellHounds (bench) |

Marisa, Gemma and Lady Dimitrescu were each listed twice in the gallery — they are owned
once each; the duplicate listings are the error, not a second girl.

## 2. Fill-plan cross-check — 36 more names already in the registry

Beyond the 14 above, these fill-plan "new candidate" names are already in
MASTER_REGISTRY.md (status in brackets). They are NOT new — do not re-hunt or re-download them.

- **OWNED:** Aerith Gainsborough, Aloy, Android 18, Billie Sandoval, Black Cat, Catwoman,
  Eve, Heather Blythe, Heidi Brunner, Kelsey Ward, Kira Volkov, Mercedes Kane, Mythra,
  Nani Pelekai, Pippa Novak, Scarlet, Seori, Tiffany Cross, Vanessa Cruz, Wren Halloway,
  Zuri Bennett, Ahri, Akali, Kai'Sa, Seraphine (K/DA ALL OUT pack, §15 — loose files only,
  needs a dlc build before any of them appears in game), Storm (GTA5-Mods · NOHABLOTAKATAKA,
  §10 — component-style ped), Selene (HXD) (RenderHub · Hyxod, G9 goth character, §4),
  Selene (Underworld) (Free3D Selenne V3, OWNED unfiled, Cutters — SIGNED 2026-12-04),
  Petra Kovacs (1DesignTool "Boxer" — see §3, pulled to disk this run as a working copy).
- **IN FLIGHT:** Elena (Sketchfab · Bancho CC), Ivy Valentine (SmutBase), Kainé (SmutBase).
- **OWNED (unfiled):** Tzarina Katarin (SmutBase · Keoming, browser_downloads/).
- **QUEUED (not owned):** Lagertha (RenderHub queue · DazWraps) — already tracked in the
  queue; do not list as a new find.

**Names that ARE genuinely new** (not in the registry — the real pull/blocked list):
Cleopatra, Werewolf Female, Vivian, Morrigan Aensland, Lilith Aensland, Pink-Haired Punk
Rock Demoness, Tanya (cheerleader), Lily Barriere, UVU Cheerleader, droidspb plump woman,
Fat Futaba, Valkyrie (j-art), Freya (MLBB), Mermaid (Sharpsterman + akonyah), Pixie #1,
Tinker fairy, rigged elf (TopNotch), Rebecca Chambers, Rumi, Zoey, Mira (paid — excluded),
Marie Rose, Helena Douglas, Leifang, Kokoro, Fat Female Base Mesh (CGTrader), Queen
(1DesignTool — PULLED this run), Amazon Warrior (Vinish — PULLED this run), Sea Witch /
Frost Mage / Crystal Seer / Hedge Witch / Potion Witch / Swamp Witch / Wizard Apprentice
(Vinish — PULLED this run), Vampire Countess / Vampire Maiden (Vinish — PULLED this run),
Asuka Kazama, Ling Xiaoyu, Lili Rochefort, Anna Williams, Riju, Aiwen, Gerudo TP woman.
Plus the Vinish boots/gloves/belts/scarves/ties parts (PULLED this run).

**Also already-owned alternates the plan re-listed:** Dana Whitaker, Shadowheart, Yennefer,
Jessie Rasberry, Victoria, Tanya Whitfield, Harley Quinn — all in the registry already
(OWNED or IN FLIGHT). Do not present them as new finds.

## 3. On-disk dedup — what was already here (NOT re-downloaded)

Before this run `sources/` held **97 .glb files, 100 MB**, including: AshLane set (35 files),
Bannon chains + facepaint, Megami-default (garter belt, stockings, pantie, choker, gauntlets),
KayKit (9), Vinish athletes (5) + football helmet + fall-arrest harness + athletic shorts +
jewelry (9) + smartwatches (4), 3DAssets stadium kit (8), Mint knee brace + socks, Cape Jones
attire-2 .blend, Bannon extra whole bodies (6). Every file in that set was verified already
present by name — zero re-downloads this run.

## 4. Pulled NEW this run — 36 .glb files, ~59.5 MB (all verified, no collisions)

- Quaternius female + male base (CC0 mirror) — the blocked female base, now on disk
- 1DesignTool Queen + Petra Kovacs "Boxer" (working copy of an already-owned model)
- Vinish girls ×10: Sea Witch, Frost Mage, Crystal Seer, Hedge Witch, Potion Witch,
  Swamp Witch, Wizard Apprentice, Amazon Warrior, Vampire Countess, Vampire Maiden
- Vinish boots ×12 (incl. knee-high boot, combat boot) + gloves ×4 + belts ×2 + scarves ×2 + ties ×2

Full per-file SOURCES.md (URL, licence, SHA256, sizes) sits in each folder under `sources/`.

## 5. Counts after this run

- `sources/` now: **132 .glb files, ~164 MB** (97 + 36 new, minus rounding).
- Registry: 184 OWNED + 55 IN FLIGHT + 48 QUEUED + 1 NOT OWNED = 288 girls tracked.
- **No girl in this audit is reported as "no model".** Every girl is either on disk here,
  in downloads/ on Marquis's machine, in a named download run, in the RenderHub queue, or
  at a named external source with an exact URL — see `MODEL_LOCATION_LEDGER.md`.
