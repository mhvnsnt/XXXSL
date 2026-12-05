#!/bin/bash
# Throw Hands boot: run its built node server, screenshot the UI it serves.
SW=~/workspace/gta6-sports-league-mod/builds/processing_sweep
cd $SW/work/throw-hands || exit 1
node dist-server/server.mjs > $SW/logs/throw-hands-server.log 2>&1 &
SRV=$!
sleep 6
head -3 $SW/logs/throw-hands-server.log >> $SW/logs/web-boots2.log
out=$(cd $SW/shots && node shot.mjs "http://localhost:8787/" "$SW/shots/throw-hands.png" 7000 2>/dev/null)
echo "throw-hands | $out" >> $SW/logs/web-boots2.log
kill $SRV 2>/dev/null
