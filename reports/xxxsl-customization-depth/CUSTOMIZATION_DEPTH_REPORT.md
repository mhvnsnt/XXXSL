# XXXSL Customization Depth — Top 10 Research + Piece System (2026-12-11)

User order: every gear piece a separate swappable piece — styles, helmets, colours
recolorable in game, decals and logos added in game; generic source base kept,
reskinned versions, and no-colour bases to add colours to, WWE 2K style and
deeper. Research the top 10 deepest-customization games/franchises and build past
them. CGTrader free sports shelf is the gear source that looks high quality.

## Top 10 deepest customization, ranked for XXXSL

1. **WWE 2K (2K25/2K26)** — the base standard. Creation Suite: custom superstar
   down to last detail, appearance + physical attributes, entrance attire separate
   from in-ring attire, 300+ attire pieces, layering system stacking logos, fabrics
   and colour gradients, custom image upload for logos/tattoos, face morphing +
   face texture upload, custom championship (strap, front/side plates, logos,
   decals, reliefs), arena, entrance, moveset, signs, community creations sharing.
   Sources: 2K manual https://cdn.2k.com/wwe/wwe-2k25/manuals/ps5/2KSWIN_WWE2K25_PS5_Online_Manual_ENG.pdf
2. **Soulcalibur VI (Create-a-Soul)** — deepest fighting-game creator: 16 races,
   any fighting style, body sliders, equipment by slot (inner/outer torso, lower,
   neck/back, arms, legwear), recolor everything down to buttons and weapon
   trails, patterns + stickers/tattoos on almost anything, 3 free-placed
   accessories positioned almost anywhere, face paint, eye colours per eye.
   Sources: https://www.siliconera.com/soulcalibur-vi-creation-suite-works-best-when-you-try-to-stick-to-the-spirit-of-a-character/ , https://www.watchmojo.com/articles/games-with-the-deepest-character-creation
3. **Phantasy Star Online 2: New Genesis** — granular body morphing (height, limb
   length, torso width, muscle, posture, face), layered fashion, accessories,
   expressions, voices, robotic parts. Widely called the depth standard.
   Source: https://www.g2a.com/news/features/best-character-creation-games/
4. **Black Desert Online** — near-limitless face sculpting (drag facial muscles),
   body proportions, hair length/highlights/flow sculpting, eye/nose micro-detail.
   Source: https://www.gamingscan.com/best-character-creation-games/
5. **Street Fighter 6 (World Tour avatar)** — height/proportions, upper/lower body,
   per-muscle-group definition sliders, 100+ skin tones, hair length + blended
   multi-colour/ombre, face sliders (forehead, cheek, jaw), gear slots, shareable
   recipes, body proportions affect gameplay.
   Source: https://www.pcgamer.com/street-fighter-6-has-a-character-creator-and-of-course-it-has-muscle-sliders/
6. **Tekken 8** — per-character customization head to shoes, HSV colour per part,
   texture/pattern options, accessory size + XYZ position (2 accessory slots),
   multiple saved slots per character, avatar + player customization.
   Source: https://tk8.tekken-official.jp/en/mode/customize.php
7. **Forza Horizon (livery editor)** — the decal/logo gold standard: 3,000 layers
   per side, vinyl shapes with position/size/rotation/skew/transparency, saved
   vinyl groups reused anywhere, manufacturer decals, paint finishes
   (gloss/matte/metallic/pearlescent/two-tone), hex colour, mirroring.
   Source: https://support.forza.net/hc/en-us/articles/360005306774-FH3-Painting-Designs-and-Vinyls
8. **Code Vein** — anime creator: build custom hairstyles from strands/ponytails,
   eye texture fine-tuning, accessories (ears, horns, wings), makeup, scars, mask.
   Source: https://www.gamingscan.com/best-character-creation-games/
9. **NBA 2K (MyPLAYER)** — sports standard: face scan, sculpting, tattoos placed
   by body zone, hair, accessories, shoes, on-court vs street gear separate,
   jersey number/name, uniform.
   Source: https://realsport101.com/article/can-you-change-your-build-in-nba-2k24
10. **The Sims 4 / Saints Row** — push/pull body sculpting, layered clothing,
    tattoos, makeup; Saints Row extreme slider range. (Honourable: Dragon's
    Dogma 2 realistic creator, Baldur's Gate 3, Fire Pro Wrestling World
    1,000+ moves + CPU logic + parts craft.)

## What XXXSL takes from each, deeper than WWE 2K

- WWE 2K: nine-phase creator rail, attire/entrance separation, logo/image layers,
  championship/arena/sign creation later.
- Soulcalibur: patterns + stickers on any piece, free-placed accessories,
  per-eye colour, face paint layers.
- PSO2/BDO/SF6: granular morph dials (already 167 live on Eirie), muscle groups,
  hair multi-colour, recipes = shareable character codes.
- Tekken: HSV per part, accessory position/size, saved slots per girl.
- Forza: decal editor — layers, vinyl groups (saved logo groups), skew, mirror,
  finishes. This is the helmet/kit logo system.
- NBA 2K: per-sport gear separation, tattoo zones, number/name on kit.

## Piece system registered

`pieces_registry.json` — 8 held pieces, each separate swappable with:
source base (exact, never overwritten), reskinned colourways defined,
no-colour base defined (neutral albedo + zone mask R primary / G secondary /
B accent / A decal, AO/normal/roughness/metallic kept), 4 colourway slots
(primary/secondary/accent/trim), decal/logo zones per piece, material controls
(HSV/hex, finish, pattern, sticker layers, mirror toggle).

Pieces: Football Helmet (CGTrader FREE, PBR 1K/2K/4K verified),
American Football Helmet (FREE, retexture first), Deluxe Swimming Goggles
(FREE), Swim goggles FBX (FREE), Nanami Makeup 0–4 (FREE), Anemi set (FREE),
CC0 helmet + elbow pad placeholders (below quality floor, marked).

Pictures in `pictures/`. No repo push (parent lands), nothing bought.
Next build steps: bake no-colour bases + masks for the two helmets, wire decal
zones into creator, fit per body, then CGTrader visual browse for every sport.
