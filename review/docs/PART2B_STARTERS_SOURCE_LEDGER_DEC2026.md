# Part 2B — Starter Source Ledger (all other teams) — Dec 6, 2026

**Marquis's correction, Dec 6, 2026 — applied here:** do NOT say a girl has "no game
model" as if the model does not exist. The model IS there — in the source library /
downloads / external source — it just has not been put into the game yet, and it is
not in the repo yet. Every girl below is therefore listed as **"model exists at
[source], not yet imported / exported / pushed"**, with the exact source location
and the exact step still to do. A GAP row (no girl named yet) is the only thing
listed as having no girl — and even there the free filler candidate is named.

**Scope:** starters first (football 11 + basketball 5, mostly the same girls) for
HellHounds, Sleepy Hollow Mythics, Carolina Clothed's, Beach Queens, Florida
Fighters, The Cutters, Portland Goths, Salem Witches, Jersey Cheerleaders,
Beverly Hills Bunnies. **NOT in scope:** Marisa, San Antonio Stars, Cairo
Sphinxes, Atlanta Alphas starters (other jobs). **NOT in scope:** the Part 1 audit.

**Sources read live Dec 6, 2026 (no clone):** `roster.csv` (146 rows),
`models_source_library/SOURCE_LIBRARY.md`, `MASTER_REGISTRY.md`,
`TEAM_GROUPINGS.md`, `TEAMS_FULL_ROSTERS.md` (all mhvnsnt/XXXSL main, via
`gh api`), the Dec 5 export audit (`~/workspace/xxxsl-model-export-audit-2026-12-05.md`),
the Dec 6 overlap audit (`~/workspace/xxxsl/candidates-visual/overlap-audit.md`),
and the 8 in-scope export manifests re-fetched live from
`builds/siren_league_game/models/manifests/` (see §1). Nothing written to GitHub
yet by this job — push is a separate step at the end.

**Where "the model" lives, in general:** the repo holds paperwork + manifests
only. The real source files live on the builder's disk under
`downloads/` (gitignored) and working copies under `renders/` / `.girlwork/`
— e.g. manifest source paths read `/home/hatch/workspace/gta6-sports-league-mod/downloads/...`.
That folder does **not** exist on this VM (checked Dec 6 — no `~/Downloads`,
no `~/gta6-sports-league-mod`). So on this VM the honest build route is:
**kit-fitted base-body export** on the real, rigged Vinish Gymnast (CC BY 4.0,
already on disk) in locked team colours — the same proven route as the Stars
kit v3 — with a per-girl README naming her true source file and the swap step
still owed. The base-body export is labelled as such in every folder; it is
never presented as her own face/body.

**Pre-confirmed rule (Marquis Dec 6, 2026):** girls already in the roster are
pre-confirmed because they are already in — do NOT ask Marquis to re-confirm
them. Only NEW candidates need his confirmation as he scrolls through them.
So: every rostered starter below is built as-is; only the PROPOSED assignments
(Cutters / Goths / Salem / Jersey / Bunnies — teams with no roster doc) and the
free GAP fillers need Marquis's pick.

**Outfit math (Marquis Dec 6, 2026):** 901 combinations per girl (5 kit cuts x
6 colorways x 3 logos x 5 lingerie x 2 gear = 900 + 1 bare) is COMBINATIONS,
not pieces to build — real work is per part, about 35 parts. The core render
set is **15 per girl** (5 views x 3 states: bare / kit / variant) — that is
what the builder produces per girl.

**Gerudo total (Dec 6, 2026):** 6 Gerudo girls, all free — Savera + Tamira
already owned (Mythics, inside the Gerudo pack), Urbosa rostered not owned
(Sketchfab CC BY exact free), Riju (Sketchfab CC BY), Aiwen, Gerudo TP woman.
Total characters when all gettable are in: 200 named + 37 new gallery + 3
Gerudo new = 240, vs 234 slots. Note for §3: "Gerudo Lady 1 / 2" in the roster
are the pack ladies (Savera + Tamira) — see the Gerudo rows below.

## 0. DE-DUP FIRST — the 14 overlap girls (Dec 6 overlap audit)

No girl below is presented as a new find if she is already in the system.
Gallery duplicates: Marisa, Gemma, Lady Dimitrescu each appeared twice.

| Girl | Already in the system as | In THIS job |
|---|---|---|
| Marisa | Owned + assigned, Atlanta provisional Line starter, EXPORTED (181.3 MB) | OUT OF SCOPE (Atlanta) — not rebuilt, not listed as new |
| Karlach | Owned + assigned, HellHounds QB/PG captain, EXPORTED (see §1) | VERIFY ONLY (§1) — not re-exported |
| Thrud | Owned + assigned, HellHounds Line starter, EXPORTED (see §1) | VERIFY ONLY (§1) — not re-exported |
| Lady Dimitrescu | Owned + assigned, HellHounds deep-threat starter, NOT exported (export OOM — bigger-RAM pass owed) | BUILD (base-body kit fit) + ledger source below |
| Master Raven | Owned + assigned, Atlanta provisional, EXPORTED | OUT OF SCOPE (Atlanta) |
| Menat | Owned + assigned, Atlanta provisional, EXPORTED | OUT OF SCOPE (Atlanta) |
| Laura Matsuda | Owned + assigned, Atlanta provisional, EXPORTED | OUT OF SCOPE (Atlanta) |
| Wonder Woman | Owned + assigned, Atlanta provisional bench, NOT exported | OUT OF SCOPE (Atlanta) |
| Urbosa | Rostered Mythics Line starter, NOT owned (Sketchfab run dead) | BUILD (base-body kit fit) + ledger source below |
| Sheeva | Rostered Mythics Line/C starter, NOT owned (Sketchfab run dead) | BUILD (base-body kit fit) + ledger source below |
| Gemma | Owned + UNASSIGNED (Patreon free post → Drive, G9 body) | NOT a new find — owned-unassigned; contested Cairo tank 1 vs Stars brute 2 (boss call). NOT built as a starter here — she has no starter slot in scope |
| Holly Kringle | Owned + UNASSIGNED (Grab3D "Mrs. Claus" CC0) | NOT a new find — owned-unassigned; boss call owed (Beach Queens big grappler, look clashes). NOT built as a starter here |
| ZARYTHA | In-flight registry tag, HellHounds bench (Sketchfab Atahan3D) | NOT a starter — bench only, nothing on disk. Listed under HellHounds bench, not rebuilt as new |
| MonsterGirl | In-flight registry tag, HellHounds bench (Sketchfab Tread) | NOT a starter — bench only, nothing on disk. Listed under HellHounds bench |

