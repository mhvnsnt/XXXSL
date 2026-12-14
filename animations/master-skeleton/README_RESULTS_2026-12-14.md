# Master skeleton batch 1: 10 girls (Dec 14 2026)

Marq's words (11:43 AM CST, Dec 14), verbatim:
> "Yeah, do whatever you need to do for that in that repo and for that game and that conversation, but while keeping all of the models and characters, keys, and animations and morphs and all that they come with. Pretty much when you use the base universal skeleton, don't get rid of the fully like boned and rigged skeleton they come with, that comes with all the bones and things. Don't get rid of all those."

Marq's words (12:02 PM CST, Dec 14), verbatim:
> "Alright, keep working on all of that, get all of that done. I don't know why you ask me questions instead of just working, knowing what needs to be done. It's like you're working slow and holding up the work, man."

Marq's words (12:42 PM CST, Dec 14, xxsfl channel), verbatim:
> "There's supposed to be way more than 10 girls, though. There's supposed to be 234 for all the different sports teams and the mascots and everything."

## What this batch is
- **Master target:** the Quaternius Universal Animation Library rig (65 bones with fingers, Rigify `DEF-` names). Its 45 clips are retargeted onto each girl's **own** rig. Her original file is never changed: every bone, shape key, morph, physics bone and animation she came with stays.
- **What ships:** one animations-only file per girl, `builds/siren_league_game/models/master_anims/<girl>_anims.glb` (6 to 26 MB). The game plays it on her original model: `master_anims_on_original_test.gd` has `attach_master_clips(girl_root, anims_scene)`, which adds the clips as the animation library `master` (e.g. `master/Walk_Loop`).
- **Why not full baked copies:** a full copy per girl is 75 to 440 MB (textures repeated). For 236 girls that would push the repo past GitHub's size limit (it's at about 77 GB). The clips-only file keeps her own model as the single source.

## Results (Godot 4.7.2, in-engine)
| Girl | Body bones | Master clips | Tracks resolve on her rig | Clips that move |
|---|---|---|---|---|
| midna | 1208 | 45 | 192 of 192 | 42 of 45 |
| marisa | 877 | 45 | 978 of 978 | 42 of 45 |
| laura_matsuda | 949 | 45 | 154 of 154 | 42 of 45 |
| mandy_std_v4 | 387 | 45 | 87 of 87 | 42 of 45 |
| lucia_hobossy_std_v3 | 765 | 45 | 141 of 141 | 42 of 45 |
| vicki_std_v2 | 387 | 45 | 87 of 87 | 42 of 45 |
| lucia_sk1p | 339 | 42 + her own 6 | 103 of 103 | 45 of 48 |
| eirie_live | 188 | 45 | 67 of 67 | 42 of 45 |
| arzu_live | 188 | 45 | 67 of 67 | 42 of 45 |
| nanami_live | 188 | 45 | 67 of 67 | 42 of 45 |

0 failures. The 3 clips that hold still are `Pistol_Aim_Down/Neutral/Up`, which are still poses in the source library too.

Screenshots (rendered in Godot, her original model playing the master clips): `animations/master-skeleton/screenshots/` (Idle, Walk, Jog_Fwd, Punch_Cross per girl; `CONTACT_SHEET_all10.png` shows all 40).

## Fixes made in this batch
1. **Lucia sk1p**: her file already carried 6 animations (Fall, Run, Hit_Chest, Jog_Fwd, Walk, Idle). They are now kept exactly as they came, and the library clips that would land on the same in-game name are skipped so hers win.
2. **Hip height**: hip movement is now scaled by the ratio of rest hip heights, not bone lengths (bone lengths are unreliable on DAZ/CC and centimetre rigs). Before the fix Marisa sank into the floor and floated; Midna and Laura barely bobbed.
3. **Centimetre rigs** (Marisa, armature scale 0.01) bake correctly.

## Notes
- **laura_matsuda**: today's main (commit 111337e, 12:57 PM CST) replaced `models/laura_matsuda.glb` with a different file (213 nodes, UE-mannequin bone names). Her master clips were baked from the earlier file, blob `5e36cbdbb57a62b1126755cf7b8eb6f1d6b32997` (her 949-bone Rig_2.0). If the new file is meant to stay, she needs a rebake against it.
- **mandy_std_v4, lucia_hobossy_std_v3, vicki_std_v2**: their original GLBs aren't under `models/` on main, so the in-repo test reports them as not loading until those originals land there. sha256 of the originals the clips were baked from: mandy `69f5d1c2f45f874b34d159cfe272c0040b11abbecdf14f444aec80dda2af0f48`, lucia_hobossy `5a15a429d39b088d52d118697295e4d88cd5a1163ade8dfdfed5d43422fa1fc5`, vicki `87337f5bf657c1c21c49963194b984a82e50651143c3cc54643052f27e0e99a2`.

## Rerun
```
python bake_master_to_girl.py -- --target <girl>.glb --ual UAL1_Standard.glb --girl <girl> --map maps/<girl>.json --out <girl>_baked.glb --workdir work/<girl> [--anim-mode ACTIONS for a girl that ships her own animations]
python export_anim_only.py -- --in <girl>_baked.glb --out <girl>_anims.glb
godot --headless --path builds/siren_league_game res://tests/master_anims_on_original_test.tscn
xvfb-run godot --rendering-driver opengl3 --path builds/siren_league_game res://tests/master_girls_capture.tscn
```

## Count
10 of 236 roster spots now play the shared-skeleton clips on their own rigs in the engine (4%).
