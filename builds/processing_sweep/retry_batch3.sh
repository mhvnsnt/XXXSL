#!/bin/bash
# Retry batch 3: TMPDIR on workspace; libs now installed (boost, vpx, allegro5).
SW=~/workspace/gta6-sports-league-mod/builds/processing_sweep
export TMPDIR=$SW/tmp GOTMPDIR=$SW/gotmp GOCACHE=$SW/gocache
mkdir -p $TMPDIR
# open-golf
cd $SW/work/open-golf && cmake --build build -j3 >> $SW/logs/native-open-golf.log 2>&1
echo "--- build2 exit: $?" >> $SW/logs/native-open-golf.log
# openbor
cd $SW/work/openbor && cmake --build build -j3 >> $SW/logs/native-openbor.log 2>&1
echo "--- build2 exit: $?" >> $SW/logs/native-openbor.log
# blobby
cd $SW/work/blobby-volley-2 && cmake -S . -B build -DCMAKE_BUILD_TYPE=Release >> $SW/logs/native-blobby-volley-2.log 2>&1
echo "--- configure2 exit: $?" >> $SW/logs/native-blobby-volley-2.log
cmake --build build -j3 >> $SW/logs/native-blobby-volley-2.log 2>&1
echo "--- build2 exit: $?" >> $SW/logs/native-blobby-volley-2.log
# paintown
cd $SW/work/paintown && cmake -S . -B build -DCMAKE_BUILD_TYPE=Release >> $SW/logs/native-paintown.log 2>&1
echo "--- configure2 exit: $?" >> $SW/logs/native-paintown.log
cmake --build build -j3 >> $SW/logs/native-paintown.log 2>&1
echo "--- build2 exit: $?" >> $SW/logs/native-paintown.log
# ikemen
cd $SW/work/ikemen-go && (export PATH=$HOME/workspace/tools/go/bin:$PATH; ./build/build.sh Linux > $SW/logs/ikemen-build.log 2>&1; echo "ikemen build exit: $?" >> $SW/logs/ikemen-build.log)
# image-tracker
cd $SW/work/image-tracker && (export RUSTUP_HOME=$HOME/workspace/tools/rustup CARGO_HOME=$HOME/workspace/tools/cargo PATH=$HOME/workspace/tools/cargo/bin:$PATH; cargo build --release > $SW/logs/image-tracker-build.log 2>&1; echo "cargo exit: $?" >> $SW/logs/image-tracker-build.log)
echo "RETRY BATCH 3 DONE" >> $SW/logs/retry3-done.log
