#!/bin/bash
B=~/workspace/tools/blender-5.3.1-linux-x64/blender
S=~/workspace/xxxsl-recovery/per-girl-bake/retarget_cmu_girl.py
SRC=~/workspace/xxxsl-recovery/cmu-full/src
P=~/workspace/xxxsl-game/siren_league_game
W=~/workspace/xxxsl-recovery/per-girl-bake/cmu
for girl in frieren katarin; do
  for spec in "02_02 walk data/002/02_02.bvh" "02_03 run data/002/02_03.bvh" "09_01 run data/009/09_01.bvh"; do
    set -- $spec; cid=$1; cat=$2; bvh=$3
    $B -b --factory-startup -noaudio --python $S -- --base $P/models/$girl.glb --bvh $SRC/$bvh --out $P/models/anims/cmu_girls/${girl}_cmu_${cid}_${cat}.glb --json $W/${girl}_${cid}.json --clipid $cid --category $cat --girl $girl >> $W/run.log 2>&1
    echo "done $girl $cid rc=$?" >> $W/run.log
  done
done
echo ALL_CMU_GIRL_RUNS_DONE >> $W/run.log
