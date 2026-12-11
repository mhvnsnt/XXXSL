# SquishyFX paid ($15) vs free — deep inventory (Worker D, Dec 11 2026 ~17:19 CST)

Jay's question: what does paid SquishyFX do, everything that comes with it, and how do we
get all those things free? He might buy ($15, has the money) but won't if the free limited
version + free stack covers it.

Sources fetched as text only, no sign-in, nothing bought/downloaded:
- Product page: https://superhivemarket.com/products/squishyfx (crawled 2026-12-11)
- Full docs v3.49.0 (2,942 lines): https://superhivemarket.com/products/squishyfx/docs
- Bundle page: https://superhivemarket.com/bundles/springfx--squishyfx--ganzofx
- auron3d creator listing + SpringFX FAQ + GanzoFX/ShapeKeyFX pages (search text)
- Lane files read first: `FREE-PARTS-HUNT.md`, `SOFT-BODY-CATALOGUE.md` (this folder)
- Pirate/repost sites offering the paid tool "free" surfaced in search — NOT used, not a route.

## Verdict up front (plain)

**Don't buy yet. Try the free limited version + free stack first — it covers the game.**
SquishyFX is Blender-only. It does NOT run live in Godot/XXXSL; anything it makes reaches
the game as a baked shape-key clip / cache, same as our free GN squish. Live in-game jiggle
is spring bones + hit impulse either way, paid or not. So the $15 buys **Blender-side
convenience and polish**, not a new in-game capability.

What $15 actually buys that free does not (the real gaps, §3):
1. **Soft Bodies mutual contact** — two meshes squish *each other*, both give way, one clean
   flat contact face, volume kept, 4 clicks. No free one-click equivalent.
2. **Self Contact** — cleavage/folds/belly-fold on the *same* mesh solved cleanly.
3. **Fat Jiggle's reference shapes + hit-strength** — soft touch = soft wobble, slap = big
   wobble, contact area moves most, settles like flesh, no noise; works straight off
   bone-weight/DAZ masks. Free bone jiggle moves bones, not flesh shapes.
4. **Penetration grip** + **Slap Wave auto hit-detection** + **Auto Squish** (static contact
   sculpted into a shape key) — each doable free by hand, none one-click.
5. **14 tuned presets, exact no-clip contact, lifetime updates, maker support.**

Everything else — basic squish, inflate, ripple, jiggle, masks, bake to shape keys,
Alembic/OBJ/PC2 export, colliders — the free stack already does, some of it already
installed/proven in this lane. If Jay later wants the hug/breast-against-breast and
slap/fat polish without hand-building it, $15 is cheap for that; it is a time/polish buy,
not a capability gate. Bundle math in §4 if he buys at all.

**One unknown that could change this:** what the **free limited SquishyFX** includes is
published nowhere fetched (product page + full docs name no free/full split). If free
includes e.g. Squish + Fat Jiggle, the case to buy gets weaker still. Settling it needs
the browser lane to read the $0 variant text at Superhive checkout (account sign-in) —
named in FREE-PARTS-HUNT §1. Do that before spending.

## 1. What paid SquishyFX is (v3.49.0)

- Maker auron3d, Superhive. **Full $15.00, free limited variant $0** (range $0.00–$15.00).
- Blender 4.2 LTS–5.3 (tested 4.2/4.3/4.4/4.5/5.0/5.1/5.2/5.3), Windows/macOS (Intel+Apple
  Silicon)/Linux. **Free lifetime updates.**
- Pure Python + Geometry Nodes, no compiled code, no internet, one Files permission (custom
  presets). Install: Get Extensions > Install from Disk > `SquishyFX_v3.49.0.zip`; N-panel tab.
- Live in viewport, renders without baking, non-destructive modifier stack (disable = mesh
  exactly as was), stackable with other modifiers, placed after Armature / before Subdivision.
- One collision core for all effects: dual-probe inside test, wrap core for thin colliders
  (fingers/palm, per-finger push axis, volume ring, fold relax), flesh-conform for broad
  contact, **Exact Contact** final pass (≥1.5 mm skin kept, no clipping), skin ramp (grazing
  touch deforms ~nothing, no suction on release), density-aware smoothing.
