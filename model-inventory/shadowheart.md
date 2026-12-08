# Shadowheart — model inventory

Evidence basis: file-level inspection 2026-12-08 (`D0_CHECKS.md`, priority check). ⚠️ Version note: the free SmutBase file is **Alpha 5**; the maker's latest (Gen 4 **Alpha 7**) is Patreon-gated. The companion "Textures - Alpha 2 and 3" file (453.85 MB) was not downloaded — owed for landing completeness only, not needed for the anatomy verdict.

## 1. Identity
- **Name:** Shadowheart (Baldur's Gate 3)
- **Maker / source:** Mustard · SmutBase project 93fd304a-56bb-486e-b050-8575bf7ce6bc, "[Baldur's Gate 3] Shadowheart", file entry "Model - Alpha 5" (`Shadowheart_model.blend`, SHA-256 verified against the listing's own published hash; size matches the repo manifest's boss-disk copy byte for byte)
- **Licence:** not recorded in the inspection evidence — UNKNOWN (no ND flag recorded)
- **Base family:** Genesis 9-based body, Mustard Blender build (MHX/GZM widget rig)
- **State:** in repo (`binaries-pieces/shadowheart`, commit `4cc7e7b`) — proposed for **Salem Witches slot 1**; repo count moved 19 → 20 of 289 at her landing

## 2. Comes with (file evidence)
- **Body + anatomy:** one `Shadowheart Body` mesh (42,062 v) with material slots Fingernails / Legs / Mouth Cavity / Arms / Head / Body / **Shadowheart Genitals** — a complete body with a dedicated genital material zone. **Anatomy CONFIRMED, modeled in the body mesh** (key set below). **D0 bare: PASS (file level).** Nothing fused.
- **Rig:** `Shadowheart` armature, 516 bones (MHX/GZM widget rig set + a full face-controller hierarchy of 80+ control objects); physics collection with body collision cage.
- **Shape keys / morphs:** **747 shape keys, 66 of them genital**: the full GP set — `GP_Vagina_Open1`–`Open5` (each with Squeeze / Stretch / Lower / FW variants), `GPV_Vagina_Open_LabiaFrontWiden_L/R`, `GP_VaginaProlapse_CervixOpening1–4`, `GP_Anus_Open1–3`, `GP_UrethraOpen2–4` + the `GP_UrethralOpening_*` set (Widen / Bump / Close / Deep / Puffy), `body_bs_HipGenitalBulge`. The same key set is mirrored on the physics collision cage.
- **FACS / expressions:** face-controller hierarchy (80+ control objects) in-file; itemized FACS key count UNKNOWN beyond the 747 total.
- **Physics in file:** physics collection with body collision cage (key set mirrored onto it).
- **Hair:** hair in its own collection.
- **Outfits / attires (all separate objects, own collections):** **BG Camp Outfit** (Pants, Shirt, Shoes), **BG Underwear** (Bra, Panties), **Lingerie** (Bra, Panties), **Extras** (Heels, Stockings A, Stockings B).
- **Accessories:** heels, stockings ×2 — itemized above.
- **Makeup:** UNKNOWN. **Tattoos:** none recorded.
- **Skins / textures:** ⚠️ the 453.85 MB companion textures file is **not yet downloaded** (owed for landing completeness).

## 3. Doesn't have
- The companion textures file in hand (above).
- Alpha 7 (latest) — Patreon-gated; the league file is Alpha 5.
- No attire-system JSON yet (the attire lane's index has no shadowheart entry as of this inventory) — wiring owed.

## 4. Can be added (from what we hold)
- **Attire system:** registration owed (above); Salem Witches kit set exists in `kits-logos/salem-witches/` ready for her reskins.
- **Animations:** CMU batches via the universal retarget system (batch 1 complete; batch 2 landing); UAL1 battle set.
- **Donor value:** her 747-key set with the full GP genital system makes her an anatomy/dial donor candidate under the harvest standard (alongside Yennefer CC0 and Roku gifdoozer ND-flagged).
- **Donor features (additive, physique-locked):** physics settings from the Roku (gifdoozer) BoneDynamics standard to drive her collision cage.
- **Components:** component library not yet landed in repo — PROVISIONAL.

## 5. Spectrum filing
- **Lane:** slim athletic · **Ethnicity presentation:** white/European — `SPECTRUM_FILING.md`, picture-judged. PASS (file) — bare + anatomy confirmed.
