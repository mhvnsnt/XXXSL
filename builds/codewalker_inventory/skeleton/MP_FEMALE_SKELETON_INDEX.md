# MP Female skeleton index — dumped by CodeWalker (headless, this box)

Source file: `builds/rosa_ped/stream/rosa_delgado.yft` — Rosa's add-on skeleton.
Its Frag name inside the file is literally `pack:/mp_f_freemode_01`: this .yft
carries the game's own MP Female skeleton, all **128 bones**, names and
parent links read straight out of the binary by CodeWalker.Core
(from_repos/codewalker + from_repos/codewalker-harness, run 2026-12-04).

Honest note: the game's own `mp_f_freemode_01.yft` file itself lives only
inside the boss's GTA 5 install on his PC — it is not on this machine.
This dump is the same 128-bone skeleton, carried by Rosa's add-on .yft,
which is built on mp_f_freemode_01 (the league base skeleton family).

| # | Bone | Parent # | Parent | Tag |
|---|------|----------|--------|-----|
| 0 | SKEL_ROOT | — | — | 0 |
| 1 | SKEL_Pelvis | 0 | SKEL_ROOT | 11816 |
| 2 | SKEL_L_Thigh | 1 | SKEL_Pelvis | 58271 |
| 3 | SKEL_L_Calf | 2 | SKEL_L_Thigh | 63931 |
| 4 | SKEL_L_Foot | 3 | SKEL_L_Calf | 14201 |
| 5 | SKEL_L_Toe0 | 4 | SKEL_L_Foot | 2108 |
| 6 | IK_L_Foot | 4 | SKEL_L_Foot | 65245 |
| 7 | PH_L_Foot | 4 | SKEL_L_Foot | 57717 |
| 8 | EO_L_Foot | 4 | SKEL_L_Foot | 64157 |
| 9 | EO_L_Toe | 8 | EO_L_Foot | 60734 |
| 10 | MH_L_CalfBack | 3 | SKEL_L_Calf | 4115 |
| 11 | MH_L_Knee | 2 | SKEL_L_Thigh | 46078 |
| 12 | MH_L_ThighBack | 2 | SKEL_L_Thigh | 24589 |
| 13 | SM_L_Skirt | 1 | SKEL_Pelvis | 50202 |
| 14 | SKEL_R_Thigh | 1 | SKEL_Pelvis | 51826 |
| 15 | SKEL_R_Calf | 14 | SKEL_R_Thigh | 36864 |
| 16 | SKEL_R_Foot | 15 | SKEL_R_Calf | 52301 |
| 17 | SKEL_R_Toe0 | 16 | SKEL_R_Foot | 20781 |
| 18 | IK_R_Foot | 16 | SKEL_R_Foot | 35502 |
| 19 | PH_R_Foot | 16 | SKEL_R_Foot | 24806 |
| 20 | EO_R_Foot | 16 | SKEL_R_Foot | 34414 |
| 21 | EO_R_Toe | 20 | EO_R_Foot | 62948 |
| 22 | MH_R_CalfBack | 15 | SKEL_R_Calf | 45075 |
| 23 | MH_R_Knee | 14 | SKEL_R_Thigh | 16335 |
| 24 | MH_R_ThighBack | 14 | SKEL_R_Thigh | 20899 |
| 25 | SM_R_Skirt | 1 | SKEL_Pelvis | 30483 |
| 26 | RB_L_ThighRoll | 1 | SKEL_Pelvis | 23639 |
| 27 | RB_R_ThighRoll | 1 | SKEL_Pelvis | 6442 |
| 28 | SM_M_BackSkirtRoll | 1 | SKEL_Pelvis | 3515 |
| 29 | SM_L_BackSkirtRoll | 28 | SM_M_BackSkirtRoll | 16562 |
| 30 | SM_R_BackSkirtRoll | 28 | SM_M_BackSkirtRoll | 49473 |
| 31 | SM_M_FrontSkirtRoll | 1 | SKEL_Pelvis | 52667 |
| 32 | SM_L_FrontSkirtRoll | 31 | SM_M_FrontSkirtRoll | 39785 |
| 33 | SM_R_FrontSkirtRoll | 31 | SM_M_FrontSkirtRoll | 34545 |
| 34 | SKEL_Spine_Root | 0 | SKEL_ROOT | 57597 |
| 35 | SKEL_Spine0 | 34 | SKEL_Spine_Root | 23553 |
| 36 | SKEL_Spine1 | 35 | SKEL_Spine0 | 24816 |
| 37 | SKEL_Spine2 | 36 | SKEL_Spine1 | 24817 |
| 38 | SKEL_Spine3 | 37 | SKEL_Spine2 | 24818 |
| 39 | SKEL_L_Clavicle | 38 | SKEL_Spine3 | 64729 |
| 40 | SKEL_L_UpperArm | 39 | SKEL_L_Clavicle | 45509 |
| 41 | SKEL_L_Forearm | 40 | SKEL_L_UpperArm | 61163 |
| 42 | SKEL_L_Hand | 41 | SKEL_L_Forearm | 18905 |
| 43 | SKEL_L_Finger00 | 42 | SKEL_L_Hand | 26610 |
| 44 | SKEL_L_Finger01 | 43 | SKEL_L_Finger00 | 4089 |
| 45 | SKEL_L_Finger02 | 44 | SKEL_L_Finger01 | 4090 |
| 46 | MH_L_Finger00 | 44 | SKEL_L_Finger01 | 35939 |
| 47 | MH_L_FingerBulge00 | 43 | SKEL_L_Finger00 | 24504 |
| 48 | SKEL_L_Finger10 | 42 | SKEL_L_Hand | 26611 |
| 49 | SKEL_L_Finger11 | 48 | SKEL_L_Finger10 | 4169 |
| 50 | SKEL_L_Finger12 | 49 | SKEL_L_Finger11 | 4170 |
| 51 | MH_L_Finger10 | 48 | SKEL_L_Finger10 | 35923 |
| 52 | SKEL_L_Finger20 | 42 | SKEL_L_Hand | 26612 |
| 53 | SKEL_L_Finger21 | 52 | SKEL_L_Finger20 | 4185 |
| 54 | SKEL_L_Finger22 | 53 | SKEL_L_Finger21 | 4186 |
| 55 | SKEL_L_Finger30 | 42 | SKEL_L_Hand | 26613 |
| 56 | SKEL_L_Finger31 | 55 | SKEL_L_Finger30 | 4137 |
| 57 | SKEL_L_Finger32 | 56 | SKEL_L_Finger31 | 4138 |
| 58 | SKEL_L_Finger40 | 42 | SKEL_L_Hand | 26614 |
| 59 | SKEL_L_Finger41 | 58 | SKEL_L_Finger40 | 4153 |
| 60 | SKEL_L_Finger42 | 59 | SKEL_L_Finger41 | 4154 |
| 61 | PH_L_Hand | 42 | SKEL_L_Hand | 60309 |
| 62 | IK_L_Hand | 42 | SKEL_L_Hand | 36029 |
| 63 | MH_L_FingerTop00 | 42 | SKEL_L_Hand | 41540 |
| 64 | MH_L_HandSide | 42 | SKEL_L_Hand | 51082 |
| 65 | RB_L_ForeArmRoll | 41 | SKEL_L_Forearm | 61007 |
| 66 | RB_L_ArmRoll | 40 | SKEL_L_UpperArm | 5232 |
| 67 | MH_L_Elbow | 40 | SKEL_L_UpperArm | 22711 |
| 68 | SKEL_R_Clavicle | 38 | SKEL_Spine3 | 10706 |
| 69 | SKEL_R_UpperArm | 68 | SKEL_R_Clavicle | 40269 |
| 70 | SKEL_R_Forearm | 69 | SKEL_R_UpperArm | 28252 |
| 71 | SKEL_R_Hand | 70 | SKEL_R_Forearm | 57005 |
| 72 | SKEL_R_Finger00 | 71 | SKEL_R_Hand | 58866 |
| 73 | SKEL_R_Finger01 | 72 | SKEL_R_Finger00 | 64016 |
| 74 | SKEL_R_Finger02 | 73 | SKEL_R_Finger01 | 64017 |
| 75 | MH_R_Finger00 | 73 | SKEL_R_Finger01 | 11363 |
| 76 | MH_R_FingerBulge00 | 72 | SKEL_R_Finger00 | 27064 |
| 77 | SKEL_R_Finger10 | 71 | SKEL_R_Hand | 58867 |
| 78 | SKEL_R_Finger11 | 77 | SKEL_R_Finger10 | 64096 |
| 79 | SKEL_R_Finger12 | 78 | SKEL_R_Finger11 | 64097 |
| 80 | MH_R_Finger10 | 77 | SKEL_R_Finger10 | 11347 |
| 81 | SKEL_R_Finger20 | 71 | SKEL_R_Hand | 58868 |
| 82 | SKEL_R_Finger21 | 81 | SKEL_R_Finger20 | 64112 |
| 83 | SKEL_R_Finger22 | 82 | SKEL_R_Finger21 | 64113 |
| 84 | SKEL_R_Finger30 | 71 | SKEL_R_Hand | 58869 |
| 85 | SKEL_R_Finger31 | 84 | SKEL_R_Finger30 | 64064 |
| 86 | SKEL_R_Finger32 | 85 | SKEL_R_Finger31 | 64065 |
| 87 | SKEL_R_Finger40 | 71 | SKEL_R_Hand | 58870 |
| 88 | SKEL_R_Finger41 | 87 | SKEL_R_Finger40 | 64080 |
| 89 | SKEL_R_Finger42 | 88 | SKEL_R_Finger41 | 64081 |
| 90 | PH_R_Hand | 71 | SKEL_R_Hand | 28422 |
| 91 | IK_R_Hand | 71 | SKEL_R_Hand | 6286 |
| 92 | MH_R_FingerTop00 | 71 | SKEL_R_Hand | 61259 |
| 93 | MH_R_HandSide | 71 | SKEL_R_Hand | 26875 |
| 94 | RB_R_ForeArmRoll | 70 | SKEL_R_Forearm | 43810 |
| 95 | RB_R_ArmRoll | 69 | SKEL_R_UpperArm | 37119 |
| 96 | MH_R_Elbow | 69 | SKEL_R_UpperArm | 2992 |
| 97 | SKEL_Neck_1 | 38 | SKEL_Spine3 | 39317 |
| 98 | SKEL_Head | 97 | SKEL_Neck_1 | 31086 |
| 99 | IK_Head | 98 | SKEL_Head | 12844 |
| 100 | MH_Hair_Scale | 98 | SKEL_Head | 50788 |
| 101 | MH_Hair_Crown | 98 | SKEL_Head | 5749 |
| 102 | FACIAL_facialRoot | 98 | SKEL_Head | 65068 |
| 103 | FB_L_Brow_Out | 102 | FACIAL_facialRoot | 58331 |
| 104 | FB_L_Lid_Upper | 102 | FACIAL_facialRoot | 45750 |
| 105 | FB_L_Eye | 98 | SKEL_Head | 25260 |
| 106 | FB_L_CheekBone | 102 | FACIAL_facialRoot | 21550 |
| 107 | FB_L_Lip_Corner | 102 | FACIAL_facialRoot | 29868 |
| 108 | FB_R_Lid_Upper | 102 | FACIAL_facialRoot | 43536 |
| 109 | FB_R_Eye | 98 | SKEL_Head | 27474 |
| 110 | FB_R_CheekBone | 102 | FACIAL_facialRoot | 19336 |
| 111 | FB_R_Brow_Out | 102 | FACIAL_facialRoot | 1356 |
| 112 | FB_R_Lip_Corner | 102 | FACIAL_facialRoot | 11174 |
| 113 | FB_Brow_Centre | 102 | FACIAL_facialRoot | 37193 |
| 114 | FB_UpperLipRoot | 98 | SKEL_Head | 20178 |
| 115 | FB_UpperLip | 114 | FB_UpperLipRoot | 61839 |
| 116 | FB_L_Lip_Top | 115 | FB_UpperLip | 20279 |
| 117 | FB_R_Lip_Top | 115 | FB_UpperLip | 17719 |
| 118 | FB_Jaw | 102 | FACIAL_facialRoot | 46240 |
| 119 | FB_LowerLipRoot | 118 | FB_Jaw | 17188 |
| 120 | FB_LowerLip | 119 | FB_LowerLipRoot | 20623 |
| 121 | FB_L_Lip_Bot | 120 | FB_LowerLip | 47419 |
| 122 | FB_R_Lip_Bot | 120 | FB_LowerLip | 49979 |
| 123 | FB_Tongue | 119 | FB_LowerLipRoot | 47495 |
| 124 | RB_Neck_1 | 97 | SKEL_Neck_1 | 35731 |
| 125 | SPR_L_Breast | 38 | SKEL_Spine3 | 64655 |
| 126 | SPR_R_Breast | 38 | SKEL_Spine3 | 34912 |
| 127 | IK_Root | 0 | SKEL_ROOT | 56604 |

Total: 128 bones. Machine-readable copy: `mp_female_skeleton_index.json` in this folder.
