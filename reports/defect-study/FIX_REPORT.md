# XXXSL model fix pass — report

Executed per `DEFECT_STUDY.md` fix specs, in the study's cross-cutting order:
texture packs → D0-by-deletion → material sanitize → hair conversion →
per-GLB verification → replace + in-engine re-capture.

Pipeline: `defect-study/fix/fix_export.py` (Blender, per-girl configs
`cfg-<girl>.json`), verified by `defect-study/fix/verify_glb.py` against the
bring-up preservation sheets (`before/*.before.json` + GAME_BRINGUP_REPORT).
Old exports and old game models are backed up in
`defect-study/fix/pre-fix-backup/` (exports/ and models/).

## 1. Texture packs — ❌ BLOCKED (needs the parent agent's live browser)

**Valentina `textures_1.1.zip` (~168.63 MB) and Sk1p `Lucia-textures.zip`
(~50.98 MB) were NOT downloaded.** Exact step where it stopped:

- The only SmutBase links on record are the intake signed
  `/project/download/go/…` URLs in
  `~/workspace/xxxsl-recovery/intake-2026-12-06/urls.txt`. Probed
  2026-12-07: the Sk1p go-link returns **HTTP 404** — the signed links are
  expired, as documented at intake ("short-lived").
- No project-page URL for either girl's SmutBase project is recorded
  anywhere in the workspace (checked `xxxsl-wiring/`, `xxxsl-review/`,
  intake folder). Fresh signed links can only be minted from the project
  pages inside a live browser session that passes the site's Anubis bot
  check; plain curl cannot (intake finding, re-confirmed: homepage answers
  curl, download flow does not).
- **This subagent cannot operate a live browser.** Required parent action:
  open each girl's SmutBase project page in the live browser (logged-out
  download buttons worked at intake), take the texture file's mirror page,
  mint the fresh signed `/project/download/go/<token>/` link, then
  `curl -H "User-Agent: <browser UA>" -H "Referer: https://smutba.se/"`
  and verify against the SHA-256 shown on the mirror page.

Consequences, per the task's stop-rule (that girl's texture step only):
Sk1p and Valentina were still D0-re-exported and verified on every other
axis, but their GLBs embed **0 / 1 images** and they will still render
untextured in-engine until the packs land and they are re-exported with
textures in place. Everything below for those two is complete except
texturing.

## 2–4. D0 re-exports, hair conversions, verification — per girl

Method notes (all girls): D0 was built **by deletion** in memory from the
source blend (sources never written): every object not on the study's keep
list was removed from `bpy.data`, including rig-child orphans
(`Body_Military_Fatigues`, `Glasses_01`), view-layer-excluded collections,
the `PC_020_*` head prop, the LOD submesh, `BoneShape_*` widgets and the
author `Plane` props. Export used the pilot's proven settings (official
glTF exporter, morphs + morph normals on, skins on, animations off,
modifiers not applied, extras on, Y-up). Hair cards are ribbon meshes
built from the actual strand data (guide strands for particle systems,
sampled strands for the groom), UV-mapped, material-matched to the
emitter's hair material slot, and skinned by nearest-vertex weight copy.

### Mandy (hobossy) — ✅ PASS (all checks)
- Deleted 33 objects (both outfit sets, fatigues, glasses, planes, orphans).
- Sanitize: Transmission 0.5→0 on the Base_* skin materials that carried
  it; Specular IOR Level clamped (3.5→0.5; Base_Eye 20→0.5).
- Hair: 4 particle systems on `head` (760 guide strands) → `head HairCards`
  (43,610 verts, skinned from Base female weights, 117 groups); brow system
  (309 strands) → `brows.001 HairCards`.
- Verify: mesh set == D0 list exactly (8 meshes); morphs Ashley_Williams
  555, Cornea 2, Eyes 3, Teeth 87 — all match the preservation sheet;
  skin 387 joints == baseline 387; no neutral_bone; **19 images embedded**
  (incl. the baked hair-gradient texture, §6.1);
  **no KHR_materials_transmission**; no specularColorFactor > 1.
- GLB: 269 MB → **222 MB**.

