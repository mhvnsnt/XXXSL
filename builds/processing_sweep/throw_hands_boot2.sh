#!/bin/bash
# Throw Hands boot via its documented dev flow: API server + Vite dev server.
SW=~/workspace/gta6-sports-league-mod/builds/processing_sweep
cd $SW/work/throw-hands || exit 1
node dist-server/server.mjs > $SW/logs/throw-hands-server.log 2>&1 &
SRV=$!
npm run dev > $SW/logs/throw-hands-vite.log 2>&1 &
VITE=$!
sleep 14
grep -m2 "Local:" $SW/logs/throw-hands-vite.log >> $SW/logs/web-boots2.log
out=$(cd $SW/shots && node shot.mjs "http://localhost:5173/" "$SW/shots/throw-hands.png" 8000 2>/dev/null)
echo "throw-hands-dev | $out" >> $SW/logs/web-boots2.log
kill $VITE $SRV 2>/dev/null
