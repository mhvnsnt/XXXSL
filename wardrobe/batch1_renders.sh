#!/bin/bash
# Batch 1 wardrobe attire renders — serialized, RAM-guarded.
# Each girl renders into /tmp/wardrobe_renders; sheets composed right after.
set -u
cd ~/workspace/gta6-sports-league-mod
BLENDER=renders/blender-4.2.9-linux-x64/blender
OUT=/tmp/wardrobe_renders
mkdir -p "$OUT" wardrobe/sheets

wait_ram() {
  while true; do
    avail=$(free -m | awk '/^Mem:/ {print $7}')
    [ "${avail:-0}" -ge 2000 ] && break
    sleep 20
  done
}

# slug|girl name|blend path
GIRLS=(
"master_raven|Master Raven|renders/gallery_work/masterraven/Tekken 7 Master Raven Model/T7 Master Raven ARP rig.blend"
"reina|Reina|renders/gallery_work/reina/src/Reina Mishima by Mokujinh.blend"
"frieren|Frieren|renders/gallery_work/frieren/src/Frieren rig.blend"
"midna|Midna|renders/gallery_work/midna/src/imp/3D/Midna-2.3.blend"
"nina|Nina Williams|renders/gallery_work/nina/src/Nina_Williams_T8_v1.2b_by_Mokujinh.blend"
"jill|Jill Valentine|renders/gallery_work/jill/jill_re3rem_v13.blend"
"menat|Menat|renders/gallery_work/menat/src/Menatsf5.blend"
"laura|Laura Matsuda|/home/hatch/workspace/.girlwork/laura_render_work/Laura-Matsuda_work.blend"
"julie|Julie|renders/gallery_work/julie/Julie/Julie RAW port.blend"
)

for entry in "${GIRLS[@]}"; do
  IFS='|' read -r slug girl blend <<< "$entry"
  if [ -f "$OUT/${slug}__passes.json" ]; then echo "SKIP $slug (done)"; continue; fi
  if [ ! -f "$blend" ]; then echo "NOBLEND $slug $blend"; continue; fi
  wait_ram
  echo "=== $slug $(date +%H:%M:%S)"
  nudeflag=$(python3 -c "
import json,sys
cat=json.load(open('wardrobe/wardrobe_catalog.json'))
r=next((x for x in cat['girls'] if x['girl']=='$girl'), None)
print('nude_ok' if r and r['nude_body_in_package']=='yes' else 'no_nude')")
  timeout 900 "$BLENDER" -b --python wardrobe/render_attires.py -- "$blend" "$OUT" "$slug" "$nudeflag" > "/tmp/wardrobe_renders/${slug}.log" 2>&1
  grep 'ATTIRE-RENDER' "/tmp/wardrobe_renders/${slug}.log" || echo "FAIL $slug (see log)"
  if [ -f "$OUT/${slug}__passes.json" ]; then
    python3 wardrobe/make_sheet.py wardrobe/wardrobe_catalog.json "$girl" "$OUT" "wardrobe/sheets/${slug}_sheet.png" || echo "SHEETFAIL $slug"
  fi
done
echo "BATCH1 DONE"
