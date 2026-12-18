# Cloth/hair v6 — hair attached to head + clipping (Dec 17)

User: still lots of clipping; hair floating instead of sitting on head;
walk hair moves side to side while head/neck still, floating/clipping
through head/top.

## Hair root cause (measured in GLB, not guessed)
ToulouseHR hair joints are garbage: dominant joint lForearmBend
(33,140 of 33,958 weight), then lShldrTwist/lIndex3. No head weight.
Hair followed arm swing side-to-side while head stayed still. Bald back
was the same bad weighting pulling hair off the back of the head.

## Fix
- Original hair mesh hidden in proof; hair simulated: roots (6,872
  scalp verts) rigid on head bone exact, strand spring lag below roots
  (stiffness by root weight), head-mesh collision (signed, 4mm) on
  non-root verts. Back-low hair verts 4,875 — back covered in capture.
- Garments: collision clearance raised (thick/2+5.5mm), detached
  fragment triangles dropped, boundary smoothing 8 passes, pants
  substeps 6. Attached base layer unchanged from v5 (median attach
  pants 5.3-6.3mm, top 4.3-4.4mm idle/walk). Pants down/off legs/feet.
- Proof video 27.3s slow: head closeups idle front, walk front, walk
  side, idle back, full idle, walk, pants down thighs, down ankles/off
  feet, top off/redress, walk. Captures captures/v6-*.png.

## Honest defects, eye-checked
- Hair texture lost in sim render (flat red, no strand texture/alpha);
  shape sits on head front/side/back, no side float in walk closeups.
- Pants waistband top edge still jagged/sagging at sides, crotch
  fragment visible idle/redressed; shin clip while pants bunch at
  knees; strain/tear spike mid pull-down (p99 1.41 thighs phase).
- Top asymmetric at chest in walk closeup; sphere hand proxy;
  redress target-driven; stitch 9.5-14mm; CPU sim not realtime;
  signed-inside metric still unreliable in concave crotch/hips.
Show with defects, user decides. Board unchanged ~45%.
