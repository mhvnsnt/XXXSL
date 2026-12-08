# Tsukushi — model inventory

Evidence basis: listing/maker-level check 2026-12-07 (`D0_CHECKS.md`) + repo manifest `models_source_library/manifests/tsukushi.json`. ⚠️ **Evidence level: her .blend is on the boss's disk, not on this machine** — the object-level inspection has not been run on her (named below). Everything marked "listing/maker evidence" is one grade below the file-level entries in this inventory.

## 1. Identity
- **Name:** Tsukushi (Gen 1)
- **Maker / source:** Mustard · listing https://www.mustard3d.eu/models/tsukushi/ (v1a, Status: Public); download via SmutBase project 73ff77d2-abcc-48a1-9ee5-f418a44ac19d, "free download, no login needed" per the maker's page
- **Licence:** not recorded — UNKNOWN
- **Base family:** Mustard Gen 1 Blender build (MustardUI)
- **State:** file on the boss's disk (`Tsukushi_model.blend`, 722,289,412 B, per repo manifest; textures complete per COMPLETENESS_AUDIT, no gaps recorded; readiness READY in the manifest) — **signed, Beach Queens slot 1** (boss conditional YES 2026-12-07; D0 PASS at listing/maker-standard level)

## 2. Comes with (listing/maker evidence)
- **Body + anatomy:** bare body base with **dedicated bones for the genitals** (her listing's own feature list) — genital bones exist to drive genital geometry on the bare body. Maker standard, documented in this project's own records: Mustard's builds carry modeled, openable genitals (MustardUI genital controls documented on his models' pages; his Gen 1 line's feature list includes the nude body). MustardUI itself supports outfit switching over a persistent body (mix parts from different outfits, automatic mask + armature-layer switching). **D0 verdict: PASS at listing/maker level; mesh-level confirmation still owed (§3).**
- **Rig:** MustardUI rig (manifest: "Blender original — maker rig (MustardUI/Rigify-class), shape keys from source"); genital bones per the listing. Bone count UNKNOWN.
- **Shape keys / morphs:** present per the manifest (maker rig, shape keys from source); inventory UNKNOWN until the file is opened here.
- **FACS / expressions:** UNKNOWN at this evidence level.
- **Physics in file:** UNKNOWN.
- **Hair:** "Original rigged hair" — its own separate piece (listing).
- **Outfits / attires:** "Original outfit" (the patterned bikini in the maker's hero render) + "Additional outfits (with different textures and customization options)", switchable via the **MustardUI outfit selector** ("Dedicated UI with outfit selector and materials/mesh properties").
- **Accessories:** UNKNOWN beyond the outfit sets.
- **Makeup:** materials/mesh properties via MustardUI; itemized options UNKNOWN. **Tattoos:** UNKNOWN.
- **Skins / textures:** complete per COMPLETENESS_AUDIT (manifest).

## 3. Doesn't have (at this evidence level)
- A file-level inspection on this machine — **the one named step that settles everything above:** open `Tsukushi_model.blend` (boss's disk copy, or a fresh pull inside the signed-in SmutBase run) and run the standard layer dump: hide all outfit collections via MustardUI, render the bare body front, list the object inventory. Expected result per the evidence: complete nude body, outfits as separate objects. If that dump showed fused clothing or no nude base, her PASS would flip to FAIL and the slot would reopen.
- No attire-system JSON in the attire index as of this inventory — wiring owed.

## 4. Can be added (from what we hold)
- **Attire system:** registration owed (above). MustardUI supports outfit import, so league kits can be fitted as further layers; Beach Queens kit set in `kits-logos/beach-queens/`.
- **Animations:** CMU batches via the universal retarget system; UAL1 battle set.
- **Donor features (additive, physique-locked):** the standard donor pool (expressions Valentina/Roku; physics Roku BoneDynamics standard) once her file is inspected and her own sets are inventoried.
- **Components:** component library not yet landed in repo — PROVISIONAL.

## 5. Spectrum filing
- **Lane:** slim petite · short · **Ethnicity presentation:** East Asian — `SPECTRUM_FILING.md`, picture-judged (maker's hero render). PASS (listing/maker level; mesh confirm owed).
