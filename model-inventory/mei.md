# Mei — model inventory

Evidence basis: file-level inspection 2026-12-08 (`D0_CHECKS.md`), attire data `league/data/attires/mei.json`. Facts without inspection evidence are marked UNKNOWN.

## 1. Identity
- **Name:** Mei
- **Maker / source:** gorodork · SmutBase project c46e5ac2-fe7f-4e9b-bdd8-e97cd1729743 (`MEI_DEFINITIVE.rar` → `Mei_definitive.blend`)
- **Licence:** not recorded in the inspection evidence — UNKNOWN (no ND flag recorded)
- **Base family:** Genesis 8 Female body in a Rigify Blender build
- **State:** in repo (`binaries-pieces/mei`) — signed, **Cairo Sphinxes slot 1** (boss confirmed 2026-12-08)

## 2. Comes with (file evidence)
- **Body + anatomy:** complete G8F body, one `Body` mesh (15,167 v) with Face / Torso / Legs / Arms / **Genitals** material slots; genital geometry present; separate `Pubic_Hair` mesh. **D0 bare: PASS (file level).** Nothing fused.
- **Rig:** Rigify `Mei_Rig`, 710 bones (+ source metarig 159, Pajamei hair rig 29, handbag rig 3). No baked actions in file.
- **Shape keys / morphs:** 7 + Basis on the body, all anatomy/cleavage keys: `Cleavage`, `Pussy_Open`, `Anus_Open`, `Glutes1_Spread`, `Glutes2_Spread`, `Genesis8Female__SL_Sphincter_Inflate`, `…_Inflate_Out` (mirrored onto nails / pubic hair / teeth / tongue).
- **FACS / expressions:** no dedicated face/expression key set recorded — UNKNOWN beyond the anatomy keys above.
- **Physics in file:** none recorded.
- **Hair:** base Hair mesh; `Pajamei_Hair` variant (own hair rig) in the Pajamas set.
- **Outfits / attires (5 complete sets, all separate objects):**
  1. **Default** (Overwatch parka look): outfit, pants, boots, gloves, belts, neckfur, arms, backpack, glasses, hairpin
  2. **Gym**: top, shorts, socks, gloves (+ weight-bar prop)
  3. **Micro Bikini**: top, bottom, aviator glasses, bracelet, flip-flops, nails
  4. **Pajamas**: shirt, shorts, own hair variant
  5. **Sexy Dress**: dress, panty, shoes, handbag, pearl earrings, pearl necklace, bracelet, glasses, nails
- **Accessories:** glasses (×2 styles), backpack, handbag, pearl jewelry, bracelet — itemized above.
- **Makeup:** UNKNOWN (not recorded). **Tattoos:** none recorded. **Nails:** separate nail meshes in two sets.
- **Skins / textures:** texture set landed with the file (repo `binaries-pieces/mei`); completeness beyond that UNKNOWN.

## 3. Doesn't have
- **No physique morph dials and no alternate body-type meshes** — one body, fixed proportions; the "5 body types" on her costume sheet are the 5 outfits.
- No recorded expression/FACS key set.
- No shipped physics (no cloth/soft-body recorded).

## 4. Can be added (from what we hold)
- **Attire system:** `league/data/attires/mei.json` — 5 attire sets registered (originals + team reskins per the 2026-12-08 reskin rule); Cairo Sphinxes kit set in `kits-logos/cairo-sphinxes/` (home + away, 7 pieces per colourway).
- **Animations:** CMU batch 1 (114 clips, on main) + batch 2 (landing incrementally, see `CMU_BATCH2_REPORT.md`) via the universal retarget system (`ANIMATION_UNIVERSAL_RETARGET_SYSTEM.md`); UAL1 set is the battle-proven clip family (pilot: Lucia Sk1p).
- **Donor features (additive, physique-locked, per `FEATURE_HARVEST_STANDARD.md`):** expression set from Valentina (207 FACS keys, best-in-library) or Roku (gifdoozer) (205); viseme set from the hobossy base; physics standard from Roku (gifdoozer) — BoneDynamics settings, the library's only shipped physics.
- **Components:** component library not yet landed in repo (`components/` + `components.json` pending) — PROVISIONAL. In hand on this machine: SY 200 G8 morph set (G8F dials; pilot-proven additive on Katarin) at `~/workspace/xxxsl-acquisition/components/sy200-g8/`.

## 5. Spectrum filing
- **Lane:** mid curvy · **Ethnicity presentation:** East Asian (from `SPECTRUM_FILING.md`, picture-judged)
