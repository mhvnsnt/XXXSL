#!/bin/bash
# Boot tests batch 2.
SW=~/workspace/gta6-sports-league-mod/builds/processing_sweep
boot () {
  name=$1; dir=$2; port=$3; waitms=$4
  (cd "$dir" && python3 -m http.server $port >/dev/null 2>&1 &)
  sleep 2
  out=$(cd $SW/shots && node shot.mjs "http://localhost:$port/" "$SW/shots/$name.png" $waitms 2>/dev/null)
  echo "$name | $out" >> $SW/logs/web-boots2.log
  pkill -f "http.server $port" 2>/dev/null
  sleep 1
}
: > $SW/logs/web-boots2.log
boot breakbones $SW/work/breakbones-hall-of-meat/dist 8421 6000
boot infinity-fighter $SW/work/Infinity-Fighter/dist 8422 7000
boot openrowingmonitor $SW/work/openrowingmonitor/build 8423 5000
echo "BOOT BATCH 2 DONE" >> $SW/logs/web-boots2.log
