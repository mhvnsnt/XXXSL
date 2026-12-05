# COMPLETENESS RE-AUDIT — FULL PACKAGE RULE (2026-12-03)

Audit only — NOTHING was downloaded and nothing in `downloads/` was modified.
Question asked of every owned model: do we have EVERYTHING its maker ships —
all textures (every part), physics files, shape keys/morphs, rig/bones/joints/
skeleton, outfits, hair, materials?

## Method

- Records: DOWNLOAD_MANIFEST.md (per-file page URLs, sizes, contents),
  MODEL_AUDIT.md (per-archive listings for the first 46 archives),
  CHECKSUMS_SHA256.md (146 verified entries), physical `downloads/` listing
  (170 files, ~32 GB).
- DAZ ZIPs: contents listed directly from the ZIPs on disk in this pass and
  checked against what a complete DAZ package contains (character preset
  .duf + morph .duf/.dsf data + Materials .duf + texture images).
- SmutBase project pages: **could not be re-fetched in this pass** —
  smutba.se is blocked for plain fetching from this environment. So no
  SmutBase model's page file-list could be re-checked live. What IS on
  record: at download time, the SHA-256 of every downloaded SmutBase file
  was verified against the hash listed on its project page (29/29 Batch A,
  23/23 Batch B, 19/19 page-listed Batch C — see DOWNLOAD_MANIFEST.md).
  That proves the files we hold are exactly the maker's files. It does NOT
  prove a page offers no additional companion file we never took. Every
  SmutBase model is therefore UNVERIFIED on the "no extra files" question,
  except where the records themselves name a gap (Lara, Shadowheart).

## Headline counts

- **VERIFIED-COMPLETE: 78 packages**
  - 46 archives from MODEL_AUDIT.md (Batches 1–5 GTA peds/packs + Christie
    + Tifa) — full per-archive listings, all sets matched.
  - 8 Batch 6 GTA peds — full .ydd/.yft/.ymt/.ytd sets documented per ped.
  - 13 Batch 7 items — full ped sets / by-design presets documented.
  - 6 Batch 8 GTA peds — full sets documented.
  - 5 DAZ products (7 ZIPs, RenderHub Batch 1) — verified in this pass
    from the ZIPs on disk: every character ZIP holds its character preset
    .duf, Head/Body/Full morph .duf + .dsf data, Materials .duf, and its
    full texture set (Ayame 28 images, Chloe 24, Victoria G8 53,
    Victoria G9 29, Yasmin G8 39, Yasmin G9 34). Clemence is a morph-only
    product by design and is complete as such (APPLY/REMOVE .duf, 3 .dsf,
    displacement textures). Note: DAZ characters ride on DAZ's own
    Genesis 8/9 base figure, which is not part of these packages.
- **INCOMPLETE — named missing items: 3 owned models** (Lara Croft,
  Shadowheart, Brazilian Mestizo Girl) + 2 open questions below.
