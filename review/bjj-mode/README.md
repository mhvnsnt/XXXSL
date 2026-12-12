# BJJ paired proofs (Dec 11-12, 2026)

7 GrappleMap transitions (public domain, pinned 032c8f9; todo/wip/"..."
skipped) on two Lucias in Godot, paired-root method unchanged from the
clinch proof Jay approved. `proof.gd` generalized: any transition JSON via
`-- --json=<abs> --out=<abs frames dir>`; only clip, 2.5 s timing
(0.4 hold / 1.7 move / 0.4 hold, 20 fps, slow camera push-in), and
per-position camera framing (bbox fit + cam_dir; ground = lower/wider)
vary. Posing code untouched.

| Proof | GrappleMap source | Keyframes | MP4 frames | diff mean/min | Frozen |
|---|---|---:|---:|---|---:|
| 01-takedown-entry | to double leg | 4 | 50 | 1.487 / 0.158 | 0 |
| 02-guard-pass | x pass | 5 | 50 | 1.602 / 0.122 | 0 |
| 03-side-control | top lands in side control | 4 | 50 | 1.434 / 0.219 | 0 |
| 04-mount | top gets mount | 4 | 50 | 1.437 / 0.159 | 0 |
| 05-back-take | sprawl and circle to back | 7 | 50 | 2.212 / 0.096 | 0 |
| 06-sweep | sweep (butterfly_sweep) | 9 | 50 | 2.926 / 0.113 | 0 |
| 07-armbar | armbar | 8 | 50 | 1.400 / 0.080 | 0 |

All MP4s H.264 960x540, 2.5 s, bright (mean brightness 166-180/255);
`-still.png` = final position. Exact numbers: `audit.json`; source
descriptions/refs: `manifest.json`; clips: `data/*.json`
(`extract_transitions.py` regenerates, picks pinned by name+keyframes+
start Core heights).

## Flaws, plain (looked at first/middle/last frame of every proof)

- **Lucia is clay-white in all 7** — her GLB skin material carries no
  texture (known source fault, skin fix owed). No textured girl with the
  same Rigify bone names was readily in the landing-clone models
  (Laura/Mileena bone names differ; Laura is 92 MB) — checked, not hunted.
  Eirie not used.
- Bodies interpenetrate and merge visually (same white on white);
  arms sink into torsos, hair is a white mass, some limbs look stretched
  or thin, feet float (no foot-plant IK; GrappleMap heights as-is).
- 01: defender's leg kicks up oddly mid-shot; shooter ends bent double
  under her — level change reads, grip on the legs does not.
- 02: bottom girl levitates horizontal mid-pass; final pass position reads.
- 03: top girl plank-stiff across her; side control reads, pressure doesn't.
- 04: mount reads at the end; legs tangled, bottom arm flails out.
- 05: circling to the back reads; one leg stretches long and straight.
- 06: reversal reads (bottom ends on top); mid-roll bodies merge into one mass.
- 07: weakest read — falls back with legs up, but the trapped arm is not
  clearly visible; final tangle could pass for a scramble.

Disc: rendered in /tmp + transient `.frames/` (both deleted after encode);
import cache reused from wobbly-rig-fix lane (same Lucia hash), deleted
with the /tmp project. Workspace outputs ~2.1 MB total.
