#!/bin/bash
# gated_export.sh <blend> <cfg> <min_avail_mb> <logfile>
# Waits until available RAM >= threshold (other lanes share this cell), then
# runs the standard fix_export.py in Blender 5.3.1. One export at a time.
BLEND="$1"; CFG="$2"; MINMB="${3:-3500}"; LOG="$4"
BLENDER=~/workspace/tools/blender-5.3.1-linux-x64/blender
for i in $(seq 1 40); do
  AVAIL=$(free -m | awk '/^Mem:/{print $7}')
  echo "$(date +%H:%M:%S) check $i avail=${AVAIL}MB need=${MINMB}MB" >> "$LOG"
  if [ "$AVAIL" -ge "$MINMB" ]; then break; fi
  sleep 45
done
echo "$(date +%H:%M:%S) RUN $BLEND cfg=$CFG" >> "$LOG"
timeout 1500 "$BLENDER" -b "$BLEND" --python ~/workspace/xxxsl-wiring/fix-pass/fix_export.py -- "$CFG" >> "$LOG" 2>&1
echo "$(date +%H:%M:%S) EXIT=$?" >> "$LOG"
