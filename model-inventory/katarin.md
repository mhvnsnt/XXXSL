# Katarin — model inventory

Evidence basis: file-level inspection 2026-12-08 (`D0_CHECKS.md`), attire data `league/data/attires/katarin.json`, component pilot record (`~/workspace/xxxsl-wiring/component-pilot/pilot_result.json`).

## 1. Identity
- **Name:** Katarin (Tzarina Katarin, Total War: Warhammer)
- **Maker / source:** Eteeming (listing maker; registry says Keoming — same person per the browser pass) · SmutBase project b454e4e6-07df-41f9-bc26-4a6b9afa3232, "Tzarina Katarin - Total War" (`Katarin-Full.zip` → `Katarin.blend` + texture tree)
- **Licence:** not recorded in the inspection evidence — UNKNOWN
- **Base family:** Genesis 8 Female base (the body mesh is named `Morrigan` in-file — the maker's shared G8F base)
- **State:** in repo (`binaries-pieces/katarin`) — boss signed her 2026-12-08 ("Katarin IN"); filed as bench depth, no team in attire data yet.

## 2. Comes with (file evidence)
- **Body + anatomy:** body mesh (19,573 v) with Torso/Legs/Arms **and new_gens_V8 Genitalia material slots**, plus the full genital morph set (PBMGensSize/Close/Position/PullOut, PBMAnusStyle01–03, Vag/Anus Gape set, labia/clitoral controls). **D0 bare: PASS (file level).**
- **Rig:** `Katarin-Arm`, 308 bones.
- **Shape keys / morphs:** full face FACS + viseme keys, CurvyBody / Gen8F body-shape keys, a ButtJiggle key set, plus the genital set above.
- **FACS / expressions:** full FACS + visemes recorded (counts not itemized — UNKNOWN beyond presence).
- **Physics in file:** key-baked jiggle only (ButtJiggle keys); no simulation recorded.
- **Hair:** hair separate.
- **Outfits / attires (2 outfits, separate objects):**
  1. **Ice Outfit**: Ice_Armor, Dress, Collar, Crown, High Crown, boots fluff
  2. **Sexy Outfit**: Top, Pants, arm sleeves, Necklace
- **Accessories:** Crown, High Crown, Collar, Necklace.
- **Makeup:** UNKNOWN. **Tattoos:** none recorded.
- **Skins / textures:** texture tree landed with the file.

## 3. Doesn't have
- No simulation physics (jiggle is key-baked).
- No team assignment yet in attire data.

## 4. Can be added (from what we hold)
- **Component pilot girl:** she is the pilot for the component system — the SY-class additive dial transfer was proven on her file: 271/271 original keys preserved, 765 additive deltas applied, no mismatches (pilot record above). Her file at `~/workspace/xxxsl-acquisition/components/pilot/katarin_components_pilot.blend`.
- **Attire system:** `league/data/attires/katarin.json` — 2 attire sets registered (originals + team reskins); kit set follows her team assignment (`kits-logos/` covers all 13 teams).
- **Animations:** CMU batches via the universal retarget system (batch 1 complete; batch 2 landing); UAL1 battle set.
- **Donor features (additive, physique-locked):** physics standard from Roku (gifdoozer) BoneDynamics; expression donors Valentina (207 FACS) / Roku (205).
- **Components:** SY 200 G8 morph set in hand (G8F dials) at `~/workspace/xxxsl-acquisition/components/sy200-g8/`; repo component library not yet landed — PROVISIONAL.

## 5. Spectrum filing
- **Lane:** VISUAL UNVERIFIED for build (render sheet would not render in the filing audit — `SPECTRUM_FILING.md` §2; the file data records CurvyBody keys, which is file data, not a visual label). Bare status PASS (file).
