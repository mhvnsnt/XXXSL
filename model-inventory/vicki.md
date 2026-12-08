# Vicki — model inventory

Evidence basis: intake inspection 2026-12-06 (`INTAKE_INSPECTION.md`, Tier **S−**, hash matched — one recorded defect, §3), attire data `league/data/attires/vicki.json`.

## 1. Identity
- **Name:** Vicki
- **Maker / source:** hobossy · SmutBase (`vicki.rar` → `vicki.blend`, 744,555,608 B; SHA-256 matched)
- **Licence:** not recorded in the intake evidence — UNKNOWN
- **Base family:** the shared hobossy DAZ base body + MHX rig (same body as Mandy and Lucia (hobossy))
- **State:** in repo (intake; `binaries-pieces/` intake set) — team/slot not assigned in the records used here

## 2. Comes with (file evidence)
- **Body + anatomy:** the shared base body (557 keys on her copy). **Bare default: YES (intake-verified).**
- **Rig:** MHX "Female Rig", 387 bones.
- **Shape keys / morphs:** 809 total keys in file; body carries 557 (the shared 556 profile + 1). Category profile as `mandy.md` §2.
- **FACS / expressions:** the shared hobossy set — DAZ FACS subset + teeth-mesh visemes + expression presets; her eyelashes mesh carries 88 keys of its own.
- **Physics in file:** key-baked jiggle only (shared base ButtJiggle set); no simulation recorded.
- **Hair:** particle hair on the shared platform (per-girl system count not separately recorded — UNKNOWN).
- **Outfits / attires:** shorts + g-string + tank wardrobe (separate meshes); shoes as separate L/R meshes.
- **Accessories:** a piercing mesh (4,522 v).
- **Makeup:** UNKNOWN beyond the shared base's lip morphs. **Tattoos:** none recorded.
- **Skins / textures:** 94/95 images packed — effectively complete.

## 3. Doesn't have — plus one recorded defect
- ⚠️ **MASK modifier defect:** her body modifier stack contains a **MASK modifier** — this is the finger-hiding issue her page warns about, located in the file at intake. It is a mask vertex-group issue, fixable at harvest time (mask vertex-group review), **not** a base problem. Left untouched at intake by rule.
- No simulation physics.
- No team assignment yet.

## 4. Can be added (from what we hold)
- **Fix queued:** the MASK modifier review/fix at harvest time (named in the intake open items).
- **Attire system:** `league/data/attires/vicki.json` — 2 attire sets registered (originals + team reskins); kit set follows team assignment.
- **Animations:** CMU batches via the universal retarget system; UAL1 battle set.
- **Donor features (additive, physique-locked):** physics standard from Roku (gifdoozer) BoneDynamics; her shared base is the library's best viseme/preset donor.
- **Components:** SY 200 G8 in hand — repo component library not yet landed, PROVISIONAL.

## 5. Spectrum filing
- **Lane:** slim athletic · **Ethnicity presentation:** not determinable (clay render) — `SPECTRUM_FILING.md`. Bare default YES (intake).
