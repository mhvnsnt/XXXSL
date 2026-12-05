#!/bin/bash
# Native boot grabs: OpenBOR (engine menu), open-golf.
SW=~/workspace/gta6-sports-league-mod/builds/processing_sweep
export TMPDIR=$SW/tmp
Xvfb :96 -screen 0 1024x576x24 >/dev/null 2>&1 &
XVFB_PID=$!
sleep 2
cd $SW/work/openbor/build && (DISPLAY=:96 timeout 18 ./OpenBOR > $SW/logs/openbor-boot.log 2>&1 &)
sleep 12
DISPLAY=:96 ffmpeg -y -loglevel error -f x11grab -video_size 1024x576 -i :96 -frames:v 1 $SW/shots/openbor.png
echo "openbor grab: $?"
sleep 8
cd $SW/work/open-golf/build && (DISPLAY=:96 timeout 18 ./golf > $SW/logs/open-golf-boot.log 2>&1 &)
sleep 12
DISPLAY=:96 ffmpeg -y -loglevel error -f x11grab -video_size 1024x576 -i :96 -frames:v 1 $SW/shots/open-golf.png
echo "golf grab: $?"
kill $XVFB_PID 2>/dev/null
