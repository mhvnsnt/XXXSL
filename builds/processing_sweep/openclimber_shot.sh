#!/bin/bash
# OpenClimber: fresh copy -> import -> Xvfb run + ffmpeg grab.
SW=~/workspace/gta6-sports-league-mod/builds/processing_sweep
GODOT=~/workspace/tools/godot/Godot_v4.7-stable_linux.x86_64
export TMPDIR=$SW/tmp; mkdir -p $TMPDIR
rsync -a --exclude .git ~/workspace/gta6-sports-league-mod/from_repos/study_only/openclimber/ $SW/work/openclimber/ > /dev/null 2>&1
cd $SW/work/openclimber || exit 1
timeout 300 $GODOT --headless --path . --import --quit > $SW/logs/godot-openclimber-import.log 2>&1
echo "import exit: $?" >> $SW/logs/godot-openclimber-import.log
Xvfb :97 -screen 0 1024x576x24 >/dev/null 2>&1 &
XVFB_PID=$!
sleep 2
DISPLAY=:97 $GODOT --path . --rendering-driver opengl3 --resolution 1024x576 > $SW/logs/godot-openclimber-run.log 2>&1 &
GODOT_PID=$!
sleep 45
DISPLAY=:97 ffmpeg -y -loglevel error -f x11grab -video_size 1024x576 -i :97 -frames:v 1 $SW/shots/openclimber.png
echo "grab exit: $?"
kill $GODOT_PID $XVFB_PID 2>/dev/null
