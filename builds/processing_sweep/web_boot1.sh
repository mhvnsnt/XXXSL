#!/bin/bash
# Boot tests batch 1: serve a static dir, screenshot it, stop the server.
SW=~/workspace/gta6-sports-league-mod/builds/processing_sweep
FR=~/workspace/gta6-sports-league-mod/from_repos
boot () {
  name=$1; dir=$2; port=$3; waitms=$4
  (cd "$dir" && python3 -m http.server $port >/dev/null 2>&1 &)
  sleep 2
  out=$(cd $SW/shots && node shot.mjs "http://localhost:$port/" "$SW/shots/$name.png" $waitms 2>/dev/null)
  echo "$name | $out" >> $SW/logs/web-boots.log
  pkill -f "http.server $port" 2>/dev/null
  sleep 1
}
: > $SW/logs/web-boots.log
boot knight-duel $SW/work/knight-duel/dist 8411 6000
boot super-bash-folds $SW/work/super-bash-folds/dist 8412 6000
boot wrestli6game-3 $SW/work/wrestli6game-3/dist 8413 6000
boot ragdoll-wrestler $FR/ragdoll-wrestler 8414 5000
boot wh-mocap-viewer $FR/wh-mocap-viewer 8415 5000
echo "BOOT BATCH 1 DONE" >> $SW/logs/web-boots.log
