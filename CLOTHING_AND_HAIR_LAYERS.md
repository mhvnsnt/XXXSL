# Clothing and Hair Layers — The Other 10
Plain words. Checked 2026-12-02 from public GTA clothing/ped references.
Exact drawable counts for each girl live in her own .ymt file in a legal GTA 5 PC install — read with CodeWalker / OpenIV / Meta Toolkit. Public lists do not publish those counts cleanly, so counts are NOT guessed here.

## Their source binaries — 4 files per ped
For a normal ambient ped like a_f_y_fitness_01:
- <name>.ydd — Drawable dictionary: ALL the 3D pieces packed in one file (head, hair, torso/arms, legs, feet, top)
- <name>.ytd — Texture dictionary: colours / pictures for those pieces (diffuse, normal, specular)
- <name>.yft — Fragment: skeleton/bones + physics links, so GTA physics moves her
- <name>.ymt — Ped variation list: which slots exist, how many drawables per slot, how many textures per drawable. Slots that do not exist are marked 255 / FF.
- Some also have <name>_p.ydd / _p.ytd — Props: hat (p_head), glasses (p_eyes), earrings, watch

Where they live in the game files (from public mod install notes):
- a_f_y_* : x64v.rpf / models / cdimages / componentpeds_a_f_y.rpf
- a_f_m_* (Bodybuild): x64e.rpf / models / cdimages / componentpeds_a_f_m.rpf
Patches can also move a ped to mppatchesng / patchday packs.

Tools modders use to read the .ymt binary: CodeWalker RPF Explorer, Meta Toolkit, OpenIV (view .ydd).
The .ymt must be exported to .xml (text) before a human can read/edit it.

## The 12 component slots (same for every GTA ped)
0 head — face/head. Texture changes = different faces
1 berd — mask / beard
2 hair — hairstyle
3 uppr — arms + torso skin (muscle, tattoos, skin show here)
4 lowr — legs / pants / shorts / skirt
5 hand — bags / gloves / parachute
6 feet — shoes / flip-flops
7 teef — necklace / scarf / chain
8 accs — undershirt / under-layer
9 task — armour / vest / pads-type gear
10 decl — decals / badges
11 jbib — top / jacket (the shirt layer, separate from arms in 3)
Props (separate, can come off alone): p_head = hat/helmet, p_eyes = glasses, p_ears = earrings, p_lwrist/p_rwrist = watch/bracelet

A clothing item in GTA = ped + slot + drawable number + texture number.
Drawable = the shape. Texture = the colour of that shape.

## What this means for the other 10
- Most slots are EMPTY (255) for them. Typical used slots: 0, 2, 3, 4, 6, and sometimes 7 and 11.
- Hair (slot 2): usually only 1 drawable — her fixed hairstyle. Changing it in Menyoo usually only changes hair colour (texture), not style.
  Fitness girls: tied-up / ponytail sport hair. Beach girls: loose hair. Bodybuild: short hair. GenHot: long loose hair. SouCent/EastSA: short to medium, tied or loose by model.
- Top: on some, the shirt is slot 11 (jbib) separate from arms. On others, top + arms are together in slot 3 (uppr). If it is together, you cannot remove just the shirt — removing it removes that whole upper piece.
- Bottom (slot 4 lowr): Fitness = gym shorts/leggings, Beach = shorts, Bodybuild = shorts, GenHot/EastSA/SouCent = jeans/shorts/skirt by model. Usually 1 shape, a few colour textures.
- Feet (slot 6): Fitness = trainers, Beach = flip-flops/sandals, others = heels/shoes by model.
- No bikini / no nude layer is listed in their stock .ymt — their base is not built like MP Female. That is why swapping is only SOME.
- Texture swaps are why you see the same girl on the street in different colours: same .ydd shape, different .ytd texture letter (a, b, c...).

## Why MP Female is different (for comparison)
MP Female has a full .ymt with many drawables in almost every slot, plus DLC clothing packs adding more. That is the full-layer system. The other 10 have a small, fixed .ymt list made for walking around as background people, not for dressing up.

## For our league
- Use the other 10 as-is for teams (their gym/beach/street look already fits), change textures for team colours where the .ytd allows it.
- For removable bikini / helmet / pads layers, a modder would have to ADD new drawables to their .ydd and ADD lines to their .ymt — or use MP Female, who already has those slots.
