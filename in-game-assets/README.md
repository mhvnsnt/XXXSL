# XXXSL — In-game assets (real 3D parts, not hand-tooled)

Marquis Dec 6, 2026: use industry-standard top-level parts we can get;
do NOT hand-tool / make from scratch UNLESS no good version exists out
there. Show them all, for every team and every part, multiple variations
per part, different styles per team AND per character.

## What is here

| File / folder | What it is |
|---|---|
| `variation-table.md` + `variation-table.csv` | **1,755 variations** (135 per team × 13 teams), ≥3 styles per part per team, with per-character variation notes and Carolina DEFAULT/SECONDARY flags. 429 rows were marked REPO-HUNT PENDING at write time — see the merged doc for their resolution. |
| `HAVE-VS-NEED-MERGED.md` | Merged HAVE vs NEED: open-source pull + repo hunt combined, per part, with the corrected verdicts. |
| `CREDITS.md` | Every CC BY author + URL, and what is NOT used and why. |
| `sources/` | **25 real GLBs downloaded (7.9 MB)**, each in its own folder with `SOURCES.md`/`BLOCKED.md`: Vinish CC BY 4.0 (helmet, shorts, jewelry, watches), 3DAssets.dev CC0 (pads, gloves, cleats, mouthguard, helmet, shin guards). All verified `glTF` magic on disk. |
| `repo-hunt-gaps.md` + `have-vs-need-corrected.md` | Repo hunt over all 176 mhvnsnt repos: 15 of 35 gap parts have a usable file; 20 still have nothing. |
| `san-antonio-stars/` | **Stars proof**: assembled kit `.glb` (1.9 MB, ~63k tris), 3 renders, README with honest limits. Proves pull → recolor → assemble → export → Godot import. |
| `godot-test/` | Godot 4.3 test project — import exit 0, `.scn` generated. |
| `scripts/build_stars_proof.py` | Blender 4.0.2 headless build script for the proof. |

## Headline findings

- **The correction holds up in part.** Real usable files WERE missed by the
  first hunt — Megami commission files (garter belt, stockings → knee-high
  socks, pantie, choker), KayKit CC0 (tops/bottoms/knight helmet), Cape
  Jones belt, Pantera decal mechanism, AshLane, Bannon originals. But
  **none of it is labeled Tekken/2K26**: every file actually carrying a
  "2k26" / "WWE 2k" / "Tekken 6/7" label is the commercial game itself
  (verified file by file). No fan-made 2k26-labeled clothing piece exists.
- **Biggest blocker: the base.** Quaternius Universal Base Characters (CC0)
  + Modular Outfits need a live-browser itch.io click; the 10 Sketchfab CC
  BY models need a Sketchfab account/token. Without them there is no body
  to fit the kit to and no jersey/bra/bikini mesh. The Stars proof uses a
  labeled stand-in mannequin instead — see its README.
- **Still genuinely gap:** arm sleeves, wrist tape, harness (usable source),
  leg/arm straps, decal CONTENT (numbers/names/badges — mechanism exists,
  content is 0), eye black, tattoos, football-cut jersey master, thong,
  pasties/c-string, uniform + casual separates.

## Tools installed for this job

- Blender 4.0.2 (apt) — headless, Workbench renders (no EGL/GPU on this box)
- Godot 4.3 stable (`~/workspace/.tools/Godot_v4.3-stable_linux.x86_64`)

## Nothing written to GitHub. No commercial game rips used.
