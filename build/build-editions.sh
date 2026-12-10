#!/bin/bash
# Build several editions one after another in the build VM, then boot each ISO headlessly
# and save screenshots (_build/smoke-<edition>-*.png). Opens no windows; needs no root.
#   build/build-editions.sh kde xfce gnome
#   RPMS="openatlas-hyprland openatlas-welcome" build/build-editions.sh hyprland
set -uo pipefail
cd "$(dirname "$0")/.."
EDS=("${@:-kde xfce gnome}"); [ $# -eq 0 ] && EDS=(kde xfce gnome)
log() { echo "[$(date +%H:%M)] $*"; }
up() { pgrep -f 'name openatlas-builder' >/dev/null; }
w() { local s; s=$(date +%s); until [ $(( $(date +%s) - s )) -ge "$1" ]; do sleep 2; done; }

up || nice -n 10 build/vm.sh start >/dev/null
log "VM up"
# RPMS="pkg ..." builds only those (default: all). A failed package build doesn't stop the ISOs.
build/vm.sh rpms ${RPMS:-} > _build/vm-rpms-editions.out 2>&1; log "rpms exit $?"
for ed in "${EDS[@]}"; do
  log "building $ed"
  build/vm.sh iso "$ed" > "_build/vm-iso-$ed.out" 2>&1
  rc=$?; log "$ed iso exit $rc"; ls -la "_build/iso-$ed/"*.iso 2>/dev/null
done
build/vm.sh stop >/dev/null 2>&1
s=$(date +%s); while up && [ $(( $(date +%s) - s )) -lt 120 ]; do sleep 2; done
for ed in "${EDS[@]}"; do
  ls "_build/iso-$ed/"*.iso >/dev/null 2>&1 || { log "$ed: no ISO, skipping boot test"; continue; }
  rm -f "_build/smoke-$ed-"*.png
  build/smoke-vm.sh "$ed" 60 120 180 >/dev/null 2>&1; log "$ed smoke test exit $?"
done
log "done"
