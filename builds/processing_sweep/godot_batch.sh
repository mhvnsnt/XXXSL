#!/bin/bash
# Godot standalone processing: copy -> headless import -> xvfb boot of main scene.
SW=~/workspace/gta6-sports-league-mod/builds/processing_sweep
SRC=~/workspace/gta6-sports-league-mod/from_repos
GODOT=~/workspace/tools/godot/Godot_v4.7-stable_linux.x86_64
mkdir -p $SW/work $SW/logs
run_proj () {
  name=$1; srcdir=$2
  log=$SW/logs/godot-$name.log
  echo "===== $name $(date -Is) =====" > $log
  rsync -a --exclude .git "$srcdir/" $SW/work/$name/ >> $log 2>&1
  cd $SW/work/$name || { echo "COPY FAIL" >> $log; return; }
  timeout 240 $GODOT --headless --path . --import --quit >> $log 2>&1
  echo "--- import exit: $?" >> $log
  timeout 120 xvfb-run -a -s "-screen 0 1280x720x24" $GODOT --path . --quit-after 150 >> $log 2>&1
  echo "--- boot exit: $?" >> $log
}
run_proj godot-active-ragdoll $SRC/godot-active-ragdoll
run_proj bounded-buoyancy $SRC/bounded-buoyancy
run_proj openclimber $SRC/study_only/openclimber
run_proj haymaker-godot $SRC/haymaker/godot
echo "GODOT BATCH DONE" >> $SW/logs/godot-batch-done.log
