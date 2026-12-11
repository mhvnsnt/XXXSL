# XXXSL Eirie testing-grounds — deeper customization sources research

Date: 2026-12-10. Pilot: Genesis 8 Female base in Godot (Eirie kept body, Nanami face, red hair),
create-a-player with 69 morph dials. Free only, nothing bought, no sign-in, direct downloads only.
Total pulled: 101.9 MB (cap 200 MB). Per-source files + hashes: `<source>/MANIFEST.md`.

**Plain headline:** nothing external drops straight onto the Genesis 8 base as extra dials.
Morph deltas only work on the exact topology they were authored for, and skin textures only
work on matching UVs. GNM, MPFB and MakeHuman each have their *own* topology, so they are
(a) reference/taxonomy for deeper slider sets, (b) donor shapes that would need a
correspondence/transfer bake onto G8F vertices to become dials, or (c) alternate bases.
The only source that natively extends the G8F pilot is DAZ Genesis 8 content itself,
wired in through the Diffeomorphic importer. Tekken/2K are menu/slot structure only.

## 1. Google GNM — Generative aNthropometric Model
- What: Google's parametric 3D statistical **head** model (face, neck, eyeballs, teeth, tongue),
  learned from 3D scans. Identity + expression + head-pose parameters, semantic sampling
  (identity/expression from labels like gender/ethnicity). Apache-2.0, commercial use allowed.
  Evidence: https://github.com/google/GNM , https://github.com/google/gnm/blob/HEAD/gnm/shape/README.md
- Pulled: `google-gnm/gnm_head.npz` v3.0 (53,328,601 bytes) + checksums + READMEs/LICENSE.
  Verified by loading: 17,821 verts, **253 identity basis vectors, 383 expression basis vectors**,
  4 joints, UDIM UVs (quad + triangle), mirror indices, vertex groups. **No skin/albedo texture
  in the npz** — geometry/UV only.
- ⚠ Checksum mismatch: downloaded file sha256 `61d78bbf…` ≠ upstream `checksums.sha256`
  entry `d2388d93…`, though size matches HF metadata and the npz loads cleanly. Re-pull/confirm
  before production use; do not treat as hash-verified.
- Fit for G8F/Godot: **No direct fit.** Different head topology/UV from G8F, head-only (no body).
  Uses: (1) taxonomy/reference for face identity+expression dial depth (253+383 vs current 69 total);
  (2) donor: sample identities/expressions, then transfer-bake deltas onto G8F head vertices via
  nearest-surface/correspondence mapping in Blender — a real build task, lossy around eyes/mouth;
  (3) separate GNM head mesh in Godot would break neck seam, hair fitting and skin UVs. Not recommended as base swap.

## 2. "MFPB" → MPFB (MakeHuman Plugin For Blender)
- What: no character tool named MFPB exists in search results; the match is **MPFB**, the
  MakeHuman Community's free Blender character generator (spiritual successor to MakeHuman,
  same asset formats). Parametric body/face sliders, rigs (incl. game-engine/Mixamo/Rigify
  weights), skin/eyes/hair/clothes asset packs, export to Godot via standard Blender/glTF route.
  Evidence: https://extensions.blender.org/add-ons/mpfb/ , https://static.makehumancommunity.org/mpfb/about.html
