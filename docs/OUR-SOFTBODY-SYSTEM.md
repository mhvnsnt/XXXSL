# OUR OWN SOFT-BODY SYSTEM — design (Worker E, Dec 11 2026 ~17:19 CST)

Jay: combine everything into our own even better version, research more to pull
in/wire up, name the whole pipeline as our own thing, maybe sell it once built
really good, federated from all these other things.

Read first: `FREE-PARTS-HUNT.md`, `SOFT-BODY-CATALOGUE.md`, `GODOT-SOFTBODY.md`
(this folder). This doc designs on top of them; it does not repeat their proof
status. Honest state today: GN squish proof on Eirie exists, Wiggle Bones +
Wiggle 2 installed, Godot SoftBody3D pilot wired but run/proof owed, Jiggle
Physics + JiggleKit Free + SquishyFX/SpringFX free variants still owed pulls
(disc quota). Nothing below claims those are done.

**Not legal advice.** Licence section is plain flags for Jay's call; before
selling anything, a real licence check (lawyer / store terms) is owed.

---

## 1. The idea in one line

One pipeline, two halves, one set of dials:

**Paint softness once in Blender → bake what must be baked → the same dials
drive live jiggle/squish in Godot.** SquishyFX stops at Blender's viewport
(plus baked exports). Ours goes Blender → game, live, with the same presets,
and adds cloth/folds, joint topology, muscle, and style-matching around it.
That end-to-end span is the product. No single free part does it; the
federation does.

## 2. Architecture — three layers, one pipeline

```
LAYER 1  BLENDER AUTHORING (make it look right, offline truth)
  paint masks (vertex groups / bone weights / DAZ-style masks)
  GN squish core (own node groups): collider press + smoothstep falloff,
    bulge/inflate, ripple, slap-wave, mutual soft-soft (to build, §5)
  bone jiggle: Wiggle Bones / Jiggle Physics / JiggleKit (bakeable)
  volume truth: Soft Body / Cloth / Mesh Deform cage / Lattice
  muscle layer: FlexForge-style helper muscles (evaluate, §4)
  cleanup: Corrective Smooth (volume-keeping), Laplacian
  cloth/folds: 2AM fabric technique for clothing + fold sculpt passes
  topology gate: Ushiyama joint segmentation check (elbow/knee/finger
    one-direction joints) before any sim — bad topology = bad squish
        |
LAYER 2  BAKE / EXPORT (the bridge — this is our glue, our value)
  bake to: shape-key clips, bone actions (NLA), PC2/Alembic/OBJ seq
  export GLB via Blender's own glTF exporter only (exporter rule:
    morphs ON, counts verified vs source — never a homemade exporter)
  sidecar preset file (JSON): per-region dials travel with the model —
    stiffness, damping, gravity, radius, mass, pressure, mask names,
    collider list, LOD distances. One dial set, read by both halves.
  VRM spring-bone block written too (VRMC_springBone) so avatars carry
    their jiggle into VRM apps — free interop nobody in this lane offers
        |
LAYER 3  GODOT LIVE (make it move in game, cheap)
  SpringBoneSimulator3D (built-in) — hair/cloth/tail/breast/glute lag
  SoftBody3D proxies on Jolt (breast/belly/butt closed volumes, pinned)
  hit impulse: one call site — ball/tackle hit drives soft impulse +
    spring-bone offset together (per GODOT-SOFTBODY.md design)
  baked clips for true mesh squish per move (tackle, hug, press)
  LOD: sim off beyond camera distance; 3 volumes × 21+ girls is real cost
  optional later: own XPBD solver as GDExtension (§4) for two-way
    flesh-vs-world pushback that SoftBody3D proxies can't do well
```

Rule that keeps it one system, not a pile: **the preset sidecar is the
contract.** Every part reads/writes the same region dials. A preset tuned in
Blender ("Heavy Fat", "Glute Jiggle") means the same thing live in Godot.

## 3. What each federated part does (free stack, from FREE-PARTS-HUNT)

| Part | Job in our system | Licence | Sell flag |
|---|---|---|---|
| Own GN squish node groups | contact press/bulge/ripple core | our work, built on Blender (GPL host) | see §7 Blender rule |
| Wiggle Bones 1.1.2 (Hans_Xwh) | springy bone rigid bodies, friction/bounce, bake | GPL-3.0-or-later | GPL — §7 |
| Jiggle Physics 4.5.3 (naelstrof) | Verlet bone jiggle, stretch+squash | GPL-3.0-or-later | GPL — §7 |
| JiggleKit (Mendbox) | one-click bones+weights, 8 presets, colliders, bake | code GPL-3.0-or-later; free tier 8 bones/250f | GPL — §7 |
| Wiggle 2 variants | legacy bone jiggle already installed | GPL-3.0-or-later | GPL — §7 |
| Blender built-ins: Soft Body, Cloth, Mesh/Surface Deform, Lattice, Corrective Smooth, Laplacian | volume truth, cages, cleanup | GPL (Blender) | using ≠ shipping Blender — §7 |
| Godot SoftBody3D + SpringBoneSimulator3D | live volumes + live bone lag | MIT (Godot) | SAFE to sell on |
| Jolt Physics (in Godot) | robust soft/rigid solving | MIT | SAFE |
| SquishyFX / SpringFX (auron3d, $15 ea) | reference bar only; free variants to study feel | commercial store licence | NOT ours to ship/resell |

