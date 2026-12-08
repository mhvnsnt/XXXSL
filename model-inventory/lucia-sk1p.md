# Lucia (Sk1p) — model inventory

Evidence basis: intake inspection 2026-12-06 (`INTAKE_INSPECTION.md`, Tier **A**), attire data `league/data/attires/lucia_sk1p.json`, Route Battle completion record (her GLB is the battle pilot body). **Not** Lucia (hobossy) — a different model (`lucia-hobossy.md`).

## 1. Identity
- **Name:** Lucia (Sk1p version)
- **Maker / source:** Sk1p 3D · SmutBase (`lucia-sk1p.blend`, 99,954,794 B, Blender 3.6 file; SHA-256 matched)
- **Licence:** not recorded in the intake evidence — UNKNOWN
- **Base family:** Genesis 8 Female + MHX rig
- **State:** in repo (`binaries-pieces/lucia-sk1p`) — SIGNED, free agent (OPEN — boss pick) per roster record; **she is the animation/battle pilot**: first real body in team battle, UAL clips retargeted in Blender and baked into her GLB

## 2. Comes with (file evidence)
- **Body + anatomy:** complete G8F body ("Mesh", 18,291 v) with genital geometry + the full PBM gens set (59 genital/anatomy keys). **Bare default: YES (intake-verified).** Outfits separate.
- **Rig:** MHX "Lucia" armature, **329 bones** including genital bones (Genitals, Anus, Vagina_open, Anus_open) and pectoral drivers; separate 8-bone ponytail Hair_Rig. Preservation record from the battle build: 329 joints, 119 morphs, 20 images — exact.
- **Shape keys / morphs:** 397 in file; body carries **120**: genital/anatomy 59 (full PBM gens set) · breasts 24 (full PBM breast dial set) · glutes 6 · FBM 6 (BodySize/Tone/Bodybuilder/Fitness). **Thinnest per-part dial coverage of the DAZ girls** — no individual hip/waist/thigh/shoulder/neck/face dials beyond the global FBMs.
- **FACS / expressions:** **no facial shape keys at all** — the face is fully bone-driven (79 face-ish bones: eyelid drivers, brows, lips, jaw, tongue, cheeks). Expression capability = rig capability, not a key set. She is a **donor recipient** for expressions, not a donor.
- **Physics in file:** none.
- **Hair:** ponytail with its own 8-bone Hair_Rig.
- **Outfits / attires (wardrobe morph-follow counts):** Bra 31 keys · Top 31 · Shorts 88 · Panties 84 (panties even carry the genital PBMs, so underwear tracks anatomy dials) · Bandana 30 · Shoes 6.
- **Accessories:** bandana (above).
- **Makeup:** UNKNOWN. **Tattoos:** none recorded.
- **Skins / textures:** ⚠️ **textures MISSING-PENDING** (0/50 packed; separate texture download not in the intake batch — pending item, not a defect). Her page preview video (100-frame 30 fps turntable) is kept in the intake GIF study.

## 3. Doesn't have
- **No expression keys** (bone-driven face only) — the intake's clearest donor-recipient case.
- Thin per-part body dials (global FBMs only).
- No physics.
- Her texture set in hand (pending separate download).

## 4. Can be added (from what we hold)
- **Expressions (the named harvest):** additive expression transfer from Valentina (207 FACS, best-in-library) or Roku (gifdoozer) (205) per `FEATURE_HARVEST_STANDARD.md` — additive only, her bones/keys/physique untouched, before/after preservation sheet required.
- **Attire system:** `league/data/attires/lucia_sk1p.json` — 2 attire sets registered (originals + team reskins); kit set follows team assignment.
- **Animations:** she is the pilot the universal system was proven on — UAL clips baked into her GLB, player-driven Route Battle match proven; CMU batches via the same retarget system (batch 1 complete; batch 2 landing). One recorded format limit: slight knee pinch at deep flexion (glTF has no constraint channel).
- **Components:** SY 200 G8 in hand (G8F dials — directly her base family) at `~/workspace/xxxsl-acquisition/components/sy200-g8/`; repo component library not yet landed, PROVISIONAL.

## 5. Spectrum filing
- **Lane:** mid athletic · **Ethnicity presentation:** tan skin — `SPECTRUM_FILING.md`, picture-judged. Bare default YES (intake); textures pending.
