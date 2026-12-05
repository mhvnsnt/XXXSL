#!/bin/bash
# Bowdown boot: its HTTPS/WSS game server on 18181 serves the client; screenshot it.
SW=~/workspace/gta6-sports-league-mod/builds/processing_sweep
cd $SW/work/bowdown/server || exit 1
node server.js > $SW/logs/bowdown-server.log 2>&1 &
SRV=$!
sleep 6
head -3 $SW/logs/bowdown-server.log >> $SW/logs/web-boots2.log
out=$(cd $SW/shots && node shot.mjs "https://localhost:18181/" "$SW/shots/bowdown.png" 8000 2>/dev/null)
echo "bowdown | $out" >> $SW/logs/web-boots2.log
kill $SRV 2>/dev/null
