# Anatomy fix verification — 2026-12-15
Lane: anatomy only (textures/outfits are separate lanes). Pictures: Godot 4.5.1 full-body front, eye-checked, no black blocks, no hand-tooled parts. Capture GLBs bake authored shape-key values (export_morph=False / morph bake on decode); source blends retain all keys.
Method: source blend objects/materials/shape-keys inspected in Blender 5.3.1 where listed; served GLB mesh/material/morph weights parsed where listed. Male objects hidden-authored in source were excluded from capture export.

| Character | Picture | Male showing before? | Fix applied | Female anatomy source |
|---|---|---|---|---|
| Tobi | tobi.png | YES — `Bulge` suit object hung in front (explicit `Penis` prim had been removed in prior capture, Bulge remained) | Excluded `Penis` + `Bulge` objects (both hide_render=True authored) from blend export | Mirko body mesh, `PussySpread`=0 / `AnusSpread`=0 authored |
| Pond | pond.png | NO in served suit; source contains hidden male | Excluded `Penis` + `Bulge` (hide_render=True authored) from blend export | tsuyu body, `PussySpread`=0, `PenisShapeBelly`=0 authored; small suit-front protrusion in T-pose capture is suit/body geometry, no male mesh |
| Da'ree | da-ree.png | NO | None needed; Goddess dress/swimsuit duplicates + COL_ collision + plinth hidden for capture (WaterCaste suit kept) | Served GLB vagina/labia/anus bones (DEF-vagina_labia.*, vagina_main.*), no male mesh/material/morph. Source blend not re-downloaded (292MB, quota); served parse + inventory used |
| Daldri | daldri.png | NO | None needed | Served morphs authored: `Hide clit`=1, `Close Pussy Outer`=1, `Close Pussy Inner`=0, `V Pussy Small V`=0; Pussy/Clit bones. Original blend not in releases found; served parse used |
| Adri | adri.png | NO male parts — small protrusion in prior sheet is female geometry | None needed; hair excluded from capture export only (OOM, texture/hair lane) | adri_bare.blend: Adri Mesh 557 keys, labia/clitoris/vagina/anus keys all 0 authored, no penis/testicle object/material; GP_Torso/GP_Torso_Back are female genital-region primitives |
| Kiriko | kiriko.png | NO | None needed | kiriko_work.blend: Kiriko Mesh `Gen-1`/`AP_Anus-1` materials, PS Panty anatomy keys (PussySpread/Clitoris/Labia) all 0, no male object. Capture from served GLB; white texture is texture-lane defect |
| Desert Gobbo | desert-gobbo.png | NO | None needed; Gold_Artefact prop hidden for capture | DesertGobbo_1.0.blend: Body + Bra/Belt/loincloth, no anatomy object/key/material at all (male or female separate) |
| Mae Okyra | mae-okyra.png | NO | None needed; cs_ IK helpers hidden for capture | Served GLB PBMGens*/CTRLGens* labia/clitoris/vagina morphs all 0 authored, vagina/genitals bones, no male mesh/morph. Source blend not re-downloaded (290MB, quota); served parse + inventory used |
| Rahkasa | rahkasa.png | NO | None needed; Floor/godrays/WGT helpers excluded | chatur-rahkasa.blend RahkasaBody: `BulgeGroin1/2`=0, `VagOpen/VagPuffy/VagLipsPuffy/VagClitBigger`=0 authored, no male mesh |
| Qhala | qhala.png | NO | None needed | Served GLB `vag open/in/out`=0, `anus open/pull`=0 authored, DEF-vagina/vagina bones, no male mesh/morph. Source blend download stopped for quota; served parse + inventory (136 source keys) used |

## Notes / defects (not anatomy)
- Tobi/Kiriko captures render pale/white skin; Daldri face dark/small framing; Adri bald in capture (hair export OOM). These are texture/hair lane items, anatomy verdict unaffected.
- Pond T-pose suit front shows a small protrusion; no Penis/Bulge mesh in capture GLB (verified dropped list), morphs at authored 0.
- Intermediates (blends, capture GLBs, served GLBs) cleaned after capture; inspect logs/scripts in work/.
