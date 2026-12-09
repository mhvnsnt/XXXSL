# ACQUISITION INVENTORY — XXXSL, per-girl truth table

Built 2026-12-07 (evening) from evidence, not memory: MASTER_REGISTRY.md read in
full, cross-checked against COUNT_RECONCILIATION.md, WANT_DENY_LEDGER.md,
MODEL_LOCATION_LEDGER_2026-12-06.md, SOURCES_BLOCKED_2026-12-06.md,
FETCH_REPORT.md, BINARY_PUSH_LEDGER.md, the models_source_library manifests,
and the actual files in the repo (~/workspace/xxxsl-git @ fbd6764) and on this
machine (~/workspace/xxxsl-recovery/, xxxsl-game/, xxxsl-pieces/).

## THE ANSWER TO "DID YOU GET ALL 200+ AND LAND THEM IN THE REPO?"

**No — and here is the exact split.** Of the 289 named girls tracked:

| State | Count | Meaning |
|---|---|---|
| IN_REPO | 6 | Model file physically in mhvnsnt/XXXSL |
| LOCAL_HERE | 0 | (no registry girl's file sits on this VM outside the repo — see supplementary assets note below) |
| BOSS_DISK_ONLY | 179 | File exists only in downloads/ (or the GTA install) on the boss's own machine |
| NOT_FETCHED | 97 | Nobody has the file yet — every one is behind an account/bot gate (see queues) |
| DENIED | 7 | Struck, never fetch |
| **Total** | **289** | |

**Count note (evidence over the old ledger):** the standing "276 wanted"
(184 + 43 + 49) comes from WANT_DENY_LEDGER.md subtracting all 10 struck
names from the 55 in-flight. Per-girl counting shows only 7 of the 10 struck
names are actually registry rows (Succubus 4K, Cerberus, Lucifer, Beelzebub,
Elf Woman, Vampire (kling), Vampire Girl (Karma)). The other 3 — Morrigan
Aensland, Lilith Aensland, Aiwen — are hunt-stage candidates in
MODEL_LOCATION_LEDGER §F who never entered the registry. Strict per-girl
wanted = 184 owned + 46 clean in flight + 49 queued = **279**, plus 3
undecided (Dani Vega — no file exists; Mora and Anna Blue — unverified
Sketchfab picks) and 7 denied inside the 289. 279 + 3 + 7 = 289. The 3
non-registry struck names stay struck regardless.

**Why so few are in the repo:** the 184 OWNED were downloaded in Dec 2–4
browser runs straight into downloads/ on the boss's machine and never copied
here (FETCH_REPORT §5: the ~47 GB library is gitignored and has no road to
this VM yet). The in-flight/queued girls were never downloaded by anyone —
every remaining source is account-gated or bot-walled (Sketchfab sign-in,
SmutBase Anubis, RenderHub account, DeviantArt sign-in), all verified again
2026-12-07: Sketchfab download API answers 401 anonymously, SmutBase project
pages serve the Anubis challenge to curl.

**Supplementary assets on this machine (not registry girls, not in the 289):**
the Dec 6 intake 7 (Mandy, Vicki, Lucia-hobossy, Lucia-Sk1p, Valentina,
Roku gifdoozer, Roku Cabot — blends/rars in ~/workspace/xxxsl-recovery/
intake-2026-12-06/, 3 of them also in repo as split pieces under
binaries-pieces/), the 5 fixed game exports in ~/workspace/xxxsl-game/exports/,
and the parts/base libraries (KayKit, Quaternius, Vinish, Bannon, AshLane,
Megami, 3DAssets) already in repo under in-game-assets/sources/ + refetch/.

## COUNTS PER SECTION

| Section | IN_REPO | BOSS_DISK_ONLY | NOT_FETCHED | DENIED | Total |
|---|---|---|---|---|---|
| §1 SmutBase Blender originals (OWNED) | 1 | 49 | 0 | 0 | 50 |
| §2 More Blender originals (OWNED) | 1 | 15 | 0 | 0 | 16 |
| §3 SFM girls (OWNED) | 0 | 3 | 0 | 0 | 3 |
| §4 DAZ girls (OWNED — RenderHub, boss's account) | 0 | 9 | 0 | 0 | 9 |
| §5 Atlanta Alphas — stock GTA girls (OWNED) | 0 | 8 | 0 | 0 | 8 |
| §6 Nivinha modded stock peds (OWNED) | 0 | 16 | 0 | 0 | 16 |
| §7 Sims 4 girls (OWNED — one pack) | 0 | 4 | 0 | 0 | 4 |
| §8 Named candidate peds (OWNED) | 0 | 2 | 0 | 0 | 2 |
| §9 GTA add-on peds Batch 6 (OWNED) | 0 | 6 | 0 | 0 | 6 |
| §10 GTA add-on peds Batch 7 (OWNED) | 0 | 11 | 0 | 0 | 11 |
| §11 GTA add-on peds Batch 8 (OWNED) | 0 | 6 | 0 | 0 | 6 |
| §12 Ped Collection girls (OWNED — Nivinha collections) | 0 | 25 | 0 | 0 | 25 |
| §13 Carolina stock pool (OWNED) | 0 | 12 | 0 | 0 | 12 |
| §14 itch.io free batch (OWNED) | 0 | 4 | 0 | 0 | 4 |
| §15 K/DA ALL OUT pack (OWNED) | 0 | 5 | 0 | 0 | 5 |
| §16 Landed but unfiled (OWNED — boss's browser_downloads/) | 0 | 3 | 0 | 0 | 3 |
| §20 Rocketbox extras (OWNED) | 2 | 0 | 0 | 0 | 2 |
| §21 Roster extras 2 (OWNED) | 1 | 1 | 0 | 0 | 2 |
| §17 IN FLIGHT — Batch D, direct-route SmutBase run | 1 | 0 | 10 | 0 | 11 |
| §17 IN FLIGHT — Sketchfab/CGTrader run | 0 | 0 | 37 | 7 | 44 |
| §18 QUEUED — RenderHub queue (33 characters) | 0 | 0 | 33 | 0 | 33 |
| §18 QUEUED — DeviantArt list (16 rows) | 0 | 0 | 16 | 0 | 16 |
| §19 NOT OWNED | 0 | 0 | 1 | 0 | 1 |
| **TOTAL** | **6** | **179** | **97** | **7** | **289** |

## FETCH QUEUES (for the gated sources — in fetch-queues/ and in the repo)

- `fetch-queues/SKETCHFAB.md` — 37 girls, UIDs + page URLs resolved live
  2026-12-07 via the anonymous search API (all CC BY except Ninja
  Vampire-girl CC BY-ND), one Sketchfab sign-in executes the whole run.
- `fetch-queues/SMUTBASE_BATCH_D.md` — 10 girls, live-browser pass only.
- `fetch-queues/RENDERHUB.md` — 33 characters, Fmmgmars account, 5/day.
- `fetch-queues/DEVIANTART.md` — 16 rows, DA sign-in / live-browser pass.

## THE TABLE

State meanings: IN_REPO = file present in the repo (path in the note) ·
BOSS_DISK_ONLY = working copy only in the boss's downloads/ (or his GTA
install for stock peds) · NOT_FETCHED = no file anywhere yet (source + gate
in the note) · DENIED = struck, never fetch.


### §1 SmutBase Blender originals (OWNED)

| Girl | Source + maker | Original model | State | Evidence / next step |
|---|---|---|---|---|
| Kasumi | SmutBase · Mustard | Kasumi (DOA) Alpha 4 | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Honoka | SmutBase · Mustard | Honoka (DOA) v5 | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Ayane | SmutBase · Chrissy-Tee | Ayane (DOA) v1.2 | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Mila | SmutBase · Mustard | Mila (DOA) v1.1.2 | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| NiCo | SmutBase · Mustard | NiCo (DOA) v1 | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Rachel | SmutBase · CHERRYX3D | Rachel (DOA/Ninja Gaiden) | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Momiji | SmutBase · Darkness-Ringo | Momiji Blender original | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Tina Armstrong | SmutBase · Mustard | Tina Armstrong (DOA) v2b Gen 1 | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Christie | SmutBase · Mustard | Christie (DOA) v1 | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Jill Valentine | SmutBase · Mustard + GTA5-Mods · Legendkiller176 | Jill Valentine RE3R v1.3 + RE5 Mansion ped (2 formats) | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Claire Redfield | SmutBase · Mokujinh | Claire Redfield RE2R Customizable | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Ashley Graham | SmutBase · Mokujinh | Ashley Graham RE4 v1.9.7 | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Ada Wong | SmutBase · keyd10iori + GTA5-Mods · alex189 | Ada Wong RE4R + RE2 ped v1.5 (2 formats) | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Chun-Li | SmutBase · Lacoux3D | Chun-Li (Street Fighter) | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Cammy | SmutBase · lynya | Cammy (Street Fighter) v2 | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Mai Shiranui | SmutBase · Digital Hell + GTA5-Mods · alex189 & saldin93 | Mai Shiranui (Blender) + DOA5 ped v1.5 (2 formats) | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Bayonetta | SmutBase · keyd10iori | Bayonetta 1.1 | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| 2B | SmutBase · Likkez + GTA5-Mods · alex189 | 2B Blender + 2B/A2 pack ped (2 formats) | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Aerith Gainsborough | SmutBase · Mokujinh + SFMLab · Lazer81095 | Aerith FFVIIR v2.2 + SFM version | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Eve | SmutBase · Mustard | Eve (Stellar Blade) Beta 10 | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Lara Croft | SmutBase · ChirpyChirp99 + GTA5-Mods · alex189 | Lara Croft SOTR Survivor + Custom Casual ped v1.5a — INCOMPLETE on record: Rise outfit textures part 2 + Main Outfit Assets Bundle missing (Batch D fix run) | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Tifa Lockhart | SmutBase · Mustard | Tifa FFVIIR v5 | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Shadowheart | SmutBase · Mustard | Shadowheart (BG3) Alpha 5 | IN_REPO | Downloaded 2026-12-08 (SmutBase project 93fd304a, file entry "Model - Alpha 5", free Europe mirror); Shadowheart_model.blend sha256 0e1a064559aee05d39fce89495363fb5fc62832db40f0c2bf7c3d937430fc2bc matches the listing's own published SHA-256 and the boss-disk copy byte for byte. Landed as binaries-pieces/shadowheart. Inspected: complete Genesis-9-based body with dedicated genital material zone + 66 genital shape keys (full GP set), every garment a separate object (Camp Outfit / Underwear / Lingerie / Extras), 516-bone rig — D0 PASS, see D0_CHECKS. NOTE: companion "Textures - Alpha 2 and 3" file (453.85 MB) not yet downloaded — owed for landing completeness; maker's latest is Gen 4 Alpha 7 (Patreon-gated), the free SmutBase file is Alpha 5. |
| Android 18 | SmutBase · Mustard | Android 18 (Dragon Ball) v2 | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Scarlet | SmutBase · Mustard | Scarlet (FFVIIR) v2 | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Jessie Rasberry | SmutBase · Mustard | Jessie Rasberry (FFVIIR) v1.2.1 | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Cassie Cage | SmutBase · Mustard | Cassie Cage (MK) v1 | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Mythra | SmutBase · Mustard | Mythra (Xenoblade 2) Gen 1 | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Aloy | SmutBase · Mustard | Aloy (Horizon) v1 | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Tsukushi | SmutBase · Mustard | Tsukushi (DOAXVV) v1a | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Nina Williams | SmutBase · Mokujinh + Free3D | Nina Williams (Tekken 8) v1.2b + Nina V3 (Free3D) | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Reina | SmutBase · Mokujinh | Reina (Tekken 8) | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Widowmaker | SmutBase (CC) + Open3DLab · ColonelYobo | Widowmaker v1.3.1 + OW2 version | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Mercy | SmutBase (CC) | Mercy (Overwatch) v1.3.1 | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Pharah | SmutBase | Pharah (Overwatch) v5.3.45 | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Ana Amari | SmutBase · MrBag3D | Ana Amari Standard | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Symmetra | SmutBase · GREENGRASS | Symmetra v0.1.1 | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Sombra | SmutBase · Dreamrider | Sombra r0.0.2 | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Sojourn | SmutBase · Dzooworks | Sojourn v1.0.5 | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Illari | SmutBase · AlexaVL | Illari V5 | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Brigitte | SmutBase · Kaepora | Brigitte Ultimate V3.0 | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Menat | SmutBase · hobossy | Menat (Street Fighter) | IN_REPO (ND — ship-blocked) | Re-downloaded via live browser 2026-12-08 (SmutBase project a92deda0); menatsf5.rar sha256 906d770bab2dae5aad2fab0b82012a33978945facf8397d8a2940d017760f2f4. Landed as binaries-pieces/menat. Inspected: G8F body + full genital morph set, outfit fully separate, 719-bone rig — see D0_CHECKS. LICENCE CC BY-NC-ND 4.0 — cannot ship without maker permission (same as the Rokus). |
| Laura Matsuda | SmutBase · Darber | Laura Matsuda (SFV) | IN_REPO | Re-downloaded via live browser 2026-12-08 (SmutBase project c8eba649); SFV_LAURA_BIKINI1.blend sha256 c5aaaa7d5482f7eaa925dc986bbbb1c1c73ba84de28a28021d3a2664f3de307b (no trustworthy listing hash recorded; contents verified against the listing). Landed as binaries-pieces/laura. Inspected: complete body + genital keys, ~40 body-type morphs, 4+ outfit sets separate, 949-bone rig — see D0_CHECKS. |
| Marisa | SmutBase · Vana3d | Marisa (Street Fighter 6) v1.0 | IN_REPO | Re-downloaded via live browser 2026-12-08 (SmutBase project 34a90aa7); blend sha256 e1d1193a50d88d9398146e30f45bdd07b36dc78c2731b2be8452f4fdac22f532, textures rar sha256 d2cd3877882d082b9fa233e5693a8cd4e5d8d12eaf0df09c9d2ba9e3e739aea6. Landed as binaries-pieces/marisa + marisa-textures. Inspected: complete female body + genital keys, 2 costumes separate, 877-bone rig — see D0_CHECKS. Texture set COMPLETE (corrected 2026-12-08): all 26 esf017_* maps are in the downloaded rar alongside the UDIM body tiles and resolve on disk — verified by headless datablock dump + archive listing; the earlier "textures partial / re-pull owed" note was a misread of the archive listing. |
| Thrud | SmutBase · Plague99 | Thrud (God of War) | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Tanya | SmutBase · Plague99 | Tanya (Mortal Kombat 1) | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Jade | SmutBase · xzCrystal3D | Jade (Mortal Kombat 11) | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Jacqui Briggs | SmutBase · xzCrystal3D | Jacqui Briggs (Mortal Kombat 11) | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Julia Chang | SmutBase · Mokujinh | Julia Chang (Tekken) V1.1 | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Sindel | SmutBase · MrSmug | Sindel (Mortal Kombat 11) | IN_REPO | Source .blend IN REPO as split pieces: source_chunks/models/sindel.blend.parts/ (265 MB in clone) — reassemble with source_chunks/REASSEMBLE.py |

### §2 More Blender originals (OWNED)

| Girl | Source + maker | Original model | State | Evidence / next step |
|---|---|---|---|---|
| Assumi | SmutBase · Mustard | Assumi v2 | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Female Draenei | SmutBase · Mustard | Female Draenei v7 (CC BY-NC-ND 4.0) | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Gemma | Patreon free post → Google Drive · Akuma | Gemma v1.0 (MH Wilds, G9 body) | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Julie | Open3DLab · Mokujinh | Julie (Clair Obscur) | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Master Raven | Open3DLab · AD-8 Renders | Tekken 7 Master Raven Blender port | IN_REPO (ND — ship-blocked) | Re-downloaded via live browser 2026-12-08 (Open3DLab project 267c45d4); zip sha256 266f8f9ea34155d76db62e78cac784c97c274f4d9989c07c670dd2794a58cfc2. Landed as binaries-pieces/master-raven. Inspected: T7 retail port — 4 outfits fully separate, ARP rig 595 bones, but NO nude body/genital geometry (game model) — see D0_CHECKS. LICENCE CC BY-NC-ND 4.0 — cannot ship without maker permission. ALTERNATE LANDED 2026-12-08: Shinteo "Master Raven for G8F and G8.1F" DAZ pack (DeviantArt, free, no ND clause), zip sha256 041871e6b6a690fed148ccfc10222874ed6b5d53b79f65a4f4028cad3fccfe84, landed as binaries-pieces/master-raven-shinteo — G8F/G8.1F base figure + Shinteo body/head morphs, T7 outfit as separate wardrobe DUFs; NO genital morphs included in the pack or referenced by it (anatomy via the separate DAZ G8F gens add-on) — see D0_CHECKS. This is the league version; the AD-8 port stays ND-blocked. |
| Gerudo pack (Savera / Tamira adoption) | Open3DLab · deadvnytri | Gerudo Girls Pack — Ocarina of Time Remake (5 girls) | IN_REPO (anatomy conditional) | Fetched via live browser 2026-12-08 (Open3DLab project 3044ff80); Gerudo_pack_JTFrLZu.blend sha256 262de9b96eb2c192d57d90db1d3eb637b4ec0d29487e8765347c1abe7521b2b7. Landed as binaries-pieces/gerudo-pack. Inspected: 5 complete girls (gerudo 1–5, file names none — Savera/Tamira map to gerudo 1/2 by adoption record only), clothing fully separate, each rigged; bodies have NO genital geometry/morphs (smooth) — gens component build needed for full D0 — see D0_CHECKS. CC0. |
| FemHawke | SFMLab · Lazer81095 | FemHawke (Dragon Age II), SFM | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Ingrid | SFMLab · AniBun | Ingrid (Fire Emblem), SFM | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Nualia | SFMLab · LordAardvark | Nualia 2018 [Fallen Throne], SFM | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Caldreth | SFMLab · LordAardvark | Caldreth 2018 [Fallen Throne], SFM | IN_REPO | Re-downloaded via live browser 2026-12-08 (SFMLab project 37f82c83); Caldreth_DazV4_v1-0-0.7z sha256 00e6ed926b1c00db9b107752a9623ea70f531df25f99da32142c55bee794a8eb matches the listing hash prefix. Landed as binaries-pieces/caldreth. Inspected (package-level): SFM model — nude reference mesh (ref_caldreth_nude_dazv4.smd), modeled genitals with interior/exterior texture sets + flexes, outfit material-separated, 230-bone ValveBiped rig, 2 skin variants, CC0. Needs SFM→Blender conversion for league use — see D0_CHECKS. |
| Malevola | SmutBase · Fryps | Malevola (Dispatch) v1.2 | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Lady Dimitrescu | SmutBase · GeneralButch | Lady Dimitrescu main file | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Mei | SmutBase · gorodork | Mei Definitive (Overwatch) | IN_REPO | Re-downloaded via live browser 2026-12-08 (SmutBase project c46e5ac2); MEI_DEFINITIVE.rar sha256 8d05c61d2370eed83414b6d0042f472b370f60c4a3a1d1db51c4c5cf5080389e matches the listing hash prefix + DOWNLOAD_MANIFEST size (78,542,644 B). Landed as binaries-pieces/mei. Inspected: full nude-capable G8F body, Rigify rig, 5 outfit sets — see D0_CHECKS. |
| Frieren | SmutBase | Frieren | IN_REPO | Re-downloaded via live browser 2026-12-08 (SmutBase project d6dbdd92); Frieren_xmXanim.rar sha256 842933268639c8c2302c8af7484acfcf93828a1c1e76533f0be61caa2b8a0f40 matches the listing hash prefix. Landed as binaries-pieces/frieren. Inspected: complete body with genital morphs, clothes separate, Rigify 712 bones — see D0_CHECKS. |
| Midna | SmutBase | Midna imp form + Twili Midna True Form (2 models) | IN_REPO (imp form) | Imp form re-downloaded via live browser 2026-12-08 (SmutBase project e4bff253, Uncle_Lu91 "The Midnight Princess 2.3"); Midna2.3.rar sha256 e0dd0e8994c3aade1016b3662bb03ec3398a00b3107b0d13e5ed3b737c9de4da matches the listing hash prefix. Landed as binaries-pieces/midna. Inspected: complete body with genital keys/widgets, clothing separate, 1,208-bone rig + baked idle actions — see D0_CHECKS. Twili true-form model NOT in this package — still outstanding. |
| Zarya | Open3DLab · nextr3d | Zarya (Overwatch) | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Mileena | SmutBase · Mavixtious | Mileena MKX v2.2 | IN_REPO | Source .blend IN REPO: source_chunks/models/mileena.blend.parts/ + binaries-pieces/mileena-source/ — reassembled + SHA-256 verified 2026-12-07 (170,644,732 B, hash matches repo MANIFEST.json); fixed re-export proven 79/79 shape keys (FETCH_REPORT §3) |

### §3 SFM girls (OWNED)

| Girl | Source + maker | Original model | State | Evidence / next step |
|---|---|---|---|---|
| Hsien-Ko | SFMLab · ThatSFMNoob | Hsien-Ko / Lei-Lei PM04 | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Nani Pelekai | SFMLab · JawSFM | Nani Pelekai NSFW v1.4 | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Female Dark Esau (Shesau) | SFMLab · VoidWillow | Female Dark Esau / Shesau | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |

### §4 DAZ girls (OWNED — RenderHub, boss's account)

| Girl | Source + maker | Original model | State | Evidence / next step |
|---|---|---|---|---|
| Yasmin | RenderHub · VFoxGames | VFox Yasmin G8+G9 | BOSS_DISK_ONLY | DAZ licence flag: Genesis game use needs the $50 Interactive Licence per product — do not ship DAZ mesh until bought (boss's call, not bought) |
| Arzu | RenderHub · GordoElcorado | Arzu for Genesis 8 Female | IN_REPO | Free ($0) get landed 2026-12-08 (commit 4348c27): binaries-pieces/binaries-pieces/arzu/ (85 files / 75.2 MB). Row added 2026-12-09 by the high-row lane — she had no row in this table. G8F morph pack: bare base PASS by construction, no anatomy in pack, D0 render owed on the Genesis 8 Female base (IM00042071-01, not yet landed). |
| Nanami | RenderHub · Voyage | Nanami for Genesis 8 Female | IN_REPO | Free ($0) get landed 2026-12-08 (commit cb966dd): binaries-pieces/binaries-pieces/nanami/ (86 files / 94.5 MB). Row added 2026-12-09. Slim petite (corrected filing). G8F morph pack: bare base PASS by construction, no anatomy in pack, D0 render owed on the base. |
| Meena | RenderHub · zaap | Meena for Genesis 8 Female | IN_REPO | Free ($0) get landed 2026-12-08 (commit e491f36): binaries-pieces/binaries-pieces/meena/ (223 files / 122 MB). Row added 2026-12-09 (her stale §18 queue row is corrected there too). G8F morph pack: bare base PASS by construction, no anatomy in pack, D0 render owed on the base. |
| Gymbo Fantasy FBB morph | RenderHub · Gymbo | Fantasy Sized Bodybuilder Body HD Morph | IN_REPO | Free ($0) component-class morph landed 2026-12-08 (commit 19bde08): binaries-pieces/binaries-pieces/gymbo-fantasy-fbb/. One full-delta body morph + HD file; registered in the component system. Dial 0/full render pair owed on the base. |
| Gymbo Female Bodybuilder morph | RenderHub · Gymbo | Female Bodybuilder Body HD Morph | IN_REPO | Free ($0) component-class morph landed 2026-12-08 (commit 0a0b4b1): binaries-pieces/binaries-pieces/gymbo-female-bodybuilder/. Same status as the Fantasy morph. |
| Bimbo Lips Morphs (component) | RenderHub · XR71 | Bimbo Lips Morphs for Genesis 8 Female | IN_REPO | Downloaded 2026-12-09, $0 (zip 25,033 B, sha256 7c604bb1be99faec65c0cfcd7cecc07fde591f463b5b96e3e5efeeeeef5fe0c4) and landed the same day: binaries-pieces/binaries-pieces/bimbo-lips/ (1 piece + manifest, commit 735f9de); component registration + Locker feed landed in 72b6794 (components/bimbo-lips.json). Row added 2026-12-09 by the high-row lane. |
| Genesis 8 Starter Essentials (BASE, SKU 42071) | DAZ 3D (account-owned, free) | Genesis 8 Starter Essentials | PARTIAL — 7 of 9 files IN_REPO | In repo under binaries-pieces/binaries-pieces/daz-im42071-*/ (offload batch 11, commit 6f5e337): IM00042071-03 Mimic zip (2,620 B), IM00042071-04 G8F PowerPose Templates (2,477,880 B), IM00042071-05 G8M PowerPose Templates (2,422,643 B), Templates_42071_Genesis8Female.zip (53,663,218 B), Templates_42071_Genesis8FemaleStarterEssentials.zip (14,051,538 B), Templates_42071_Genesis8Male.zip (53,374,270 B), Templates_42071_Genesis8MaleStarterEssentials.zip (20,463,276 B) — each with manifest + sha256. NOT landed: IM00042071-01_Genesis8FemaleStarterEssentials.zip (~476 MB, carries Genesis8Female.dsf — the file every G8F build/D0 above waits on) and IM00042071-02_Genesis8MaleStarterEssentials.zip (~501 MB). The all-nine pull is the main chat's DAZ lane (ordered 2026-12-09); when -01 lands, the G8F build pass (Arzu/Nanami/Meena/Eirie D0 renders, Gymbo dial pairs) fires. |
| Victoria | RenderHub · VFoxGames | VFox Victoria G8+G9 | BOSS_DISK_ONLY | DAZ licence flag: Genesis game use needs the $50 Interactive Licence per product — do not ship DAZ mesh until bought (boss's call, not bought) |
| Ayame | RenderHub · VFoxGames | VFox Ayame G9 | BOSS_DISK_ONLY | DAZ licence flag: Genesis game use needs the $50 Interactive Licence per product — do not ship DAZ mesh until bought (boss's call, not bought) |
| Chloe | RenderHub · VFoxGames | VFox Chloe G9 | BOSS_DISK_ONLY | DAZ licence flag: Genesis game use needs the $50 Interactive Licence per product — do not ship DAZ mesh until bought (boss's call, not bought) |
| Selene (HXD) | RenderHub · Hyxod | HXD Selene for Genesis 9 | BOSS_DISK_ONLY | DAZ licence flag: Genesis game use needs the $50 Interactive Licence per product — do not ship DAZ mesh until bought (boss's call, not bought) |
| Clemence | RenderHub · UndeadCrabb | Clemence Versatile Base G9 (morph base) | BOSS_DISK_ONLY | DAZ licence flag: Genesis game use needs the $50 Interactive Licence per product — do not ship DAZ mesh until bought (boss's call, not bought) |
| Donna Ricci | RenderHub · Flaunts3D | Free Character Morph Donna G9 | BOSS_DISK_ONLY | DAZ licence flag: Genesis game use needs the $50 Interactive Licence per product — do not ship DAZ mesh until bought (boss's call, not bought) |
| Emmy Kessler | RenderHub · Flaunts3D | Emmy Character Morph G9 | BOSS_DISK_ONLY | DAZ licence flag: Genesis game use needs the $50 Interactive Licence per product — do not ship DAZ mesh until bought (boss's call, not bought) |
| Laura Venn | RenderHub · Flaunts3D | Laura Character Morph G9 | BOSS_DISK_ONLY | DAZ licence flag: Genesis game use needs the $50 Interactive Licence per product — do not ship DAZ mesh until bought (boss's call, not bought) |
| Eirie Kimotahla | RenderHub · GrimmSpring | Eirie Kimotahla for Genesis 8 Female | IN_REPO | RenderHub Order 430601, $6.00, purchased 2026-12-08 via Shop Pay (sole paid purchase sanctioned). Archive sha256 c1252a250be3a5fc39f7de108f7e050ef04480a15cb9738e1ecf65a863ea007c, 51,443,640 B. Landed as binaries-pieces/binaries-pieces/eirie/ (3 pieces + manifest; reassembly reproduces sha256). File-verified teardown docs/EIRIE_TEARDOWN.md: own Head+Body morphs @1.0, 4x4096^2 skin, cellulite diffuse-painted, no gens in package, no hair/clothing. D0 BLOCKED on Genesis 8 Starter Essentials (base figure not on machine). DAZ licence flag: Genesis game use needs the $50 Interactive Licence per product — do not ship DAZ mesh until bought (boss's call, not bought) |

| Mukta | RenderHub · zaap | Mukta for Genesis 8 Female | IN_REPO | $0.00 free download 2026-12-09 (RenderHub free window, account Fmmgmars). Archive sha256 f9665ca703b6daa9d6f0b6dc33c9ba6c119fdb2ba49a9150699bcc6e3b932425, 94,560,750 B. Landed as binaries-pieces/binaries-pieces/mukta/ (5 pieces + manifest; reassembly reproduces sha256). File-verified inventory model-inventory/mukta.md: ZZ Mukta combined + Body (11,014 deltas) + Head (4,835 deltas) morphs, 4 JCMs, brow/lash/tear add-on geometries, Iray Uber skin MAT, 21 textures (face/torso/arms/legs at 4096x4096). No clothing, no hair, no anatomy in pack (gens via DAZ G8F Anatomical Elements add-on at port). Bare base PASS by construction. D0 render owed pending Genesis 8 Starter Essentials base. Free G8 version only — the $10 G8.1 and $2 G9 versions were NOT taken. DAZ licence flag: Genesis game use needs the $50 Interactive Licence per product — do not ship DAZ mesh until bought (boss's call, not bought) |
| Anemi | RenderHub · GordoElcorado | Anemi for Genesis 8 Female | IN_REPO | $0.00 free download 2026-12-09 (RenderHub free window, account Fmmgmars). Archive sha256 91376776b7c383da99b5856bafe12196b5fb4742730201309d54a8a40b905e7e, 83,917,459 B. Landed as binaries-pieces/binaries-pieces/anemi/ (5 pieces + manifest; reassembly reproduces sha256). File-verified inventory model-inventory/anemi.md: Body + Head morphs (both full-delta 16,556), eyebrow geometry, skin/brow/lash MATs, Eyes x4, Lips x5, Makeup x4, 35 textures (face/torso/arms/legs at 4096x4096), 9 maker promo PNGs. No clothing, no hair, no anatomy in pack (gens via DAZ G8F Anatomical Elements add-on at port). Bare base PASS by construction. D0 render owed pending Genesis 8 Starter Essentials base. DAZ licence flag: Genesis game use needs the $50 Interactive Licence per product — do not ship DAZ mesh until bought (boss's call, not bought) |
| Zhi | RenderHub · warloc | Zhi Morph for Genesis 8 Female | IN_REPO | $0.00 free download 2026-12-09 (RenderHub free window, account Fmmgmars). Archive sha256 f4640ea4b5ac5f813df9c765c925784b707c360173324ecc531f30615f9ca169, 313,099 B. Landed as binaries-pieces/binaries-pieces/zhi/ (1 piece + manifest; reassembly reproduces sha256). Morph-only pack: single full-character morph Zhi.dsf (full-delta 16,556 vs G8F base) + control PNG + README. No skin textures, no presets, no clothing, no hair, no anatomy in pack. Bare base PASS by construction once built on the G8F base. D0 render owed pending Genesis 8 Starter Essentials base. DAZ licence flag: Genesis game use needs the $50 Interactive Licence per product — do not ship DAZ mesh until bought (boss's call, not bought) |
### §5 Atlanta Alphas — stock GTA girls (OWNED)

| Girl | Source + maker | Original model | State | Evidence / next step |
|---|---|---|---|---|
| Rosa Delgado | GTA 5 stock + mod packs | MP Female (mp_f_freemode_01) + Nivinha/serskyamn body pack family | BOSS_DISK_ONLY | Stock GTA V ped — base file lives in the boss's GTA install; mod packs in his downloads/ |
| Summer Brooks | GTA 5 stock + mod packs | Beach 01 (a_f_y_beach_01) | BOSS_DISK_ONLY | Stock GTA V ped — base file lives in the boss's GTA install; mod packs in his downloads/ |
| Coral Reyes | GTA 5 stock + mod packs | Beach 02 (a_f_y_beach_02) | BOSS_DISK_ONLY | Stock GTA V ped — base file lives in the boss's GTA install; mod packs in his downloads/ |
| Tara Vale | GTA 5 stock + mod packs | Topless 01 (a_f_y_topless_01) | BOSS_DISK_ONLY | Stock GTA V ped — base file lives in the boss's GTA install; mod packs in his downloads/ |
| Diamond Cole | GTA 5 stock + mod packs | Stripper 01 (s_f_y_stripper_01) | BOSS_DISK_ONLY | Stock GTA V ped — base file lives in the boss's GTA install; mod packs in his downloads/ |
| Ruby Hart | GTA 5 stock + mod packs | Stripper 02 (s_f_y_stripper_02) | BOSS_DISK_ONLY | Stock GTA V ped — base file lives in the boss's GTA install; mod packs in his downloads/ |
| Lexi Lane | GTA 5 stock + mod packs | StripperLite (s_f_y_stripperlite) | BOSS_DISK_ONLY | Stock GTA V ped — base file lives in the boss's GTA install; mod packs in his downloads/ |
| Brenda 'Brick' Mason | GTA 5 stock + mod packs | Bodybuilder (a_f_m_bodybuild_01) + Redragoon Better Muscle Female variant | BOSS_DISK_ONLY | Stock GTA V ped — base file lives in the boss's GTA install; mod packs in his downloads/ |

### §6 Nivinha modded stock peds (OWNED)

| Girl | Source + maker | Original model | State | Evidence / next step |
|---|---|---|---|---|
| Natasha Ferro | GTA5-Mods · Nivinha | Spyactress (u_f_y_spyactress) | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Liz Marano | GTA5-Mods · Nivinha | EastSA 03 'Liz' (a_f_y_eastsa_03) | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Mercedes Kane | GTA5-Mods · Nivinha | Hooker 03 (s_f_y_hooker_03) | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Candy Rourke | GTA5-Mods · Nivinha | Hooker 02 (s_f_y_hooker_02) | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Vivienne Ashford | GTA5-Mods · Nivinha | SCDressy (a_f_y_scdressy_01) | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Roxy Delane | GTA5-Mods · Nivinha | Bartender 01 | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Ines Duarte | GTA5-Mods · Nivinha | Maid (s_f_m_maid_01) | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Amanda | GTA5-Mods · Nivinha | Wonderful Amanda | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Georgina Cheng | GTA5-Mods · Nivinha | Georgina Cheng | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Maryann | GTA5-Mods · Nivinha | Ig Maryann | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Felicity Grant | GTA5-Mods · Nivinha | Bride (ig_bride + csb_bride) | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Miranda | GTA5-Mods · Nivinha | Miranda (u_f_m_miranda) | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Dana Whitaker | GTA5-Mods · Nivinha | Cop 01 (s_f_y_cop_01) | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Billie Sandoval | GTA5-Mods · Nivinha | Ranger 01 (s_f_y_ranger_01) | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Lena Fischer | GTA5-Mods · Nivinha | Tourist 02 | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Janet Pruitt | GTA5-Mods · Nivinha | Ig Janet with physics (physics donor) | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |

### §7 Sims 4 girls (OWNED — one pack)

| Girl | Source + maker | Original model | State | Evidence / next step |
|---|---|---|---|---|
| Megan Doyle | GTA5-Mods · alex189 & saldin93 | Sims 4 Custom Female Ped v3.0 — Samantha, default skin | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Ashley Reed | GTA5-Mods · alex189 & saldin93 | Sims 4 Custom Female Ped v3.0 — Lana, default skin | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Kayla Frost | GTA5-Mods · alex189 & saldin93 | Sims 4 Custom Female Ped v3.0 — Samantha, alternate skin | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Vanessa Cruz | GTA5-Mods · alex189 & saldin93 | Sims 4 Custom Female Ped v3.0 — Lana, alternate skin | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |

### §8 Named candidate peds (OWNED)

| Girl | Source + maker | Original model | State | Evidence / next step |
|---|---|---|---|---|
| Sophia Lin | GTA5-Mods · xPinkyPoohx | Sophia add-on ped v1.4 | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Harley Quinn | GTA5-Mods · alex189 & Spud | Harley Quinn Injustice 2 ped v1.1 | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |

### §9 GTA add-on peds Batch 6 (OWNED)

| Girl | Source + maker | Original model | State | Evidence / next step |
|---|---|---|---|---|
| A2 | GTA5-Mods · alex189 | 2B & A2 pack v2.1 | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Kira Volkov | GTA5-Mods · alex189 | Cyberpunk Custom Female v1.1 | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Sofia Herrera | GTA5-Mods · thebegin10 | Sofia Latina Female V9.0 | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Cindy Aurum | GTA5-Mods · alex189 | Cindy Aurum FFXV pack | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Ronin | GTA5-Mods · alex189 | Ronin (Rogue Company) v1.1a | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Bianca Serrano | GTA5-Mods · Sul2man | 'Lucia Caminos' fan-made ped v1.0.0 (+ LibertyCity version, unfiled) | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |

### §10 GTA add-on peds Batch 7 (OWNED)

| Girl | Source + maker | Original model | State | Evidence / next step |
|---|---|---|---|---|
| Black Cat | GTA5-Mods · Aymen2002 | Fortnite Black Cat | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Estella Romano | GTA5-Mods | Estella add-on ped | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Hitomi | GTA5-Mods (orig. Zareef) | Hitomi (DOA5) add-on ped | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Seori | GTA5-Mods · Starfox1993 | Seori NG4 v1.0 | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Psylocke | GTA5-Mods · nsh3t | Psylocke v1.0 | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Catwoman | GTA5-Mods · Starfox1993 + Free3D | Catwoman Telltale v4.0 + Catwoman V3 (Free3D) | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Lilith (Borderlands) | GTA5-Mods · Starfox1993 | Lilith Borderlands v2.0 | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Poison Ivy | GTA5-Mods · Nelison | Poison Ivy (Injustice 2 Mobile) | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Wonder Woman | GTA5-Mods + SmutBase · RedEyes | Wonder Woman MKvsDC ped + Blender model (2 formats) | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Jinx | GTA5-Mods · NcNc | Arcane Jinx | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Fernanda Alves | GTA5-Mods · badass22 | Brazilian Mestizo Girl — TEXTURE SET ONLY, rides on an external base ped not on GTA5-Mods | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |

### §11 GTA add-on peds Batch 8 (OWNED)

| Girl | Source + maker | Original model | State | Evidence / next step |
|---|---|---|---|---|
| Storm | GTA5-Mods · NOHABLOTAKATAKA | Storm (X-Men) | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Yor Forger | GTA5-Mods · NcNc | Yor Forger (Spy×Family) | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Jiyingying | GTA5-Mods · NcNc | Jiyingying | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Black Widow | GTA5-Mods · Ze Lacerda | Black Widow | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Adult Clementine | GTA5-Mods · Starfox1993 | Adult Clementine | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| She-Hulk | GTA5-Mods · TheFuumaSage | She-Hulk Classic | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |

### §12 Ped Collection girls (OWNED — Nivinha collections)

| Girl | Source + maker | Original model | State | Evidence / next step |
|---|---|---|---|---|
| Adriana Voss | GTA5-Mods · Nivinha (Ped Collections 2021/2022) | Business 01 | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Monica Hale | GTA5-Mods · Nivinha (Ped Collections 2021/2022) | Business 02 | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Priya Raman | GTA5-Mods · Nivinha (Ped Collections 2021/2022) | Business 03 | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Greta Lindqvist | GTA5-Mods · Nivinha (Ped Collections 2021/2022) | Business 04 | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Juno Park | GTA5-Mods · Nivinha (Ped Collections 2021/2022) | Hipster 01 | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Sadie Larkin | GTA5-Mods · Nivinha (Ped Collections 2021/2022) | Hipster 03 | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Kerry McIntosh | GTA5-Mods · Nivinha (Ped Collections 2021/2022) | Kerry McIntosh | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Frankie Russo | GTA5-Mods · Nivinha (Ped Collections 2021/2022) | FemBarber | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Destiny Starr | GTA5-Mods · Nivinha (Ped Collections 2021/2022) | Hooker 01 | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Joanie Krell | GTA5-Mods · Nivinha (Ped Collections 2021/2022) | Biker Chic (s_f_y_shop_mid) | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Poppy Mich | GTA5-Mods · Nivinha (Ped Collections 2021/2022) | Poppy Mich | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Tonya Reese | GTA5-Mods · Nivinha (Ped Collections 2021/2022) | Tonya | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Britta Sorensen | GTA5-Mods · Nivinha (Ped Collections 2021/2022) | Tennis 01 | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Scarlett Vane | GTA5-Mods · Nivinha (Ped Collections 2021/2022) | Vinewood 01 | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Kelsey Ward | GTA5-Mods · Nivinha (Ped Collections 2021/2022) | Baywatch | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Tanya Whitfield | GTA5-Mods · Nivinha (Ped Collections 2021/2022) | Beach 01 (a_f_m_beach_01) | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Tiffany Cross | GTA5-Mods · Nivinha (Ped Collections 2021/2022) | BevHills (a_f_m_bevhills_01) | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Amber Sloane | GTA5-Mods · Nivinha (Ped Collections 2021/2022) | BevHills 01 (a_f_y_bevhills_01) | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Heather Blythe | GTA5-Mods · Nivinha (Ped Collections 2021/2022) | BevHills set 3 | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Ginger Malloy | GTA5-Mods · Nivinha (Ped Collections 2021/2022) | Vinewood 03 | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Heidi Brunner | GTA5-Mods · Nivinha (Ped Collections 2021/2022) | Tourist 01 | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Maude Ellery | GTA5-Mods · Nivinha (Ped Collections 2021/2022) | Hipster 04 | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Sana Iqbal | GTA5-Mods · Nivinha (Ped Collections 2021/2022) | Yoga (a_f_y_yoga_01) | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Zoe Lindgren | GTA5-Mods · Nivinha (Ped Collections 2021/2022) | Runner (a_f_y_runner_01) | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Romy Castellano | GTA5-Mods · Nivinha (Ped Collections 2021/2022) | Skater (a_f_y_skater_01) | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |

### §13 Carolina stock pool (OWNED)

| Girl | Source + maker | Original model | State | Evidence / next step |
|---|---|---|---|---|
| Tasha Greer | GTA 5 stock | Fitness 01 | BOSS_DISK_ONLY | Stock GTA V ped — base file lives in the boss's GTA install |
| Nadia Petrova | GTA 5 stock | Fitness 02 | BOSS_DISK_ONLY | Stock GTA V ped — base file lives in the boss's GTA install |
| Ebony Slater | GTA 5 stock | SouCent 03 | BOSS_DISK_ONLY | Stock GTA V ped — base file lives in the boss's GTA install |
| Shanice Boyd | GTA 5 stock | FatBla 01 | BOSS_DISK_ONLY | Stock GTA V ped — base file lives in the boss's GTA install |
| Marla Eddings | GTA 5 stock | FatCult 01 | BOSS_DISK_ONLY | Stock GTA V ped — base file lives in the boss's GTA install |
| Debbie Kowalski | GTA 5 stock | FatWhite 01 | BOSS_DISK_ONLY | Stock GTA V ped — base file lives in the boss's GTA install |
| Rochelle Vance | GTA 5 stock | SouCent M 01 | BOSS_DISK_ONLY | Stock GTA V ped — base file lives in the boss's GTA install |
| Bambi Sorrel | GTA 5 stock | GenHot 01 | BOSS_DISK_ONLY | Stock GTA V ped — base file lives in the boss's GTA install |
| Alana Prescott | GTA 5 stock | Princess (u_f_y_princess) | BOSS_DISK_ONLY | Stock GTA V ped — base file lives in the boss's GTA install |
| Winnie Callahan | GTA 5 stock | Golfer (a_f_y_golfer_01) | BOSS_DISK_ONLY | Stock GTA V ped — base file lives in the boss's GTA install |
| Keisha Freeman | GTA 5 stock | SouCent 01 | BOSS_DISK_ONLY | Stock GTA V ped — base file lives in the boss's GTA install |
| Latonya Pierce | GTA 5 stock | SouCent 02 | BOSS_DISK_ONLY | Stock GTA V ped — base file lives in the boss's GTA install |

### §14 itch.io free batch (OWNED)

| Girl | Source + maker | Original model | State | Evidence / next step |
|---|---|---|---|---|
| Pippa Novak | itch.io · ManNeko | Low Poly Girl | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Raven | itch.io · Grigory Petrov | Raven — free female soldier v1.0 | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Wren Halloway | itch.io · RetroStyle Games | Stylized Female Character FREE (FBX) | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Huntress | itch.io · AHTu20 | Huntress Lite | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |

### §15 K/DA ALL OUT pack (OWNED)

| Girl | Source + maker | Original model | State | Evidence / next step |
|---|---|---|---|---|
| Ahri | GTA5-Mods | K/DA ALL OUT Ahri — loose files, needs a dlc build | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Akali | GTA5-Mods | K/DA ALL OUT Akali — loose files, needs a dlc build | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Evelynn | GTA5-Mods | K/DA ALL OUT Evelynn — loose files, needs a dlc build | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Kai'Sa | GTA5-Mods | K/DA ALL OUT Kai'Sa — loose files, needs a dlc build | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Seraphine | GTA5-Mods | K/DA ALL OUT Seraphine — loose files, needs a dlc build | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |

### §16 Landed but unfiled (OWNED — boss's browser_downloads/)

| Girl | Source + maker | Original model | State | Evidence / next step |
|---|---|---|---|---|
| Tzarina Katarin | SmutBase · Keoming | Tzarina Katarin — Total War (Katarin-Full.zip) | IN_REPO | Re-downloaded via live browser 2026-12-08 (SmutBase project b454e4e6, listing maker Eteeming); Katarin-Full.zip sha256 c85380ccbd90db284a28650e898f47510cde130c4ed975ce9bd671bac0baf4f6. Landed as binaries-pieces/katarin. Inspected: G8F body with genitalia slots + full genital morph set, Ice + Sexy outfits separate, 308-bone rig — see D0_CHECKS. |
| Selene (Underworld) | Free3D | Selenne V3 / Selene (Underworld) | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |
| Paloma Duarte | 1DesignTool | Day of the Dead Baker (GLB, La Catrina) | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |

### §20 Rocketbox extras (OWNED)

| Girl | Source + maker | Original model | State | Evidence / next step |
|---|---|---|---|---|
| Amira Haddad | Microsoft Rocketbox (GitHub, MIT) | Avatar Female_Adult_06 — FBX + facial FBX + textures + .max | IN_REPO | IN REPO: refetch/rocketbox-amira-haddad/ (fetched + verified Dec 6–7, FETCH_REPORT §1) |
| Zuri Bennett | Microsoft Rocketbox (GitHub, MIT) | Avatar Female_Party_02 — FBX + facial FBX + textures + .max | IN_REPO | IN REPO: refetch/rocketbox-zuri-bennett/ (fetched + verified Dec 6–7). NOTE: boss ruled Zuri a NO for the Jersey slot on 2026-12-07 (DECISIONS.md) — file stays in the library, she is not rostered there |

### §21 Roster extras 2 (OWNED)

| Girl | Source + maker | Original model | State | Evidence / next step |
|---|---|---|---|---|
| Petra Kovacs | 1DesignTool | 'Boxer' GLB, 65-bone Mixamo rig | IN_REPO | Working-copy GLB IN REPO: in-game-assets/sources/onedesigntool-boxer-petra/boxer.glb (8,588,288 B). Original zip (1DesignTool-Petra-Kovacs_model.zip) on boss's disk |
| Holly Kringle | Grab3D (CC0 1.0) | 'Mrs. Claus' — slim zip 57,567,292 B on boss's disk; FULL formats zip 173,489,111 B (SHA-256 c49fd8aa…) was staged at /root/holly on another machine, not here | BOSS_DISK_ONLY | Registry OWNED — file in downloads/ on the boss's machine; not on this VM, not in the repo. Next step is a copy from his machine (or a re-download inside the signed-in source run). |

### §22 CGTrader free assets (OWNED)

Free CGTrader downloads claimed by the free-claim sweep (account Fmmgmars, $0.00 each), landed as pieces + manifest under binaries-pieces/binaries-pieces/<slug>/.

| Girl | Source + maker | Original model | State | Evidence / next step |
|---|---|---|---|---|
| Stylized Female Character ("Freya") | CGTrader · KATANA2070 | Stylized Female Character Game Ready Free | IN_REPO | Landed 2026-12-09 as binaries-pieces/binaries-pieces/stylized-female-katana2070/ (RAR 62,292,547 B, 3 pieces + manifest, sha256 6cf9f264578130f48612c730d04c5e5878128d6cc182f5d304272e8b932e78ab). Archive holds Blend/Freya.blend (85,475,528 B): rigged, animated low-poly stylized female. CGTrader Royalty Free, $0. D0 file check (bare/anatomy) still owed before any signing talk. |
| Cartoon Hair 50+ pack (hairstyle pieces) | CGTrader · ThisisACTING | Cartoon hair low poly game ready 50 plus FREE | IN_REPO | Landed 2026-12-09 as binaries-pieces/binaries-pieces/cartoon-hair-50plus-thisisacting/ (OBJ 122,710,903 B, 6 pieces + manifest, sha256 1d6c71dd76c84d4df5685c8053aa995b26f13737440dbd3f22cb30a2e5348e84). One OBJ, 210 groups, 744,455 verts / 395,617 faces; .mtl referenced but not included. Registered as hairstyle pieces in components/cartoon-hair-50plus.json — split per style at fitting time, fitted per model. CGTrader Royalty Free, $0. |
| Sport Cycling Helmet (hard gear) | CGTrader · neofigurelab | Sport Cycling Helmet | IN_REPO | Landed 2026-12-09 as binaries-pieces/binaries-pieces/sport-cycling-helmet-neofigurelab/ (ZIP 4,673,492 B, 1 piece + manifest, sha256 3ad186a9830cdcdb993763ae46f018601def8406e6d289ea04a9f6da621f3d18). OBJ + MTL + diffuse PNG + 10 previews. Hard gear for the kits/logos row. CGTrader Royalty Free, $0. |
| Soccer Jersey + Shorts (TEMPLATE ONLY) | CGTrader · zeryab-shahid | Soccer Jersey and Shorts | IN_REPO (template) | Landed 2026-12-09 as binaries-pieces/binaries-pieces/soccer-kit-template-zeryab/ (OBJ 7,272,558 B, 1 piece + manifest, sha256 a142416d7cead70902bfbe20a0137ecbd89c4c81915360de2bb508623166647c). CLO export, 37,210 verts / 72,185 faces, .mtl not included. Modelled on a child character: kit-making PATTERN reference only, NOT a player asset. CGTrader Royalty Free, $0. |
| Ronaldo Siu celebration mocap | CGTrader · arazcreates | Ronaldo Siu celebration mocap (60 Hz FBX) | IN_REPO (EDITORIAL — not cleared for commercial ship) | Landed 2026-12-09 as binaries-pieces/binaries-pieces/ronaldo-siu-mocap-arazcreates/ (FBX 15,263,388 B, 1 piece + manifest, sha256 24586d0d7bc673ae8425c76e3069139ea7f931ab947cfccc4ce2da41774a9dbf). Skinned FBX, animation take(s). CGTrader Editorial License, $0 — reference/study only, NOT cleared for commercial ship. |
| Protective Knee Pads (hard gear) | CGTrader · neofigurelab | Generic Protective Knee Pads | IN_REPO | Landed 2026-12-09 as binaries-pieces/binaries-pieces/knee-pads-neofigurelab/ (ZIP 5,933,851 B, 1 piece + manifest, sha256 11709b4f7c8324378952cfb6bc79c5078fcc662f0371a137c67c83f65f128b4e). OBJ + MTL + basecolor PNG + 10 previews. Hard gear for the kits/logos row. CGTrader Royalty Free, $0. |

### §17 IN FLIGHT — Batch D, direct-route SmutBase run

| Girl | Source + maker | Original model | State | Evidence / next step |
|---|---|---|---|---|
| Karlach | SmutBase · KenjjooNSFW | Karlach (BG3), newest version | IN_REPO | Source .blend IN REPO as split pieces: source_chunks/models/karlach.blend.parts/ (176 MB in clone) |
| Lilith (Diablo v2.0) | SmutBase · Vana3D | Lilith, Diablo 4 v2.0 | IN_REPO (anatomy conditional) | Fetched via live browser 2026-12-08 (SmutBase project b7d254c8); Lilith_V2.0.blend sha256 b72a60d8361b77078acb5b8397aa139a06b599a0a55ee195e7c46f0155098318 + textures zip sha256 5336024a8d4ca46097c9ac56d0cd8df5904d64c769d0ba65e8fd52bf78e3. Landed as binaries-pieces/lilith + lilith-textures. Inspected: outfit/wings/tail fully separate, 697-bone rig, CC BY 4.0; Fem body has NO genital geometry/morphs (smooth) — gens component build needed for full D0 — see D0_CHECKS. NOTE: she is the Vana3D alternative, not the registry's (broken-URL) pinned Lilith. |
| Lilith (Diablo REWORK) | SmutBase · Plague of Humanity | Lilith REWORK + toe claws | NOT_FETCHED | SmutBase — Anubis bot-check blocks non-browser clients (verified 2026-12-07: project page serves the challenge to curl). Needs the signed-in live-browser pass; see fetch-queues/SMUTBASE_BATCH_D.md |
| Millie | SmutBase | Millie (Helluva Boss) v3.1 — only the 126 KB MustardUI zip is recorded as landed; the model itself is not in hand anywhere reachable | NOT_FETCHED | SmutBase — Anubis bot-check blocks non-browser clients (verified 2026-12-07: project page serves the challenge to curl). Needs the signed-in live-browser pass; see fetch-queues/SMUTBASE_BATCH_D.md |
| Yennefer | SmutBase · coderestricted | Yennefer v5 — project 32640 (proof: maker's DA release post) | IN_REPO | Fetched via live browser 2026-12-08 (SmutBase project 2874beed, "Yennefer of Vengerberg HD"); yennefer_v5 zip sha256 5bc755b9ea49e1c228eae543661a2e7ecc104c2c1a75e5af9e73dc478fa960e4 + textures zip sha256 4d61f515af68178f04e763df62b881dfc9288d66037e8eb3702ab1d0f2bffa5e. Landed as binaries-pieces/yennefer + yennefer-textures. Inspected: body carries full genital morph system (383 keys) + FBM body types, 15 outfit sets separate, 528-bone MHX rig, CC0 — see D0_CHECKS. |
| Kainé | SmutBase · keyd10iori | Kainé (both rars) | NOT_FETCHED | SmutBase — Anubis bot-check blocks non-browser clients (verified 2026-12-07: project page serves the challenge to curl). Needs the signed-in live-browser pass; see fetch-queues/SMUTBASE_BATCH_D.md |
| Ivy Valentine | SmutBase · lizartxy (on Mavixtious's model) | Ivy Valentine | NOT_FETCHED | SmutBase — Anubis bot-check blocks non-browser clients (verified 2026-12-07: project page serves the challenge to curl). Needs the signed-in live-browser pass; see fetch-queues/SMUTBASE_BATCH_D.md |
| Cipher | SmutBase (maker not captured) | Cipher (Honkai: Star Rail) | NOT_FETCHED | SmutBase — Anubis bot-check blocks non-browser clients (verified 2026-12-07: project page serves the challenge to curl). Needs the signed-in live-browser pass; see fetch-queues/SMUTBASE_BATCH_D.md |
| Juri Han | SmutBase · keyd10iori | Juri Han (SF6) | NOT_FETCHED | SmutBase — Anubis bot-check blocks non-browser clients (verified 2026-12-07: project page serves the challenge to curl). Needs the signed-in live-browser pass; see fetch-queues/SMUTBASE_BATCH_D.md |
| Morrigan (Dragon Age) | SmutBase · keyd10iori | Morrigan (Dragon Age) — NOT Morrigan Aensland; no denial on record for this girl | NOT_FETCHED | SmutBase — Anubis bot-check blocks non-browser clients (verified 2026-12-07: project page serves the challenge to curl). Needs the signed-in live-browser pass; see fetch-queues/SMUTBASE_BATCH_D.md |
| Junker Queen | SmutBase · MikuArt3D | Junker Queen v0.91 | NOT_FETCHED | SmutBase — Anubis bot-check blocks non-browser clients (verified 2026-12-07: project page serves the challenge to curl). Needs the signed-in live-browser pass; see fetch-queues/SMUTBASE_BATCH_D.md |

### §17 IN FLIGHT — Sketchfab/CGTrader run

| Girl | Source + maker | Original model | State | Evidence / next step |
|---|---|---|---|---|
| ZARYTHA | Sketchfab · Atahan3D | ZARYTHA | NOT_FETCHED | Sketchfab UID e14165c6f8504e7fb5399961356cb2f0 · page https://sketchfab.com/models/e14165c6f8504e7fb5399961356cb2f0 · author on page: Atahan3D · licence: CC Attribution · downloadable: True · faces: 802244. Download itself needs a Sketchfab sign-in (API returns 401 anonymously — verified 2026-12-07).  |
| MonsterGirl | Sketchfab · Tread / Mustafa.Yousif | MonsterGirl | NOT_FETCHED | Sketchfab UID 46a3e2f2b9984e27b34a47211a574cd2 · page https://sketchfab.com/models/46a3e2f2b9984e27b34a47211a574cd2 · author on page: Mustafa.Yousif · licence: CC Attribution · downloadable: True · faces: 239792. Download itself needs a Sketchfab sign-in (API returns 401 anonymously — verified 2026-12-07).  |
| Succubus (ÜNAL) | Sketchfab · Murat Can ÜNAL | Succubus | NOT_FETCHED | Sketchfab UID 15beee0986244e49946df310a693697e · page https://sketchfab.com/models/15beee0986244e49946df310a693697e · author on page: avanar · licence: CC Attribution · downloadable: True · faces: 33794 — AUTHOR MISMATCH vs registry pick, verify on page before downloading. Download itself needs a Sketchfab sign-in (API returns 401 anonymously — verified 2026-12-07).  |
| Succubus Boss | Sketchfab · SuccubusInSc | Succubus Boss (low-poly) | NOT_FETCHED | Sketchfab UID b08267e80373482887f978748bdd274c · page https://sketchfab.com/models/b08267e80373482887f978748bdd274c · author on page: SuccubusInSc · licence: CC Attribution · downloadable: True · faces: 1188. Download itself needs a Sketchfab sign-in (API returns 401 anonymously — verified 2026-12-07).  |
| Sheeva | Sketchfab · judgemk | Sheeva MK9 Revised | NOT_FETCHED | Sketchfab UID e36f64cb3b6a49acb0116f9f2a0b2937 · page https://sketchfab.com/models/e36f64cb3b6a49acb0116f9f2a0b2937 · author on page: judgmentfist · licence: CC Attribution · downloadable: True · faces: 19070 — AUTHOR MISMATCH vs registry pick, verify on page before downloading. Download itself needs a Sketchfab sign-in (API returns 401 anonymously — verified 2026-12-07).  |
| Urbosa | DeviantArt · Shinteo (alt version landed); registry pick was Sketchfab (CC) | Urbosa (BOTW) — Shinteo "Urbosa for G8F and G8.1F" DAZ pack | IN_REPO | Landed 2026-12-08 via the alt-version hunt: Shinteo DAZ pack downloaded from DeviantArt (free, maker's all-models-free policy), zip sha256 c5b0d278bc71886d6cc798ffe2e1c1d73b6f5aa97c5f6ce4b467e159b278d335, landed as binaries-pieces/urbosa-shinteo — G8F/G8.1F base figure + Shinteo body/head morphs, BOTW outfit as 11 separate clothing DUFs + 4 weapons; NO genital morphs included in the pack or referenced by it (anatomy via the separate DAZ G8F gens add-on) — see D0_CHECKS. The registry's Sketchfab pick (UID c3a5969657864f24906f31369252c142, Hypethehype16, CC BY) is the retail BOTW game mesh with no nude body per the hunt's page check, so it no longer needs fetching for league use. |
| Sylvera | Sketchfab · Atahan3D | Sylvera | NOT_FETCHED | Sketchfab UID bd243fb63a064cc58e7d92a52084d83d · page https://sketchfab.com/models/bd243fb63a064cc58e7d92a52084d83d · author on page: Atahan3D · licence: CC Attribution · downloadable: True · faces: 1966440. Download itself needs a Sketchfab sign-in (API returns 401 anonymously — verified 2026-12-07).  |
| Fenwillow | Sketchfab · Atahan3D | Fenwillow | NOT_FETCHED | Sketchfab UID e71b5a8e823547e981a5b035959be275 · page https://sketchfab.com/models/e71b5a8e823547e981a5b035959be275 · author on page: Atahan3D · licence: CC Attribution · downloadable: True · faces: 1951906. Download itself needs a Sketchfab sign-in (API returns 401 anonymously — verified 2026-12-07).  |
| Female Orc Warrior | Sketchfab · Bugra Work | Female Orc Warrior | NOT_FETCHED | Sketchfab UID fc3c01149daf40d6a8da6be88f458431 · page https://sketchfab.com/models/fc3c01149daf40d6a8da6be88f458431 · author on page: bugra.work · licence: CC Attribution · downloadable: True · faces: 1983538. Download itself needs a Sketchfab sign-in (API returns 401 anonymously — verified 2026-12-07).  |
| Goblin Warrior Girl | Sketchfab · kostikim | Goblin Warrior Girl | NOT_FETCHED | Sketchfab UID 5d5832c4e2c946c99ef2c8ed2677aec8 · page https://sketchfab.com/models/5d5832c4e2c946c99ef2c8ed2677aec8 · author on page: kostikim · licence: CC Attribution · downloadable: True · faces: 800038. Download itself needs a Sketchfab sign-in (API returns 401 anonymously — verified 2026-12-07).  |
| NEXMORA | Sketchfab · Atahan3D | NEXMORA | NOT_FETCHED | Sketchfab UID 074fa6aa2f8647f986bf014910e7c6be · page https://sketchfab.com/models/074fa6aa2f8647f986bf014910e7c6be · author on page: Atahan3D · licence: CC Attribution · downloadable: True · faces: 491436. Download itself needs a Sketchfab sign-in (API returns 401 anonymously — verified 2026-12-07).  |
| NOCTHERIA | Sketchfab · Atahan3D | NOCTHERIA | NOT_FETCHED | Sketchfab UID a6516abff8f34f7a99c4884427dc3633 · page https://sketchfab.com/models/a6516abff8f34f7a99c4884427dc3633 · author on page: Atahan3D · licence: CC Attribution · downloadable: True · faces: 1001450. Download itself needs a Sketchfab sign-in (API returns 401 anonymously — verified 2026-12-07).  |
| Sheva Alomar | Sketchfab · Otherspectre + Ghost73 | Sheva Alomar (×2 versions, 1 girl) | NOT_FETCHED | Sketchfab UID 92667bb379ad450b82d281306d80ea89 · page https://sketchfab.com/models/92667bb379ad450b82d281306d80ea89 · author on page: Ghost73_2 · licence: CC Attribution · downloadable: True · faces: 14244. Download itself needs a Sketchfab sign-in (API returns 401 anonymously — verified 2026-12-07).  |
| Elena | Sketchfab · Bancho (CC) | Elena (Street Fighter) | NOT_FETCHED | Sketchfab UID dc5fd772a1bb412dabf8749908a40b29 · page https://sketchfab.com/models/dc5fd772a1bb412dabf8749908a40b29 · author on page: Bancho · licence: CC Attribution · downloadable: True · faces: 21323. Download itself needs a Sketchfab sign-in (API returns 401 anonymously — verified 2026-12-07).  |
| Morwenna | Sketchfab · Atahan3D | MORWENNA // The Pale Widow | NOT_FETCHED | Sketchfab UID 23924548be5240b5b359f9c111d13328 · page https://sketchfab.com/models/23924548be5240b5b359f9c111d13328 · author on page: Atahan3D · licence: CC Attribution · downloadable: True · faces: 609996. Download itself needs a Sketchfab sign-in (API returns 401 anonymously — verified 2026-12-07).  |
| Serana | Sketchfab | Serana the Vampire (Skyrim), rigged | NOT_FETCHED | Sketchfab UID 4f987db91816465a97a02af30b02b66c · page https://sketchfab.com/models/4f987db91816465a97a02af30b02b66c · author on page: 5ce7c231c3cf44039bcbc63d4aebe1 · licence: CC Attribution · downloadable: True · faces: 31601 — AUTHOR MISMATCH vs registry pick, verify on page before downloading. Download itself needs a Sketchfab sign-in (API returns 401 anonymously — verified 2026-12-07).  |
| Jeanette Voerman | Sketchfab · Scou3er | Jeanette Voerman (VtM: Bloodlines) | NOT_FETCHED | Sketchfab UID 63e8a3f183c34cb3867c63f89c53d715 · page https://sketchfab.com/models/63e8a3f183c34cb3867c63f89c53d715 · author on page: Scou3er · licence: CC Attribution · downloadable: True · faces: 352219. Download itself needs a Sketchfab sign-in (API returns 401 anonymously — verified 2026-12-07).  |
| Shalltear Bloodfallen | Sketchfab · Shizu | Shalltear Bloodfallen (Overlord) | NOT_FETCHED | Sketchfab UID 029ebc4d29b7434989f6ed41a21685e4 · page https://sketchfab.com/models/029ebc4d29b7434989f6ed41a21685e4 · author on page: ShizuLikesSandwiches · licence: CC Attribution · downloadable: True · faces: 46912. Download itself needs a Sketchfab sign-in (API returns 401 anonymously — verified 2026-12-07).  |
| Vampire Remade (Karma) | Sketchfab · Karma (@peepelss2) | Vampire (remade) | NOT_FETCHED | Sketchfab UID be226d4889914675bfbcd88c6bf4a881 · page https://sketchfab.com/models/be226d4889914675bfbcd88c6bf4a881 · author on page: peepelss2 · licence: CC Attribution · downloadable: True · faces: 10124. Download itself needs a Sketchfab sign-in (API returns 401 anonymously — verified 2026-12-07).  |
| Ninja Vampire-girl | Sketchfab · Woroking | Ninja Vampire-girl (CC BY-ND — download only, no edits) | NOT_FETCHED | Sketchfab UID 0a6f79a9b2c8408b920f77de463fe3b7 · page https://sketchfab.com/models/0a6f79a9b2c8408b920f77de463fe3b7 · author on page: Woroking · licence: CC Attribution-NoDerivs · downloadable: True · faces: 151590. Download itself needs a Sketchfab sign-in (API returns 401 anonymously — verified 2026-12-07).  |
| VYRA | Sketchfab · Atahan3D | VYRA // The Thorn Doll | NOT_FETCHED | Sketchfab UID d9ce414a5fd448b782c3d70beb8758dc · page https://sketchfab.com/models/d9ce414a5fd448b782c3d70beb8758dc · author on page: Atahan3D · licence: CC Attribution · downloadable: True · faces: 2798008. Download itself needs a Sketchfab sign-in (API returns 401 anonymously — verified 2026-12-07).  |
| VELIXIA | Sketchfab · Atahan3D | VELIXIA // The Pink Skull Siren | NOT_FETCHED | Sketchfab UID e64ddc57b2174c9886b6c74542a4e8b2 · page https://sketchfab.com/models/e64ddc57b2174c9886b6c74542a4e8b2 · author on page: Atahan3D · licence: CC Attribution · downloadable: True · faces: 762794. Download itself needs a Sketchfab sign-in (API returns 401 anonymously — verified 2026-12-07).  |
| Spectral Goth Punk | Sketchfab · muaaz.asim | Stylized Spectral Goth Punk | NOT_FETCHED | Sketchfab UID 401f64431efb46b1a67dc97f522a9f4c · page https://sketchfab.com/models/401f64431efb46b1a67dc97f522a9f4c · author on page: muaaz.asim · licence: CC Attribution · downloadable: True · faces: 49620. Download itself needs a Sketchfab sign-in (API returns 401 anonymously — verified 2026-12-07).  |
| Cat Girl | Sketchfab · VR Avatars | Cat Girl — Anime Character Model | NOT_FETCHED | Sketchfab UID c3ebdd8cadf549cda8fd01685bf76ed0 · page https://sketchfab.com/models/c3ebdd8cadf549cda8fd01685bf76ed0 · author on page: VR_Avatars · licence: CC Attribution · downloadable: True · faces: 44520. Download itself needs a Sketchfab sign-in (API returns 401 anonymously — verified 2026-12-07).  |
| Nocturna | Sketchfab · EnotoButerbrodo | Nocturna | NOT_FETCHED | Sketchfab UID 9d535c3eb51d45ddb51d6ca708f75fe5 · page https://sketchfab.com/models/9d535c3eb51d45ddb51d6ca708f75fe5 · author on page: EnotoButerbrodo · licence: CC Attribution · downloadable: True · faces: 271088. Download itself needs a Sketchfab sign-in (API returns 401 anonymously — verified 2026-12-07).  |
| Kalestra | Sketchfab · Alena (@aed) | Kalestra the Sorceress | NOT_FETCHED | Sketchfab UID 87637fba3f7c41d2bf23df2987185102 · page https://sketchfab.com/models/87637fba3f7c41d2bf23df2987185102 · author on page: aed · licence: CC Attribution · downloadable: True · faces: 17894 — AUTHOR MISMATCH vs registry pick, verify on page before downloading. Download itself needs a Sketchfab sign-in (API returns 401 anonymously — verified 2026-12-07).  |
| VAESMIRA | Sketchfab · Atahan3D | VAESMIRA // The Eclipse Matriarch | NOT_FETCHED | Sketchfab UID ad47ec0ae4324533ad4d8cb501b2909a · page https://sketchfab.com/models/ad47ec0ae4324533ad4d8cb501b2909a · author on page: Atahan3D · licence: CC Attribution · downloadable: True · faces: 842060. Download itself needs a Sketchfab sign-in (API returns 401 anonymously — verified 2026-12-07).  |
| DUSKRELLA | Sketchfab · Atahan3D | DUSKRELLA // The Ashen Whisper | NOT_FETCHED | Sketchfab UID 1df2e0ecd2364312a8d7821e45d180b2 · page https://sketchfab.com/models/1df2e0ecd2364312a8d7821e45d180b2 · author on page: Atahan3D · licence: CC Attribution · downloadable: True · faces: 489286. Download itself needs a Sketchfab sign-in (API returns 401 anonymously — verified 2026-12-07).  |
| Scarlet Witch | Sketchfab · YE YE + 3D Share | Scarlet Witch — Seaside Sorceress + animated low-poly (1 girl) | NOT_FETCHED | Sketchfab UID f9f6a6a728404b3a87ffef7345086877 · page https://sketchfab.com/models/f9f6a6a728404b3a87ffef7345086877 · author on page: YEEZY_YE · licence: CC Attribution · downloadable: True · faces: 173196 — AUTHOR MISMATCH vs registry pick, verify on page before downloading. Download itself needs a Sketchfab sign-in (API returns 401 anonymously — verified 2026-12-07).  |
| Swamp Witch | Sketchfab · Blue Spirit | Swamp Witch | NOT_FETCHED | Sketchfab UID 1c5cf4ff54b84eea86dc1c426dee7116 · page https://sketchfab.com/models/1c5cf4ff54b84eea86dc1c426dee7116 · author on page: Blue-Spirit · licence: CC Attribution · downloadable: True · faces: 105202. Download itself needs a Sketchfab sign-in (API returns 401 anonymously — verified 2026-12-07).  |
| Ice Witch | Sketchfab · lucia.m.criscuolo | Ice Witch | NOT_FETCHED | Sketchfab UID cf98dbfc20d0450cb07824ab88d2127c · page https://sketchfab.com/models/cf98dbfc20d0450cb07824ab88d2127c · author on page: lucia.m.criscuolo · licence: CC Attribution · downloadable: True · faces: 33796. Download itself needs a Sketchfab sign-in (API returns 401 anonymously — verified 2026-12-07).  |
| Evil Witch | Sketchfab · Mirriliem | Evil Witch | NOT_FETCHED | Sketchfab UID 5d44b70bb1b24160b2f620984b9d145c · page https://sketchfab.com/models/5d44b70bb1b24160b2f620984b9d145c · author on page: Mirriliem · licence: CC Attribution · downloadable: True · faces: 429589. Download itself needs a Sketchfab sign-in (API returns 401 anonymously — verified 2026-12-07).  |
| Witch 2 | Sketchfab · MATICS 0456 | Witch 2 | NOT_FETCHED | Sketchfab UID 2f3ec2f517dc49d2ae5a200ec27531c3 · page https://sketchfab.com/models/2f3ec2f517dc49d2ae5a200ec27531c3 · author on page: Matics_0456 · licence: CC Attribution · downloadable: True · faces: 1498578. Download itself needs a Sketchfab sign-in (API returns 401 anonymously — verified 2026-12-07).  |
| Anna Frolova's Witch | Sketchfab · Anna Frolova | 3D Witch Character | NOT_FETCHED | Sketchfab UID 52d2cafc27c1440c987764294a89d2eb · page https://sketchfab.com/models/52d2cafc27c1440c987764294a89d2eb · author on page: qnaman · licence: CC Attribution · downloadable: True · faces: 279941 — AUTHOR MISMATCH vs registry pick, verify on page before downloading. Download itself needs a Sketchfab sign-in (API returns 401 anonymously — verified 2026-12-07).  |
| Voodo Woman | Sketchfab · drifter33 | Voodo Woman | NOT_FETCHED | Sketchfab UID 07b7c4ad3efb4a31aaaafdac1dc90093 · page https://sketchfab.com/models/07b7c4ad3efb4a31aaaafdac1dc90093 · author on page: drifter33 · licence: CC Attribution · downloadable: True · faces: 5036. Download itself needs a Sketchfab sign-in (API returns 401 anonymously — verified 2026-12-07).  |
| Mora | Sketchfab · MoraAzul | Mora | NOT_FETCHED | Sketchfab UID 646c1b1210cd4a00a7c0d78697882cf4 · page https://sketchfab.com/models/646c1b1210cd4a00a7c0d78697882cf4 · author on page: MoraAzul · licence: None · downloadable: False · faces: 68800. Download itself needs a Sketchfab sign-in (API returns 401 anonymously — verified 2026-12-07).  UNDECIDED (boss's call pending): the resolved pick is NOT downloadable (isDownloadable=false) and earlier records warn the search pick may be the wrong model ('Chibi Draculaura'). Do not fetch until the boss rules and the right model is confirmed on the page. |
| Anna Blue | Sketchfab · Seraphim Sarov (per registry) | Anna Blue fan art (low-poly) | NOT_FETCHED | Sketchfab UID 408099f8e56e4c3f87411aef0dbb2123 · page https://sketchfab.com/models/408099f8e56e4c3f87411aef0dbb2123 · author on page: Songti · licence: CC Attribution · downloadable: True · faces: 5475 — AUTHOR MISMATCH vs registry pick, verify on page before downloading. Download itself needs a Sketchfab sign-in (API returns 401 anonymously — verified 2026-12-07).  UNDECIDED (boss's call pending): the live pick's author is Songti, not the registry's Seraphim Sarov — best-match pick, not author-confirmed. Verify on page before any download. |
| Succubus 4K | Sketchfab · BRANDON-KRANAWAY | '4K SUCUBO NUDE' | DENIED | Standard licence, not downloadable — struck 2026-12-06, never fetch |
| Cerberus | Sketchfab (Helltaker grid) | Cerberus (Helltaker) | DENIED | No licence, not downloadable — struck, never fetch |
| Lucifer | Sketchfab (Helltaker grid) | Lucifer (Helltaker) | DENIED | No licence, not downloadable — struck, never fetch |
| Beelzebub | Sketchfab (Helltaker grid) | Beelzebub (Helltaker) | DENIED | No licence, not downloadable — struck, never fetch |
| Elf Woman | Sketchfab · vsevideovalera | Elf Woman | DENIED | No licence stated, not downloadable — struck, never fetch |
| Vampire (kling) | Sketchfab · verena stabel (@kling) | Vampire | DENIED | No licence, not downloadable — struck, never fetch |
| Vampire Girl (Karma) | Sketchfab · Karma (@peepelss2) | Vampire girl | DENIED | No licence, not downloadable — struck, never fetch |

### §18 QUEUED — RenderHub queue (33 characters)

| Girl | Source + maker | Original model | State | Evidence / next step |
|---|---|---|---|---|
| Luna | RenderHub · VFoxGames | Luna | NOT_FETCHED | RenderHub — free account Fmmgmars, 5 free downloads/day cap. Needs the signed-in run (the old daily cron queue is in RENDERHUB_QUEUE.md). Product URLs are in RENDERHUB_EXPLORE.md / FREE_EQUIVALENTS.md / DIVERSITY_HUNT.md / ARCHETYPE_HUNT.md — verify FREE/$0.00 on the page before adding. |
| Vixen | RenderHub · VFoxGames | Vixen | NOT_FETCHED | RenderHub — free account Fmmgmars, 5 free downloads/day cap. Needs the signed-in run (the old daily cron queue is in RENDERHUB_QUEUE.md). Product URLs are in RENDERHUB_EXPLORE.md / FREE_EQUIVALENTS.md / DIVERSITY_HUNT.md / ARCHETYPE_HUNT.md — verify FREE/$0.00 on the page before adding. |
| Sarah | RenderHub · VFoxGames | Sarah | NOT_FETCHED | RenderHub — free account Fmmgmars, 5 free downloads/day cap. Needs the signed-in run (the old daily cron queue is in RENDERHUB_QUEUE.md). Product URLs are in RENDERHUB_EXPLORE.md / FREE_EQUIVALENTS.md / DIVERSITY_HUNT.md / ARCHETYPE_HUNT.md — verify FREE/$0.00 on the page before adding. |
| Eliana | RenderHub · VFoxGames (November Gift) | Eliana | NOT_FETCHED | RenderHub — free account Fmmgmars, 5 free downloads/day cap. Needs the signed-in run (the old daily cron queue is in RENDERHUB_QUEUE.md). Product URLs are in RENDERHUB_EXPLORE.md / FREE_EQUIVALENTS.md / DIVERSITY_HUNT.md / ARCHETYPE_HUNT.md — verify FREE/$0.00 on the page before adding. |
| Beatrice | RenderHub · VFoxGames | Beatrice | NOT_FETCHED | RenderHub — free account Fmmgmars, 5 free downloads/day cap. Needs the signed-in run (the old daily cron queue is in RENDERHUB_QUEUE.md). Product URLs are in RENDERHUB_EXPLORE.md / FREE_EQUIVALENTS.md / DIVERSITY_HUNT.md / ARCHETYPE_HUNT.md — verify FREE/$0.00 on the page before adding. PARTIAL: her G8 ZIP already landed 2026-12-04 (boss's disk, §18 DONE list); the G9 ZIP (34.6 MB) is secured in the account library but its download link failed 9 attempts — retry from My Downloads. |
| Vikings Lagertha | RenderHub · DazWraps | Vikings Lagertha | NOT_FETCHED | RenderHub — free account Fmmgmars, 5 free downloads/day cap. Needs the signed-in run (the old daily cron queue is in RENDERHUB_QUEUE.md). Product URLs are in RENDERHUB_EXPLORE.md / FREE_EQUIVALENTS.md / DIVERSITY_HUNT.md / ARCHETYPE_HUNT.md — verify FREE/$0.00 on the page before adding. |
| Jane | RenderHub · Sonne | Jane | NOT_FETCHED | RenderHub — free account Fmmgmars, 5 free downloads/day cap. Needs the signed-in run (the old daily cron queue is in RENDERHUB_QUEUE.md). Product URLs are in RENDERHUB_EXPLORE.md / FREE_EQUIVALENTS.md / DIVERSITY_HUNT.md / ARCHETYPE_HUNT.md — verify FREE/$0.00 on the page before adding. |
| Hippy Girl | RenderHub · al5929 | Hippy Girl | NOT_FETCHED | RenderHub — free account Fmmgmars, 5 free downloads/day cap. Needs the signed-in run (the old daily cron queue is in RENDERHUB_QUEUE.md). Product URLs are in RENDERHUB_EXPLORE.md / FREE_EQUIVALENTS.md / DIVERSITY_HUNT.md / ARCHETYPE_HUNT.md — verify FREE/$0.00 on the page before adding. |
| Jennifer | RenderHub · VFoxGames | Jennifer | NOT_FETCHED | RenderHub — free account Fmmgmars, 5 free downloads/day cap. Needs the signed-in run (the old daily cron queue is in RENDERHUB_QUEUE.md). Product URLs are in RENDERHUB_EXPLORE.md / FREE_EQUIVALENTS.md / DIVERSITY_HUNT.md / ARCHETYPE_HUNT.md — verify FREE/$0.00 on the page before adding. |
| Hikari | RenderHub · VFoxGames | Hikari | NOT_FETCHED | RenderHub — free account Fmmgmars, 5 free downloads/day cap. Needs the signed-in run (the old daily cron queue is in RENDERHUB_QUEUE.md). Product URLs are in RENDERHUB_EXPLORE.md / FREE_EQUIVALENTS.md / DIVERSITY_HUNT.md / ARCHETYPE_HUNT.md — verify FREE/$0.00 on the page before adding. |
| Cindy | RenderHub · VFoxGames (June Gift) | Cindy | NOT_FETCHED | RenderHub — free account Fmmgmars, 5 free downloads/day cap. Needs the signed-in run (the old daily cron queue is in RENDERHUB_QUEUE.md). Product URLs are in RENDERHUB_EXPLORE.md / FREE_EQUIVALENTS.md / DIVERSITY_HUNT.md / ARCHETYPE_HUNT.md — verify FREE/$0.00 on the page before adding. |
| Erika | RenderHub · VFoxGames | Erika | NOT_FETCHED | RenderHub — free account Fmmgmars, 5 free downloads/day cap. Needs the signed-in run (the old daily cron queue is in RENDERHUB_QUEUE.md). Product URLs are in RENDERHUB_EXPLORE.md / FREE_EQUIVALENTS.md / DIVERSITY_HUNT.md / ARCHETYPE_HUNT.md — verify FREE/$0.00 on the page before adding. |
| Daniella | RenderHub · VFoxGames | Daniella | NOT_FETCHED | RenderHub — free account Fmmgmars, 5 free downloads/day cap. Needs the signed-in run (the old daily cron queue is in RENDERHUB_QUEUE.md). Product URLs are in RENDERHUB_EXPLORE.md / FREE_EQUIVALENTS.md / DIVERSITY_HUNT.md / ARCHETYPE_HUNT.md — verify FREE/$0.00 on the page before adding. |
| Molly | RenderHub · VFoxGames | Molly | NOT_FETCHED | RenderHub — free account Fmmgmars, 5 free downloads/day cap. Needs the signed-in run (the old daily cron queue is in RENDERHUB_QUEUE.md). Product URLs are in RENDERHUB_EXPLORE.md / FREE_EQUIVALENTS.md / DIVERSITY_HUNT.md / ARCHETYPE_HUNT.md — verify FREE/$0.00 on the page before adding. |
| Sarah Sadie | RenderHub · Ohnomen | Sarah Sadie | NOT_FETCHED | RenderHub — free account Fmmgmars, 5 free downloads/day cap. Needs the signed-in run (the old daily cron queue is in RENDERHUB_QUEUE.md). Product URLs are in RENDERHUB_EXPLORE.md / FREE_EQUIVALENTS.md / DIVERSITY_HUNT.md / ARCHETYPE_HUNT.md — verify FREE/$0.00 on the page before adding. |
| Evelyn | RenderHub · Hyp-St | Evelyn | NOT_FETCHED | RenderHub — free account Fmmgmars, 5 free downloads/day cap. Needs the signed-in run (the old daily cron queue is in RENDERHUB_QUEUE.md). Product URLs are in RENDERHUB_EXPLORE.md / FREE_EQUIVALENTS.md / DIVERSITY_HUNT.md / ARCHETYPE_HUNT.md — verify FREE/$0.00 on the page before adding. |
| Valerie | RenderHub · Sonne | Valerie | NOT_FETCHED | RenderHub — free account Fmmgmars, 5 free downloads/day cap. Needs the signed-in run (the old daily cron queue is in RENDERHUB_QUEUE.md). Product URLs are in RENDERHUB_EXPLORE.md / FREE_EQUIVALENTS.md / DIVERSITY_HUNT.md / ARCHETYPE_HUNT.md — verify FREE/$0.00 on the page before adding. |
| Lucy Joyner | RenderHub · Ohnomen | Lucy Joyner | NOT_FETCHED | RenderHub — free account Fmmgmars, 5 free downloads/day cap. Needs the signed-in run (the old daily cron queue is in RENDERHUB_QUEUE.md). Product URLs are in RENDERHUB_EXPLORE.md / FREE_EQUIVALENTS.md / DIVERSITY_HUNT.md / ARCHETYPE_HUNT.md — verify FREE/$0.00 on the page before adding. |
| Ermine | RenderHub · undeadcrabb (feminine preset) | Ermine | NOT_FETCHED | RenderHub — free account Fmmgmars, 5 free downloads/day cap. Needs the signed-in run (the old daily cron queue is in RENDERHUB_QUEUE.md). Product URLs are in RENDERHUB_EXPLORE.md / FREE_EQUIVALENTS.md / DIVERSITY_HUNT.md / ARCHETYPE_HUNT.md — verify FREE/$0.00 on the page before adding. |
| Adya | RenderHub · warloc (morph) | Adya | NOT_FETCHED | RenderHub — free account Fmmgmars, 5 free downloads/day cap. Needs the signed-in run (the old daily cron queue is in RENDERHUB_QUEUE.md). Product URLs are in RENDERHUB_EXPLORE.md / FREE_EQUIVALENTS.md / DIVERSITY_HUNT.md / ARCHETYPE_HUNT.md — verify FREE/$0.00 on the page before adding. |
| Meena | RenderHub · zaap | Meena | IN_REPO | Landed 2026-12-08 (zip commit e491f36): binaries-pieces/binaries-pieces/meena/ (223 files / 122 MB extracted at landing). This §18 queue row was stale — she is in §4 territory now. G8F morph pack: bare base by construction, no anatomy in pack, D0 render owed on the Genesis 8 Female base (IM00042071-01, not yet landed). |
| Mukta | RenderHub · zaap | Mukta | IN_REPO | Landed 2026-12-09 — see the §4 row. |
| Thelma | RenderHub · Flaunts3D (morph) | Thelma | NOT_FETCHED | RenderHub — free account Fmmgmars, 5 free downloads/day cap. Needs the signed-in run (the old daily cron queue is in RENDERHUB_QUEUE.md). Product URLs are in RENDERHUB_EXPLORE.md / FREE_EQUIVALENTS.md / DIVERSITY_HUNT.md / ARCHETYPE_HUNT.md — verify FREE/$0.00 on the page before adding. |
| Icelynn | RenderHub · Kusmana | Icelynn | NOT_FETCHED | RenderHub — free account Fmmgmars, 5 free downloads/day cap. Needs the signed-in run (the old daily cron queue is in RENDERHUB_QUEUE.md). Product URLs are in RENDERHUB_EXPLORE.md / FREE_EQUIVALENTS.md / DIVERSITY_HUNT.md / ARCHETYPE_HUNT.md — verify FREE/$0.00 on the page before adding. |
| Ximena Azura | RenderHub · Kusmana | Ximena Azura | NOT_FETCHED | RenderHub — free account Fmmgmars, 5 free downloads/day cap. Needs the signed-in run (the old daily cron queue is in RENDERHUB_QUEUE.md). Product URLs are in RENDERHUB_EXPLORE.md / FREE_EQUIVALENTS.md / DIVERSITY_HUNT.md / ARCHETYPE_HUNT.md — verify FREE/$0.00 on the page before adding. |
| Emma | RenderHub · Henrika | Emma | NOT_FETCHED | RenderHub — free account Fmmgmars, 5 free downloads/day cap. Needs the signed-in run (the old daily cron queue is in RENDERHUB_QUEUE.md). Product URLs are in RENDERHUB_EXPLORE.md / FREE_EQUIVALENTS.md / DIVERSITY_HUNT.md / ARCHETYPE_HUNT.md — verify FREE/$0.00 on the page before adding. |
| Naya | RenderHub · (maker per RENDERHUB_QUEUE.md) | Naya | NOT_FETCHED | RenderHub — free account Fmmgmars, 5 free downloads/day cap. Needs the signed-in run (the old daily cron queue is in RENDERHUB_QUEUE.md). Product URLs are in RENDERHUB_EXPLORE.md / FREE_EQUIVALENTS.md / DIVERSITY_HUNT.md / ARCHETYPE_HUNT.md — verify FREE/$0.00 on the page before adding. |
| VFox Harley | RenderHub · VFoxGames (the FREE DAZ Harley — not the §8 ped) | VFox Harley | NOT_FETCHED | RenderHub — free account Fmmgmars, 5 free downloads/day cap. Needs the signed-in run (the old daily cron queue is in RENDERHUB_QUEUE.md). Product URLs are in RENDERHUB_EXPLORE.md / FREE_EQUIVALENTS.md / DIVERSITY_HUNT.md / ARCHETYPE_HUNT.md — verify FREE/$0.00 on the page before adding. |
| VFox Delphine | RenderHub · VFoxGames | VFox Delphine | NOT_FETCHED | RenderHub — free account Fmmgmars, 5 free downloads/day cap. Needs the signed-in run (the old daily cron queue is in RENDERHUB_QUEUE.md). Product URLs are in RENDERHUB_EXPLORE.md / FREE_EQUIVALENTS.md / DIVERSITY_HUNT.md / ARCHETYPE_HUNT.md — verify FREE/$0.00 on the page before adding. |
| Nadine | RenderHub · CaramelDream3D | Nadine | NOT_FETCHED | RenderHub — free account Fmmgmars, 5 free downloads/day cap. Needs the signed-in run (the old daily cron queue is in RENDERHUB_QUEUE.md). Product URLs are in RENDERHUB_EXPLORE.md / FREE_EQUIVALENTS.md / DIVERSITY_HUNT.md / ARCHETYPE_HUNT.md — verify FREE/$0.00 on the page before adding. |
| Zero Gravity Alien | RenderHub · Henrika | Zero Gravity Alien | NOT_FETCHED | RenderHub — free account Fmmgmars, 5 free downloads/day cap. Needs the signed-in run (the old daily cron queue is in RENDERHUB_QUEUE.md). Product URLs are in RENDERHUB_EXPLORE.md / FREE_EQUIVALENTS.md / DIVERSITY_HUNT.md / ARCHETYPE_HUNT.md — verify FREE/$0.00 on the page before adding. |
| Ginzyu | RenderHub · Kusmana | Ginzyu | NOT_FETCHED | RenderHub — free account Fmmgmars, 5 free downloads/day cap. Needs the signed-in run (the old daily cron queue is in RENDERHUB_QUEUE.md). Product URLs are in RENDERHUB_EXPLORE.md / FREE_EQUIVALENTS.md / DIVERSITY_HUNT.md / ARCHETYPE_HUNT.md — verify FREE/$0.00 on the page before adding. |
| Elegant Mesh Toon Woman | RenderHub · Elegant Mesh 3D (rigged fat toon woman) | Elegant Mesh Toon Woman | NOT_FETCHED | RenderHub — free account Fmmgmars, 5 free downloads/day cap. Needs the signed-in run (the old daily cron queue is in RENDERHUB_QUEUE.md). Product URLs are in RENDERHUB_EXPLORE.md / FREE_EQUIVALENTS.md / DIVERSITY_HUNT.md / ARCHETYPE_HUNT.md — verify FREE/$0.00 on the page before adding. |

### §18 QUEUED — DeviantArt list (16 rows)

| Girl | Source + maker | Original model | State | Evidence / next step |
|---|---|---|---|---|
| Claudia | DeviantArt · NekaSan (MMD) | Claudia | NOT_FETCHED | DeviantArt — needs the DA sign-in / live-browser pass (DA image/file hosts refuse non-browser fetches). Exact listing URL not pinned in the records — the signed-in run opens the maker's DA page and takes the download link from there; do not guess URLs. |
| E-Girl Vamp 2.0 | DeviantArt · AnaeaVampireMMD (MMD) | E-Girl Vamp 2.0 | NOT_FETCHED | DeviantArt — needs the DA sign-in / live-browser pass (DA image/file hosts refuse non-browser fetches). Exact listing URL not pinned in the records — the signed-in run opens the maker's DA page and takes the download link from there; do not guess URLs. |
| Bloody Queen | DeviantArt · AnaeaVampireMMD (MMD) | Bloody Queen | NOT_FETCHED | DeviantArt — needs the DA sign-in / live-browser pass (DA image/file hosts refuse non-browser fetches). Exact listing URL not pinned in the records — the signed-in run opens the maker's DA page and takes the download link from there; do not guess URLs. |
| Satanic Witch | DeviantArt · MijumaruNr1 (MMD) | Satanic Witch | NOT_FETCHED | DeviantArt — needs the DA sign-in / live-browser pass (DA image/file hosts refuse non-browser fetches). Listing: https://www.deviantart.com/mijumarunr1/art/MMD-satanic-witch-652304196 |
| Werewolf Girl | DeviantArt · Shuriisa (MMD — pack also holds zombie + vampire bench girls) | Werewolf Girl | NOT_FETCHED | DeviantArt — needs the DA sign-in / live-browser pass (DA image/file hosts refuse non-browser fetches). Exact listing URL not pinned in the records — the signed-in run opens the maker's DA page and takes the download link from there; do not guess URLs. |
| Ikumi Pastel Goth | DeviantArt · LunarPhases (MMD) | Ikumi Pastel Goth | NOT_FETCHED | DeviantArt — needs the DA sign-in / live-browser pass (DA image/file hosts refuse non-browser fetches). Exact listing URL not pinned in the records — the signed-in run opens the maker's DA page and takes the download link from there; do not guess URLs. |
| G-O-T-H-I-C Pack Girls | DeviantArt · hitosenpai (MMD multi-girl pack, count unknown) | G-O-T-H-I-C Pack Girls | NOT_FETCHED | DeviantArt — needs the DA sign-in / live-browser pass (DA image/file hosts refuse non-browser fetches). Exact listing URL not pinned in the records — the signed-in run opens the maker's DA page and takes the download link from there; do not guess URLs. |
| TDA Pastel Girl | DeviantArt · mikumikudence (MMD) | TDA Pastel Girl | NOT_FETCHED | DeviantArt — needs the DA sign-in / live-browser pass (DA image/file hosts refuse non-browser fetches). Exact listing URL not pinned in the records — the signed-in run opens the maker's DA page and takes the download link from there; do not guess URLs. |
| Pastel Winter Aoki | DeviantArt · TentaInk (MMD) | Pastel Winter Aoki | NOT_FETCHED | DeviantArt — needs the DA sign-in / live-browser pass (DA image/file hosts refuse non-browser fetches). Exact listing URL not pinned in the records — the signed-in run opens the maker's DA page and takes the download link from there; do not guess URLs. |
| Arisa | DeviantArt · PantheonMMD / skates99 (MMD) | Arisa | NOT_FETCHED | DeviantArt — needs the DA sign-in / live-browser pass (DA image/file hosts refuse non-browser fetches). Exact listing URL not pinned in the records — the signed-in run opens the maker's DA page and takes the download link from there; do not guess URLs. |
| AliSato Witch | DeviantArt · AliSato (MMD) | AliSato Witch | NOT_FETCHED | DeviantArt — needs the DA sign-in / live-browser pass (DA image/file hosts refuse non-browser fetches). Listing: https://www.deviantart.com/alisato/art/MMD-DL-RQ-Witch-521838273 |
| TDA Witches Pack | DeviantArt · march12tev (MMD multi-witch pack, count unknown) | TDA Witches Pack | NOT_FETCHED | DeviantArt — needs the DA sign-in / live-browser pass (DA image/file hosts refuse non-browser fetches). Listing: https://www.deviantart.com/march12tev/art/mmd-tda-witches-download-link-1226797633 |
| Witch Meen | DeviantArt · Meennie46 (MMD) | Witch Meen | NOT_FETCHED | DeviantArt — needs the DA sign-in / live-browser pass (DA image/file hosts refuse non-browser fetches). Listing: https://www.deviantart.com/meennie46/art/MMD-TDA-Witch-Meen-Halloween-Model-709153665 |
| Female Plus 2.0 | DeviantArt · ColorGaleria | Female Plus 2.0 | NOT_FETCHED | DeviantArt — needs the DA sign-in / live-browser pass (DA image/file hosts refuse non-browser fetches). Exact listing URL not pinned in the records — the signed-in run opens the maker's DA page and takes the download link from there; do not guess URLs. |
| Ella | DeviantArt · DeviantArt freebie shelf | Ella | NOT_FETCHED | DeviantArt — needs the DA sign-in / live-browser pass (DA image/file hosts refuse non-browser fetches). Listing: https://www.deviantart.com/cherubit/art/Freebie-Ella-for-G8F-UPDATED-847010889 |
| Kameo | DeviantArt · SAB64 (MMD) | Kameo | NOT_FETCHED | DeviantArt — needs the DA sign-in / live-browser pass (DA image/file hosts refuse non-browser fetches). Exact listing URL not pinned in the records — the signed-in run opens the maker's DA page and takes the download link from there; do not guess URLs. |

### §19 NOT OWNED

| Girl | Source + maker | Original model | State | Evidence / next step |
|---|---|---|---|---|
| Dani Vega | RenderHub · Mr shub (fan-made 'Lucia') | Lucia fan-made model — FREE listing, licence stated nowhere on the listing | NOT_FETCHED | No file exists anywhere yet. Identified 2026-12-07: the working name covers Mr shub's fan-made Lucia on RenderHub. Pull happens inside the signed-in RenderHub run (Fmmgmars, 5/day) and the licence must be read on the page at pull time — alternatives are all paid ($39–$53), list-only, FREE ONLY stands. |

## DENIED APPENDIX — struck names that are NOT registry rows (never fetch)

| Girl | Source | Why struck |
|---|---|---|
| Morrigan Aensland | Sketchfab · d1v1d1 | No licence stated, NOT downloadable — find a free/CC alternative |
| Lilith Aensland | Sketchfab · Tahldon | No licence stated, NOT downloadable — find a free/CC alternative |
| Aiwen (Gerudo #5) | Sketchfab · pearbook | NOT downloadable, no licence — find a free/CC alternative |

(Plus the 7 denied registry rows in §17 above = the struck 10. The ~75
hunt-stage rejections in WANT_DENY_LEDGER §B were never counted and stay out.)

## WHAT ONLY THE BOSS CAN UNBLOCK (honest remaining gap)

1. **His downloads/ folder (179 girls).** The files exist — on his machine.
   One copy run (Tailscale road or a push from that machine) moves all 179
   from BOSS_DISK_ONLY to in-hand. No download can substitute for the
   GTA ped packs and DAZ zips already sitting there.
2. **Sign-ins (97 not-fetched girls).** Sketchfab (37) — one login.
   SmutBase (10 Batch D) — signed-in live browser past Anubis.
   RenderHub (33 + Dani Vega) — Fmmgmars account, 5/day cap ≈ 7 days of runs.
   DeviantArt (16) — DA sign-in. All free, no payment anywhere.
3. **His calls, not fetches:** Mora + Anna Blue (unverified picks — rule
   in/out), the DAZ $50/product Interactive Licence question (§4 girls),
   Dani Vega's licence read at pull time.
