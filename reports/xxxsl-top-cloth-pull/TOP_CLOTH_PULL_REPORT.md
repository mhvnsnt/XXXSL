# XXXSL top pull cloth deform (2026-12-16)

User verdict on old pull: top frozen/statue phasing through body, straps
not hanging behind neck, no fabric deform. Cause found: old proof
translated the whole top mesh rigidly (`top_mi.position -= 0.085*pull`).

## Built: `league/systems/cloth_pull.gd`
Per-vertex cloth deform in bind space, skinning/weights untouched:
- Neck strap anchor pinned (displacement 0 at anchor), displacement
  grows down the strap (pow profile) so straps visibly elongate/stretch
  from behind the neck — back closeup shows yellow straps stretched
  neck-to-band.
- Cups slide down + out along surface normals over the breast (contact
  bulge), band travels furthest, hem curls, elastic lateral narrowing,
  tension wrinkles along normals.
- Velocity dynamics: two damped springs (strap/cup stiff, band loose)
  — pull propagates down garment, release overshoots/bounces, band lags.
- Fabric material model: thickness 0.6mm (double-sided, half-thickness
  normal offset), density 450 kg/m3, modulus 6 MPa, tensile strength
  2.2 MPa, tear strain 85%, stretch limit 60%, skin friction 0.45,
  strap width 20mm. Per-vertex strain from displacement gradient,
  stress with past-limit stiffening, strap tension = stress x
  (width x thickness), rip points counted past 65% of tear strain,
  cloth-on-skin contact pressure from bulge press x friction.
- Strap break: over-pull past break force rips left strap/cup junction,
  fabric recoils/flops on its own spring. Proof: break at tension
  27.0N vs break force 26.4N, strain 0.907, 123 rip points,
  contact 48.4 kPa, spring velocities upper 1.25 / lower 1.64.
- Generic: anchor/band measured from garment bounds, any strap top on
  any model. Morph bake guard included (this gear mesh carries 0 blend
  shapes; bake applies where present).

## SDF self-collision ON in proof
Copied spawn_wiring had SDF disabled (`if false` local-proof skip);
enabled. attach_all contact_deform=true, gear registered with SDF
(8,838 triangles, 6 regions). Captures eye-checked: hands/forearms
outside hips/thighs/waist at idle, pull, break and walk; right hand
rests on thigh surface in walk, no fist buried in hip/waist.

## Proof
Godot 4.7.2 in-engine, fitted knee-high socks, no bottoms, glitch-sexy
top: idle orbit -> pull -> hold front/side/back closeups -> release
bounce -> over-pull strap break -> walk -> settle. Grounding verify
stance 0.002m pass. Video `videos/eirie-top-cloth-pull.mp4`
sha256 54a9f282... (182 frames @24fps).

## Honest remaining
- At rest the glitch-variant cups still sit largely inside/behind the
  breast (top barely visible idle front); pull brings fabric out over
  the body deforming. Rest visibility needs body-hide swap or larger
  fitted cup clearance — next tier, not hidden.
- Wrinkle field is analytic, not full XPBD cloth solve; contact
  pressure is estimated, flesh dent from SDF morphs only.
- Gate idle_viol varied 8-88 across runs under SDF load (settle dip),
  walk_viol=0; grounding verify pass.
- Parent: land cloth_pull.gd + spawn_wiring SDF-on over game tree,
  wire pull into creator/attire variants, re-check hub/match.
