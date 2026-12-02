#!/bin/bash
# swaynag-style confirm before leaving Hyprland
ans=$(printf 'No\nYes, exit Hyprland' | wofi --dmenu -p 'Do you really want to exit?' -L 2 -W 300)
[ "$ans" = "Yes, exit Hyprland" ] && hyprctl dispatch 'hl.dsp.exit()'
