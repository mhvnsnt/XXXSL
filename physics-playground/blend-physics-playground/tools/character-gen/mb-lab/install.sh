#!/bin/bash
# MB-Lab installer for the Blend Physics Playground.
# MB-Lab is 278MB (277MB of base-mesh data/) — too big to vendor into the
# repo, so this script fetches the pinned release instead.
# Usage: bash install.sh [dest]
#   dest defaults to ~/workspace/tools/mb-lab
set -euo pipefail
DEST="${1:-$HOME/workspace/tools/mb-lab}"
TAG="1_8_1"
URL="https://github.com/koltthekreator/mb-lab/archive/refs/tags/1_8_1.zip"
mkdir -p "$DEST"
TMP="$(mktemp -d)"
echo "Downloading MB-Lab $TAG (~105MB zip)..."
curl -L --fail -o "$TMP/mb-lab.zip" "$URL"
echo "Extracting..."
unzip -q -o "$TMP/mb-lab.zip" -d "$TMP"
cp -r "$TMP"/KolttheKreator-MB-Lab-*/. "$DEST/"
rm -rf "$TMP"
echo "MB-Lab installed to $DEST"
echo "In Blender: Edit > Preferences > Add-ons > Install from Disk > pick the folder > enable 'MB-Lab'."
du -sh "$DEST"
