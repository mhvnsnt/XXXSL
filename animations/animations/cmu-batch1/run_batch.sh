#!/usr/bin/env bash
# run_batch.sh — resumable driver for CMU batch 1 (and later batches)
#
# Rebuilds animations/cmu-batch1/ from the repo alone:
#   1. downloads each clip's BVH from the cgspeed mirror (the BVHs are
#      the missing input — they are NOT in the repo; see below),
#   2. retargets it with retarget_cmu.py (Blender 4.2.9, official BVH
#      importer + official glTF exporter),
#   3. verifies the exported GLB with verify_glb.py (independent
#      pure-Python glTF parser) against the batch-1 preservation sheet.
#
# MISSING INPUT — READ THIS FIRST:
#   The source BVHs live ONLY in the cgspeed mirror, not in this repo:
#       https://github.com/una-dinosauria/cmu-mocap (branch master)
#       data/<subject:03d>/<SS>_<TT>.bvh  (113 files, 86 MB for batch 1)
#   This script downloads them on demand into bvh/ and checks each one
#   starts with the BVH HIERARCHY header. If the mirror is unreachable,
#   the script stops at the first missing BVH with the exact URL — fix
#   the network / wait for the mirror, then re-run this same command;
#   finished clips are skipped, so a re-run resumes where it stopped.
#   The official upstream zip (mocap.cs.cmu.edu/allasfamc.zip,
#   CMU_allasfamc.zip, 1,083,549,385 bytes) is a separate source and is
#   NOT used by this pipeline.
#
# USAGE (run from this folder; needs Blender 4.2.9 + python3 + curl):
#   ./run_batch.sh [--base <QuaterniusFemale.glb>] [--limit N]
#     --base   canonical base GLB (default: the repo copy at
#              in-game-assets/sources/quaternius-base-characters/
#              quaternius-standard-female.glb, SHA-256 d3c96c2a...f39).
#              Read-only: hashed before and after; the run aborts if
#              it changed.
#     --limit  retarget at most N clips (default: all 114 in
#              selection.json). Useful for a smoke test: --limit 1
#              rebuilds the 02_01 probe clip only.
#
# Batch 1 measured ~3.6 s/clip retarget (+ ~0.1 s/clip verify) on the
# original run; ~2.5-3 h single-process for the remaining ~2,400 clips.
# Clips are independent — parallelise by running --limit slices in
# separate checkouts if needed. Never run two drivers in one folder.
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/../.." && pwd)"
BASE_DEFAULT="$REPO_ROOT/in-game-assets/sources/quaternius-base-characters/quaternius-standard-female.glb"
MIRROR_BASE="https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master"

BASE="$BASE_DEFAULT"
LIMIT=""
while [ $# -gt 0 ]; do
  case "$1" in
    --base) BASE="$2"; shift 2 ;;
    --limit) LIMIT="$2"; shift 2 ;;
    *) echo "unknown arg: $1" >&2; exit 2 ;;
  esac
done

BLENDER="${BLENDER:-blender}"
command -v "$BLENDER" >/dev/null || { echo "ERROR: Blender not found ($BLENDER). Install Blender 4.2.9 first." >&2; exit 1; }
command -v python3 >/dev/null || { echo "ERROR: python3 not found." >&2; exit 1; }
command -v curl >/dev/null || { echo "ERROR: curl not found." >&2; exit 1; }

BLENDER_VERSION="$("$BLENDER" --version | head -1)"
echo "Blender: $BLENDER_VERSION"
case "$BLENDER_VERSION" in
  *"4.2."*) ;;
  *) echo "WARNING: batch 1 was built with Blender 4.2.9; you have '$BLENDER_VERSION'. Expect key-count drift — verify_glb.py will flag it." >&2 ;;
esac

[ -f "$BASE" ] || { echo "ERROR: base GLB not found: $BASE" >&2; exit 1; }
[ -f "$SCRIPT_DIR/selection.json" ] || { echo "ERROR: selection.json not found in $SCRIPT_DIR" >&2; exit 1; }

