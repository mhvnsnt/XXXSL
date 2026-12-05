# Your TeraBox .blend files

Checked 2026-10-14 — exactly **1** `.blend` file on the drive:

| File | Location | Size | Modified |
|---|---|---|---|
| `Scarlett_tqZQxXx.blend` | All Files (root) | 514.5 MB | Oct 13, 2026 |

## Bringing it into the playground

`scenes/scarlett_playground.blend` is staged and waiting for it: ground,
3-point lighting, camera framed for a ~1.8m character, 120 frames, and a
`START_HERE` text block with these steps built in (plus the jiggle script
embedded, ready to run from the Text Editor).

1. Download it from TeraBox to this repo's `local_models/` folder
   (gitignored — 514MB can't go in git). NOTE 2026-10-14: TeraBox web
   blocks browser downloads of files this size (large-file modal, no
   bypass) — use the TeraBox PC/mobile client, or a share link.
2. **Link (recommended, non-destructive):** in the stage scene,
   File > Link > `local_models/Scarlett_tqZQxXx.blend` > Collections
   (or Objects). The model stays untouched in TeraBox; your poses and
   physics live in the playground scene.
3. **Append (to edit the rig):** File > Append > Armature/Mesh. Only if you
   need to change the rig itself.
4. With the armature selected in Pose Mode, run the embedded
   `setup_jiggle_bones.py` on any tail/hair/chain bones, then work
   the drills in `practice/`.

## Disk note
514 MB is heavy — keep ONE local copy in your working folder and the
canonical copy in TeraBox. Don't duplicate it across scenes; link it.
