#!/bin/bash
# Fix-up round after restoring the dev stack from pool debs.
SW=~/workspace/gta6-sports-league-mod/builds/processing_sweep
export TMPDIR=$SW/tmp GOTMPDIR=$SW/gotmp GOCACHE=$SW/gocache
mkdir -p $TMPDIR $GOTMPDIR $GOCACHE
FF=/usr/local/lib/python3.12/dist-packages/imageio_ffmpeg/binaries/ffmpeg-linux-x86_64-v9.0.2
# 1. image-tracker boot retest
(Xvfb :88 -screen 0 1024x576x24 >/dev/null 2>&1 &)
sleep 2
(DISPLAY=:88 timeout 16 $SW/work/image-tracker/target/release/tracker-app > $SW/logs/image-tracker-boot2.log 2>&1 &)
sleep 11
DISPLAY=:88 $FF -y -loglevel error -f x11grab -video_size 1024x576 -i :88 -frames:v 1 $SW/shots/image-tracker.png
echo "tracker grab: $?" >> $SW/logs/image-tracker-boot2.log
pkill -f "Xvfb :8""8" 2>/dev/null
sleep 1
# 2. ikemen (SDL2 self-build now has X11/GL dev)
cd $SW/work/ikemen-go && (export PATH=$HOME/workspace/tools/nasm/bin:$HOME/workspace/tools/go/bin:$PATH PKG_CONFIG_PATH=$HOME/workspace/tools/libxmp/lib/pkgconfig:${PKG_CONFIG_PATH:-} GOFLAGS=-p=2 MAKEFLAGS=-j2 BUILD_SDL2=yes; ./build/build.sh Linux > $SW/logs/ikemen-build.log 2>&1; echo "ikemen build exit: $?" >> $SW/logs/ikemen-build.log)
# 3. paintown make release (fresh meson dir)
cd $SW/work/paintown && rm -rf build-release && make release > $SW/logs/paintown-make.log 2>&1
echo "make release exit: $?" >> $SW/logs/paintown-make.log
# 4. open-golf nofortify rebuild + boot check
cd $SW/work/open-golf && cmake --build build-nofort -j3 >> $SW/logs/open-golf-nofort.log 2>&1
echo "--- nofort build exit: $?" >> $SW/logs/open-golf-nofort.log
(Xvfb :87 -screen 0 1024x576x24 >/dev/null 2>&1 &)
sleep 2
(DISPLAY=:87 timeout 14 ./build-nofort/golf > $SW/logs/open-golf-nofort-boot.log 2>&1 &)
sleep 10
DISPLAY=:87 $FF -y -loglevel error -f x11grab -video_size 1024x576 -i :87 -frames:v 1 $SW/shots/open-golf.png
echo "golf grab: $?" >> $SW/logs/open-golf-nofort-boot.log
pkill -f "Xvfb :8""7" 2>/dev/null
echo "FIXUP DONE" >> $SW/logs/fixup-done.log
