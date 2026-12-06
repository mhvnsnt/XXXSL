# San Antonio Stars — in-game kit proof (Jill Valentine, captain)

Date: Dec 6, 2026. Team: San Antonio Stars (white MAIN / bright yellow-gold
SECONDARY / teal seafoam TERTIARY / emerald green 4TH / hot pastel neon pink
edges, S★T★A★R★S). Proof order: Stars first, then Cairo, then the rest.

## What this is — and what it is NOT

**It IS:** a working Blender assembly of the REAL downloaded parts, recolored
to the locked Stars colorway, exported as one `.glb`, and imported into
Godot 4.3 successfully. It proves the pull → recolor → assemble → export →
import pipeline works end to end.

**It is NOT:** a finished fitted kit on Jill. The figure in the renders is
a grey/brown STAND-IN mannequin built from Blender primitives — NOT the
Quaternius base, NOT Jill, NOT rigged. Fitting to a real body waits on the
Quaternius Universal Base Characters download, which is BLOCKED behind
itch.io's JS purchase flow (needs a live-browser click). Do not present
these renders as the finished player model.

## Files

- `san-antonio-stars-kit-proof.glb` (1,935,244 B) — the assembled kit
- `stars-proof-front.png` — front view on the stand-in mannequin
- `stars-proof-three-quarter.png` — three-quarter view
- `stars-proof-flatlay.png` — top-down flat lay of the same 8 parts
- Build script: `../scripts/build_stars_proof.py` (Blender 4.0.2, headless,
  Workbench renders — this box has no EGL/GPU, EEVEE times out)

## Parts in the proof (all real, downloaded — see `../sources/`)

| Part | Source file | Licence | Tris | Color in proof |
|---|---|---|---|---|
| Football helmet (+ Face_Mask + Chin_Strap) | Vinish `football-helmet.glb` | CC BY 4.0 | 35,492 | white shell, teal mask |
| Shoulder pads | 3DAssets stadium kit pads | CC0 | 624 | teal |
| Receiver gloves (pair, flat) | 3DAssets stadium kit gloves | CC0 | 144 | white |
| Knee + elbow pad set | 3DAssets pad set | CC0 | 544 | emerald |
| Cleats (pair) | 3DAssets stadium kit cleats | CC0 | 1,200 | gold |
| Mouthguard | 3DAssets stadium kit mouthguard | CC0 | 204 | hot pink |
| Athletic shorts | Vinish `athletic-shorts.glb` | CC BY 4.0 | 23,828 | white |
| Shin guards | 3DAssets shin guards | CC0 | 1,184 | white |

Total in proof: ~63,220 tris (shorts + helmet dominate; both are candidates
for decimation before shipping).

## Godot test

Project in `../godot-test/` (Godot 4.3, `gl_compatibility`). Import run:
`godot --headless --path . --import` — exit 0, `.scn` generated (1,989,244 B).
One warning only: "Ignoring face with non-finite normal in LOD generation"
— a degenerate face in one of the low-poly source meshes; harmless for the
proof, fix by cleaning the source mesh before shipping. No cloth sim was run
in this proof (SoftBody3D + Jolt applies to the jersey/bikini cloth parts,
which are Sketchfab-blocked and not in this assembly yet).

## Known visual issues (seen in the renders, not hidden)

- The gold badge disc reads as a gold blob at the throat — it is a
  placeholder for the S★T★A★R★S badge decal (decal content is still 0).
- The shorts are mostly hidden behind the mannequin torso — placement is
  approximate; the flat-lay render shows them properly.
- Gloves / cleats are flat pairs as downloaded; they do not wrap a hand or
  foot yet — that needs the real base body + fitting pass.
- The mannequin is blocky by design (primitives). It is a scale reference
  only.

## Next steps (in order)

1. Live-browser pull: Quaternius base + Modular Outfits (itch.io) and the
   10 Sketchfab CC BY models (account/token) — the jersey / sports bra /
   bikini / lingerie / cleats / socks parts depend on these.
2. Refit this same assembly onto the Quaternius Female base, replace the
   mannequin, add the jersey / crop / bikini parts when pulled.
3. Decal pass: numbers / names / badges as PNG textures (Pantera decal
   mechanism exists; league content is 0).
4. Then Cairo Sphinxes (Ana Amari) with the same template, then the rest
   team by team.
