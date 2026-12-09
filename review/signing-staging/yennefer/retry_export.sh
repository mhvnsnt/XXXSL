#!/bin/bash
avail() { free -m | awk '/^Mem:/{print $7}'; }
for i in $(seq 1 80); do a=$(avail); echo "wait $i avail=${a}MB" >> ~/workspace/xxxsl-wiring/signing-staging/yennefer/retry_export.log; [ "$a" -gt 4200 ] && break; sleep 30; done
EA=$HOME/workspace/xxxsl-wiring/signing-staging/_scripts/export_append_laneA.py; ST=$HOME/workspace/xxxsl-wiring/signing-staging; M=$HOME/workspace/xxxsl-game/siren_league_game/models; B5=$HOME/workspace/tools/blender-5.0.1-linux-x64/blender
timeout 900 $B5 --background --factory-startup --python $EA -- "$HOME/workspace/xxxsl-acquisition/yennefer/yennefer_v5.blend" "$ST/yennefer/keep_list.json" "$ST/yennefer/armatures.json" "$M/yennefer.glb" >> ~/workspace/xxxsl-wiring/signing-staging/yennefer/retry_export.log 2>&1
echo "retry exit=$?" >> ~/workspace/xxxsl-wiring/signing-staging/yennefer/retry_export.log
ls -lh $M/yennefer.glb >> ~/workspace/xxxsl-wiring/signing-staging/yennefer/retry_export.log 2>&1
