# Shadowheart — REPLACEMENT PREP (not in game yet)

- **Swap record:** takes Day of the Dead Baker's HellHounds bench slot.
  Baker REMOVED-LOW-QUALITY by boss order 2026-12-14 12:26 CST (too low
  poly). Boss approved Shadowheart's look 2026-12-14 ("Looks good").
  She counts in-game ONLY after Khronos export + gate PASS + solo proof.
  Roster until then: 7/204 in game.
- **Source:** Shadowheart (Baldur's Gate 3) Model Alpha 5, Mustard,
  SmutBase project 93fd304a-56bb-486e-b050-8575bf7ce6bc.
- **Source file:** `Shadowheart_model.blend` 308,028,471 B
  SHA-256 `0e1a064559aee05d39fce89495363fb5fc62832db40f0c2bf7c3d937430fc2bc`
- **Textures:** `Shadowheart_textures.zip` 475,897,476 B
  SHA-256 `82b78c2541167a3148a2a30c2915ad1d1838722438994d2e3786e076fab90f9c`
  (Alpha 2/3 texture pack as published)
- **Local copies:** NONE (swept 2026-12-14, local deleted after verify;
  not in local git objects, not in ~/.girlwork, not in downloads/).
- **Retrieval (repo chunks, mhvnsnt/XXXSL):**
  - `source_chunks/downloads_backup/Shadowheart_model.blend.parts/`
    MANIFEST.json + part000–part015 (16 parts; 25 files verified
    2026-12-14 07:27 CST, reassembly SHA = above)
  - `source_chunks/downloads_backup/Shadowheart_textures.zip.parts/`
    MANIFEST.json + part000–part023 (24 parts; verified 2026-12-14
    03:08 CST)
  Download via signed-in browser lane (no taps), reassemble with fixed
  REASSEMBLE.py, hash-verify before use.
- **Source floor (key audit):** 516 bones, 754 unique shape keys /
  3,486 instances (FACS-dominant). Counts in == out required.
- **Export prep:** `builds/siren_league_game/league/tools/export_shadowheart_prep.py`
  (static, RAM-gated ≥3.4 GB sustained, one Blender at a time, Khronos
  locked preset). Then: gate_glb PASS, defect gate add "shadowheart",
  solo proof, character package + roster/stats/attire wiring, registry
  export proof. Nude route must be proven before she counts (league rule).

## Export proof — LANDED 2026-12-14 (run #17, gate PASS)
- GLB 884,935,224 B, SHA-256
  `5a19789b888e834e70bbd5d53983c14861a39ef4e121597f1801ae91bc82c7ff`
- 517 joints (516 source bones), 3,486 morph targets == source
  shape keys, 23 meshes, Khronos validator 0 errors.
- Solid-color materials named (no diffuse in source, none invented):
  bra-1, edge-3, lace-1, panties-1, stockings_garters-2,
  stockings_nylon-2, strap-1, tear-1.
- Chunks on main 9c3a69d:
  `source_chunks/builds/siren_league_game/models/shadowheart.glb.parts/`
  MANIFEST.json + part000–part044; manifests
  `builds/siren_league_game/models/manifests/shadowheart.{gate,source}.json`.
- STILL OWED before in-game count (8/242): solo proof + frame review,
  attire piece census, stats assignment. Baker BANNED all games
  2026-12-14 18:31 CST — never re-add.
