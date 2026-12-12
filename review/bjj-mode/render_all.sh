#!/bin/bash
cd /tmp/bjj-godot
for j in /home/hatch/workspace/xxxsl-work/bjj-mode/proofs/data/*.json; do
  slug=$(basename "$j" .json)
  mkdir -p "/tmp/bjj-frames/$slug"; rm -f "/tmp/bjj-frames/$slug"/*.png
  echo "=== $slug $(date +%T)"
  timeout 240 xvfb-run -a -s "-screen 0 1024x640x24" ~/workspace/xxxsl-work/godot/Godot_v4.7-stable_linux.x86_64 --rendering-method gl_compatibility --path . -- --json="$j" --out="/tmp/bjj-frames/$slug" > "/tmp/bjj-$slug.log" 2>&1
  echo "$slug exit=$? frames=$(ls /tmp/bjj-frames/$slug/*.png 2>/dev/null | wc -l)"
  grep -E "PROOF (clip|cam_pos|DONE)" "/tmp/bjj-$slug.log"
done
echo ALL_RENDERED
