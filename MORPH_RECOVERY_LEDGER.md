# MORPH RECOVERY LEDGER — XXXSL morph/dial layer, recovery wave 1 (2026-12-06)

Scope: Suggestion 1 — recover the morph/shape-key layer that the 112 recovered
`.glb` files do not carry, by PULLING it from the models' own source packages
(repo rule: MORPH_STANDARD.md, "SOURCE FIRST"), plus inventory the free
morph/dial packs named in MORPH_STANDARD.md.

## HONEST COUNTS AT TOP

- **Recovered `.glb` morph check, re-verified this run:** all 112 files in
  `~/workspace/xxxsl-recovery/sources/` parsed with a stdlib glTF reader:
  **112/112 parsed, total morph targets across all 112 files = 0.** The gap
  this wave attacks is real.
- **Blender is NOT installed on this machine** (no binary found in PATH,
  /usr, /usr/local, /opt). Shape-key counts for `.blend` source packages
  therefore could not be run this wave; where a package was not downloaded,
  no count is claimed. Verification used instead: archive integrity +
  file-type counts inside the archive (zipfile), and glTF JSON parsing.
- **§1 SmutBase source packages downloaded this wave: 0 of 50.**
  Every SmutBase project page is behind the **Anubis proof-of-work bot
  check** — verified directly this run (see Evidence). Per instructions the
  bot check was NOT bypassed. All 50 are recorded LOGIN-OR-BOT-GATED below
  with their exact documented project URLs, ready for the parent agent's
  live-browser session (the route the project's own Batch D used: pooled
  browser session past Anubis, then the page's signed CDN links).
- **Free dial packs: 1 of 8 DOWNLOADED+VERIFIED** (SY 200 G8, 400 morph
  files), 5 LOGIN-GATED (RenderHub / Renderosity / DeviantArt free
  accounts), 1 partially DEAD-HOST (SY 200 G9 was ShareCG-only; ShareCG is
  shut down), 1 already OWNED on the user's disk (12 the Girls Morph Pack).

## EVIDENCE — the gates, as measured this run

- `curl https://smutba.se/project/36330/` (Cammy): HTTP 301 to the canonical
  project URL, then HTTP 200 with the Anubis challenge page
  ("Making sure you're not a bot!", `/.within.website/x/xess/` assets,
  "Proof of Work" / "CAPTCHA" strings in body). No file links served.
- `curl https://open3dlab.com`: HTTP 200, same Anubis challenge (7 matches).
- Mustard's own site `mustard3d.eu` loads publicly (no gate), but the model
  pages are documentation/changelogs — the downloads route back to the
  SmutBase project pages. No plain public file link exists there.
- `curl https://www.renderhub.com/kemel/3-morphs-for-g9`: HTTP 403 to plain
  curl, and RenderHub downloads require the free account (the project's own
  queue runs on the `Fmmgmars` account, 5 free/day).
- `curl https://sharecg.com/v/99782/…` (SY 200 G9): the domain now returns a
  JavaScript redirect to `/lander` — a parked page. DAZ forum posts confirm
  ShareCG shut down. The G9 SY 200 file is not downloadable there anymore.

---

## SECTION 1 — §1 SmutBase Blender originals (50 girls)

Source for every row: `MASTER_REGISTRY.md` §1 (girl + maker + original model
name) cross-checked against `DOWNLOAD_MANIFEST.md` SmutBase Batches A/B/C,
which record the exact project URL and the page-verified SHA-256 for the
files the earlier runs landed **on the user's own disk** (all 50 are OWNED
there — this wave's job was getting the same source packages onto THIS
machine, where the shape keys can be counted and pulled).

**Status for all 50 rows: LOGIN-OR-BOT-GATED — SmutBase (Anubis proof-of-work,
verified this run). No-login route tried: direct curl of the project page —
served the bot-check page, no download links. Unblock: parent-agent live
browser session past Anubis (Batch D method), then each page's own file
list. Expected contents per girl (from the manifest): the model `.blend`
(or `.zip`/`.7z`/`.rar` of it) + separate texture pack where the maker
publishes one — the `.blend` is where her shape keys live.**

