#!/usr/bin/env bash
# extract_rar.sh ARCHIVE DEST_DIR LABEL — XXXSL rar extraction
# ladder (FIX 45, shared FIX 57).
#
# Run 49568687673 (Widowmaker textures) segfaulted in the
# runner's preinstalled 7-Zip 16.02 (p7zip, 2016) — exit 139,
# and FIX 40 skipped installing anything because that old 7z
# existed. Modern ladder, old 7z LAST:
# bsdtar/libarchive -> unrar -> 7zz (new 7zip) -> 7z.
# Missing modern tools install individually (one unavailable
# package never blocks the rest); each tool attempts into a
# FRESH DEST_DIR and only exit 0 + >0 files counts, so a
# crash/partial from one tool falls through to the next,
# never passes. All fail = exit 3 naming every tool tried.
# FIX 57: factored out of the textures step so the source
# step (Bayonetta/Karlach/Menat/Thrud .rar sources) reuses
# the exact same ladder; LABEL prefixes every loud line
# ("textures rar extractor: ..." / "source rar extractor:").
set -uo pipefail

ARCHIVE="$1"
DEST="$2"
LABEL="$3"

if ! command -v bsdtar > /dev/null 2>&1 || \
   ! command -v unrar > /dev/null 2>&1 || \
   ! command -v 7zz > /dev/null 2>&1; then
  sudo apt-get update -qq || \
    echo "$LABEL rar: apt-get update failed, trying installs anyway"
  command -v bsdtar > /dev/null 2>&1 || \
    sudo apt-get install -y -qq libarchive-tools || \
    echo "$LABEL rar: libarchive-tools install failed"
  command -v unrar > /dev/null 2>&1 || \
    sudo apt-get install -y -qq unrar || \
    echo "$LABEL rar: unrar install failed"
  command -v 7zz > /dev/null 2>&1 || \
    sudo apt-get install -y -qq 7zip || \
    echo "$LABEL rar: 7zip install failed"
fi

RAR_OK=0
RAR_TRIED=""
for TOOL in bsdtar unrar 7zz 7z; do
  command -v "$TOOL" > /dev/null 2>&1 || continue
  case "$TOOL" in
    bsdtar) VER="$(bsdtar --version 2>&1 | head -n1 || true)" ;;
    unrar)  VER="$(unrar 2>&1 | head -n2 | tail -n1 || true)" ;;
    7zz)    VER="$(7zz 2>&1 | head -n2 | tail -n1 || true)" ;;
    7z)     VER="$(7z 2>&1 | head -n2 | tail -n1 || true)" ;;
  esac
  echo "$LABEL rar extractor trying: $TOOL ($VER)"
  RAR_TRIED="$RAR_TRIED $TOOL"
  rm -rf "$DEST"
  mkdir -p "$DEST"
  RC=0
  case "$TOOL" in
    bsdtar) bsdtar -xf "$ARCHIVE" -C "$DEST" || RC=$? ;;
    unrar)  unrar x -y -o+ "$ARCHIVE" "$DEST/" || RC=$? ;;
    7zz)    7zz x -y "$ARCHIVE" "-o$PWD/$DEST" || RC=$? ;;
    7z)     7z x -y "$ARCHIVE" "-o$PWD/$DEST" || RC=$? ;;
  esac
  N="$(find "$DEST" -type f | wc -l)"
  if [ "$RC" -eq 0 ] && [ "$N" -gt 0 ]; then
    echo "$LABEL rar extractor: $TOOL ($VER) extracted $N files"
    RAR_OK=1
    break
  fi
  echo "$LABEL rar extractor FAILED: $TOOL exit=$RC files=$N — trying next"
done
if [ "$RAR_OK" -ne 1 ]; then
  echo "FAIL: no rar extractor succeeded for $ARCHIVE (tried:$RAR_TRIED)"
  exit 3
fi
