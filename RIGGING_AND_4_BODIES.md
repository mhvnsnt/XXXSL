# Rigging — The GTA Way + Sports-Game Way — And The 4-Body Set
User decision 2026-12-02: use a way to rig that GTA uses, and that sports games use.

## Plain version of how we rig (agreed method)
We copy the METHOD, using public modding tools on the user's own legal GTA 5 PC install:
- GTA way: import the skeleton from your own mp_f_freemode_01 .yft in Blender with Sollumz. Bone names are the GTA ones: SKEL_ROOT, SKEL_Pelvis, SKEL_Spine_01/02/03, SKEL_Neck_1, SKEL_Head, SKEL_L/R Clavicle, UpperArm, Forearm, Hand, Thigh, Calf, Foot, plus face bones.
- Weight-paint the new body to those bones (skin follows bone, same as every GTA ped). Max influences and layout = what Sollumz/CodeWalker show from your own files.
- Build her as GTA parts, not one lump: .ydd per component slot (2 hair, 8 accs bikini/under, 11 jbib top/jersey, 4 lowr bottom, 6 feet, 9 task pads), .ytd textures, .ymt variation list, .yft skeleton. Props (helmet) separate.
- That is why she then gets GTA physics for free: run, tackle, fight, ragdoll, fall — the game animates the skeleton, the skin follows.
- Sports-game way (NBA/Madden/WWE games use the same basic system): 1) one skeleton for everybody, 2) body types as morphs/shapes over that skeleton, 3) jersey/kit as a separate skinned mesh over the body (not painted on), 4) hair as its own piece, 5) pads/helmet as attached gear. We use that same structure inside GTA slots: body = accs/uppr base, jersey = jbib, pads = task, helmet = prop.
- What we do NOT need: another game's extracted/decrypted code files, or GTA 6 leaked files. The rig method is industry-standard and public (Sollumz docs, CodeWalker, MustardUI, DAZ morphs). Models from SmutBase/DAZ/stores get re-rigged to the GTA skeleton above — their original game's code is not used or needed.

## THE 4-BODY SET (starting set, user said Yes)
Every league outfit will be made in all 4 bodies, like XIV bodies do. Pictures in chat + TYPES_ROSTER.md for the wider 14 types.

### BODY 1 — SLIM / SKINNY
Make: MP Female stock slim, or DAZ Thin / Very Thin morph re-rigged
GTA look reps: a_f_y_yoga_01, a_f_y_runner_01, a_f_y_hipster_02, mp_f_freemode_01
Best positions: PG, SG, WR, RB (speed)

### BODY 2 — ATHLETIC / BUFF
Make: Nivinha MP Female Fitness body, DAZ Athletic / Muscular morph
GTA look reps: a_f_y_fitness_01, a_f_y_fitness_02, a_f_m_bodybuild_01, a_f_y_tennis_01
Best positions: any — best tacklers, SF, TE, RB

### BODY 3 — CURVY / THICK (incl. BBL variance)
Make: Nivinha MP Female Thick, DAZ Curvy / SONSY thick, XIV Bimbo shape as reference
GTA look reps: a_f_y_beach_01, a_f_y_eastsa_03, a_f_y_soucent_03, a_f_y_genhot_01
Best positions: PF, SF, TE, RB power

### BODY 4 — HEAVY / FAT
Make: Nivinha MP Female Chubby body, DAZ SONSY weight-gain morphs, RS Melisha shape as reference
GTA look reps: a_f_m_fatbla_01, a_f_m_fatcult_01, a_f_m_fatwhite_01, a_f_m_soucent_01
Best positions: C, PF, Line — screens, blocking, post play

Height is separate from body: Menyoo scale — petite 0.85-0.92, normal 1.0, tall 1.05-1.12, amazon 1.15-1.30 (Angel Fernandez type = Body 3 or 2 at amazon scale).
