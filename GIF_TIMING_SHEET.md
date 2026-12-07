# Animation timing study — Roku GIF + Sk1p Lucia preview (2026-12-06 intake)

## 1. Roku GIF (gifdoozer) — `roku-gifdoozer.gif`

- File: GIF89a, 800×800, 9,438,192 bytes, downloaded from the signed CDN link
  (the URL as supplied was missing `X-Amz-SignedHeaders=host`; appending that
  one parameter made the signature valid — downloaded before the
  2026-12-07 13:00 UTC expiry).
- Frames: **30**, all frames extracted to `roku-frames/f001–f030.png`.
- Timing: frame durations alternate 30/40 ms → **1,000 ms total, ~30 fps
  effective (avg 33.3 ms/frame)**. One second, one beat cycle.
- Content: extreme close-up POV of Roku (pink bob + horns, heavy winged
  eyeliner, red eyes, nose-stripe markings), mouth open, tongue extended
  toward a hand in the foreground, neon shutter background, chromatic-
  aberration grade. She is otherwise clothed (striped top, spiked choker).

### Motion analysis (per-frame pixel-diff + region tracking)
- **No static frames**: every consecutive frame pair differs (mean abs diff
  2.7–5.1 on a 0–255 scale). The whole shot breathes/sways continuously.
- **Head bob (main beat)**: face-region registration shows a smooth vertical
  drift: 0 px at f1 → −6 px (down) held across **f11–f16** → back to +1 px by
  **f28–f30**. One slow down-and-return nod/bob per loop (~0.5 Hz at loop
  rate), with a slight lateral drift (−1 px early → +1 px late).
- **Eyelids/expression**: dark-pixel share in the eye band falls from 8.0%
  (f1) to a minimum of 2.7–3.1% across **f11–f16**, then returns to ~8.7% by
  f28 — a gradual eyelid raise/widen peaking exactly with the bottom of the
  head bob, then relaxing. **No complete blink occurs in the 30 frames**
  (no single-frame closure spike); the eyes stay open and heavy-lidded
  throughout, gaze locked on camera.
- **Mouth/tongue**: mouth-region brightness varies 117.8–123.9 with the
  tongue visibly extending/settling between f1 and f15 (tongue longer and
  flatter at f15) — a slow continuous tongue/mouth shape change riding the
  same beat as the head bob, not a separate fast event.
- **Motion peaks** (largest frame-to-frame change): f3, f17, f20, f23 —
  the acceleration points of the bob's direction changes.
- **Loop point**: f30 → f1 diff is 5.64, slightly above the in-loop average
  (~3.7), and head position/brightness at f28–f30 land within ~1 px / 0.6
  brightness units of f1. Verdict: **near-seamless loop** — the cycle is
  designed to loop at 1.0 s; the small residual step is consistent with GIF
  palette/dither noise plus a hair of unfinished return travel.

### Timing sheet (Roku GIF)
| Beat | Frames | Time (ms) | What happens |
|---|---|---|---|
| Hold/open | 1–2 | 0–70 | Head at top of bob, eyes at rest width, tongue presented |
| Descend | 3–10 | 70–330 | Head eases down ~6 px, eyelids begin to widen |
| Bottom hold | 11–16 | 330–530 | Head at lowest point, eyes widest (dark share ~3%), tongue fully extended |
| Return | 17–27 | 530–900 | Head rises back, eyelids relax, secondary motion peaks f17/f20/f23 |
| Settle | 28–30 | 900–1000 | Head/brightness back at start values → loop to f1 |

## 2. Sk1p Lucia preview video — `sk1p-lucia-preview.webm`

- Copied from the browser download cache as instructed. VP9, 720×960,
  30 fps, 3.356 s, **100 frames** extracted to `sk1p-frames/f001–f100.png`.
- Content: **360° turntable** of Sk1p Lucia in her default outfit (red
  bandana face cover, black crop top, denim shorts, high-tops) on an orange
  studio backdrop. f1 = front, f50 = exact back view, f100 ≈ f1
  (last→first mean diff 0.09 — a clean seamless turntable loop).
- Motion: model is static in a standing pose; only the camera/model rotates
  (~3.6°/frame). Per-frame diff is low and smooth (1.2–1.9), rising slightly
  at the profile transitions (f37–f44, f61–f71) where the silhouette changes
  fastest. No blinks, no expression change, no idle animation — it is a
  model-showcase turntable, not a performance clip. Useful as the visual
  reference for her default outfit and proportions from all sides.

## Method note
Frame extraction: ffmpeg (GIF → PNG sequence; WebM → PNG sequence).
Motion beats measured with PIL/NumPy: whole-frame mean-absolute-difference,
face-region template registration (±6 px search), and eye-band dark-pixel
share as an eyelid proxy. Expression calls are from those measurements plus
direct viewing of f001/f015 (Roku) and f001/f050 (Lucia).
