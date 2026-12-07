# FITTING AND WARDROBE SYSTEM — XXXSL

Status: SPEC, clean-room, public industry methods only. No commercial game code, meshes, or textures.
Baseline failure this replaces: Stars kit v2 (Vinish Gymnast base, 1.70 m) — parts scaled by **one uniform number per piece**, no landmark fit ever ran. Result: helmet ball-like, knee brace a canister, socks 1.90 m tall before a loose-parts fix that was never re-applied to the assembled kit, chains ~2.1 × 6.0 m bbox, thigh gaps, white-on-white washout, no decals hooked up.
Rule zero: **uniform whole-piece scaling is banned.** Every fit is per-segment, per-axis, from body landmarks.

## 1. Two fit routes, one slot system

| Route | Who | Method |
|---|---|---|
| A — Canonical (bulk, 234 slots) | All non-hero girls normalised to the shared base | Shared skeleton + shared morphs. Garment authored once on neutral base, stores the same morph deltas as the body. Slider moves body and garment vertex-for-vertex (the public WWE CAW method). |
| B — Hero (unique bodies) | The 16 exported + future hero models, bodies kept unique | Wrap-style transfer per girl (see §4). Garment is re-draped/transferred, never hand-scaled. |

Both routes output the **same slots, same naming, same QA gates**. A girl may move B → A only by a full re-base, never by deleting bones/shape keys (see ANIMATION_UNIVERSAL_RETARGET_SYSTEM.md).

Canonical stack (shipping): MakeHuman/MPFB for shaping (exports CC0), Quaternius 65-joint rig as the canonical skeleton, Blender as workshop, Godot (Jolt) + FiveM as hosts. Genesis 9: renders/reference only, never shipped (per-product Interactive Licence trap).

## 2. Unified slot taxonomy (XXXSL's own)

Merged from public taxonomies: Tekken 7 numeric slots (TKDataPatcher docs) + Tekken 8 additions (`sho`, placeable accessories) + WWE 2K per-side arm segmentation (no per-side slots exist in Tekken). Full source table: `~/workspace/xxxsl-review/wwe-tekken-extraction-research.md`.

| XXXSL slot | ID | Tekken 7 / 8 equiv. | Type | Fit class |
|---|---|---|---|---|
| Hair | 02 | HAIR / `har` | Separate mesh, own bones or head-bone skinned | Skinned-soft |
| Hair accessory | 04 | HAIR_ACC | Mesh | Socket (head) |
| Full head / helmet shell | 03 | FULL_HEAD / `hef` | Mesh | Socket (head) |
| Headwear / helmet | 01 | HEAD / `hed` | Mesh | Socket (head) |
| Glasses / visor | 05 | GLA / `gla` | Mesh | Socket (head) |
| Face | 06 | FACE | Texture + mesh detail | — |
| Face paint / eye-black / makeup | 08 | MAKE_UP | **Texture only, never geometry** | — |
| Upper body (jersey, crop, tank, jacket) | 09 | UPPER / `bdu` | Mesh | Skinned-soft |
| Bra / underlayer top (L1–L5) | 09U | part of UPPER/FULL_BODY | Mesh | Skinned-soft |
| Full body (singlet, catsuit) | 10 | FULL_BODY / `bdf` | Mesh — **mutually exclusive with Upper+Lower** | Skinned-soft |
| Lower body (shorts, pants, tights, skirt) | 11 | LOWER / `bdl` (T7), `btm` (T8) | Mesh | Skinned-soft |
| Underwear / underlayer bottom | 11U | part of LOWER/FULL_BODY | Mesh | Skinned-soft |
| Upper accessory (chains, shoulder pads) | 12 | UPPER_ACC / `opu` | Mesh | Socket or skinned, per piece |
| Lower accessory (garter, belt, harness loop) | 13 | LOWER_ACC / `opl` | Mesh | Skinned-soft |
| Arm L / Arm R (sleeve, straps, sweatband) | A-L / A-R | — (WWE per-side only) | Mesh | Skinned-soft |
| Hand / fingers / gloves | A-H | part of UPPER_ACC | Mesh, finger bones required | Skinned |
| Wrist (tape, wristband) | A-W | WWE Arms group | Mesh | Skinned |
| Elbow / elbow pad | A-E | part of UPPER_ACC | Mesh | Semi-rigid (joint bone) |
| Knee / knee pad / brace / shin | L-K | part of LOWER_ACC | Mesh | Semi-rigid (joint bone) |
| Shoes / boots / cleats | 18 | T8 SHOES / `sho` (no T7 slot) | Mesh | Socket (foot) + toe skin |
| Socks | 18S | layer under Boots (WWE) | Mesh | Skinned-soft |
| Extra / props | 14 | EXTRA | Mesh | Socket |
| Effects | 15 | Effects | Particle/material | — |
| Aura | 17 | Aura | Material | — |
| **Gear super-category** | G | XXXSL-defined | Helmet, pads, gloves, boots, mouthguard, brace — tracked as one production class, filed in their slots above | Mixed |