## 1. ALREADY EXPORTED IN-GAME — VERIFY ONLY, do NOT re-export (8 in scope)

Manifests re-fetched live Dec 6, 2026 from
`builds/siren_league_game/models/manifests/<girl>.json` + `.glb.import`
receipts in `builds/siren_league_game/models/`. The `.glb` files themselves
are on the builder's disk only — **not on this VM, not in the repo** — so
"verify" here means: manifest + import receipt confirmed in the repo, sizes
and bones as recorded. Getting the actual `.glb` bytes into the repo is a
push step owed by the builder's disk, not something this VM can do from a
receipt. (Where the manifest size and the Dec 5 audit disagree, both numbers
are shown — the manifest is the repo's own record.)

| Girl | Team / slot | Manifest .glb size | Source .blend (builder disk) | Notes |
|---|---|---|---|---|
| Karlach | HellHounds QB/PG captain | 22,278,664 B (~21.2 MB) | `karlach_rb.blend` | Clean. `.glb.import` receipt exists. |
| Mileena | HellHounds Line/edge, SG | 106,365,128 B (~101.4 MB) | `MileenaMKX_v2.2.blend` | Clean. Receipt exists. |
| Malevola | HellHounds WR, SF | 146,002,412 B (~139.2 MB) | `Malevola_model.blend` | 1 outfit texture source-missing (maker's pack). Receipt exists. |
| Lilith (Diablo 4 v2.0) | HellHounds TE, PF | 19,967,868 B (~19.0 MB; Dec 5 audit listed 41.1 MB — mismatch, re-export may differ) | `Lilith-V2_model.blend` | Height in manifest 5.99 m (Diablo scale — game scales her down). Receipt exists. |
| Thrud | HellHounds Line | 313,208,796 B (~298.7 MB) | `thrud_work.blend` | Big file — editor import on this VM OOMs (unproven import). Receipt exists. |
| Female Dark Esau (Shesau) | HellHounds Edge | 36,483,828 B (~34.8 MB; Dec 5 audit listed 28.3 MB — mismatch) | `esau_wired.blend` | Was flat-shaded, fixed Dec 4. Receipt exists. |
| Cammy | Florida Fighters WR, SG | 175,239,292 B (~167.1 MB) | `Cammy_model.blend` | Renders pale/white in-game (open material problem). Receipt exists. Hub girl + Florida starter. |
| Selene (Underworld) | Cutters, unslotted (team forming) | 28,068,684 B (~26.8 MB; audit said 28.1 MB) | `selene_rigged.blend` | 55 bones, manifest 55/55. NO `.glb.import` receipt — exported after the last import pass. Needs a Godot import run to close. |

All 8: **model exists, exported, not yet in the repo as bytes.** Step owed: push
the `.glb` bytes from the builder's disk via the GitHub API (no clone) + a fresh
Godot import run for Selene (and a re-import check for Thrud on bigger memory).

## 2. HELLHOUNDS — starters (11 unique; 6 exported §1, 5 to build)

Colors: black #101010 / hellfire-red #E8381C / bone-white #EDE6D6. Captain: Karlach.

| Girl | FB / BB | Roster status | TRUE SOURCE — model exists at | Export status + step still to do |
|---|---|---|---|---|
| Karlach | QB / PG | IN FLIGHT in roster.csv (lags audit — Batch D landed + exported) | SmutBase · KenjjooNSFW — `karlach/src/ G8F V4 FINAL blend + 211 files` | EXPORTED — verify only (§1) |
| Millie | RB / Bench | IN FLIGHT | SmutBase — `millie/src/Millie_model.blend` (new) | NOT exported — export OOMs on this VM (bigger-RAM pass owed for her own file). BUILD base-body kit fit now; own-file export when RAM allows |
| Malevola | WR / SF | OWNED | SmutBase · Fryps — `malevola/src/Malevola_model.blend` | EXPORTED — verify only (§1) |
| Succubus 4K | WR / Bench | IN FLIGHT | Sketchfab · BRANDON-KRANAWAY — `'4K SUCUBO NUDE'`, Sketchfab CC. **NOT the same model as** registry's Succubus (ÜNAL) or gallery's Succubus (ksenleo) — three different succubus models | NOT owned — Sketchfab/CGTrader download run is DEAD (sign-in blocked), nothing on disk. BUILD base-body kit fit now; unblock = Sketchfab sign-in/token, or adopt the free Succubus (ksenleo, CC BY) as the same slot |
| Lilith (Diablo 4 v2.0) | TE / PF | IN FLIGHT | SmutBase · Vana3D — `lilith_v2/src/ blend + most textures` | EXPORTED — verify only (§1) |
| Lilith REWORK (Diablo 4) | Line / C | IN FLIGHT | SmutBase · Plague of Humanity — archives (743 MB) fully inventoried; **extraction quota-blocked** | NOT exported — extraction + bigger-RAM export pending disk room. BUILD base-body kit fit now |
| Mileena | Line/edge / SG | IN FLIGHT | SmutBase · Mavixtious — MKX v2.2, model-wave extraction | EXPORTED — verify only (§1) |
| She-Hulk | Line / — | OWNED | GTA ped · TheFuumaSage — giant brute slot 1 (MATCH 1 signing Dec 3) | NOT exported — GTA ped on builder disk (`builds/gta_batch_1/` staging pattern); needs the CodeWalker/Sollumz ped pass (Marquis go-ahead owed per Dec 5 audit). BUILD base-body kit fit now |
| Thrud | Line / — | OWNED | SmutBase · Plague99 — `thrud/src/Thrud.blend` | EXPORTED — verify only (§1) |
| Lady Dimitrescu | Deep threat / — | OWNED | SmutBase · GeneralButch — `downloads/Lady-Dimitrescu_model.blend` (loose) | NOT exported — export OOMs on this VM (bigger-RAM pass owed). BUILD base-body kit fit now. NOT a new find (see §0 — she was listed twice in the gallery) |
| Female Dark Esau | Edge / — | OWNED | SFMLab · VoidWillow — `sfm/esau.blend` (converted) | EXPORTED — verify only (§1) |

Bench (not starters, for completeness — 1 open spot is Selene's old fanged-monster
bench slot): Baker (OWNED, EXPORTED 0.3 MB, 25-bone stylised rig — cannot use shared
clips), Cerberus / Lucifer / Beelzebub (Helltaker, Sketchfab run, in flight),
Hsien-Ko (EXPORTED 60.4 MB re-export), Evelynn (OWNED, K/DA GTA ped),
ZARYTHA + MonsterGirl (in-flight tags, §0 — nothing on disk).

**HellHounds build list (this job): Millie, Succubus 4K, Lilith REWORK, She-Hulk,
Lady Dimitrescu — 5 girls.**

## 3. SLEEPY HOLLOW MYTHICS — starters (7 named + 4 GAP starter slots)

Colors (proposed): midnight-forest green #1E3A2A / pumpkin-orange #E8762C / cream #F2E8CF.

| Girl | FB / BB | Roster status | TRUE SOURCE — model exists at | Export status + step still to do |
|---|---|---|---|---|
| Assumi | QB / PG | OWNED | SmutBase · Mustard — `assumi/src/Assumi_v2_Mustard.blend` | NOT exported. BUILD base-body kit fit now; own-file export from the builder's disk copy |
| Huntress Lite | RB / SF | OWNED | itch.io · AHTu20 — `huntress/src/ Huntress_Lite.glb + .fbx` (already a .glb!) | NOT exported to the game. BUILD base-body kit fit now; her own `.glb` is the closest own-file import of any Mythic — direct Godot import test owed |
| FemHawke | WR / SG | IN FLIGHT | SFMLab · Lazer81095 — `sfm/femhawke.blend` (converted) | NOT exported. BUILD base-body kit fit now |
| Gerudo Lady 1 | WR / Bench | IN FLIGHT | Open3DLab · deadvnytri — Gerudo pack `gerudo/Gerudo_Pack_deadvnytri.blend`. **Gerudo total, Dec 6: the pack ladies are Savera + Tamira, already OWNED (Mythics)** — "Gerudo Lady 1 / 2" are the pack's two named ladies, so this slot's model exists in the owned pack, not as a separate hunt | NOT exported. BUILD base-body kit fit now; confirm at export whether Lady 1 = Savera or Tamira (pack check owed) |
| Gerudo Lady 2 | Bench / Bench | IN FLIGHT | Same Gerudo pack (Savera + Tamira) | NOT exported. Bench — the second pack lady; same note |
| Female Draenei | TE / PF | OWNED | SmutBase · Mustard — `draenei/src/Female_Draenei_v7_Mustard.blend` | NOT exported. BUILD base-body kit fit now |
| Sheeva | Line / C | IN FLIGHT | Sketchfab · judgemk — MK9 Revised, ~7'6" four-armed Shokan, the giant slot | NOT owned — Sketchfab run dead, nothing on disk. BUILD base-body kit fit now; unblock = Sketchfab sign-in/token |
| Urbosa | Line / Bench | IN FLIGHT | Sketchfab — BOTW Gerudo champion, ~6'9", Sketchfab CC | NOT owned — Sketchfab run dead, nothing on disk. BUILD base-body kit fit now; unblock = Sketchfab sign-in/token |

GAP starter slots (no girl named yet — fillers are free gallery picks, NOT new finds
presented as owned):

| GAP slot | Free filler (gallery, Dec 6) | Filler source + licence |
|---|---|---|
| Line — amazon warrior | Amazon Warrior | Vinish, free CC BY (gallery). Roster has only a GAP type row, not this girl. **CONFIRMED Dec 6, 2026:** rigged woman, 1.74 m, auburn ponytail, teal tunic, bow + small axe, Idle/Walk/Run, same 17-bone skeleton, CC BY 4.0, no login. Direct file `https://vinish-models.pages.dev/roman-and-greek-warriors/amazon-warrior.glb` — **downloaded, on disk** at `sources/vinish-amazon-warrior/amazon-warrior.glb` (1,847,600 B, SHA256 `cae7edf1525bbbfda3b18c1e9dd901b5899846ad65bf7ab68348422e9cf4a99f`, SOURCES.md on file). Her own mesh can swap onto the Goths/Mythics kit. |
| Line — monster-girl power | Werewolf Female | Sketchfab · nova3.com, free CC BY (gallery). NOT registry's "Werewolf Girl" (Shuriisa MMD) — different model. Sketchfab token needed. |
| WR — fairy/pixie | Pixie #1 | Sketchfab, free CC BY (gallery), unrigged — rig pass owed. Sketchfab token needed. |
| TE — mermaid | Mermaid | Sketchfab · Sharpsterman, free CC BY (gallery), tail, no legs — legs/basketball build owed. Sketchfab token needed. |

Bench GAPs (elf archer, valkyrie, alien #2, witch/sorceress #2): Valkyrie by
Lilpupinduy is $9.99 — NOT used (FREE ONLY rule: find a free substitute instead;
`free-substitutes/valkyrie-*` holds mirror/retro/shieldmaiden options — licence
to confirm before counting any of them). **Gerudo assignments LOCKED Dec 6,
2026 by Marquis:** Savera + Tamira + Urbosa stay Mythics; **Riju → Cairo
Sphinxes** (out of this job's scope — Cairo job's girl); **Gerudo TP woman →
Jersey Cheerleaders** (added to the Jersey build list, §10); **Aiwen → The
Cutters** (added to the Cutters build list, §7). All free, all gettable; total
240 characters vs 234 slots when all gettable are in.

**Mythics build list (this job): Assumi, Huntress Lite, FemHawke, Gerudo Lady 1,
Female Draenei, Sheeva, Urbosa — 7 girls. GAP fillers: build as base-body kit
fits only once the free source file is confirmed downloadable (Amazon Warrior
first — Vinish direct).**

## 4. CAROLINA CLOTHED'S — starters (16 unique; 11 FB + 5 BB, all OWNED)

Colors (proposed): Carolina blue #4B9CD3 / white trim / navy #13294B numbers.
**Locked rule (Dec 6): DEFAULT is WITH clothes, secondaries are bikinis, bare
bodies are a swap option only — NOT the default.** So Carolina exports are:
clothed kit (default) + bikini secondary + basketball variant. No bare-default
export is produced for Carolina.

Their models exist as **stock GTA 5 peds** — owned as GTA ped packs on the
builder's disk (`builds/gta_batch_1/` staging pattern, SOURCE_LIBRARY §8i
Carolina stock pool). No per-girl .blend exists; the game export route is the
CodeWalker/Sollumz ped pass (Marquis go-ahead owed per Dec 5 audit). Ped names
below are from roster.csv notes where stated; the rest are stock-ped names to
confirm in the CodeWalker pass.

| Girl | FB / BB | Stock ped (roster.csv) | Export status + step still to do |
|---|---|---|---|
| SpyActress | QB / Bench | `u_f_y_spyactress` | NOT exported. BUILD base-body kit fit (clothed) now |
| Skater | RB / Rotation | `a_f_y_skater_01` | NOT exported. BUILD now |
| Vinewood 01 | WR / Bench | Vinewood 01 (stock ped name as listed) | NOT exported. BUILD now |
| BevHills 01 | WR / Bench | BevHills 01 (stock ped name as listed) | NOT exported. BUILD now |
| Tennis | TE / Rotation | `a_f_y_tennis_01` | NOT exported. BUILD now |
| FatCult 01 | Line / Bench | FatCult 01 | NOT exported. BUILD now |
| FatWhite 01 | Line / Rotation | FatWhite 01 | NOT exported. BUILD now |
| SouCent M 01 | Line / Rotation | `a_f_m_soucent_01` | NOT exported. BUILD now |
| Fitness 02 | Line / Bench | Fitness 02 | NOT exported. BUILD now |
| GenHot 01 | Power/extra / Rotation | GenHot 01 | NOT exported. BUILD now |
| EastSA 03 | Power/extra / Rotation | EastSA 03 | NOT exported. BUILD now |
| Business 02 | Bench / PG | `a_f_y_business_02` | NOT exported. BUILD now |
| Runner | Bench / SG | `a_f_y_runner_01` | NOT exported. BUILD now |
| Fitness 01 | Bench / SF | `a_f_y_fitness_01` | NOT exported. BUILD now |
| SouCent 03 | Bench / PF | `a_f_y_soucent_03` | NOT exported. BUILD now |
| FatBla 01 | Bench / C | `a_f_m_fatbla_01` | NOT exported. BUILD now |

**Carolina build list (this job): all 16 — clothed-default kit fits.**

## 5. BEACH QUEENS (formerly Dead or Alive Squad) — starters (9 named + 2 GAP)

Colors: beach white #FAF7F0 / aqua #2BB3A3 / coral #FF6F61; hibiscus logo SET.
Captain: Kasumi. All 9 are SmutBase Blender originals, READY, owned on the
builder's disk — none exported to the game yet.

| Girl | FB / BB | TRUE SOURCE — model exists at | Export status + step still to do |
|---|---|---|---|
| Kasumi | QB / SG | SmutBase · Mustard — `kasumi/Kasumi_model.blend` | NOT exported. BUILD base-body kit fit now |
| Ayane | RB / PG | SmutBase · Chrissy-Tee — `ayane/Ayane_model.blend` | NOT exported. BUILD now |
| Mila | WR / SF | SmutBase · Mustard — `mila/Mila_v1_1_2.blend` | NOT exported. BUILD now |
| Momiji | WR / Bench | SmutBase · Darkness-Ringo — `momiji/src/Momiji-Blender_model.blend` | NOT exported (her GTA ped is still missing — dead Mega link — but her Blender original IS owned). BUILD now |
| Tina Armstrong | TE / PF | SmutBase · Mustard — `tina/src/Tina-Armstrong_model.blend` | NOT exported. BUILD now |
| Rachel | Line / C | SmutBase · CHERRYX3D — `rachel/rachel.blend` | NOT exported. BUILD now |
| Christie | Line / Bench | SmutBase · Mustard — `renders/christie/christie_v1.blend` | NOT exported. BUILD now |
| Honoka | Starter (fills 11) / Bench | SmutBase · Mustard — `honoka/Honoka_model.blend` | NOT exported. BUILD now |
| NiCo | Starter (fills 11) / Bench | SmutBase · Mustard — `nico/NiCo_model.blend` | NOT exported. BUILD now |

GAP starter slots: Line — big grappler; Line/TE — heavy power. Free filler:
**Fat Female Base Mesh** (Sketchfab · Massimo Javer, free CC BY, rigged —
gallery) for one slot. Second slot: owned-unassigned **Gemma** (G9 body,
§0) or a Lady Dimitrescu transfer — both are boss calls, NOT decided here.
**Realistic Fat Woman** (Sketchfab, paid) is NOT used — FREE ONLY rule.

**Beach Queens build list (this job): Kasumi, Ayane, Mila, Momiji, Tina
Armstrong, Rachel, Christie, Honoka, NiCo — 9 girls.**

## 6. FLORIDA FIGHTERS (formerly Fighting-game Squad) — starters (11 unique)

Colors: seafoam primary / orange secondary trim / white tertiary numbers and
lettering; name in orange looping baseball script (Playball). Captain: Chun-Li.
Proposed team name Dec 5 (Marquis) — not yet recorded as locked/SET.

| Girl | FB / BB | TRUE SOURCE — model exists at | Export status + step still to do |
|---|---|---|---|
| Chun-Li | QB / SF | SmutBase · Lacoux3D — `chunli/Chun Li Model.blend` (+ relinked copies) | NOT exported (her render OOMs on this VM — RAM note). BUILD base-body kit fit now |
| Reina | RB / PG | SmutBase · Mokujinh — `reina/src/Reina Mishima blend` | NOT exported. BUILD now |
| Cammy | WR / SG | SmutBase · lynya — `cammy/Cammy_model.blend` → `cammy.glb` | EXPORTED — verify only (§1) |
| Mai Shiranui | WR / Bench | SmutBase · Digital Hell (+ 2 GTA peds) — `mai/Mai Shiranui.blend` | NOT exported. BUILD now (can dual-roster with Beach Queens if Marquis wants; counted here only) |
| Nina Williams | TE / PF | SmutBase · Mokujinh + Free3D — `nina/src/Nina_Williams_T8_v1.2b blend` + Free3D V3 Poser pack (needs rig — second format) | NOT exported. BUILD now |
| Sindel | Line / C | SmutBase · MrSmug — `sindel/src/SindelBlenderFull.blend` | NOT exported. BUILD now |
| Jade | Line / Bench | SmutBase · xzCrystal3D — `jade/src/Mk11 Jade blend` | NOT exported. BUILD now |
| Tanya | Line / Bench | SmutBase · Plague99 — `tanya/src/Tanya MK1.blend` | NOT exported. BUILD now |
| Jacqui Briggs | Starter (fills 11) / Bench | SmutBase · xzCrystal3D — `jacqui/src/Jacqui blend` | NOT exported. BUILD now |
| Julia Chang | Starter (fills 11) / Bench | SmutBase · Mokujinh — `julia/src/Julia-Chang_model.blend` | NOT exported. BUILD now |
| Cassie Cage | Starter (fills 11) / Bench | SmutBase · Mustard — `cassie/src/cassie_cage_v1.blend` (1.18 GB) | NOT exported — this VM OOMs on her file (bigger-RAM pass owed). BUILD base-body kit fit now |

Bench: Juri Han (IN FLIGHT, SmutBase Batch D). GAP bench (big grappler x2,
heavy/sumo, speedy striker x2, tall reach): NOT starters — out of this job's
starter scope; the Dec 6 gallery's owned-transfer options (Master Raven,
Menat, Laura, Wonder Woman as Florida dual-roster) are boss calls, NOT done
moves — see §0.

**Florida build list (this job): Chun-Li, Reina, Mai Shiranui, Nina Williams,
Sindel, Jade, Tanya, Jacqui Briggs, Julia Chang, Cassie Cage — 10 girls.**

## 7. THE CUTTERS — starters (1 owned + 13–14 tagged candidates, 17 open on paper)

Colors SET: black #0A0A0A / red #9E0B1E / white. City OPEN (Cleveland proposed).
Selene is the only owned Cutter. All other candidates are registry-tagged
in-flight or queued — **nothing on disk**. Starter slots are unassigned in the
docs; the assignments below are PROPOSED (team order QB → Line → bench) so the
kit fits can be built — Marquis decides the real slots.

| Girl | Proposed slot | TRUE SOURCE — model exists at | Export status + step still to do |
|---|---|---|---|
| Selene (Underworld) | Captain material, unslotted | Free3D — `selene_underworld/src/` full Poser pack, 78 files; rigged on the league skeleton to `selene_rigged.blend` | EXPORTED — verify only (§1) |
| Serana | QB (proposed) | Sketchfab — Serana the Vampire (Skyrim), rigged, in flight | NOT owned (Sketchfab run dead). BUILD base-body kit fit now |
| Jeanette Voerman | RB (proposed) | Sketchfab · Scou3er — VtM: Bloodlines, in flight | NOT owned. BUILD now |
| Shalltear Bloodfallen | WR (proposed) | Sketchfab · Shizu — Overlord, in flight | NOT owned. BUILD now |
| Vampire (kling) | WR (proposed) | Sketchfab · verena stabel (@kling), in flight | NOT owned. BUILD now |
| Vampire Girl (Karma) | TE (proposed) | Sketchfab · Karma (@peepelss2), in flight | NOT owned — probably ONE girl with Vampire Remade (two versions, same slot). BUILD once as Vampire Girl; Remade = alternate version, not a second girl |
| Ninja Vampire-girl | Line (proposed) | Sketchfab · Woroking, CC BY-ND (download only, no edits), in flight | NOT owned. BUILD now (licence note: BY-ND — no derivative edits to her own mesh; kit recolour is on the kit, not her mesh) |
| Claudia | Line (proposed) | MMD · NekaSan, queued | NOT owned. BUILD now |
| E-Girl Vamp 2.0 | Line (proposed) | MMD · AnaeaVampireMMD, queued | NOT owned. BUILD now |
| Bloody Queen | Starter (proposed) | MMD · AnaeaVampireMMD, queued | NOT owned. BUILD now |
| Satanic Witch | Starter (proposed) | MMD, queued (maker not in registry excerpt) | NOT owned. BUILD now |
| Werewolf Girl | Starter (proposed) | MMD · Shuriisa (werewolf/zombie/vampire pack — pack's zombie + vampire girls are bench depth in the same file) | NOT owned. BUILD now |
| + Werewolf-pack zombie girl | Bench depth | Same Shuriisa pack file | NOT owned. Bench — out of starter scope, listed so she is not "found" again later |
| + Werewolf-pack vampire girl | Bench depth | Same Shuriisa pack file | NOT owned. Bench — same note |
| Aiwen | Starter (proposed) | Sketchfab, free — Gerudo total Dec 6, 2026 (exact model URL to confirm at download) | NOT owned. **Gerudo assignment LOCKED Dec 6, 2026: Aiwen → The Cutters.** BUILD now |

**Cutters build list (this job): Serana, Jeanette Voerman, Shalltear
Bloodfallen, Vampire (kling), Vampire Girl (Karma), Ninja Vampire-girl,
Claudia, E-Girl Vamp 2.0, Bloody Queen, Satanic Witch, Werewolf Girl,
Aiwen (Gerudo assignment LOCKED Dec 6) — 12 girls (Selene verify-only).**

## 8. PORTLAND GOTHS — starters (0 named, 0 owned; 12 tagged + pack)

Colors SET: black #111111 / grey #9B9B9B / pastel purple #C3A6E8. Identity SET,
nobody landed. Starter assignments PROPOSED (QB → Line) — Marquis decides.

| Girl | Proposed slot | TRUE SOURCE — model exists at | Export status + step still to do |
|---|---|---|---|
| VYRA | QB (proposed) | Sketchfab · Atahan3D — VYRA // The Thorn Doll, in flight | NOT owned (Sketchfab run dead). BUILD base-body kit fit now |
| VELIXIA | RB (proposed) | Sketchfab · Atahan3D — VELIXIA // The Pink Skull Siren, in flight | NOT owned. BUILD now |
| Mora | WR (proposed) | Sketchfab · MoraAzul — Mora, in flight | NOT owned. BUILD now |
| Spectral Goth Punk | WR (proposed) | Sketchfab · muaaz.asim — Stylized Spectral Goth Punk, in flight | NOT owned. BUILD now |
| Cat Girl | TE (proposed) | Registry-tagged, in flight (maker not stated in TEAM_GROUPINGS/registry excerpt — confirm at download) | NOT owned. BUILD now |
| Nocturna | Line (proposed) | Sketchfab · EnotoButerbrodo — Nocturna, in flight | NOT owned. BUILD now |
| Anna Blue | Line (proposed) | Sketchfab · Seraphim Sarov (CC) — Anna Blue fan art (low-poly), in flight | NOT owned. BUILD now |
| Ikumi Pastel Goth | Line (proposed) | MMD · LunarPhases, queued | NOT owned. BUILD now |
| TDA Pastel Girl | Starter (proposed) | MMD · mikumikudence, queued | NOT owned. BUILD now |
| Pastel Winter Aoki | Starter (proposed) | MMD · TentaInk, queued | NOT owned. BUILD now |
| Arisa | Starter (proposed) | MMD · PantheonMMD / skates99, queued | NOT owned. BUILD now |
| G-O-T-H-I-C Pack | Bench depth | Multi-girl pack, count not in records | NOT owned. Bench — pack must be opened to count it |

Gallery free Center fill (Dec 6 overlap audit — the team's 1 open Center need):
**Amazon Warrior** (Vinish, free CC BY) / **Vivian** (female vampire, Sketchfab
CC BY — already named in the Dec 6 fill plan as a Cutters candidate, still not
owned) / **Vampire Girl by Render_Vendor** (Sketchfab — NOT registry's Vampire
Girl (Karma); different maker/model, same generic name). Amazon Warrior is the
cleanest Center fit (tall + free + rigged) — build her as the Goths Center
starter once the Vinish direct file URL confirms.

**Goths build list (this job): VYRA, VELIXIA, Mora, Spectral Goth Punk,
Cat Girl, Nocturna, Anna Blue, Ikumi Pastel Goth, TDA Pastel Girl,
Pastel Winter Aoki, Arisa — 11 girls + Amazon Warrior (Center) when confirmed.**

## 9. SALEM WITCHES — starters (0 rostered; 1 owned + 14 named + pack)

Colors (proposed): black #0D0D0D / witch-purple #6E2FA0 / bone-white #EDE6D6.
No roster doc exists. Starter assignments PROPOSED — Marquis decides.

| Girl | Proposed slot | TRUE SOURCE — model exists at | Export status + step still to do |
|---|---|---|---|
| Shadowheart | QB (proposed) | SmutBase · Mustard — `shadowheart/src/Shadowheart_model.blend` — PARTIAL (27/28 textures linked; one alt-hair UDIM set NOT-YET-FILED, link fix owed) | OWNED, NOT exported. BUILD base-body kit fit now |
| Morwenna | RB (proposed) | Sketchfab · Atahan3D — MORWENNA // The Pale Widow, in flight | NOT owned (Sketchfab run dead). BUILD now |
| Kalestra | WR (proposed) | Registry-tagged, in flight | NOT owned. BUILD now |
| VAESMIRA | WR (proposed) | Registry-tagged, in flight | NOT owned. BUILD now |
| DUSKRELLA | TE (proposed) | Registry-tagged, in flight | NOT owned. BUILD now |
| Scarlet Witch | Line (proposed) | Registry-tagged, in flight | NOT owned. BUILD now |
| Swamp Witch | Line (proposed) | Registry-tagged, in flight | NOT owned. BUILD now |
| Ice Witch | Line (proposed) | Registry-tagged, in flight | NOT owned. BUILD now |
| Evil Witch | Starter (proposed) | Registry-tagged, in flight | NOT owned. BUILD now |
| Witch 2 | Starter (proposed) | Registry-tagged, in flight | NOT owned. BUILD now |
| Anna Frolova's Witch | Starter (proposed) | Registry-tagged, in flight | NOT owned. BUILD now |
| Voodo Woman | Starter (proposed) | Registry-tagged, in flight | NOT owned. BUILD now |
| AliSato Witch | Bench depth | Queued | NOT owned. Bench — out of starter scope |
| Witch Meen | Bench depth | Queued | NOT owned. Bench — same note |
| TDA Witches Pack | Bench depth | Multi-girl pack, count not in records | NOT owned. Pack must be opened to count it |
| NOCTHERIA | Dual-team call | Sketchfab · Atahan3D — NOCTHERIA, registry tags her Mythics; TEAMS.md names her a Salem candidate | NOT owned. Boss call (Mythics vs Salem) — NOT built twice; listed here once so she is not double-counted |
| Yennefer | Witch-team candidate | SmutBase — Yennefer (model + textures), UNASSIGNED in registry | OWNED, NOT exported. Proposal P7 adopts her for Salem — boss call owed. NOT built as a starter here until Marquis rules |

**Salem build list (this job): Shadowheart, Morwenna, Kalestra, VAESMIRA,
DUSKRELLA, Scarlet Witch, Swamp Witch, Ice Witch, Evil Witch, Witch 2,
Anna Frolova's Witch, Voodo Woman — 12 girls.**

## 10. JERSEY CHEERLEADERS — starters (0 named, 0 owned; 18 open)

Colors SET: Barbie pastel pink #F7A8C4 / white / hot pink #FF2E88. Mascot: pink
devil, black horns, SET. No roster doc exists. Free picks only (FREE ONLY rule):
the 8 paid gallery cards ($131.86) are NOT used — free substitutes were hunted
in `candidates-visual/free-substitutes/jersey-a.md` (5 counted substitutes,
3 conditional; 2 slots still short of a second free match — said plainly there).

| Girl | Proposed slot | TRUE SOURCE — model exists at | Export status + step still to do |
|---|---|---|---|
| Loading Girl (Startup Girl / sgirl) | Center (gallery) | GTA5-Mods, FREE — `https://www.gta5-mods.com/player/loading-girl-model` — by thebegin10, 36.1 MB, v1.0 Aug 2021, 7,709 downloads. GTA 5 add-on ped, mp_f_freemode skeleton. Blonde glam, taller than other female peds per the listing | NOT owned. BUILD base-body kit fit now; own-file pull = GTA5-Mods free download + CodeWalker ped pass |
| Yukino Thicc (DOAXVV) | TE (gallery) | GTA5-Mods, FREE — `https://www.gta5-mods.com/player/doaxvv-yukino-thicc-topless-add-on-ped` — by Sergio Van Dyk, DOAXVV add-on ped | NOT owned. BUILD base-body kit fit now; own-file pull = GTA5-Mods free download + CodeWalker ped pass |
| Genesis 9 Base Feminine | Center, 2nd free match (jersey-a.md §1A) | Daz 3D — Genesis 9 Starter Essentials, $0 — `https://www.daz3d.com/genesis-9-starter-essentials` — Muscular Mass shape scaled to 181 cm | NOT owned. COUNTED, conditional on (a) the Interactive-Licence ($50) call for game use and (b) the anatomical-geograft gap (free bundle has nipples/navel morphs; full anatomy is a ~$12 paid pack). BUILD base-body kit fit now; licence call owed to Marquis |
| + 4 more free substitutes | (see jersey-a.md) | `candidates-visual/free-substitutes/jersey-a.md` — 5 counted substitutes total | NOT owned. BUILD the remaining counted substitutes as starter kit fits; 2 slots still short of a second free match per that file — do NOT fall back to paying for Galactic Adventurer / Cyberpunk Sniper / Curvy Barbie / AGD Julie 9 |

| Gerudo TP Woman | Starter (proposed) | Sketchfab, free — Gerudo total Dec 6, 2026 (exact model URL to confirm at download) | NOT owned. **Gerudo assignment LOCKED Dec 6, 2026: Gerudo TP woman → Jersey Cheerleaders.** BUILD base-body kit fit now |
| + more free substitutes | (see jersey-a.md) | `candidates-visual/free-substitutes/jersey-a.md` — 5 counted substitutes total | NOT owned. BUILD the remaining counted substitutes as starter kit fits; 2 slots still short of a second free match per that file — do NOT fall back to paying for Galactic Adventurer / Cyberpunk Sniper / Curvy Barbie / AGD Julie 9 |

**Jersey build list (this job): Loading Girl, Yukino Thicc, Genesis 9 Base
Feminine, Gerudo TP Woman (+ the other counted jersey-a.md substitutes by name
once read).**
Seed-signing proposal P10 (K/DA four + Zuri Bennett, Pippa Novak, Wren
Halloway) is flagged weakest fit in the open-spots plan — NOT adopted here.

## 11. BEVERLY HILLS BUNNIES — starters (0 named, 0 owned; team not in the repo)

Colors: white/gold/black Option A (NOT SET — lead suggestion only; avoid pink,
Jersey owns pink). Mascot: Lola Bunny. **K-POP 4 are NOT used:** Lola / Mina /
Ryu / Sun are $150 each on Fab; the free 3DCGHUB mirrors' licence is
UNCONFIRMED (overlap audit) — per the task, K-POP free mirrors only if the
licence clears, and it has not cleared. Use the 6 free picks only.

| Girl | Proposed slot | TRUE SOURCE — model exists at | Export status + step still to do |
|---|---|---|---|
| Female Athlete | QB (proposed) | Grab3D, FREE CC0 — `https://grab3d.com/models/characters/female-athlete/` | NOT owned. BUILD base-body kit fit now; own-file pull = Grab3D free download |
| Tamaki (DOA6) | RB (proposed) | GTA5-Mods, FREE — `https://www.gta5-mods.com/player/tamaki-dead-or-alive-6` — DOA6 add-on ped | NOT owned. BUILD now; own-file pull = GTA5-Mods free download + CodeWalker ped pass |
| Larisa | WR (proposed) | Sketchfab · Veterock, FREE — `https://sketchfab.com/3d-models/none-750a49cadf9449bcae67403943c07b6c` | NOT owned (Sketchfab run dead). BUILD now; unblock = Sketchfab sign-in/token |
| Nova | WR (proposed) | Sketchfab · Massimo Javer, FREE — `https://sketchfab.com/3d-models/nova-game-ready-rigged-female-characte` | NOT owned (Sketchfab run dead). BUILD now; unblock = Sketchfab sign-in/token |
| Rigged Runner | TE (proposed) | Free3D / CGStudio, FREE download listed — `https://free3d.com/fr/premium-3d-models/rigged-runner` — verify at download, listed under premium section | NOT owned. BUILD now; own-file pull = Free3D download (verify free status at download) |
| Swimsuit Female A-pose | Bench/flex (6th) | Sketchfab, FREE — `https://sketchfab.com/3d-models/swimsuit-female-character-a-pose-60458` — red hair | NOT owned (Sketchfab run dead). BUILD now; unblock = Sketchfab sign-in/token |

**Bunnies build list (this job): Female Athlete, Tamaki, Larisa, Nova,
Rigged Runner, Swimsuit Female A-pose — 6 girls (5 starter slots + 1 flex).**

## 12. TOTALS — what this job builds vs verifies

| Team | Named starters | Already exported (verify only) | To build (base-body kit fit) | GAP starter slots (filler named) |
|---|---|---|---|---|
| HellHounds | 11 | 6 (Karlach, Mileena, Malevola, Lilith v2, Thrud, Esau) | 5 | 0 (bench gap only) |
| Sleepy Hollow Mythics | 7 | 0 | 7 | 4 (Amazon Warrior, Werewolf Female, Pixie #1, Mermaid) |
| Carolina Clothed's | 16 | 0 | 16 (clothed default) | 0 |
| Beach Queens | 9 | 0 | 9 | 2 (Fat Female Base Mesh + Gemma/Lady D boss call) |
| Florida Fighters | 11 | 1 (Cammy) | 10 | 0 (bench gaps only) |
| The Cutters | 1 | 1 (Selene) | 12 (11 tagged + Aiwen, Gerudo LOCKED) | — (17 open on paper; 12 built + Selene = 13) |
| Portland Goths | 0 | 0 | 11 (tagged) + 1 (Amazon Warrior, Center) | — (18 open; 12 built) |
| Salem Witches | 1* | 0 | 12 | — (*Shadowheart owned; 17 open on paper) |
| Jersey Cheerleaders | 0 | 0 | 4 (Loading Girl, Yukino, G9 Base, Gerudo TP woman) + jersey-a.md substitutes | — (18 open) |
| Beverly Hills Bunnies | 0 | 0 | 6 free picks | — (18 open; 5 starter slots + flex) |
| **TOTAL** | **56 named** | **8** | **93 kit fits (48 named starters + 45 tagged candidates / free picks)** | |

## 13. BUILD METHOD (same proven route as Stars kit v3 — no homebrew exporter)

- Base body: Vinish Gymnast (Woman), rigged 17-bone, CC BY 4.0, already on disk
  (`sources/vinish-athletes/gymnast.glb`). Leotard → skin = bare-body default
  (Carolina excepted — clothed default, §4). Scaled per-girl by position
  height (1.65–1.95 m). Skin tint + AshLane hair cycled per girl so team
  members are not identical.
- Kit: real downloaded parts only (Vinish / 3DAssets CC0 / AshLane owner-made /
  Mint CC0), recolored to the team's locked/proposed palette via KIT_* role
  materials. No Blender primitives, no boxes/cylinders, no hand-tooled parts.
- Exporter: Blender 4.0.2 standard glTF exporter (`bpy.ops.export_scene.gltf`,
  `export_format='GLB'`, `export_apply=True`) — the industry-standard exporter,
  no homebrew export script. Per girl: `<girl>-bare.glb` (base only),
  `<girl>-kit.glb` (full team uniform), `<girl>-variant.glb` (crop-top /
  basketball-top swap; Carolina: bikini secondary + basketball variant).
- Renders: Blender Workbench (this VM has no EGL/GPU — EEVEE hangs), front +
  three-quarter + bare-front + variant-front per girl; every render visually
  checked with eyes before it counts.
- Godot: Godot 4.3 (`~/workspace/.tools/Godot_v4.3-stable_linux.x86_64`),
  headless `--import` per batch; a `.glb.import` + `.scn` per file = in-game.
- Physics: cloth (jersey/crop/bikini) is a soft-body layer in Godot
  (SoftBody3D + Jolt) — same status as the Stars proof (not simulated in the
  Blender stills; status recorded per girl in her README).
- Repo push: GitHub API only, no clone — `gh api` blobs → tree → commit → ref
  (the same route as `~/workspace/push_xxxsl_api.py`, but in SMALL batches:
  the 547-file tree POST failed with HTTP 502, so batches stay small).
  Text (ledger + READMEs) first, binaries after, each batch read back to verify.

## 14. BLOCKED — exact unblock steps (nothing faked, nothing claimed in)

1. **Sketchfab downloads (sign-in/token)** — blocks the own-file pull for:
   Urbosa, Sheeva, Succubus 4K, Larisa, Nova, Swimsuit A-pose, Pixie #1,
   Mermaid, Werewolf Female, Vivian, Vampire Girl (Render_Vendor), all
   Cutters/Goths/Salem Sketchfab-tagged candidates. Unblock: a live-browser
   Sketchfab session (or a Sketchfab API token) to download the free CC / CC BY
   files. This VM's Sketchfab/CGTrader download run is DEAD (sign-in blocked).
   The base-body kit fits are built anyway — the own-file swap waits on this.
2. **Bigger RAM (own-file exports)** — Lady Dimitrescu, Millie, Lilith REWORK
   (extraction also quota-blocked), Cassie Cage, Chun-Li (render), Thrud
   (import). Unblock: a bigger-memory machine for the export/import pass.
   Their own .blend files exist on the builder's disk (paths in §§2/6).
3. **CodeWalker / Sollumz ped pass (Marquis go-ahead owed)** — all 16 Carolina
   stock peds + She-Hulk (GTA ped) + Loading Girl + Yukino + Tamaki (GTA peds).
   Unblock: Marquis's tap for the CodeWalker step (per Dec 5 audit).
4. **Quaternius Universal Base Characters (itch.io $0 flow)** — the true bare
   base body + modular outfits are still blocked behind itch.io's JS purchase
   flow (see `sources/quaternius-base-characters/BLOCKED.md`). The Vinish
   Gymnast is the working base until a live-browser pull lands Quaternius.
5. **K-POP mirrors licence** — 3DCGHUB free mirrors of Lola/Mina/Ryu/Sun:
   licence UNCONFIRMED. Do NOT count as free until it clears. Bunnies use the
   6 free picks only (§11).
6. **G9 Interactive Licence ($50) call** — Jersey's Genesis 9 Base Feminine
   substitute is free to download but Daz game/interactive use needs a call
   from Marquis. Same condition already applies roster-wide to G9 morphs.
7. **Builder-disk `.glb` bytes for the 8 already-exported girls (§1)** — the
   manifests + receipts are in the repo, the bytes are not. Unblock: push the
   `.glb` files from the builder's disk via the GitHub API. This VM cannot
   push bytes it does not have.
