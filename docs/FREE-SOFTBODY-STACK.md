# Free parts hunt — SquishyFX $15 equivalent stack (Worker A, Dec 11 2026 ~17:13 CST)

Goal: free stack = SquishyFX ($15 full) equivalent. Nothing paid bought, no sign-in cards sent.
Source catalogue read: `SOFT-BODY-CATALOGUE.md` in this folder.

## Disc probe — FAILED, so NO downloads pulled this pass
- 10 MB urandom probe into `~/workspace/` → `Disk quota exceeded`. Per brief: stop downloads.
- Nothing was downloaded (0 bytes pulled), even though several parts below are <100 KB.
  Pull them after disc room is freed; exact routes/sizes are named per part.
- Pirate/repost sites surfaced in search (gfxplugin, vfxmed, zonegfx, 3dcghub, heroturko,
  madbax) offering the paid SquishyFX/SpringFX full versions "free" — NOT used, not linked
  as a route. Only maker/store/extension-registry routes below.

## Table

| Part | Source (maker/store) | Licence | Cost | Limits / what free actually is | Got or owed |
|---|---|---|---|---|---|
| SquishyFX Free (limited) | auron3d, Superhive: https://superhivemarket.com/products/squishyfx (docs: https://superhivemarket.com/products/squishyfx/docs) | Commercial (Superhive product licence; not GPL-stated on page) | $0 free variant; Full $15.00 (price range shown $0.00–$15.00) | See §1 — page does NOT name which effects free includes | OWED: browser + Superhive account checkout of $0 variant |
| SpringFX Free | auron3d, Superhive: https://superhivemarket.com/products/springfx/faq + docs https://superhivemarket.com/products/springfx/docs | Commercial | $0 free variant; Full $15.00 | Rotation springs only, up to 10 bones. Full adds location springs, collisions, wind, groups, presets, **baking**, compiled solver, PhysBones export, lifetime updates | OWED: same Superhive browser/account step |
| JiggleKit Free 1.0.4 | Mendbox Studio: https://mendbox.gumroad.com/l/jigglekit-free ; https://mendboxstudio.com/free ; docs https://mendboxstudio.com/docs/jigglekit ; also BlendKit + GitHub (source) | Add-on code GPL-3.0-or-later (maker: "licensed GPL 3 or later, in line with Blender"); free edition source on GitHub | $0 (full $12 launch to Dec 24 2026, then $15 — Jay's call, not bought) | **8 simulated bones/file, bake ≤250 frames** (~10 s @24 fps). Everything else same code: one-click create+weights, live preview, 8 presets (chest/belly/hips/ears/hair/tail/cloth/accessory), sphere/capsule colliders, bake to NLA/action, FBX/glTF export of baked action. Not a trial, does not expire. Rotation-only, no stretch/soft mesh, no mesh/self collision, one-way. Blender 4.2–5.x, Win/mac/Linux, pure Python+numpy | OWED: pull after disc room — Gumroad route needs $0 checkout + email; GitHub route = latest release .zip under Assets (no email). Exact GitHub repo URL was not in fetched page text — get it from the mendboxstudio.com/free card link in browser, do not guess |
| Jiggle Physics 4.5.3 (Blender ext.) | naelstrof, https://extensions.blender.org/add-ons/jiggle-physics/ ; source github.com/naelstrof/blender-jiggle-physics (fork of shteeve3d Wiggle 2, Verlet solver from Unity Jiggle Physics) | GPL-3.0-or-later (extensions registry snapshot `ext.json` in this folder) | $0 | No bone/bake cap stated. Stretch+squash, scaled-empty collision good, mesh collision limited, no bounce/friction. **Turns itself off during render — must bake first.** Needs loc+rot keyframe = rest pose. Connected bones can't stretch. Blender 4.2+ | OWED: 33,029-byte zip in registry snapshot — install via Blender Edit>Preferences>Get Extensions (search "Jiggle Physics") once disc room exists; earlier curl to CDN was blocked, UI route is the proven one |
| Wiggle Bones 1.1.2 | Hans_Xwh, extensions.blender.org/add-ons/wiggle-bones/ | GPL-3.0-or-later | $0 | Springy bone rigid bodies, collision mesh/collection, friction/bounce/stick, bake (per catalogue) | **GOT** — already installed `~/.config/blender/5.2/scripts/addons/wiggle_bones` (verified on disk this pass) |
| Wiggle 2 variants | shteeve3d lineage; registry wiggle_2 2.4.2, 89,885 B, GPL-3.0-or-later, Blender 4.2+ | GPL-3.0-or-later | $0 | — | **GOT** — `wiggle_2_pr116.py` + `wiggle_2_ultimate.py` in Blender 5.2 addons (verified); 4.2 has `wiggle_2.py` |
| Exea Jiggle 1.1.0 (extra find) | extensions.blender.org/add-ons/exea-jiggle/ (registry snapshot) | GPL-3.0-or-later | $0 | Not researched deeper this pass; 60,621 B, Blender 4.2+ | OWED/optional: same Get Extensions route |
| Geometry Nodes squish (own GN) | Blender built-in nodes; tested this lane on Eirie (proof MP4 in this folder) | Blender GPL | $0 | Blender-live only; bake to shape keys/clips for game. Collider-sphere press + smoothstep falloff proven; no mutual soft-soft, no slap wave yet | **GOT** (proof in folder) |
| Blender Soft Body + Collision | Blender built-in (Physics modifiers) | GPL | $0 | True sim, bakeable/cache; slow on dense girl meshes, goal/springs tuning; collision objects needed | **GOT** (in Blender) |
| Blender Cloth (+ pin group) | Blender built-in | GPL | $0 | Cloth strip can drive jiggle bones then bake+delete strip (Mendbox guide method, tested 4.2/5.2); good for hair/cloth flaps, not flesh volume | **GOT** |
| Mesh Deform / Surface Deform / Lattice | Blender built-in deform modifiers (cage / surface-follow / lattice cage) | GPL | $0 | Cage = cheap soft volume proxy: sim the low cage, girl mesh follows; bind cost, cage must enclose region | **GOT** |
| Corrective Smooth | Blender built-in | GPL | $0 | Smooths while preserving volume — the anti-crush cleanup after squish/armature; SquishyFX docs use same idea on displacement | **GOT** |
| Laplacian Deform / Laplacian Smooth | Blender built-in | GPL | $0 | Anchor-point shape-preserving deform / noise reduction with minimal shape change; good for posed flesh settle, not live physics | **GOT** |
| Godot SoftBody3D | Godot built-in: https://docs.godotengine.org/en/stable/tutorials/physics/soft_body.html ; class https://docs.godotengine.org/en/4.4/classes/class_softbody3d.html | MIT (Godot) | $0 | See §5 — known bugs warning, Jolt more robust | **GOT in engine, NOT wired** on girls yet |
| Godot SpringBoneSimulator3D | Godot built-in SkeletonModifier3D | MIT | $0 | Inertial wavering for hair/cloth/tails, returns to pose; per-joint stiffness/drag/gravity, SpringBoneCollision3D children; no branched (Y) chains; scaled skeleton breaks it | **GOT in engine**; catalogue says spring bones already live on Eirie — verify which node before duplicating |