Layer order (design-locked): base body → underlayer (bra/underwear, L1–L5) → sports layer (jersey/shorts/leggings) → gear (helmet/pads/gloves/boots). Each layer is its own mesh in its own slot. Never bake layers together.

## 3. Landmark / segment measurement table

Measure on the **target body in rest pose**, in metres, before any fit. Store per girl in her manifest as `fit_measurements`. Garment clearance is added to the body measurement, never guessed from the garment's source body.

| Slot | Landmarks (measure these) | Axes scaled | Clearance over skin | Attachment |
|---|---|---|---|---|
| Helmet | Head width (temple–temple), head length (glabella–occiput), head circumference at brow, neck circumference | X width, Z length, Y height independently | 8–15 mm shell offset; face mask forward of nose tip ≥20 mm | Rigid socket: head bone. Facemask rigid to shell. |
| Visor / glasses | Temple width, nose bridge width/height, ear position | X only + bridge bend | 2–4 mm off face | Socket: head bone |
| Hair | Head circumference, skull height, shoulder width (for length collision) | Uniform on skull cap only; length unscaled | 3–6 mm scalp offset | Head bone + hair bones if present |
| Jersey / top | Chest circ. (fullest), underbust circ., waist circ., shoulder width, torso length (shoulder–waist), armhole depth | X/Z from circumferences, Y from torso length | 10–30 mm ease (sport fit); 0–5 mm (compression) | Skinned: spine/chest/shoulder weights transferred |
| Bra | Underbust circ., bust circ., cup projection, strap path shoulder–back | X/Z circumferences, Z projection | 0–3 mm (it is the support layer) | Skinned: chest weights |
| Tank / crop | As jersey, hem landmark = specified rib/underbust line | As jersey | As jersey | Skinned |
| Jacket / warm-up | Chest + the layer under it, shoulder, arm length, torso length | All + sleeve segment lengths | 25–45 mm over under-layer | Skinned + cloth sim (loose) |
| Shorts | Waist circ., hip circ. (fullest), thigh circ. L/R, inseam, rise | X/Z circumferences, Y rise/inseam | 5–20 mm | Skinned: pelvis/thigh weights |
| Pants / leggings / tights | Waist, hip, thigh L/R, knee circ. L/R, calf circ. L/R, ankle circ., inseam | Per-leg segment, L/R separately | 0–5 mm (leggings), 10–25 mm (pants) | Skinned full leg chain |
| Underwear | Waist/hip circ., rise, leg opening circ. | X/Z, Y rise | 0–2 mm | Skinned: pelvis |
| Sock | Calf circ., ankle circ., foot length, heel position, leg length (ankle–top band) | Z/X from calf+ankle circ., Y leg length, foot from foot length | 0–2 mm — a sock is skin-tight by definition | Skinned: shin + foot/toe weights copied from leg/foot |
| Shoe / boot / cleat | Foot length, foot width at ball, ankle circ., heel height | X width, Z length, Y only for boot shaft (calf circ.) | 5–10 mm inside | Socket: foot bone; toe section skinned if flexing |
| Knee brace / pad | Knee circ. (centre), thigh circ. 10 cm above, calf circ. 10 cm below, knee joint axis | X/Z from the three circumferences | 3–8 mm | Semi-rigid: bound to knee, straps skinned to thigh/shin |
| Elbow pad | Elbow circ., forearm circ., upper-arm circ. | X/Z circumferences | 3–8 mm | Semi-rigid: elbow bone |
| Shoulder pads | Shoulder width, chest circ., neck opening, deltoid circ. L/R | X width, Z depth | 15–30 mm (rigid shell) | Socket: chest/clavicle; straps skinned |
| Gloves | Hand length, palm circ., finger lengths (if fingered) | Per-hand; fingers unscaled in length ratio | 2–5 mm | Skinned to hand + finger bones. No finger bones on target = fingerless variant only. |
| Wrist tape / band | Wrist circ., forearm circ. at band top | X/Z circumferences | 1–3 mm | Skinned: wrist |
| Arm sleeve / straps | Upper-arm circ., elbow circ., forearm circ., segment lengths | Per segment | 0–3 mm | Skinned arm chain |
| Chains / necklace | Neck circ., chest drape point, pendant rest position | Drape length only | n/a — simulated drape | Socket: neck/chest + cloth/chain sim |
| Belt / harness / garter | Waist or thigh circ. at exact worn height, loop drop | Circumference at worn height | 2–6 mm | Skinned to underlying segment |
| Mouthguard | Dental arch width/length (or head width proxy if no teeth mesh) | X/Z arch | 0 mm (in mouth) | Socket: jaw/head |

