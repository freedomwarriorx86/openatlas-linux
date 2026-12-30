#!/bin/bash
# Unattended end-to-end install test in a headless VM (no window, no root):
# boot the ISO, start the installer from the menu, erase the blank 40 GB disk, install,
# then boot the installed disk on its own and log in. Screenshots: _build/it-*.png
#   build/install-test.sh hyprland
# Click positions are for the 1280x800 screen and the Turkish locale the installer picks in QEMU.
set -euo pipefail
ED=${1:?usage: install-test.sh EDITION (click positions were made for hyprland)}
cd "$(dirname "$0")/.."
D=build/drive-vm.py
w() { local s; s=$(date +%s); until [ $(( $(date +%s) - s )) -ge "$1" ]; do sleep 1; done; }
shot() { $D shot "_build/it-$1.png" >/dev/null; echo "shot it-$1"; }
next() { $D click 1138 778 >/dev/null; w "${1:-4}"; }

rm -f _build/it-*.png
$D start "$ED" >/dev/null; w 100; shot 01-live
$D click 80 22 >/dev/null; w 3; $D type "Install" >/dev/null; w 2; $D key ret >/dev/null; w 20; shot 02-installer
$D move 700 400 >/dev/null; $D key meta_l-f >/dev/null; w 2
next; next; next 6                                   # welcome, location, keyboard
$D click 208 69 >/dev/null; w 4; shot 03-partition   # erase disk
next; next; next                                     # partition, toolkits, freedom
$D click 300 48 >/dev/null; $D type "Test User" >/dev/null; w 1
$D click 300 164 >/dev/null; $D key ctrl-a >/dev/null; $D type "atlasvm" >/dev/null
$D click 300 222 >/dev/null; $D type "atlas2026" >/dev/null
$D click 505 222 >/dev/null; $D type "atlas2026" >/dev/null
$D click 208 281 >/dev/null; w 2; shot 04-user
next; shot 05-summary
$D click 1154 778 >/dev/null; w 3; $D click 696 429 >/dev/null   # Install, then confirm
w 300; shot 06-finished
$D stop; w 10
$D boot-disk "$ED" >/dev/null; w 90; shot 07-first-boot
$D click 257 503 >/dev/null; $D type 'atlas2026
' >/dev/null; w 15; shot 08-login-15s
w 15; shot 09-login-30s
w 60; shot 10-login-90s
$D stop
