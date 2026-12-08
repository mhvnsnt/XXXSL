# Lilith (Vana3D, Diablo IV v2.0) — model inventory

Evidence basis: file-level inspection 2026-12-08 (`D0_CHECKS.md`), attire data `league/data/attires/lilith.json`. **Identity note:** she is the Vana3D alternative the boss was shown — she is **not** the registry's pinned Lilith (that entry's URL was wrong; the registry Lilith/Urgarulga entry and the SmutBase Batch D "Lilith REWORK" are separate records).

## 1. Identity
- **Name:** Lilith (Diablo IV)
- **Maker / source:** Vana3D · SmutBase project b7d254c8-4704-4a3d-a103-4287a9ad4c63, "Lilith (Diablo 4) v2.0" (`Lilith_V2.0.blend` + `textures_v2.0` zip, 57 UDIM texture files)
- **Licence:** **CC BY 4.0** (per listing)
- **Base family:** custom build (Blender, MHX-style rig). The package's alternate `Lilith_Body_Futa` mesh carries a Dick material — that is not female anatomy and not the league build; the Fem body is documented here.
- **State:** in repo (`binaries-pieces/lilith` + `binaries-pieces/lilith-textures`) — HellHounds pick-list alternative (roster record: Lilith (Diablo 4 v2.0), The HellHounds, IN FLIGHT → landed)

## 2. Comes with (file evidence)
- **Body:** complete `Lilith_Body_Fem` (24,339 v) under a fully separate outfit. **Bare: YES. Nude-detailed: NO** (see §3).
- **Rig:** `Lilith_RIG`, 697 bones (MHX-style, GZM widget set). Not a statue.
- **Shape keys / morphs:** face FACS, breast JCMs, and Thin_Shape / Top_Squish_THICC body keys. No genital keys (see §3).
- **FACS / expressions:** face FACS present (itemized count UNKNOWN).
- **Physics in file:** none recorded (breast movement is JCM keys, not simulation).
- **Hair:** not separately itemized in the inspection — UNKNOWN.
- **Outfits / attires:** outfit fully separate objects in the `Clothes` collection: Lilith_Corset, Lilith_Gown, Lilith_Loincloth, Lilith_Top, Lilith_Sleeves, Lilith_Shoulderpads, Lilith_Veil_Head, Lilith_Veil_Shoulders — plus Wings, Tail and Spine as separate meshes over the body.
- **Accessories:** veil pieces, shoulderpads — itemized above; wings/tail/spine are body-adjacent separate meshes.
- **Makeup:** UNKNOWN. **Tattoos:** none recorded.
- **Skins / textures:** 57 UDIM texture files landed (`binaries-pieces/lilith-textures`).

## 3. Doesn't have
- **No genital anatomy on the Fem body** — no genital material slot, no genital shape keys, no gens object; underneath is smooth. Same maker as Marisa, whose Fem body *does* carry VaginaOpen/AnusOpen keys, so the omission is real, not a maker habit. League class **B**: playable after a gens component build; as-is, bikini-standard only. **Verdict: layers + rig PASS, nude-anatomy FAIL on the Fem body as downloaded.**
- No shipped physics.
- ⚠️ Her D0 render on file (`d0-lilith.png`) would not render in the spectrum-filing audit — build filing rests on the group picture, not that render.

## 4. Can be added (from what we hold)
- **Gens component build (the named fix):** class-B graft — repo component library not yet landed, PROVISIONAL. Cleanest in-library anatomy donor by licence: Yennefer's CC0 full genital system (383 keys); also Shadowheart (747 keys, 66 genital) and the G8F DAZ gens set carried in-file by Katarin/Menat.
- **Attire system:** `league/data/attires/lilith.json` — 1 attire set registered (originals + team reskins); HellHounds kit set in `kits-logos/hellhounds/`.
- **Animations:** CMU batches via the universal retarget system (batch 1 complete; batch 2 landing); UAL1 battle set.
- **Donor features (additive, physique-locked):** physics standard from Roku (gifdoozer) BoneDynamics; expression depth from Valentina/Roku donors if her FACS set proves thin at wiring.
- **Components:** component library not yet landed in repo — PROVISIONAL.

## 5. Spectrum filing
- **Lane:** VISUAL UNVERIFIED for build (head/shoulders close-up only on file — `SPECTRUM_FILING.md` §2); demon/succubus type (horns, wings, tail in-file). CONDITIONAL class B — bare body yes, smooth underneath, gens owed. CC BY.
