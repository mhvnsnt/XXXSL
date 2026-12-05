#!/bin/bash
# Python fix round: vid2anim via pyproject, makehuman via the correct path.
SW=~/workspace/gta6-sports-league-mod/builds/processing_sweep
SRC=~/workspace/gta6-sports-league-mod/from_repos
export TMPDIR=$SW/tmp; mkdir -p $TMPDIR
# vid2anim: pyproject-based install
cd $SW/work/vid2anim && .venv/bin/pip install -q -e . pytest > $SW/logs/vid2anim2.log 2>&1
echo "--- pip -e install exit: $?" >> $SW/logs/vid2anim2.log
.venv/bin/python -m pytest tests/ -q >> $SW/logs/vid2anim2.log 2>&1
echo "--- pytest exit: $?" >> $SW/logs/vid2anim2.log
.venv/bin/python -m vid2anim.cli --help >> $SW/logs/vid2anim2.log 2>&1
echo "--- cli help exit: $?" >> $SW/logs/vid2anim2.log
# makehuman: correct source dir name is from_repos/makehuman
rm -rf $SW/work/makehuman
rsync -a --exclude .git $SRC/makehuman/ $SW/work/makehuman/ > $SW/logs/makehuman2.log 2>&1
cd $SW/work/makehuman && python3 -m venv .venv >> $SW/logs/makehuman2.log 2>&1
.venv/bin/pip install -q --upgrade pip >> $SW/logs/makehuman2.log 2>&1
.venv/bin/pip install -q -r requirements.txt PyQt5 >> $SW/logs/makehuman2.log 2>&1
echo "--- req install exit: $?" >> $SW/logs/makehuman2.log
cd $SW/work/makehuman/makehuman
QT_QPA_PLATFORM=offscreen timeout 90 $SW/work/makehuman/.venv/bin/python -c "import sys; sys.path.insert(0,'.'); import mh; print('MH IMPORT OK')" >> $SW/logs/makehuman2.log 2>&1
echo "--- mh import exit: $?" >> $SW/logs/makehuman2.log
echo "PYTHON FIX DONE" >> $SW/logs/pythonfix-done.log
