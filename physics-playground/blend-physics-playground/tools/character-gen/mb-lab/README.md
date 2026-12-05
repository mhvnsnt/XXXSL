# MB-Lab — parametric practice bodies

MB-Lab generates full humanoid characters (body, rig, skin, hair) from
parameter dials. It's the "I need a body RIGHT NOW to practice binding /
rigging / jiggle on" tool for this playground.

## Install

```bash
bash install.sh            # downloads the pinned release (~105MB) to ~/workspace/tools/mb-lab
bash install.sh /my/path  # custom destination
```

Then in Blender 4.0.2: Edit > Preferences > Add-ons > Install from Disk >
pick the installed folder > enable **MB-Lab**. The panel lives in
View3D > Tools > MB-Lab.

## Why it's not vendored in the repo

278MB (277MB of base-mesh data) — over the single-pull budget. The
installer pins tag `1_8_1` so everyone gets the same build. See
`SOURCE.md` for license (GPL-3.0) and provenance.

## What to generate for the labs

- `practice/05-binding-lab.md` — generate a neutral adult body, then
  practice Envelope vs Automatic Weights vs Voxel Heat Diffuse binding on it.
- `practice/06-rigging-lab.md` — compare MB-Lab's generated rig against a
  Rigify human and a BlenRig biped on the same body.
- `practice/02-jiggle-bone-lab.md` — generate a body, add a ponytail/hair
  chain, run the stiff-base→loose-tip jiggle recipe on it.
