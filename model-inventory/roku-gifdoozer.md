# Roku (gifdoozer) — model inventory

Evidence basis: intake inspection 2026-12-06 (`INTAKE_INSPECTION.md`, Tier **S** — donor crown), attire data `league/data/attires/roku.json` (**data-only**, ND). Inspection note: the unpacked file is 1.24 GB; data comes from a library-load inspection (all data blocks read, no scene evaluation) after full scene loads OOM-killed the cell twice.

## 1. Identity
- **Name:** Roku (gifdoozer version)
- **Maker / source:** gifdoozer · SmutBase (`roku-gifdoozer.blend`, 662,500,365 B; SHA-256 matched; unpacked copy 1,238,262,865 B) + the author's GIF (downloaded before expiry, studied in the intake GIF study)
- **Licence:** ⚠️ **CC BY-NC-ND — ND: SHIP-BLOCKED** without maker permission (same class as Menat, Master Raven AD-8, Female Draenei)
- **Base family:** Genesis 9-based, MHX-derived custom rig
- **State:** in repo (intake) — team assignment open (Roku team assignment is an owed boss call per the project record)

## 2. Comes with (file evidence)
- **Body + anatomy:** G9-based complete body ("Roku Mesh.002", 37,019 v) with the full GP/GPV anatomy dial set (122 genital/anatomy keys). **Bare default: YES (intake-verified).** Outfit and accessories separate; accessories (choker, earrings, heels, piercings, thigh/wrist pieces) ride SURFACE_DEFORM so they track body dials.
- **Rig:** MHX-derived custom "Roku" armature, **600 bones** (70 face-ish), 667 pose constraints (IK, damped/locked track, stretch-to…) + separate braid armatures (44 ×2) and front-hair armature (31). **Best rig in the library** (intake donor nomination).
- **Shape keys / morphs:** **1,239 in file — the largest dial set in the library.** Body carries **1,144**: breasts 172 · genital/anatomy 122 · mouth/lips 91 · thighs/legs 79 · JCM correctives 74 · face morphs 64 · eyes/lids 44 · neck 28 · shoulders 17 · arms 15 · glutes 12 · hips 8 · waist 4 — **the only model covering every MORPH_STANDARD part category**. G9 tear-line mesh with 55 keys.
- **FACS / expressions:** **205 FACS keys** + bone face rig (joint-best with Valentina's 207).
- **Physics in file:** ✅ **real shipped physics — the only one in the intake set:** **BoneDynamics** damped-spring constraints on the hair/braid chains + 2 CLOTH-modifier meshes. **Best physics in the library, unopposed** (intake donor nomination).
- **Animations in file:** 12 actions ship (Roku_bodyAction ×4, SPIKE.005Action ×7, rigAction); frame ranges read [0,0] in the library-load pass, so lengths are unverified; the 1 s GIF loop studied at intake is consistent with this file's Roku_bodyAction material.
- **Hair:** braid chains (own armatures, physics-driven) + front-hair armature.
- **Outfits / attires:** the biggest wardrobe of the intake set (per the wiring record): bikini, bunny corset + ears, sailor top + skirt, shibari set, pants sets — all separate outfit meshes over the bare body, with cloth physics on top.
- **Accessories:** choker, earrings, heels, piercings, thigh/wrist pieces (SURFACE_DEFORM, above).
- **Makeup:** UNKNOWN (not itemized at intake). **Tattoos:** none recorded.
- **Skins / textures:** 79/80 images packed — effectively complete.

## 3. Doesn't have
- Ship rights — ND licence (above).
- A team assignment yet.
- Live-sim verification of her physics (data-block inspection only — a full scene load on a bigger cell is the named open item if a live BoneDynamics sim check is wanted).

## 4. Can be added (from what we hold)
- **Attire system:** `league/data/attires/roku.json` — 1 attire set registered, **data-only flagged** (ND). Per the boss's 2026-12-08 reskin rule, her own wardrobe pieces are first-class bases: originals kept exactly as authored + reskinned team versions of the same fitted pieces.
- **Animations:** CMU batches via the universal retarget system; UAL1 battle set; her own 12 shipped actions.
- **Donor value (she IS the standard):** best rig (600 bones), best body dials (1,144 keys, every category), best physics (BoneDynamics + cloth) — the donor crown per the intake nominations and `FEATURE_HARVEST_STANDARD.md`. ⚠️ Provenance rule: ND features never silently spread — transfers from her carry her licence flag in the recipient's ledger.
- **Components:** component library not yet landed in repo — PROVISIONAL.

## 5. Spectrum filing
- **Lane:** VISUAL UNVERIFIED for build (preview is a scene close-up, no full body visible; monster-girl type — oni horns — IS visible) — `SPECTRUM_FILING.md` §2. Bare default YES (intake, file). Tier S donor crown; ND ship-blocked.