- Impulse system (Python frame handlers): hit strength from closing speed — gain 0.38 @
  0.2 m/s, 0.73 @ 0.5, 1.0 @ 1 m/s, cap 1.16; up to **3 simultaneous hits** each with own
  impact point/direction/energy/clock; deterministic (envelope resets on play/bake);
  bake/render/playback match (docs: bake reproduces playback to 0.005 mm; 3.49 test run
  bake+render = playback to 0.000 mm on a rigged character, Blender 5.2 + 5.3).
- Performance: cost ~nothing when no collider in reach (whole effect skipped); work region
  = masked verts + collider neighbourhood only, tight mask = cheaper. Measured: Fat Jiggle
  ~10 ms/frame moving; Self Contact ~200 ms/frame with contact, ~60 ms soft-but-no-contact
  (17.8k-vert character — by far the most expensive stage); Soft Bodies two 17.8k-vert DAZ
  characters +~22 ms/frame for both; Slap Wave 38 ms/frame on 130k-vert mesh / 65k zone.
  Motion effects gated on playback (Live Interactive + Preview scrub exist for dragging).

## 2. Everything in the paid box, mapped to free

Legend: **covered** = free does it now · **partial** = free does a rougher/manual version ·
**gap** = no real free equivalent (one-click quality). Free parts per FREE-PARTS-HUNT.

