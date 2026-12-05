# LEAGUE SKELETON MASTER — LOCKED (2026-12-03)

The one skeleton every league girl is rigged to: the GTA V female freemode
skeleton from the user's own `mp_f_freemode_01`. Method per
`RIGGING_AND_4_BODIES.md` (Sollumz/Blender, public method, user's own files).

## Source files (in this folder)

| File | What it is | Size | SHA-256 |
|---|---|---|---|
| `mp_f_freemode_01_STOCK.yft` | Rockstar's **unmodified** freemode skeleton — the modder's own "Skell Original BackUp" copy shipped inside the owned Nivinha 3.8 pack (`downloads/MP-Female-Breast-Physics-Butt-Thighs_NivBody_3.8.zip`) | 15,668 B | `4099f9017d8713962be08be84fd84e0a55691439feab047dcd494d5c0ecbc9e9` |
| `mp_f_freemode_01_PHYSICS_niv38.yft` | The same skeleton carrying **Nivinha 3.8's special-physics setup** (breast/butt/thigh) — this is the league working skeleton; Rosa's pack ships it | 18,171 B | `642420fcab0a7f653567a137d8c605005be5788d7f868b81a18d56a528a2ef59` |
| `bone_names.json` | All 128 bone names + their joaat hashes, machine-readable | — | — |

Both files are RSC7, resource version 162. The project originals in
`downloads/` are untouched — these are copies (PERFECT_BASE_RULE).

## The bone set — 128 bones, verified from the files themselves

The complete bone-name set was extracted from the decompressed resource
data of BOTH .yft copies on this machine (string-table extraction +
joaat cross-check). **Both files contain the identical 128 bones.** The
physics .yft adds NO bones — its extra 2,503 bytes are frag physics data
(capsules/constraints), which is exactly where Nivinha's bounce setup
lives. (One string-table quirk: in the physics file the FB_ facial names
also appear without their `_000` suffix in a second name block — same
bones, a name-table artifact, verified by normalized set comparison.)

### Core body — SKEL_ (55)
`SKEL_ROOT`, `SKEL_Pelvis`, `SKEL_Spine_Root`, `SKEL_Spine0`, `SKEL_Spine1`,
`SKEL_Spine2`, `SKEL_Spine3`, `SKEL_Neck_1`, `SKEL_Head`,
per side (×2): `SKEL_L/R_Clavicle`, `SKEL_L/R_UpperArm`, `SKEL_L/R_Forearm`,
`SKEL_L/R_Hand`, `SKEL_L/R_Thigh`, `SKEL_L/R_Calf`, `SKEL_L/R_Foot`,
`SKEL_L/R_Toe0`,
fingers per side (×2): `Finger00/01/02`, `Finger10/11/12`, `Finger20/21/22`,
`Finger30/31/32`, `Finger40/41/42` (thumb→pinky, base→tip).

### Face — FACIAL_ + FB_ (22)
`FACIAL_facialRoot`, `FB_Jaw_000`, `FB_Tongue_000`, `FB_L/R_Eye_000`,
`FB_L/R_Lid_Upper_000`, `FB_L/R_CheekBone_000`, `FB_L/R_Brow_Out_000`,
`FB_Brow_Centre_000`, `FB_UpperLipRoot_000`, `FB_LowerLipRoot_000`,
`FB_UpperLip_000`, `FB_LowerLip_000`, `FB_L/R_Lip_Top_000`,
`FB_L/R_Lip_Bot_000`, `FB_L/R_Lip_Corner_000`.

### Helpers — IK_ / PH_ / RB_ / MH_ (37)
- IK (6): `IK_Root`, `IK_Head`, `IK_L/R_Hand`, `IK_L/R_Foot`
- PH physics helpers (4): `PH_L/R_Hand`, `PH_L/R_Foot`
- RB roll bones (7): `RB_Neck_1`, `RB_L/R_ArmRoll`, `RB_L/R_ForeArmRoll`,
  `RB_L/R_ThighRoll`
- MH muscle/helper (20): `MH_Hair_Crown`, `MH_Hair_Scale`,
  `MH_L/R_Elbow`, `MH_L/R_Knee`, `MH_L/R_ThighBack`, `MH_L/R_CalfBack`,
  `MH_L/R_HandSide`, `MH_L/R_Finger00`, `MH_L/R_Finger10`,
  `MH_L/R_FingerBulge00`, `MH_L/R_FingerTop00`

### Skirt + breast + extra — SM_ / SPR_ / EO_ (14)
- Skirt (8): `SM_L_Skirt`, `SM_R_Skirt`, `SM_L/R/M_FrontSkirtRoll`,
  `SM_L/R/M_BackSkirtRoll`
- Breast (2): `SPR_L_Breast`, `SPR_R_Breast` — the bones Nivinha's physics
  setup drives
- EO (4): `EO_L/R_Foot`, `EO_L/R_Toe`

## Hierarchy (standard RAGE freemode tree)

```
SKEL_ROOT
├─ IK_Root
└─ SKEL_Pelvis
   ├─ SKEL_Spine_Root → SKEL_Spine0 → SKEL_Spine1 → SKEL_Spine2 → SKEL_Spine3
   │  ├─ SPR_L_Breast / SPR_R_Breast            (chest)
   │  ├─ SKEL_L_Clavicle → SKEL_L_UpperArm → SKEL_L_Forearm → SKEL_L_Hand
   │  │     (RB_L_ArmRoll, RB_L_ForeArmRoll, MH_L_Elbow, MH_L_HandSide,
   │  │      MH_L_Finger*, IK_L_Hand, PH_L_Hand ride the arm chain;
   │  │      SKEL_L_Finger00→01→02, 10→11→12, 20→21→22, 30→31→32, 40→41→42)
   │  ├─ SKEL_R_Clavicle → (mirror)
   │  └─ SKEL_Neck_1 (RB_Neck_1) → SKEL_Head
   │        ├─ FACIAL_facialRoot → all FB_ face bones
   │        ├─ MH_Hair_Crown, MH_Hair_Scale
   │        └─ IK_Head
   ├─ SKEL_L_Thigh → SKEL_L_Calf → SKEL_L_Foot → SKEL_L_Toe0
   │     (RB_L_ThighRoll, MH_L_ThighBack on the thigh; MH_L_Knee,
   │      MH_L_CalfBack on the calf; IK_L_Foot, PH_L_Foot, EO_L_Foot,
   │      EO_L_Toe at the foot)
   ├─ SKEL_R_Thigh → (mirror)
   └─ SM_L_Skirt / SM_R_Skirt + SM_*SkirtRoll chains
```

**Honesty note on indices:** the bone NAME SET above is extracted from the
files on this machine and is final. The parent links follow the standard
RAGE freemode tree (unambiguous from the bone names). The exact numeric
bone-index order and parent indices could not be dumped on this Linux box:
Sollumz 2.9.1's binary reader (PyMateria/szio-native) is Windows-only, and
CodeWalker is a Windows tool. Confirming the index table is a named step
on the boss's PC — see `../rosa_ped/PC_STEPS.md` step 0 (CodeWalker XML
export of the stock .yft; the exported XML carries every bone's index +
parent). Nothing in the league build depends on guessing those numbers
before that export exists: rigging work in Blender/Sollumz reads them
from the .yft itself on the PC.

