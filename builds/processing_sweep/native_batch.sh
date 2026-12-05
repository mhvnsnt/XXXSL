#!/bin/bash
# Native cmake batch: copy -> configure -> build. Logs per repo.
SW=~/workspace/gta6-sports-league-mod/builds/processing_sweep
SRC=~/workspace/gta6-sports-league-mod/from_repos
mkdir -p $SW/work $SW/logs
for repo in openbor blobby-volley-2 paintown open-golf bygfoot; do
  log=$SW/logs/native-$repo.log
  echo "===== $repo $(date -Is) =====" > $log
  rsync -a --exclude .git $SRC/$repo/ $SW/work/$repo/ >> $log 2>&1
  cd $SW/work/$repo || { echo "COPY FAIL" >> $log; continue; }
  cmake -S . -B build -DCMAKE_BUILD_TYPE=Release >> $log 2>&1
  echo "--- configure exit: $?" >> $log
  cmake --build build -j3 >> $log 2>&1
  echo "--- build exit: $?" >> $log
done
echo "NATIVE BATCH DONE" >> $SW/logs/native-batch-done.log
