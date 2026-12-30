#!/bin/bash
# Unattended end-to-end install test in a headless VM (no window, no root):
# boot the ISO, open the installer from the desktop icon, install on the blank 40 GB disk,
# then boot the installed disk on its own and log in. Screenshots: _build/it-*.png
#   build/install-test.sh kde
# Click positions are for the 1280x800 screen of the KDE edition.
set -euo pipefail
ED=${1:?usage: install-test.sh EDITION (click positions were made for kde)}
cd "$(dirname "$0")/.."
D=build/drive-vm.py
w() { local s; s=$(date +%s); until [ $(( $(date +%s) - s )) -ge "$1" ]; do sleep 1; done; }
shot() { $D shot "_build/it-$1.png" >/dev/null; echo "shot it-$1"; }

rm -f _build/it-*.png
$D start "$ED" >/dev/null; w 100; shot 01-live
$D click 364 679 >/dev/null; w 2                                  # skip the Welcome Center
$D click 58 45 >/dev/null; $D click 58 45 >/dev/null; w 22        # desktop icon
$D click 316 274 >/dev/null; w 2; shot 02-language; $D click 1230 731 >/dev/null; w 12; shot 03-menu
$D click 1016 273 >/dev/null; w 5; shot 04-disk; $D click 52 52 >/dev/null; w 6
$D click 458 463 >/dev/null; w 4                                  # user
$D type "Test User" >/dev/null; $D click 690 256 >/dev/null; $D type "atlas-test-9" >/dev/null
$D click 690 325 >/dev/null; $D type "atlas-test-9" >/dev/null; w 1; $D click 40 46 >/dev/null; w 5; shot 05-ready
$D click 1199 706 >/dev/null                                      # Begin Installation
w 300; shot 06-finished
$D stop; w 10
$D boot-disk "$ED" >/dev/null; w 90; shot 07-first-boot
$D click 257 503 >/dev/null; $D type 'atlas-test-9
' >/dev/null; w 15; shot 08-login-15s
w 15; shot 09-login-30s
w 60; shot 10-login-90s
$D stop
