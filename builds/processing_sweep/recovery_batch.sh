#!/bin/bash
# Recovery batch: everything killed by VM restarts, serial.
SW=~/workspace/gta6-sports-league-mod/builds/processing_sweep
SRC=~/workspace/gta6-sports-league-mod/from_repos
export TMPDIR=$SW/tmp GOTMPDIR=$SW/gotmp GOCACHE=$SW/gocache
mkdir -p $TMPDIR $GOTMPDIR $GOCACHE
# 1. paintown (meson now present)
cd $SW/work/paintown && make release > $SW/logs/paintown-make.log 2>&1
echo "make release exit: $?" >> $SW/logs/paintown-make.log
# 2. ikemen
cd $SW/work/ikemen-go && (export PATH=$HOME/workspace/tools/go/bin:$PATH; ./build/build.sh Linux > $SW/logs/ikemen-build.log 2>&1; echo "ikemen build exit: $?" >> $SW/logs/ikemen-build.log)
# 3. image-tracker
cd $SW/work/image-tracker && (export RUSTUP_HOME=$HOME/workspace/tools/rustup CARGO_HOME=$HOME/workspace/tools/cargo PATH=$HOME/workspace/tools/cargo/bin:$PATH; cargo build --release > $SW/logs/image-tracker-build.log 2>&1; echo "cargo exit: $?" >> $SW/logs/image-tracker-build.log)
# 4. openfairway
cd $SW/work/openfairway && ~/.dotnet/dotnet build OpenFairway.csproj -v q --nologo > $SW/logs/openfairway-build2.log 2>&1
echo "--- dotnet exit: $?" >> $SW/logs/openfairway-build2.log
# 5. open-golf nofortify rebuild + boot check
cd $SW/work/open-golf && cmake --build build-nofort -j3 >> $SW/logs/open-golf-nofort.log 2>&1
echo "--- nofort build exit: $?" >> $SW/logs/open-golf-nofort.log
# 6. vid2anim (fresh copy)
rm -rf $SW/work/vid2anim
rsync -a --exclude .git $SRC/vid2anim/ $SW/work/vid2anim/ > $SW/logs/vid2anim.log 2>&1
cd $SW/work/vid2anim && python3 -m venv .venv >> $SW/logs/vid2anim.log 2>&1
.venv/bin/pip install -q --upgrade pip >> $SW/logs/vid2anim.log 2>&1
if [ -f requirements.txt ]; then .venv/bin/pip install -q -r requirements.txt >> $SW/logs/vid2anim.log 2>&1; echo "--- req install exit: $?" >> $SW/logs/vid2anim.log; fi
.venv/bin/python -m pytest tests/ -q >> $SW/logs/vid2anim.log 2>&1
echo "--- pytest exit: $?" >> $SW/logs/vid2anim.log
.venv/bin/python -m vid2anim.cli --help >> $SW/logs/vid2anim.log 2>&1
echo "--- cli help exit: $?" >> $SW/logs/vid2anim.log
# 7. makehuman (fresh copy)
rm -rf $SW/work/makehuman
rsync -a --exclude .git $SRC/makehumancommunity/ $SW/work/makehuman/ > $SW/logs/makehuman.log 2>&1
cd $SW/work/makehuman && python3 -m venv .venv >> $SW/logs/makehuman.log 2>&1
.venv/bin/pip install -q --upgrade pip >> $SW/logs/makehuman.log 2>&1
.venv/bin/pip install -q PyQt5 numpy >> $SW/logs/makehuman.log 2>&1
echo "--- pyqt install exit: $?" >> $SW/logs/makehuman.log
cd $SW/work/makehuman/makehuman 2>/dev/null
QT_QPA_PLATFORM=offscreen timeout 90 $SW/work/makehuman/.venv/bin/python -c "import sys; sys.path.insert(0,'.'); import mh; print('MH IMPORT OK')" >> $SW/logs/makehuman.log 2>&1
echo "--- mh import exit: $?" >> $SW/logs/makehuman.log
# 8. GRF wheel
rm -rf $SW/work/grf && mkdir -p $SW/work/grf && cd $SW/work/grf && python3 -m venv .venv > $SW/logs/grf.log 2>&1
.venv/bin/pip install -q --upgrade pip >> $SW/logs/grf.log 2>&1
timeout 900 .venv/bin/pip install gfootball >> $SW/logs/grf.log 2>&1
echo "--- gfootball wheel install exit: $?" >> $SW/logs/grf.log
.venv/bin/python -c "import gfootball; print('GFOOTBALL IMPORT OK')" >> $SW/logs/grf.log 2>&1
echo "--- gfootball import exit: $?" >> $SW/logs/grf.log
echo "RECOVERY BATCH DONE" >> $SW/logs/recovery-done.log
