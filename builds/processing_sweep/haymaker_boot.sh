#!/bin/bash
# Haymaker standalone boot, definitive: fresh copy -> import -> 30-frame run.
SW=~/workspace/gta6-sports-league-mod/builds/processing_sweep
GODOT=~/workspace/tools/godot/Godot_v4.7-stable_linux.x86_64
export TMPDIR=$SW/tmp; mkdir -p $TMPDIR
rsync -a --exclude .git ~/workspace/gta6-sports-league-mod/from_repos/haymaker/godot/ $SW/work/haymaker-godot/ > $SW/logs/godot-haymaker-final.log 2>&1
cd $SW/work/haymaker-godot || exit 1
timeout 300 $GODOT --headless --path . --import --quit >> $SW/logs/godot-haymaker-final.log 2>&1
echo "--- import exit: $?" >> $SW/logs/godot-haymaker-final.log
timeout 280 xvfb-run -a -s "-screen 0 640x360x24" $GODOT --path . --rendering-driver opengl3 --resolution 640x360 --quit-after 30 >> $SW/logs/godot-haymaker-final.log 2>&1
echo "--- boot exit: $?" >> $SW/logs/godot-haymaker-final.log
grep -c "SCRIPT ERROR" $SW/logs/godot-haymaker-final.log >> $SW/logs/godot-haymaker-final.log
