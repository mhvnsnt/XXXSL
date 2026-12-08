# Mandy — model inventory

Evidence basis: intake inspection 2026-12-06 (`INTAKE_INSPECTION.md`, Tier **S−**, all hashes matched), attire data `league/data/attires/mandy.json`.

## 1. Identity
- **Name:** Mandy
- **Maker / source:** hobossy · SmutBase (`mandy.rar` → `mandy.blend`, 716,045,448 B; SHA-256 matched)
- **Licence:** not recorded in the intake evidence — UNKNOWN
- **Base family:** DAZ base body + MHX rig (Diffeomorphic). **Shared platform:** Mandy, Lucia (hobossy) and Vicki are three heads/wardrobes on **one identical DAZ base body (17,801 v) + MHX rig** — harvest the base once, apply three times; her per-girl value is her head morphs, hair and wardrobe.
- **State:** in repo (intake; `binaries-pieces/mandy`) — SIGNED, free agent (OPEN — boss pick) per roster record; no team in attire data yet

## 2. Comes with (file evidence)
- **Body + anatomy:** complete separate body mesh ("Base female", 17,801 v) with the full genital dial set. **Bare default: YES (intake-verified).** Bikini (`brabikini_`) and g-string are separate meshes; all outfits separate.
- **Rig:** MHX "Female Rig", 387 bones, full MHX face-bone set (82 face-ish), dedicated breast bones (Pectoral + BreastUpper/Lower/Inner/Outer/Nipple per side). (A stray 36-bone head prop, PC_020_A_AGT_HEAD_003, also sits in the scene.)
- **Shape keys / morphs:** 722 in file; the body carries **556**: breasts 86 · genital/anatomy 76 · face morphs 65 · torso/belly 45 · mouth/lips 40 · thighs/legs 27 · glutes 14 · full-body BodyShape/FBM 13 · neck 7 · arms 4 · hips 3 · waist 0 (covered by the torso set) · 94 JCM pose correctives · **ButtJiggle_1–7** keys.
- **FACS / expressions:** DAZ FACS subset as keys (facs_bs_/facs_ctrl_: EyeBlink, JawOpen, eye-look set, MouthFunnel…) + **full viseme set on the teeth mesh** (facs_ctrl_vAA…vW) + expression presets (Face_Preset: Pleasure 04–07, Flirt 01–02, Tired) + HD LusciousLips morphs; face is also bone-driven.
- **Physics in file:** no cloth/soft-body/rigid modifiers. Jiggle is key-baked (ButtJiggle). Body stack: ARMATURE + CORRECTIVE_SMOOTH + SUBSURF + 14 DISPLACE.
- **Hair:** 4 particle systems on the separate head mesh (6,632 v).
- **Outfits / attires:** military fatigues (with 64 morph-follow keys), cropped tank, jean shorts, flip-flops, bikini, g-string — all separate meshes.
- **Accessories:** glasses, necklace, smart watch.
- **Makeup:** HD LusciousLips morphs recorded; broader makeup options UNKNOWN. **Tattoos:** none recorded.
- **Skins / textures:** 93/94 images **packed** — effectively complete. No actions in file.

## 3. Doesn't have
- No simulation physics (jiggle is key-baked only).
- No team assignment yet.

## 4. Can be added (from what we hold)
- **Attire system:** `league/data/attires/mandy.json` — 2 attire sets registered (originals + team reskins); kit set follows her team assignment (`kits-logos/` covers all 13 teams).
- **Animations:** CMU batches via the universal retarget system (batch 1 complete; batch 2 landing); UAL1 battle set.
- **Donor features (additive, physique-locked):** physics standard from Roku (gifdoozer) BoneDynamics; rig/dial donor standard is Roku (gifdoozer) (600 bones / 1,144 keys). Her shared hobossy base is itself the library's **best viseme + expression-preset donor** (teeth-mesh viseme set + named presets).
- **Components:** SY 200 G8 morph set in hand (her base is the DAZ/MHX family the G8 dials target at port) — repo component library not yet landed, PROVISIONAL.

## 5. Spectrum filing
- **Lane:** mid curvy · **Ethnicity presentation:** not determinable (clay render) — `SPECTRUM_FILING.md`, picture-judged. Bare default YES (intake).
