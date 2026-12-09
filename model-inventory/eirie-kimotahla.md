# Eirie Kimotahla — model inventory (FILE-VERIFIED)

Evidence level: file-verified — product archive inspected 2026-12-08 (teardown
`docs/EIRIE_TEARDOWN.md`). Every fact below comes from the package, not the
listing.

## 1. Identity
- **Name:** Eirie Kimotahla
- **Maker / source:** GrimmSpring · RenderHub
- **Licence:** paid $6.00 — **the sole paid purchase the boss has sanctioned**;
  RenderHub Order 430601, purchased 2026-12-08 via Shop Pay (account Fmmgmars /
  fmmg.mars@gmail.com). RenderHub Extended Use licence. DAZ Interactive Licence
  (§4) question on the underlying G8F base content still open league-wide.
- **Base family:** DAZ Genesis 8 Female complete character (head/body morphs + skin)
- **State:** IN_REPO — original archive landed as
  `binaries-pieces/binaries-pieces/eirie/` (3 × 20,971,520-byte pieces + manifest;
  reassembly reproduces sha256
  `c1252a250be3a5fc39f7de108f7e050ef04480a15cb9738e1ecf65a863ea007c`).
  Local second copy: `~/workspace/xxxsl-acquisition/eirie/`.
- **Archive:** `eirie_kimotahla_for_genesis_8_female.zip`, 51,443,640 bytes,
  33 files, 52,522,338 bytes uncompressed, `unzip -t` clean.
- **Asset metadata:** author grimmspring, revision 1.0, modified 2025-02-17.
  Vendor id string carries a typo: "Eirie Kimothala".

## 2. Comes with (evidence on file)
- **Body + anatomy:** G8F standard; shown nude in her own promo. Class: 240 lb
  fat-soft, prominent belly, cellulite, huge butt and thighs — **no free
  equivalent exists** (proven twice: term-based free check + 370+-listing
  visual sweep). Anatomy: NO genital morphs, no genital material slot, no gens
  claim anywhere in the package — anatomy leg rests on the separate DAZ G8F gens
  add-on, as for Shinteo Urbosa / Master Raven. Do not present as
  anatomy-verified until a gens build is checked against her morphed mesh.
- **Morph recipe (exact, from Eirie Kimotahla.duf):** 5 dials only — her own
  Head Morph @1.0 (6,106 deltas, mean 0.56, max 2.18) + Body Morph @1.0
  (16,556 deltas = every base vertex, mean 4.01, max 17.78) + 3 DAZ stock
  eyelash dials @1.0. No third-party morphs, no DAZ base body dials. Full ERC
  joint-following: 1,020 / 1,019 formula outputs across all 170 bones.
- **Skin:** 4× 4096² diffuse maps (face_10, torso_05, legs, arms) + own eye
  (2048²), mouth (2048² JPEG), iris/sclera (2000²) maps with own bump maps
  for eyes/mouth only. Uber Iray 1.1.0.0. Bump on skin = DAZ stock G8F base
  bump at 1.5 (NOT in package — needs Starter Essentials). No normal map.
  Translucency Weight 0, SSS Amount 0. Cellulite mechanism: diffuse-painted
  soft mottling on the thighs/buttocks (measured, see teardown §5) — NOT bump,
  NOT normal, NOT geometry.
- **Rig / toolchain:** G8F skeleton via the DAZ→Blender port (base figure NOT
  in package — Starter Essentials required).
- **Animations / poses shipped:** 3 static standing poses (bone rotations
  only, no morph content), shipped twice (identical hashes under Characters/
  and Poses/). No walk/idle/combat. No expression morphs.
- **Physics package shipped:** none. No jiggle/bone-physics data.
- **Hair / outfits / accessories / makeup / tattoos:** NONE in the package.
  No hair mesh, no clothing, no separate makeup/tattoo maps.
- **Skin.duf anomaly:** `Eirie Kimotahla Skin.duf` binds NO textures to any
  channel (verified twice) — the working skin lives in the main character
  .duf. Do not treat Skin.duf as a standalone skin source.

