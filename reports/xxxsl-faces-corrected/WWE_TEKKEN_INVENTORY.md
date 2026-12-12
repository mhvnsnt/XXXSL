# WWE 2K + Tekken hair/attire inventory — held vs missing (2026-12-11)

Answer to user: no, not all of it. What is held, measured on repo origin/main:

## Tekken 7 — held
- Hair shelf `in-game-assets/sources/tekken7/`: 99 files, 63 GLBs.
  31 full HAIR hairstyles (arb, asa, ask, bob, bry, bs7, dnc, dra, dvj, edd,
  elz, fen, frv, hei, hwo, jac, jin, kzm, lar, law, lee, leo, lil, ltn, mig,
  mrx, mut, nin, pau, ste, xia), 2 FACE_HAIR, 1 FULL_HEAD skull mask,
  textures. Hair has real swing physics bones (Lili 76, Xiaoyu 41 joints).
- Teardown `in-game-assets/sources/tekken7-teardown/`: 77 files, 72 GLBs,
  9 characters (Asuka, Eddy, Josie, Julia, King, Lili, Xiaoyu, Negan, Steve):
  hair 29, face 12, head 2, upper attire 12, lower attire 13, extra 2.
- Tekken 8 Scarlet Set outfit pulled free earlier.

## Tekken — missing
- HAIR_ACC attachable hair pieces: ZERO held. This is the category user
  means (attach/move pieces, Tekken 8 bang extensions with move/rotate/size).
- Customization hairstyle sets (Female Hairstyle Set, Summer Lesson, SP3,
  Rainbow/Metallic): not held.
- Most characters' attires: only 9 teardown characters, partial slots.
- Tekken 8 hair/attires generally: not held beyond Scarlet Set.
- Pull routes: TekkenMods free sets (Braided Bun, B. Jenet, Lili, Messy Bun),
  browser lane, saved logins.

## WWE 2K — held
- 10 women default-attire GLBs `in-game-assets/sources/wwe2k/`:
  Alexa Bliss 2019, Bianca Belair 2019 x2, Chyna, Kelly Kelly x2, Lita,
  Stephanie McMahon x2, Torrie Wilson. Attire+hair pieces (Bianca no body),
  registered as swappable pieces only per base-default law.
- CAK catalogue structure: bakedfile02 197 entries, 50 CAS part tables
  (hair/face paint/elbow pads/wrist etc. named), payloads NOT decoded.

## WWE 2K — missing
- CAS customization hair pieces: none decoded/held as pieces. The 50 CAS
  tables are names/structure only.
- All other wrestlers, attires, hairstyles: not held.
- Pull routes: CakeTools/CakeView (PWMods) on Oracle extraction,
  Smacktalks/2kmodz browser pulls.

## Faces correction
Template faces sheet reused one Mandy crop for 11 morph profiles — user
right, they looked the same because they WERE the same picture. Corrected:
each girl rendered individually from her own source GLB head-on
(captures/), name+label sheet faces_corrected.jpg. Morph profiles are
per-girl key maps, not transferable face templates for the pilot; the
picture now shows each girl's own face. Cammy source GLB has broken
texture wiring (scar mask wired as face base) — clay render, noted.
