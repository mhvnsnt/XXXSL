# Pond clothing measurement + fit template — 2026-12-15

Source: mhvnsnt/physics-playground-pwa examples/pond/Pond.glb, 12,233,228 B,
sha256 0f32ad35b901566f6b6144961ef32b85a5ec766ca219abaad4d2d7dec4a8c8cd (matches inventory).
Measured from bind-pose mesh vertices. Model units are primary; cm use the
capture normalization (1.75 m incl. goggles) = 39.3 cm per model unit, so
head top ≈1.67 m. Circumference = ellipse estimate from width/depth section.

## Body measurements (suit body Holo.001 + head/hands Tsuyu)
| region | y (units) | width cm | depth cm | circ. cm |
|---|---|---|---|---|
| head | 3.65 | 27.1 | 20.4 | 75.1 |
| jaw | 3.50 | 20.9 | 18.2 | 61.4 |
| neck | 3.40 | 12.5 | 16.3 | 45.4 |
| bust | 2.90 | 31.0 | 31.8 | 98.7 |
| underbust | 2.70 | 27.4 | 22.3 | 78.3 |
| waist | 2.60 | 22.1 | 14.3 | 57.7 |
| beltline | 2.55 | 23.9 | 14.4 | 61.1 |
| hip | 2.15 | 35.4 | 24.3 | 94.6 |
| pelvis | 2.00 | 35.3 | 22.1 | 91.4 |
| thigh top (both) | 1.80 | 34.3 | 17.8 | — |
| single thigh | 1.70 | 17.2 | 17.6 | 54.7 |
| single thigh low | 1.40 | 12.3 | 14.3 | 41.8 |
| upper arm | x0.60 | 9.1 | 9.1 | 28.5 |
| elbow | x0.89 | 7.8 | 7.4 | 24.0 |
| forearm | x1.15 | 7.9 | 7.7 | 24.4 |
| wrist | x1.43 | 4.4 | 4.9 | 14.7 |

Joints (units): spine y2.082, chest spine.003 y2.797, shoulder x±0.34 y3.135,
elbow/forearm x±0.888, wrist/hand x±1.429, hip/thigh x±0.272 y2.081,
knee/shin y1.076, ankle/foot y0.174, toe y0.044 z0.181.
Suit legs end y1.31; below that boots are the leg surface (boot section:
y1.3 w14.3 d14.4 cm, calf y0.9 w15.8 d14.3, ankle y0.3 w6.7 d7.8).

## Her clothing pieces, measured
| piece | size cm (W×H×D) | y range units | clearance to body |
|---|---|---|---|
| suit (Holo.001) | 102.1×81.2×36.6 (T-pose span) | 1.31–3.377 | body-shaped, 0 (it is the body surface) |
| belt | 25.1×7.3×17.9 | 2.473–2.657 | median 11.4 mm, p10 3.8, p90 19.3 |
| mask | 19.6×6.9×12.3 | 3.508–3.684 | median 2.0 mm (skin-tight) |
| goggles | 33.0×16.3×32.0 | 3.847–4.261 | sits above head, median 85.9 mm to body |
| gloves (each) | 27.1×12.4×13.1 | x1.224–1.913 | median 4.2 mm |
| boots (each) | 21.2×63.9×36.9 | −0.187–1.44 | leg surface below y1.31 |
| hair | 48.4×87.5×47.5 | 1.899–4.125 | own hair, keep |

Key finding: the green suit is not a layer over a bare body in this file —
Holo.001 IS the torso/arm/leg surface, head+hands are the Tsuyu mesh.
Belt/mask/goggles/gloves/boots/hair are separate swappable pieces.
True outfit swap needs the bare body from source blend
(western-heart smutbase6 pond-tsuyu.blend) or suit-as-base-layer styling.

## Fit template for other clothing (per region, add clearance)
- Tops/brassiere: bust circ 98.7 cm, underbust 78.3, target y2.60–3.32 units,
  half-width 0.44 units, depth centre z≈0.10, depth half 0.42. Clearance 4–8 mm tight, 15–25 mm loose.
- Bottoms/tights: waist 57.7, hip 94.6, thigh 54.7 each, target y1.32–2.60,
  half-width 0.48 units, depth half 0.34. Clearance 4–8 mm tight.
- Belt: y2.47–2.66, inner width 25.1 cm, depth 17.9 cm, sits ~11 mm proud.
- Gloves/wrist: wrist circ 14.7 cm at x±1.43, glove span x1.22–1.91.
- Boots/shoes: foot toe z0.181, boot top y1.44, calf circ ≈47 cm (from boot section).
- Mask/face: y3.51–3.68, width 19.6 cm, 2 mm clearance.
- Goggles/headgear: head width 27.1 cm at y3.65, goggle seat y3.85+.
- Method: own pieces first; other outfits profile-fitted per region above
  (never uniform scale — Pond torso is compressed vs legs), weights
  transferred to her 224-bone rig, body-hide under tight slots.
  Actual WWE 2K26 Thea Hail brassiere+tights used for alternate proof.

## Alternate outfit proof
pond-alternate-outfit.png — actual 2K26 Thea Hail brassiere + tights
profile-fitted to the measurements above over her suit base layer,
belt/mask/goggles/gloves removed, own hair + boots kept.
