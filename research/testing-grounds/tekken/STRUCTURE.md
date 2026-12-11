# Tekken 8 customization structure (reference only — no game assets pulled)

Sources: official Tekken 8 mode page https://tk8.tekken-official.jp/en/mode/customize.php ;
Tekken Wiki Customize https://tekken.fandom.com/wiki/Customize ;
esports.gg customization walkthrough https://esports.gg/news/tekken-8/tekken-8-main-menu-character-customization/

## Menu flow
Customization (top menu) -> Character Customization / Avatar Customization / Player Customization.
Character: pick fighter (base body is fixed per fighter — no body/face morph sliders) -> pick/create save slot
(10 slots per character + 20 shared slots reported) -> dress the fighter -> select that slot at character select.

## Slots / categories
- Hair, Head (on-head item), Full head, Face / glasses, Upper body, Lower body, Shoes (separate slot added in T8),
  Full body (set outfit, colour-customizable only), Accessory x2.
- Accessory slots: item can attach to face, head, left/right shoulder, arms, legs, back, or hover;
  no two accessories in the same area; size/angle/depth/position adjustable (hovering items excepted).
  Item Moves are back accessories, so only one at a time.
- Colour: per-part colour editing (HSV-style, more precise than T7), per material/detail region.
- Unequipped default: plain white shirt, blue jeans + belt, black/white sneakers (neutral base outfit).
- Default/preset outfits appear as a set (colour-editable), not mixable piece by piece.
- Avatar (Arcade Quest / Fight Lounge) is a separate chibi avatar creator: cosmetic details, clothing, accessories.
- Player customization: titles, gauges/health-bar skins, player cards, panel/title-plate colours, jukebox music.

## What transfers to XXXSL (structure only)
1. Two free accessory slots with attach-area exclusivity + transform sliders (pos/angle/scale) — good model for
   XXXSL accessory slots on top of the fixed parts taxonomy.
2. Per-part colour editing by material region (detail-map IDs), not just whole-item tint.
3. Neutral unequipped base outfit + preset sets as colour-only sets, separate from mixable pieces.
4. Save slots per character + shared slots, chosen at character select.
5. NO body/face morphing in Tekken — morph depth must come from 2K/MakeHuman/GNM side, not Tekken.
