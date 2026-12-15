# Physics playground cast renders, 2026-12-15

Owner asked who else is in the physics playground repo, show all rendered.
Full-body Godot in-engine captures (720x1080), labelled contact sheets
sheet-1.jpg .. sheet-7.jpg, individuals/ per model. Own outfits/textures
first, no hand-tooled clothes. Capture builds: meshopt decode + dequantize,
WebP->PNG (max 1024), morph targets stripped in capture build only,
explicit-named meshes hidden, oversized prop meshes hidden, bone-based
framing/grounding, scale normalised where bind height outside 1.2-2.4 m.
Nude/no-outfit models censored with black bars for presentation; outfit
fit (own pack or actual 2K parts per body) still owed for those.

## Count
- physics-playground-pwa Tier 4 list: 48 entries rendered as captures,
  45 readable full-body, 3 failed/defective (Kasumi, Spooki, Poppy).
- western-heart: Pantera + Mariposa rendered. Silvertongue: only parts
  GLB found (drill-hair-tiara-corsage), no body model in hand, not rendered.
- blend-physics-playground Quaternius six rendered (Warrior/Ranger/Rogue/
  Wizard/Cleric/Monk, FBX->GLB via Blender, untextured silver: FBX textures
  external/not packed).
- Total captures: 56. Readable: 53. Failed: 3.

## Identity
Source SHA-256 recorded per model in shoot-manifest.json. Only duplicate:
Kiriko and Kiriko full are byte-identical files in the repo (same hash),
shown under both labels with that stated. No other copies under wrong labels.

## Defects by eye (not clean)
- Kasumi: blank grey frame; all wardrobe layers visible at once in source,
  dequantized mesh bounds normalised, camera inside geometry. Failed.
- Spooki: fragments only (hair/panties), body scale ~10x, bind/idle pose
  collapsed. Failed.
- Poppy: hair huge, body tiny/fragments, duplicate Tristana bodies in source. Failed.
- Scarlett: near-black materials/face. Madelyn: dark suit, face shadowed.
- Ryusan: pale/white body, back-ish presentation, explicit mesh censored.
- Tobi: own suit top, pelvis censored. Menajerii/Astra: white untextured.
- Megami: grey/white outfit textures in this served build (fixed textured
  version already shown from master source, commit f76f5e87).
- Chatur/Rahkasa: grey multi-arm bodies, white hair/arms.
- Lae'zel/Studio Female/Build-A-Bod/Reptilian: nude untextured, censored, outfit owed.
- Jessy: own outfit, eyes dark. Yeah-Chan/Yeah boy: bright green, grey patches, censored.
- Essi: jester outfit, face black. Qhala/Qhala complete: back view, purple suit.
- O'rn: dark body, white cape. MrSmith: suit, explicit mesh censored.
- KirillVolkov: back view, pale, one shoe. Baigo: white suit, censored.
- Lestya: own outfit, one pink shoe, feet float slightly.
- BioFemale: nude gore texture, censored, outfit owed.
- Succubus: own bikini/wings, readable. Wolf womens/werewolf: own outfits, censored pelvis.
- Adri/Kiriko/Kiriko full: nude, censored, outfit owed (Kimiko 2K fit already shown).
- Daldri: own outfit, face black/white hair. Conduit: own armour, readable.
- Melanie: own outfit, white rectangle behind legs, bald/pink hair sides.
- Chun-li Summer/Vielra/Mae Okyra: own outfits readable, Vielra/Mae censored chest.
- Da'ree: own outfit on display plinth. Grussy: nude, sphere head/hair, censored.
- Desert Gobbo/Lizzy: own outfits readable, stray prop beside Gobbo.
- Hara: purple backdrop in model, explicit censored. Matara Kan: own outfit on plinth.
- Juniper Actias: own outfit, explicit censored, plinth.
- Pantera/Mariposa: own outfits readable, Mariposa wings large.
- Quaternius six: untextured silver, toy proportions, practice models only.

Board unchanged: XXXSL overall ~45%, models in game ~4%.