Fit algorithm per piece (no exceptions):
1. Read target `fit_measurements`. 2. Compute per-axis scale from **landmark ratios** (target ÷ garment's authored body), never from height. 3. Apply scale per segment in the garment's local segment frames. 4. Snap origin to the slot's bone/socket (off-origin parts — the v2 chains were 13–19 m off-origin — fail QA outright). 5. Transfer weights (§5). 6. Offset surface by the slot clearance along normals. 7. QA gates (§7).

## 4. Route B: Wrap-style transfer for unique hero bodies

For each hero girl, per garment:
1. **Corresponding landmarks**: mark the §3 landmark set on both neutral base and hero body (same names, same order).
2. **Wrap deform**: deform garment from neutral-body shape to hero-body shape using a Wrap3/Wrap4-style wrap (or Blender Surface Deform → Shrinkwrap + corrective smoothing as the free fallback) driven by the landmark correspondence, not by bounding box.
3. **Preserve garment detail**: transfer in this order — shape (wrap) → UVs (unchanged, wrap does not re-UV) → skin weights (data transfer, §5) → materials/decals (§6).
4. **Collision offset**: push garment out along body normals by slot clearance; relax with 2–3 smoothing passes constrained to not shrink below clearance.
5. Record in manifest: source garment, target girl, wrap tool/settings, before/after vertex count (must be identical — wrap deforms, it does not retopologise; if topology changed, it was a rebuild, log it as such).

## 5. Skin weights, Marvelous Designer route, hard vs soft

**Data-transfer skin weights (all skinned pieces):** Blender Data Transfer modifier (or equivalent), nearest-surface / projected-face interpolation from the body mesh underneath, limited to the bones of the underlying chain, then normalise, then remove weights <0.01, then a pose test (see QA). Never hand-paint a whole garment from zero when a body exists underneath it.

**Marvelous Designer pattern route (new garments, esp. jerseys, shorts, singlets, jackets):** garment starts as a 2D pattern, is sewn and draped by cloth simulation onto the target avatar. This is the route for any piece whose v2 version "doesn't look like the real thing" (socks excluded — socks are skinned tubes following §3, not patterns). MD output → retopologise to game density → transfer weights as above → bake. Pattern files are source; keep them in the repo next to the mesh.

**Hard gear = sockets, soft gear = skinned. No third option.**
- Socket/rigid: helmet, facemask, visor, shoulder pad shells, cleat soles, mouthguard. Parent to one bone, offset in manifest, zero skin weights.
- Semi-rigid: knee brace, elbow pad. Core bound to the joint bone, straps/edges skinned to adjacent segments.
- Skinned-soft: everything textile. Weights from data transfer only.
- Cloth sim: loose items only (jacket, skirt, chains, hair cards where rigged) — Godot cloth / Jolt soft body, baked or real-time per mode budget. Rigid and skin-tight pieces never get cloth sim.

**Poke-through hiding:** every slot declares a `hide_body_regions` list (body vertex groups / material zones). When a slot is occupied, the engine hides the body region under it (WWE-style body masking). This, plus clearance, is the poke-through system — not making garments bigger. Selene warning: her file is 55 separate body-part meshes; hiding a region leaves a hole. She gets no hide-based slots until she is re-based onto a continuous body (Route A) — log as a known defect, do not work around it by oversizing.

## 6. Materials and decals

- Team variants are **palette/material swaps on one geometry** (the v2 `Team*` role materials and `SLOT_*` picker materials are the right idea — keep them). A new team is a new palette row, never a mesh rebuild.
- Decals (team wordmark, badge, player name, number, eye-black, tattoos) are a **separate decal pass**: projected/decal geometry or a decal texture layer bound to the garment's UVs. v2 status: PNGs exist, hookup never done = kits are not finished until decals render on the worn kit.
- White kits must carry a contrast rule: trim/piping/decal in team secondary colour, and material roughness variation so a white jersey does not read flat white (v2 washout defect).
- Count **parts**, never combinations. "901 combinations" is a picker output, not built work, and is banned in status reporting.

## 7. Automated QA gates — a piece is not fitted until all pass

Run headless (Blender batch), per piece, per girl, results written to the girl's manifest:

1. **Scale sanity**: piece bbox within its §3 landmark envelope ± clearance. (Would have caught: sock 1.90 m, brace 1.89 m, chains 6.0 m.)
2. **Origin check**: origin at slot bone/socket, tolerance 1 cm.
3. **Penetration check**: garment vs body signed-distance sample — 0 vertices inside the body minus clearance tolerance, in rest pose **and** in the 5-pose test set (idle, run, tackle, grapple, celebrate).
4. **Weight check**: every garment vertex fully weighted (sum 1.0 ±0.01), only to allowed bones for the slot; no weights to deleted/missing bones.
5. **Hide check**: occupied slot's `hide_body_regions` actually hidden in render; no hole (continuous body underneath or region fully covered).
6. **3-view render**: front / three-quarter / back, worn, at game lighting, **real 3D renders only** (no concept images), checked against the reference pieces saved in `teams-kit/<team>/`. Flat-lay render is additional, never a substitute.
7. **Decal check**: wordmark, badge, name/number present and legible in the front/back renders (kits only).
8. **In-engine check**: piece loads in Godot, toggles on/off per slot, survives a Route Battle rep without visible clipping. FiveM check where the piece ships there.

Fail any gate → piece status is `FIT-FAILED (<gate>)` in the manifest. "Looks fine in Blender" is not a status.

## 8. Work order for the existing backlog

1. Stars kit v2: re-fit all 20 worn parts through §3+§7 on the Vinish base, hook up decals, close thigh gaps via clearance+hide (not resizing), add contrast trim. Then re-render and re-judge.
2. Lingerie L4/L5 pieces: exist as loose `.glb`s — fit via §3 underlayer rows, QA, then they count.
3. Cairo: palette swap + the 3 texture rows needing redraw — no new geometry.
4. Warm-up jacket (the 1 BLOCKED part in the 35-part map): Marvelous Designer pattern route.
5. Spiked pads (separate spikes from the ONYX corset bake), clear/tinted visor (§3 visor row), wrestling singlet (full-body slot, MD route).
6. The 15 spec'd-never-built `jobs.json` items, in slot order.
