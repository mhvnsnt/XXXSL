# Model exports — notes

All models were exported from COPIES of the league's own downloaded files.
Originals were never modified. The Match 1 wave (2026-12-04) supersedes the
three wiring-job GLBs described in the first version of this file (Laura
950-joint, Malevola 125 MB, Cammy 59 MB) — those files were replaced by the
wave exports below.

Wave exporter: `~/workspace/.girlwork/export_girl.py` (the proven
route_battle_3d path generalized). Every girl ships with a per-girl export
manifest in `models/manifests/<slug>.json`: source inventory (meshes,
materials, textures in her source files) vs what the GLB carries. Any item
not carried is fixed or recorded as a named defect, split into
SOURCE-MISSING (absent from the maker's own files) vs EXPORT-MISSING
(in the source, not in the GLB). Scene geometry from source scenes
(backdrop sheets, ground planes, studio props, rig widgets, cameras,
lights) is stripped and recorded per girl — only the girl + her authored
outfit/hair ships. Core bones are renamed to the fighter's UAL (UE-style)
names at export, and every armature node is named `Armature` so UAL track
paths (`Armature/Skeleton3D:<bone>`) resolve in Godot.


## Match 1 model wave (2026-12-04)

All 36 Match 1 girls were attempted from their own on-disk sources with
the generic exporter (`~/workspace/.girlwork/export_girl.py`, the proven
route_battle_3d path generalized: maker diffuse traced from the
material graph, normal maps carried, no Cycles bakes). Per-girl export
manifests live in `models/manifests/<slug>.json` (source inventory vs
GLB contents; every source item is carried, accounted, or named).
Core bones are renamed to the fighter UAL (UE-style) names at export;
the applied mapping is in each manifest. Scene geometry from the
source files (backdrops, ground planes, rig widgets, cameras) is
stripped and recorded per girl in the manifest.

| Girl | Team | GLB | Bones | UAL core | Missing (export / source) |
|---|---|---|---|---|---|
| Bayonetta | Atlanta Alphas | 264.8 MB | 203 | 22/22 | 0 / 0 |
| Laura Matsuda | Atlanta Alphas | 5.5 MB | 200 | 22/22 | 0 / 0 |
| Marisa | Atlanta Alphas | 181.3 MB | 615 | 22/22 | 0 / 0 |
| Master Raven | Atlanta Alphas | 126.6 MB | 277 | 20/22 | 0 / 0 |
| Menat | Atlanta Alphas | 197.9 MB | 216 | 22/22 | 0 / 0 |
| Tifa Lockhart | Atlanta Alphas | 81.0 MB | 257 | 22/22 | 53 / 0 |
| Cammy | Fighting-Game Squad (hub girl, not a Match 1 roster slot) | 167.1 MB | 276 | 22/22 | 1 / 0 |
| Day of the Dead Baker | The HellHounds | 0.3 MB | 25 | 0/22 | 0 / 0 |
| Female Dark Esau (Shesau) | The HellHounds | 28.3 MB | 92 | 22/22 | 0 / 0 |
| Hsien-Ko | The HellHounds | 13.0 MB | 158 | 18/22 | 0 / 0 |
| Karlach | The HellHounds | 21.2 MB | 180 | 22/22 | 0 / 0 |
| Lilith (Diablo 4 v2.0) | The HellHounds | 41.1 MB | 289 | 22/22 | 0 / 0 |
| Malevola | The HellHounds | 139.2 MB | 197 | 22/22 | 0 / 1 |
| Mileena | The HellHounds | 101.4 MB | 212 | 22/22 | 0 / 0 |
| Thrud | The HellHounds | 298.7 MB | 169 | 22/22 | 1 / 0 |

- **Tifa Lockhart** — export-missing: her ~5,300 source shape keys across 54 outfit/body meshes (listed individually in her manifest) were NOT exported — with morphs on, her GLB exceeded what this VM can write (747 MB write died mid-file; a 1024px-texture no-morph export is 81 MB). Morphs are recorded in her source inventory in the manifest; re-export with morphs on a bigger-RAM machine to close this defect.
- **Cammy** — export-missing: mesh not in GLB: properties — a 120-vertex, ZERO-polygon helper object in her source (no faces, no material, renders nothing); the glTF exporter drops zero-face meshes. Non-visual; recorded for completeness.
- **Malevola** — source-missing: texture file absent from source: Адик 3 полоски (/home/hatch/workspace/gta6-sports-league-mod/downloads/textures/Адик 3 полоски.png)
- **Thrud** — export-missing: picked texture not in GLB: TorsoB_jpg


## Verification (2026-12-04, this VM)

- **Laura animates in the fighter** — `screenshots/laura_fight_proof.png`:
  Laura (wave GLB, 22/22 UAL core bones) mid-match vs Mira (CPU) in
  modules/fighter3d/scenes/fight.tscn — health bars moving, 3-hit combo +
  ROPE BOUNCE on screen, both fighters in clip-driven poses (no bind
  pose). Her earlier known gap (950-bone rig, UAL no-op) is closed by the
  wave export.
- **Hub idles** — `screenshots/hub_idle_final.png`: the three hub girls
  (Laura, Malevola, Cammy) each play a UAL idle clip (log: "Hub idle
  playing" ×3) with relaxed, clip-driven stances instead of bind pose;
  no backdrop sheet behind Laura (stripped at export). Known limit: the
  UAL pelvis track carries an `Armature/` path prefix + absolute
  UAL-space positions, so the hub roots its idle players at the armature
  parent — limb/head tracks play, the pelvis stays at rest (rooting at
  the model root makes the pelvis track resolve and explodes the pose;
  verified both ways 2026-12-04).
- **Texture audit** — every exported girl was render-audited
  (`models/renders/<slug>.png`, Blender Workbench texture mode) AND, where
  the Workbench single-texture view misleads (it displays the material's
  active texture node, which can be a normal map), verified by sampling
  the GLB's embedded baseColor textures directly. Master Raven is the
  documented case: her audit render reads grey, but her GLB's skin
  textures sample at (176,130,102) body / (158,106,83) face — warm skin
  tones, correct in-engine. Cammy is the reverse case (see defects).

## Named defects (open, recorded — not hidden)

- **Tifa** — source shape keys not exported (VM size limit; see table note).
- **Cammy** — (1) 'properties' zero-face helper mesh not in GLB
  (non-visual). (2) She renders pale/white in Godot although her GLB's
  embedded textures verify correct by direct pixel sampling (face
  (178,131,109), arms (214,174,155), legs (207,167,153)); her SF6 cloth/
  hair albedos are greyscale in the source itself (maker Base Color
  defaults are neutral 0.8 — no tint in the source graph). Engine-side
  material issue, open. (3) Her rig carries two pelvis-class bones; the
  DEF-spine chain's neck/head were renamed by GLB patch
  (DEF-spine.004→neck_01, DEF-spine.005→Head); pelvis duality recorded.
- **Master Raven** — UAL core 20/22: spine_02/spine_03 unmapped on her
  Auto-Rig Pro rig (mid-spine stiffness in clips; hub-idle bones all
  present).
- **Marisa** — costume reads light grey in the audit render; her source
  RE-Engine albedo maps are carried (the maker's _albd set) — flagged
  for an in-game look before calling it a defect.
- **Hsien-Ko / Female Dark Esau** — FIXED 2026-12-04 (finish-list pass):
  their SFM blends wired NO textures into materials (flat-shaded in the
  wave export). The finish pass wired each material from the packs' own
  VMT files (the Source material definitions are the authoritative map:
  e.g. Hsien-Ko Arms->Arms_01_Diff/Arms_Nrm, Hair+LeiLei->LeiLei_01_Diff,
  Esau Body->Body/BodyN, Eye->Eyes/EyesN, Hair->Hair/HairN) into Principled
  graphs on working copies (.girlwork/wired/hsienko_wired.blend,
  esau_wired.blend) and re-exported. New GLBs carry the textures embedded
  (Hsien-Ko 60.4 MB, 14 images, manifest 19/19 meshes, 12/12 mats, 0
  missing; Esau 6 images, 5/5 meshes, 0 missing), verified by sampling
  the embedded images (Hsien-Ko skin (139,163,187) authored jiangshi
  blue-grey; Esau body (38,32,29), hair (192,51,0)). Hsien-Ko still
  ships two skeletons in one GLB (body rig + outfit rig — the two share
  too few bone names to merge).
- **Day of the Dead Baker** — 25-bone stylized rig (0/22 UAL core): a
  roster/hub model; she cannot take UAL clips without a dedicated
  mapping. Her manifest baseline is a prep blend made from her own
  source GLB (the source IS a GLB; 10/10 meshes, textures verified).
- **Lilith (Diablo 4 v2.0)** — authored at 5.99 m (Diablo scale);
  CharacterData model_scale normalizes her in the fighter.
- **Laura / Karlach provenance** — exported via their proven
  route_battle_3d GLBs as the pipeline source: Laura's gallery blend
  crashes the glTF serializer (its materials reference broken externals;
  the blend holds only 2 image datablocks) and Karlach's DAZ blend
  exceeds this VM's memory on load. Both route-battle GLBs are their own
  verified exports; the wave pass added UAL renames + manifests.
- **Thrud** — one bump detail map (TorsoB_jpg, picked as a normal for 3
  torso materials) not carried; diffuse set complete. Her GLB is not
  yet imported into Godot on this VM (the editor import of her 299 MB
  GLB is repeatedly OOM-killed here); the .glb.import generates on any
  editor open on a bigger machine.
- **Malevola** — one source-missing novelty texture (a Cyrillic-named
  shirt print genuinely absent from her source pack); everything else
  carried.

## Not exported — named, with reasons

Export attempts ran on every Match 1 girl with an on-disk Blender/GLB
source. The following did not ship, and were never substituted:

- **Millie, Lilith REWORK (Diablo 4), Lara Croft, Lady Dimitrescu** —
  sources present and verified (blends load), but the glTF export phase
  exceeds this VM's per-session memory cap even with 1024px texture
  caps and pre-scaled working copies (repeated OOM kills). They need a
  bigger-RAM export pass; sources are untouched and ready.
- **Wonder Woman** — CORRECTED 2026-12-04 (finish-list pass): the
  archive is NOT corrupt. downloads/Wonder-Woman-Blender_model.rar
  sha256 cb914514... matches CHECKSUMS_SHA256.md exactly; `unrar t`
  passes (exit 0) and `unrar x` extracts the full 279,050,192-byte
  blend with a valid BLENDER-v293 header and DNA1 block present. The
  wave's "2,000 bytes short / Missing DNA block" came from extracting
  with 7z, which truncates this RAR (7z itself reports "Sub items
  Errors: 1"). No separate texture files are in the archive because
  the textures are packed inside the blend.
- **Selene (Underworld)** — FIXED 2026-12-04 (finish-list pass): her
  pack (Selenne-V3-Underworld_Free3D.rar) is a Poser figure: selenne.cr2
  + selenneV3.obj (127,323 verts, 55 actor groups) with NO skeleton in
  the geometry. The finish pass built her rig from the maker's own
  data: joint centers parsed from selenne.cr2 (55 actors), bones named
  to the UAL standard (hip->pelvis, chest->spine_02, rShldr->upperarm_r,
  fingers->index_01_r, ...; buttocks/eyes stay as extension bones),
  standard V3 hierarchy, each OBJ group skinned 1.0 to its actor's bone
  (Poser group skinning), scaled x2.31 to 1.702 m. Materials from the
  pack's game textures (SkinHead/Neck/Scalp->selenne-Head-1, other
  Skin*->selenne-Body-1, catsuit zones->catsuit diffuse). Exported:
  models/selene.glb (28.1 MB, 55 bones, manifest 55/55 meshes, 0
  missing) + selene.tres registered. Builder: .girlwork/build_selene.py,
  rigged copy: .girlwork/wired/selene_rigged.blend. (Her
  provisional-signing vampire ruling is a separate open decision.)
- **No Blender/GLB source on disk** — Rosa Delgado, Summer Brooks,
  Coral Reyes, Ruby Hart, Brenda "Brick" Mason, Tara Vale, Diamond
  Cole, Lexi Lane (GTA-format .ydd/.yft packs only — conversion needs
  the Windows-only Sollumz reader on the boss's PC), Black Widow (GTA
  retexture add-on only), Jinx (GTA add-on .rar), She-Hulk (GTA add-on
  .zip), Evelynn (GTA add-on .rar), Succubus 4K, Cerberus, Lucifer,
  Beelzebub (Sketchfab run never landed — no files on disk anywhere).

## Registration

- **Godot fighter roster**: CharacterData for all 15 exported girls in
  `modules/fighter3d/data/characters/<slug>.tres` (laura.tres pattern;
  Cammy's carries PROVISIONAL stats — she is a Fighting-Game Squad /
  hub girl, not a Match 1 roster slot). GameState picks them up by
  directory scan.
- **FiveM side**: GLBs are not FiveM peds. The only real FiveM ped pack
  is Rosa's (builds/rosa_ped/). A comment block under
  Config.AddonPedModels in league_core's config.lua (both pack copies)
  records the wave status and points here.
- **Animation shelf**: Quaternius Universal Animation Library (CC0) —
  see `anim_shelf/README.md`; the fighter vendors UAL1/UAL2 in
  `modules/fighter3d/assets/animations/`.
