# XXXSL Starters — Source Register (Part 2A) — Dec 6, 2026

De-duplicated first, per Marquis Dec 6, 2026. No girl in this file is presented as a new find.
Every starter below is ALREADY in the system in some form — owned, in flight, or already exported in-game.
Nothing here is a "no model" girl: where a source file exists, its exact location is named; where a slot has no girl at all, it is called a GAP slot, not a girl.

## How to read this

- **Model exists at [location], not yet imported/exported/pushed** = the source file is real and named, the export/push step is what is still owed. That is the status for 24 of the 27 starters.
- **ALREADY EXPORTED IN-GAME** = a playable .glb exists on the builder's disk. Verify it; do not re-export it.
- **downloads/** and **renders/gallery_work/** live on the builder's disk (the other computer). They are gitignored, NOT in the repo, and NOT on this VM — this VM holds only the manifests, the kit proofs, and the part library. That is why this session could not pull the .blend files itself: SmutBase re-download is bot-walled and needs an account, GTA5-Mods needs a login, Sketchfab needs a sign-in/token, Google Drive holds no .blend files, and this VM is not joined to the tailnet.
- **Into the repo** means: the .glb goes to `builds/siren_league_game/models/<girl>.glb` via the GitHub API (no clone). Files over 100 MB cannot go through the contents API — those need Git LFS, which the API cannot do; that is a separate step, not a reason to call the girl missing.

## Headline counts (27 unique starters, 3 teams)

| | Count |
|---|---|
| Unique starters in scope (Stars 5 + Cairo 11 + Atlanta 11) | 27 |
| Already exported in-game (verify only: Tifa, Bayonetta) | 2 |
| Marisa — separate job, already exported, do not touch here | 1 |
| READY Blender working copy on the builder's disk, not yet exported | 15 (Stars 4 + Cairo 11) |
| GTA-format source complete on disk, not yet converted/exported | 8 (all Atlanta) |
| Model exists free on Sketchfab, not yet downloaded (Sheva) | 1 |
| GAP starter slots with no girl named at all (Stars, 6) | 6 — not girls, not counted above |

## Already in-game — verify only, do NOT re-export

| Girl | Team | Game file (builder's disk) | Notes |
|---|---|---|---|
| Tifa Lockhart | Atlanta Alphas | builds/siren_league_game/models/tifa.glb — 81.0 MB, 257 bones | ~5,300 shape keys NOT exported; bigger-memory pass owed |
| Bayonetta | Atlanta Alphas | builds/siren_league_game/models/bayonetta.glb — 264.8 MB, 203 bones, clean | — |
| Marisa | Atlanta Alphas | builds/siren_league_game/models/marisa.glb — 181.3 MB, 615 bones | SEPARATE JOB — do not touch here; costume reads light grey, flagged |
| Laura Matsuda (bench) | Atlanta Alphas | builds/siren_league_game/models/laura_matsuda.glb — 5.5 MB, 200 bones | Proven: fights on screen |
| Menat (bench) | Atlanta Alphas | builds/siren_league_game/models/menat.glb — 197.9 MB, 216 bones, clean | — |
| Master Raven (bench) | Atlanta Alphas | builds/siren_league_game/models/master_raven.glb — 126.6 MB, 277 bones | 2 spine bones missing in the animation map (spine_02/03) |

None of these six .glb files is in the repo today — only their .import receipts and manifests are. Copying them from the builder's disk into the repo is still owed.

## De-dup notes (girls the gallery listed twice / as new, who are NOT new)

- **Marisa** — already owned + Atlanta starter, already exported. Listed twice in the gallery (Stars brute + boss calls). Not a new Stars girl, not a new find.
- **Gemma** — already owned (Patreon free post → Drive, G9 body), UNASSIGNED. Listed twice in the gallery. Not new. Contested: Cairo tank 1 vs Stars brute 2 — a boss call, not a hunt.
- **Lady Dimitrescu** — already owned (HellHounds starter, deep threat), export blocked on bigger-memory RAM. Listed twice in the gallery. Not new, not a Stars girl unless Marquis transfers her.
- **Karlach, Thrud, Master Raven, Menat, Laura Matsuda, Wonder Woman** — already owned + assigned, in the gallery as boss-call/dual-roster options. Not new.

## Per-girl source locations

### Jill Valentine — San Antonio Stars

- **Positions:** Football RB / Basketball SG — team captain
- **Source:** SmutBase · Mustard (+ RE5 ped, GTA5-Mods · Legendkiller176)
- **Original archive (builder's disk):** downloads/ Jill-Valentine_model.zip (691,481,192 B); Jill-Valentine-RE5-Mansion_addon.rar
- **Working copy (builder's disk):** renders/gallery_work/jill/jill_re3rem_v13.blend (691,481,192 B)
- **Readiness:** READY — Blender opens her today
- **Game status:** NOT YET EXPORTED — no game .glb
- **Next step:** On the builder's disk: open the working-copy .blend in Blender 4.0.2, fit the Stars kit (white/gold/teal/emerald, S★T★A★R★S), export via the standard glTF exporter, verify in the Godot test project, save the .glb here, push it to the repo.
- **Notes:** Manifest: models_source_library/manifests/jill.json (repo). Dual-format: also owned as a GTA ped (one roster slot).
- **Kit:** Stars kit: white MAIN, bright star-yellow SECONDARY, teal seafoam TERTIARY, emerald 4th, hot pastel neon pink edge accents; S★T★A★R★S in the tall ornate swash script.
- **Save to:** `in-game-assets/san-antonio-stars/jill-valentine/` — .glb + renders + README.md (README lives here already; the .glb lands when the export is done on the builder's disk)

### Ada Wong — San Antonio Stars

- **Positions:** Football QB / Basketball PG
- **Source:** SmutBase · keyd10iori (+ RE2 ped, GTA5-Mods · alex189)
- **Original archive (builder's disk):** downloads/ Ada-Wong-Blender_model.rar; Ada-Wong-RE2_Ada_V_v1.5.zip (46,622,312 B)
- **Working copy (builder's disk):** renders/gallery_work/ada/Ada Wong.blend (798,110,388 B)
- **Readiness:** READY
- **Game status:** NOT YET EXPORTED — no game .glb
- **Next step:** On the builder's disk: open the working-copy .blend, fit the Stars kit, export via the standard glTF exporter, verify in Godot, save the .glb here, push it to the repo.
- **Notes:** Manifest: models_source_library/manifests/ada.json (repo). Dual-format: also owned as a GTA ped (one roster slot).
- **Kit:** Stars kit: white MAIN, bright star-yellow SECONDARY, teal seafoam TERTIARY, emerald 4th, hot pastel neon pink edge accents; S★T★A★R★S in the tall ornate swash script.
- **Save to:** `in-game-assets/san-antonio-stars/ada-wong/` — .glb + renders + README.md (README lives here already; the .glb lands when the export is done on the builder's disk)

### Claire Redfield — San Antonio Stars

- **Positions:** Football WR / Basketball SF
- **Source:** SmutBase · Mokujinh
- **Original archive (builder's disk):** downloads/ Claire-Redfield_model.zip (262,526,704 B); Claire-Redfield_textures.zip (1,083,254,829 B)
- **Working copy (builder's disk):** renders/gallery_work/claire/Claire by Mokujinh.blend (239,451,483 B)
- **Readiness:** READY
- **Game status:** NOT YET EXPORTED — no game .glb
- **Next step:** On the builder's disk: open the working-copy .blend, fit the Stars kit, export via the standard glTF exporter, verify in Godot, save the .glb here, push it to the repo.
- **Notes:** Manifest: models_source_library/manifests/claire.json (repo).
- **Kit:** Stars kit: white MAIN, bright star-yellow SECONDARY, teal seafoam TERTIARY, emerald 4th, hot pastel neon pink edge accents; S★T★A★R★S in the tall ornate swash script.
- **Save to:** `in-game-assets/san-antonio-stars/claire-redfield/` — .glb + renders + README.md (README lives here already; the .glb lands when the export is done on the builder's disk)

### Ashley Graham — San Antonio Stars

- **Positions:** Football bench/rotation / Basketball PF
- **Source:** SmutBase · Mokujinh
- **Original archive (builder's disk):** downloads/ Ashley-Graham_model.7z (490,253,304 B); Ashley-Graham_textures.7z (961,532,708 B)
- **Working copy (builder's disk):** renders/gallery_work/ashley/Ashley_Graham_v1.9.7_by_mokujinh.blend (425,697,443 B)
- **Readiness:** READY
- **Game status:** NOT YET EXPORTED — no game .glb
- **Next step:** On the builder's disk: open the working-copy .blend, fit the Stars kit, export via the standard glTF exporter, verify in Godot, save the .glb here, push it to the repo.
- **Notes:** Manifest: models_source_library/manifests/ashley.json (repo).
- **Kit:** Stars kit: white MAIN, bright star-yellow SECONDARY, teal seafoam TERTIARY, emerald 4th, hot pastel neon pink edge accents; S★T★A★R★S in the tall ornate swash script.
- **Save to:** `in-game-assets/san-antonio-stars/ashley-graham/` — .glb + renders + README.md (README lives here already; the .glb lands when the export is done on the builder's disk)

### Sheva Alomar — San Antonio Stars

- **Positions:** Football Line/TE / Basketball C
- **Source:** Sketchfab — free versions (2 in the Sketchfab/CGTrader run)
- **Original archive (builder's disk):** NOT DOWNLOADED — nothing on disk
- **Working copy (builder's disk):** NONE
- **Readiness:** NOT OWNED YET — the model exists on Sketchfab, free; the download run is DEAD (blocked on the Sketchfab Google sign-in)
- **Game status:** NOT YET EXPORTED — no game .glb (no source file yet)
- **Next step:** Complete the Sketchfab sign-in, relaunch the Sketchfab/CGTrader download run (or download the free Sheva model from Sketchfab directly), file the working copy under renders/gallery_work/sheva/, then fit the Stars kit, export via the standard glTF exporter, verify in Godot, save the .glb here, push it to the repo.
- **Notes:** No manifest exists yet (no sheva.json) — one gets written the day she lands. Roster status: IN FLIGHT (Sketchfab/CGTrader run).
- **Kit:** Stars kit: white MAIN, bright star-yellow SECONDARY, teal seafoam TERTIARY, emerald 4th, hot pastel neon pink edge accents; S★T★A★R★S in the tall ornate swash script.
- **Save to:** `in-game-assets/san-antonio-stars/sheva-alomar/` — .glb + renders + README.md (README lives here already; the .glb lands when the export is done on the builder's disk)

### Ana Amari — Cairo Sphinxes

- **Positions:** Football QB / Basketball PG — team captain
- **Source:** SmutBase · MrBag3D
- **Original archive (builder's disk):** downloads/ Ana-Amari_model.blend, loose (185,413,659 B)
- **Working copy (builder's disk):** renders/gallery_work/ana/src/Ana-Amari_model.blend (185,413,659 B)
- **Readiness:** READY
- **Game status:** NOT YET EXPORTED — no game .glb
- **Next step:** On the builder's disk: open the working-copy .blend, fit the Cairo kit (orange/white/dark grey + emerald + gold, gold usekh collar), export via the standard glTF exporter, verify in Godot, save the .glb here, push it to the repo.
- **Notes:** Manifest: models_source_library/manifests/ana.json (repo).
- **Kit:** Cairo kit: orange / white / dark grey + emerald 4th + bright yellow/gold; gold usekh broad collar around the jersey neck; sphinx in nemes headdress.
- **Save to:** `in-game-assets/cairo-sphinxes/ana-amari/` — .glb + renders + README.md (README lives here already; the .glb lands when the export is done on the builder's disk)

### Sojourn — Cairo Sphinxes

- **Positions:** Football RB / Basketball bench
- **Source:** SmutBase · Dzooworks
- **Original archive (builder's disk):** downloads/ Sojourn_model.zip (308,766,927 B)
- **Working copy (builder's disk):** renders/gallery_work/sojourn/src/Sojourn_1.0_release.blend (40,041,964 B)
- **Readiness:** READY
- **Game status:** NOT YET EXPORTED — no game .glb
- **Next step:** On the builder's disk: open the working-copy .blend, fit the Cairo kit, export via the standard glTF exporter, verify in Godot, save the .glb here, push it to the repo.
- **Notes:** Manifest: models_source_library/manifests/sojourn.json (repo).
- **Kit:** Cairo kit: orange / white / dark grey + emerald 4th + bright yellow/gold; gold usekh broad collar around the jersey neck; sphinx in nemes headdress.
- **Save to:** `in-game-assets/cairo-sphinxes/sojourn/` — .glb + renders + README.md (README lives here already; the .glb lands when the export is done on the builder's disk)

### Widowmaker — Cairo Sphinxes

- **Positions:** Football WR / Basketball SG
- **Source:** SmutBase (CC) + Open3DLab · ColonelYobo
- **Original archive (builder's disk):** downloads/ Widowmaker_textures.rar; Widowmaker_OW2_ColonelYobo.rar; Widowmaker_model.blend, loose (46,501,223 B)
- **Working copy (builder's disk):** renders/gallery_work/widowmaker_bl/ (81 files, 220,171,615 B)
- **Readiness:** READY
- **Game status:** NOT YET EXPORTED — no game .glb
- **Next step:** On the builder's disk: open the working-copy .blend, fit the Cairo kit, export via the standard glTF exporter, verify in Godot, save the .glb here, push it to the repo.
- **Notes:** Manifest: models_source_library/manifests/widowmaker.json (repo).
- **Kit:** Cairo kit: orange / white / dark grey + emerald 4th + bright yellow/gold; gold usekh broad collar around the jersey neck; sphinx in nemes headdress.
- **Save to:** `in-game-assets/cairo-sphinxes/widowmaker/` — .glb + renders + README.md (README lives here already; the .glb lands when the export is done on the builder's disk)

### Sombra — Cairo Sphinxes

- **Positions:** Football WR / Basketball bench
- **Source:** SmutBase · Dreamrider
- **Original archive (builder's disk):** downloads/ Sombra_model.blend, loose (888,609,430 B)
- **Working copy (builder's disk):** renders/gallery_work/sombra/src/Sombra_model.blend (888,609,430 B)
- **Readiness:** READY
- **Game status:** NOT YET EXPORTED — no game .glb
- **Next step:** On the builder's disk: open the working-copy .blend, fit the Cairo kit, export via the standard glTF exporter, verify in Godot, save the .glb here, push it to the repo.
- **Notes:** Manifest: models_source_library/manifests/sombra.json (repo). Large file — export on a machine with RAM headroom.
- **Kit:** Cairo kit: orange / white / dark grey + emerald 4th + bright yellow/gold; gold usekh broad collar around the jersey neck; sphinx in nemes headdress.
- **Save to:** `in-game-assets/cairo-sphinxes/sombra/` — .glb + renders + README.md (README lives here already; the .glb lands when the export is done on the builder's disk)

### Brigitte — Cairo Sphinxes

- **Positions:** Football TE / Basketball PF
- **Source:** SmutBase · Kaepora
- **Original archive (builder's disk):** downloads/ Brigitte_model.blend, loose (346,370,382 B)
- **Working copy (builder's disk):** renders/gallery_work/brigitte/src/Brigitte_model.blend (346,370,382 B)
- **Readiness:** READY
- **Game status:** NOT YET EXPORTED — no game .glb
- **Next step:** On the builder's disk: open the working-copy .blend, fit the Cairo kit, export via the standard glTF exporter, verify in Godot, save the .glb here, push it to the repo.
- **Notes:** Manifest: models_source_library/manifests/brigitte.json (repo).
- **Kit:** Cairo kit: orange / white / dark grey + emerald 4th + bright yellow/gold; gold usekh broad collar around the jersey neck; sphinx in nemes headdress.
- **Save to:** `in-game-assets/cairo-sphinxes/brigitte/` — .glb + renders + README.md (README lives here already; the .glb lands when the export is done on the builder's disk)

### Zarya — Cairo Sphinxes

- **Positions:** Football Line / Basketball C
- **Source:** Open3DLab · nextr3d (SmutBase listing mirror)
- **Original archive (builder's disk):** downloads/ Zarya_textures.zip (150,367,628 B); Zarya_model.blend, loose (49,797,156 B)
- **Working copy (builder's disk):** renders/gallery_work/zarya/src/Zarya_model.blend (49,797,156 B)
- **Readiness:** READY
- **Game status:** NOT YET EXPORTED — no game .glb
- **Next step:** On the builder's disk: open the working-copy .blend, fit the Cairo kit, export via the standard glTF exporter, verify in Godot, save the .glb here, push it to the repo.
- **Notes:** Manifest: models_source_library/manifests/zarya.json (repo).
- **Kit:** Cairo kit: orange / white / dark grey + emerald 4th + bright yellow/gold; gold usekh broad collar around the jersey neck; sphinx in nemes headdress.
- **Save to:** `in-game-assets/cairo-sphinxes/zarya/` — .glb + renders + README.md (README lives here already; the .glb lands when the export is done on the builder's disk)

### Junker Queen — Cairo Sphinxes

- **Positions:** Football Line / Basketball bench
- **Source:** SmutBase · MikuArt3D
- **Original archive (builder's disk):** downloads/ Junker-Queen_model.rar
- **Working copy (builder's disk):** renders/gallery_work/junkerqueen/src/JunkerQueen.blend (293,021,718 B)
- **Readiness:** READY
- **Game status:** NOT YET EXPORTED — no game .glb
- **Next step:** On the builder's disk: open the working-copy .blend, fit the Cairo kit, export via the standard glTF exporter, verify in Godot, save the .glb here, push it to the repo.
- **Notes:** Manifest: models_source_library/manifests/junkerqueen.json (repo). Roster status was IN FLIGHT (Batch D) — the working copy has since landed.
- **Kit:** Cairo kit: orange / white / dark grey + emerald 4th + bright yellow/gold; gold usekh broad collar around the jersey neck; sphinx in nemes headdress.
- **Save to:** `in-game-assets/cairo-sphinxes/junker-queen/` — .glb + renders + README.md (README lives here already; the .glb lands when the export is done on the builder's disk)

### Pharah — Cairo Sphinxes

- **Positions:** Football Line / Basketball SF
- **Source:** SmutBase · pharah-best-girl (Pharah v5)
- **Original archive (builder's disk):** downloads/ Pharah_model.zip (827,111,305 B)
- **Working copy (builder's disk):** renders/gallery_work/pharah/src/Pharah v5.3.45.blend (327,161,594 B)
- **Readiness:** READY
- **Game status:** NOT YET EXPORTED — no game .glb
- **Next step:** On the builder's disk: open the working-copy .blend, fit the Cairo kit, export via the standard glTF exporter, verify in Godot, save the .glb here, push it to the repo.
- **Notes:** Manifest: models_source_library/manifests/pharah.json (repo).
- **Kit:** Cairo kit: orange / white / dark grey + emerald 4th + bright yellow/gold; gold usekh broad collar around the jersey neck; sphinx in nemes headdress.
- **Save to:** `in-game-assets/cairo-sphinxes/pharah/` — .glb + renders + README.md (README lives here already; the .glb lands when the export is done on the builder's disk)

### Mercy — Cairo Sphinxes

- **Positions:** Football starter slot / Basketball bench
- **Source:** SmutBase (CC)
- **Original archive (builder's disk):** downloads/ Mercy_textures.rar; Mercy_model.blend, loose (48,337,631 B)
- **Working copy (builder's disk):** renders/gallery_work/mercy/src/Mercy_model.blend (working copy 96 files, 231,777,365 B)
- **Readiness:** READY
- **Game status:** NOT YET EXPORTED — no game .glb
- **Next step:** On the builder's disk: open the working-copy .blend, fit the Cairo kit, export via the standard glTF exporter, verify in Godot, save the .glb here, push it to the repo.
- **Notes:** Manifest: models_source_library/manifests/mercy.json (repo).
- **Kit:** Cairo kit: orange / white / dark grey + emerald 4th + bright yellow/gold; gold usekh broad collar around the jersey neck; sphinx in nemes headdress.
- **Save to:** `in-game-assets/cairo-sphinxes/mercy/` — .glb + renders + README.md (README lives here already; the .glb lands when the export is done on the builder's disk)

### Symmetra — Cairo Sphinxes

- **Positions:** Football starter slot / Basketball bench
- **Source:** SmutBase · GREENGRASS
- **Original archive (builder's disk):** downloads/ Symmetra_model.blend, loose (635,819,822 B)
- **Working copy (builder's disk):** renders/gallery_work/symmetra/src/Symmetra_model.blend (635,819,822 B)
- **Readiness:** READY
- **Game status:** NOT YET EXPORTED — no game .glb
- **Next step:** On the builder's disk: open the working-copy .blend, fit the Cairo kit, export via the standard glTF exporter, verify in Godot, save the .glb here, push it to the repo.
- **Notes:** Manifest: models_source_library/manifests/symmetra.json (repo). Large file — export on a machine with RAM headroom.
- **Kit:** Cairo kit: orange / white / dark grey + emerald 4th + bright yellow/gold; gold usekh broad collar around the jersey neck; sphinx in nemes headdress.
- **Save to:** `in-game-assets/cairo-sphinxes/symmetra/` — .glb + renders + README.md (README lives here already; the .glb lands when the export is done on the builder's disk)

### Illari — Cairo Sphinxes

- **Positions:** Football starter slot / Basketball bench
- **Source:** SmutBase · AlexaVL
- **Original archive (builder's disk):** downloads/ Illari_model.blend, loose (460,612,626 B)
- **Working copy (builder's disk):** renders/gallery_work/illari/src/Illari_model.blend (460,612,626 B)
- **Readiness:** READY — tone flag: her group shader renders pink-red (documented in SOURCE_LIBRARY.md, not a defect to fake away)
- **Game status:** NOT YET EXPORTED — no game .glb
- **Next step:** On the builder's disk: open the working-copy .blend, fit the Cairo kit, export via the standard glTF exporter, verify in Godot, save the .glb here, push it to the repo.
- **Notes:** Manifest: models_source_library/manifests/illari.json (repo).
- **Kit:** Cairo kit: orange / white / dark grey + emerald 4th + bright yellow/gold; gold usekh broad collar around the jersey neck; sphinx in nemes headdress.
- **Save to:** `in-game-assets/cairo-sphinxes/illari/` — .glb + renders + README.md (README lives here already; the .glb lands when the export is done on the builder's disk)

### Rosa Delgado — Atlanta Alphas

- **Positions:** Football QB / Basketball PG — team captain
- **Source:** GTA 5 stock MP Female + Nivinha mod family
- **Original archive (builder's disk):** downloads/ MP-Female-Breast-Physics-Butt-Thighs_NivBody_3.8.zip (28,325,033 B); MP-Female-Thick-3.8-Special-Physics_ThiclNivBody_2024.7z (61,067,976 B); Realistic-Naked-Body-MPFemale_realnakedbody.zip (113,724,520 B)
- **Working copy (builder's disk):** NONE — no Blender working copy yet
- **Readiness:** PARTIAL — GTA format; the only missing component in ANY download is her head mesh
- **Game status:** NOT YET EXPORTED — no game .glb
- **Next step:** On the boss's PC: extract her head mesh from the boss's own GTA install (builds/rosa_ped/PC_STEPS.md step 4 in the repo), convert the ped with the Sollumz reader (Windows-only, in downloads/tools/), fit the Atlanta kit (navy/gold/white, wolf), export via the standard glTF exporter, verify in Godot, save the .glb here, push it to the repo. Her add-on ped pack is already assembled in the repo at builds/rosa_ped/ (ymt + steps only, no model file).
- **Notes:** Manifest: models_source_library/manifests/rosa.json (repo).
- **Kit:** Atlanta kit: navy / gold / white; wolf logo.
- **Save to:** `in-game-assets/atlanta-alphas/rosa-delgado/` — .glb + renders + README.md (README lives here already; the .glb lands when the export is done on the builder's disk)

### Summer Brooks — Atlanta Alphas

- **Positions:** Football WR / Basketball SG
- **Source:** GTA 5 stock Beach 01 + Nivinha
- **Original archive (builder's disk):** downloads/ Beach01-2026.7z; Beach-01-2026_Beach.7z (83,031,183 B each)
- **Working copy (builder's disk):** NONE — no Blender working copy yet
- **Readiness:** PARTIAL — GTA format; source complete on disk
- **Game status:** NOT YET EXPORTED — no game .glb
- **Next step:** On the boss's PC: convert the ped with the Sollumz reader (Windows-only, in downloads/tools/), fit the Atlanta kit, export via the standard glTF exporter, verify in Godot, save the .glb here, push it to the repo. FiveM-native use needs no conversion at all.
- **Notes:** Manifest: models_source_library/manifests/summer.json (repo).
- **Kit:** Atlanta kit: navy / gold / white; wolf logo.
- **Save to:** `in-game-assets/atlanta-alphas/summer-brooks/` — .glb + renders + README.md (README lives here already; the .glb lands when the export is done on the builder's disk)

### Coral Reyes — Atlanta Alphas

- **Positions:** Football RB / Basketball SF
- **Source:** GTA 5 stock Beach 02 (Cayo Perico ped) + Nivinha
- **Original archive (builder's disk):** downloads/ Beach-01-2026_Beach.7z (83,031,183 B); Cayo-Perico-Ped-Beach-02_PericoPedHeist_02.7z (71,779,662 B)
- **Working copy (builder's disk):** NONE — no Blender working copy yet
- **Readiness:** PARTIAL — GTA format; source complete on disk
- **Game status:** NOT YET EXPORTED — no game .glb
- **Next step:** On the boss's PC: convert the ped with the Sollumz reader (Windows-only, in downloads/tools/), fit the Atlanta kit, export via the standard glTF exporter, verify in Godot, save the .glb here, push it to the repo.
- **Notes:** Manifest: models_source_library/manifests/coral.json (repo).
- **Kit:** Atlanta kit: navy / gold / white; wolf logo.
- **Save to:** `in-game-assets/atlanta-alphas/coral-reyes/` — .glb + renders + README.md (README lives here already; the .glb lands when the export is done on the builder's disk)

### Ruby Hart — Atlanta Alphas

- **Positions:** Football TE / Basketball PF
- **Source:** GTA 5 stock Stripper 02 + Nivinha
- **Original archive (builder's disk):** downloads/ Strippers_01-02_2022.zip (183,869,408 B); New-Stripper-Mesh-Full-Nude_Strpper02.7z (39,677,904 B)
- **Working copy (builder's disk):** NONE — no Blender working copy yet
- **Readiness:** PARTIAL — GTA format; source complete on disk
- **Game status:** NOT YET EXPORTED — no game .glb
- **Next step:** On the boss's PC: convert the ped with the Sollumz reader (Windows-only, in downloads/tools/), fit the Atlanta kit, export via the standard glTF exporter, verify in Godot, save the .glb here, push it to the repo.
- **Notes:** Manifest: models_source_library/manifests/ruby.json (repo).
- **Kit:** Atlanta kit: navy / gold / white; wolf logo.
- **Save to:** `in-game-assets/atlanta-alphas/ruby-hart/` — .glb + renders + README.md (README lives here already; the .glb lands when the export is done on the builder's disk)

### Brenda "Brick" Mason — Atlanta Alphas

- **Positions:** Football Line / Basketball C
- **Source:** GTA 5 stock Bodybuilder — the boss's own GTA 5 game files (no download exists or is needed)
- **Original archive (builder's disk):** NO DOWNLOAD — source is the GTA install itself. Better Muscle file is REPLACE-type, held out of the install pack (recorded).
- **Working copy (builder's disk):** NONE — no Blender working copy yet
- **Readiness:** PARTIAL — GTA format; source is the game install
- **Game status:** NOT YET EXPORTED — no game .glb
- **Next step:** On the boss's PC: extract the Bodybuilder ped from the boss's own GTA install with CodeWalker/OpenIV, convert with the Sollumz reader, fit the Atlanta kit, export via the standard glTF exporter, verify in Godot, save the .glb here, push it to the repo.
- **Notes:** No manifest exists (no brenda.json). Noted in SOURCE_LIBRARY.md §8a.
- **Kit:** Atlanta kit: navy / gold / white; wolf logo.
- **Save to:** `in-game-assets/atlanta-alphas/brenda-mason/` — .glb + renders + README.md (README lives here already; the .glb lands when the export is done on the builder's disk)

### Lexi Lane — Atlanta Alphas

- **Positions:** Football WR / Basketball bench
- **Source:** GTA 5 stock StripperLite + Nivinha
- **Original archive (builder's disk):** downloads/ PersonalStripperLite.zip (79,804,532 B); StripperLite-Special-Physics_PersonalStrpper.zip (79,804,532 B)
- **Working copy (builder's disk):** NONE — no Blender working copy yet
- **Readiness:** PARTIAL — GTA format; source complete on disk
- **Game status:** NOT YET EXPORTED — no game .glb
- **Next step:** On the boss's PC: convert the ped with the Sollumz reader (Windows-only, in downloads/tools/), fit the Atlanta kit, export via the standard glTF exporter, verify in Godot, save the .glb here, push it to the repo.
- **Notes:** Manifest: models_source_library/manifests/lexi.json (repo).
- **Kit:** Atlanta kit: navy / gold / white; wolf logo.
- **Save to:** `in-game-assets/atlanta-alphas/lexi-lane/` — .glb + renders + README.md (README lives here already; the .glb lands when the export is done on the builder's disk)

### Diamond Cole — Atlanta Alphas

- **Positions:** Football Line / Basketball bench
- **Source:** GTA 5 stock Stripper 01 + Nivinha
- **Original archive (builder's disk):** downloads/ Strippers_01-02_2022.zip (183,869,408 B); New_Stripper.zip (26,369,483 B); New_Strippers_v2.rar
- **Working copy (builder's disk):** NONE — no Blender working copy yet
- **Readiness:** PARTIAL — GTA format; source complete on disk
- **Game status:** NOT YET EXPORTED — no game .glb
- **Next step:** On the boss's PC: convert the ped with the Sollumz reader (Windows-only, in downloads/tools/), fit the Atlanta kit, export via the standard glTF exporter, verify in Godot, save the .glb here, push it to the repo.
- **Notes:** Manifest: models_source_library/manifests/diamond.json (repo).
- **Kit:** Atlanta kit: navy / gold / white; wolf logo.
- **Save to:** `in-game-assets/atlanta-alphas/diamond-cole/` — .glb + renders + README.md (README lives here already; the .glb lands when the export is done on the builder's disk)

### Jinx — Atlanta Alphas

- **Positions:** Football WR/DB / Basketball bench
- **Source:** GTA5-Mods · NcNc — Arcane Jinx add-on ped
- **Original archive (builder's disk):** downloads/ Arcane-Jinx_addon.rar (20 entries; size unrecorded in the manifest)
- **Working copy (builder's disk):** NONE — no Blender working copy yet
- **Readiness:** PARTIAL — GTA format; source archive on disk
- **Game status:** NOT YET EXPORTED — no game .glb
- **Next step:** On the boss's PC: convert the ped with the Sollumz reader (Windows-only, in downloads/tools/), fit the Atlanta kit, export via the standard glTF exporter, verify in Godot, save the .glb here, push it to the repo.
- **Notes:** Manifest: models_source_library/manifests/jinx.json (repo).
- **Kit:** Atlanta kit: navy / gold / white; wolf logo.
- **Save to:** `in-game-assets/atlanta-alphas/jinx/` — .glb + renders + README.md (README lives here already; the .glb lands when the export is done on the builder's disk)

### Tifa Lockhart — Atlanta Alphas

- **Positions:** Football Line / Basketball bench
- **Source:** SmutBase · Mustard
- **Original archive (builder's disk):** downloads/ Tifa-FFVIIR-Mustard_tifa5_v1_11_0.blend, loose
- **Working copy (builder's disk):** renders/gallery_work/ (loose .blend on disk)
- **Readiness:** READY
- **Game status:** ALREADY EXPORTED IN-GAME — tifa.glb, 81.0 MB, 257 bones, on the builder's disk at builds/siren_league_game/models/tifa.glb; manifest + .import receipt in the repo. VERIFY ONLY — do not re-export.
- **Next step:** Verify only: confirm tifa.glb still imports in Godot on the builder's disk and the file is copied into the repo (it is not in the repo today — only the .import receipt and the manifest are). Note: ~5,300 shape keys (face/body morphs) were NOT exported — her file got too big for that machine to write; a bigger-memory export pass is still owed for the full version.
- **Notes:** Manifest: models_source_library/manifests/ (tifa entry); game manifest: builds/siren_league_game/models/manifests/tifa.json (repo).
- **Kit:** Atlanta kit: navy / gold / white; wolf logo.
- **Save to:** `in-game-assets/atlanta-alphas/tifa-lockhart/` — .glb + renders + README.md (README lives here already; the .glb lands when the export is done on the builder's disk)

### Bayonetta — Atlanta Alphas

- **Positions:** Football TE / Basketball bench
- **Source:** SmutBase · keyd10iori
- **Original archive (builder's disk):** downloads/ bayonetta 1.1 model.blend
- **Working copy (builder's disk):** renders/gallery_work/bayonetta/bayonetta 1.1 model.blend
- **Readiness:** READY
- **Game status:** ALREADY EXPORTED IN-GAME — bayonetta.glb, 264.8 MB, 203 bones, clean, 0 missing; on the builder's disk at builds/siren_league_game/models/bayonetta.glb; manifest + .import receipt in the repo. VERIFY ONLY — do not re-export.
- **Next step:** Verify only: confirm bayonetta.glb still imports in Godot on the builder's disk and the file is copied into the repo (it is not in the repo today — only the .import receipt and the manifest are).
- **Notes:** Game manifest: builds/siren_league_game/models/manifests/bayonetta.json (repo).
- **Kit:** Atlanta kit: navy / gold / white; wolf logo.
- **Save to:** `in-game-assets/atlanta-alphas/bayonetta/` — .glb + renders + README.md (README lives here already; the .glb lands when the export is done on the builder's disk)

## GAP starter slots — San Antonio Stars (6, no girl named)

Football Line brute ×2, Line tactical soldier ×2, WR speed ×1, all-rounder ×1. These are empty slots, not girls with missing models. Candidates already exist in the Dec 6 gallery's 37 new girls (17 free) plus owned fallbacks (Gemma — contested with Cairo; Lady Dimitrescu — transfer call). Marquis picks; the pick then starts a download/build/export job for that girl. Do not present any gallery girl for these slots as already owned.

## What was verified on this VM, Dec 6, 2026

- Godot 4.3 headless import of `in-game-assets/godot-test/` — exit 0. The import pipeline works.
- Vinish gymnast base body loads in Blender 4.0.2: 17-bone armature, 13,096-tri body, 4 materials (skin / black hair / face / purple leotard). The base-body + kit-fit + standard glTF export path is ready for the day a source .blend lands on a machine that can run it.
- Google Drive search: no .blend model files in Drive. Tailscale: this VM is not joined (needs Marquis's approval); no service on the builder's disk is reachable from here. SmutBase: bot wall on curl, needs an account. Open3DLab: index only, download links point back to SmutBase. Sketchfab: sign-in/token blocked (established). GTA5-Mods: login required.
- This register was pushed to mhvnsnt/XXXSL as `STARTERS_SOURCE_REGISTER_DEC2026.md` via the GitHub API (no clone). No .glb was pushed — none exists on this VM to push.
