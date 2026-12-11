# Hair Physics + Tekken Separate Hair Pieces — 2026-12-11

## Verdict: Tekken hair HAS real physics bones, not stiff
Sampled 9 hair GLBs from repo tekken7-teardown shelf, parsed joints:
- Lili: 76 hair joints, named `SWG_Hair_OPT###__swing` chains with `__null` tips — swing physics chains
- Xiaoyu: 41 (twin-tail L/R/F chains), Asuka 28, Julia 23, Steve 18, Eddy 16, Marduk 6
- Nina (nsa): 0 hair joints in sampled file — short hair rigid to head, honest exception
Chains hang from head, segmented root→tip, built to swing/flow. In Tekken they run
Unreal physics; in XXXSL they wire to Godot SpringBoneSimulator3D (same system
natural_motion.gd already uses for sway bones). `hair_spring.gd` staged: finds
hair chain roots, stiffness 1.2 / drag 0.35 / gravity 0.6, tips flow freest.

Motion proof: captures/lili-hair-swing-{0,1,2}.png — 60 hair bones posed
through swing arc, hair mass moves as chains, not a stiff shell.

## Tekken separate customization hair pieces (user is right)
Tekken customization slots (TekkenMods TKDataPatcher slot table):
HEAD, HAIR (hairstyle), FULL_HEAD, HAIR_ACC (hair accessory — separate pieces
put ON a model), GLASSES, FACE, FACE_HAIR, MAKE_UP (face paint), UPPER,
FULL_BODY, LOWER, UPPER_ACC, LOWER_ACC, EXTRA, EFFECTS, AURA.
Separate hair pieces beyond character hairstyles:
- Rainbow Hairstyle, Metallic Hairstyle (SP), SUMMER LESSON hairstyles,
  SP3 customization sets (hairstyles + glasses + accessories + facial hair)
- Hair accessories: Beastly Horns, Cake, Cherry Blossom, Bubble Blower,
  Electric Fan, Police Siren, Rain Cloud, Headlight, Creepy Head, Daruma,
  Incense Pig, Russian Doll Hat, Showerhead, Wooden Block Tower,
  character items (Jin Lightning Rod, Josie Mini Monkey, Law Chinese Platter)
- Tekken 8: two accessory slots, size/angle/depth/position editable
Catalogued for recreation/pull; files via TekkenMods browser lane (parent).

## WWE 2K hair
Held: 10 women default-attire GLBs, CAS part tables incl. hair slots.
2K hair is bone-chained similarly; same SpringBone wiring applies.
CAS hairstyle grid catalogue = browser job for parent.

## Next
1. Fit Lili/Xiaoyu hair onto Eirie pilot, SpringBone live in game, motion capture in-engine.
2. TekkenMods hair accessory downloads (browser, saved logins).
3. Per-hair stiffness tuning by length (long = softer tips).
