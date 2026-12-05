#!/bin/bash
# Sequential web-project processing: copy -> install -> build. Logs per repo.
SW=~/workspace/gta6-sports-league-mod/builds/processing_sweep
SRC=~/workspace/gta6-sports-league-mod/from_repos
mkdir -p $SW/work $SW/logs
for repo in knight-duel breakbones-hall-of-meat wrestli6game-3 super-bash-folds waxline bjjgraph openrowingmonitor; do
  log=$SW/logs/web-$repo.log
  echo "===== $repo $(date -Is) =====" > $log
  rsync -a --exclude .git --exclude node_modules $SRC/$repo/ $SW/work/$repo/ >> $log 2>&1
  cd $SW/work/$repo || { echo "COPY FAIL" >> $log; continue; }
  if [ -f package-lock.json ]; then npm ci --no-audit --no-fund >> $log 2>&1; else npm install --no-audit --no-fund >> $log 2>&1; fi
  echo "--- install exit: $?" >> $log
  npm run build >> $log 2>&1
  echo "--- build exit: $?" >> $log
done
echo "WEB BATCH DONE" >> $SW/logs/web-batch-done.log
