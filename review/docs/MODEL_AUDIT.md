# MODEL AUDIT — PERFECT BASE RULE (2026-12-02)

Audit of everything in `downloads/` under the PERFECT BASE RULE: every model
must be perfect like its source and have EVERYTHING it needs.

Method: every file SHA-256 hashed (duplicates grouped), every unique archive
listed with a 7z/zip/unrar reader — listing only, `downloads/` never modified.
Completeness checked per type:
- Standalone GTA ped = matching `.ydd` (mesh) + `.yft` (skeleton) + `.ymt`
  (setup) + `.ytd` (textures) for the same ped name.
- MP Female component/body/outfit pack = component `.ydd` + `.ytd` sets
  (these ride on the stock `mp_f_freemode_01` skeleton in the game itself,
  so no `.yft` is required unless the pack ships its own physics skeleton).
- Blender model = `.blend` + its textures (packed inside, or the separate
  texture pack present in `downloads/`).

## Result: 46 unique archives (58 files on disk) — ALL 46 COMPLETE

Nothing is missing a model file, a skeleton, a setup file, or a texture set
it needs. Details and honest notes below.

## Standalone GTA peds — COMPLETE

| # | Archive | What's inside | Verdict |
|---|---------|---------------|---------|
| 1 | Ada-Wong-RE2_Ada_V_v1.5.zip | Full sets for `ada` and `adare6` (.ydd/.yft/.ymt/.ytd) | COMPLETE |
| 2 | Beach-01-2026_Beach.7z | `a_f_y_beach_01` full set + props .ydd/.ytd + .yed physics (Summer Brooks) | COMPLETE |
| 3 | Cayo-Perico-Ped-Beach-02_PericoPedHeist_02.7z | `a_f_y_beach_02` full set (Moded) + ready full-nude .ydd/.ytd + stock backup (Coral Reyes) | COMPLETE — render hair defect, fix queued below |
| 4 | EastSA-03-Liz-Special-Physics_Liz.7z | `a_f_y_eastsa_03` full set x2 (modded + original backup) + .yed physics | COMPLETE |
| 5 | GeorginaCheng-Special-Physics_ToSite.7z | `ig_georginacheng` full set + .yed physics | COMPLETE |
| 6 | Harley-Quinn-Injustice-2_Harley_V_v1.1.rar | 3 full sets (harley, harleyb, harleyss) | COMPLETE |
| 7 | Ig-Bride-and-Csb-Bride_Brides.7z | Full sets for `ig_bride` and `csb_bride` + .yed | COMPLETE |
| 8 | Ig-Maryann-Special-Physics_maryann.7z | `ig_maryann` full set + extra component .ydd/.ytd + .yed physics | COMPLETE |
| 9 | Mai-Shiranui-DOA5_Mai_Shiranui_V.rar | 3 full sets (mai, mais, mait) | COMPLETE |
| 10 | Miranda-Cop-and-Ranger_MirandaAndLaw.7z | 3 full sets (`u_f_m_miranda`, `s_f_y_cop_01`, `s_f_y_ranger_01`) | COMPLETE |
| 11 | My-Personal-Bartender_PersonalBartender.7z | `s_f_y_bartender_01` full set x2 (modded + backup) + .yed physics | COMPLETE |
| 12 | New-Bartender-01_New_Bratender01.7z | `s_f_y_bartender_01` full set x2 | COMPLETE |
| 13 | New-Beautiful-Hooker-03_s_f_y_hooker_03.7z | `s_f_y_hooker_03` full set + .yed physics + Menyoo outfit | COMPLETE |
| 14 | New-Maid_maid23122021.7z | `s_f_m_maid_01` full set | COMPLETE |
| 15 | New-Ped-Model-Remesh.7z | `s_f_y_hooker_02` full set x2 (modded + backup) | COMPLETE |
| 16 | New-Stripper-Mesh-Full-Nude_Strpper02.7z | Full sets for `s_f_y_stripper_02` + `csb_stripper_02` (nude/half-nude mesh) | COMPLETE |
| 17 | Ped-Collection-2022-Part-01.7z | 17 full ped sets (business 01/02/03/04, hipster 01/03, scdressy, tennis, vinewood, kerrymcintosh, tonya, fembarber, hooker 01/03, bikerchic, poppymich x2) | COMPLETE — see note A |
| 18 | Peds-Collection-2021.7z | 12 full ped sets (incl. `a_f_y_topless_01`, tourist 01, baywatch, bevhills) + extra .ydd | COMPLETE |
| 19 | PersonalStripperLite.zip | `s_f_y_stripperlite` full set x2 + .yed physics + 7 Menyoo outfits incl. 00Nude01/02 (Lexi Lane) | COMPLETE |
| 20 | SCDressy-Special-Physics_a_f_y_scdressy_01.7z | `a_f_y_scdressy_01` full set + .yed physics | COMPLETE |
| 21 | Sims-4-Custom-Female_Sims_V_Saldin93_v3.0.rar | Full sets for Lana + Samantha, 2 skins each in their .ytd | COMPLETE — see note B |
| 22 | Sophia-Addon-Ped_Sophia.rar | Add-on ped done right: `sophia.yft` + `sophia.ymt` + creaturemetadata + all 12 component types (head/hair/uppr/lowr/…) + FiveM, Singleplayer and StreamedSP dlc.rpf versions | COMPLETE |
| 23 | Spyactress-Special-Jiggle_Xmas_u_f_y_spyactress.7z | `u_f_y_spyactress` full set + Hard/Med/Low jiggle .yed + 5 Menyoo outfits incl. Nude | COMPLETE |
| 24 | Strippers_01-02_2022.zip | 10 full sets: csb_stripper_01/02 + s_f_y_stripper_01/02 in Normal and CSB-Nude variants (Diamond Cole + Ruby Hart) | COMPLETE |
| 25 | Tourist-02-Special-Physics_Tourist_02.7z | `a_f_y_tourist_02` full set x2 + props + .yed physics | COMPLETE |