## 1. SquishyFX free limited — exactly what the page says / doesn't say
Fetched Superhive product page + full docs (v3.49.0) as text, no sign-in.
- Product page "What's included": *Full SquishyFX toolkit with all effects, Slap Wave and
  presets; Blender 4.2 LTS to 5.3, Win/mac/Linux; free lifetime updates; **Free limited
  version available so you can try it risk-free**.* Price $15.00, range $0.00–$15.00.
- **The page and docs do NOT name which of the six effects (Squish, Squish & Inflate,
  Squish Organic, Fat Jiggle, Ripple, Penetration), Soft Bodies mutual contact, Slap Wave,
  14 presets, bake-to-shape-keys or Alembic/OBJ/PC2 export are in Free vs Full.** Docs
  (2,942 lines fetched) contain no free/full split at all. Do not claim a split until the
  $0 variant description is read at checkout.
- Full (for the bar): Geometry Nodes + Python handlers, live viewport, vertex-group masks
  (incl. bone-weight/DAZ masks for Fat Jiggle), self-contact, mutual Soft Bodies, slap
  wave auto-hit detection, bake to shape keys, export Alembic/OBJ seq/PC2. Pure
  Python/GN, no compiled code; install = Get Extensions > Install from Disk > zip.
- **Download step that needs browser + account:** Superhive $0 variant checkout — select
  Free variant on the product page, check out (Superhive account sign-in), then order
  download page gives the zip (or drag-and-drop/token repository route like SpringFX docs
  describe: connect Superhive account to Blender once, token from order page). A generic
  subagent cannot do this; parent browser lane can, with Jay's standing Google sign-in
  rule if offered. No payment for the $0 variant; Full $15 stays Jay's call.

