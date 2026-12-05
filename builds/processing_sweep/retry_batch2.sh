#!/bin/bash
# Retry batch 2: openbor (with .git), ikemen (workspace tmp/cache), image-tracker, vid2anim, openfairway.
SW=~/workspace/gta6-sports-league-mod/builds/processing_sweep
SRC=~/workspace/gta6-sports-league-mod/from_repos
export GOTMPDIR=$SW/gotmp GOCACHE=$SW/gocache
mkdir -p $GOTMPDIR $GOCACHE
# --- openbor (copy includes .git so version.sh works unattended)
rm -rf $SW/work/openbor
rsync -a $SRC/openbor/ $SW/work/openbor/ > $SW/logs/native-openbor.log 2>&1
cd $SW/work/openbor && cmake -S . -B build -DCMAKE_BUILD_TYPE=Release >> $SW/logs/native-openbor.log 2>&1
echo "--- configure exit: $?" >> $SW/logs/native-openbor.log
cmake --build build -j3 >> $SW/logs/native-openbor.log 2>&1
echo "--- build exit: $?" >> $SW/logs/native-openbor.log
# --- ikemen
cd $SW/work/ikemen-go && (export PATH=$HOME/workspace/tools/go/bin:$PATH; ./build/build.sh Linux > $SW/logs/ikemen-build.log 2>&1; echo "ikemen build exit: $?" >> $SW/logs/ikemen-build.log)
# --- image-tracker
cd $SW/work/image-tracker && (export RUSTUP_HOME=$HOME/workspace/tools/rustup CARGO_HOME=$HOME/workspace/tools/cargo PATH=$HOME/workspace/tools/cargo/bin:$PATH; cargo build --release > $SW/logs/image-tracker-build.log 2>&1; echo "cargo exit: $?" >> $SW/logs/image-tracker-build.log)
# --- vid2anim (fresh copy; previous died on disk quota)
rsync -a --exclude .git $SRC/vid2anim/ $SW/work/vid2anim/ > $SW/logs/vid2anim.log 2>&1
cd $SW/work/vid2anim && python3 -m venv .venv >> $SW/logs/vid2anim.log 2>&1
.venv/bin/pip install -q --upgrade pip >> $SW/logs/vid2anim.log 2>&1
if [ -f requirements.txt ]; then .venv/bin/pip install -q -r requirements.txt >> $SW/logs/vid2anim.log 2>&1; echo "--- req install exit: $?" >> $SW/logs/vid2anim.log; fi
.venv/bin/python -m pytest tests/ -q >> $SW/logs/vid2anim.log 2>&1
echo "--- pytest exit: $?" >> $SW/logs/vid2anim.log
.venv/bin/python -m vid2anim.cli --help >> $SW/logs/vid2anim.log 2>&1
echo "--- cli help exit: $?" >> $SW/logs/vid2anim.log
# --- openfairway dotnet retry (first failure was during the disk-full window)
cd $SW/work/openfairway && ~/.dotnet/dotnet build OpenFairway.csproj -v q --nologo > $SW/logs/openfairway-build2.log 2>&1
echo "--- dotnet retry exit: $?" >> $SW/logs/openfairway-build2.log
echo "RETRY BATCH 2 DONE" >> $SW/logs/retry2-done.log
