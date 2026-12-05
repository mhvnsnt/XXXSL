# ROSA DELGADO — ADD-ON PED PACK (build #1, v0.1)

Rosa Delgado, captain of the Atlanta Alphas, as her own add-on ped:
model name **`rosa_delgado`**. Nobody is replaced — she spawns alongside
the stock `mp_f_freemode_01` (ADD_NOT_REPLACE_RULE.md). Built entirely
from files already owned by the project, on copies only
(PERFECT_BASE_RULE.md) — every download in `downloads/` is untouched.

Status in plain words: **everything this machine can honestly produce is
in this folder and verified.** Re-checked 2026-12-04 (see PC_STEPS.md
for the full attempt log): her stock head mesh is genuinely NOT on this
machine — every owned pack was searched; it is a base-game file and
remains the one true boss's-PC item. The binary `.ymt` (CodeWalker) and
the `peds.meta` comparison are re-scoped in PC_STEPS.md — the old
"Sollumz is Windows-only" claim is outdated for the current version.

## Who she is (identity locks)
- Base: MP Female — she is rigged on the league skeleton natively
  (`../league_skeleton/SKELETON_MASTER.md`, 128 bones).
- Face: her approved original design (`faces/` — unique face, Latina).
  In game terms her face = the stock freemode head mesh + the Latina
  face texture shipped here + the Latina skin set. Her exact face-feature
  shaping is creator data (values), applied at the PC step / in the
  character creator, not a mesh.
- Hair: long, dark brown, wavy (approved design). Three owned freemode
  hair components ship as her hair drawables; which one is the long-wavy
  match is a visual pick at the PC step (PC_STEPS step 4) — if none
  matches, the stock long-wavy hair comes out of the boss's own install
  the same way. Hair colour is set dark brown there too.
- Physics: her `.yft` IS the Nivinha 3.8 special-physics skeleton
  (breast/butt/thigh) — Rosa's physics order from
  ALL_MODELS_PHYSICS_RIGGING.md is satisfied by the skeleton itself.

## Layer stack (league standard)
1. **Base body / nude layer** — uppr + lowr + feet below.
2. **Bikini layer** — jbib drawable 1 (Atlanta Alphas navy bikini).
3. **Kit layer** — jbib drawable 0 (Atlanta Alphas home jersey, kit
   batch 1 — `builds/kits/ateam_home/`).
Helmet/pads are props/task gear — later build steps, not in v0.1.

## Files — stream/ (all verified RSC7, decompress-checked on this machine)

| File | Bytes | Source (owned download) | Role |
|---|---|---|---|
| `rosa_delgado.yft` | 18,171 | NivBody 3.8 zip → `Skeleton/mp_f_freemode_01.yft` | Her skeleton + special physics |
| `rosa_delgado^uppr_000_r.ydd` | 429,871 | Realistic Naked Body → heist `uppr_015_r.ydd` | Nude torso (medium build) |
| `rosa_delgado^lowr_000_r.ydd` | 433,067 | Realistic Naked Body → `lowr_001_r.ydd` | Nude legs |
| `rosa_delgado^lowr_diff_000_a_uni.ytd` | 208,315 | Realistic Naked Body → `lowr_diff_001_a_whi.ytd` | Legs texture |
| `rosa_delgado^feet_000_r.ydd` | 122,908 | Realistic Naked Body → `feet_005_r.ydd` | Bare feet |
| `rosa_delgado^head_diff_000_a_uni.ytd` | 590,687 | TikTok Latina Face → `head_diff_028_a_chi.ytd` | Her face texture |
| `mp_fm_skin_f_fe_lat.ytd` | 66,764 | NivBody 3.8 → patchday4ng | Skin — face (Latina) |
| `mp_fm_skin_f_up_lat.ytd` | 1,533,002 | NivBody 3.8 → patchday4ng | Skin — upper body (Latina) |
| `mp_fm_skin_f_lo_lat.ytd` | 626,512 | NivBody 3.8 → patchday4ng | Skin — lower body (Latina) |
| `rosa_delgado^hair_000_u.ydd` + `^hair_diff_000_a_uni.ytd` | 319,509 / 241,968 | Body2021B → mplowrider hair 000 | Hair option A |
| `rosa_delgado^hair_001_u.ydd` + `^hair_diff_001_a_uni.ytd` | 809,114 / 977,258 | Body2021B → mplowrider hair 001 | Hair option B |
| `rosa_delgado^hair_002_u.ydd` + `^hair_diff_002_a_uni.ytd` | 1,427,568 / 915,127 | Body2021B → mplowrider hair 002 | Hair option C |
| `rosa_delgado^jbib_000_u.ydd` + `^jbib_diff_000_a_uni.ytd` | 162,713 / 531,664 | Kit batch 1 (ateam_home) | **Alphas home jersey** |
| `rosa_delgado^jbib_001_u.ydd` + `^jbib_diff_001_a_uni.ytd` | 471,548 / 1,537,273 | Kit batch 1 (ateam_home) | **Alphas navy bikini** |

Skin .ytd files keep their original names on purpose: the body materials
look them up by name (`mp_fm_skin_f_*_lat`).

Full SHA-256 for every stream file is in `CHECKSUMS.sha256` in this
folder. The two kit files match kit batch 1's published checksums
(`0b337db7…`, `0df630dc…`, `836b54d9…`, `0958826b…`) — same verified files.

## Root files
- `fxmanifest.lua` — FiveM resource manifest (registers `peds.meta`).
- `peds.meta` — her `CPedModelInfo` entry, modelled on the game's own
  `mp_f_freemode_01` entry with the name changed (standard MP-clone
  method). PC_STEPS step 2 field-checks it against the boss's own game
  files; the game's entry wins any disagreement.
- `rosa_delgado.ymt.xml` — DRAFT component-variation spec (see YMT SPEC
  below). The binary `.ymt` is built from it on the PC (step 1).
- `PC_STEPS.md` — the named PC-side steps. Nothing else is missing.

## YMT SPEC (authoritative — build the binary .ymt from this table)
Component ids: 0=head, 2=hair, 3=uppr, 4=lowr, 6=feet, 11=jbib.

| comp | drawables | textures each | notes |
|---|---|---|---|
| head (0) | 1 | 1 | mesh from PC step 3; texture = head_diff shipped here |
| hair (2) | 3 | 1 | options A/B/C above |
| uppr (3) | 1 | 0 | nude torso; skin via `mp_fm_skin_f_up_lat` |
| lowr (4) | 1 | 1 | nude legs |
| feet (6) | 1 | 0 | bare feet |
| jbib (11) | 2 | 1 | 0 = jersey, 1 = bikini |
| beard(1), hand(5), teef(7), accs(8), task(9), decl(10) | 0 | — | empty in v1 |

Default drawable on spawn: head 0, hair (the long-wavy pick), uppr 0,
lowr 0, feet 0, jbib 0 (she walks in wearing the Alphas jersey over the
nude layer; bikini is jbib 1).

## How she plugs into the league pack
`league_core` now carries `Config.AddonPedModels['Rosa Delgado'] =
'rosa_delgado'`. On a confirmed pick the client tries the add-on model
first and falls back to the stock `mp_f_freemode_01` if this resource
isn't running — the stock route keeps working exactly as before. Start
order in `server.cfg`: `ensure rosa_ped` before `ensure league_core`.
This folder is also copied into the pack at
`builds/fivem_league_v1/resources/[league]/rosa_ped/` and into the game
disk — **this folder (`builds/rosa_ped/`) is the canonical copy**; edit
here, re-copy there.
