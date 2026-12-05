#!/bin/bash
# Boot a built ISO in QEMU/KVM with UEFI, with a blank 40 GB disk to install onto.
#   build/test-vm.sh hyprland
set -euo pipefail
ED=${1:?usage: test-vm.sh hyprland|kde|xfce|gnome}
ROOT=$(cd "$(dirname "$0")/.." && pwd)
ISO=$(ls "$ROOT/_build/iso-$ED"/*.iso)
DISK="$ROOT/_build/test-$ED.qcow2"
[ -f "$DISK" ] || qemu-img create -f qcow2 "$DISK" 40G
CODE=$(ls /usr/share/qemu/ovmf-x86_64-4m-code.bin /usr/share/qemu/ovmf-x86_64-code.bin /usr/share/OVMF/OVMF_CODE.fd /usr/share/edk2/ovmf/OVMF_CODE.fd 2>/dev/null | head -1)
VARS="$ROOT/_build/test-$ED-vars.fd"
[ -f "$VARS" ] || cp "$(ls /usr/share/qemu/ovmf-x86_64-4m-vars.bin /usr/share/qemu/ovmf-x86_64-vars.bin /usr/share/OVMF/OVMF_VARS.fd /usr/share/edk2/ovmf/OVMF_VARS.fd 2>/dev/null | head -1)" "$VARS"
exec qemu-system-x86_64 -enable-kvm -machine q35 -cpu host -smp 4 -m 6G \
  -drive if=pflash,format=raw,readonly=on,file="$CODE" -drive if=pflash,format=raw,file="$VARS" \
  -drive file="$DISK",if=virtio -cdrom "$ISO" -boot menu=on \
  -device virtio-vga-gl -display gtk,gl=on -device intel-hda -device hda-duplex \
  -nic user,model=virtio-net-pci
