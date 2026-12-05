#!/bin/bash
# Final fix-up: paintown, open-golf nofort + boot, ikemen, image-tracker boot.
SW=~/workspace/gta6-sports-league-mod/builds/processing_sweep
export TMPDIR=$SW/tmp GOTMPDIR=$SW/gotmp GOCACHE=$SW/gocache
mkdir -p $TMPDIR $GOTMPDIR $GOCACHE
FF=/usr/local/lib/python3.12/dist-packages/imageio_ffmpeg/binaries/ffmpeg-linux-x86_64-v9.0.2
# paintown
cd $SW/work/paintown && rm -rf build-release && make release > $SW/logs/paintown-make.log 2>&1
echo "make release exit: $?" >> $SW/logs/paintown-make.log
# open-golf nofortify rebuild + boot
cd $SW/work/open-golf && cmake --build build-nofort -j3 >> $SW/logs/open-golf-nofort.log 2>&1
echo "--- nofort build exit: $?" >> $SW/logs/open-golf-nofort.log
(Xvfb :86 -screen 0 1024x576x24 >/dev/null 2>&1 &)
sleep 2
(DISPLAY=:86 timeout 14 ./build-nofort/golf > $SW/logs/open-golf-nofort-boot.log 2>&1 &)
sleep 10
DISPLAY=:86 $FF -y -loglevel error -f x11grab -video_size 1024x576 -i :86 -frames:v 1 $SW/shots/open-golf.png
echo "golf grab: $?" >> $SW/logs/open-golf-nofort-boot.log
pkill -f "Xvfb :8""6" 2>/dev/null
sleep 1
# ikemen
cd $SW/work/ikemen-go && (export PATH=$HOME/workspace/tools/nasm/bin:$HOME/workspace/tools/go/bin:$PATH PKG_CONFIG_PATH=$HOME/workspace/tools/libxmp/lib/pkgconfig:${PKG_CONFIG_PATH:-} GOFLAGS=-p=2 MAKEFLAGS=-j2 BUILD_SDL2=yes; ./build/build.sh Linux > $SW/logs/ikemen-build.log 2>&1; echo "ikemen build exit: $?" >> $SW/logs/ikemen-build.log)
# image-tracker boot
(Xvfb :85 -screen 0 1024x576x24 >/dev/null 2>&1 &)
sleep 2
(DISPLAY=:85 timeout 16 $SW/work/image-tracker/target/release/tracker-app > $SW/logs/image-tracker-boot3.log 2>&1 &)
sleep 11
DISPLAY=:85 $FF -y -loglevel error -f x11grab -video_size 1024x576 -i :85 -frames:v 1 $SW/shots/image-tracker.png
echo "tracker grab: $?" >> $SW/logs/image-tracker-boot3.log
pkill -f "Xvfb :8""5" 2>/dev/null
echo "FINAL FIXUP DONE" >> $SW/logs/finalfixup-done.log
