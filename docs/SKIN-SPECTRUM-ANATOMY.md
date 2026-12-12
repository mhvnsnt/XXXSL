# Eirie skin tone spectrum + anatomy textures — Jay Dec 11 17:57 CST

Rule recorded: STOP showing Eirie's old/original face. Every picture =
new approved Nanami face + red Toulouse hair + blue iris + dramatic
lashes (commit d1b2b34). Old face = named template option only, never
default, never in proof pictures.

## Skin tone spectrum — 16 named templates, same texture

Same authored Eirie skin texture in every tone; tone = tint multiplier
over the authored maps (texture detail, areola/vagina painting kept).
Saved in creator data (`swaps.skin_tone` + `testing_grounds.skin_tones`)
and template library skin category (`skin_tone_*`, in game). Default
skin stays 04 Fair authored; default face/hair unchanged.

01 Porcelain · 02 Ivory · 03 Fair cool · 04 Fair authored (default) ·
05 Light beige · 06 Sand · 07 Honey · 08 Golden tan · 09 Amber ·
10 Warm brown · 11 Chestnut · 12 Mahogany · 13 Deep warm ·
14 Deep cool · 15 Espresso · 16 Rich deep

Proof: `skin-spectrum/proof/<tone>.png` individual bright full-body
creator captures (Nanami face, red hair, tone name in picker) +
`spectrum-sheet.png`. Capture driver asserts Nanami default + pilot
dial + 16 tones + 12 anatomy options: SKIN_SPECTRUM_CAPTURE PASS.

Texture vs tint, plain: these 16 are TINTS over one authored texture,
not 16 painted skins. Real painted skin sets in hand/recorded: Eirie
authored (in game), Genesis 8 base maps (core subset on disc), Arzu /
Nanami / Anemi / Meena / Mukta zone maps recorded (map swap wiring
owed), MPFB MakeSkin/Enhanced Skin node trees pulled.

Flaws named: authored texture has freckle/noise speckle visible at
every tone; mid tones read warm/orange if tint saturation is high
(desaturated pass applied); deepest tones lose facial detail under
creator lighting; areola tint follows skin tint (no separate areola
colour control yet); porcelain tint >1 can clip highlights.

## Anatomy texture options — 12 named, swap picker in creator

Creator Hair & Eyes → Skin submenu now has ANATOMY TEXTURE picker;
options saved as template library skin entries (`anatomy_*`) with
status each. Authored Eirie anatomy is in game now and tints with
skin tone. Others are named options, nothing faked as fitted:

- In game: Eirie authored anatomy texture (areola + vagina in torso map)
- In hand: Genesis 8 base skin/anatomy maps; MPFB MakeSkin node trees
- Recorded, map swap owed: Nanami / Arzu / Anemi / Meena / Mukta skin sets
- Owed free: ITF Dev Kit G8F ($0, queued browser), MA G8F Torso
  Morphs 02 (freebie, queued browser), GD skin patches (catalogued)
- Owed paid, Jay call: DAZ Genesis anatomical elements (not bought)

Next wiring: skin-set zone map swap in creator (load torso/face/arms/
legs maps per set), separate areola colour control, ITF/MA pulls via
browser lane, then anatomy options show on model per selection.

## Files

- `league/data/player_creator.json` — 16 tones + 12 anatomy options
- `league/data/template_library.json` — regenerated (108 entries,
  skin 34: 16 tones + 12 anatomy + 6 skin sets)
- `league/creation/player_creator.gd` — anatomy texture picker
- `tests/skin_spectrum_capture.gd/.tscn` — proof driver
- Proof pictures in `xxxsl-work/skin-spectrum/proof/`
