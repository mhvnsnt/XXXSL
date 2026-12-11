# Gear fitting method note — Lucia (Sk1p): cycling helmet + knee pads (2026-12-10)

Status: FITTED AND VISUALLY VERIFIED in Godot captures. Landing to origin/main is
pending the user's fresh go-ahead for repo processing (execution-risk check hit
during the landing step; the fitted files and captures are complete on disk).

## What was fitted

- CGTrader sport cycling helmet (NeoFigureLab master) → `cgt_sport_cycling_helmet_fitted.glb`
- CGTrader generic protective knee pads (NeoFigureLab master), split into a pair →
  `cgt_knee_pad_l_fitted.glb`, `cgt_knee_pad_r_fitted.glb`
- Fitted onto Lucia (Sk1p), measured against the actual game GLB
  (`models/lucia_sk1p.glb`), not her source .blend — the source blend carries a
  hidden pose, so all measurements were taken from the shipped GLB itself.

## Method (script: `fit.py`, working dir `~/workspace/xxxsl-fitting-fixed/`)

- Everything is measured off her real mesh: head cross-section, brow line, crown,
  knee joint positions, leg cross-section at the knee.
- Helmet: scaled 1.20× about the shell anchor, seated with the rim plane at the
  brow line with a −4° pitch; rigid-skinned 100% to the head bone. Result: band
  sits above the brows, straps hang at the sides of the face in front of the ears,
  ponytail exits under the tail at the back.
- Pads: the master pair is imported in its true orientation (cup front, wide
  strap at top, narrow X-stitch strap at bottom — verified against renders of the
  master and the maker's photos). Only correction needed is a half-turn about the
  vertical axis so the cup faces her front; the two pads are then split by side.
  Each pad is scaled 0.70× about its cup centre, the cup is placed on the
  kneecap point, oriented from the leg's own axis (thigh→knee), then conformed
  RADIAL-ONLY, OUTWARD-ONLY: any vertex inside her leg's surface is pushed out
  along the radial direction to the surface plus 5 mm clearance; nothing is ever
  pushed inward. Final audit: 0 of 7,202 vertices inside her body, both pads.
  Skinning is transferred from her body mesh so the pads follow her legs.
- The pad design is open at the back below the top strap in the master itself;
  the fitted result keeps that (back-of-knee zoom capture shows the top strap
  wrapping and the open back, same as the product).

## Proof captures (Godot, her local space, fitted GLBs loaded at identity)

`review/signings2/parts-fixed-lucia-{front,back,left,right,head,knee,kneeback}.png`
— front/back/left/right full body, head zoom (band above brows, straps in front
of ears), knee zoom front (cup dead-centre on the kneecap, wide strap top,
X-stitch strap bottom), knee zoom back (open-back design as modelled).
Every capture was inspected at full size before this note was written.

## Two traps found and fixed on the way

1. The pads' master imports upside-down-looking but is actually in true
   orientation; an earlier pass flipped it about the horizontal axis, which put
   one pad's cup behind the leg. Fixed by flipping only about the vertical axis.
2. A side-mirroring branch in the orientation maths corrupted the left pad's
   facing. Removed; both legs now use the identical frame construction.
