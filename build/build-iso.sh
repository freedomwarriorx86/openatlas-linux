#!/bin/bash
# Build an OpenAtlas live ISO with livemedia-creator inside the Fedora container.
# Needs root (loop devices, chroot). Run build/build-rpms.sh first.
#
#   sudo build/build-iso.sh hyprland     # or: kde | xfce | gnome
set -euo pipefail
ED=${1:?usage: build-iso.sh hyprland|kde|xfce|gnome}
ROOT=$(cd "$(dirname "$0")/.." && pwd)
IMG=openatlas-builder:45
ENGINE=${ENGINE:-$(command -v podman || command -v docker)}
VER=45
LABEL="OpenAtlas-${ED^}-$VER"   # ISO volume id, max 32 chars
OUT="$ROOT/_build/iso-$ED"

[ -f "$ROOT/repo/repodata/repomd.xml" ] || { echo "no local repo: run build/build-rpms.sh first" >&2; exit 1; }
rm -rf "$OUT"; mkdir -p "$ROOT/_build"

"$ENGINE" run --rm --privileged -v /dev:/dev -v "$ROOT:/work:Z" "$IMG" bash -euo pipefail -c "
  cd /work/kickstarts
  ksflatten -c openatlas-$ED.ks -o /tmp/flat.ks
  livemedia-creator --make-iso --no-virt --iso-only \
     --ks /tmp/flat.ks --resultdir /work/_build/iso-$ED \
     --project OpenAtlas --releasever $VER --volid '$LABEL' \
     --iso-name OpenAtlas-$ED-$VER-x86_64.iso \
     --logfile /work/_build/lmc-$ED.log
"
ls -lh "$OUT"/*.iso