## 2. JiggleKit Free — best free bone-jiggle pull
Limits are honest and small (8 bones / 250-frame bake) but every feature is in, files
open in full version, and 8 bones covers e.g. 2 breast + 2 glute + belly + 2 hair + tail
per file for a bake pass. Routes: Gumroad ($0 + email), BlendKit, GitHub release zip
(source included, GPL). Pull GitHub zip first after disc room — no email, small Python
extension. Exact repo URL owed from the mendboxstudio.com/free card (not in fetched text).

## 3. SpringFX free — truly free, but try-before-buy shaped
Yes $0, no expiry stated, but rotation-only ≤10 bones and **no baking, no collisions,
no location springs** in Free (Superhive FAQ verbatim split). Without bake it cannot
ship motion to Godot — its free value is feeling the solver on a rig, not production.
Wiggle Bones / Jiggle Physics / JiggleKit Free all bake for $0, so SpringFX Free is the
weakest free part here despite the compiled solver in Full. Blender 4.5 LTS–5.3 (note:
higher floor than SquishyFX 4.2).

## 4. Jiggle Physics extension — direct route
Registry snapshot in this folder (`ext.json`) lists jiggle_physics 4.5.3, 33,029 B,
GPL-3.0-or-later, Blender ≥4.2.0, archive on extensions.blender.org. Catalogue notes
curl to that CDN was blocked ("Your request was blocked") — so route = Blender UI
Get Extensions install (or browser download of the zip), after disc room. Source:
github.com/naelstrof/blender-jiggle-physics. Note: github naelstrof/JigglePhysics is
the Unity original, not this Blender fork.

## 5. Built-ins + Godot facts (the $0 floor that already covers most of SquishyFX)
- Blender: Soft Body/Cloth = real sims (bake/cache); Mesh/Surface Deform + Lattice =
  cage proxies; Corrective Smooth = volume-preserving cleanup; Laplacian Deform =
  shape-preserving anchor deform; GN squish already proven on Eirie in this lane.
  Missing vs SquishyFX Full: one-click mutual soft-soft contact, slap-wave auto hits,
  penetration grip, 14 tuned presets, exact-contact no-clip solver — those are the $15.
- Godot SoftBody3D: `simulation_precision` default 5 (docs: keep above 5 or it may
  collapse; higher = better + slower), `linear_stiffness` 0.5, `damping_coefficient`
  0.01, `pressure_coefficient` 0.0 (internal pressure; >0 on a non-closed mesh = flies
  like a plastic bag), `total_mass` 1.0, pinned points via `set_point_pinned()` with
  optional BoneAttachment3D attachment (do NOT parent SoftBody3D under the attachment).
  Docs warn: many known bugs, not for gameplay-critical use; Jolt soft bodies more
  robust than GodotPhysics3D; smoother at high fps needs higher physics ticks (cost).
  Fit for XXXSL: belly/butt/breast volume proxies pinned to skeleton, visual only,
  Jolt on — wire + prove moving before claiming.
- Godot SpringBoneSimulator3D (built-in): live in-game jiggle that returns to pose,
  per-joint stiffness/drag/gravity + collision children — this + hit impulse is the
  live tackle/ball-hit answer; mesh squish stays baked clips.

## Free stack verdict (= SquishyFX $15 equivalent, $0)
GN squish (contact press) + Wiggle Bones/Jiggle Physics/JiggleKit Free (bone jiggle,
bakeable) + Soft Body/Cloth/Mesh Deform cage (volume) + Corrective Smooth (cleanup)
in Blender, baked to shape-key/action clips; SpringBoneSimulator3D + SoftBody3D
(visual, Jolt) + hit impulse live in Godot. Gaps vs paid: mutual soft-soft one-click,
slap wave, penetration, presets, SpringFX compiled solver/collisions/bake.
Owed pulls after disc room, in order: (1) Jiggle Physics via Get Extensions (33 KB),
(2) JiggleKit Free GitHub zip, (3) Superhive $0 SquishyFX + SpringFX via browser lane
(read Free variant text at checkout — that settles §1's unknown), (4) Exea Jiggle optional.
