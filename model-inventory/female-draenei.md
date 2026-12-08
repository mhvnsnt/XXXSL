# Female Draenei — model inventory

Evidence basis: file-level inspection 2026-12-08 (`D0_CHECKS.md`) — downloaded via the cloud-browser re-pull, SHA-256 re-hashed from the saved bytes on this machine (exact match with the listing checksum), inspected headless in Blender 4.2.9. D0 default render: `~/workspace/xxxsl-review/signings2/d0-draenei.png`.

## 1. Identity
- **Name:** Female Draenei (World of Warcraft)
- **Maker / source:** Mustard, "[World of Warcraft] Female Draenei" (Gen 1) v7 · SmutBase project e28f008c-192f-4e74-afbe-aab49b5667a3 (`female_draenei_v7.blend`, 305,856,824 B + companion `rig_tools.zip`, the Mustard rig-tools addon)
- **Licence:** ⚠️ **CC BY-NC-ND 4.0 — ND FLAG**: wires and plays locally, **ship-blocked pending maker permission** (same status as Menat and the Rokus)
- **Base family:** custom Mustard build (Blender, Auto-Rig Pro-style control rig)
- **State:** in repo (`binaries-pieces/female-draenei` + manifest) — **Sleepy Hollow Mythics**, monster-girl lane (boss pick 2026-12-08)

## 2. Comes with (file evidence)
- **Body + anatomy:** **the file contains no clothing meshes at all — the bodies are bare by construction.** Main body mesh `Female Draenei` (19,593 v / 39,150 polys) carries a dedicated **`DraeneiF_Gens` material slot with 2,530 polys of genital geometry** and **59 shape keys**, ~19 of them genital/anatomy keys (PussyOpenL, PussyOpenWideL, PussyA1/A2, PussyB1L/B2L, PussyC1L/C2L, PussyD1/D2, PussyDown/Up/In, AnusOpen/Down/Up/In, LabMinoraSml, LabMinoraOff), plus NipplesOff/Small, Breast1–5, body morphs (Waist/Hips/Pelvis/Butt/Pregnant/Bulge) and a facial set (lids, brows, cheeks, smile/sad/kiss, mouth). **D0 bare: PASS, complete (file level).**
- **Variants in the same file:** standard body (59 keys); a Futa body variant (66 keys, own Futa/Glans slots — the variant left visible in the saved file state; not the league build); a full **Lightforged** skin-variant body (56 keys, own `LightforgedF_Gens` slot) + its Futa variant (64 keys); a Gold Skin overlay mesh; separate Eye L/R meshes.
- **Rig:** main armature `Female Draenei_rig`, **634 bones** (ARP-style control rig, IK/FK, tail bones, dedicated breast bones `c_breast_01/02.l/r`); anatomy is shape-key driven (no genital bones — Mustard's standard). Plus a 31-bone bend-helper armature and three hair armatures.
- **Shape keys / morphs:** 59 on the league (standard) body — anatomy + body morphs + facial set, itemized above.
- **FACS / expressions:** facial key set in the 59 (lids, brows, cheeks, smile/sad/kiss, mouth).
- **Physics in file:** dedicated breast bones in the rig; no simulation data recorded beyond that.
- **Hair:** `Draenei Hair` on its own 60-bone armature + two Lightforged hair variants.
- **Outfits / attires:** **none** — no clothing meshes in the file at all. All attire comes from the attire system (§4).
- **Accessories:** Horse Shoes and Lightforged Rune 1–5 as separate small meshes.
- **Makeup:** UNKNOWN. **Tattoos:** Lightforged runes are separate meshes (above), not skin tattoos.
- **Skins / textures:** standard + Lightforged skin-variant bodies + Gold Skin overlay mesh in-file.

## 3. Doesn't have
- Any clothing/attire in the file (bare by construction — attire is 100% system-supplied).
- Ship rights — ND licence (above).
- No attire-system JSON yet (attire lane index has no female-draenei entry as of this inventory) — wiring owed.
- No genital bones (anatomy is shape-key driven — a design fact, not a defect).

## 4. Can be added (from what we hold)
- **Attire system:** registration owed (above); Mythics kit set in `kits-logos/sleepy-hollow-mythics/` ready for her reskins; per-body fitting rules apply (her body is a non-human monster-girl build — landmark/segment fitting, never uniform scale).
- **Animations:** CMU batches via the universal retarget system (batch 1 complete; batch 2 landing); UAL1 battle set. Her rig carries tail bones the human sets don't use.
- **Donor features (additive, physique-locked):** physics settings from the Roku (gifdoozer) BoneDynamics standard for her breast-bone chains. ⚠️ Provenance rule: her own features are ND-flagged and never silently spread.
- **Components:** component library not yet landed in repo — PROVISIONAL.

## 5. Spectrum filing
- **Lane:** monster-girl, mid curvy · **Ethnicity presentation:** pale/white Lightforged-style, horns/hooves — `SPECTRUM_FILING.md` (filed from the maker's render; the file-level check above now supersedes the filing's "file check on landing" note). **PASS (file-confirmed)** — proven bare with anatomy; ND ship-block.
