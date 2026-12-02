#!/bin/bash
# grimshot replacement: screen | area -> ~/Pictures/<date>-screenshot.png
f=~/Pictures/$(date '+%Y-%m-%d-%T')-screenshot.png
case "$1" in
  area) g=$(slurp) || exit 0; grim -g "$g" "$f" ;;
  *)    grim "$f" ;;
esac && wl-copy < "$f" && notify-send "Screenshot saved" "$f"
