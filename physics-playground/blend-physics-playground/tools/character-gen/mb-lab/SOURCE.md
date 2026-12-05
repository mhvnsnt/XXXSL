# MB-Lab — source

- Source: https://github.com/koltthekreator/mb-lab
- Pinned tag: `1_8_1` (community fork of ManuelBastioniLAB; `bl_info`
  blender minimum (4, 0, 0) — built for Blender 4.0+).
- License: **GPL-3.0** (code; `license.txt` in the repo. Base meshes under
  the same package).
- What: parametric character generator — dial-driven realistic humanoid
  bodies (age, mass, tone, proportions, ethnicity presets), with generated
  rigs, skin materials, hair, and expression shape keys. One click gives
  you a full body to practice binding, rigging, and jiggle physics on.
- **Why NOT vendored:** the package is 278MB (277MB of it is `data/` —
  the base humanoid meshes every generated character is built from). Over
  the repo's 200MB single-pull budget, and disk is tight. Use
  `install.sh` instead: `bash install.sh` fetches the pinned release zip
  (~105MB) and extracts it to `~/workspace/tools/mb-lab`.
- Not yet enable-tested in this repo's Blender 4.0.2 (pulled after the
  headless test pass). The fork's `bl_info` targets Blender 4.0, and the
  1.8.x line is the Blender-4-compatible maintenance branch — enable it
  and report issues.
- Install: `bash install.sh`, then in Blender: Edit > Preferences >
  Add-ons > Install from Disk > pick the installed folder > enable MB-Lab.
  Panel appears in View3D > Tools > MB-Lab.
