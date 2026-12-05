#!/bin/bash
# Retry batch: ikemen (libxmp now installed), box2d fresh dir, image-tracker (new cargo).
SW=~/workspace/gta6-sports-league-mod/builds/processing_sweep
SRC=~/workspace/gta6-sports-league-mod/from_repos
cd $SW/work/ikemen-go && (export PATH=$HOME/workspace/tools/go/bin:$PATH; ./build/build.sh Linux > $SW/logs/ikemen-build.log 2>&1; echo "ikemen build exit: $?" >> $SW/logs/ikemen-build.log)
rsync -a --exclude .git $SRC/box2d/ $SW/work/box2d2/ >> $SW/logs/box2d2-build.log 2>&1
cd $SW/work/box2d2 && cmake -S . -B build -DCMAKE_BUILD_TYPE=Release -DBOX2D_BUILD_UNIT_TESTS=ON -DBOX2D_BUILD_TESTBED=OFF > $SW/logs/box2d2-config.log 2>&1 && cmake --build build -j3 >> $SW/logs/box2d2-build.log 2>&1
echo "box2d2 build exit: $?" >> $SW/logs/box2d2-build.log
cd $SW/work/image-tracker && (export RUSTUP_HOME=$HOME/workspace/tools/rustup CARGO_HOME=$HOME/workspace/tools/cargo PATH=$HOME/workspace/tools/cargo/bin:$PATH; cargo build --release > $SW/logs/image-tracker-build.log 2>&1; echo "cargo exit: $?" >> $SW/logs/image-tracker-build.log)
echo "RETRY BATCH DONE" >> $SW/logs/retry-done.log