## 4. More research pulls (new this pass — source + licence named)

- **PositionBasedDynamics / pyPBD** (InteractiveComputerGraphics, Jan Bender)
  — **MIT**, free even for commercial use. XPBD constraints: volume, shape
  matching, FEM-PBD, strain dynamics, rods, SDF collision, Python bindings.
  This is the clean-room-safe solver core if we ever build our own compiled
  bake/live solver: MIT code can go in a sold product with notices kept.
- **Newton** (Linux Foundation; NVIDIA/Disney/Google DeepMind) —
  **Apache-2.0** code. GPU solvers: VBD cloth+soft+r rigid in one solve,
  XPBD, Style3D cloth, MPM. Heavy (Warp/CUDA) — a bake-farm/offline truth
  engine candidate on Kaggle-class GPU, not a phone runtime. Apache = sell-safe
  with notices.
- **NeDO Blender integration** (Ni-zav/nedo-blender) — add-on **GPL-3.0-or-
  later**, upstream NeDO/Newton parts **Apache-2.0**. Neural cloth/soft-body,
  penetration-free, PC2 + shape-key baking, coupled cloth↔soft. Study/pull
  for our game now; for selling, only the Apache upstream ideas/code are
  clean, the GPL add-on wrapper is not.
- **FlexForge** (Blender Extensions) — anatomical muscle meshes on existing
  rigs, pose-driven bulge, bounce bake, glTF/FBX export for Godot/Unity,
  tested Blender 4.2/5.2 → Godot 4.7. Licence not confirmed in fetched text
  (Extensions platform = GPL-family by default assumption — VERIFY before
  any sell use). This is our muscle layer candidate: fat jiggle + muscle
  bulge together is beyond SquishyFX.
- **Godot jiggle addons, MIT**: detomon/wigglebone (SkeletonModifier3D,
  rotation+position wobble, Godot 4.3+, MIT) and yaelatletl/godot-jigglebones
  (MIT). Sell-safe live-layer upgrades over raw SpringBoneSimulator3D where
  we need per-bone control SpringBone lacks (no branched chains etc.).
- **VRM spring bones** (VRMC_springBone spec; UniVRM MIT) — write/read the
  standard block in our export so presets travel to VTuber/avatar apps.
  Spec-following is free; UniVRM code is MIT if ever needed.
- **elasty** (yuki-koyama) — **MIT**, research XPBD elastic/cloth simulator.
  Reference implementation to learn from / lift MIT parts.
- **Flesh Dynamics** (FrostPunchGames, Unity $29.99 / UE $14.99 / Godot
  $14.99, released Nov 2026) — NOT free, NOT ours; named as the live-game
  competitor bar: paint softness, two-way rigidbody interaction, GPU vertex
  deformation. Our Godot live layer must match its feel to be sellable.
  Also the reason "Flesh Dynamics"-like names are taken (§6).
- **Jiggle Lab** (UnityAILab, GPLv3) — measured auto-rig: reads geometry,
  clusters soft tissue, auto-rigs a jiggle bone per mass with derived spring
  values. GPL, but the *idea* (auto-measure → auto-rig) is a feature target:
  one-click setup is where SquishyFX/JiggleKit win today.
- **MuSkeMo / DiffNeuSim** — musculoskeletal research (DiffNeuSim engine
  Apache-2.0 but shipped bodies non-commercial). Reference only; too heavy
  and licence-mixed for the product path.

## 5. Video techniques wired in (from SOFT-BODY-CATALOGUE)

1. **GTA VI Lucia jiggle (Xylo)** — the look bar. Not a tool: a target.
   Acceptance test = side-by-side feel vs that clip (lag, overshoot, settle,
   no rubber-band snap). Every preset judged against it.
