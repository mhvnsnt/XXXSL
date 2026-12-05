#!/bin/bash
# Python batch 2: makehuman (venv + offscreen import), GRF (pip wheel attempt).
SW=~/workspace/gta6-sports-league-mod/builds/processing_sweep
SRC=~/workspace/gta6-sports-league-mod/from_repos
rsync -a --exclude .git $SRC/makehumancommunity/ $SW/work/makehuman/ > $SW/logs/makehuman.log 2>&1
cd $SW/work/makehuman && python3 -m venv .venv >> $SW/logs/makehuman.log 2>&1
.venv/bin/pip install -q --upgrade pip >> $SW/logs/makehuman.log 2>&1
.venv/bin/pip install -q PyQt5 numpy >> $SW/logs/makehuman.log 2>&1
echo "--- pyqt install exit: $?" >> $SW/logs/makehuman.log
cd $SW/work/makehuman/makehuman 2>/dev/null
QT_QPA_PLATFORM=offscreen timeout 90 $SW/work/makehuman/.venv/bin/python -c "import sys; sys.path.insert(0,'.'); import mh; print('MH IMPORT OK')" >> $SW/logs/makehuman.log 2>&1
echo "--- mh import exit: $?" >> $SW/logs/makehuman.log
mkdir -p $SW/work/grf && cd $SW/work/grf && python3 -m venv .venv > $SW/logs/grf.log 2>&1
.venv/bin/pip install -q --upgrade pip >> $SW/logs/grf.log 2>&1
timeout 900 .venv/bin/pip install gfootball >> $SW/logs/grf.log 2>&1
echo "--- gfootball wheel install exit: $?" >> $SW/logs/grf.log
.venv/bin/python -c "import gfootball; print('GFOOTBALL IMPORT OK')" >> $SW/logs/grf.log 2>&1
echo "--- gfootball import exit: $?" >> $SW/logs/grf.log
echo "PYTHON BATCH 2 DONE" >> $SW/logs/python2-done.log
