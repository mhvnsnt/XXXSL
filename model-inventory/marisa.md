# Marisa — model inventory

Evidence basis: file-level inspection 2026-12-08 (`D0_CHECKS.md`), attire data `league/data/attires/marisa.json`.

## 1. Identity
- **Name:** Marisa (Street Fighter 6)
- **Maker / source:** Vana3D · SmutBase project 34a90aa7-5f2b-403f-84a7-760d547df4e7, "Marisa (SF6) v1.0" (`SF6_Marisa_v1.0.blend` + `textures_pE7zcYu.rar`)
- **Licence:** not recorded in the inspection evidence — UNKNOWN
- **Base family:** custom build (Blender). The package also contains an alternate `0.Body.Futa` body mesh — present in the package, **not** the league build; the Female body is the one documented here.
- **State:** in repo (`binaries-pieces/marisa` + `binaries-pieces/marisa-textures`) — **Florida Fighters slot 4** per D0/attire records. ⚠️ `roster.json` lists her on Atlanta Alphas — records disagree; wiring lane to reconcile.

## 2. Comes with (file evidence)
- **Body + anatomy:** `0.Body.Female` (23,399 v) complete, with `VaginaOpen` and `AnusOpen` shape keys (+ Costume1/Costume2 fit keys). Head/eyes/lashes/mouth are separate meshes. **D0 bare: PASS (file level).**
- **Rig:** `Rig.Body`, 877 bones.
- **Shape keys / morphs:** anatomy keys + costume fit keys above; full count not recorded — UNKNOWN.
- **FACS / expressions:** no dedicated set recorded — UNKNOWN.
- **Physics in file:** none recorded.
- **Hair:** hair ships per-costume (1.Hair, 2.Hair as separate objects).
- **Outfits / attires (2 costumes, fully separate objects):**
  1. **Costume 1**: top, skirt, pants, gloves, footwear, hair
  2. **Costume 2**: jacket, shirt, trousers, scarf, belt, glasses, jewels, mocassini (loafers), hair
- **Accessories:** glasses, jewels, scarf, belt (Costume 2).
- **Makeup:** UNKNOWN. **Tattoos:** none recorded.
- **Skins / textures:** ⚠️ **partial as downloaded** — the texture rar carries only the Marisa_1/FUTA UDIM PNG tiles (33 files, 1.3 GB uncompressed); the ~30 `esf017_*.tga` maps the .blend references (head/cloth/hair/eye albedo, masks, normals) are **not in the download**. Re-pull or the maker's full texture pack is owed.

## 3. Doesn't have
- Complete authored texture set (gap above — geometry, rig and morphs are complete).
- No shipped physics recorded.
- No recorded expression set.

## 4. Can be added (from what we hold)
- **Attire system:** `league/data/attires/marisa.json` — 2 attire sets registered (originals + team reskins); Florida Fighters kit set in `kits-logos/florida-fighters/`.
- **Animations:** CMU batches via the universal retarget system (batch 1 complete; batch 2 landing); UAL1 battle set.
- **Donor features (additive, physique-locked):** expressions from Valentina (207 FACS) / Roku (gifdoozer) (205); physics standard from Roku (gifdoozer) BoneDynamics.
- **Components:** component library not yet landed in repo — PROVISIONAL.

## 5. Spectrum filing
- **Lane:** VISUAL UNVERIFIED for build (her own-file render would not render in the filing audit — `SPECTRUM_FILING.md` §2). Bare status PASS (file) carried from D0 evidence; texture gap flagged.
