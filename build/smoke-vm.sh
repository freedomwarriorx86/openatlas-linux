#!/bin/bash
# Headless smoke test: boot a built ISO (UEFI) with no window, wait, and save
# screenshots of the screen to _build/smoke-<edition>-<seconds>s.png.
#   build/smoke-vm.sh hyprland [seconds...]     (default: 60 120 180)
# Opens no window and needs no root. Stop the build VM first if RAM is tight.
set -euo pipefail
ED=${1:?usage: smoke-vm.sh hyprland|kde|xfce|gnome [seconds...]}; shift
SHOTS=("${@:-60 120 180}"); [ $# -eq 0 ] && SHOTS=(60 120 180)
ROOT=$(cd "$(dirname "$0")/.." && pwd)
ISO=$(ls "$ROOT/_build/iso-$ED"/*.iso)
CODE=$(ls /usr/share/qemu/ovmf-x86_64-4m-code.bin /usr/share/qemu/ovmf-x86_64-code.bin /usr/share/OVMF/OVMF_CODE.fd /usr/share/edk2/ovmf/OVMF_CODE.fd 2>/dev/null | head -1 || true)
VARS=$(mktemp --suffix=.fd); cp "$(ls /usr/share/qemu/ovmf-x86_64-4m-vars.bin /usr/share/qemu/ovmf-x86_64-vars.bin /usr/share/OVMF/OVMF_VARS.fd /usr/share/edk2/ovmf/OVMF_VARS.fd 2>/dev/null | head -1 || true)" "$VARS"
MON=$(mktemp -u --suffix=.sock)
nice -n 10 qemu-system-x86_64 -enable-kvm -machine q35 -cpu host -smp 4 -m 4G \
  -drive if=pflash,format=raw,readonly=on,file="$CODE" -drive if=pflash,format=raw,file="$VARS" \
  -cdrom "$ISO" -device virtio-vga -display none -nic user,model=virtio-net-pci \
  -serial file:"$ROOT/_build/smoke-$ED-serial.log" -monitor unix:"$MON",server,nowait \
  -daemonize -pidfile "$ROOT/_build/smoke-$ED.pid"
PID=$(cat "$ROOT/_build/smoke-$ED.pid"); trap 'kill $PID 2>/dev/null || true; rm -f "$VARS" "$MON"' EXIT
mon() { python3 - "$MON" "$1" <<'PY'
import socket, sys, time
s = socket.socket(socket.AF_UNIX); s.connect(sys.argv[1]); time.sleep(0.3); s.recv(65536)
s.sendall((sys.argv[2] + "\n").encode()); time.sleep(1.5); s.close()
PY
}
start=$(date +%s)
for t in "${SHOTS[@]}"; do
  while [ $(( $(date +%s) - start )) -lt "$t" ]; do sleep 2; done
  out="$ROOT/_build/smoke-$ED-${t}s.png"
  mon "screendump $out -f png" && echo "saved $out"
done