2. **SquishyFX Fat Jiggle + 1-click jiggle (Auron3d)** — hit-strength
   reactive fat on bone-weight/DAZ masks; one-click setup. Our targets:
   same mask inputs, same one-click, plus live-in-Godot (they don't).
3. **2AM fabric & folds** — fast fold sculpting for clothing. Wired as the
   clothing pass: folds sculpted/baked where cloth sim is too costly,
   cloth sim only where it must move. Flesh + believable cloth together.
4. **2AM art-style reverse engineering** — measure a target style (GTA VI,
   WWE 2K, anime) into numbers (proportions, shading, motion timing) and
   match presets to it. Wired as style preset packs, not guesswork.
5. **Ushiyama joint segmentation topology** — elbow/knee/finger joints that
   bend one direction cleanly. Wired as a pre-sim topology gate + fix list
   per girl: squish on bad joint loops folds and pinches; fix topology in
   the source file first (exporter rule: fix in source, not in export).

## 6. Better-than-SquishyFX — named honestly

Where we can honestly beat it (once built + proven, not before):
- **Live in game.** SquishyFX is Blender-live + baked export. Ours carries
  the same dials into Godot live (spring bones + soft volumes + hit impulse).
- **Whole body, not just flesh:** muscle bulge (FlexForge lane) + cloth/folds
  (2AM) + joint topology gate (Ushiyama) + style packs (2AM) in one pipeline.
- **Auto-setup:** measure-the-girl auto-rig + auto masks (Jiggle Lab idea,
  our own implementation) vs hand-painting every region.
- **Interop:** VRM spring-bone block + preset sidecar travels with the GLB.
- **Price shape:** free core for our games; sellable pack later (§7 rules).

Where SquishyFX is ahead today and we must not pretend otherwise:
- Mutual soft-soft contact one-click (breast-against-breast, hug) — we have
  GN collider press proven; mutual contact is TO BUILD.
- Slap Wave auto hit-detection, penetration grip, exact-contact no-clip
  solver, 14 tuned presets, wrap-core hand/finger press — TO BUILD/tune.
- Polish: one modifier, live viewport, no bake needed for Fat Jiggle.
  Our stack today is several tools + bake steps. The product work is making
  it feel like one tool.

## 7. LICENCE FLAGS FOR SELLING (plain, not legal advice)

**The Blender rule that shapes everything:** Blender is GPL. Per Blender
Foundation FAQ: art/.blend output you make is yours, full stop. But a
published add-on/script that uses Blender's Python API must be shared under
GPL terms — you may charge for the download, but the buyer gets the source
under GPL with full rights to use/redistribute. So a Blender add-on can be
sold (SquishyFX/JiggleKit do exactly this), but it can never be closed/
proprietary in the "nobody can copy it" sense. Money = download + updates +
support + presets + docs, not secrecy.

**GPL parts — usable in our games now; in a sold product only under GPL:**
- Wiggle Bones, Jiggle Physics, JiggleKit code, Wiggle 2, Exea Jiggle,
  NeDO Blender wrapper, Jiggle Lab — all GPL-3.0-or-later (JiggleKit maker
  states GPL-3-or-later for add-on code).
- What GPL means plainly: if we ship a product containing their code, that
  product's code must be offered under GPL with source. Buyers may legally
  redistribute it free. That kills a closed-source price, not the sale itself.
- Clean routes: (a) sell the Blender half as a GPL add-on pack like everyone
  else (price for convenience/presets/support); (b) replace each GPL solver
  with our own implementation written from the maths/papers (Verlet/XPBD are
  published methods — writing our own solver is clean; copying their code is
  not); (c) keep GPL parts as optional external installs the user fetches
  themselves, our product only talks to Blender/Godot APIs and preset files.
  Route (b)+(c) is the path to a truly proprietary core. Note: even our own
  Blender add-on code, once published, falls under the Blender GPL rule
  above — the proprietary part must live outside Blender (Godot side,
  standalone solver, preset/content packs, service).

**SAFE to build a sold product on (keep copyright notices):**
- Godot engine + SoftBody3D + SpringBoneSimulator3D — MIT.
- Jolt Physics — MIT.
- PositionBasedDynamics/pyPBD — MIT. elasty — MIT.
- detomon/wigglebone, yaelatletl/godot-jigglebones — MIT.
- Newton / NeDO upstream / DiffNeuSim engine — Apache-2.0 (notices; DiffNeuSim
  shipped bodies are non-commercial — engine only, never their bodies).
- UniVRM / VRM spec implementation — MIT / open spec.
- Our own GN node groups, presets, sidecar format, Godot code, docs, videos.
- CC0 assets if used for demos (none named yet — verify per asset).

**NOT ours to ship at any price:** SquishyFX, SpringFX, Flesh Dynamics,
Dynamic Physics/BoneDynamics, Squish by Xeofrios — commercial store
licences; buying a copy lets us use it, never resell/bundle it. Pirate
reposts surfaced in search were not used and are not a route.
**Verify-before-sell list:** FlexForge licence, JiggleKit full-version terms
vs free, Superhive free-variant terms, any preset/demo model licences
(league girls are NOT demo content for a sold product — separate rights).

**Sellable shape that respects all of the above:**
1. Blender pack (GPL, sold download): one-click setup, GN squish, presets,
   topology checker, bake/export bridge. Buyers get source; we sell ease.
2. Godot pack (proprietary-able): live runtime on MIT Godot/Jolt + our own
   XPBD/spring code (MIT parts credited), preset reader, hit-impulse API.
3. Content: style preset packs, demo characters we own rights to, docs/video.
That split is how the money survives the GPL.

## 8. NAME candidates for Jay to pick (collision-checked by search Dec 11)

Taken/avoid: Flesh Dynamics (sold, Unity/UE/Godot), SquishyFX, SpringFX,
JiggleKit, Jiggle Physics, JiggleForge (Unity project exists), FlexForge
(Blender muscle add-on exists — too close to FleshForge), LivingSoft
(sewing software), Squishy Lab (browser toy), Studio Soft Body, MeshAlive.

Candidates (no obvious same-space collision found in search; trademark/domain
check still owed before selling under any of them):
1. **SoftAlive** — plain, says the whole point: soft bodies, alive.
2. **SquishForge** — strong, build-it feel; no collision found.
3. **AliveFlesh** — direct, memorable; no product found.
4. **FleshAlive** — same idea, flesh-first.
5. **BounceForge** — friendly, game-feel; no collision found.
6. **SoftWorks** — clean studio-tool name (generic-word risk, check harder).
7. **BodyBounce** — plain and fun; no software collision found.
8. **TrueSoft Body** — "true soft" promise; check TrueSoft companies.
9. **SquishWorks** — workshop feel; no collision found.
10. **LivingFlesh** — strong, slightly horror-adjacent; no product found.

Recommendation: **SoftAlive** for the whole system (Blender pack + Godot pack
under one name), **SquishForge** if Jay wants the tougher build-tool feel.

## 9. Roadmap to sellable quality (phases + proof gates)

- **Phase 0 — finish the free stack in our game (now).** Pull owed parts
  after disc room (Jiggle Physics, JiggleKit Free, SquishyFX/SpringFX free
  via browser lane), run Godot SoftBody pilot, GN squish on more girls.
  Gate: moving MP4 proof — textured, full body, ball/tackle dent + settle,
  frame-audited. Nothing counts before Jay sees it move.
- **Phase 1 — one pipeline.** Preset sidecar format + reader in Blender and
  Godot; one-click region setup (auto masks from bone weights); bake bridge
  (shape keys + actions + GLB via Blender's exporter, morph counts verified).
  Gate: same girl, same preset, Blender clip vs Godot live side-by-side MP4.
- **Phase 2 — match SquishyFX.** Mutual soft-soft contact, slap wave,
  hit-strength fat jiggle, 14-preset parity, topology gate, cloth/fold pass.
  Gate: feature checklist vs SquishyFX docs, each with moving proof; GTA VI
  bar clip comparison.
- **Phase 3 — clean-room core.** Our own Verlet/XPBD solver (from papers +
  MIT PositionBasedDynamics/elasty parts) replacing GPL solvers in the
  sellable path; GPL tools become optional external helpers only.
  Gate: licence audit table — every shipped file traced to MIT/Apache/ours
  or GPL-with-source; no commercial code inside.
- **Phase 4 — muscle + style.** FlexForge-lane muscle layer (licence
  verified or own build), 2AM style packs, VRM spring-bone export.
  Gate: muscle+fat+cloth moving proof on one girl, full body.
- **Phase 5 — sellable pack.** Name/trademark/domain check, store pages
  (Superhive/Gumroad/itch), docs, demo character we own rights to, support
  plan, pricing vs SquishyFX $15 / Flesh Dynamics $14.99 Godot.
  Gate: fresh-machine install test by someone who didn't build it; refund/
  support terms written; licence notices shipped in the box.

What must be rebuilt clean before selling (summary): any GPL solver code we
want inside a closed product (Wiggle/Jiggle/JiggleKit lineage), FlexForge if
its licence is GPL and we want it closed, and all demo content (own-rights
characters only). Everything MIT/Apache above can stay with notices.

## 10. Sources (this pass)

Lane docs: FREE-PARTS-HUNT.md, SOFT-BODY-CATALOGUE.md, GODOT-SOFTBODY.md.
Web (search text, Dec 11 2026): PositionBasedDynamics docs/PyPI (MIT);
Newton GitHub/PyPI (Apache-2.0); NeDO Blender GitHub (GPL wrapper, Apache
upstream); FlexForge Blender Extensions page; detomon/wigglebone +
yaelatletl/godot-jigglebones (MIT); UniVRM/VRM spec (MIT); Blender Foundation
FAQ + licence pages (GPL add-on rule); Godot/Jolt MIT; Flesh Dynamics itch.io
pages (competitor, $14.99–$29.99); Jiggle Lab (GPLv3); elasty (MIT).
