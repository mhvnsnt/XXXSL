# Fight Comparison — Stock 3D Fighter vs Our Girls (2026-12-04)

Same engine, same ring, same Hard AI, same capture method (frame-by-frame,
750 frames = 25 seconds each) — the only difference is the fighters.

- **Stock bout:** `videos/jin_vs_mira_stock.mp4` — Jin vs Mira, the game's
  own fighters on their own rigs.
- **Our bout:** `videos/laura_vs_karlach_bridge.mp4` — Laura Matsuda vs
  Karlach, our models driven through the retarget bridge.
- **Side by side:** `videos/comparison_side_by_side.mp4` — ours on the
  left, stock on the right. (The two new videos were still waiting on disk
  space to land in this folder when this note was written; until then they
  sit with the capture job's output — ask and they get copied in.)

## Where the stock fighters move better than our girls

1. **Stances with life.** Jin and Mira idle in a real guard — hands up,
   weight shifting, ready to move. Our girls too often stand straight up
   with their arms hanging dead at their sides, like mannequins between
   actions.
2. **Joints bend the natural way.** On the stock rigs, elbows and knees
   fold in the right plane and fold DEEP — in the stock video both
   fighters drop into a low crouch-scramble with hips down and knees bent
   all the way. On our girls the same motions come through stiff, and
   some bends land on a slightly wrong axis (the bridge passes movement
   bone-by-bone, and each model's resting bone angles differ from the
   clip rig's).
3. **Knockdowns.** A stock fighter goes down and gets up inside the same
   motion the clips were authored for. Our girls fall like a plank —
   body rigid, legs stuck straight — instead of folding at the hips and
   knees the way a person crumples.
4. **Heads and necks.** Stock heads sit and turn naturally. Laura fights
   hunched, her head pitched at one fixed angle, hair hanging over her
   face.
5. **Feet and weight.** Stock feet match their clips exactly, so steps
   plant. Our girls' feet skate — the clip rig's stride length is not
   their leg length, and nothing yet rescales the travel, so steps glide.
6. **Secondary motion.** Stock hair and cloth are part of the authored
   models and just work. In our bout, Karlach's tail is a stiff rod in
   most frames (it only arcs naturally in a few moments, e.g. over a
   knockdown) and Laura's hair is a stiff shell that also renders gray
   instead of its dark source color. No breathing, no jiggle, no idle
   life anywhere on our side yet.

## Where ours already match the stock game

- The whole fight system around the models is identical: round flow,
  banners, HUD, hit sparks, hit-stop, chip damage on the bars, throws,
  supers (Karlach's Hurricane Kicks connects and reads fine), the
  damage model. Nothing about the engine is the gap — the gap is only
  in how motion lands on rigs the clips weren't made for.
- The girls are recognizably themselves for the full bout — faces,
  outfits, Karlach's horns and tail all stay attached and whole. The
  old stretched-blade wreckage is gone; what remains is stiffness, not
  breakage.

## Honest note about the stock game itself

The stock fighters are not perfect either: their idle stance is plain,
footwork can hover mid-kick, and knockdowns snap by very fast. The base
game is a solid skeleton, not a gold standard. Our gap list above only
counts things the stock fighters visibly do better in these two videos.

## What closes the gap (already ordered / in progress)

- Per-bone rest-angle alignment in the bridge profiles, so bends land
  in the natural plane (fixes 2, 3, 4).
- Chain physics for hair/tail/cloth so they trail and settle instead
  of riding as stiff shells (fixes 6), plus Laura's hair material fix.
- A natural-motion layer: breathing, idle weight shift, soft-tissue
  jiggle, joint softness (fixes 1, 6).
- Stride/travel rescaling per girl so feet plant (fixes 5).
