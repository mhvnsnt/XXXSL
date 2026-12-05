# NUDE STATUS VERDICTS — the 46 unknowns, resolved

Resolved 2026-12-04 (boss's order: no girl stays "unknown" without a named reason).
Companion to OUTFIT_AUDIT.md — every 'Not evidenced' / 'Not verified' / variant-only
row in that audit, plus the four newest girls, now carries a verdict with the proof
named. OUTFIT_AUDIT.md's rows have been corrected to match this document.

## How each verdict was earned (methods)

- **ID-parse** — the .blend's block headers were streamed and every object, mesh,
  material and image name read out of the file itself (no full Blender load, so
  file size was never a limit). A YES needs a body mesh / genital material or
  texture set named in the file; a NO needs the full inventory to show none.
- **Full-stream scan** — for Blender 5.x-format blends (Ayane, Eve, Lara, Sombra,
  Symmetra, Gerudo, Momiji), whose block headers the parser doesn't read, the
  whole decompressed stream was byte-searched for nude/body/gens name patterns
  with context. Every ID name in a blend appears as plain text in the stream,
  so a full scan is file-level evidence, not a guess.
- **Package inventory** — for SFM packs (FemHawke, Hsien-Ko, Ingrid, Esau) the
  maker's own model/material file lists were read; for the newest girls the
  FBX/GLB mesh and material lists were read out of the shipped files.
- **Chunk method (boss's ruling)** — oversized originals are split into 100 MB
  pieces committed to `source_chunks/`, reassembled from the pieces and SHA-256
  verified byte-for-byte against the original before opening. Status per girl
  is in SOURCE_CHUNKS_MANIFEST.md. Karlach is done and committed; the rest are
  recorded there as pending the home quota (sibling jobs hold it full) — their
  verdicts above rest on the ID-parse / full-stream evidence, which reads the
  original files directly and involves no copy at all.

**Result: 36 YES — 10 NO — 0 unknown.**

## Group 1 — the 9 "Not verified"

| Girl | Verdict | Proof (what was found in the file) |
|---|---|---|
| Ayane | **YES** | Object/mesh "Aya body base" + material "aya_body base"; the file embeds the maker's "DOAXVV Ayane — Nude & Clean Bodies" sets (Nude Body HI-METAL / Knight77 variants with skin textures). Full-stream scan of Ayane_model.blend (583 MB decompressed). |
| Eve | **YES** | Genesis 8 Female build: "Golden Palace Gens Mesh", "GoldenPalace_Genitalia_v2", "GoldenPalace_Shell_GP_Torso", "Vagina Open 1" morph keys, DAZ G8F morph paths in file. Full-stream scan (3.19 GB decompressed). |
| Karlach | **YES** | Object "Karlach Mesh" = Genesis 8 Female body; materials "GENS---torso_Vag", "GENS---torso.anus", "BODY---torso/arms/legs". Verdict read from the chunk-reassembled, hash-verified copy (see chunk manifest). |
| Sindel | **YES** | Meshes literally named "sindelnude" (+ .002/.003/.004) and "Naked_Elexis_reference.smd"; material "sindel_gens" + "sindel_torso". ID-parse of SindelBlenderFull.blend. |
| Lara Croft | **YES** | Genesis 8 Female build ("SOTR LC for G8F"): textures "tr11_laracroft_for_g8f_torso_gens_sp_*", "g8f lc gens gloss mask", "GoldenPalace Gens Mesh" shape keys, materials "GP_Torso"/"GP_Torso_Back", "Vagina Open/Shrink/Gape" morphs. Full-stream scan of the 1.47 GB merged blend. |
| Julia Chang | **YES** | Separate meshes "Julia Body" / "Julia Body.001"; materials "Julia Genitals", "Julia Anus", "Julia Torso"; objects "Julia Extras — Pubic Hair", "Julia Jaycee — Singlet Exposed Gens". ID-parse of Julia-Chang_model.blend (her "not verified" was an empty library manifest, not size — the 24 MB file parsed directly). |
| Lilith (Diablo REWORK) | **YES** | Mesh "BODY_FINAL"; materials "Genitalia-1", "Body-1", "Torso-3"; clothes are separate objects (Lilith_Clothes, Cape, Skirt). The source archive also carries the full G8F GensMap texture set (GensMapT_Anus_Base Female, GensMapD/NM/SSS). ID-parse of the blend extracted from Lilith-REWORK_model.rar. |
| Mileena | **YES** | Separate body mesh "MileenaX_body" with material "MileenaX_torso"; every outfit piece is its own object (top, mypanty, boots, mask, armbands). ID-parse of MileenaMKX_v2.2.blend extracted from Mileena-MKX_model.rar. |
| Yennefer | **YES** | Genesis 8.1 body: object "Yennefer" with materials "Yen-Body / Yen-Arms / Yen-Legs / Yen-Face" and "Sharon Body 8.1" body textures; all 10+ outfit sets are separate objects over it. ID-parse of yennefer_v5.blend extracted from Yennefer_model.zip. (Her audit attire row also understated her: the file holds 10+ distinct outfit sets, not just texture variants — corrected.) |
| Female Dark Esau | **YES** | SFM source pack (VoidWillow) is an NSFW nude-body model by design: materials live in a folder literally named "Boinsfw", the pack holds ONE body model (femdesau.mdl) with a single full-body texture set (Body.vtf/Body.png + BodyN) and a tail add-on — no clothing materials exist in the pack at all. Package inventory. |

(That is 10 rows: the audit's 8 'Not verified' table rows + Karlach, whose blend
was in the too-big group, + Esau, whose 0-attire row said "nude unverified".)

## Group 2 — the 31 "Not evidenced"

| Girl | Verdict | Proof |
|---|---|---|
| Pharah | **YES** | Materials "GENS---vagina", "GENS---labia minora", "GENS---rectum", "GENS---torso"; body materials BODY---torso/arms/legs; rig bones BONE---vagina/anus. ID-parse. (The audit's "body is outfit-integrated" was wrong.) |
| Sombra | **YES** | Genesis 9 gens setup in file: shape keys "PP_Vagina_Open/Gape/Shrink", materials "GoldenPalaceG9_Shell_Majora/Minora_GP_Torso-1", "Genitalia1/2". Full-stream scan (1.98 GB decompressed). |
| Symmetra | **YES** | Same G9 gens family: "PP_Vagina Gape_Out/Open1/Shrink3" morphs, "Genitalia", vagina1–4 bones. Full-stream scan (909 MB decompressed). |
| Cassie Cage | **YES** | Body meshes "Cassie_MESH.001/.004/.005"; images "Gens_D.png / Gens_N.png" and skin set "CAS_SKIN_G_Color0" (G = gens). ID-parse. |
| Christie | **YES** | Body object "Christie" with a material named "gens"; images "gens.png", "gens bump.png", "torso tanlines.png"; lingerie/gym sets are separate pieces. ID-parse. |
| Millie | **YES** | Materials "MlillieGensFem", "01_Body_Ext-1 / 02_Body_Int-1"; image "GENS_Nipple_CM.png"; Genesis 9 body textures (RawG9SheOrc_Body). ID-parse. |
| Jade | **YES** | Body object "Jade 8 MK11 Mesh" on a Genesis 8 Female base; material "GP_Torso-1"; G8F base torso maps in file. ID-parse. |
| Chun-Li | **YES** | Genesis 9 body: materials "GP_Torso", "GP_Torso_Back", "Body-2/body-1"; image "G9Feminine02_Body_SSS_1002". Outfits (GN Bodysuit etc.) are separate meshes. ID-parse. |
| Jacqui Briggs | **YES** | Gens skin set "JAC_SKIN_G_D/N/Ao" + full body maps "JAC_Body_H*"; objects "HOOK Left/Right Nipple"; "Underwear" is a separate mesh. ID-parse. |
| Master Raven | **NO** | Tekken 7 retail rip. Checked the full inventory of the ARP-rig blend (the No-rig blend is the same model): the body exists only as outfit-integrated parts ("Main Outfit — Body", head/limb objects) with skin materials MI_CH_*_skin_*; there is no gens or nude material, mesh, or texture anywhere in the file. |
| Thrud | **YES** | Materials "Genitalia-1", "Torso-3" + the G8 GensMap texture set inside the file. ID-parse of Thrud.blend. |
| Ada Wong | **YES** | Body objects "Genesis 8 Female" / "Genesis 8 Female Mesh"; materials "GP_Torso-1.001", "Torso-3.001"; G8F base torso maps. ID-parse. |
| Gemma | **YES** | Body objects "Genesis 9" / "Genesis 9 Mesh"; genital prop object "Golden Growler G9 Pro — GP Style 03"; images "G9GP_Color.jpg", "G9GP_LMin_*". ID-parse. |
| Menat | **YES** | Materials "Genitalia-1", "Torso-4" + GensMap texture set; body mesh "CP_Menat Mesh" (G8F build). ID-parse. |
| Mythra | **NO** | Xenoblade 2 game model. Full inventory (123 meshes / 39 materials): the body lives inside the outfit meshes ("Default- Outfit", "Swimsuit — Outfit"); the "body" material is the outfit's own skin material. No separate body mesh, no gens/nude/underwear entry anywhere. ID-parse. |
| Rachel | **YES** | Body object "Rachel Mesh" (Genesis 8 build); materials "GP_Torso", "Torso-1", "BraCups-1", "PantyCrotch-1". ID-parse. |
| Tanya | **YES** | Materials "Genitalia-1", "Torso-3" + GensMap set; Genesis 8 Female build. ID-parse. |
| Tzarina Katarin | **YES** | Meshes literally named "ksl_katarin_body_only_01" (body-only meshes); materials "new_gens_V8_1840_Genitalia", "GP_Torso-1"; GensMap anus/swelling maps. ID-parse. |
| Zarya | **YES** | Separate body object "Zarya Body" with materials "Genitalia" and "Torso". ID-parse. |
| Assumi | **YES** | Materials "Assumi_Gens", "HumanF_Gens"; images "Assumi_Gens_diff.png", "HumanF_Gens_diff.png". ID-parse. |
| Bayonetta | **YES** | Body object "Genesis 8 Female Mesh.005"; materials "GP_Torso-1", "Torso-3"; Bayonetta3DefaultBody texture set. ID-parse. |
| Cipher | **NO** | VRChat-style avatar. Full inventory (90 meshes / 27 materials / 51 images): Bra and Pants are objects over an undetailed avatar base (meshes "Body.001…"); no gens/nude material, texture, or variant exists in the file. (The pack's "Futa / Cock Proxy" objects are an add-on accessory, not a nude body.) ID-parse. |
| FemHawke | **YES** | SFM pack carries a dedicated "Genitals.vmt" material; body model femhawke.mdl is separate from femhawke_armor.mdl / femhawke_pants.mdl; body materials Torso/Arms/Legs. Package inventory. |
| Hsien-Ko | **YES** | SFM pack carries "Genitals.vmt" (+ _02/_04 variants); body materials Torso/Arms/Legs separate from the Outfit material set. Package inventory. |
| Ingrid | **NO** | Fire Emblem game models (Preskip/Postskip). Full pack inventory: two clothed game models, materials Body/Skin/Face/Hair only — no genitals material and no nude variant, unlike the FemHawke/Hsien-Ko packs from the same shelf which carry explicit Genitals materials. Package inventory. |
| Junker Queen | **YES** | Body object "Junker Queen Female"; materials "Genitalia-1.001", "Torso-3.002" + GensMap set (G8F build). ID-parse. |
| Juri Han | **YES** | Body object "Genesis 8 Female Mesh"; materials "GP_Torso-1", "Torso-3"; Body_D2/L/N2/S textures. ID-parse. |
| Kainé | **YES** | Body object "Genesis 8 Female Mesh"; materials "GP_Torso-1", "Torso-3"; body_d/n/s textures. ID-parse. |
| Morrigan | **YES** | Body object "Genesis 8 Female Mesh"; materials "GP_Torso-1", "Torso-4"; object "LI_G8F_Pubic_Hair_01". ID-parse. |
| Savera (Gerudo Pack) | **NO** | Zelda Gerudo NPC game-rip pack. Full-stream scan (100.5 MB decompressed) + texture inventory: the only body mesh is "Skin_Body__Mt_Skin" (the NPC skin body under the cloth set); textures are Nintendo NPC sets (Mt_Skin / Mt_Cloth Npc_Gerudo). Zero hits for nude/gens/genitalia/GP_Torso/vagina/nipple in the whole file. |
| Tamira (Gerudo Pack) | **NO** | Same pack, same evidence as Savera — one NPC body under the Gerudo cloth set, no nude content anywhere in the file. |

## Group 3 — variant-only + the newest girls

| Girl | Verdict | Proof |
|---|---|---|
| Momiji | **YES** | Genesis 8 Female build with full gens gear: "Futalicious_Genitalia_G8F" / "Futalicious Genitalia Mesh", "GoldenPalace_Shell_GP_Torso-1", "Golden Palace Gens Mesh", plus a "GCC DOA Outfit Rise and Shine Blouse Shirt Nude" mesh. Full-stream scan (585 MB decompressed). The audit's "variant only" was wrong. |
| Amira Haddad | **NO** | Microsoft Rocketbox FBX (Female_Adult_06): the export holds exactly two meshes — f202_body and f202_head — one merged body with the outfit painted into its single body texture (f202_body_color). No separate nude mesh, no nude texture, no variant in the package. FBX inventory. |
| Zuri Bennett | **NO** | Microsoft Rocketbox FBX (Female_Party_02): same structure — f022_body + f022_head only, outfit painted into the single body texture. No nude mesh/texture/variant. FBX inventory. |
| Holly Kringle | **NO** | Grab3D Mrs. Claus: the base GLB holds ONE mesh ("mrs-claus"), one material, one texture atlas — body and outfit are a single merged mesh; the rigged blend/fbx/glb in the zip are the same single character. No separate body, no nude variant. GLB + package inventory. |
| Petra Kovacs | **NO** | Confirmed before this pass and re-stated here: single clothed GLB (1DesignTool "Boxer"), boxing kit only, no nude body in the file. |

## What this changes in the audit

- Nude-body count for the 197 audited entries rises from **61 to 96** (35 of
  these 46 verdicts are YES girls inside the 197; Amira/Zuri/Holly/Petra sit
  outside the 197 as the 202-count additions).
- The pattern the first pass missed: most "not evidenced" Blender girls are
  DAZ Genesis 8/9 builds (Diffeomorphic imports) — the nude body is the base
  figure itself, with GP_Torso / Genitalia materials and GensMap or
  GoldenPalace/Futalicious gens sets riding in the same file. The first pass
  only credited a nude body when a mesh was literally named "nude" or "body".
- The genuine NOs are: game rips (Master Raven, Mythra, Ingrid, the Gerudo
  NPCs), one VRChat avatar (Cipher), and the three newest merged-mesh girls
  (Amira, Zuri, Holly) plus Petra.