## MP Female component / body / outfit packs — COMPLETE as designed

These dress or re-body `mp_f_freemode_01`; her skeleton is part of the game,
so a missing `.yft` is correct for this type, not a gap.

| # | Archive | What's inside | Verdict |
|---|---------|---------------|---------|
| 26 | Bikini-Pack-MPFemale_bikinipackMpfemale1.0.zip | 32 component .ydd + 120 .ytd | COMPLETE |
| 27 | Kinky-Bodies-Enhanced_EnhancedModelsFM.zip | FiveM resource: 158 component .ydd + 248 .ytd + .ymt for mp_f/mp_m freemode skins | COMPLETE — see note C |
| 28 | MP-Female-3.0-Thick_NiveaBodyThick_2022.7z | 42 .ydd + 198 .ytd + Menyoo outfits | COMPLETE |
| 29 | MP-Female-Breast-Physics-Butt-Thighs_NivBody_3.8.zip | 26 .ydd + 21 .ytd + its own `mp_f_freemode_01.yft` physics skeleton + backup + .yed | COMPLETE |
| 30 | MP-Female-Fitness-and-Chubby_Body2021B.7z | 23 .ydd + 95 .ytd (Body 2 Athletic + Body 4 Heavy) | COMPLETE |
| 31 | MP-Female-Full-Body-2.02.7z | 171 .ydd + 474 .ytd | COMPLETE |
| 32 | MP-Female-Full-Body-3.0_Body3.0.7z | 105 .ydd + 411 .ytd | COMPLETE |
| 33 | MP-Female-Gym-Legs_gym_legs_and_shapely.7z | 6 .ydd + 64 .ytd | COMPLETE |
| 34 | MP-Female-Legs-Shapely-Leggings-Edition.7z | 3 .ydd + 27 .ytd | COMPLETE |
| 35 | MP-Female-New-Full-Body_Body2021.7z | 14 .ydd + 78 .ytd (Rosa's nude base) | COMPLETE |
| 36 | MP-Female-Thick-3.8-Special-Physics_ThiclNivBody_2024.7z | 24 .ydd + 72 .ytd + 2 .yft + .yed physics | COMPLETE |
| 37 | Momiji-Tops-MPFemale_MomijibIkinitops2.0.zip | 7 .ydd + 18 .ytd tops | COMPLETE |
| 38 | Mp-Male-Gym-Legs_male_gym_legs_and_shapely.7z | 2 .ydd + 9 .ytd (MP **Male** — not league, user's "all these too") | COMPLETE |
| 39 | Realistic-Naked-Body-MPFemale_realnakedbody.zip | 110 .ydd + 117 .ytd — 12 complete bodies + cloth-fit versions | COMPLETE |
| 40 | Realistic-Naked-Body-AddOn_realnakedbody_add-on_1.0.zip | Models are packed inside `mpnaked/dlc.rpf` (valid RPF7, 105 MB, 285 model/texture names verified in the RPF) + 3 Menyoo outfits + readme | COMPLETE — packaged as a DLC RPF, not loose files |
| 41 | Spider-Suit-MP-Female_spider_suit.rar | 1 outfit .ydd + 26 .ytd (Rosa's Spider Suit outfit) | COMPLETE |
| 42 | Velaire-VS-Skin-01_Freebie_1.zip | 1 head texture .ytd (`head_diff_010_a_ara`) + 2 previews | COMPLETE — texture-only by design, see note D |
| 43 | Wonderful-Amanda_Aamanda_2021.7z | Amanda component set (head/hand/uppr/lowr/hair .ydd + .ytd, x64e/patchday3ng layout + Update 1.1) | COMPLETE — rides on stock ig_amanda skeleton by design |

## Blender models (SmutBase) — COMPLETE

| # | File | What's inside | Verdict |
|---|------|---------------|---------|
| 44 | Christie-DOA-Mustard_christie_v1.zip | One file: `christie_v1.blend` with all 90 textures PACKED inside the .blend (confirmed by the successful render — no missing-texture errors) | COMPLETE |
| 45 | Tifa-FFVIIR-Mustard_tifa5_v1_11_0.blend | Blender 5.0 model file (zstd-compressed .blend; opens in Blender 5.0.1, not 4.2.9) | COMPLETE — with #46 |
| 46 | Tifa-Textures_tifa5_textures_v11.zip | 224 texture images in `textures/` — the separate texture pack Tifa's .blend needs. Present, and the render resolved all 33 material images against it | COMPLETE |

## Honest notes (not missing files — read before worrying)

- **Note A — "Part 01":** Ped-Collection-2022 is internally complete (17 full
  peds), but its name says Part 01. If the GTA5-Mods page also offers a
  Part 02, that file is NOT in downloads/. Worth one check of the source
  page; nothing inside Part 01 references or needs it.
- **Note B — Sims pack:** complete as published, but it is 2 base girls
  (Samantha, Lana) with 2 skins each, not 4 separate peds. The user's
  decision stands: build all 4 as separate add-on peds from these files
  (see SIMS_PACK_VERIFIED.md). No extra download is needed for that.
- **Note C — Kinky Bodies:** complete, but packaged as a FiveM resource
  (fxmanifest + stream folder). Using it in single-player is build/conversion
  work, not a missing file.
- **Note D — VS Skin:** a skin texture only — that is the whole product
  (a freebie). It needs the MP Female base, which the league already has
  several times over.
- **Duplicates on disk:** 12 archives exist twice under two names each
  (~542 MB of exact copies, SHA-256 identical): Beach 01 2026, EastSA Liz,
  Thick 3.8 2024, Personal Bartender, Hooker 03, New Ped Remesh
  (= New_Hooker_Ped_02.7z), StripperLite, SCDressy, Sims pack, Spyactress,
  Tourist 02, VS Skin. Harmless for completeness; deleting the spare copies
  is cleanup, and was NOT done by this audit (read-only rule).

## Queued fixes (PERFECT BASE RULE — base-perfect before extras)

1. **Coral (Beach 02) hair fix** — her nude render is correct except the
   hair_002 afro hangs in front of her face; the source model does not sit
   like that. Fix the hair seating on the copy in renders/, re-render,
   verify face fully visible. **Already running as a separate job** —
   noted here only, not started by this audit.
2. **Christie cleaner re-render** — model COMPLETE and verified; the first
   render was grainy/pale (Cycles at 64 samples, no denoise, to fit VM
   memory). Re-render cleaner to match source quality.
3. **Tifa cleaner re-render** — model + textures COMPLETE and verified;
   same grainy/pale render issue as Christie. Re-render cleaner to match
   source quality.
4. **Follow-up check (not a fix):** look at the Ped Collection 2022 source
   page for a possible Part 02 download (Note A).

Audit evidence: per-archive listings and hashes are in
`renders/audit/audit_results.json` (script `renders/audit/audit.py`).
Nothing in `downloads/` was modified; the only extraction was the AddOn
pack's readme + dlc.rpf copied to `renders/audit/` for the RPF name check.
