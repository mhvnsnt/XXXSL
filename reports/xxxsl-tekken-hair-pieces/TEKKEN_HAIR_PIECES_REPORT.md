# Tekken customization hair pieces — user correction 2026-12-11

User is right: shown hairs were base model hairstyles, not Tekken customization
hair parts/pieces you attach/move to build a custom hairstyle. Quality gate applies.

## What Tekken actually has (two different things)
1. **Hairstyle slot (HAIR, slotId 2)** — full base hairstyles per character.
   Held shelf (31) is THIS, not pieces. Tekken 7 slot table (TKDataPatcher docs,
   https://tekkenmods.com/documentation/Tekken_7/TKDataPatcher/):
   1 HEAD, 2 HAIR, 3 FULL_HEAD, **4 HAIR_ACC (Hair Accessory)**, 5 GLA, 6 FACE,
   7 FACE_HAIR, 8 MAKE_UP... Held shelf has HAIR/FACE_HAIR/FULL_HEAD only —
   **zero HAIR_ACC pieces held. That is the missing category.**
2. **Hair Accessory slot (HAIR_ACC, slotId 4)** — attachable pieces worn over
   any hairstyle. Universal items incl. Beastly Horn, Cherry Blossom, Cake,
   Bubble Blower, Rain Cloud, Police Siren, Headlight, Showerhead, Creepy Head,
   Daruma, Electric Fan, Incense Pig, Russian Doll Hat, Wooden Block Tower
   (https://tekken.fandom.com/wiki/Tekken_7/Item_Moves). Character-specific:
   Jin Lightning Rod, Josie Mini Monkey, Law Chinese Platter, Akuma Car Cap.
   Modding proof pieces live in this slot: Zafina earrings swap puts earrings
   under Hair Accessory (Carp Flag B/C)
   https://tekkenmods.com/mod/2191/zafina-earrings-for-all-female-characters
3. **Tekken 8 attachable hair pieces (the move/rotate/scale kind user means):**
   "3D Integrated Bang Extensions" / "Bio-Integrated Bang Extensions" /
   "Hair Integrated Bang Extensions" — accessory-slot bang pieces placed with
   Move Up/Down, Move Left/Right, Rotate, Size sliders + colour picker, layered
   (two pieces for asymmetrical fringe) over any base hairstyle to create a
   custom style. Tutorials: https://www.facebook.com/reel/2018603908831396/
   https://www.facebook.com/reel/3716489075193006/
   https://www.facebook.com/reel/2145197972771198/
   Also Jin's front hair piece reused rotated as a bang piece (community).
   T8 accessory system: 2 slots, attach areas, transform sliders
   (research/tekken/STRUCTURE.md).
4. **Customization hairstyle sets (not character defaults):** T7 Female
   Hairstyle Set (Wave Ponytail, Bob), Summer Lesson set, SP3 sets
   (glasses/accessories/hairstyles/facial hair), Rainbow/Metallic sets.
   TekkenMods free: Braided Bun all-female recolorable
   https://tekkenmods.com/mod/2636/braided-bun-hairstyle-for-all-female-characters-recolorable
   B. Jenet https://tekkenmods.com/mod/119/b-jenet-hairstyle , Lili #1/#2,
   Messy Bun, Alt hairs (prior lane). UE pak containers, decode before fitting.

## Quality gate — held hair checked by eye (contact sheet + renders)
Floor: Street League level, near DAZ/Genesis quality, detailed strands/cards.
- **STRUCK below floor:** MakeHuman 35 (low-poly stylized shells, own report
  admits below DAZ-level), cartoon-hair 50+ catalogue (stylized, unsplit),
  fighter3d stubs (no files). Not hero hair, not presented again as quality.
- **HELD, borderline:** Tekken 7 base hairs (31) — real game hair cards but
  pink tint slot, renders read flat/low-detail alone; keep as style reference
  + recolor/fit stock only until fitted on a girl with proper material proves
  quality in game. AshLane 4 — check on body before any presentation.
- **KEEP route:** DAZ/G8/G9 hair (Toulouse etc.), RenderHub PBR hair
  (khaloui pair queued), Tekken 8 bang-extension style pieces recreated as
  attachable bang/fringe/tail/bun pieces with transform sliders in creator.

## Build spec for XXXSL (Tekken piece system)
- Slots: full hairstyle (WWE-style swap) + 2 attachable hair-piece slots
  (Tekken-style): bangs/fringe, side locks, ponytail, bun, braid, horns,
  ribbons/bows, ornaments — each Move/Rotate/Scale + HSV recolor, two-tone.
- Pull list (browser, saved logins, free): TekkenMods hair sets above,
  HAIR_ACC item pictures catalogue, T8 bang extension reference pictures.
  Commercial game files themselves: structure/reference; pieces recreated or
  pulled from free modding/community sources per collection standard.

Pictures: pictures/tekken7-*-har-1p.png (base styles, labelled as such),
HAIR_CONTACT_SHEET.jpg (struck stock visible).
