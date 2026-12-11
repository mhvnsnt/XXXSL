# Clothing fit — how the big games do it, and our way (Dec 11, 2026)

Jay's order Dec 11 17:08 CST: look at how their code fits clothing to a
model and targets it, fitting correctly and working correctly, clothing
going onto all models correctly, industry standard. Plain words first,
proper term after once. Patterns measured and rebuilt with standard
tools — no copied code, nothing from scratch, nothing paid.

Where we stand: template library lists clothing 122 + accessories 184,
gear fitted on the girls 0%. Owning pieces is not fitted. This doc is
the method; the pilot proof is in `xxxsl-work/clothing-fit/`.

## The one idea under all of it

Clothing that fits is not a picture stuck on a body. It is its own mesh
that shares three things with the body:

1. **The same skeleton** — every clothing point is tied to the same bones
   as the skin under it, with the same pull amounts [skin weights]. When
   the arm bends, the sleeve bends the same way because it is pulled by
   the same bones.
2. **The same shape dials** — when a body dial turns (bigger chest,
   thicker waist), the clothing has its own copy of that dial
   [morph target / shape key] so it grows with the body instead of the
   body poking through it.
3. **A little air** — the cloth sits a few millimetres outside the skin
   [clearance / offset], and the skin that is fully covered can be
   hidden [body mask / alpha hide] so nothing pokes through in a bend.

Every system below is those three things, done at a different time:
DAZ does it when the clothing is made, WWE 2K does it before the game
ships (one shared body, so every part is pre-fitted), Unreal/Godot add
live cloth physics on top for loose parts only.

## DAZ Studio — conforming clothing (the fullest version)

DAZ is the clearest public example, and our Genesis 8 girls already
work this way (Lucia's own cloth carries 87 shape dials, her underpants
83, her body 119 — measured in her GLB Dec 11).

- A garment made for a figure is **conforming**: it is fitted to the
  figure and follows pose *and* shape. DAZ's own docs: the Transfer
  Utility "will transfer rigging information, such as bones, weight
  maps, groups, etc. from a triax rigged figure (i.e. Genesis), to a
  static object (i.e. clothing, hair, etc)" so the object can "follow
  the intended figure while that figure is being posed and/or morphed"
  (docs.daz3d.com, Transfer Utility tutorial).
- **Projection template**: you tell the tool what kind of thing it is
  (shirt, pants, hair…) and it copies bones + weights from the body
  points nearest each clothing point, with rules for that garment type.
- **Auto-follow / projected morphs**: body shape dials are projected
  onto the garment — for each dial, the body surface moves, and the
  garment points near it move by the same amount, stored as the
  garment's own dial. That is why Lucia's cloth has 87 dials, not 119:
  only the dials that touch the cloth's region are projected.
- **AutoFit** is the same machinery pointed at a different generation's
  body (clone shape + reverse-source-shape), so old clothes fit a new
  figure.
- **Poke-through fixes**, in order: smoothing modifier with collision
  (push cloth out where skin crosses it), adjustment morphs, hiding the
  covered skin surfaces. dForce adds real cloth simulation for loose
  cloth (skirts, capes) on top of the conforming base.
- In Blender, **Diffeomorphic** (GPL, free, already installed here as
  `import_daz`) brings DAZ figures + conforming clothes over with
  morphs as shape keys; outfits can be fitted separately when body
  morphs are imported as morphs instead of baked.

**XXXSL takes:** this is our main method. Every fitted piece ends as:
same skeleton, weights copied from the girl's skin, her body dials
projected onto the piece, small clearance, covered skin hidden where
needed. A piece fitted once per girl is then a named variant; the
original piece and the original girl stay untouched.

## WWE 2K Create-a-Superstar — one body, pre-fitted parts

WWE 2K does not fit clothing live to any body. It cheats the smart way:
**every created wrestler is the same base body** with shape dials
(chest, arms, stomach morphing separately in 2K26), and every CAS part
is authored on that one body, skinned to that one skeleton, with the
body dials already in the part. Picking a part is just turning a
pre-fitted mesh on. That is why 2K26 can offer 60 attire layers and
200 save slots (2k.com WWE 2K26; Operation Sports creation-suite
report) with no fitting step the player ever sees.

Our own catalogue proves the shape of it: 14,440 CAS parts catalogued,
12 Body_Morph regions, male/female archetype + appearance tables —
parts and body dials are separate lists that meet on one skeleton.
Real wrestlers are the opposite: each is a finished body with attire
baked in, 0 morphs on almost every women GLB we hold (Worker D count).

**XXXSL takes:** the creator lane should do exactly this — one creator
base body per sex, every clothing/accessory part fitted to that base
once, body dials projected into every part, then players mix parts
freely. Fitting to each named league girl is the second lane (below),
for her default attire and sport gear. Do not try to live-fit arbitrary
parts to arbitrary girls in the game; no commercial game does that.

## Tekken / fighting games — attire is part of the character

Tekken customization parts (our pulled upper/lower/hair pieces, 233
joints each) are skinned to the shared Tekken skeleton and authored
per character proportions. Same lesson: shared skeleton + authored fit
+ weights, no live fitting.

## Unreal — skinned cloth + painted simulation