- Licence: code GPL-3.0-or-later (tool only); core/bundled assets CC0; extra asset packs CC0 or CC-BY per pack.
- Pulled: `mfpb-mpfb/mpfb2-latest.zip` = **MPFB 2.0.18** (44,967,536 bytes, Blender ≥4.2),
  containing base.obj, **1,258 compressed .target.gz morph targets**, rig weight JSONs.
  NOT pulled: MakeHuman system-assets pack (skins/eyes/teeth, 280.7 MB CC0) — alone busts the cap;
  it is the first thing to fetch when skin-tone testing needs CC0 skins (direct URL in MANIFEST note
  via https://static.makehumancommunity.org/assets/downloadassets.html ).
- Fit for G8F/Godot: **No direct morph/skin fit** (MakeHuman topology/UV ≠ G8F). Strong fit as
  (1) slider taxonomy + macro system (age/gender/muscle/weight/height/ethnicity blends) to deepen
  the creator beyond 69 dials; (2) CC0 donor bodies/skins for the Eirie clone skin-tone/phenotype
  tests *as a MakeHuman-topology test character*, or transfer-baked onto G8F; (3) parts donor
  (clothes/hair/eyes) after per-body fitting, same as any external part.

## 3. MakeHuman
- What: original standalone parametric human generator; one androgynous base mesh morphed by
  ~1,280 targets (macro + detail), hundreds of sliders. Code AGPL-3.0; bundled assets CC0;
  exported characters CC0. Evidence: https://en.wikipedia.org/wiki/MakeHuman ,
  licences pulled in `makehuman/LICENSE.md` + `LICENSE.ASSETS.md`.
- Pulled (selective, 1.8 MB): `base.obj` (**19,158 verts / 18,486 faces**), modifier/slider
  taxonomy JSON (`modeling_modifiers.json`, `modeling_sliders.json`, body/measurement sets).
  Full target set not pulled (127 MB of .target text; same targets already in MPFB zip compressed).
- Fit: same verdict as MPFB — own topology, so reference/taxonomy + CC0 donor, not G8F dials.
  MPFB supersedes it for actual work (in-Blender, current); MakeHuman standalone adds nothing
  except the readable slider taxonomy pulled here.

## 4. DAZ Genesis 8 free morph/skin resources
- What: the pilot's own platform. G8F morphs (.dsf deltas) and skin material sets are the **only**
  external content that wires natively: same topology, same UVs. Free resources exist
  (Starter Essentials with Daz Studio; community freebies indexed at
  https://poserdazfreebies.miraheze.org/wiki/G8F ; store freebies e.g. RenderHub/3DShards),
  but they sit behind DAZ/store accounts or per-item licences — none were direct-downloadable
  without sign-in in this lane, so **no DAZ morph/skin files were pulled** (no sign-in homework rule).
- Licence caution (recorded, per standing rule licences don't gate signing): DAZ EULA covers
  renders; shipping mesh/morphs/textures inside a game needs a per-product Interactive License
  where the creator offers one. Evidence: https://www.daz3d.com/forums/discussion/561356/question-about-licenses
- Pulled: `daz-genesis8/import_daz-master.zip` — **Diffeomorphic DAZ Importer** (GPL-2.0-or-later,
  1.7 MB), the standard Blender bridge that turns .duf/.dsf morphs into shape keys and materials
  into Blender nodes, i.e. how any G8F morph/skin already held (or later claimed) becomes Godot dials.
- Fit: **Direct fit, conditional on holding the content.** Next step for depth is claiming free
  G8F head/body morph packs + skin sets through the saved-login browser lane, then importing via
  Diffeomorphic — not more research.

## 5. Tekken customization structure — reference only
- No assets/code pulled. Summary in `tekken/STRUCTURE.md` from official mode page
  https://tk8.tekken-official.jp/en/mode/customize.php and https://tekken.fandom.com/wiki/Customize .
- Transferable: 2 free accessory slots with attach-area exclusivity + position/angle/scale sliders;
  per-material-region colour editing; neutral unequipped base outfit; preset sets colour-only;
  10 per-character + 20 shared save slots picked at character select.
- Not transferable: Tekken has **no body/face morphing** — fixed fighter bodies. Morph depth is not a Tekken lesson.

## 6. WWE 2K create-a-wrestler structure — reference only
- No assets/code pulled. Summary in `wwe2k/STRUCTURE.md` from https://2k.com/games/wwe-2k/ ,
  Windows Central / ClutchPoints 2K26 creation reports, SportsDunia 2K25 guide.
- Transferable: template-first flow (40+ body templates, morphs layered on top — matches current
  Eirie creator); separate layer budgets (60 attire / 40 head+body in 2K26); two-tone hair blend
  (colour A/B + blend position + sharpness, also facial hair); ring vs entrance attire as two saved
  sets (= match kit vs entrance kit); face-texture import and per-layer logo/image placement as
  systems separate from morphs; 200 save slots; creator as one module of a suite
  (arena/belt/entrance/image ↔ kit/logo/entrance/arena).

## Ranked next steps
1. **Claim free G8F morph/skin packs via saved-login lane, import with Diffeomorphic** — only route
   to native new dials/skins on the Eirie pilot. (Browser lane, not this one.)
2. **Fetch MPFB system-assets CC0 pack (280.7 MB)** when skin-tone/phenotype clone testing starts;
   use as CC0 skin donor/reference, transfer-bake if it must land on G8F UVs.
3. **Adopt taxonomies**: MakeHuman/MPFB macro+detail slider list and GNM identity/expression split
   as the target dial map beyond 69; 2K layer budgets + two-tone hair; Tekken accessory slots.
4. **GNM donor bake prototype** (253 identity / 383 expression → G8F head deltas) only after
   re-pulling the npz and resolving the checksum mismatch; treat as experiment, not base swap.