| # | Paid item (evidence) | Free equivalent | Verdict |
|---|---|---|---|
| 1 | **01 Squish** — pure compression, exact dent + volume ring, live, no playback | Own GN squish (proven on Eirie, proof MP4 in lane) + Corrective Smooth; Blender Soft Body/Cloth sim | **covered** (quality: paid exact-contact/no-clip is cleaner — see #18) |
| 2 | **02 Squish & Inflate** — pushed-in volume inflates rest of mesh, shared volume budget | GN squish + inflate term (bulge ring already; whole-mask inflate = extra node work); Mesh Deform cage + pressure | **partial** — buildable in GN, not built/tuned yet |
| 3 | **03 Squish Organic** — skin tension, travelling raised rim, concentric creases, velocity/jiggle terms | GN rim/crease approximation; sculpted corrective shape keys | **partial/gap** — look is specific; no free preset does rim+wrinkles live |
| 4 | **04 Fat Jiggle** — hit-strength reactive, 5 hand-made reference fat shapes, motion centred on hit, other cheek echoes ~15%, Pass Hits On, Normalize Mask (bone-weight/DAZ masks peak ~0.17 work out of box), Sustain/Preview | Bone jiggle: Wiggle Bones 1.1.2 (installed), Wiggle 2 (installed), Jiggle Physics 4.5.3 (owed, 33 KB), JiggleKit Free (8 bones/250-frame bake, owed); Godot SpringBoneSimulator3D live | **partial** — free jiggle is real and bakeable, but moves bones as blocks; flesh-shape wobble + hit-strength scaling is the paid polish |
| 5 | **05 Ripple** — waves from exact impact point, ring out after collider leaves, optional Fat tail, 3-hit slots | Blender Wave modifier (vertex-group masked); GN ripple; Rikolo technique by hand (see #8) | **partial** — wave yes, auto impact anchoring + hit-strength no |
| 6 | **06 Penetration** — opening dilates/grips around inserted collider, no clip, clench pulse, wetness attribute | GN push-out-of-collider (our squish core) + sculpted shape keys; Lattice cage | **gap** (one-click grip/clench); manual approximation only |
| 7 | **Soft Bodies mutual** (since 3.28) — meshes with effects squish each other, Yield/Volume/Bulge/Cushion, 4-click setup, measured 0 penetration, 99.6–100% volume, pops ≤0.79 mm | Blender Soft Body + Collision both ways (slow, tuning-heavy on dense girls); two GN squishes cross-wired (dependency cycle — docs measured one side deforms, other doesn't); Godot SoftBody3D (visual, buggy per Godot docs, Jolt better) | **gap** — the single biggest paid-only capability |
| 8 | **Slap Wave** (3.49 new) — auto-detects every collider hit (NLA included, Recalculate Hits), plane-sweep or expanding-sphere trigger, Speed m/s, stacks with Fat Jiggle, bakes exact | Docs themselves: it is **Rikolo's technique / free RippleMaker addon, made automatic** — Vertex Weight Proximity + Mix + Displace + Corrective Smooth, all Blender built-ins. Manual trigger keying = same look | **partial** — technique free; auto hit-detection/timing is paid convenience |
| 9 | **Self Contact** — same-mesh soft-vs-soft (cleavage, folds, inner thigh), measured crossing faces 94→9, deepest overlap 1.2 mm | Blender Cloth/Soft Body self-collision (sim, slow); sculpted correctives; GN push-apart hack | **gap** (clean live version); sim route exists but heavy |
| 10 | **Auto Squish (Sculpt)** — static contact → shape key, volume kept to 0.1 cm³, un-posed through rig (error <0.001 mm, Genesis 8.1 / 290 keys) | Sculpt by hand; GN squish on posed mesh + bake current frame; Shrinkwrap/projection tricks | **partial** — result reachable, one-click rig-correct version is paid |
| 11 | **14 presets** — named on page: Soft Flesh, Memory Foam, Glute Jiggle, Heavy Fat, Squishy Jelly, Water Surface, Bouncy Rubber "and more"; docs also name **Glute** (Ripple+Fat). **Other 6 names published nowhere fetched** (older page said 12). Custom preset save/apply/delete included | JiggleKit Free 8 presets (chest/belly/hips/ears/hair/tail/cloth/accessory); own GN parameter sets saved as node groups | **partial** — presets are tuned numbers, not capability; free has its own |
| 12 | **Bake to Shape Keys** — delta-only bake (armature/morphs cancel, never double-baked), range/step, Bake Current Frame, disable-after-bake | Blender built-in: shape-key-from-object per frame / GN bake / scripted delta bake; JiggleKit bake to NLA/action; Wiggle bake | **covered** (paid delta trick is cleaner; free route standard) |
| 13 | **Export Alembic / OBJ sequence / PC2** — exact viewport replay, multi-format one pass, target presets (Unreal/DAZ cm ×100, Godot/Unity metres, Y-up −Z fwd), sequence JSON, world/object space, selected objects | Blender built-in Alembic export + OBJ export (sequence = script/loop); Mesh Cache modifier reads PC2; glTF shape-key clips = our actual Godot route (exporter rule) | **covered** for our pipeline — Godot girls ship as GLB morph clips, not Alembic/PC2; paid export matters for Unreal/DAZ handoff, not XXXSL |
| 14 | **Masks** — vertex-group feathered masks, Combine Groups (union/add), Mask from Selected Bones (Pose Mode), Normalize Mask for low-peak DAZ/bone weights | Vertex groups are Blender built-in; merging groups / bone-weight→group = built-in operators + small script; GN mask input already in our squish | **covered** (paid = fewer clicks) |
| 15 | **Colliders** — any mesh collection/object, animated/parented/rigged, auto-orient flipped/open meshes, generator (capsule/spherical capsule/sphere/cylinder/box/convex hull, fit-to-selection), **Bone Colliders** (capsule per selected bone, mirror, auto-assign) | Blender primitives + bone-parenting by hand; Wiggle Bones collision mesh/collection; JiggleKit sphere/capsule colliders; Godot SpringBoneCollision3D | **partial** — colliders free; auto bone-capsule generation is paid convenience |
| 16 | **Hit-strength reaction** — impulse envelope, closing-speed gain curve, 3 slots, relative velocity (body-into-collider = collider-into-body) | Spring bones/Jiggle Physics react to motion naturally (physics); GN squish is positional only unless handler added | **partial** — physics free parts already scale with hit; GN flesh effects don't yet |
| 17 | **Live viewport, no bake to render, deterministic** | GN squish live in viewport; Wiggle/Jiggle live; Jiggle Physics turns off at render (must bake); Blender sims need cache | **covered** mostly (one free part needs bake-first) |
| 18 | **Exact Contact no-clip solver** — collider points vs flesh + flesh vs colliders, iterated, 1.5 mm skin, anti-tunnel fingers | GN push-out (ours) can clip/tunnel at deep/fast contact; Soft Body collision steps | **gap** in quality — this is the "just works" feel |
| 19 | **Performance engineering** — reach skip, work-region cut, density-aware smoothing, one evaluation/frame | Tight masks + before-Subdivision placement = same discipline by hand; free sims slower | **partial** — discipline free, automation paid |
| 20 | **Panel/operators** — one N-panel, Apply Effect, Rebuild Effects after update, dependency-cycle warnings, stack placement auto | Hand-built GN groups + modifier stack management | **partial** — pure convenience |
| 21 | **Free lifetime updates + maker support** — 3.28 Soft Bodies, 3.49 Fat Jiggle rebuild + Slap Wave + Blender 5.3 all landed as updates | GPL free parts update via registry/GitHub; no support desk | **gap** — ongoing development is part of the $15 |
| 22 | **Free limited version** — exists, $0 variant; **contents unpublished** in page/docs fetched | — | **unknown** — read $0 variant at checkout before buying (browser lane) |

Score: covered 5 (#1,12,13,14,17) · partial 11 · gap 5 (#6,7,9,18,21) · unknown 1.
The gaps cluster exactly where Jay's eye is: bodies pressing bodies, cleavage/folds,
grip, slap/fat polish, no-clip cleanliness.

## 3. What the $15 buys, honestly split

- **Capability free truly lacks:** Soft Bodies mutual (#7), Self Contact (#9),
  Penetration grip (#6), exact no-clip contact (#18), Fat Jiggle flesh shapes (#4 polish half).
- **Convenience/one-click:** Slap Wave auto-hits (#8, technique is free Rikolo/RippleMaker),
  Auto Squish (#10), bone colliders (#15), mask combining (#14), delta bake (#12),
  export targets (#13), panel (#20), performance automation (#19).
- **Presets/support/updates:** 14 presets (#11), lifetime updates + support (#21).
- **Not bought at any price here:** live in-game squish. Blender-only tool; XXXSL live
  motion stays Godot spring bones + SoftBody3D (visual) + hit impulse, and baked clips
  ship via the standard glTF exporter either way. Paid does not change the game runtime.

## 4. Bundle / sibling prices (if Jay buys anything)

From auron3d creator listing + product pages fetched Dec 11:
- **SquishyFX $0–15.00** · **SpringFX $0–15.00** (bone physics, compiled solver;
  Free = rotation springs ≤10 bones, no bake/collisions/location springs — FAQ verbatim;
  Full adds those + wind/groups/presets/baking/PhysBones export/lifetime updates) ·
  **GanzoFX $11.99 sale / $14.99 list** (procedural chain rigs + snap-in sockets for any
  bone — tails/tentacles/hoses, plug/key/magazine seating; GPL-3.0-or-later) ·
  **ShapeKeyFX $15 sale / $20 list** (sculpted shape-key hit animation: timed hits,
  rebound/jiggle/ripple, 8 material presets Belly/Glute/Breast/Thigh/Muscle/Fat/Face/Rubber,
  Alembic/OBJ export; **not in the bundle**).
- **Bundle SpringFX + SquishyFX + GanzoFX = $24.99** (vs $15+$15+$11.99 = $41.99 separate
  at sale prices; saves ~$17). Bundle page confirms the three tools, no ShapeKeyFX.
- Free cover for siblings: SpringFX ≈ Wiggle Bones + Jiggle Physics + JiggleKit Free
  (all bake; SpringFX Free can't) — compiled-solver speed/zero-footprint is its paid edge.
  GanzoFX ≈ Spline IK + constraints/drivers by hand. ShapeKeyFX ≈ keyframed shape-key
  curves + Wave/GN ripple by hand. None is a gate for XXXSL.

## 5. Recommended order (no spend first)

1. Browser lane: Superhive $0 SquishyFX (+ SpringFX) checkout, **read the free-variant
   text** — settles #22, the one unknown. Google sign-in click-through per standing rule.
2. Pull owed free parts after disc room (FREE-PARTS-HUNT order): Jiggle Physics 33 KB,
   JiggleKit Free GitHub zip.
3. Build the two cheap GN upgrades free: Squish & Inflate term (#2) + manual Rikolo
   slap-wave stack (#8) on a league girl, proof moving.
4. Only then, if hug/mutual + cleavage + fat/slap polish still look short in proof video,
   buy — and if buying, the **$24.99 bundle** beats $15 SquishyFX alone only if SpringFX
   compiled bone physics will actually be used; otherwise SquishyFX $15 alone.
   Jay's call either way; nothing bought this pass.