| # | Girl | Maker | Documented SmutBase project | Manifest batch |
|---|---|---|---|---|
| 1 | Jill Valentine | Mustard | https://smutba.se/project/9de99c87-ad9b-4491-8209-51018008465d/ | A |
| 2 | Kasumi | Mustard | https://smutba.se/project/4b881840-b665-4c58-9d0a-62df656f9fde/ | A |
| 3 | Honoka | Mustard | https://smutba.se/project/fdf4b5e6-f1bf-4967-97ab-41a56a0d182b (also listed as project 580) | A |
| 4 | Ayane | Chrissy-Tee | https://smutba.se/project/3c403666-b57c-40a8-b85d-8792131fb2d4/ | A |
| 5 | Mila | Mustard | https://smutba.se/project/a754e46b-7f77-43b3-b934-054ae65cc430/ | A |
| 6 | NiCo | Mustard | https://smutba.se/project/3e8fadb0-ee84-4603-bb1f-959948a8d170/ | A |
| 7 | Rachel | CHERRYX3D | https://smutba.se/project/87c62d00-f63f-47e4-bf49-f3bf9f8b1ace/ | A |
| 8 | Claire Redfield | Mokujinh | https://smutba.se/project/475587be-9af8-4908-9916-2feeb6628b3c/ (manifest URL-corrected; the hunt's original URL hosts a different model) | A |
| 9 | Ashley Graham | Mokujinh | https://smutba.se/project/41ebe010-c0a1-4722-b2e0-2e153f8e378c/ | A |
| 10 | Ada Wong | keyd10iori | https://smutba.se/project/35856/ | A |
| 11 | Chun-Li | Lacoux3D | https://smutba.se/project/934c23d1-2d8e-4246-8b93-893e88b6e5e0/ | A |
| 12 | Cammy | lynya | https://smutba.se/project/36330/ (redirects to project 8a723a2b-ee74-42bc-8619-3e3789d0f82a) | A |
| 13 | Bayonetta | keyd10iori | No project URL in the manifest (two SmutBase listings exist; keyd10iori's Bayonetta 1.1 is the one on record as downloaded) | A |
| 14 | 2B | Likkez | No project URL in the manifest (two listings exist; Likkez's is the one on record) | A |
| 15 | Aerith Gainsborough | Mokujinh | https://smutba.se/project/8b617094-e6a1-47c2-982b-1d2c1aecfaa7 | A |
| 16 | Eve | Mustard | https://smutba.se/project/bc03664e-ed4c-4adc-aca9-71ae1fe2549f | A |
| 17 | Lara Croft | ChirpyChirp99 | https://smutba.se/project/32657/ — known package gap on record: Rise outfit textures part 2 are external-MediaFire only, not on SmutBase | A |
| 18 | Mai Shiranui | Digital Hell | https://smutba.se/project/927d7110-c101-46e3-baf0-f37ca655ab66/ | A |
| 19 | Shadowheart | Mustard | https://smutba.se/project/93fd304a-56bb-486e-b050-8575bf7ce6bc/ (Alpha 5 on disk; Alpha 6 does not exist) | B |
| 20 | Tina Armstrong | Mustard | https://smutba.se/project/f62eeeaf-a8d8-4e2e-b773-15dc932f9960/ | B |
| 21 | Android 18 | Mustard | https://smutba.se/project/a74992b0-d82c-4790-a669-f35dacfe58ee/ | B |
| 22 | Scarlet | Mustard | https://smutba.se/project/b248bca0-949d-4a71-9666-edffd53dbe07/ | B |
| 23 | Jessie Rasberry | Mustard | https://smutba.se/project/44ebe2df-c11e-4195-9676-4f6a8abbb7e9/ | B |
| 24 | Cassie Cage | Mustard | https://smutba.se/project/4ec19b1c-f46c-4cdb-92ff-335839b7baff/ (split .7z, 2 parts) | B |
| 25 | Mythra | Mustard | https://smutba.se/project/ac51205b-9750-4cab-a42f-00e133538702/ | B |
| 26 | Aloy | Mustard | https://smutba.se/project/1e50ec26-5c01-477b-93f9-c48620af96af/ | B |
| 27 | Tsukushi | Mustard | https://smutba.se/project/73ff77d2-abcc-48a1-9ee5-f418a44ac19d/ | B |
| 28 | Momiji | Darkness-Ringo | https://smutba.se/project/08e8b0c1-6fd5-45dc-b693-6d340d1df328 | B |
| 29 | Nina Williams | Mokujinh | https://smutba.se/project/418dde1e-9dcc-4d33-a8b0-55bf1b78a904/ | B |
| 30 | Reina | Mokujinh | https://smutba.se/project/a01e9849-ff07-4321-a052-c4d03aceaa97/ | B |
| 31 | Widowmaker | SmutBase (CC) | https://smutba.se/project/31917 — ALSO on Open3DLab (ColonelYobo OW2 version), same Anubis gate | B |
| 32 | Mercy | SmutBase (CC) | https://smutba.se/project/31913 | B |
| 33 | Pharah | SmutBase (unnamed in registry) | https://smutba.se/project/431 | B |
| 34 | Ana Amari | MrBag3D | https://smutba.se/project/bf268477-1bd5-4347-89ce-8d3b8feec057/ | C |
| 35 | Menat | hobossy | https://smutba.se/project/a92deda0-e54d-445c-9241-60f195e47b44/ | C |
| 36 | Symmetra | GREENGRASS | https://smutba.se/project/3e25bb0d-b406-47b6-8651-ae8eaa1c327c/ | C |
| 37 | Laura Matsuda | Darber | https://smutba.se/project/c8eba649-c940-449a-838a-15d41cebbb67/ | C |
| 38 | Illari | AlexaVL | https://smutba.se/project/2284e9e5-7afe-4d49-8ec4-4873d0c710e0/ | C |
| 39 | Marisa | Vana3d | https://smutba.se/project/34a90aa7-5f2b-403f-84a7-760d547df4e7/ | C |
| 40 | Thrud | Plague99 | https://smutba.se/project/73101353-7764-4666-b8e0-dceb92cc1dd0/ | C |
| 41 | Sojourn | Dzooworks | https://smutba.se/project/314f3265-33c7-4f85-bbe2-feddd6330248/ | C |
| 42 | Tanya | Plague99 | https://smutba.se/project/442d16f4-863a-49c5-ba85-6e2641fd8cd5/ | C |
| 43 | Jade | xzCrystal3D | https://smutba.se/project/70ec6e45-a855-48ec-b805-bbbde69b4399/ | C |
| 44 | Jacqui Briggs | xzCrystal3D | https://smutba.se/project/fe424d64-976d-4ed6-90b5-62292c042082/ | C |
| 45 | Brigitte | Kaepora | https://smutba.se/project/ec47a4df-12b6-48aa-b063-85fc43c26bb3/ | C |
| 46 | Sindel | MrSmug | https://smutba.se/project/da29052e-c609-4ac2-9559-a0d4e6aeb21b/ | C |
| 47 | Julia Chang | Mokujinh | https://smutba.se/project/d9392d3f-0757-4343-94df-a5564722cde6/ | C |
| 48 | Sombra | Dreamrider | No project URL in the manifest excerpts on this machine; she is a Batch C girl (registry §1, v r0.0.2) — URL to be read off her SmutBase search listing in the browser session | C |
| 49 | Tifa Lockhart | Mustard | No project URL in `DOWNLOAD_MANIFEST.md` — Batch 1 has no section in the main manifest (it lives in `downloads/BATCH1_CONTENTS.md` on the user's disk, per CREATORS.md gap notes). File is OWNED on user disk (Tifa FFVIIR v5) | pre-A batch |
| 50 | Christie | Mustard | Same as Tifa: no project URL in the manifest on this machine; OWNED on user disk (Christie v1) | pre-A batch |

Notes:
- Batch B landed 15 of its 16 models in the original run; the manifest
  excerpts name 15 — the 16th is not identified in the local copies.
- §2's 16 extra Blender girls (Mustard batch, Open3DLab Julie/Master Raven/
  Zarya, SFMLab set, Gemma) are the natural wave 2; their pointers are in
  MASTER_REGISTRY.md §2 and the manifest's Mustard/Open3DLab batch sections.
  Open3DLab carries the same Anubis gate (verified), SFMLab was not tested
  this wave.
- Second-format GTA peds (Jill/Ada/Mai/2B/Lara via GTA5-Mods) are NOT morph
  sources — GTA ped files carry no Blender shape keys; the SmutBase
  `.blend` is the only morph source per girl. Not attempted, by design.

---

## SECTION 2 — Free morph/dial packs named in MORPH_STANDARD.md

| Pack | Documented source (verified this run) | Status |
|---|---|---|
| **SY 200 — G8 (SickleYield)** | DeviantArt page https://www.deviantart.com/sickleyield/art/SY-200-Free-Morphs-Genesis-8-756465264 carries the maker's own public Dropbox mirror; maker text: "PLEASE USE THE DROPBOX MIRROR" | **DOWNLOADED+VERIFIED** — `SY200-Free-Morphs-Genesis8_SickleYield.zip`, 5,494,543 B, sha256 `716a52307b7d645bfb363e7377d6b5f9c165ebab12744f80ebf1950b813b8ab1`, zip integrity OK, **415 entries, 400 `.dsf` morph files** under `data/DAZ 3D/Genesis 8/{Female,Male}/Morphs/SickleYield2018/SY200/` |
| **SY 200 — G9 (SickleYield)** | Was ShareCG-only: https://sharecg.com/v/99782/gallery/21/DAZ-Studio/SY-200-Free-Morphs-Merchant-Resource-G9 | **NOT FOUND (dead host)** — ShareCG has shut down; the domain returns a parked `/lander` redirect (verified by curl this run; DAZ forum confirms the shutdown). No other public mirror located this wave. Next action: ask on the DAZ forum thread / check the maker's DeviantArt for a re-upload |
| **kemel — 3 Morphs for G9** | RenderHub: https://www.renderhub.com/kemel/3-morphs-for-g9 ($0.00, freebie) | **LOGIN-OR-BOT-GATED — RenderHub** (free account; direct curl gets HTTP 403). Unblocks with the same RenderHub queue run as §4/§18 |
| **Gymbo dials** (Fitness Body Morph, Female Bodybuilder HD, Veronica FBB, Fantasy FBB — breast/butt/bodybuilder/fitness) | RenderHub storefront `renderhub.com/gymbo/…`, all $0.00 (e.g. /gymbo/fitness-body-morph-for-genesis-881-female, /gymbo/female-bodybuilder-body-morph-for-genesis-88-1-female) | **LOGIN-OR-BOT-GATED — RenderHub** (same account run as kemel) |
| **ITF Dev Kit** (InTheFlesh — anatomy + nipples, G9 Vol 1; G8F Dev Kit) | RenderHub: https://www.renderhub.com/intheflesh/itf-dev-kit-for-genesis-9-volume-1 and /intheflesh/itf-dev-kit-for-genesis-8-female, both $0.00. (His G8M kits were also on ShareCG/Gumroad $0 — dead/Gumroad-checkout routes) | **LOGIN-OR-BOT-GATED — RenderHub** (same account run) |
| **12 the Girls Morph Pack** (GenDragon3D — 12 face morphs + body morph) | RenderHub: https://www.renderhub.com/gendragon3d/12-the-girls | **LOGIN-GATED for this machine — RenderHub**; note the pack is **already OWNED on the user's disk** (532,475,520 B, hash-verified in DOWNLOAD_MANIFEST RenderHub Batch 1) — copying it from the user's downloads is faster than re-downloading |
| **dankedoo morph family** | DeviantArt freebies (e.g. Set of 10 Fantasy Ear Morphs for G9, Gigantic Ass Morph G9, set of 15 Imperfection Morphs G9) + RenderHub mirror under the `janey` storefront + Patreon | **LOGIN-OR-BOT-GATED — DeviantArt** (DA downloads need the free DA sign-in; the same sign-in that unblocks the §17/§18 MMD queue) |
| **Female Plus 2.0** (ColorGaleria) / **CGI Female Plus for G9** | Female Plus 2.0: DeviantArt (ColorGaleria, per registry §17 MMD shelf). CGI Female Plus for G9: Renderosity FreeStuff item 93991 (https://www.renderosity.com/freestuff/items/93991/cgi-female-plus-for-genesis-9) | **LOGIN-OR-BOT-GATED — DeviantArt / Renderosity** (both free accounts; Renderosity account exists but email unconfirmed per repo records) |
| **Sonsy Helpers Thick set** (HevieState3D "SONSY" series — Hip and Shoulder Helpers + Thick morphs) | Free packs via RenderHub (`renderhub.com/heviestate3d`), the maker's own store heviestate3d.com, and DeviantArt announcements | **LOGIN-OR-BOT-GATED — RenderHub / maker's store** (no plain public file link found this wave; his paid SONSY packs are out of scope under FREE ONLY) |
| **Face-morph shelf** (Renderosity FreeStuff) | renderosity.com/freestuff — the project's own shelf source per MORPH_STANDARD | **LOGIN-GATED — Renderosity** (free account; email unconfirmed) — one account run sweeps this + CGI Female Plus together |

Dial-pack totals: **8 named sources → 1 downloaded+verified (SY 200 G8,
400 morph files), 5 login-gated (RenderHub ×3 routes, DeviantArt,
Renderosity — 3 free accounts total), 1 already owned on user disk
(12 the Girls), 1 dead-host (SY 200 G9).**

## NEXT ACTIONS (named, in payoff order)
1. **Parent agent, live browser:** one SmutBase session past Anubis unlocks
   all 50 §1 packages (~26.5 GB per the manifest's batch totals) — pull the
   model files first (textures already hash-matched on the user disk),
   then count shape keys per `.blend` (needs Blender installed — it is
   NOT on this machine; install Blender or run the count on the user disk
   copies, which are identical files by SHA-256).
2. **RenderHub account run** (already queued for §18 girls): add kemel,
   all Gymbo, ITF Dev Kit G9+G8F, and 12 the Girls (skip if copied from
   user disk) to the same 5/day queue.
3. **DeviantArt sign-in run** (already queued for MMD): add SY 200's maker
   page, dankedoo's freebie shelf, Female Plus 2.0.
4. **Renderosity:** confirm the account email, then sweep FreeStuff
   face-morph shelf + CGI Female Plus G9.
5. **SY 200 G9:** hunt a live mirror (maker's DA / DAZ forum) — low
   priority, G8 set already covers the dial names.