## 3. Doesn't have / blockers
- **D0 BLOCKED (2026-12-08):** no Genesis 8 Female base figure
  (`Genesis8Female.dsf`) on this machine; Starter Essentials download lane
  (browser task bca63bd0) has not landed it. No DAZ → Blender build possible
  until the base lands. Honest D0 artifact instead:
  `~/workspace/xxxsl-review/signings2/ingame-d0-eirie-BLOCKED.png` (vendor
  reference only, labelled NOT an in-engine capture).
- Boss's criteria (2026-12-08): the mature face is NOT required — authored
  cellulite skin, the shape, detail and quality are what matter.
- DAZ Interactive Licence (§4) on the G8F base content: open, boss's call,
  not bought. Do not ship DAZ mesh until bought.
- Base bump/specular maps (`G8FBase*MapB/S`) NOT in package — skin loads
  diffuse-only without Starter Essentials. Partial copies exist in
  `signing-staging/_work/yen_tex/textures/` (torso base maps still missing).

## 4. Can be added (from what we hold)
- Standard pool once the base lands + D0 passes: attire-system registration +
  team kit (`kits-logos/` covers all 13 teams), CMU batch 1 (114 clips) +
  batch 2 via the universal retarget system, donor features (additive,
  physique-locked, per `FEATURE_HARVEST_STANDARD.md` — best rig/dials/physics:
  Roku (gifdoozer); best expressions: Valentina 207 FACS), and the held physics
  packages slated for ALL league models (Jolt 5.5.0 at runtime; Wiggle Bones /
  EXea Jiggle / Jiggle Physics / JiggleKit at build — full list in
  `roku-gifdoozer.md` §4). Component library not yet landed in repo — PROVISIONAL.
- Her body/head morphs are reusable as donor dials (physique-locked additive
  use only — never overwrite another girl's shape).

## 5. Spectrum filing
- Lane: BBW fat-soft + mature filing · white/European — `SPECTRUM_FILING.md`
  (picture-judged where a picture exists; otherwise VISUAL UNVERIFIED).

## 5. Customization map (2026-12-09, full record in docs/EIRIE_TEARDOWN.md §12)

- **Her dials:** Body Morph and Head Morph are independent percent dials
  (0–100%, step 1%, clamped as authored; Blender shape-key values can pass
  1.0 — record any value used). Lash dials (base pack) independent.
  Nothing fused; morphs, skin and lashes re-dial or replace separately.
- **Stacking:** all G8F morphs are deltas on the same 16,556-vert base, so
  component dials add on top of her sculpt, never overwrite: SY 200 G8 set
  (in repo), Gymbo pair (in repo — pulls her toward muscle over fat, the
  boss's call), Bimbo Lips (in repo components feed). Same additive rule
  as the Menat component pilot.
- **Hair:** she ships NONE — her D0 is bald by source truth. Vendor promo
  hair is Cleo Hair for G3/G8F (not in the library). Her head morph is
  small (max 2.18 cm), so any G8F-fit donor hair conforms via Auto-Follow
  / wrap transfer (docs/FITTING_SYSTEM.md). No hair assigned yet — boss
  pick from the donor pool.
- **Attire:** she ships no clothing; every piece is a per-physique fit job
  through docs/FITTING_SYSTEM.md (heavy-stack case: belly shelf + thigh
  volume; vendor warns of clipping in stock poses). Bikini base pattern:
  OctoStash Mandy Bikini (boss's pick), refit per body. All
  PARTS_TAXONOMY slots open on her; fitted variants register as additional
  attire entries, originals untouched.
- **Physics spec:** docs/EIRIE_TEARDOWN.md §13 — Jolt/active_ragdoll
  15-bone layer (DAZ slot map) + SpringBoneSimulator3D soft-body chains
  scaled to her mass class (breast via base-rig pectorals; butt/belly via
  build-time additive spring bones; stiffness/drag/gravity/radius table
  in the teardown). Proof (pilot-pattern test + motion contact sheet)
  lands with her build.