- **UNVERIFIED: 46 SmutBase models** (page file-lists not re-checkable;
  every file we hold is hash-verified as the maker's exact file).

## MISSING list — exactly what is missing and where it can be fetched

1. **Lara Croft (Blender, ChirpyChirp99, SmutBase project 32657)**
   - MISSING: Rise of the Tomb Raider outfit textures — part 2 of her
     outfit texture set. We hold parts 1 (extras), 3 (SOTR) and 4
     (classic) plus the body textures v4.2; part 2 is the only hole.
     Fetch from: the external **MediaFire link on her SmutBase project
     page** (https://smutba.se/project/32657/) — the file is not hosted
     on SmutBase itself.
   - MISSING: "Main Outfit Assets Bundle" (254.66 MB) listed on the same
     project page — outfit assets, not downloaded at batch time. Under
     the FULL PACKAGE RULE it counts as a companion file.
     Fetch from: her SmutBase project page (same URL above).

2. **Shadowheart (Blender, Mustard, SmutBase)**
   - BEHIND VERSION: on disk is the Alpha 5 model build; the project's
     current free build is Alpha 6 (Alpha 7 is Patreon-first). Textures
     on disk are the Alpha 2/3 pack as published.
     Fetch from: her SmutBase project page
     (https://smutba.se/project/93fd304a-56bb-486e-b050-8575bf7ce6bc/)
     or the maker's page at mustard3d.eu.

3. **Brazilian Mestizo Girl (GTA ped, badass22, GTA5-Mods)**
   - INCOMPLETE — VERDICT CHECKED 2026-12-03: the download is a texture
     set only (a_f_y_tourist_01.ytd, main + Alternative). The bundled
     file (actually named "MODEL NEEDED.txt", present in both the main
     folder and Alternative/) reads, word for word:
     "You need Mai Shiranui custom" +
     https://www.gta5-mods.com/player/mai-shiranui-king-of-fighter
     (the link is cut off mid-word in the file itself — that is the
     whole file). The Alternative copy's second line instead points to
     https://www.patreon.com/posts/extra-additional-8160773
     (also cut off in the file itself).
   - OUR OWNED MAI IS THE WRONG BASE. What we own is
     Mai-Shiranui-DOA5_Mai_Shiranui_V.rar — "Mai Shiranui V" by
     alex189 & saldin93 v1.5 (Batch 3), the DOA5-based ped with three
     sets named Mai / MaiS / MaiT. The base she needs is a different,
     separate ped: "Mai Shiranui Custom", the King of Fighters one.
     Different name, different listing, different files — and the
     Brazilian texture is an a_f_y_tourist_01.ytd, which does not
     match Mai V's Mai/MaiS/MaiT texture files at all, so it cannot
     simply be dropped onto the Mai we own.
   - EXACTLY WHAT IS NEEDED: the "Mai Shiranui Custom" (King of
     Fighters) ped — the base mesh/skeleton her texture set was made
     for. It lives at the GTA5-Mods page named in MODEL NEEDED.txt:
     https://www.gta5-mods.com/player/mai-shiranui-king-of-fighter
     (full page slug is longer; the bundled file itself truncates it
     there — search GTA5-Mods for "Mai Shiranui King of Fighters
     Custom" by alex189). Until that base is downloaded, her base
     mesh / skeleton counts as MISSING.

## Open questions (not counted as missing — existence not proven)

- **Ped Collection 2022 Part 02** — Part 01 is internally complete
  (17 full ped sets) and nothing inside it references a Part 02, but the
  name implies one may exist on the maker's GTA5-Mods page. Never
  confirmed either way. One page check settles it.
- **Momiji GTA ped (Alex189)** — NOT OWNED at all: her GTA5-Mods listing's
  download leads to dead external Mega links. Her Blender original
  (Darkness-Ringo, SmutBase) IS owned and complete as published. The GTA
  ped can only be fetched if the author re-uploads it.

## Not-free companions (flagged for honesty — NOT counted as missing)

These makers ship newer generations of models we own, but only behind
Patreon. The free public packages we hold are complete as freely
published; completing these would mean paying, which is the user's call:
- Tina Armstrong — Gen 3 (we hold the public Gen 1 v2b release).
- Mythra — Gen 3 (we hold the public Gen 1 release).

## UNVERIFIED list — SmutBase models whose page file-lists could not be re-checked

Every file below is SHA-256-verified against its page at download time;
what is unverified is only whether the page also offers companion files
(extra texture parts, physics/extras files) that were never taken.
Single-file .blend models are additionally unverified on packed-texture
counts (Christie's precedent: Mustard packs textures inside the .blend;
file sizes are consistent with packing, but each file was not opened in
Blender in this pass).

- Batch A (17): Jill Valentine, Kasumi (model Alpha 4 / textures Alpha 3
  pack — version pairing as published), Honoka, Ayane, Mila, NiCo,
  Rachel, Claire Redfield, Ashley Graham, Ada Wong (keyd10iori),
  Chun-Li, Cammy, Bayonetta, 2B (Likkez), Aerith, Eve (model Beta 10 /
  textures Beta 6–10 pack), Mai Shiranui (Digital Hell).
- Batch B (14): Tina Armstrong, Android 18, Scarlet, Jessie Rasberry,
  Cassie Cage (split 7z, both parts on disk), Mythra, Aloy, Tsukushi,
  Momiji (Blender), Nina Williams, Reina, Widowmaker, Mercy, Pharah
  (v5.3.45 — the latest v5 file; the older v4 file is a superseded
  version, not a companion).
- Batch C (15): Ana Amari, Menat, Symmetra, Laura Matsuda, Illari,
  Marisa, Thrud, Sojourn, Tanya, Jade, Jacqui Briggs, Brigitte, Sindel
  (model + props pack both on disk), Julia Chang (model + textures +
  rig_tools on disk), Sombra.
- Shared tool files: Mustard rig_tools and Mokujinh rig_tools are on
  disk (Mustard-rig-tools.zip, Julia-RigTools.zip) — the mandatory
  add-ons several of these models need are present.

## Verified-complete detail (non-SmutBase)

- MODEL_AUDIT.md archives 1–46: every standalone GTA ped has its
  matching .ydd (mesh) + .yft (skeleton) + .ymt + .ytd set; every
  physics-bearing Nivinha pack has its .yed; MP Female packs are
  component sets that ride on the stock skeleton by design (no .yft
  expected, except the two packs that ship their own physics skeleton —
  both present). Christie: all 90 textures packed in the .blend.
  Tifa: model + full 224-file texture pack.
- Batch 6 peds (2B & A2, Cyberpunk Custom Female, Lara Croft Custom
  Casual, Sofia Latina, Cindy Aurum, Ronin, Jill Valentine RE5): full
  sets per the manifest's per-ped contents notes.
- Batch 7: 13 of 14 verified (full sets; TikTok Latina Face and Blasian
  are face-preset-only products, complete as published; Better Muscle
  Female is a complete archive — held out of the install pack only
  because it is replace-type, not for any missing file).
- Batch 8 peds (Storm, Yor Forger, Jiyingying, Black Widow, Adult
  Clementine, She-Hulk): full sets per the manifest.
- DAZ RenderHub Batch 1: 5 products verified in this pass (see counts).

## Housekeeping note (not a completeness gap)

12 archives exist twice under two names (~542 MB, SHA-256 identical) —
listed in MODEL_AUDIT.md. Duplicates do not affect completeness.
