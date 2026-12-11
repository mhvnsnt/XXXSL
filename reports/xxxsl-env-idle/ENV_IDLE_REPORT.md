# Environment quality + idle animation (user order 2026-12-11)
No repo push (parent lands), nothing bought.

## Root causes found
- Hub player was Laura (hips rig, UAL-incompatible) + wrong clip names
  (Idle_Loop vs Godot-imported Idle) = A-pose. Guests malevola/cammy
  GLBs missing on disk = empty plaza.
- Environment was flat-colour procedural boxes, washed out in GL.

## Pulled free (Poly Haven CC0, hashes in registries)
- PBR texture sets 1k Diffuse/Normal/Rough: grass (aerial_grass_rock),
  asphalt_02, brushed_concrete, coast_sand_01, snow_02,
  brick_pavement_02, bicolour_gravel -> game assets/env_pbr/ (21 files)
- Models glTF 1k: island_tree_01, painted_wooden_bench,
  modular_chainlink_fence, planter_box_01 (+ held coast_rocks_01,
  concrete_road_barrier, bronze_whale_statue) -> assets/env_models/
- pine_sapling_medium pulled (256MB bin) NOT copied to game, too heavy.

## Wired in hub_world.gd
- Textured PBR materials (_pbr/_tbox, cached, anisotropic): grass
  island, asphalt roads, paving plaza, sand beach, snow district,
  gravel BMX, tinted concrete/grass district pads.
- Env models placed: 2 island trees, 2 benches, 2 planters, whale
  statue, coast rocks x2, road barrier, chainlink fence.
- Player = eirie_baked (own AnimationPlayer, 45 UAL clips): Idle /
  Walk / Sprint by movement. Guests arzu/nanami/anemi baked:
  Idle_Talking / Idle. Walker gymbo-fantasy baked walks plaza loop.
- --proof mode: idle shot, walk shot, quit. Trimmed guest/tree count
  for VM 6GB cap (first run OOM with 8 baked girls).
- shoot_idle.gd: D0 idle/walk proof shooter, concrete PBR floor.

## Proof (inspected by eye)
- captures/hubworld_pbr_idle.png: paving/grass/asphalt PBR, trees,
  benches, planters, girls in idle poses, walker mid-stride.
- captures/hubworld_pbr_walk.png: player + walker in walk stride.
- captures/idle-eirie-idle.png, idle-arzu-walk.png (+nanami pair):
  clear idle/walk poses, not A/T pose. Bald = authored D0.
- Logs: player anim true clip=Idle, all guests/walker playing=true.

## Honest gaps
- Baked girls skin pale in GL renderer, no hair (baked D0); live-morph
  girls need animation bake merge to combine dials + clips.
- District structures still pads+signs+floodlights; arena/stadium
  shells, buildings, court markings owed. Snow peak still cone.
- CGTrader free PBR arena pieces = parent browser job (daily cap).