## Rules that ride with this skeleton
- Every league model re-rigs to THESE 128 bones, names spelled exactly as
  above (case included). No renamed bones, no extra bones.
- Physics donors transfer their setup onto this skeleton, never the
  other way around (ALL_MODELS_PHYSICS_RIGGING.md).
- The physics .yft (Nivinha 3.8 setup) is the default skeleton file for
  league add-on packs, starting with Rosa's.

## EXTENSION RULE (boss, 2026-12-03) — the base never caps a model
The 128-bone MP Female skeleton is the UNIVERSAL BASE — the shared core every model maps to so animations, physics and kits travel between girls. It is a FLOOR, not a ceiling:
- A model that arrives with MORE bones/joints/shape keys than the base KEEPS all of them. Extra bones are registered per model as named EXTENSION SETS (extra face bones, hair bones, skirt/cloth bones, tail/wing/fantasy bones, extra physics bones, etc.) in that model's own file — never stripped, merged away, or renamed to fit the base.
- Retargeting maps the base bones 1:1; extension bones are driven by the model's own source animations/physics data, or left in their authored rest behaviour — they are never deleted for convenience.
- Shape keys/morphs follow the same rule (see MORPH_STANDARD.md source-first): the base dial set is the minimum every model carries; any extra keys a model ships are kept and registered on top.
- Any build step that would reduce a model's bone/key count is a DEFECT — flag it, don't ship it.