BASE_SHA_BEFORE="$(sha256sum "$BASE" | cut -d' ' -f1)"
echo "Base SHA-256 (before): $BASE_SHA_BEFORE"
mkdir -p "$SCRIPT_DIR/bvh" "$SCRIPT_DIR/work"

# selection.json -> lines: SS_TT category keys duration
CLIPS="$(python3 - "$SCRIPT_DIR/selection.json" <<'PY'
import json, sys
doc = json.load(open(sys.argv[1]))
for c in doc["clips"]:
    print(c["cmu"], c["category"], c["keys_expected"], c["duration_s"])
PY
)"
TOTAL="$(echo "$CLIPS" | wc -l)"
echo "Clips in selection.json: $TOTAL"

n=0; skipped=0; done_n=0
while read -r cmu category keys duration; do
  [ -n "$cmu" ] || continue
  n=$((n + 1))
  if [ -n "$LIMIT" ] && [ "$done_n" -ge "$LIMIT" ]; then break; fi
  ss="${cmu%_*}"; tt="${cmu#*_}"
  glb="$SCRIPT_DIR/cmu_${cmu}_${category}.glb"
  bvh="$SCRIPT_DIR/bvh/${cmu}.bvh"
  anim="CMU_${cmu}_on_QuaterniusFemale"

  # Resumable: a present GLB that verifies PASS is finished work.
  if [ -f "$glb" ]; then
    if python3 "$SCRIPT_DIR/verify_glb.py" "$glb" --base "$BASE" \
        --expected-name "$anim" --expected-keys "$keys" \
        --expected-duration "$duration" --out "$SCRIPT_DIR/work/verify_all.jsonl" \
        >/dev/null 2>&1; then
      echo "[$n/$TOTAL] $cmu: already verified, skipping"
      skipped=$((skipped + 1)); done_n=$((done_n + 1)); continue
    fi
    echo "[$n/$TOTAL] $cmu: present GLB FAILED verification, rebuilding"
  fi

  # Fetch the BVH from the mirror (the missing input).
  if [ ! -f "$bvh" ]; then
    url="$MIRROR_BASE/data/$(printf '%03d' "$ss")/${cmu}.bvh"
    echo "[$n/$TOTAL] $cmu: downloading $url"
    if ! curl -fSL --max-time 300 -o "$bvh" "$url"; then
      echo "ERROR: BVH download failed for $cmu ($url). The mirror is the missing input — re-run this command once it is reachable; finished clips are skipped." >&2
      exit 1
    fi
  fi
  head -1 "$bvh" | grep -q '^HIERARCHY' || { echo "ERROR: $bvh does not start with HIERARCHY — bad download, delete it and re-run." >&2; exit 1; }
  echo "[$n/$TOTAL] $cmu: BVH sha256 $(sha256sum "$bvh" | cut -d' ' -f1 | cut -c1-16)..."

  echo "[$n/$TOTAL] $cmu: retargeting"
  "$BLENDER" --background --python "$SCRIPT_DIR/retarget_cmu.py" -- \
    --base "$BASE" --bvh "$bvh" --id "$cmu" --category "$category" \
    --out "$glb" --workdir "$SCRIPT_DIR/work"

  echo "[$n/$TOTAL] $cmu: verifying"
  python3 "$SCRIPT_DIR/verify_glb.py" "$glb" --base "$BASE" \
    --expected-name "$anim" --expected-keys "$keys" \
    --expected-duration "$duration" --out "$SCRIPT_DIR/work/verify_all.jsonl"
  done_n=$((done_n + 1))
done <<< "$CLIPS"

BASE_SHA_AFTER="$(sha256sum "$BASE" | cut -d' ' -f1)"
echo "Base SHA-256 (after):  $BASE_SHA_AFTER"
if [ "$BASE_SHA_BEFORE" != "$BASE_SHA_AFTER" ]; then
  echo "ERROR: base GLB changed during the batch — the base must be read-only. Investigate before landing anything." >&2
  exit 1
fi
echo "DONE: $done_n clips processed ($skipped skipped as already verified), base unchanged."
