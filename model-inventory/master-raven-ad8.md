# Master Raven (AD-8 retail port) — model inventory

Evidence basis: file-level inspection 2026-12-08 (`D0_CHECKS.md`), attire data `league/data/attires/master_raven.json` (data-only, ND). **This entry is the AD-8 Tekken 7 retail port. The Shinteo G8F version is a different model with its own entry (`master-raven-shinteo.md`) and supersedes this port as the league build.**

## 1. Identity
- **Name:** Master Raven (Tekken 7)
- **Maker / source:** AD-8 Renders · Open3DLab project 267c45d4-2125-40fc-b3f2-90f2251f859d (`Tekken_7_Master_Raven_Blender_Model_Ported_by_AD-8_Renders.zip` → `T7 Master Raven ARP rig.blend` (inspected) + `T7 Master Raven No rig.blend` + full T7 texture set)
- **Licence:** ⚠️ **CC BY-NC-ND 4.0 — ND: SHIP-BLOCKED** without the maker's permission (same status as Menat and the Rokus)
- **Base family:** retail game model port (Tekken 7), Auto Rig Pro build
- **State:** in repo (`binaries-pieces/master-raven`) — filed Florida Fighters slot 6 in the D0 record (superseded by the Shinteo version for the league build)

## 2. Comes with (file evidence)
- **Body:** game-style split parts (Head / Eyes / Teeth / Lip / Inner Mouth separate; skin carried on the outfit meshes' skin material slots). Outfits swap cleanly, but **there is no nude body mesh** — under the outfits is the retail game body.
- **Rig:** fully rigged — Auto Rig Pro rig, 595 bones (+ original game armature 260 bones; hair armatures 6–11 bones each). Not a statue.
- **Shape keys / morphs:** none recorded for anatomy; full count UNKNOWN.
- **FACS / expressions:** not recorded — UNKNOWN.
- **Physics in file:** none recorded.
- **Hair:** 6+ hair variants.
- **Outfits / attires (4 fully separate object sets):** Main, Suit, Futuristic, and Bikini (bra/lower/sandals/necklaces).
- **Accessories:** 4 glasses sets; bikini-set necklaces/sandals.
- **Makeup:** UNKNOWN. **Tattoos:** none recorded.
- **Skins / textures:** full T7 texture set landed with the file.

## 3. Doesn't have
- **No nude body mesh and no genital geometry or morphs anywhere** — fails the league nude-capability point as-is; gens component build required (class B).
- Ship rights — ND licence (above).
- ⚠️ The D0 render on file (`d0-master-raven.png`) is broken (a lone upside-down head) per the spectrum-filing audit — not usable as evidence; re-run owed.

## 4. Can be added (from what we hold)
- **Superseded:** the league build for this character is the Shinteo G8F version (`master-raven-shinteo.md`), which passes the bare-base leg and carries no ND clause. This port remains in the repo as the retail reference.
- **Attire system:** `league/data/attires/master_raven.json` — 7 attire sets registered, **data-only flagged** (ND).
- **Animations:** CMU batches via the universal retarget system; UAL1 battle set.
- **Gens build (if this port were ever used):** class-B graft, PROVISIONAL pending the repo component library; cleanest graft source by licence is Yennefer's CC0 genital system.

## 5. Spectrum filing
- **Lane:** mid athletic · **Ethnicity presentation:** Black — `SPECTRUM_FILING.md`, picture-judged. PARTIAL (file) — no nude body, ND ship-blocked.