### Vicki (hobossy) — ✅ PASS (all checks)
- Deleted both outfit sets, fatigues, both glasses, boots, planes, orphans.
  Her source MASK modifier (finger-hiding, intake finding) left untouched
  per the study — harvest-time fix, not this defect.
- Sanitize: same as Mandy.
- Hair: 7 particle systems on `scalp` (598 guide strands) → `scalp
  HairCards`; brow system (255 strands) → `brows HairCards`.
- Verify: mesh set == D0 list (9 meshes); morphs Body 556, Eyes 4,
  Teeth 87, Eyelashes 87 — all match; skin 387 joints; no neutral_bone;
  **19 images**; no transmission extension; specular sane.
- GLB: 302 MB → **273 MB**.

### Lucia (hobossy) — ✅ PASS (all checks)
- Deleted Outfit 1, fatigues, glasses, planes, orphans — and **all eight
  `Ashley_Hair_*` meshes** (7 alternates + Thicker Test), per spec.
- Hair: the author's active hair — 6 particle systems on `head` (955 guide
  strands) — converted to `head HairCards` (58,024 verts); brow system
  (484 strands) → `eyebrow.s HairCards`. (The study's option (b), one
  designated card variant, was NOT taken: no boss call designated a
  variant, and option (a) is the author's own active state.)
- Sanitize: same as Mandy.
- Verify: mesh set == D0 list (8 meshes); morphs Body 555, Cornea 2,
  Eyes 3, Teeth 88, eyebrow.s 1 — all match; skin **765 joints == baseline
  765**; no neutral_bone; **16 images**; no transmission extension.
  Her emitter cap also needed the face-shell trim (§6.2) — applied,
  re-verified PASS afterwards.
- GLB: 363 MB → **236 MB**.

### Lucia (Sk1p) — ✅ PASS per spec (textures pending, §1)
- Deleted the whole `Outfit` collection (bandana, earrings, shoes, bra,
  panties, shorts, top) and the `Hidden` GZM gizmos — 39 objects. Her hair
  is a real mesh and is kept as-is (no conversion needed, per study).
- Verify: mesh set == D0 list (4 meshes: body, 2 eyelash meshes, hair);
  body morphs **119 == preservation sheet**; skins Lucia **329** and
  Hair_Rig **9** — both identical to the bring-up baseline (the 9th
  Hair_Rig joint is the exporter's armature-root joint, present in the old
  GLB too, documented at bring-up).
- Baseline-parity notes (NOT defects; byte-identical profile to the old
  GLB, left source-faithful because the study scopes sanitize to the
  hobossy three): transmission exists only on `EyeMoisture-4`/`Cornea-3`
  (wet-eye materials, as in the source and the old export); DAZ specular
  factors 1.49/1.87 on skin materials are the source values.
- Images embedded: **0 — texture pack blocked (§1)**. She will still
  render white in-engine until the pack lands; attire state is now D0.
- GLB: 34.8 MB → **13.6 MB**.

### Valentina (Aviamorra) — ✅ PASS per spec (textures pending, §1)
- Deleted the whole `Valentina Outfit` collection (the author-hidden dress,
  shoes, watches, ring, piercing) and the `Hidden` GZM collection —
  117 objects.
- Hair: all 5 groom CURVES objects converted to mesh cards **under their
  original names** (1,499 + 1,039 + 1,038 + 695 + 46 = 4,317 cards sampled
  from 25,067 groom strands, widths scaled to sampling stride, skinned
  from Genesis 9 Mesh weights). She is no longer bald in the data.
- Verify: mesh set == D0 list (11 meshes incl. converted hair); morphs
  Body 634, Eyes 1, Eyelashes 56, Mouth 8, Tear 56, Eyebrows 53 — the
  bring-up keyed multiset [1,1,8,53,56,56,634] reproduced exactly; skin
  **579 joints == baseline**; no neutral_bone.
- Baseline-parity notes: transmission only on `EyeMoisture Left-1.002` /
  `Tear-1` and DAZ specular factors (Fingernails 2.0, Mouth/Teeth 1.4) —
  identical to the old GLB, source-faithful, outside the study's sanitize
  scope (hobossy three only).
- Images embedded: **1 — texture pack blocked (§1)**. Untextured in-engine
  until the pack lands; attire state is now D0 (no dress).
- GLB: 177 MB → **181 MB** (groom-card geometry added; outfit geometry removed).

## 5. Replacement + in-engine re-capture — ✅ DONE

All five verified GLBs replaced the old exports in
`~/workspace/xxxsl-game/exports/` and in the game project
(`siren_league_game/models/`), the project was re-imported in Godot
4.7.2 (headless import, rc=0), and the showcase was re-captured with the
bring-up harness (`shoot_showcase.gd`, Xvfb + Compatibility renderer).
New shots: `siren_league_game/showcase_shots/{mandy,vicki,lucia_hobossy,
lucia_sk1p,valentina}.png`. Side-by-side source-default vs new in-engine:
`defect-study/fix/sidebyside-<girl>.png` for all five girls.

In-engine results, per girl:

- **Mandy** — D0 in-engine: bare default, textured, dark-brown hair
  (gradient cards) at her source style/length. No outfit, no fatigues,
  no sunglasses, no floor slabs. The old shot's every defect is gone.
- **Vicki** — D0 in-engine: bare default with her tattooed skin textures,
  black/auburn twin-tail card hair in her source style. No outfit sets,
  no boots, no glasses.
- **Lucia (hobossy)** — D0 in-engine: bare default, textured, dark hair;
  face fully visible (see the cap fix in §6). All 8 stacked Ashley_Hair
  variants and both outfits gone.
- **Lucia (Sk1p)** — D0 in-engine (no outfit, no bandana, her own mesh
  hair present) but still renders white: texture pack blocked (§1).
- **Valentina** — D0 in-engine (no dress/jewellery; groom-converted hair
  geometry visibly present, incl. the side ponytail mass) but still
  renders white: texture pack blocked (§1).

## 6. Findings during the fix (beyond the study, all fixed in-pass)

1. **Hair BSDF does not cross glTF (new root cause, RC-6).** The hobossy
   strand-hair materials use Principled Hair BSDF (+ Intercept color
   ramps). The glTF exporter silently drops them, so the first-pass card
   hair rendered **white** in-engine for all three hobossy girls, and
   Lucia's scalp cap rendered as a white veil. Fix: each Hair-BSDF
   material got a Principled "glTF twin" carrying the author's actual
   colors — Mandy: baked root→tip gradient texture (near-black-brown
   roots → medium-brown tips, from her ramp stops); Vicki: black +
   auburn (0.122, 0, 0.005) per system; Lucia: dark brown (0.018, 0.006,
   0.002) / black. Cards use the gradient twin; scalp-cap slots use a
   flat twin. Hair is now its authored color in-engine.
2. **Lucia-hobossy emitter cap shells over her face (RC-7).** Her `head`
   cap is a full head-form whose front surface sits ~1 mm proud of the
   body's face skin, so it masked her face in-engine (white, then dark
   once twinned). Fix: deleted only the cap polygons lying proud of the
   body's front-face surface (signed-distance pass + line-of-sight pass,
   4,424 of 6,936 polys); the top/back scalp underlay under the strands
   is untouched, and the mesh keeps its D0 name and 0 morphs. Her face
   is now fully visible in-engine. (The pale patches around her eyes in
   Blender Workbench renders are the source body's own DAZ eye material
   zone — present in the old export too, not part of this defect.)
3. **Skin "speckling" is source texture detail**, not a fix artifact:
   the DAZ skin textures carry moles/freckles (Mandy, Lucia) and full
   tattoos (Vicki). Skin materials/textures are byte-identical to source
   except the study-ordered transmission/specular sanitize.

## 7. What remains open

- **Texture packs for Sk1p Lucia + Valentina** (§1): needs the parent
  agent's live-browser SmutBase session to mint fresh signed links.
  Once the packs land: unpack into the sources' `//textures/` paths and
  re-run this same pipeline for those two girls (configs unchanged);
  their verification then requires images > 0.
- Everything else in the study's fix spec is complete and verified.
