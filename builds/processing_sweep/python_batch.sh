#!/bin/bash
# Python batch: vid2anim (venv + tests/CLI), makehuman (venv + offscreen import), GRF (pip wheel attempt).
SW=~/workspace/gta6-sports-league-mod/builds/processing_sweep
SRC=~/workspace/gta6-sports-league-mod/from_repos
# --- vid2anim
rsync -a --exclude .git $SRC/vid2anim/ $SW/work/vid2anim/ > $SW/logs/vid2anim.log 2>&1
cd $SW/work/vid2anim && python3 -m venv .venv >> $SW/logs/vid2anim.log 2>&1
.venv/bin/pip install -q --upgrade pip >> $SW/logs/vid2anim.log 2>&1
if [ -f requirements.txt ]; then .venv/bin/pip install -q -r requirements.txt >> $SW/logs/vid2anim.log 2>&1; echo "--- req install exit: $?" >> $SW/logs/vid2anim.log; fi
.venv/bin/python -m pytest tests/ -x -q >> $SW/logs/vid2anim.log 2>&1
echo "--- pytest exit: $?" >> $SW/logs/vid2anim.log
.venv/bin/python -m vid2anim.cli --help >> $SW/logs/vid2anim.log 2>&1
echo "--- cli help exit: $?" >> $SW/logs/vid2anim.log
# --- makehuman
rsync -a --exclude .git $SRC/makehumancommunity/ $SW/work/makehuman/ > $SW/logs/makehuman.log 2>&1
cd $SW/work/makehuman && python3 -m venv .venv >> $SW/logs/makehuman.log 2>&1
.venv/bin/pip install -q --upgrade pip >> $SW/logs/makehuman.log 2>&1
.venv/bin/pip install -q PyQt5 numpy >> $SW/logs/makehuman.log 2>&1
echo "--- pyqt install exit: $?" >> $SW/logs/makehuman.log
cd makehuman 2>/dev/null || cd .
QT_QPA_PLATFORM=offscreen timeout 60 ../../.venv/bin/python -c "import sys; sys.path.insert(0,'.'); import mh; print('MH IMPORT OK')" >> $SW/logs/makehuman.log 2>&1
echo "--- mh import exit: $?" >> $SW/logs/makehuman.log
# --- google-research-football: try the published wheel first (fast), fall back to source build attempt log
mkdir -p $SW/work/grf && cd $SW/work/grf && python3 -m venv .venv > $SW/logs/grf.log 2>&1
.venv/bin/pip install -q --upgrade pip >> $SW/logs/grf.log 2>&1
timeout 600 .venv/bin/pip install gfootball >> $SW/logs/grf.log 2>&1
echo "--- gfootball wheel install exit: $?" >> $SW/logs/grf.log
.venv/bin/python -c "import gfootball; print('GFOOTBALL IMPORT OK')" >> $SW/logs/grf.log 2>&1
echo "--- gfootball import exit: $?" >> $SW/logs/grf.log
echo "PYTHON BATCH DONE" >> $SW/logs/python-batch-done.log
