#!/bin/bash
# Web batch 2: breakbones (legacy peer deps), Infinity-Fighter, openrowingmonitor.
SW=~/workspace/gta6-sports-league-mod/builds/processing_sweep
SRC=~/workspace/gta6-sports-league-mod/from_repos
# breakbones: deps already copied by batch 1; just fix install + build
cd $SW/work/breakbones-hall-of-meat && npm install --legacy-peer-deps --no-audit --no-fund > $SW/logs/web2-breakbones.log 2>&1
echo "--- install exit: $?" >> $SW/logs/web2-breakbones.log
npm run build >> $SW/logs/web2-breakbones.log 2>&1
echo "--- build exit: $?" >> $SW/logs/web2-breakbones.log
# Infinity-Fighter: copy from the completed pull
rsync -a --exclude .git --exclude node_modules $SRC/Infinity-Fighter/ $SW/work/Infinity-Fighter/ > $SW/logs/web2-infinity.log 2>&1
cd $SW/work/Infinity-Fighter && npm install --no-audit --no-fund >> $SW/logs/web2-infinity.log 2>&1
echo "--- install exit: $?" >> $SW/logs/web2-infinity.log
npm run build >> $SW/logs/web2-infinity.log 2>&1
echo "--- build exit: $?" >> $SW/logs/web2-infinity.log
# openrowingmonitor
rsync -a --exclude .git --exclude node_modules $SRC/openrowingmonitor/ $SW/work/openrowingmonitor/ > $SW/logs/web2-openrowing.log 2>&1
cd $SW/work/openrowingmonitor && npm install --no-audit --no-fund >> $SW/logs/web2-openrowing.log 2>&1
echo "--- install exit: $?" >> $SW/logs/web2-openrowing.log
npm run build >> $SW/logs/web2-openrowing.log 2>&1
echo "--- build exit: $?" >> $SW/logs/web2-openrowing.log
echo "WEB BATCH 2 DONE" >> $SW/logs/web2-done.log
