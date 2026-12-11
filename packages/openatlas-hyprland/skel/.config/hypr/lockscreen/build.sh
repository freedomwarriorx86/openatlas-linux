#!/bin/sh
# Rebuild the OpenAtlas lock screen image: render hud.html (transparent) and composite onto the base photo.
set -e
D=$(cd "$(dirname "$0")" && pwd)
BASE=${1:-/usr/share/backgrounds/openatlas/saturn-cassini.jpg}
OUT=$HOME/.config/hypr/images/openatlas-lock.png
T=$(mktemp -d)
google-chrome --headless=new --disable-gpu --no-first-run --user-data-dir="$T/prof" --hide-scrollbars \
  --allow-file-access-from-files --default-background-color=00000000 --window-size=1920,1080 \
  --screenshot="$T/hud.png" "file://$D/hud.html" >/dev/null 2>&1
magick "$BASE" -resize 1920x1080^ -gravity center -extent 1920x1080 "$T/hud.png" -composite "$OUT" 2>/dev/null
rm -rf "$T"
echo "built $OUT"
