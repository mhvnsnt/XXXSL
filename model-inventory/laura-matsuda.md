# Laura Matsuda — model inventory

Evidence basis: file-level inspection 2026-12-08 (`D0_CHECKS.md`) — recorded as the strongest build in the 12-girl batch. Attire data `league/data/attires/laura.json`.

## 1. Identity
- **Name:** Laura Matsuda (Street Fighter)
- **Maker / source:** Darber · SmutBase project c8eba649-c940-449a-838a-15d41cebbb67, "Laura - Street Fighter" (`SFV_LAURA_BIKINI1.blend`)
- **Licence:** not recorded in the inspection evidence — UNKNOWN
- **Base family:** custom build (Blender)
- **State:** in repo (`binaries-pieces/laura`) — **Florida Fighters slot 3** per D0/attire records. ⚠️ Record conflict: `league/data/roster.json` lists her on Atlanta Alphas — the two records disagree; wiring lane to reconcile.

## 2. Comes with (file evidence)
- **Body + anatomy:** one `Body` mesh (23,949 v) + separate Head; genital keys `Vagina Shape`, `Vagina Open`, `AnusOpen`. **D0 bare: PASS (file level).** All clothing separate objects.
- **Rig:** `Rig_2.0`, 949 bones (+ metarig 174). ProceduralEye with iris controls; mouth/tongue separate meshes.
- **Shape keys / morphs:** ~40 keys on the body alone, including a real body-type range: Thick legs, Body Size, Body Tone, Pregnant, Bodybuilder Size, Bodybuilder Details, Fitness, Fitness Size, Voluptuous, Voluptuous 2.0, Petite, Mommy, Pear Figure, Heavy, Chubby; full breast set (Size, Implants, Natural, Gone, Areolae/Nipples) and glute set (Hip Size, Glute Width/UpDown/Size).
- **FACS / expressions:** no dedicated FACS count recorded — UNKNOWN (eye controls are procedural, above).
- **Physics in file:** none recorded.
- **Hair:** hair as its own mesh.
- **Outfits / attires (4 outfit collections, all separate objects):**
  1. **Original**: top, pants, socks, bracelet
  2. **Alternative**: top, short, panty, shoes
  3. **Beach/Bikini**: bra ×2, bikini, panty, blouse, beach shoes, earrings, glasses
  4. **Sport**: shirt, anklets, earrings
  Plus socks variants.
- **Accessories:** earrings, glasses, bracelet, anklets — itemized above.
- **Makeup:** UNKNOWN. **Tattoos:** none recorded.
- **Skins / textures:** landed with the file; completeness beyond that UNKNOWN.

## 3. Doesn't have
- No shipped physics recorded.
- No recorded FACS/expression key set (face is rig/procedural-eye driven per the inspection).

## 4. Can be added (from what we hold)
- **Attire system:** `league/data/attires/laura.json` — 6 attire sets registered (originals + team reskins); Florida Fighters kit set in `kits-logos/florida-fighters/`.
- **Animations:** CMU batches via the universal retarget system (batch 1 complete, 114 clips; batch 2 landing incrementally); UAL1 battle set.
- **Donor features (additive, physique-locked):** expressions from Valentina (207 FACS) / Roku (gifdoozer) (205 FACS + best rig/dial donor); physics standard from Roku (gifdoozer) BoneDynamics.
- **Components:** component library not yet landed in repo — PROVISIONAL. Her own in-file body-type morph range makes her a physique-dial donor candidate for custom-base girls (harvest-standard rules apply).

## 5. Spectrum filing
- **Lane:** thick athletic · **Ethnicity presentation:** Latina (Brazilian, tan skin) — `SPECTRUM_FILING.md`, picture-judged.
