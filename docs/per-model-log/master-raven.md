# Master Raven — GLB documentation log

- **Status:** EXPORT-REPORT 2026-12-08: PASS (Blender 4.5.7). GLB in hand, verified this lane.
- **Documented:** 2026-12-10 (GLB-19 lane) — read from the GLB file itself with pure-Python `refetch/colab-export/verify_glb.py` + `refetch/glb19_dump.py`. No Blender run; no file modified. Source counts below are from `first21-exported/EXPORT-REPORT.md` (2026-12-08 export lane), labelled "from record (SHA matched)" because that report's recorded GLB SHA-256 matches this file's SHA-256.

## Source file (GLB in hand)

- **File:** `landing-clone/builds/siren_league_game/models/master_raven.glb` (read-only; the worktree is another lane's dirty checkout — nothing written there)
- **Size:** 168,279,296 B
- **SHA-256:** `acace03b3fd10532747e77073b75eda7b1438f545ee74b5431e3a1a41dcebd51`
- **Generator:** Khronos glTF Blender I/O v4.5.51
- **Source:** Source SHA-256 `573faa875f9c0958865fafefd11e2fb86d11f3b1424cbbb308a32ba5df374f80` (36,856,844 B) — file path not re-matched on disk in EXPORT-REPORT. **Disk file name is `master_raven.glb` (underscore), not `master-raven.glb`.**
- **Source size:** 36,856,844 B; **source SHA-256:** `573faa875f9c0958865fafefd11e2fb86d11f3b1424cbbb308a32ba5df374f80`
- **Source counts — from record (SHA matched):** 177 meshes, 4 shape keys (0 muted), 880 bones, 163 images
- **Morph-name check — from record (SHA matched):** source 4 unique names → GLB 4 unique names; missing 0; GLB-only 0. The 4 names: `chest key shorts`, `chest key`, `long pants key` (on body mesh `SK_CH_frv_bdu_1p.md.033`) + `Key 1` (glasses)

## Morph / shape-key counts (source vs GLB)

- **GLB morph comparable total: 4** (sum over meshes of the max targets in ONE primitive — do NOT use the raw per-primitive sum)
- **GLB morph raw total: 5** (per-primitive sum; over-counts where a mesh is split into several primitives repeating its morphs)
- **GLB unique morph names: 4** (union of `targetNames` across meshes; this is the reliable comparison against the source)
- **Source total shape keys (record):** see source counts above — note the source total sums keys per source mesh, so it is NOT directly comparable to the GLB comparable total when meshes were merged at export; the unique-name check above is the authoritative comparison.
- **Per-mesh morphs (max in one primitive):**
  - `SK_CH_frv_bdu_1p.md.033`: 3
  - `SM_CH_cmn_gla_rimless.md`: 1

### Face keys

- **The file does not distinguish face keys from body keys.** All morphs live on merged body mesh(es); there is no separate head/face mesh carrying its own keys, so no file-separated face-key count exists. Do not invent one.
- **Keyword scan of morph names (indicative only, NOT a file count):** 0 distinct face-related names, 2 distinct body-related names. Sample face names: (none)

## Rig

- **Skins:** 5 — `T7 Master Raven Armature` (260 joints); `T7 Master Raven Hair - Bobbed Hair Armature` (11 joints); `T7 Master Raven Hair - Emo Bobbed Hair Armature` (8 joints); `T7 Master Raven Hair - Wavy Ponytail Armature` (6 joints); `T7 Master Raven ARP rig` (276 joints)
- **Joints (distinct, across all skins):** 561 (summed per-skin: 561; distinct is the true count when skins share joints)
- **Nodes:** 673

## Materials / textures

- **Materials:** 55; **with baseColor texture:** 54; **flat colour only:** 1
- **Textured materials:** `MI_CH_frv_skin_face`, `MI_CH_ltn_lip`, `MI_CH_frv_har_1p4`, `MI_CH_frv_har_1p2_sori2`, `MI_CH_frv_har_1p8`, `MI_CH_cmn_bdf_bikini`, `MI_CH_frv_skin_leg`, `MI_CH_frv_skin_foot`, `MI_CH_cmn_bdf_sandal`, `MI_CH_frv_skin_arm`, `MI_CH_frv_skin_hand`, `MI_CH_frv_skin_body`, `MI_CH_frv_skin_neck`, `MI_CH_xia_blow2`, `MI_CH_ltn_matuge`, `MI_CH_ltn_Eyes`, `MI_CH_frv_blow`, `MI_CH_ltn_mouth`, `MI_CH_ltn_teeth`, `MI_CH_frv_bdl_special_forces`, `MI_CH_frv_bdu_special_forces`, `MI_CH_frv_har_1p6`, `MI_CH_frv_har_1p7`, `MI_CH_frv_har_1p`, `MI_CH_frv_har_1p5`, `MI_CH_frv_har_1p_dored`, `MI_CH_frv_bdu_1p_e`, `MI_CH_frv_bdl_1p_a`, `MI_CH_frv_bdu_1p_a`, `MI_CH_frv_bdu_1p_d`, `MI_T_CH_frv_hed_1p`, `MI_CH_frv_bdl_pantsuit_c`, `MI_CH_frv_bdl_pantsuit_b`, `MI_CH_frv_bdu_pantsuit_tie`, `MI_CH_frv_bdu_pantsuit_a`, `MI_CH_frv_exp_1p`, `MI_CH_ask_har_bobbed_hair01_1`, `MI_CH_ask_har_bobbed_hair01_2`, `MI_CH_ask_har_bobbed_hair02_1`, `MI_CH_cmn_har_emo_bob_hair_2`, `MI_CH_cmn_har_emo_bob_base_1`, `MI_CH_cmn_har_emo_bob_base_2`, `MI_CH_cmn_har_wavy_pony_2`, `MI_CH_cmn_har_wavy_pony_1`, `MI_cmn_gla_round_frame.001`, `MI_cmn_gla_round_lens.001`, `MI_cmn_gla_teardrop_base`, `MI_cmn_gla_teardrop_trans`, `MI_cmn_gla_rimless`, `MI_cmn_gla_rimless_lens`, `MI_cmn_gla_celeb_frame`, `MI_cmn_gla_celeb_lens`, `MI_cmn_gla_metal_oval`, `MI_cmn_gla_metal_oval_lens`
- **Flat materials:** `MI_CH_ltn_tear`
- **Images embedded:** 128 (160,399,089 B total)
- **Image sizes:** {"['PNG', 1024, 1024]": 27, "['PNG', 64, 64]": 1, "['PNG', 128, 64]": 2, "['PNG', 512, 1024]": 4, "['PNG', 512, 512]": 13, "['PNG', 1024, 512]": 3, "['PNG', 2048, 1024]": 4, "['PNG', 1024, 256]": 4, "['PNG', 256, 128]": 8, "['PNG', 128, 128]": 7, "['PNG', 256, 256]": 20, "['PNG', 2048, 2048]": 28, "['PNG', 1024, 2048]": 7}
- **Image names:** `T_CH_frv_face_S`, `T_CH_frv_face_N`, `T_CH_frv_face_D`, `T_CH_frv_face_N`, `T_CH_lip_N`, `T_CH_lip_D`, `T_CH_lip_S`, `T_CH_frv_har3`, `T_CH_frv_har_N3`, `T_CH_frv_har2`, `T_CH_frv_har_N2`, `T_CH_frv_har1`, `T_CH_frv_har_N1`, `T_CH_cmn_bdf_bikini_N`, `T_CH_cmn_bdf_bikini_M`, `T_CH_cmn_bdf_bikini_M-T_CH_cmn_bdf_bikini_N`, `T_CH_female_leg_S`, `T_CH_female_leg_N`, `T_CH_female_leg_D`, `T_CH_female_leg_N`, `T_CH_female_foot_S`, `T_CH_female_foot_N`, `T_CH_female_foot_D`, `T_CH_female_foot_N`, `T_CH_cmn_bdf_sandal_N`, `T_CH_cmn_bdf_sandal_M`, `T_CH_cmn_bdf_sandal_N`, `T_CH_female_arm_S`, `T_CH_female_arm_N`, `T_CH_frv_arm`, `T_CH_female_arm_N`, `T_CH_female_hand_S`, `T_CH_female_hand_N`, `T_CH_female_hand_D`, `T_CH_female_hand_N`, `T_CH_female_body_S`, `T_CH_female_body_N`, `T_CH_female_body_D`, `T_CH_female_body_N`, `T_CH_female_neck_S`, `T_CH_female_neck_N`, `T_CH_female_neck_D`, `T_CH_female_neck_N`, `T_CH_transbase_D-T_CH_frv_eyebrow_D`, `T_CH_ltn_matuge_D`, `T_CH_eye_S`, `T_CH_eye_n_2`, `T_CH_ltn_eye_D`, `T_CH_eye_n_2`, `T_CH_nin_eyeshadow_D`, `T_CH_mouth_inner_N`, `T_CH_mouth_inner_D`, `T_CH_mouth_inner_R`, `T_CH_teeth_N`, `T_CH_teeth_D`, `T_CH_teeth_R`, `T_CH_frv_bdl_special_forces_Down_E`, `T_CH_frv_bdl_special_forces_Down_N`, `T_CH_frv_bdl_special_forces_Down_M`, `T_CH_frv_bdl_special_forces_Down_N`, `T_CH_frv_bdu_special_forces_UP_E`, `T_CH_frv_bdu_special_forces_UP_N`, `T_CH_frv_bdu_special_forces_UP_M`, `T_CH_frv_bdu_special_forces_UP_N`, `T_CH_frv_bdu_1p_e_N`, `T_CH_frv_bdu_1p_e_M`, `T_CH_frv_bdu_1p_e_M-T_CH_frv_bdu_1p_e_N`, `T_CH_frv_bdl_1p_a_N`, `T_CH_frv_bdl_1p_a_M`, `T_CH_frv_bdl_1p_a_M-T_CH_frv_bdl_1p_a_N`, `T_CH_frv_bdu_1p_a_N`, `T_CH_frv_bdu_1p_a_M`, `T_CH_frv_bdu_1p_a_M-T_CH_frv_bdu_1p_a_N`, `T_CH_frv_bdu_1p_emi_E`, `T_CH_frv_bdu_1p_d_N`, `T_CH_frv_bdu_1p_d_M`, `T_CH_frv_bdu_1p_d_M-T_CH_frv_bdu_1p_d_N`, `T_CH_frv_hed_1p_N`, `T_CH_frv_hed_1p_M`, `T_CH_frv_hed_1p_N`, `T_CH_frv_bdl_pantsuit_c_N_`, `T_CH_frv_bdl_pantsuit_c_M`, `T_CH_frv_bdl_pantsuit_c_N_`, `T_CH_frv_bdl_pantsuit_b_N`, `T_CH_frv_bdl_pantsuit_b_M`, `T_CH_frv_bdl_pantsuit_b_M-T_CH_frv_bdl_pantsuit_b_N`, `T_CH_frv_bdu_pantsuit_a_N`, `T_CH_frv_bdu_pantsuit_a_M`, `T_CH_frv_bdu_pantsuit_a_M-T_CH_frv_bdu_pantsuit_a_N`, `T_CH_frv_exp_1p_N`, `T_CH_frv_exp_1p_M`, `T_CH_frv_exp_1p_M-T_CH_frv_exp_1p_N`, `T_CH_cmn_har_bobbed001_S`, `T_CH_cmn_har_bobbed001_N`, `T_CH_cmn_har_bobbed001_D`, `T_CH_cmn_har_bobbed_jihada_D`, `T_CH_cmn_har_bobbed_jihada_N`, `T_CH_cmn_har_emo_bob001_S`, `T_CH_cmn_har_emo_bob001_N`, `T_CH_cmn_har_emo_bob_front_M`, `T_CH_cmn_har_emo_bob_jihada_N`, `T_CH_cmn_har_emo_bob_jihada_D`, `T_CH_cmn_har_wavy_pony_2_S`, `T_CH_cmn_har_wavy_pony_2_D`, `T_CH_cmn_har_wavy_pony_1_S`, `T_CH_cmn_har_wavy_pony_1_D`, `T_CH_cmn_gla_round_frame_N`, `T_CH_cmn_gla_round_frame_M`, `T_CH_cmn_gla_round_lens_N`, `T_CH_cmn_gla_round_lens_M`, `T_CH_cmn_gla_teardrop_frame_N`, `T_CH_cmn_gla_teardrop_frame_M`, `T_CH_cmn_gla_teardrop_frame_N`, `T_CH_cmn_gla_teardrop_lens_N`, `T_CH_cmn_gla_teardrop_lens_M-T_CH_cmn_gla_teardrop_lens_D`, `T_CH_cmn_gla_rimless_N`, `T_CH_cmn_gla_rimless_M`, `T_CH_cmn_gla_rimless_lens_N`, `T_CH_cmn_gla_rimless_lens_D`, `T_CH_cmn_gla_rimless_lens_N`, `T_CH_cmn_gla_celeb_frame_N`, `T_CH_cmn_gla_celeb_frame_M`, `T_CH_cmn_gla_celeb_lens_N`, `T_CH_cmn_gla_celeb_lens_M`, `T_CH_cmn_gla_metal_oval_N`, `T_CH_cmn_gla_metal_oval_M`, `T_CH_cmn_gla_metal_oval_lens_N`, `T_CH_cmn_gla_metal_oval_lens_M`

## Contents

- **Meshes:** 107 (98,578 verts total)
  - `SK_CH_frv_bdu_1p.md.033` — 1 primitive(s), 1,455 verts, 3 morphs
  - `SK_CH_frv_bdu_1p.md.027` — 1 primitive(s), 36 verts, 0 morphs
  - `SK_CH_frv_bdu_1p.md.012` — 1 primitive(s), 268 verts, 0 morphs
  - `SK_CH_frv_bdu_1p.md.019` — 1 primitive(s), 7,445 verts, 0 morphs
  - `SK_CH_frv_bdu_1p.md.022` — 1 primitive(s), 215 verts, 0 morphs
  - `SK_CH_frv_bdu_1p.md.024` — 1 primitive(s), 645 verts, 0 morphs
  - `SK_CH_frv_bdu_1p.md.073` — 1 primitive(s), 1,236 verts, 0 morphs
  - `SK_CH_frv_bdu_1p.md.071` — 1 primitive(s), 850 verts, 0 morphs
  - `SK_CH_frv_bdu_1p.md.062` — 3 primitive(s), 2,196 verts, 0 morphs
  - `SK_CH_frv_bdu_1p.md.065` — 1 primitive(s), 2,028 verts, 0 morphs
  - `SK_CH_frv_bdu_1p.md.064` — 1 primitive(s), 860 verts, 0 morphs
  - `SK_CH_frv_bdu_1p.md.066` — 4 primitive(s), 2,479 verts, 0 morphs
  - `SK_CH_frv_bdu_1p.md.018` — 1 primitive(s), 56 verts, 0 morphs
  - `SK_CH_frv_bdu_1p.md.014` — 1 primitive(s), 164 verts, 0 morphs
  - `SK_CH_frv_bdu_1p.md.013` — 1 primitive(s), 268 verts, 0 morphs
  - `SK_CH_frv_bdu_1p.md.015` — 1 primitive(s), 76 verts, 0 morphs
  - `SK_CH_frv_bdu_1p.md.017` — 1 primitive(s), 1,455 verts, 0 morphs
  - `SK_CH_frv_bdu_1p.md.010` — 1 primitive(s), 142 verts, 0 morphs
  - `SK_CH_frv_bdu_1p.md.016` — 1 primitive(s), 121 verts, 0 morphs
  - `SK_CH_frv_bdu_1p.md.011` — 1 primitive(s), 225 verts, 0 morphs
  - `SK_CH_frv_bdu_1p.md.002` — 7 primitive(s), 4,675 verts, 0 morphs
  - `SK_CH_frv_bdu_1p.md.063` — 1 primitive(s), 2,193 verts, 0 morphs
  - `SK_CH_frv_bdu_1p.md.009` — 2 primitive(s), 3,102 verts, 0 morphs
  - `SK_CH_frv_bdu_1p.md.026` — 1 primitive(s), 645 verts, 0 morphs
  - `SK_CH_frv_bdu_1p.md.021` — 1 primitive(s), 1,834 verts, 0 morphs
  - `SK_CH_frv_bdu_1p.md.023` — 1 primitive(s), 1,843 verts, 0 morphs
  - `SK_CH_frv_bdu_1p.md.020` — 1 primitive(s), 5,611 verts, 0 morphs
  - `SK_CH_frv_bdu_1p.md.025` — 1 primitive(s), 215 verts, 0 morphs
  - `SK_CH_frv_bdu_1p.md.005` — 2 primitive(s), 2,995 verts, 0 morphs
  - `SK_CH_frv_bdu_1p.md.034` — 2 primitive(s), 1,880 verts, 0 morphs
  - `SK_CH_frv_bdu_1p.md.008` — 5 primitive(s), 7,462 verts, 0 morphs
  - `SK_CH_frv_bdu_1p.md.004` — 1 primitive(s), 956 verts, 0 morphs
  - `SK_CH_frv_bdu_1p.md.007` — 1 primitive(s), 1,299 verts, 0 morphs
  - `SK_CH_frv_bdu_1p.md.052` — 1 primitive(s), 77 verts, 0 morphs
  - `SK_CH_frv_bdu_1p.md.049` — 1 primitive(s), 324 verts, 0 morphs
  - `SK_CH_frv_bdu_1p.md.053` — 1 primitive(s), 77 verts, 0 morphs
  - `SK_CH_frv_bdu_1p.md.051` — 1 primitive(s), 326 verts, 0 morphs
  - `SK_CH_frv_bdu_1p.md.001` — 2 primitive(s), 3,999 verts, 0 morphs
  - `SK_CH_frv_bdu_1p.md.057` — 1 primitive(s), 332 verts, 0 morphs
  - `SK_CH_frv_bdu_1p.md.058` — 4 primitive(s), 5,005 verts, 0 morphs
  - `SK_CH_frv_bdu_1p.md` — 1 primitive(s), 1,089 verts, 0 morphs
  - `SK_CH_frv_bdu_1p.md.037` — 1 primitive(s), 1,342 verts, 0 morphs
  - `SK_CH_frv_bdu_1p.md.035` — 1 primitive(s), 1,094 verts, 0 morphs
  - `SK_CH_frv_bdu_1p.md.036` — 1 primitive(s), 1,342 verts, 0 morphs
  - `SK_CH_frv_bdu_1p.md.055` — 1 primitive(s), 3 verts, 0 morphs
  - `SK_CH_frv_bdu_1p.md.028` — 1 primitive(s), 3 verts, 0 morphs
  - `SK_CH_frv_bdu_1p.md.029` — 1 primitive(s), 3 verts, 0 morphs
  - `SK_CH_frv_bdu_1p.md.032` — 1 primitive(s), 41 verts, 0 morphs
  - `SK_CH_frv_har_bobbed.md` — 3 primitive(s), 7,650 verts, 0 morphs
  - `SK_CH_frv_har_emo_bob.md` — 4 primitive(s), 5,612 verts, 0 morphs
  - `SK_CH_frv_har_wavy_pony.md` — 2 primitive(s), 8,057 verts, 0 morphs
  - `SM_CH_cmn_gla_round.md` — 2 primitive(s), 400 verts, 0 morphs
  - `SM_CH_cmn_gla_teardrop.md` — 2 primitive(s), 594 verts, 0 morphs
  - `SM_CH_cmn_gla_rimless.md` — 2 primitive(s), 355 verts, 1 morphs
  - `SM_CH_cmn_gla_celeb.md` — 2 primitive(s), 566 verts, 0 morphs
  - `SM_CH_cmn_gla_metal_oval.md` — 2 primitive(s), 354 verts, 0 morphs
  - `cs_arrow_cross_solid.001` — 1 primitive(s), 130 verts, 0 morphs
  - `cs_circle_ik` — 1 primitive(s), 15 verts, 0 morphs
  - `cs_ctrl_ik_solid_blue.001` — 1 primitive(s), 28 verts, 0 morphs
  - `cs_ctrl_ik_solid_red.001` — 1 primitive(s), 28 verts, 0 morphs
  - `cs_fk` — 1 primitive(s), 21 verts, 0 morphs
  - `cs_plane_4_fill.003` — 1 primitive(s), 4 verts, 0 morphs
  - `cs_pos_solid.001` — 1 primitive(s), 128 verts, 0 morphs
  - `cs_pos_solid_eye_offset_blue` — 1 primitive(s), 128 verts, 0 morphs
  - `cs_pos_solid_eye_offset_red` — 1 primitive(s), 128 verts, 0 morphs
  - `cs_solid_arrow_twist_blue` — 1 primitive(s), 24 verts, 0 morphs
  - `cs_solid_arrow_twist_red.001` — 1 primitive(s), 24 verts, 0 morphs
  - `cs_solid_bar_01.009` — 1 primitive(s), 8 verts, 0 morphs
  - `cs_solid_bar_blue.001` — 1 primitive(s), 8 verts, 0 morphs
  - `cs_solid_bar_red.001` — 1 primitive(s), 8 verts, 0 morphs
  - `cs_solid_circle_01.001` — 1 primitive(s), 33 verts, 0 morphs
  - `cs_solid_circle_02.003` — 1 primitive(s), 33 verts, 0 morphs
  - `cs_solid_circle_02_blue.014` — 1 primitive(s), 66 verts, 0 morphs
  - `cs_solid_circle_02_green.012` — 1 primitive(s), 66 verts, 0 morphs
  - `cs_solid_circle_02_red.014` — 1 primitive(s), 66 verts, 0 morphs
  - `cs_solid_circle_ik_blue.003` — 1 primitive(s), 190 verts, 0 morphs
  - `cs_solid_circle_ik_red.003` — 1 primitive(s), 190 verts, 0 morphs
  - `cs_solid_circle_squashed_blue.003` — 1 primitive(s), 64 verts, 0 morphs
  - `cs_solid_circle_squashed_green` — 1 primitive(s), 64 verts, 0 morphs
  - `cs_solid_circle_squashed_red.003` — 1 primitive(s), 64 verts, 0 morphs
  - `cs_solid_eye_aim_blue` — 1 primitive(s), 152 verts, 0 morphs
  - `cs_solid_eye_aim_global.001` — 1 primitive(s), 136 verts, 0 morphs
  - `cs_solid_eye_aim_red` — 1 primitive(s), 152 verts, 0 morphs
  - `cs_solid_eye_blue` — 1 primitive(s), 136 verts, 0 morphs
  - `cs_solid_eye_red` — 1 primitive(s), 136 verts, 0 morphs
  - `cs_solid_eyebrow_blue` — 1 primitive(s), 18 verts, 0 morphs
  - `cs_solid_eyebrow_red` — 1 primitive(s), 18 verts, 0 morphs
  - `cs_solid_fk_blue.002` — 1 primitive(s), 54 verts, 0 morphs
  - `cs_solid_fk_red.001` — 1 primitive(s), 54 verts, 0 morphs
  - `cs_solid_plane_2.011` — 1 primitive(s), 8 verts, 0 morphs
  - `cs_solid_plane_2_blue.003` — 1 primitive(s), 8 verts, 0 morphs
  - `cs_solid_plane_2_red.003` — 1 primitive(s), 8 verts, 0 morphs
  - `cs_solid_plane_3.001` — 1 primitive(s), 4 verts, 0 morphs
  - `cs_solid_plane_3_blue.034` — 1 primitive(s), 8 verts, 0 morphs
  - `cs_solid_plane_3_red.033` — 1 primitive(s), 8 verts, 0 morphs
  - `cs_solid_plane_5_blue.001` — 1 primitive(s), 8 verts, 0 morphs
  - `cs_solid_plane_5_red.001` — 1 primitive(s), 8 verts, 0 morphs
  - `cs_solid_pupil_blue` — 1 primitive(s), 72 verts, 0 morphs
  - `cs_solid_pupil_red` — 1 primitive(s), 72 verts, 0 morphs
  - `cs_torus_04.003` — 1 primitive(s), 48 verts, 0 morphs
  - `cs_solid_torus_04_red` — 1 primitive(s), 48 verts, 0 morphs
  - `cs_solid_torus_blue.011` — 1 primitive(s), 98 verts, 0 morphs
  - `cs_solid_torus_green.003` — 1 primitive(s), 98 verts, 0 morphs
  - `cs_solid_torus_red.011` — 1 primitive(s), 98 verts, 0 morphs
  - `cs_solid_triangle` — 1 primitive(s), 3 verts, 0 morphs
  - `cs_user_c_shoulder.l` — 1 primitive(s), 16 verts, 0 morphs
  - `cs_user_c_shoulder.r` — 1 primitive(s), 16 verts, 0 morphs
- **Hair / eyes:** THREE hair meshes, each with its own armature: `SK_CH_frv_har_bobbed.md` (11-joint skin), `SK_CH_frv_har_emo_bob.md` (8 joints), `SK_CH_frv_har_wavy_pony.md` (6 joints); hair materials textured (`MI_CH_ask_har_bobbed_hair01_1/2`, `MI_CH_cmn_har_emo_bob_hair_2`, `MI_CH_cmn_har_wavy_pony_1/2`). Eyes: `MI_CH_ltn_Eyes` textured; 5 glasses variants (`SM_CH_cmn_gla_*`). 5 skins total: main armature 260 joints + ARP rig 276 joints + 3 hair armatures = 561 distinct joints.
- **Animations / actions / poses in the GLB:** 0 — none. (Any motion comes from clips applied at runtime, not from this file.)

## Bare-base verdict

- **NOT proven from the GLB contents — no bare base evidenced.** No genital mesh, genital material, or genital node exists in the file. The body is Tekken costume meshes (`SK_CH_frv_bdu_1p.md.*` bodysuit pieces, `MI_CH_frv_bdu_*` / `MI_CH_frv_bdl_*` materials) over textured skin materials (`MI_CH_frv_skin_face/leg/foot/arm/hand/body/neck` — 54/55 materials textured, 128 images). 107 meshes, but ~40 of them are rig-widget/control meshes (`cs_*` — `cs_solid_eye_*`, `cs_circle_ik`, `cs_plane_*`, `cs_torus_*`) carried into the GLB, not body parts. With only 4 morphs total and no genital evidence, this file does NOT demonstrate a bare base; that has to be proven from the source or by a render, not assumed.

## What's missing / broken

- No bare-base evidence in the GLB (see verdict). Rig-widget meshes (`cs_*`) shipped in the GLB — scene/rig clutter that should have been stripped. UAL core 20/22 (MODEL_NOTES.md: spine_02/spine_03 unmapped on her Auto-Rig Pro rig — mid-spine stiffness in clips). MODEL_NOTES.md: audit render reads grey but GLB skin textures sample warm skin tones ((176,130,102) body / (158,106,83) face) — correct in-engine. No animations in the GLB (0).

## Notes

- **MODEL_NOTES.md:** 277 bones in the Match-1 table (this file: 561 distinct joints across 5 skins — the table counted the main armature only).

## Repo status

- **Staging/landing:** NOT done by this lane. The GLB lives in `landing-clone` (another lane's dirty checkout); the coordinator stages and lands centrally. Do not split, copy, or push from this lane.
