# WARDROBE PROGRAM — status and batch queue (2026-12-04)

Boss's order: every girl's full wardrobe recorded inside her character package,
nothing lost — then picture sheets for ALL 202 girls, each sheet showing every
attire she has, labeled with the maker's own name + type.

## Delivered

- **Catalog (Phase 1):** `wardrobe/wardrobe_catalog.json` + `WARDROBE_CATALOG.md`
  — **202 girls, 446 attires**, every attire with the maker's own name and a
  type tag (nude/bikini/swimsuit/uniform/casual/dress/lingerie/sport/costume/
  other), built from `OUTFIT_AUDIT.md` cross-checked against the 197 source
  manifests. Accessories named in packages are registered as separate entries.
  Girls whose package holds zero clothing (16 DAZ base figures) carry their
  nude body as the sheet — recorded as such, never dressed up as an outfit.
- **Records inside the game (Phase 2 data):** all **16 character packages** in
  `builds/siren_league_game/league/data/character_packages.json` now carry a
  `wardrobe` section (her full catalog record) plus a `produced` section:
  team-colorway bikini + football/basketball uniforms wired to the real kit
  system (`builds/kits/<team>_home/`, colorways home/away/alt-retro per
  `UNIFORM_WARDROBE.md`). Alphas + HellHounds basketball home kits and bikini
  bases are produced (kit batch 1); the rest are spec-ready in the same system.
  Per-girl completion status (nude/bikini/uniforms/accessories + the route for
  each) lives in every catalog record's `completion` block — a girl missing a
  piece names the route (own package / kit system / MP-Female component build),
  never a silent hole. One named data gap: Fernanda Alves has no mesh at all
  (textures only) — she needs a body source before any attire can exist.
- **Picture sheets:** `wardrobe/sheets/<slug>_sheet.png` for all **202 girls**.
  - Full per-attire render sheets (every attire rendered from her own source
    blend, labeled): Batch 1 — see below.
  - All other girls: a labeled sheet from images already on file (gallery
    render / in-game portrait / maker's own preview or DAZ thumbnail pulled
    from her download), header listing her full catalogued wardrobe.
  - **111 girls have no image anywhere on disk yet** (mostly the GTA
    ped-collection girls — their packs are GTA-format files with no extracted
    preview, plus big-blend girls awaiting a render window). Their sheets say
    PICTURE GAP in plain words and list their attires. No fake pictures, ever.

## Sheet batches (roster order, per-attire renders)

Pipeline: `wardrobe/render_attires.py` (opens her blend copy, toggles outfit
piece groups by the makers' own object naming, renders each attire + a nude
pass on Cycles CPU) → `wardrobe/make_sheet.py` (labeled sheet).

- **Batch 1:** Widowmaker ✓ (default shot — her variants live in one mesh
  set), Master Raven ✓ (Bikini / Futuristic / Main / Suit + nude), then
  Reina, Frieren, Midna, Nina Williams, Jill Valentine, Menat, Laura Matsuda,
  Julie — running serialized under the RAM guard.
- **Batch 1 named failure:** Sojourn — her blend OOM-kills this box even
  serialized (heavy texture set). Route: texture-downscaled working copy,
  then re-render. Her gallery-render sheet stands meanwhile.
- **Batch 1 corrections (same evening):** the first Master Raven sheet
  exposed two maker-structure traps — her body mesh lives inside the Main
  Outfit group, and her textures ship unlinked. The pipeline now detects
  base-body pieces, relinks textures by filename across the package tree,
  unhides outfit collections (Mustard/Mokujinh ports toggle at collection
  level — Reina's first sheet rendered every outfit as the bare body until
  this was fixed), and only renders a nude pass where a nude body is
  verified (Master Raven: not evidenced → no nude cell, ever). Reina and
  Master Raven were re-rendered under the fixed pipeline.
- **Zstd blends (named blocker, route proven):** some makers ship
  zstd-compressed .blend files (Nina Williams, Midna's imp form) that this
  Blender build refuses to open. A streaming decompressor built on the
  system libzstd works — it produced valid blend data before running out
  of scratch space (the 512 MB /tmp is shared with other jobs and the home
  quota keeps refilling). Route when space frees: decompress to a working
  copy → render as normal. Nina's gallery-render sheet stands meanwhile,
  and Midna's sheet was completed from her Twili-form blend instead
  (outfit + nude, 2 cells).
- **Batch 1 final sheets:** Frieren ✓ (outfit + nude), Menat ✓ (outfit +
  nude), Midna ✓ (Twili form: outfit + nude), Julie ✓ (default), plus
  Widowmaker, Master Raven and Reina as above. Still open in this batch:
  Jill Valentine (her blend's video output format — the pipeline now
  forces PNG stills; her re-render is queued), Laura Matsuda (210 MB blend
  OOM'd this box; her render-based sheet stands), Sojourn (texture
  downscale route).
- **Batch 2 queue:** the remaining multi-attire girls with blends on disk
  (Tifa — morph-heavy blend, Kasumi, Claire, Tina, Mila, Momiji, Honoka,
  Christie, Rachel, Nyotengu, Phase 4, Leifang, Kokoro, Hitomi, Helena,
  Marie Rose, Lisa, Ayane, Android 18, Mythra, Huntress, FemHawke, Aloy,
  Juri, Ingrid, Mercy, Pharah, Symmetra, Ada, Mai, Scarlet, Cindy, 2B,
  Mileena and the rest of the 54 multi-attire girls), biggest blends last.
- **Batch 3 queue:** single-attire blend girls (default + nude pass sheets).
- **Batch 4 queue:** the 111 picture-gap girls — sheets upgrade as their
  models are converted/rendered by the model pipeline (GTA girls ride the
  CodeWalker route; DAZ girls ride the base-figure route).

## Phase 2 production status (honest)

- Uniforms + bikinis as *wearable in-game variants*: the data wiring is done
  (packages + kit system); texture production beyond kit batch 1 (Alphas /
  HellHounds home) and the per-attire in-game fitting ride the same gated
  model pipeline as everything else — they are queued productions with the
  routes recorded per girl, not finished renders. Nothing here claims a
  produced variant that doesn't exist as a file.
- Flag: Selene's character package still lists her team as The HellHounds;
  the boss's ruling moved her to the Cutters (registry already updated). The
  package team field is the creation suite's data — flagged here, not
  silently rewritten by the wardrobe job.
