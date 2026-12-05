#!/bin/bash
# Junior Hockey Sim boot: Xvfb + JavaFX run + ffmpeg x11grab screenshot.
SW=~/workspace/gta6-sports-league-mod/builds/processing_sweep
cd $SW/work/junior-hockey-sim || exit 1
FX=$(ls /usr/share/java/javafx-*-11.jar | tr '\n' ':')
Xvfb :99 -screen 0 1280x800x24 >/dev/null 2>&1 &
XVFB_PID=$!
sleep 2
DISPLAY=:99 java --module-path "$FX" --add-modules javafx.controls,javafx.fxml,javafx.media,javafx.swing,javafx.web -cp out com.juniorhockeysim.Main > $SW/logs/jhs-boot.log 2>&1 &
JAVA_PID=$!
sleep 16
DISPLAY=:99 ffmpeg -y -loglevel error -f x11grab -video_size 1280x800 -i :99 -frames:v 1 $SW/shots/junior-hockey-sim.png
echo "grab exit: $?"
kill $JAVA_PID $XVFB_PID 2>/dev/null
