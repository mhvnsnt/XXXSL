# Adri — source hair/outfits restored (2026-12-15)

## Root cause
Served `Adri.glb` is body-only (1 mesh, 0 morphs, no hair/clothes). In the source
blend, **Wearables 1** (Dress, Bottom, Necklace, Pastie) and **HAir 1** (Hair 1)
sit in *excluded* view-layer collections, so the earlier dressed export silently
dropped Top/Bottom/Dress and only got Hair/Necklace/Eyelashes. Fixed by
un-excluding all collections, unhiding, and linking pieces into the scene
collection before export.

## Source
- `mhvnsnt/physics-playground-pwa` release `adri-source-20261126`, `adri_bare.blend`
  355,690,613 B, sha256 `b84e5690431723b6fc1825171e21236c54d919143ad8542b795d2b069da24ebc`
  (verified on download; provenance clouddog-storage `ppw-work-bare-base-work-20261115`).
- Same blend already landed chunked in XXXSL `binaries-pieces/adri-restored/` (d1fec04a).
- Body in pictures: served `Adri.glb` (Adri Mesh, AdriIdle/AdriWalk/AUTHORED_idle_60).
- Licence unrecorded in repo records (per release manifest); not assumed.

## Source inventory (from the blend itself)
| Piece | Collection | Verts | Keys in source | Material(s) |
|---|---|---|---|---|
| Adri Mesh (body) | Adri | 20,525 | 556 named | 18 body mats |
| Eyelashes | Adri | 464 | 66 | EyeMoisture-4, Eyelashes-1 |
| Hair 1 (brown wavy, 89-bone rig) | HAir 1 (excluded) | 63,720 | 0 | Hair *-12.002 (dFCBH Brown Multi) |
| Hair 2 (silver curly, 57-bone rig) | Hair 2 | 86,237 | 0 | Hair *-4.001 (RCH Thin Hair 03-3, grey albedo = silver) |
| Dress (orange halter mini) | Wearables 1 (excluded) | 7,213 | 150 | Straps-1.001 |
| Bottom (bikini bottom under dress) | Wearables 1 (excluded) | 6,161 | 70 | bikini-1.001 (thong_D) |
| Necklace (cross) | Wearables 1 (excluded) | 2,728 | 60 | RockyShoo Necklace Ring-1 |
| Pastie | Wearables 1 (excluded) | 1,264 | 556 | Pastie |
| Top (rainbow fishnet long-sleeve crop, neon trim) | Wearables 2 | 10,247 | 0 | Top (Fishnet + Mask Colours3/Mask3 + Top_Mask) |
| Bottom.001 (rainbow fishnet shorts, neon trim) | Wearables 2 | 2,272 | 0 | Pants.001 (Fishnet + Pants_Color + pants_Mask2) |
| Bra (green) | Wearables 2 | 2,422 | 0 | top-1 (flat colour via Gamma) |
| Pantie (green) | Wearables 2 | 6,329 | 0 | Bikini-1 (flat colour via Gamma) |

No other wearables/hair exist in the blend (181 objects total, rest widgets/rigs/lights).
Shape-key values in source are all 0 (Basis only), so basis shape is the fitted shape.

## Exported pieces (swappable GLBs, own source textures, skinned to Adri Rig / hair rigs)
| File | Bytes | sha256 | Contents |
|---|---|---|---|
| adri-hair1.glb | 14,915,516 | cc4b3563763b68688da51910cf410f454e09109566dd3e7f314fee98eb67dd5d | Hair 1 + Hair 1 Rig + Adri Rig |
| adri-hair2.glb | 8,185,040 | 5dd0e1a5d98910f6c44009e735871e938cdc377d430539a83788972da8c5d06b | Hair 2 + Hair 2 Rig + Adri Rig |
| adri-dress-set.glb | 3,272,260 | 403b320fafbb3ad2d397b4674f32532931920610854f616cc6433a525ad99c59 | Dress, Bottom, Necklace, Pastie |
| adri-top-pants.glb | 3,064,456 | 56bc256815779f0baf68f62e8ef5ee4f3004ed6bf933d09f495e1ad227de92c9 | Top, Bottom.001 |
| adri-bra-pantie.glb | 932,736 | 7a7f580d622bae04131b403e9e7e540d60eb38658d0140e8b85944dbb37a9443 | Bra, Pantie |
| adri-eyelashes.glb | 1,998,804 | 0083de7676727ebbcf9db34aa570c194f319a440f6d91681727e28e994908082 | Eyelashes |

Morphs are NOT in these GLBs (1,458 named keys stay in the landed source blend;
a morph-full GLB would be hundreds of MB). Subsurf modifiers not applied
(base mesh counts preserved; Hair 1 subsurf removed for export size/memory).

## Material fix (why first export looked broken)
Top/Pants.001/Straps/Pastie/top-1/Bikini-1 use Mix Shader / mask-mix node trees
the glTF exporter flattens wrongly (first pass: fishnet invisible except straps,
dress/bra/pantie washed white). Fixed by Cycles EMIT-baking each material's own
source colour chain (and alpha chain for fishnet/pastie) to a texture, then a
standard Principled material with that texture. No hand-tooled clothes, no
invented colours: rainbow fishnet + neon trim, orange dress, green bra/pantie
are all the source node trees evaluated.

## Pictures (Godot 4.5.1 in-engine, full-body front, eye-checked)
- pictures/adri-01-dress-hair1.png — orange Dress + Bottom + Necklace + Hair 1 (brown)
- pictures/adri-02-dress-hair2.png — orange Dress + Bottom + Necklace + Hair 2 (silver)
- pictures/adri-03-top-pants-hair2.png — rainbow fishnet Top + Bottom.001 shorts + Hair 2
- pictures/adri-04-top-pants-hair1.png — rainbow fishnet Top + Bottom.001 shorts + Hair 1
- pictures/adri-05-bra-pantie-hair1.png — green Bra + Pantie + Hair 1
- pictures/adri-06-bra-pantie-hair2.png — green Bra + Pantie + Hair 2
- pictures/adri-07-fishnet-over-bra-pantie-hair1.png — fishnet set over green Bra/Pantie + Hair 1 (covered combo)

Eye-check notes: hair seated on head both styles; necklace cross centred; dress
fitted, small white texture patches on skirt are source texture, not holes;
fishnet is sheer by source design (03/04 show skin through mesh; 07 is the
covered combo); bra/pantie cover fully; female anatomy throughout, no male
parts, no black blocks. Rest/A-pose (no animation applied in stills).

## Landing
XXXSL `binaries-pieces/adri-outfits/` — GLBs as 6 MiB base64 chunks + manifest.json
+ this report + pictures, one commit via GitHub git-trees API (no approval taps).
Reassemble: `cat <file>.part*.b64 | base64 -d > <file>` then sha256 vs table above.
