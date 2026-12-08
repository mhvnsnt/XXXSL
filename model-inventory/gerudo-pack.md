# Gerudo pack (5 girls) — model inventory

Evidence basis: file-level inspection 2026-12-08 (`D0_CHECKS.md`), attire data `league/data/attires/gerudo_1.json` … `gerudo_5.json`. One file covers all five girls in the pack; per-girl differences beyond body/rig copies are not distinguished in the file.

## 1. Identity
- **Names:** 5 girls in collections named only `gerudo 1` … `gerudo 5` in-file. The project adoption labels **Savera = Gerudo Lady 1** and **Tamira = Gerudo Lady 2** map to gerudo 1 and gerudo 2 by adoption record only — **the maker never named them in the file**; any of the five could carry either name.
- **Maker / source:** deadvnytri · Open3DLab project 3044ff80-c967-4bbc-b64f-6864eba79843, "Gerudo Girls Pack - Ocarina of Time Remake" (`Gerudo_pack_JTFrLZu.blend`)
- **Licence:** **CC0** — clean to ship
- **Base family:** custom builds (Blender), one body + rig copy per girl
- **State:** in repo (`binaries-pieces/gerudo-pack`) — Mythics adoption batch (attire data: Sleepy Hollow Mythics, gerudo_1–5)

## 2. Comes with (file evidence, per girl)
- **Body:** complete `Skin_Body` mesh (9,543–14,374 v); every garment a separate object — hiding clothing leaves a complete body. **Bare: YES. Nude-detailed: NO** (see §3).
- **Rig:** fully rigged ×5 — each girl has her own armature (179–224 bones) plus a full rig copy (688–733 bones). Not statues.
- **Shape keys / morphs:** **zero shape keys** on the bodies.
- **FACS / expressions:** none recorded (no keys) — effectively absent.
- **Physics in file:** none recorded.
- **Hair:** hair systems as separate objects.
- **Outfits / attires (per girl, separate objects):** Pants_Bf trousers, FaceVeil + chain, Arm_Gaiter cloth wraps, Arm_Armor, ArmRing jewelry, SeeThrough tops, swords.
- **Accessories:** face veil + chain, arm rings, swords.
- **Makeup:** UNKNOWN. **Tattoos:** none recorded.
- **Skins / textures:** landed with the file; per-girl texture detail UNKNOWN beyond the pack inventory.

## 3. Doesn't have (the pack's defining gap)
- **No genital anatomy anywhere in the file** — no genital material slot, no genital geometry, zero shape keys. Underneath the clothes is a smooth, un-detailed body. League class **B**: playable after a **gens component build**; as-is they meet the bikini/swimsuit standard only. **CONDITIONAL verdict: layers + rigs PASS, nude-anatomy FAIL.**
- No morphs or expressions of any kind.
- No shipped physics.
- ⚠️ The D0 render on file (`d0-gerudo.png`) is broken (disassembled parts) per the spectrum-filing audit — not usable as body evidence; re-run owed.

## 4. Can be added (from what we hold)
- **Gens component build (the named fix):** the class-B gens graft — component library not yet landed in repo, so the graft source is PROVISIONAL; the in-library anatomy donors with complete genital systems are Yennefer (383 keys incl. full genital system, **CC0** — cleanest licence for a graft source), Shadowheart (747 keys, 66 genital) and Roku (gifdoozer) (122 anatomy keys, ND-flagged — provenance rule bars silent spread of ND features).
- **Attire system:** `league/data/attires/gerudo_1.json` … `gerudo_5.json` — 1 attire set each registered (originals + team reskins); Mythics kit set in `kits-logos/sleepy-hollow-mythics/`.
- **Animations:** CMU batches via the universal retarget system (batch 1 complete; batch 2 landing); UAL1 battle set.
- **Donor features (additive, physique-locked):** expressions + dials from the G8F-class donors do not map directly onto these custom bases; harvest-standard delta mapping applies. Physics standard: Roku (gifdoozer) BoneDynamics.

## 5. Spectrum filing
- **Lane:** slim athletic (pack-level; individuals share body type in the picture) · **Ethnicity presentation:** tan skin, red hair (fantasy Gerudo) — `SPECTRUM_FILING.md`, picture-judged. CONDITIONAL class B, CC0.