Unreal's standard: clothing is a skinned mesh section; a clothing
asset is created from that section, the artist paints how much each
point may move as cloth (0 at the waistband = pinned to the body,
rising toward the hem), and Chaos Cloth simulates only that painted
freedom, colliding against the body's physics asset (capsules per
bone). Morph targets and cloth sim historically fight each other —
the known workaround is splitting zones or deformer graphs, which is
why most games keep tight clothing purely skinned+morph and simulate
only loose parts.

**XXXSL takes:** tight = skinned + morph-follow, no sim. Loose (skirt
hem, jacket tails, hair, chains) = spring bones or soft body, pinned
at the top, collision capsules on the body. Never simulate a whole
tight outfit.

## Godot — what we actually ship in

- Skinned mesh + morph targets import from GLB directly; blend shapes
  are driven per mesh, so a fitted piece with projected dials follows
  the girl when the creator turns the same dial on both.
- **SpringBoneSimulator3D** (Godot 4.4, built in, MIT): wiggle for
  hair/cloth/tails bone chains with stiffness/drag/gravity and
  SpringBoneCollision3D capsules — our loose-parts tool.
- **SoftBody3D** (built in): pinned points attached to a bone
  (BoneAttachment3D), rest simulated; Godot's own cloak example pins
  the top row to the neck. Good for capes/flags, heavy for full
  outfits — use sparingly.
- **BoneAttachment3D**: rigid pieces (mask, sunglasses, belt buckle,
  helmet) parented to one bone — no weights needed.
- Body-mask hiding: swap/hide covered body surfaces per outfit, the
  DAZ/Unreal body-mask pattern, done with mesh visibility groups.

## Blender — the fitting bench (all built in, GPL, free)

No new paid tool is needed. The standard bench, in order:

1. **Align**: piece and girl in the same rest pose, same scale, piece
   placed on the body region it belongs to.
2. **Carry the shape**: if the piece was made for another body,
   Surface Deform binds it to that body, the body is shrinkwrapped
   onto the target girl, and the piece follows; or Shrinkwrap
   (Outside Surface, small offset) pulls a near-fit piece out to a
   clean clearance over the target skin. Corrective Smooth takes the
   lumps out. Loose parts (hems, collars) are masked out of the
   shrinkwrap so they keep their authored shape.
3. **Copy the pull**: Data Transfer modifier, vertex groups from the
   girl's body mesh, Nearest Face Interpolated — the garment gets the
   skin's bone weights by name. Then Armature modifier to her rig.
   (This is the same nearest-surface projection DAZ's Transfer Utility
   does; Blender's is built in.)
4. **Project the dials**: for each body shape key that touches the
   garment region, bind Surface Deform to the body at rest, dial the
   body to 1.0, apply the deform as a new shape key on the garment
   with the same name. Repeat per dial. Result: garment dials that
   match the girl's, like Lucia's own 87-dial cloth.
5. **Hide covered skin** where poke-through survives a bend test, and
   record the hide list with the outfit.
6. **Bend test**: pose arms up, torso twist, crouch; look for
   clipping at armpit, waist, hip, knee. Fix with clearance, weight
   smoothing, or skin hide — in that order.
7. **Export** with Blender's own glTF exporter, morphs on, counts
   verified against the source (exporter rule). Fitted piece is a
   named variant; originals preserved.

Free add-ons that help, licence/cost each:
- **Diffeomorphic DAZ Importer** — GPL, free, already installed.
  DAZ conforming clothes + morphs into Blender.
- **MPFB (MakeHuman)** — GPL code, CC0/CC-BY assets, free; data
  already pulled (1,477 targets). Its clothes fit by proxy binding to
  the one MakeHuman base — the WWE one-body pattern, open version.
  Refit is needed when sliders move (auto-refit optional).
- **Wiggle Bones** — GPL, free, already installed; loose-part jiggle
  in Blender, spring bones in Godot at runtime.
- Blender built-ins used above (Data Transfer, Surface Deform,
  Shrinkwrap, Corrective Smooth, Cloth + Collision) — GPL, free,
  nothing to install.
- Paid outfit-refit add-ons exist (e.g. Outfit Refit $19–29) — NOT
  bought; the built-in bench does the same steps. Jay's call only.

## The repeatable method for all models (counts)

Per piece × per girl (or per creator base): align → shrinkwrap
clearance → data-transfer weights → project region dials → bend test
→ export variant → verify morph counts. Batch by garment region:
tops share torso dials, bottoms share hip/leg dials, boots/gloves are
rigid-ish (few bones, BoneAttachment or 2–3 bone weights).

Owed counts at Dec 11: clothing 122 + accessories 184 in the template
library, fitted 0. Creator-base lane fits each piece once (306 fits)
and every created wrestler wears them; named-girl lane fits default/
sport pieces per girl (21 first girls × their pieces). Pilot below
proves the bench on 2 girls before any batch.

## Pilot (this lane)

Pieces: Lita vest (pink crop top) + Cactus Jack jacket (plaid
sleeveless, textured, unskinned — the hard case: no weights, no
dials) fitted onto Laura Matsuda (textured, 40 body dials) and
Malevola (Genesis 8.1 body, 535 dials, textured) — different bodies,
different rigs. Lucia was first pick but her GLB is untextured
(1 image, field-motion lane root cause), so she is out of proof
until re-exported textured. Morph-follow test: turn a body-size
dial and the fitted piece follows. Proof stills + moving MP4 in
`xxxsl-work/clothing-fit/proof/`, flaws named in the lane report.
